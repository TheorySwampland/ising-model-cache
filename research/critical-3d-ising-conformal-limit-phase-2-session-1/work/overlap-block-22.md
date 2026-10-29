# Complete interior-source transfer on a two-terminal block forest

Twenty-third exploration batch for phase-2-session-1. Date: 2026-10-28 (America/Los_Angeles). Starting remote main: 7650dbc0ddb3a30da3bbbcfeb27668dcecea7990. Root AGENTS.md and the unit ENTRY.md were read in full. This is author theorem development in the continuing exploration, without an independent audit or a literature-priority claim.

The previous BT theorem retains every block-interior overlap but restricts the source to the backbone. SD allows all interior sources but observes only the backbone overlap. The present theorem restores both the interior source and the complete original overlap, uniformly in the number and depth of active two-terminal blocks, under two quantitative hypotheses on those active blocks. It does not require source concentration into finitely many blocks.

The new ingredient is an exact product formula for four-mark overlap coefficients across a block forest. Moving an interior mark to a chosen terminal changes exactly one local factor. A quartet therefore pays at most four local factors, regardless of the distance between its marks. This uses an entrywise comparison between two different source placements in the same full experiment. It does not assert the false pointwise comparison of an overlap kernel with the physical fourth-cumulant kernel along a long path.

## 1. Original graph, projection, and paid hypothesis

Let \(\mathcal T=(U,E_0)\) be a finite backbone forest. Replace each edge \(e=(u_e,v_e)\) by a finite free zero-field ferromagnetic pair-Ising block \(H_e\), with those two terminals. Interiors are disjoint, contain no other backbone vertices, and have no edges to other blocks. A block may have arbitrarily many vertices and cycles. All couplings are finite and nonnegative.

We state the proof on each positive-coupling connected component. A block with zero terminal correlation can first be separated into its disconnected positive-coupling pieces. The theorem below assumes that every source-bearing interior piece belongs to a block with positive terminal correlation and satisfies the displayed projection condition.

The original source may occupy the entire graph:
\[
X=\sum_{x\in V}w_x\sigma_x,\qquad w_x\ge0.
\]
Write, for any source \(Y\) on this same original graph,
\[
F_Y=-\tfrac12\kappa_4(Y),\qquad
N_Y=E[E(YY'\mid q)^2],\qquad q=\sigma\tau.
\tag{BI1}
\]
Every overlap coordinate is observed, including all block interiors.

For the standalone original block put
\[
\theta_e=G^e_{u_ev_e}>0,\qquad
b_e(q_e)=E_e[\sigma_{u_e}\sigma_{v_e}\mid q_e],\qquad
\widehat\theta_e=E_e[b_e^2]/\theta_e.
\]
Use the inherited BT constant
\[
L_{\rm tr}=\max\left\{1,\max_e
\frac{(1+\widehat\theta_e)(1-\theta_e)}
     {(1-\widehat\theta_e)(1+\theta_e)}
\right\}<\infty.
\tag{BI2}
\]
For finite connected blocks \(\widehat\theta_e<1\). A uniform incident-coupling-mass cap \(B\) at at least one terminal of each block gives \(L_{\rm tr}\le e^{4B}\), by BT7–BT12. The backbone degree and total coupling mass over all blocks need not be bounded.

For \(x\in H_e\setminus\{u_e,v_e\}\), define the original positive regression coefficients
\[
a_x=\frac{G^e_{xu_e}-\theta_eG^e_{xv_e}}{1-\theta_e^2},
\qquad
c_x=\frac{G^e_{xv_e}-\theta_eG^e_{xu_e}}{1-\theta_e^2}.
\tag{BI3}
\]
The exact conditional mean is
\[
E[\sigma_x\mid\sigma_U]=a_x\sigma_{u_e}+c_x\sigma_{v_e},
\qquad a_x,c_x\ge0,\quad a_x+c_x\le1.
\tag{BI4}
\]
The block Markov property gives dependence on only its two terminals. Spin-flip symmetry makes the conditional mean linear. GKS gives the nonnegative numerators in BI3, and the conditional mean at aligned positive terminals gives the upper bound on their sum. Its exact original marginal is the standalone block law, because every exterior component attaches to that block through only one of its terminals.

A block is called active here if it contains an interior vertex with positive source weight. Assume constants \(\theta_0,\lambda_0\in(0,1]\) such that
\[
\theta_e\ge\theta_0\quad\text{on every active block},
\]
and, at every positive-weight interior source site, choose a terminal \(p(x)\in\{u_e,v_e\}\) whose coefficient in BI4 is at least \(\lambda_0\). For a backbone site put \(p(x)=x\), with coefficient one. Denote the chosen coefficient by \(\lambda_x\), so
\[
\lambda_x\ge\lambda_0\quad(w_x>0).
\tag{BI5}
\]
The terminal-correlation lower bound is needed only on active blocks. Source-free transmitting blocks can have arbitrarily small positive terminal correlations.

The conditions are quantitative and concern the original block law. A useful sufficient source-to-terminal hypothesis is
\[
\max\{G^e_{xu_e},G^e_{xv_e}\}\ge g_0>0
\quad\text{at every positive-weight interior source site}.
\]
Indeed GKS gives \(G^e_{xv_e}\ge\theta_eG^e_{xu_e}\), and its counterpart with the terminals exchanged. Hence
\[
a_x+c_x=\frac{G^e_{xu_e}+G^e_{xv_e}}{1+\theta_e}
\ge\max\{G^e_{xu_e},G^e_{xv_e}\},
\tag{BI6}
\]
so choosing the larger regression coefficient permits \(\lambda_0=g_0/2\).

## 2. The complete-record theorem

Define the terminal-relocated source
\[
W=\sum_xw_x\sigma_{p(x)}
\]
and the actual conditional projection
\[
Z=E[X\mid\sigma_U]
=\sum_{i\in U}w_i\sigma_i+
\sum_{e}\sum_{x\in H_e^\circ}
w_x(a_x\sigma_{u_e}+c_x\sigma_{v_e}).
\tag{BI7}
\]
The source \(W\) is an auxiliary observable on the same original graph. It is not substituted for \(X\) in the stated conclusion.

### Theorem BI-A

Under BI2 and BI5,
\[
\boxed{\quad
N_X\le L_{\rm int}F_X,\qquad
L_{\rm int}=L_{\rm tr}\theta_0^{-8}\lambda_0^{-4}.
\quad}
\tag{BI8}
\]
The bound is independent of block count, depth, source support size, source weights, and the whole-graph covariance operator.

There is also a complete mixed certificate at every backbone root \(u\in U\). Define
\[
A_u^X(q)=E[X\sigma_u\mid q],\qquad
k_u(X)=E[q_uE(XX'\mid q)A_u^X(q)],\qquad
\mathcal T_u(X)=-\kappa_4(X,X,X,\sigma_u).
\]
Then
\[
\boxed{\quad
0\le k_u(X)\le\frac{L_{\rm tr}}2
\theta_0^{-6}\lambda_0^{-3}\mathcal T_u(X),
\qquad u\in U.
\quad}
\tag{BI9}
\]
This mixed assertion is restricted to retained backbone roots. No derivative of the scalar physical projection inequality is used to claim the same statement at arbitrary interior roots.

## 3. Exact factorization of the four-mark overlap coefficient

For any original vertices \(a,b\), let
\[
B_{ab}(q)=E[\sigma_a\sigma_b\mid q],\qquad
\rho_{ab}(q)=q_aB_{ab}(q),\qquad
R^{ab}_{cd}=E[\rho_{ab}\rho_{cd}].
\]
For a block \(H_e\), define \(\pi_e(x)\) as follows: it is \(x\) if \(x\in H_e\); otherwise it is the unique terminal through which the component containing \(x\) attaches to \(H_e\). An exterior vertex has a unique such terminal because the block-incidence graph is a tree.

At fixed complete overlap, the original first replica is a free zero-field ferromagnet on the equal-overlap induced domains, with doubled original couplings. Conditional correlations factor at articulation vertices, since an attached zero-field component has a partition factor independent of its single boundary spin. Therefore
\[
B_{ab}(q)=\prod_e B^e_{\pi_e(a)\pi_e(b)}(q_e).
\]
The factors with identical two marks are one. Along the same block-incidence path,
\[
q_aq_c=\prod_e q_{\pi_e(a)}q_{\pi_e(c)}.
\tag{BI10}
\]
The second equality is a telescoping identity. A block off the path from \(a\) to \(c\) has identical retracted marks and contributes one.

Orient the backbone from a root. The relative block overlap records
\(\zeta_e=(q_xq_{u_e})_{x\in H_e}\) are independent under the original two-replica law, exactly as in BT10–BT11. Every local factor in BI10 and in the product of its two \(B\)'s is invariant under global overlap flip in its block, hence is a function of \(\zeta_e\). Consequently
\[
\boxed{\quad
R^{ab}_{cd}
=\prod_e
R_e^{\,\pi_e(a)\pi_e(b)}{}_{\pi_e(c)\pi_e(d)}.
\quad}
\tag{BI11}
\]
Here \(R_e\) is the standalone block's complete-record four-mark coefficient, with the actual block law and its full interior record.

For completeness, each local coefficient belongs to \([0,1]\). The upper bound follows from \(|\rho_{xy}|\le1\). For nonnegativity, the actual overlap law is lattice-FKG and each \(\rho_{xy}\) is increasing in every overlap coordinate, including marked coordinates. Within the plus domain it is a positive doubled-domain correlation increasing under domain enlargement; within the minus domain it is its negative and increases as that domain shrinks; it is zero for unlike marked signs. A marked-coordinate flip crosses only from a nonpositive value to zero or from zero to a nonnegative value. Original replica independence gives \(E\rho_{xy}=0\). Thus association proves \(E[\rho_{xy}\rho_{zw}]\ge0\). This is precisely the general UM12 input, applied locally.

No signed fixed-mark matrix order is inferred from BI11. It is an exact scalar factorization, followed by an entrywise sign statement.

## 4. Moving marks changes only their containing blocks

Take \(a,b,c,d\) in the positive-source support, and replace them by \(\bar a=p(a),\bar b=p(b),\bar c=p(c),\bar d=p(d)\). For the mixed assertion, one mark can instead be any backbone root. If an interior mark \(x\) lies in block \(e\), then for every other block \(f\ne e\),
\[
\pi_f(x)=\pi_f(p(x)).
\]
Both vertices enter \(H_f\) through the same terminal. Thus the factors in BI11 change only for blocks containing at least one interior mark. There are at most four such blocks, including repeated marks.

In a changed block, all four relocated/retracted marks lie in its two terminals \(u,v\). Its possible local coefficients are
\[
1,\qquad \theta_e,\qquad\theta_e^2,\qquad E_e[b_e^2].
\tag{BI12}
\]
Indeed all four equal gives one; a three-versus-one multiplicity gives
\(E[q_u\rho_{uv}]=Eb_e=\theta_e\); with two marks at each terminal, the same-terminal pairing gives \(E[q_uq_v]=\theta_e^2\), while a crossing pairing gives \(Eb_e^2\). Jensen gives \(Eb_e^2\ge\theta_e^2\). Hence every mapped factor is at least \(\theta_e^2\ge\theta_0^2\), whereas its original local factor is at most one.

All unaffected factors are nonnegative and equal in the two products. Therefore
\[
\boxed{\quad
R^{ab}_{cd}
\le\theta_0^{-8}
R^{\,p(a)p(b)}{}_{p(c)p(d)}.
\quad}
\tag{BI13}
\]
More precisely the factor is
\(\prod_{e\in\mathcal E(a,b,c,d)}\theta_e^{-2}\), where \(\mathcal E\) is the set of distinct source-mark-containing blocks whose local factor changes. BI13 is only the uniform version.

If one of the marks is a backbone root \(u\), that mark is unchanged and at most three blocks change. The corresponding coefficient comparison has factor \(\theta_0^{-6}\).

Contracting the four-mark inequality with the original nonnegative source weights gives
\[
N_X\le\theta_0^{-8}N_W.
\]
For a fixed backbone root, contracting the three source marks gives
\[
k_u(X)\le\theta_0^{-6}k_u(W).
\tag{BI14}
\]
Every quantity on both sides is computed with the same complete original overlap. Positivity is needed for the source contraction, and is explicitly available.

## 5. The physical source comparison and proof of the theorem

The exact positive conditional projection in BI7 satisfies
\[
Z-\lambda_0W\quad\text{has nonnegative source coefficients}.
\]
SD27 applies to \(Z=E[X\mid\sigma_U]\). With \(H=X-Z\) and
\(D(H,H;A,B)=-\kappa_4(H,H,A,B)\), it gives
\[
\begin{aligned}
F_X-F_Z
={}&\tfrac32D(H,H;Z,Z)+D(H,H;X,Z)\\
&+\tfrac12D(H,H;X,X)\ge0.
\end{aligned}
\]
This is the inherited application of fixed-pair physical cumulant positivity: \(H\) may be signed, while the two marked sources in each term are nonnegative. Repeated-label Lebowitz also makes every coefficient of \(F\) nonnegative. It follows that
\[
\boxed{\quad F_X\ge F_Z\ge\lambda_0^4F_W.\quad}
\tag{BI15}
\]

The BT full-record theorem applies to \(W\), since its source is supported on the backbone while all original interior observations remain present:
\[
N_W\le L_{\rm tr}F_W,\qquad
k_u(W)\le\tfrac12 L_{\rm tr}\mathcal T_u(W)\quad(u\in U).
\]
Combining with BI14 and BI15 proves BI8.

For the mixed assertion, use the separately proved retained-root physical projection monotonicity SD28:
\(\mathcal T_u(X)\ge\mathcal T_u(Z)\) for \(u\in U\). The positive-source cubic \(\mathcal T_u\) has nonnegative coefficients by repeated-label Lebowitz. Hence
\[
\mathcal T_u(X)\ge\mathcal T_u(Z)
\ge\lambda_0^3\mathcal T_u(W).
\tag{BI16}
\]
Together with the second BI14 estimate and the BT rooted bound, this proves BI9. A physical source projection and a full-record source relocation are distinct operations here, and both payments are retained.

## 6. Explicit graph family and response consequence

Take an arbitrary-depth, arbitrarily branching backbone forest. Replace any of its edges by a simple cycle of length at most \(m_0\), with two distinct chosen terminals, and permit source at every cycle vertex. No other cycle vertex is used to attach another block. Suppose every cycle edge has coupling in \([j_0,J_*]\), where \(0<j_0\le J_*<\infty\). Single-edge transmitting blocks can also be present with their own uniform upper cap.

Put \(d_0=\lfloor m_0/2\rfloor\) and \(g_0=(\tanh j_0)^{d_0}\). Every pair of cycle vertices has a cycle path of at most \(d_0\) edges. GKS under adding the remaining edges gives \(G_{xy}\ge g_0\). Therefore active blocks have \(\theta_e\ge g_0\), and BI6 permits \(\lambda_0=g_0/2\). Each cycle terminal has block incident coupling mass at most \(2J_*\). When this also dominates the single-edge caps,
\[
\boxed{\quad
L_{\rm int}\le16e^{8J_*}g_0^{-12}.
\quad}
\tag{BI17}
\]
This is a uniform complete-record, arbitrary-positive-source theorem for source-bearing cycles of lengths greater than three at arbitrarily many levels. The number of active cycles is unrestricted. It extends beyond the finite-active-block hypothesis BC2–BC5 and the pendant-source geometry BD; it does not allow a cycle to have three or more distinct attachment vertices.

The abstract theorem is broader than bounded-length cycles. It permits arbitrarily large or highly cyclic active blocks when the terminal correlation and source-to-terminal regression floors remain uniform and BI2 is controlled. Source-free blocks can be arbitrarily long and need no lower terminal-correlation floor. These are actual block-law hypotheses; local bounded couplings alone do not imply them for growing active blocks.

For \(C_X=EX^2>0\), \(\delta_X=F_X/C_X^2\), and the full conditional second moment \(M_X=E[X^2\mid q]\), the exact physical identity gives
\[
\operatorname{Var}(M_X/C_X)
\le(L_{\rm int}-1)\delta_X.
\]
The universal UM4 consequence controls every original query root, including interior roots:
\[
\boxed{\quad
\max_x E[E(X\sigma_x\mid q)^4]
\le\tfrac12(3L_{\rm int}-1)F_X.
\quad}
\tag{BI18}
\]
The backbone mixed certificate BI9 similarly gives UM8's second-moment consequence there. Arbitrary partial-coordinate and actual Gaussian records inherit the full scalar upper bound by conditional projection, but no fixed positive-time odd-minus-even contrast is asserted solely from this manuscript.

## 7. Exact boundary and provenance

The argument retains all complete interior records, and the final bound concerns the original source \(X\). The auxiliary \(W\) is paid through a true positive conditional projection \(Z\); merely identifying \(W\) with the source would lose BI15. The two source-geometry floors in BI5 are substantive. They can degenerate on a long active cycle with a source far from both terminals, so this result does not establish a bound uniform over unrestricted longer-cycle cactus graphs.

Nor is there a universal pointwise comparison \(R^{ab}_{cd}\le C[-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)]/2\) hidden in the proof. On a constant-coupling path of length \(\ell\), choosing \(c=a,d=b\) at opposite endpoints gives \(R^{ab}_{ab}=(\theta\kappa)^\ell\) and the physical coefficient \(\theta^{2\ell}\), where \(\kappa=\tanh(2J)>\theta\). Their ratio grows exponentially. BI13 instead moves marks inside at most four blocks and uses the existing global BT matrix comparison after contraction. Thus path length is paid by BT's precision argument, not by multiplying the physical-kernel comparison along blocks.

The complete-record BT theorem, independence of relative block records, endpoint transfer moments and terminal-mass cap are BT2–BT16 in [overlap-block-18.md](overlap-block-18.md); their full needed derivation was read in this continuation. The positive conditional source projection and physical inequalities are SD26–SD29 in [overlap-projection-20.md](overlap-projection-20.md), retaining the frozen Phase 1 fixed-pair cumulant provenance recorded there. UM12 in [overlap-moment-21.md](overlap-moment-21.md) supplies local nonnegative overlap coefficients, and UM4/UM8 supply the moment consequences. The exact source-leaf result LD and active-source concentration result BC are preceding complementary results, not inputs that already cover BI8.

The source-block contributor developed BI10–BI14 and their combination with the existing physical projection and BT theorem. The root contributor helped select the complete-interior two-terminal target while the other continuations pursued actual Gaussian windows and source-signal comparisons. These are coordinated exploration contributions, with no independent audit or numerical scan.

The fixed critical cubic graph lacks this two-terminal block-forest geometry. Its uniform conditional observation bound, all-scale compact-source signal floor, fixed pure-power normalization, full real-spacing field convergence, complete Schwartz moment convergence, OS structure, and full Möbius/SCT covariance remain separate open obligations.
