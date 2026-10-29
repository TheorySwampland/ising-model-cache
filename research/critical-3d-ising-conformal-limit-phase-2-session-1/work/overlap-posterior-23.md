# Amplified posterior covariance on a bounded square-block forest

Twenty-fourth exploration batch for phase-2-session-1. Date: 2026-10-28 (America/Los_Angeles). Starting remote main: 89a25c04e947ccdd0e4eee49ca8d233b15c1842e. Root AGENTS.md and the unit ENTRY.md were read in full. This is an author exploration derivation, without an independent audit or a literature-priority claim.

The previous DP22–DP23 square calculation excludes a constant-one extension of the forest posterior covariance comparison. This manuscript proves a stronger, depth-dependent obstruction: even a fixed larger covariance factor cannot be paid uniformly for every original admissible allocation on bounded-size, bounded-coupling square-block forests.

The example uses one fixed positive allocation at every original vertex, a uniformly bounded original overlap covariance operator, an original positive leaf source with a uniform signal floor, and a growing original spin covariance mode. The unbounded posterior covariances occur in actual Gaussian experiments at every positive observation time. They do not refute an averaged or source-dependent even-response theorem, or a positive physical response bound on this graph family.

## 1. A fixed local block with amplified overlap transmission

An original block is the free four-cycle
\[
u-v-y-x-u
\]
with common finite coupling \(J>0\). The adjacent vertices \(u,v\) are its two backbone terminals; \(x,y\) are interior vertices. Put
\[
\theta=\tanh J,\qquad r=\theta^2,\qquad
g=G_{uv}=\frac{\theta+\theta^3}{1+\theta^4},
\qquad
k=g^2=\frac{r(1+r)^2}{(1+r^2)^2}.
\tag{SQ1}
\]
The terminal spin marginal is a zero-field pair with correlation \(g\), and its two-replica terminal-overlap covariance is \(k\).

Pin the two actual interior overlaps to \(q_x=q_y=+1\). For the terminal values \(++,+-,-+,--\), the conditional unnormalized overlap weights are
\[
(a,1,1,1),\qquad
a=\cosh^2(2J)[1+\tanh^4(2J)]
=\frac{(1+r)^4+16r^2}{(1-r^2)^2}.
\tag{SQ2}
\]
This is the exact DP21 expression. Its local derivation is short: the all-plus overlap gives the full doubled-coupling cycle partition function
\(2^4\cosh^4(2J)[1+\tanh^4(2J)]\); every other terminal pattern leaves two doubled-coupling edges and has partition function \(2^4\cosh^2(2J)\). The original source and spin couplings have not been altered.

Let
\[
j=\tfrac14\log a.
\]
The weights in SQ2 are a common factor times
\(\exp(jq_uq_v+jq_u+jq_v)\). Adding the two terminal overlap fields \(-j,-j\) cancels their induced fields and leaves a zero-field overlap pair with correlation
\[
\widehat k=\tanh j=\frac{\sqrt a-1}{\sqrt a+1}.
\tag{SQ3}
\]
These are fields in the overlap posterior, not modifications of the original spin model.

Choose an integer \(n\ge29\), and fix, once and for all,
\[
r=\frac1n,\qquad
J=\operatorname{atanh}(n^{-1/2}),\qquad
b=(n-3)^2.
\tag{SQ4}
\]
Then
\[
\boxed{\qquad
k<\frac1{n-3}<\widehat k,\qquad
bk^2<1<b\widehat k^2,\qquad bk>1.
\qquad}
\tag{SQ5}
\]
This is an exact algebraic choice, with no parameter scan. Indeed
\[
k=\frac{n(n+1)^2}{(n^2+1)^2},
\]
and
\[
(n^2+1)^2-n(n+1)^2(n-3)
=n^3+7n^2+3n+1>0.
\]
The second strict inequality in SQ5 is equivalent to
\[
\big[(n+1)^4+16n^2\big](n-4)^2
>(n-2)^2(n^2-1)^2.
\]
The difference is
\[
4[n^4-29n^3+82n^2+15n+3]>0
\quad(n\ge29).
\]
Finally \(k\ge r=1/n\), so \(bk\ge(n-3)^2/n>1\).

## 2. The original graph family and its prior covariance

Let \(\mathcal T_R\) be the rooted \(b\)-ary tree of depth \(R\), with backbone vertex set \(U_R\). Replace every backbone edge by one copy of the square in Section 1. Different squares have disjoint interiors and meet only at backbone vertices.

Every original edge retains the same coupling \(J\) fixed in SQ4. Every block has four vertices. The maximum degree in the original graph is at most \(2(b+1)\), independent of \(R\). The block count and depth grow, but there is no changing local parameter.

The exact original spin marginal on \(U_R\) is the free Ising tree with edge correlation \(g\). Therefore the original overlap covariance restricted to the backbone is
\[
(K_U)_{vw}=E[q_vq_w]=k^{d_{\mathcal T_R}(v,w)}.
\tag{SQ6}
\]
Its operator norm is uniformly bounded:
\[
\boxed{\quad
\|K_U\|_{\rm op}\le(1-\sqrt b\,k)^{-2}.
\quad}
\tag{SQ7}
\]
To see this at the level of matrices, let \(S\) send a parent's coordinate to all its children. Then \(\|S\|\le\sqrt b\). The matrix in SQ6 is the covariance of a Gaussian tree recursion with root variance one, edge regression \(k\), and innovation variances \(1-k^2\). Hence
\[
K_U=(I-kS)^{-1}D^2(I-kS^*)^{-1},
\qquad \|D\|\le1.
\]
The finite geometric series and \(\sqrt b\,k<1\) prove SQ7. This Gaussian recursion is only a realization of the displayed covariance matrix; it does not replace the original overlap distribution.

### Controlling every original interior coordinate as well

Fix an interior vertex \(z\) of a square with terminals \(u,v\). Its original overlap regression is
\[
E[q_z\mid q_u,q_v]=\alpha_zq_u+\beta_zq_v,
\]
\[
\alpha_z=\frac{K_{zu}-kK_{zv}}{1-k^2},
\qquad
\beta_z=\frac{K_{zv}-kK_{zu}}{1-k^2}.
\tag{SQ8}
\]
Central symmetry of the original overlap makes a conditional mean depending on two binary coordinates an odd linear function. The coefficients follow by its two covariance equations.

Original spin GKS gives \(G_{zu}\ge G_{zv}G_{uv}\) and its counterpart with \(u,v\) exchanged. Squaring yields nonnegative coefficients in SQ8. Moreover the conditional mean at \(q_u=q_v=+1\) is at most one. Consequently
\[
\alpha_z,\beta_z\ge0,\qquad \alpha_z+\beta_z\le1.
\tag{SQ9}
\]
Define \(\varepsilon_z=q_z-\alpha_zq_u-\beta_zq_v\). It is uncorrelated with every backbone coordinate and with every overlap coordinate outside this square. One can see this directly from articulation factorization: for an outside vertex \(w\) on the \(u\)-side,
\[
K_{zw}=K_{zu}K_{uw},\qquad K_{vw}=kK_{uw},
\]
so SQ8 gives zero residual covariance; the \(v\)-side is identical. Every exterior component is on exactly one of those sides.

Residuals in distinct squares are therefore uncorrelated. Within one square their \(2\times2\) covariance matrix is positive semidefinite and has trace at most two, because regression cannot increase a coordinate's variance. It follows that the full original overlap covariance has the exact decomposition
\[
K=P K_U P^{\mathsf T}+\mathcal R,
\qquad
\|\mathcal R\|_{\rm op}\le2,
\tag{SQ10}
\]
where \(P\) is the identity on backbone rows and has row
\(\alpha_ze_u+\beta_ze_v\) for each interior coordinate. The matrix \(\mathcal R\) is block diagonal on square interiors and zero on backbone rows.

For every real vector \(z\) on \(U_R\), SQ9 gives
\[
(\alpha z_u+\beta z_v)^2
\le(\alpha+\beta)(\alpha z_u^2+\beta z_v^2)
\le z_u^2+z_v^2.
\]
There are two interior rows per incident square and at most \(b+1\) squares incident to a backbone vertex. Thus
\[
\|P\|_{\rm op}^2\le2b+3.
\]
Combining with SQ7 proves the full original bound
\[
\boxed{\quad
\|K\|_{\rm op}\le
M:=\frac{2b+3}{(1-\sqrt b\,k)^2}+2,
\quad\text{uniformly in }R.
\quad}
\tag{SQ11}
\]

## 3. A fixed all-coordinate original allocation

Use the same positive allocation at every original vertex:
\[
u_i=M^{-1/2}.
\]
Then, for every \(R\),
\[
\boxed{\quad D_uKD_u\preceq I.\quad}
\tag{SQ12}
\]
There are no zero observation weights and no depth-dependent allocation corrections. The model, all local couplings, the branching number, and the allocation value are fixed throughout the growing family.

For any \(t>0\), the actual experiment is
\[
Y_i(t)=\sqrt t\,u_iq_i+Z_i,
\qquad Z_i\stackrel{\rm iid}{\sim}N(0,1).
\tag{SQ13}
\]
Its posterior is the exact original overlap law tilted by the fields
\[
h_i=\sqrt t\,u_iY_i.
\]
Since every \(u_i>0\), every finite field vector is realized by a finite output vector. The actual output density is strictly positive everywhere.

## 4. Posterior amplification across arbitrary depth

First impose all interior overlap pins \(q_x=q_y=+1\) in every square. The original overlap density factors over the square blocks, up to constants, because the relative block records are independent under the original two-replica law. Each pinned block therefore supplies exactly the terminal factor in SQ2.

At every backbone vertex \(v\), add the overlap field
\[
h_v=-j\,\deg_{\mathcal T_R}(v).
\tag{SQ14}
\]
Each incident square contributes the opposite local field \(+j\). All induced fields cancel. The conditional posterior on the backbone is consequently the exact zero-field tree with edge correlation \(\widehat k\), not \(k\).

Let \(\mathcal L_R\) be its \(b^R\) leaves. For a free tree edge correlation \(s\), the constant-vector eigenvalue of the leaf covariance is
\[
\Lambda_R(s)
=1+(b-1)s^2\sum_{\ell=0}^{R-1}(bs^2)^\ell.
\tag{SQ15}
\]
Indeed, for one fixed leaf, there are \((b-1)b^{j-1}\) leaves at distance \(2j\), for \(1\le j\le R\). Symmetry makes all row sums equal.

The weighted conditional covariance therefore has leaf Rayleigh quotient
\[
\frac{\Lambda_R(\widehat k)}{M}
\ge\frac{b-1}{bM}(b\widehat k^2)^R
\longrightarrow\infty.
\tag{SQ16}
\]
This is a raw covariance statement: the backbone posterior has zero means after SQ14, so its covariance equals its correlation matrix. No normalization by a small conditional spin variance produces the divergence.

### The pins are attained as limits of actual finite Gaussian fields

For a fixed \(R\), replace all interior pins by a common finite positive field \(H\), retaining the backbone fields SQ14. As \(H\to+\infty\), the finite posterior converges to the pinned posterior just calculated. Its covariance matrix converges as well.

For every sufficiently large \(R\), choose a finite \(H_R\) so that the leaf Rayleigh quotient is at least half the value in SQ16. At every prescribed \(t>0\), this finite field vector is the actual Gaussian output
\(y_i=h_i/(\sqrt t\,u_i)\). Posterior covariance is continuous in \(y\), so the strict large-variance inequality holds in an open neighborhood of this output. That neighborhood has positive probability under the actual Gaussian output law.

Consequently, for every \(t>0\),
\[
\boxed{\quad
\underset{y}{\operatorname{ess\,sup}}\,
\left\|\operatorname{Cov}(D_uq\mid Y(t)=y)\right\|_{\rm op}
\ge\frac{\Lambda_R(\widehat k)}{2M}
\longrightarrow\infty.
\quad}
\tag{SQ17}
\]
Thus no fixed depth-independent constant \(C\) can replace the identity in QP1 for every original admissible allocation on this bounded-size square-block class. Restricting to any fixed positive observation time, however small, does not remove the pointwise obstruction. Multiplying all allocations by one fixed nonzero factor also leaves an unbounded sequence.

The probability of the neighborhoods used here is not claimed to stay bounded below as depth grows. SQ17 is an obstruction to uniform pointwise, or essential-supremum, posterior control.

## 5. The original positive source has nonvanishing signal

The covariance obstruction can be placed in a source experiment with a growing original collective mode and a paid initial signal floor. Take the original positive source
\[
X_R=\sum_{x\in\mathcal L_R}\sigma_x,
\qquad C_R=EX_R^2.
\]
All its moments are the same as in the original backbone spin tree, because that marginal is exact. With \(g^2=k\),
\[
EX_R\sigma_{\rm root}=(bg)^R,\qquad
C_R=b^R\Lambda_R(g).
\]
Since \(bk>1\), put
\[
D=\frac{(b-1)k}{bk-1}>1.
\]
Formula SQ15 gives
\(\Lambda_R(g)=D(bk)^R+(1-D)\le D(bk)^R\). Thus
\[
h_{{\rm root},R}
:=\frac{(EX_R\sigma_{\rm root})^2}{C_R}
\ge\frac1D.
\]
For the same all-coordinate allocation SQ12, the original signal satisfies
\[
\boxed{\quad
A_R=C_R^{-2}\sum_i u_i^2(EX_R\sigma_i)^4
\ge\frac1{MD^2}>0.
\quad}
\tag{SQ18}
\]
At the same time,
\[
\|G_R\|_{\rm op}\ge\Lambda_R(g)
\ge\frac{b-1}{b}(bk)^R\longrightarrow\infty.
\tag{SQ19}
\]
The prior overlap covariance remains bounded by SQ11, while the original spin covariance has a growing collective mode. Neither a vanishing original signal nor a vanishing observation allocation explains SQ17.

This source also has a nonvanishing individual root factor. A single-root overlap observation has no even response by replica-flip symmetry and provides its usual physical lower bound. Accordingly, this family is not a counterexample to a physical non-Gaussian estimate, to existence of another useful observation, or to a source-specific positive Gaussian window.

## 6. What the obstruction does and does not exclude

The result excludes a uniform all-field covariance factor based only on bounded local block size, bounded original coupling, bounded graph degree, bounded original overlap covariance, and original allocation admissibility. All those properties hold simultaneously in the explicit family.

In particular a local square likelihood ratio or a local increase from \(k\) to \(\widehat k\) cannot be paid only once and then treated as harmless along a branching block tree. The conditional block factors can all be simultaneously selected, their induced fields canceled, and their stronger transmissions multiplied across depth. A global bounded-total-coupling comparison such as DP is not contradicted: the total added cycle coupling grows with this family.

There remains an averaged possibility. The ordinary total-covariance identity always gives
\[
E[\operatorname{Cov}(D_uq\mid Y)]
\preceq\operatorname{Cov}(D_uq)\preceq I.
\tag{SQ20}
\]
Thus the unweighted averaged posterior matrix stays controlled even in this example. What QP's conditional Bessel step needs is control of its covariance with the source-dependent conditional variance; SQ20 alone does not supply that weighted estimate. The essential-supremum divergence does not imply failure of an averaged quadratic even-response bound.

Nor does SQ17 concern an experiment that observes only the backbone overlap. That marginal is a genuine overlap tree with parameter \(k\); fields only on those observed coordinates preserve the forest covariance budget. The companion [overlap-block-23.md](overlap-block-23.md), BO8–BO12, combines the existing SD source-projection and residual-variance identities with FC and QP to pay a finite Gaussian window for the same original interior source with that backbone-only observation. Here every original interior coordinate is observed with a fixed positive weight.

The prior BI complete-record source theorem applies to these square blocks and gives a uniform \(N_X/F_X\) constant, since all block parameters are fixed. SQ17 shows why a full scalar source-variance certificate plus prior covariance admissibility does not automatically provide QP1. The extra conditional covariance input is substantive even on this controlled nontriangle class.

## 7. Provenance and remaining scope

The local square weights and first covariance increase are DP20–DP23 of [overlap-perturbation-22.md](overlap-perturbation-22.md). The present manuscript adds exact field cancellation, simultaneous realization over an arbitrary-depth branching family, the full prior covariance decomposition, one fixed positive all-coordinate allocation, the growing posterior eigenvalue, and the same original positive-source signal floor. These are new consequences, not an independent recheck of the previous local certificate.

The product of relative block records and exact backbone spin marginal are BT10–BT11 of [overlap-block-18.md](overlap-block-18.md). The complete interior-source bound and its quantitative floors are BI1–BI18 of [overlap-block-22.md](overlap-block-22.md). QP1 and QP10–QP12 in [retained-response-22.md](retained-response-22.md) state the actual posterior hypothesis and the separate parity/physical interface being delimited here. The triangular exact-extension mechanism in VS18–VS22 of [overlap-signal-22.md](overlap-signal-22.md) is not affected.

The source-block and forest-window contributors independently identified the square-block amplification during exploration. The forest-window contributor suggested the simultaneous subcritical-prior/supercritical-posterior branching choice and a whole-covariance regression estimate. The source-block contributor developed the exact parameter family, sharper regression bound, finite Gaussian realization, and the retained original source-signal calculation. This is shared theorem development. No numerical scan or independent audit was performed.

The original fixed critical cubic model is not this branching block family. No negative conclusion about its non-Gaussian scaling limit, fixed pure-power normalization, full real-spacing convergence, Schwartz moments, OS structure, or Möbius/SCT covariance follows. The next relevant alternative is a source-weighted averaged posterior estimate or an explicitly chosen coarser observation whose signal and even variance are both paid.
