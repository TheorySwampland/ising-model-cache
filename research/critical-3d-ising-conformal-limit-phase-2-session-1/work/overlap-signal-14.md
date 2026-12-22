# FKG-preserving linear Gaussian observation and its signal cost

Fifteenth exploration batch for phase-2-session-1, based on `main@05897c0494ea356df13b8359859bce37649d4ac5`. The unit `ENTRY.md` was reread in full. Date: 2026-10-28 (America/Los_Angeles). Author-level derivation; no independent review. CM1–CM27 are the signal contributor's development; NC1–NC8 are the coordinator's new finite-time certificate.

## 1. Outcome

The coordinate Gaussian channel admits a larger class preserving the actual allocation posterior's FKG property. Here FKG preservation means preserving the lattice condition (MTP2), not merely assuming association. A linear Gaussian experiment has this property for every such prior and every time precisely when its Gram matrix is positive semidefinite with nonpositive off-diagonal entries. Such a matrix is a nonnegative sum of singleton and weighted pair-contrast observation matrices. This classification is elementary and includes singular Gram matrices.

The original Ising source obeys a further constraint: `h_i>=K_ij h_j`, where `h_i=g_i^2/C` and `K=G o G`. Consequently, a single pair contrast never has more normalized initial signal than its best endpoint. Summing the exact contrast decomposition gives

\[
\boxed{h^TPh\le\|h\|_\infty^2\operatorname{tr}(PK)
\le\operatorname{rank}(P)\|h\|_\infty^2}
\tag{CM1}
\]

under the normalized channel covariance condition. For a fixed compact positive source at scale `R`, this forces rank at least order `R^2` for positive signal. In the previous batch's actual signal-collapse branch, the necessary rank is `R^{3-o(1)}`. Thus a few collective Gaussian contrasts cannot avoid that branch's signal loss, regardless of observation distances or coefficients.

The larger channel class does not inherit the nonnegative monotone deficit flow of the coordinate channel. Its posterior remains FKG and gives the upper comparison with the physical deficit, but its observed odd-minus-even difference can decrease and can be negative. Section 7 proves this with an exact original two-spin source and an explicit finite-time bound.

The unrestricted comparison between the optimal Z-matrix initial signal and the diagonal cone capacity remains open in the cubic model. A complete no-gain theorem is proved below on finite Ising trees, including arbitrary observed subsets and arbitrary positive sources. The exact inverse-positivity criterion and what is still needed on the original lattice are retained explicitly.

## 2. General Gaussian channel and exact posterior

Let `I` be finite. In the original two-replica experiment set

\[
q_i=\sigma_i\tau_i,\quad K_{ij}=E q_iq_j=G_{ij}^2,
\quad h_i=E[(XX'/C)q_i]=g_i^2/C.
\tag{CM2}
\]

Consider any real matrix `B` with columns indexed by `I`, and independent standard Gaussian noise in its row space:

\[
Y_t=\sqrt t\,Bq+Z,\qquad P=B^TB\succeq0.
\tag{CM3}
\]

Equivalently one can use the sufficient Brownian experiment `O_t=tBq+W_t`. The exact posterior on the original full allocation is

\[
\mu_t(dq)\propto
\exp\{q^TB^TO_t-\tfrac t2q^TPq\}\,\mu(dq).
\tag{CM4}
\]

The diagonal of the quadratic term is constant because `q_i^2=1`; the off-diagonal part is the pair interaction `-t sum_{i<j}P_ij q_iq_j`. The linear field is arbitrary and does not affect the FKG lattice condition.

### Universal preservation criterion

If `P_ij<=0` for distinct sites, multiplication by CM4 preserves every FKG prior: the extra pair interaction is ferromagnetic. This applies to the actual allocation law, even though that law is not itself a pair-Ising law.

Conversely, if some `P_ij>0`, start with the allocation of independent original spins, a legitimate zero-coupling ferromagnetic model. The posterior conditional pair log-odds difference at `i,j` is `-4tP_ij<0`; the external field and all other coordinates cancel from that elementary lattice inequality. Hence the posterior is not FKG for any positive `t`.

Thus

\[
\boxed{P\succeq0,\quad P_{ij}\le0\ (i\ne j)}
\tag{CM5}
\]

is necessary and sufficient for universal preservation over all such priors and all times. Necessity is not asserted for the one fixed nonproduct cubic allocation at one bounded time interval; its own lattice-inequality slack might permit additional channels.

A rank-one matrix `P=bb^T` satisfying CM5 has at most one positive and one negative nonzero coordinate in `b`. Thus one scalar universally preserving measurement is a singleton or an opposite-sign pair contrast. If `B` is entrywise nonnegative, CM5 forces `P` to be diagonal: no row can contain two positive coordinates. Nonnegative block sums therefore do not create a new universally preserving class.

The elementary quadratic FKG criterion is also consistent with Proposition 3.6 of [Lauritzen--Uhler--Zwiernik, arXiv:1905.00516v3](https://arxiv.org/pdf/1905.00516), but the channel criterion above is proved directly from CM4 and does not import a covariance-inverse theorem.

## 3. Exact decomposition into coordinate and pair-contrast experiments

For every symmetric positive semidefinite Z-matrix `P`, there exists a vector `a>0` with `Pa>=0`. To see this, decompose according to the connected components of the graph `P_ij<0`. On each irreducible block, the eigenvector of its smallest eigenvalue is strictly positive by Perron--Frobenius applied to `cI-P`; that eigenvalue is nonnegative. An isolated zero block poses no problem. Combine those vectors.

Put

\[
c_{ij}=-P_{ij}a_i a_j\ge0,\qquad
d_i=(Pa)_i/a_i\ge0.
\tag{CM6}
\]

Direct comparison of diagonal and off-diagonal entries proves

\[
\boxed{
P=\sum_{i<j}c_{ij}
\left(\frac{e_i}{a_i}-\frac{e_j}{a_j}\right)
\left(\frac{e_i}{a_i}-\frac{e_j}{a_j}\right)^T
+\sum_i d_i e_i e_i^T.
}
\tag{CM7}
\]

This is valid for singular matrices as well. It gives a realization by independent Gaussian observations of `sqrt(c_ij)(q_i/a_i-q_j/a_j)` and `sqrt(d_i)q_i`.

Two Gaussian matrices with the same column Gram matrix give equivalent experiments after removing independent noise coordinates: their sufficient statistics have the same Gaussian mean and covariance, or equivalently an isometry identifies their column spaces. Therefore CM7 is an exact representation of the linear observation class, not merely a quadratic-form upper bound. It does not assert that the resulting posterior factors across the edges.

## 4. Initial signal, original GKS, and the rank obstruction

Normalize the Gaussian covariance by

\[
BKB^T\preceq I.
\tag{CM8}
\]

Equivalently `K^{1/2}PK^{1/2}<=I`; for the actual finite observation marginal, `K` is positive definite, so this is `0<=P<=K^{-1}`. Positive definiteness follows from full support of the finite allocation marginal: no nonzero linear combination of all sign vectors can vanish identically. Finite-energy positivity gives full support also in the prescribed infinite-volume state.

The exact linear projection of the odd source onto the output gives

\[
E r_t^2\ge
t h^TB^T(I+tBKB^T)^{-1}Bh
\ge\frac{t}{1+t}h^TPh.
\tag{CM9}
\]

The actual covariance `hh^T<=K` also implies `h^TPh<=1`. The issue here is whether the initial coefficient can remain positive at a macroscopic scale.

### A source constraint beyond covariance positivity

GKS applied with repeated labels gives

\[
G_{ix}\ge G_{ij}G_{jx}.
\tag{CM10}
\]

Multiply by the nonnegative original source weights and sum over `x`. Then `g_i>=G_ij g_j`; squaring and dividing by `C` gives

\[
\boxed{h_i\ge K_{ij}h_j,\qquad h_j\ge K_{ij}h_i.}
\tag{CM11}
\]

This uses the actual positive source. It is not a generic property of an arbitrary nonnegative vector `h` satisfying only `hh^T<=K`.

### One pair contrast cannot amplify its endpoint signal

For `alpha,beta>=0` and `rho=K_ij`, CM11 implies

\[
\boxed{
(\alpha h_i-\beta h_j)^2
\le\max\{h_i^2,h_j^2\}
(\alpha^2+\beta^2-2\rho\alpha\beta).
}
\tag{CM12}
\]

For example, if `h_i>=h_j>0`, put `s=h_j/h_i`. Then `rho<=s<=1`, and subtracting the left side divided by `h_i^2` from the quadratic factor on the right leaves
`(1-s^2)beta^2+2(s-rho)alpha beta>=0`. Zero cases follow directly, and the opposite ordering is obtained by exchange of labels. The parenthesized factor is exactly the original variance of `alpha q_i-beta q_j`.

Apply CM12 to every contrast row in CM7 and the obvious singleton inequality to its diagonal rows. Their original variances sum to `tr(PK)`. Therefore

\[
h^TPh\le\|h\|_\infty^2\operatorname{tr}(PK).
\tag{CM13}
\]

All eigenvalues of `K^{1/2}PK^{1/2}` are in `[0,1]` under CM8; their number of nonzero values is `rank(P)`. This proves CM1.

### Compact-source consequence in the original cubic state

The preceding batch established, for every fixed nonzero `f>=0` in `C_c^infty`, unchanged positive amplitude, and all sufficiently large real `R`,

\[
\sup_{i\in\mathbb Z^3}h_{R,i}\le C_f\chi_R/R^3\le C_f/R.
\tag{CM14}
\]

It follows for every channel CM5--CM8, with arbitrary finite observation set anywhere, that

\[
\boxed{
h_R^TP_Rh_R
\le C_f\operatorname{rank}(P_R)\frac{\chi_R^2}{R^6}
\le C_f\frac{\operatorname{rank}(P_R)}{R^2}.
}
\tag{CM15}
\]

A fixed positive initial signal therefore requires at least order `R^2` effective independent Gaussian coordinates. In the established signal-collapse branch, `chi_R=R^{3/2+o(1)}`, so the sharper statement is

\[
h_R^TP_Rh_R\le\operatorname{rank}(P_R)R^{-3+o(1)}.
\tag{CM16}
\]

Every family with `rank(P_R)<=R^{3-epsilon}` for a fixed `epsilon>0` then has vanishing initial signal. Positive signal requires `rank(P_R)>=R^{3-o(1)}`. This excludes a subvolume polynomial number of collective contrasts as an escape in that branch; it does not exclude sufficiently high-rank channels.

## 5. What remains of the physical comparison

Retain the original full-allocation densities `f` increasing and `g` decreasing, with `m=(f+g)/2` and `r=(f-g)/2`. Since CM5 preserves posterior FKG,

\[
\delta-\delta_t=-E\operatorname{Cov}_t(f,g)\ge0,
\qquad
\delta_t=E r_t^2-\operatorname{Var}(m_t).
\tag{CM17}
\]

This remains a valid upper comparison of the observed difference with the original physical deficit. The observation does not change the original source.

However the exact filtering derivative is

\[
\delta_t'=-E[c_f(t)^TPc_g(t)],\qquad
c_f(t)=\operatorname{Cov}_t(f,q),\quad
c_g(t)=\operatorname{Cov}_t(g,q).
\tag{CM18}
\]

FKG gives `c_f>=0` and `c_g<=0` coordinatewise. For a diagonal nonnegative `P` this proves the old monotonicity; for a Z-matrix with negative off-diagonal entries it does not determine the sign of CM18. At zero time the original parity identities still give `c_f(0)=h` and `c_g(0)=-h`, hence

\[
\delta_0'=h^TPh\ge0.
\tag{CM19}
\]

A positive initial signal therefore survives as an infinitesimal statement but does not pay any uniform positive-time remainder. The coordinate Gaussian/reveal comparison from the previous batch does not apply to these coupled pair-contrast likelihoods. No full-time monotonicity, nonnegative observed difference, or source-sensitive even-response estimate is imported.

## 6. Exact optimization boundary and a complete tree no-gain theorem

For a fixed finite observation set define

\[
\mathcal A_Z=\sup\{h^TPh:0\preceq P\preceq K^{-1},\ P_{ij}\le0\ (i\ne j)\},
\qquad\mathcal A_{\mathrm{signed}}=h^TK^{-1}h.
\tag{CM20}
\]

The established diagonal cone capacity obeys

\[
\mathcal A_{\mathrm{diag}}\le\mathcal A_Z
\le\mathcal A_{\mathrm{signed}}\le1.
\tag{CM21}
\]

If `K^{-1}h>=0`, the diagonal cone formula already gives
`A_diag=h^TK^{-1}h`; hence equality holds throughout CM21. In that case even unrestricted linear Gaussian Gram matrices cannot improve the normalized initial coefficient.

Conversely, if `K^{-1}` is itself a Z-matrix and `K^{-1}h` has a negative coordinate, then `P=K^{-1}` is feasible for `A_Z`, and the strict projection gap gives
`A_Z=A_signed>A_diag`. This is an exact algebraic criterion, not an assertion that it occurs in the cubic Ising state.

In particular the original GKS inequalities CM11 imply `K^{-1}h>=0` for any observation set of size at most two. The full comparison for many original cubic observations remains unpaid. It cannot be inferred by treating `h^TPh` as coordinatewise increasing in `h`, since Z-matrix quadratic forms have no such monotonicity.

### Tree theorem

Let the original finite zero-field ferromagnetic pair graph be a tree, with finite couplings and an arbitrary nonnegative source on its vertices. Then for every observed subset `I`,

\[
\boxed{(G_I\circ G_I)^{-1}h_I\ge0.}
\tag{CM22}
\]

Consequently the three signal optima in CM21 coincide, even if signed linear channels without FKG preservation are included in the initial-signal optimization.

**Full tree.** Write `rho_ij=tanh(J_ij)` on an edge. The tree Markov property gives `G_xy` as the product of edge `rho` along the unique path. Thus `K=G o G` is the tree correlation matrix with edge parameters `rho_ij^2`. Its inverse has

\[
(K^{-1})_{ij}=-\frac{\rho_{ij}^2}{1-\rho_{ij}^4}
\quad(ij\text{ an edge}),\qquad
(K^{-1})_{ii}=1+\sum_{j\sim i}\frac{\rho_{ij}^4}{1-\rho_{ij}^4},
\tag{CM23}
\]

and zero other off-diagonal entries. These formulas follow directly by multiplying with the path-product covariance; no general inverse-covariance sign theorem is used.

Let `S_{j->i}` be the nonnegative source sum in the branch beyond `j`, weighted by correlations from `j`. Set `a_j=rho_ij S_{j->i}`. The source correlations obey

\[
g_i=w_i+\sum_{j\sim i}a_j,\qquad
g_j=\rho_{ij}g_i+(1-\rho_{ij}^2)S_{j\to i}.
\tag{CM24}
\]

Substitute CM24 into CM23. The cancellation gives the positive formula

\[
\boxed{
(K^{-1}g^{\circ2})_i
=g_iw_i+\sum_{j\sim i}
\frac{1-\rho_{ij}^2}{1+\rho_{ij}^2}\,
a_j(g_i-a_j)\ge0.
}
\tag{CM25}
\]

Every factor is nonnegative because `g_i-a_j=w_i+sum_{k ne j}a_k`. Division by `C` proves CM22 for the full tree. Zero-coupling edges are harmless, and disconnected forests are treated componentwise.

**Observed subset.** Let `L=K^{-1}` on the full tree, partitioned into `I` and its complement `H`. The matrix `L` is positive definite and has nonpositive off-diagonal entries. Every principal block `L_HH` has nonnegative inverse: choose `c>||L_HH||op` and expand `(L_HH)^{-1}=c^{-1}sum_{n>=0}(I-L_HH/c)^n`, whose entries are nonnegative. Block multiplication then gives

\[
K_{II}^{-1}K_{IH}=-L_{IH}L_{HH}^{-1}\ge0.
\tag{CM26}
\]

Write `h=Kv` with `v=K^{-1}h>=0` supplied by CM25. Restricting to `I` and multiplying by `K_II^{-1}` yields

\[
K_{II}^{-1}h_I=v_I+(K_{II}^{-1}K_{IH})v_H\ge0.
\tag{CM27}
\]

This proves the theorem with arbitrary hidden vertices and arbitrary source locations on the tree. It is a structural boundary for the new channel class; it is not a replacement of the original cubic state by a tree, and no cubic no-gain theorem is claimed.

## 7. A ferromagnetic contrast channel can reverse the physical response

This section is a new root derivation. It concerns the wider Gram-matrix Gaussian class, not the original independent coordinate channels. A two-spin ferromagnet already shows why preserving posterior FKG is insufficient to preserve the monotone physical-deficit flow.

For a finite matrix \(B\), observe
\[
Y_t=\sqrt t\,Bq+Z,\qquad P=B^{\mathsf T}B\succeq0.
\]
The posterior density relative to the actual allocation is proportional to
\[
\exp\left\{\sqrt t\,q^{\mathsf T}B^{\mathsf T}Y_t
-\frac t2q^{\mathsf T}Pq\right\}.
\tag{NC1}
\]
When every off-diagonal \(P_{ij}\le0\), the second term adds nonnegative pair couplings in the allocation variables; the first is an arbitrary external field. The posterior is therefore FKG. With the original source densities \(f\uparrow\), \(g\downarrow\), this proves only
\[
D_P(t):=1-E[f_tg_t]
=Er_t^2-\operatorname{Var}(m_t)\le\delta_X.
\tag{NC2}
\]
Indeed \(\delta_X-D_P(t)=-E\operatorname{Cov}_t(f,g)\ge0\). The filtering derivative, with \(c_f=\operatorname{Cov}_t(f,q)\) and \(c_g=\operatorname{Cov}_t(g,q)\), is
\[
D_P'(t)=-E[c_f^{\mathsf T}Pc_g].
\tag{NC3}
\]
Although \(c_f\ge0\) and \(c_g\le0\) coordinatewise, the negative off-diagonal entries of \(P\) prevent a sign conclusion. At time zero, reflection gives \(c_f=h\), \(c_g=-h\), so \(D_P'(0)=h^{\mathsf T}Ph\ge0\). The example below has a strictly positive initial derivative and a strictly negative value at an explicit finite time.

### Exact original two-spin source

Take two zero-field ferromagnetic Ising spins with
\[
\rho=E\sigma_1\sigma_2=\tfrac12,
\qquad J=\operatorname{atanh}(\tfrac12)>0,
\qquad X=\sigma_1+\tfrac34\sigma_2.
\]
This is an original positive linear Ising source on a finite graph, with its two independent original replicas. Its constants are
\[
C=EX^2=\frac{37}{16},\qquad
h=\frac1{148}\begin{pmatrix}121\\100\end{pmatrix},
\qquad
K=\begin{pmatrix}1&1/4\\1/4&1\end{pmatrix}.
\tag{NC4}
\]
Choose the rank-one contrast channel
\[
B=\sqrt{\tfrac23}\,(1,-1),\qquad
P=\tfrac23\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
\]
It obeys the normalized spectral constraint: the only nonzero eigenvalue of \(K^{1/2}PK^{1/2}\) is
\((2/3)\,2(1-1/4)=1\). Its initial signal is strictly positive:
\[
A_P=h^{\mathsf T}Ph
=\frac{147}{10952}>0.
\tag{NC5}
\]
The physical channel is
\(Y_t=\sqrt{2t/3}\,(q_1-q_2)+Z\).
Its posterior adds the positive coupling \((2t/3)q_1q_2\); it is FKG at every observation outcome and every time.

Let \(d=q_1-q_2\in\{-2,0,2\}\), and denote the source conditional means given the noiseless contrast by \(m_d,r_d\). The original allocation marginal is
\[
P(q_1,q_2)=\tfrac14(1+\tfrac14q_1q_2).
\]
For a general two-spin source, the covariance coefficient in the even posterior is
\(c=G_{12}\operatorname{Cov}(X^2,\sigma_1\sigma_2)/C\).
Here \(c=9/37\), and direct binary conditioning gives
\[
\begin{array}{c|c|c|c}
d& P(d)&m_d&r_d\\ \hline
0&5/8&221/185&0\\
2&3/16&25/37&7/37\\
-2&3/16&25/37&-7/37
\end{array}
\tag{NC6}
\]
For instance, the two possible values of \(m\) are
\(1+c/(1+\rho^2)\) and \(1-c/(1-\rho^2)\).
The two equal-contrast configurations \(q=(+,+)\) and \((-,-)\) have opposite odd sources and equal prior mass, hence \(r_d=0\) when \(d=0\).

The limiting contrast certificate is therefore
\[
Er_d^2=\frac{147}{10952},\qquad
\operatorname{Var}(m_d)=\frac{432}{6845},
\]
\[
\boxed{D_P(\infty):=Er_d^2-\operatorname{Var}(m_d)
=-\frac{2721}{54760}<0.}
\tag{NC7}
\]
This is a limit of the same channel, not an unrelated posterior: conditional on \(d\), its output is Gaussian with the displayed mean, and \(m_t=E[m_d\mid Y_t]\), \(r_t=E[r_d\mid Y_t]\). As \(t\to\infty\), the three distinct contrast values are decoded with vanishing error.

### A certified finite negative time

At time \(t=12\), classify the three contrast means by the nearest mean, with decision thresholds \(\pm\sqrt{2t/3}\). Conditional on any of the three true values, the error probability is at most
\[
2\exp(-t/3)=2e^{-4}<\frac18,
\]
where the last strict inequality follows from \(e^4>1+4+4^2/2+4^3/6>16\). The range of \(m_d\) is \(96/185\). Optimality of conditional expectation under squared loss then gives
\[
E(m_d-m_{12})^2
\le(96/185)^2P(\text{decoder error})
<(96/185)^2/8.
\]
The exact projection decomposition is
\[
D_P(t)=D_P(\infty)-E(r_d-r_t)^2+E(m_d-m_t)^2.
\]
Consequently
\[
\boxed{
D_P(12)<-\frac{2721}{54760}
+\frac18\left(\frac{96}{185}\right)^2
=-\frac{4389}{273800}<0,
\quad D_P'(0)=\frac{147}{10952}>0.
}
\tag{NC8}
\]
Thus even a normalized, universally FKG-preserving contrast channel can have a nonmonotone physical response that becomes negative. A positive initial signal cannot be integrated by simply reusing GA8 or the coordinatewise erasure comparison. The root cause is the same off-diagonal Gram term visible in NC3.

This finite-graph result does not refute the original cubic coordinate-channel objective, its already proved nonnegative monotone flow, or any eventual non-Gaussian field limit. It establishes a precise price of enlarging the observation class: posterior FKG preserves the upper comparison to the physical deficit, but no longer supplies nonnegative observed gain or a two-sided erasure order. Any useful contrast-based extension must directly control its signed physical response.

## 8. Remaining original-model question

The new class is now concrete: a feasible PSD Z-matrix `P_R`, an exact original posterior with attractive added pair interactions, an odd projection lower bound, and a source-dependent rank constraint. In the previously proved coordinate-collapse branch, a successful alternative must involve nearly volume-order Gaussian rank, or leave the universally FKG-preserving class and pay the actual posterior by another argument.

Two distinct estimates remain. First, it is unknown here whether high-rank Z-matrix channels on the actual cubic model can yield a positive `h_R^TP_Rh_R` when the diagonal capacity collapses. The inverse-positivity condition in Section 6 identifies one sufficient no-gain mechanism, but it is proved only in the stated classes. Second, even a positive initial coefficient does not provide a scale-uniform positive-time difference; CM17--CM19 and the coordinator's obstruction require a new actual even-response estimate. Neither gap is replaced by a generic Gaussian covariance theorem or by the tree calculation.

## Source ledger

- [SG](overlap-signal-13.md), SG3–SG13 and SG24–SG30, supplies the exact diagonal cone capacity and the compact-source envelope. [SC/SX](signal-collapse-13.md), SC13–SC17 and SX1–SX21, supplies the proved conditional exponent statement in the signal-collapse branch. Neither a signal floor nor an unconditional exponent is imported here.
- The original source identities and the diagonal-channel nonnegative flow are the adopted [frozen GA manuscript](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md), GA1–GA9 and GA15–GA20. CM17–CM19 retain exactly what survives for a nondiagonal Gram matrix.
- Lauritzen–Uhler–Zwiernik, [Total positivity in exponential families with application to binary variables, arXiv:1905.00516v3](https://arxiv.org/html/1905.00516v3), Proposition 3.6, is the primary reference for the standard quadratic lattice-condition sign criterion. The decomposition, source-sensitive contrast estimate, tree source formula and explicit physical-response counterexample are proved above; no general Ising inverse-covariance sign theorem is assumed.
