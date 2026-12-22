# Normalized even response for arbitrary fixed observation blocks

Twentieth exploration batch for phase-2-session-1. Date: 2026-10-29 (UTC). Starting published main: 2b4400ed76ca5dc281ce0b6d05c7d4be92691549. Own preceding published batch: 63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d. The unit ENTRY.md was reread in full; the unchanged repository instructions and source boundaries remain in force. These are author derivations, without an independent review or a claim of literature priority.

This manuscript extends [retained-response-18.md](retained-response-18.md) from at most two observations per articulation branch to any fixed finite number. All even background moments in each block remain in its actual marginal. All higher source features are included. The original positive source, the original coordinatewise independent mask, and the shared output denominator are retained.

## Outcome

Let \(o\) be a vertex of an original finite free zero-field ferromagnet. After deleting \(o\), each connected component may contain at most \(m\) observed sites, where \(m<\infty\) is fixed; do not observe \(o\). The components themselves may be arbitrarily large and internally cyclic. Assume that the sum of original couplings incident to every observed site is at most a fixed \(\Lambda<\infty\). Source weights are arbitrary nonnegative weights on the whole graph.

For the original allocation \(D_uKD_u\preceq I\), \(K=G\circ G\), and the same independent mask \(p_i=su_i^2\), the actual even response satisfies
\[
\boxed{\quad
V^{\mathrm E}(su_i^2)
=\operatorname{Var}\bigl(E[X^2/C\mid J,q_J]\bigr)
\le L_{m,\Lambda}(s)s^2A,\qquad
A=\sum_i u_i^2g_i^4/C^2.
\quad}
\]
An explicit coefficient \(L_{m,\Lambda}(s)\), finite at zero, is given below. It is independent of the number and sizes of branches, the source amplitude and support, all internal cycle counts, and the full spin covariance norm. There is no within-block correlation lower bound.

The same original Gaussian experiment separately satisfies
\[
V^{\mathrm G}(t)\le L_{m,\Lambda}(t)t^2A,\qquad
\delta_t^{\mathrm G}\ge
\left(\frac{t}{1+t}-L_{m,\Lambda}(t)t^2\right)A.
\]
In particular, an explicit \(t_0=t_0(m,\Lambda)>0\) gives
\[
\boxed{\qquad
\delta_t^{\mathrm G}\ge\frac12tA
\quad(0<t\le t_0).
\qquad}
\]

Two new original-source estimates make the higher features manageable. The marked-current deletion argument extends NR4 to every even set \(A_0\):
\[
0\le
\frac{\langle\sigma_{A_0}\rangle}{C}
 \operatorname{Cov}(X^2,\sigma_{A_0})
\le
(1-\langle\sigma_{A_0}\rangle^2)
 \sum_{\{i,j\}\subset A_0}B_{ij}.
\]
For any odd observation set \(T\) in a branch, two ordinary Ising pairing expansions, followed by GKS contraction along their alternating root-to-source path, give
\[
z_T\le |T|!!(|T|-2)!!
 \sum_{i\in T}G_{oi}g_i.
\]
These bounds produce balanced local squared norms controlled by
\(\sum r_i^2\), \(\sum h_i^2\), \(\sum r_ih_i\), and
\(\sum B_{ij}^2\), respectively. Their mask averages close with the original squared-correlation budget.

Copies of any one fixed finite ferromagnetic decoration, attached through weak gateway edges to a common root, provide a collective family with all \(m\) interacting observations retained. For an explicit admissible allocation its signal tends to
\[
\frac{\sum_{i\in I}v_i^4}
     {\|K_0\|_{\rm op}+\sum_{i\in I}v_i^4}>0,
\]
while the collective spin covariance grows as \(\sqrt n\). This is a structural certificate for the enlarged observation class. Its root degree grows and its gateway couplings vary; it is not the fixed critical cubic lattice.

## 1. Original model and assumptions

Work with the finite free zero-field pair-Ising model at finite nonnegative couplings \(J_{xy}\). Define
\[
X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad C=EX^2>0,
\]
\[
G_{ij}=E\sigma_i\sigma_j,\quad K_{ij}=G_{ij}^2,\quad
g_i=EX\sigma_i,\quad h_i=g_i^2/C.
\tag{MB1}
\]
Use two independent original replicas and \(q_i=\sigma_i\tau_i\).
The observation set \(I\) excludes \(o\). If \(V_b\) are the components after deleting \(o\), assume
\[
|I\cap V_b|\le m,\qquad
\sum_xJ_{ix}\le\Lambda\quad(i\in I),
\qquad m\ge1,\quad \Lambda<\infty.
\tag{MB2}
\]
Only observed vertices have the incident-coupling cap. No bound is placed on the size, internal cycles, or couplings at unobserved vertices of a branch. Source weights may lie outside \(I\), in unobserved branches, or at \(o\).

For a deterministic set \(J\subset I\), put \(J_b=J\cap V_b\). The actual fixed-set even response is
\[
V_J=\operatorname{Var}(E[X^2/C\mid q_J]).
\]
For an independent coordinate mask, with \(P(i\in J)=p_i\),
\[
V^{\mathrm E}(p)=E_JV_J.
\]
The conditional source mean is one for every fixed mask.

We reuse the genuine marked sourced-plus-vacuum current law \(Q_w\) from KC1--KC3, including its repeated-source-mark case. Write \(S\) for its full marked component. Its adopted identities are
\[
Q_w(i\in S)=h_i,\qquad
B_{ij}:=Q_w(i,j\in S)\le
2G_{ij}\sqrt{h_ih_j}.
\tag{MB3}
\]
The complete marked-component exposure leaves the original two vacuum currents on the free deleted domain, as in KC-A. Fair coloring has density \(E[X^2/C\mid q]\) relative to the original overlap law. These inputs retain the sources listed in section 10.

## 2. An original current bound for every even source coefficient

For a finite even set \(A_0\) of distinct vertices, let
\[
\mu(A_0)=E\sigma_{A_0},\qquad
c_{A_0}=\frac{\mu(A_0)}{C}
             \operatorname{Cov}(X^2,\sigma_{A_0}).
\]
For a pair this is \(c_{ij}\) of NR4.

### Lemma MB-A: higher even sets retain a normalized pair-current bound

For every such \(A_0\),
\[
\boxed{\quad
0\le c_{A_0}\le
(1-\mu(A_0)^2)
 \sum_{\{i,j\}\subset A_0}B_{ij}.
\quad}
\tag{MB4}
\]

**Proof.** GKS and the original nonnegative source give \(c_{A_0}\ge0\). Let \(D=V\setminus S\). Fair coloring of the marked component, followed by its actual deleted-domain complement, gives the exact Fourier coefficient
\[
\mu(A_0)^2+c_{A_0}
=E_{Q_w}\!\left[
 1_{\{|S\cap A_0|\ {\rm even}\}}\,
 \mu_D(A_0\setminus S)^2
\right],
\tag{MB5}
\]
with the empty-set moment equal to one. If \(S\cap A_0=\varnothing\), free-domain GKS monotonicity gives
\(\mu_D(A_0)^2\le\mu(A_0)^2\).
If \(|S\cap A_0|\) is positive and even, the remaining moment is at most one. If it is odd, the marked fair color gives zero.

Let \(P_0,P_{\rm e},P_{\rm o}\) be the probabilities of these three cases, respectively. MB5 implies
\[
c_{A_0}\le
(1-\mu(A_0)^2)P_{\rm e}
-\mu(A_0)^2P_{\rm o}
\le(1-\mu(A_0)^2)P_{\rm e}.
\]
The event in \(P_{\rm e}\) contains at least two distinct sites of \(A_0\) in \(S\), so a union bound gives
\(P_{\rm e}\le\sum_{\{i,j\}\subset A_0}B_{ij}\).
This proves MB4. No posterior-conditioned deletion comparison is invoked. \(\square\)

For later use,
\[
B_{oi}\le h_i,\qquad
B_{ij}\le\min(h_i,h_j)\le\frac{h_i+h_j}{2}.
\]
Thus, if \(T\subset I\) has odd size \(k\le m\),
\[
c_{\{o\}\cup T}
\le\frac{k+1}{2}\sum_{i\in T}h_i
\le m\sum_{i\in T}h_i.
\tag{MB6}
\]
For even \(T\), MB4 instead preserves a sum over pairs entirely inside \(T\). These are bounds for the genuine original source, with the same \(Q_w\) in every coefficient.

## 3. A pairing estimate for higher odd source features

The ordinary Wick upper bound below is an established Ising inequality. A primary reference is Aizenman--Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), section 6.3, the left inequality in (6.44); the current switching input is their Lemma 3.3, equation (3.6). These passages were read directly for this batch. The following finite-graph derivation records the exact repeated-occurrence form needed here. The new use is the two-pairing root-to-source contraction MB8, not Wick domination itself.

### Lemma MB-B: ordinary Ising Wick upper bound

For any even list \(v_1,\ldots,v_{2k}\), with repetitions allowed,
\[
E\prod_{\ell=1}^{2k}\sigma_{v_\ell}
\le
\sum_{\pi\ {\rm a\ perfect\ pairing}}
 \prod_{\{a,b\}\in\pi}G_{v_av_b}.
\tag{MB7}
\]

**Proof.** First assume the sites are distinct and set
\(A=\{v_1,\ldots,v_{2k}\}\).
Let
\[
Z_A=\sum_{\partial n=A}\prod_e\frac{J_e^{n_e}}{n_e!},
\qquad \mu(A)=Z_A/Z_\varnothing.
\]
In the union of a current with sources \(A\) and a vacuum current, the component of \(v_1\) contains some other marked vertex. Therefore
\[
Z_AZ_\varnothing
\le\sum_{j=2}^{2k}
 \sum_{\substack{\partial n_1=A\\\partial n_2=\varnothing}}
 w(n_1)w(n_2)1_{\{v_1\leftrightarrow v_j\}}.
\]
The inner sum equals
\(Z_{A\setminus\{v_1,v_j\}}Z_{\{v_1,v_j\}}\).
For completeness, fix the total multigraph of the two currents and label its parallel edges. Color each edge according to its current. On the connection event, interchange colors along a fixed path from \(v_1\) to \(v_j\), chosen from the total labeled multigraph. This is an involution and changes the two color-source sets by the endpoint pair. In the target configuration the second current has sources exactly \(v_1,v_j\), so the connection event is automatic. The factorial weights are precisely the weights obtained by counting such colorings at fixed total current. This proves the stated switching identity.

Divide by \(Z_\varnothing^2\) and iterate:
\[
\mu(A)\le
\sum_{j=2}^{2k}G_{v_1v_j}\,
 \mu(A\setminus\{v_1,v_j\}).
\]
This gives MB7. If the list contains repetitions, cancel pairs of identical spins, apply the distinct-site result to the remaining parity set, and extend each resulting pairing by the canceled pairs, whose factors are \(G_{ii}=1\). These are a subset of the nonnegative terms on the right of MB7. \(\square\)

Let \(T\subset I\) have odd cardinality \(k\), and recall that \(o\notin I\). Applying MB7 with one external root gives
\[
E[\sigma_o\sigma_T]
\le (k-2)!!\sum_{i\in T}G_{oi},
\qquad (-1)!!:=1.
\]
More significantly, applying MB7 both with the root and with an external source point gives
\[
\boxed{\quad
E[\sigma_o\sigma_T]\ E[X\sigma_T]
\le k!!(k-2)!!
       \sum_{i\in T}G_{oi}g_i.
\quad}
\tag{MB8}
\]

**Proof of MB8.** Expand \(X\) with its nonnegative weights and apply MB7 to each of the two moments. For a fixed pair of perfect matchings, regard the two external labels \(o,x\) as distinct labels even when their physical sites coincide with each other or with sites of \(T\). The union of the matchings on the common internal labels \(T\) consists of one alternating path from the root label to the source label, together with cycles. All cycle factors are at most one.

If the root's first partner is \(i\), the path factor, after summing over the source point \(x\), is at most \(G_{oi}g_i\). Indeed original GKS gives
\[
G_{xz}\ge G_{xy}G_{yz},
\qquad g_x\ge G_{xy}g_y,
\]
and iteration contracts the internal path ending in \(g_j\) into \(g_i\).
There are \((k-2)!!\) root matchings with first partner \(i\), and \(k!!\) source matchings. Summing proves MB8. Repetitions of physical sites do not affect the labeled path argument. \(\square\)

This use of two pairing expansions is confined to a fixed-size local feature. No growing-order Wick estimate or unnormalized global likelihood is being summed.

## 4. Exact block law and finite-energy normalization

As in NR and NB, use the relative branch variables
\[
\eta_i=\sigma_o\sigma_i,\qquad
Y_b=\sum_{x\in V_b}w_x\sigma_o\sigma_x,\qquad
Y=w_o+\sum_bY_b,\qquad X=\sigma_oY,
\]
\[
m_b=EY_b,\qquad M=EY=w_o+\sum_bm_b,\qquad
\theta_i=G_{oi},\qquad r_i=\theta_i^2.
\tag{MB9}
\]
The relative configurations of distinct branches are independent and independent of the fair root sign. This is the original articulation disintegration; no observation sparsity approximation is made.

For \(T\subset J_b\), write
\[
a_T=E\eta_T.
\]
For even \(T\), \(a_T=E\sigma_T\); for odd \(T\),
\(a_T=E[\sigma_o\sigma_T]\). Include \(a_\varnothing=1\).
For a fixed block record define its complete even and odd Fourier polynomials
\[
A_b(q)=\sum_{\substack{T\subset J_b\\|T|\ {\rm even}}}
             a_T^2q_T,\qquad
B_b(q)=\sum_{\substack{T\subset J_b\\|T|\ {\rm odd}}}
             a_T^2q_T,\qquad
R_b=B_b/A_b.
\tag{MB10}
\]
The letter \(B_b(q)\) here is a block polynomial, distinct from the current two-visit numbers \(B_{ij}\).

Let \(\mu_b\) be the actual marginal law of \(q_{J_b}\). Its density relative to fair labels is exactly \(A_b\), including every higher even moment. Conditional on the root overlap \(S=q_o=\varepsilon\), the block density relative to fair labels is \(A_b+\varepsilon B_b\), and relative to \(\mu_b\) it is \(1+\varepsilon R_b\).

Use \(\nu_J=\bigotimes_b\mu_b\) only as a reference. The actual joint density is
\[
D_J=\frac{d\mu_J}{d\nu_J}
=\frac12\prod_b(1+R_b)+\frac12\prod_b(1-R_b)
=\prod_b\sqrt{1-R_b^2}\,
 \cosh\!\left(\sum_b\operatorname{atanh}R_b\right).
\tag{MB11}
\]

### Original finite energy pays the local density and message caps

Set
\[
\alpha=(1+e^{2\Lambda})^{-1},\qquad
a=(2\alpha)^{-m},\qquad
\eta=\tanh(m\Lambda)<1.
\]
The conditional probability of either value of an observed spin, given all other spins, is between \(\alpha\) and \(1-\alpha\). The same remains true under conditioning on any subset of those other spins, by averaging the original conditional probability.

For a block with \(d=|J_b|\le m\), sequential conditioning therefore bounds the probability of every relative-spin pattern, conditional on the root spin, between \(\alpha^d\) and \((1-\alpha)^d\). Conditional on the pattern in the second independent replica, the required first-replica pattern for any prescribed overlap record has the same bounds. Averaging gives, for each root overlap sign,
\[
(2\alpha)^d\le A_b\pm B_b\le[2(1-\alpha)]^d.
\]
Consequently
\[
A_b\ge a^{-1},\qquad
|R_b|\le\tanh(d\Lambda)\le\eta.
\tag{MB12}
\]
The ratio bound uses
\((1-\alpha)/\alpha=e^{2\Lambda}\).
Also the original one-spin conditional expectation gives
\[
0\le\theta_i=G_{oi}\le\tanh\Lambda,
\qquad r_i^2\le v_*:=\tanh^4\Lambda.
\]
No lower bound on correlations inside a block is required.

### Formal coefficient space

For every nonempty \(T\subset J_b\), define
\[
F_T=q_T/A_b.
\]
Under the actual marginal,
\(E_{\mu_b}F_T=E_*q_T=0\).
Even and odd features are orthogonal by block flip parity, but their within-parity Gram matrices need not be diagonal or entrywise nonnegative.

Introduce an orthogonal formal basis consisting of the constant, with squared norm one, and all symbols \(F_T\), each with squared norm \(a\). For any nonconstant linear combination,
\[
E_{\mu_b}\left(\sum_{T\ne\varnothing}c_TF_T\right)^2
=E_*\frac{(\sum_{T\ne\varnothing}c_Tq_T)^2}{A_b}
\le a\sum_{T\ne\varnothing}c_T^2.
\]
Thus the symbol-to-function map is a contraction, and so is its tensor product:
\[
\|F\|_{L^2(\nu_J)}\le\|F\|_{\rm form}.
\tag{MB13}
\]
All coefficientwise comparisons below are in this orthogonal formal space. In particular the negative Gram entries encountered already in NB9 are not ignored.

## 5. All higher source features and four balanced norms

For every nonempty \(T\subset J_b\), define
\[
z_T=a_T\operatorname{Cov}(Y_b,\eta_T),
\]
\[
\ell_T=\frac{a_T}{C}
 \left[
 \operatorname{Cov}(Y_b^2,\eta_T)
 +2(M-m_b)\operatorname{Cov}(Y_b,\eta_T)
 \right].
\tag{MB14}
\]
These are nonnegative by original GKS and \(w_x\ge0\).
The same GKS calculation used for NB12 applies to any \(T\):
\[
0\le z_T\le m_b(1-a_T^2)\le m_b,\qquad
\ell_T\ge\frac{2(M-m_b)}Cz_T.
\tag{MB15}
\]
Indeed, for \(u=\eta_T\) and \(v_x=\sigma_o\sigma_x\),
\(\operatorname{Cov}(u,v_xu)=Ev_x-Eu\,E(v_xu)\ge0\).
Every such product is an ordinary even spin monomial after repeated factors cancel.

For even \(T\), branch independence gives \(\ell_T=c_T\).
For odd \(T\), it gives
\(\ell_T=c_{\{o\}\cup T}\).
Moreover, for odd \(T\),
\[
z_T=a_T E[X\sigma_T]-Ma_T^2
\le a_TE[X\sigma_T].
\]
Thus MB8 proves
\[
z_T\le |T|!!(|T|-2)!!
       \sum_{i\in T}\theta_i g_i.
\tag{MB16}
\]
This is the source bound needed for higher odd features; the uniform bound \(z_T\le m_b\) alone would not control their collective spectral cost.

Let \(Z_b^{\rm o},Z_b^{\rm e}\) be the sums of \(z_TF_T\) over odd and nonempty even \(T\), respectively. Define \(L_b^{\rm o},L_b^{\rm e}\) in the same way from \(\ell_T\). Then
\[
Z_b^\varepsilon=Z_b^{\rm e}+\varepsilon Z_b^{\rm o},
\qquad
L_b^\varepsilon=L_b^{\rm e}+\varepsilon L_b^{\rm o}.
\]
All higher even and odd source features are included.

For explicit constants set
\[
N_m=2^{m-1},\qquad
\beta_m=\max_{\substack{1\le k\le m\\k\ {\rm odd}}}(k-2)!!,
\qquad
\mathfrak b=a\,m^3\beta_m^4N_m.
\]
In particular \(\mathfrak b\ge aN_m\ge1\).
For a realized block let
\[
U_b=\sum_{i\in J_b}r_i^2,\qquad
V_b=\sum_{i\in J_b}h_i^2,\qquad
W_b=\sum_{i\in J_b}r_ih_i,\qquad
P_b=\sum_{\{i,j\}\subset J_b}B_{ij}^2.
\]
The following four bounds hold:
\[
\boxed{\begin{aligned}
\|R_b\|_{\rm form}^2&\le\mathfrak b\,U_b,\\
\|L_b^{\rm o}\|_{\rm form}^2&\le\mathfrak b\,V_b,\\
\|Z_b^{\rm o}\|_{\rm form}^2/C&\le\mathfrak b\,W_b,\\
\|L_b^{\rm e}\|_{\rm form}^2&\le\mathfrak b\,P_b.
\end{aligned}}
\tag{MB17}
\]

**Proof.** For odd \(T\) of size \(k\le m\), MB7 gives
\(a_T\le\beta_m\sum_{i\in T}\theta_i\). Hence
\[
a_T^4\le m^3\beta_m^4\sum_{i\in T}r_i^2.
\]
Each site is contained in at most \(N_m\) odd subsets of the block. Since the coefficients of \(R_b\) in its \(F_T\) expansion are \(a_T^2\), this proves the first estimate.

For the second, MB6 gives
\(\ell_T^2\le m^3\sum_{i\in T}h_i^2\) on odd subsets. Sum over those subsets and multiply by the formal norm factor \(a\).

For the third, \(k!!(k-2)!!=k[(k-2)!!]^2\le m\beta_m^2\). MB16 and Cauchy--Schwarz therefore give
\[
z_T^2/C
\le m^3\beta_m^4\sum_{i\in T}r_ih_i.
\]
Sum as above.

For an even subset \(T\), MB4 and Cauchy--Schwarz give
\[
\ell_T^2\le {|T|\choose2}
 \sum_{\{i,j\}\subset T}B_{ij}^2.
\]
A fixed pair belongs to at most \(N_m\) nonempty even subsets. The resulting coefficient
\(a{m\choose2}N_m\) is at most \(\mathfrak b\).
For \(m=1\), the even-source space and \(P_b\) are both zero. \(\square\)

The pointwise message is also controlled by this same local root profile:
\[
|R_b|^2
=\left|\sum_{T\ {\rm odd}}a_T^2q_T/A_b\right|^2
\le a^2N_m\sum_{T\ {\rm odd}}a_T^4
\le aN_m\mathfrak b\,U_b.
\]
Writing
\[
T_J=\sum_bU_b=\sum_{i\in J}r_i^2,\qquad
d_*=\frac{aN_m\mathfrak b}{2(1-\eta^2)},
\]
MB11--MB12 give
\[
\boxed{\quad D_J^{-1}\le e^{d_*T_J}.\quad}
\tag{MB18}
\]
This bound is on the actual joint denominator, after the full local even marginals have been retained.

## 6. Exact source numerator and its sectors

The original identity
\[
Y^2-C
=\sum_b\left[
 (Y_b^2-EY_b^2)+2(M-m_b)(Y_b-m_b)
\right]
+2\sum_{b<c}(Y_b-m_b)(Y_c-m_c)
\]
gives the exact centered numerator
\[
\begin{aligned}
N_J=\frac12\sum_{\varepsilon=\pm1}\Bigg[
 &\sum_bL_b^\varepsilon
      \prod_{d\ne b}(1+\varepsilon R_d)\\
 &+\frac2C\sum_{b<c}Z_b^\varepsilon Z_c^\varepsilon
      \prod_{d\ne b,c}(1+\varepsilon R_d)
\Bigg].
\end{aligned}
\]
Indeed the branch densities for the centered linear source and the normalized centered quadratic source have coefficients \(z_T\) and \(\ell_T\) relative to the actual \(A_b\). Thus
\[
m_J-1=N_J/D_J,\qquad
V_J=E_{\nu_J}[N_J^2/D_J].
\tag{MB19}
\]

A tensor term contains a nonconstant even feature in at most two branches: each source insertion occupies at most one branch, and the original source is quadratic. The many higher even background moments are already inside the \(A_b\)'s, and do not create additional source sectors. Decompose the formal numerator by its set of branches with an even nonconstant feature. The sectors are orthogonal.

Put
\[
\rho_b^2=\|R_b\|_{\rm form}^2,\qquad
R=\sum_b\rho_b^2,\qquad R_{-b}=R-\rho_b^2.
\]

### No even source feature

Split this sector into the one-insertion term \(N_L\) and the two-insertion term \(N_Z\), using \(L^{\rm o}\) and \(Z^{\rm o}\), respectively.

For an even active set of branches \(\mathcal T\), \(|\mathcal T|\ge2\), Cauchy--Schwarz over the possible \(L\) insertion gives
\[
\left\|
 \sum_{b\in\mathcal T}L_b^{\rm o}
       \bigotimes_{d\in\mathcal T\setminus b}R_d
\right\|_{\rm form}^2
\le|\mathcal T|
 \sum_{b\in\mathcal T}\|L_b^{\rm o}\|_{\rm form}^2
       \prod_{d\in\mathcal T\setminus b}\rho_d^2.
\]
For each \(b\), the remaining active set has odd size. The elementary symmetric-sum bound yields
\[
\sum_{\substack{U\subset\{d:d\ne b\}\\|U|\ {\rm odd}}}
 (|U|+1)\prod_{d\in U}\rho_d^2
\le R_{-b}\cosh R_{-b}+\sinh R_{-b}
\le2R_{-b}e^R.
\]
Consequently
\[
\|N_L\|_{\rm form}^2
\le2e^R\sum_b\|L_b^{\rm o}\|_{\rm form}^2R_{-b}.
\tag{MB20}
\]
Keeping \(R_{-b}\), rather than replacing it by \(R\), is necessary: the later mask average must contain two distinct observed sites.

Cauchy--Schwarz over the unordered pair of \(Z\) insertions gives, exactly as in the NR elementary symmetric-sum calculation,
\[
\|N_Z\|_{\rm form}^2
\le\frac4{C^2}F(R)
 \sum_{b<c}\|Z_b^{\rm o}\|_{\rm form}^2
             \|Z_c^{\rm o}\|_{\rm form}^2,
\]
where
\[
F(R)=\left(1+\frac{R^2}{2}\right)\cosh R+2R\sinh R
\le e^{3R}.
\]
Using \(\|N_L+N_Z\|^2\le2\|N_L\|^2+2\|N_Z\|^2\),
\[
\|N_0\|_{\rm form}^2
\le e^{3R}\left[
 4\sum_b\|L_b^{\rm o}\|_{\rm form}^2R_{-b}
 +8\sum_{b<c}
   \frac{\|Z_b^{\rm o}\|_{\rm form}^2
         \|Z_c^{\rm o}\|_{\rm form}^2}{C^2}
\right].
\tag{MB21}
\]

### One or two even source features

Let \(P_{\rm ev}(\mathcal A)\) and \(P_{\rm od}(\mathcal A)\) denote the even and odd parts of \(\prod_{b\in\mathcal A}(1+R_b)\). Their formal squared norms are at most \(e^R\).

The sector with an even feature in exactly branch \(b\) is
\[
N_b=
L_b^{\rm e}P_{\rm ev}(\{d:d\ne b\})
+\frac2C Z_b^{\rm e}
 \sum_{c\ne b}Z_c^{\rm o}
 P_{\rm od}(\{d:d\ne b,c\}).
\]
By MB15 and the number of available features,
\[
\|Z_c^{\rm o}\|_{\rm form}\le\sqrt{aN_m}\,m_c,\qquad
\|Z_c^{\rm e}\|_{\rm form}\le\sqrt{aN_m}\,m_c,
\]
and, when \(M-m_b>0\),
\[
\|Z_b^{\rm e}\|_{\rm form}
\le\frac{C}{2(M-m_b)}\|L_b^{\rm e}\|_{\rm form}.
\]
Therefore
\[
\|N_b\|_{\rm form}^2
\le(1+\sqrt{aN_m})^2e^R
       \|L_b^{\rm e}\|_{\rm form}^2.
\]
If \(M-m_b=0\), all other means and their \(z\)-coefficients are zero; the same estimate holds without a division.

For exactly two even-feature branches,
\[
N_{bc}=\frac2C Z_b^{\rm e}Z_c^{\rm e}
 P_{\rm ev}(\{d:d\ne b,c\}).
\]
For each fixed \(b\), the same bounds and
\(\sum_{c\ne b}m_c^2\le(M-m_b)^2\) give
\[
\sum_{c\ne b}\frac4{C^2}
 \|Z_b^{\rm e}\|_{\rm form}^2
 \|Z_c^{\rm e}\|_{\rm form}^2
\le aN_m\|L_b^{\rm e}\|_{\rm form}^2.
\]
After dividing by two for unordered pairs, the sum of all sectors with even features is bounded by
\[
\boxed{\quad
\sum_b\|N_b\|_{\rm form}^2
+\sum_{b<c}\|N_{bc}\|_{\rm form}^2
\le5aN_m e^R
 \sum_b\|L_b^{\rm e}\|_{\rm form}^2.
\quad}
\tag{MB22}
\]
Here
\((1+\sqrt{aN_m})^2+aN_m/2\le5aN_m\), since \(aN_m\ge1\).
The argument treats the full higher-dimensional even feature space, rather than declaring that space one-dimensional.

### Deterministic-mask conclusion

Apply the contraction MB13, the normalized formula MB19, the denominator bound MB18, and the four balanced norms MB17. Since \(R\le\mathfrak b T_J\), setting
\[
\zeta=d_*+3\mathfrak b
\]
gives
\[
\boxed{\begin{aligned}
V_J\le e^{\zeta T_J}\Bigg[
 &4\mathfrak b^2\sum_{b\ne c}V_bU_c
 +8\mathfrak b^2\sum_{b<c}W_bW_c\\
 &+5aN_m\mathfrak b\sum_bP_b
\Bigg].
\end{aligned}}
\tag{MB23}
\]
Every product inside the brackets contains two distinct revealed sites. The first two sums use different branches; the last uses a pair in one branch. No bound on the total number of revealed sites has been used.

## 7. The same coordinate mask and the original spectral budget

Let \(J\) have the original independent probabilities \(p_i\), and assume
\[
H=D_{\sqrt p}K_ID_{\sqrt p},\qquad
\|H\|_{\rm op}\le s,\qquad
\mathcal S_p=\sum_i p_i h_i^2.
\]
The joint covariance of \((q_o,q_I)\) gives \(K_I\succeq rr^{\mathsf T}\), hence
\[
\sum_i p_i r_i^2\le s,\qquad
\left(\sum_i p_i r_ih_i\right)^2
\le s\mathcal S_p.
\tag{MB24}
\]
The second inequality is ordinary Cauchy--Schwarz with weights \(p_i\).
The adopted two-visit bound also gives, as in NR24,
\[
\Gamma_2(p):=\sum_{i<j}p_ip_jB_{ij}^2
\le2s\mathcal S_p.
\]

Define
\[
c_\zeta=
\begin{cases}
(e^{\zeta v_*}-1)/v_*,&v_*>0,\\
\zeta,&v_*=0.
\end{cases}
\]
For any distinct sites \(i,j\), the exact independent-mask product gives
\[
\begin{aligned}
E_J[e^{\zeta T_J}1_{\{i,j\in J\}}]
&=p_ip_j e^{\zeta(r_i^2+r_j^2)}
 \prod_{\ell\ne i,j}
 (1-p_\ell+p_\ell e^{\zeta r_\ell^2})\\
&\le p_ip_j\exp(2\zeta v_*+c_\zeta s).
\end{aligned}
\tag{MB25}
\]
This step uses the original coordinate mask, including independence of multiple observations in the same block. No blockwise reveal replacement is made.

Let
\(M_\zeta(s)=\exp(2\zeta v_*+c_\zeta s)\).
Average MB23 term by term using MB25. The first term is at most
\[
4\mathfrak b^2 M_\zeta(s)
 \left(\sum_i p_i h_i^2\right)
 \left(\sum_jp_jr_j^2\right)
\le4\mathfrak b^2M_\zeta(s)s\mathcal S_p.
\]
The second term is at most
\[
4\mathfrak b^2M_\zeta(s)
 \left(\sum_i p_ir_ih_i\right)^2
\le4\mathfrak b^2M_\zeta(s)s\mathcal S_p.
\]
The third is at most
\(5aN_m\mathfrak b M_\zeta(s)\Gamma_2(p)\).
Since \(\mathfrak b\ge aN_m\),
\[
\boxed{\quad
V^{\mathrm E}(p)
\le18\mathfrak b^2
 e^{2\zeta v_*+c_\zeta s}\,s\mathcal S_p.
\quad}
\tag{MB26}
\]

For the original admissible allocation \(D_uK_ID_u\preceq I\) and
\(p_i=su_i^2\), \(0\le s\le1\), we have
\(H=sD_uK_ID_u\), \(\mathcal S_p=sA\), and \(u_i^2\le1\) from the diagonal constraint. Therefore the probabilities are legitimate and
\[
\boxed{\quad
V^{\mathrm E}(su_i^2)
\le L_{m,\Lambda}(s)s^2A,\qquad
L_{m,\Lambda}(s)
=18\mathfrak b^2e^{2\zeta v_*+c_\zeta s}.
\quad}
\tag{MB27}
\]
All constants were given explicitly in terms of \(m,\Lambda\). Their growth with \(m\) is not optimized, and no estimate uniform in growing block size is asserted.

## 8. Actual Gaussian consequence and a fixed positive window

The inherited forward upper comparison ER27--ER28 gives
\[
V^{\mathrm G}(t)
\le V^{\mathrm E}\bigl(v(tu_i^2)\bigr)
\le V^{\mathrm E}(tu_i^2),
\qquad v(x)\le x.
\]
The second step is independent-reveal monotonicity. This forward comparison does not require a reverse-cavity hypothesis.

Separately, the original Gaussian linear projection GA19 gives
\[
E(r_t^{\mathrm G})^2\ge\frac{tA}{1+t}.
\]
Use these two estimates in the actual Gaussian identity
\(\delta_t^{\mathrm G}=E(r_t^{\mathrm G})^2-\operatorname{Var}(m_t^{\mathrm G})\):
\[
\boxed{\quad
V^{\mathrm G}(t)\le L_{m,\Lambda}(t)t^2A,\qquad
\delta_t^{\mathrm G}\ge
\left(\frac{t}{1+t}-L_{m,\Lambda}(t)t^2\right)A,
\quad0\le t\le1.
\quad}
\tag{MB28}
\]
This is a statement about the same actual Gaussian allocation; the reveal and Gaussian response values are not identified.

For a transparent fixed window set
\[
L_0=L_{m,\Lambda}(0),\qquad
t_0=\min\left\{\frac13,\frac1{c_\zeta},
                       \frac1{4eL_0}\right\}>0.
\]
For \(t\le t_0\), \(L_{m,\Lambda}(t)\le eL_0\),
\(L_{m,\Lambda}(t)t\le1/4\), and \(1/(1+t)\ge3/4\).
Therefore
\[
\boxed{\quad
\delta_t^{\mathrm G}\ge\frac12tA
\qquad(0<t\le t_0).
\quad}
\tag{MB29}
\]
The reveal experiment separately has \(Er_J^2\ge sA/(1+s)\), by the same original linear test as NR27, and hence the same lower coefficient \(1/2\) on \(0<s\le t_0\). This does not subtract channel-order statements.

## 9. A whole finite-decoration class with positive signal

Fix any one finite free zero-field ferromagnet \(H_0\), a gateway vertex \(a\), and an observed set \(I_0\) of size \(m\). Its internal graph may have cycles. Let
\[
G_0=(E_{H_0}\sigma_i\sigma_j)_{i,j\in I_0},\qquad
K_0=G_0\circ G_0,\qquad
v_i=E_{H_0}\sigma_a\sigma_i.
\]
Choose source weights \(w_i\ge0\) on \(I_0\) with
\[
c=w^{\mathsf T}v>0,\qquad
C_0=w^{\mathsf T}G_0w,\qquad g^0=G_0w.
\]
For example a positive-coupling path from the gateway to a site with positive source weight ensures \(c>0\).

Make \(n\ge16\) identical copies of \(H_0\). Attach their gateway vertices to a new common root \(o\) with
\[
\tanh J_n=n^{-1/4}.
\]
Observe every copy of \(I_0\), and use the original source
\[
X_n=\sum_{b=1}^n\sum_{i\in I_0}w_i\sigma_{b,i}.
\]
This retains all \(m\) interacting observations in every block. The observed-site incident masses have a uniform finite cap depending only on the fixed decoration and \(\operatorname{atanh}(1/2)\).

Let \(\rho=n^{-1/2}\). Within a copy the even spin law is that of \(H_0\): conditional on the root, the gateway field changes its density by a constant times \(1+\tanh J_n\,\sigma_a\), whose odd part integrates to zero against even observables. Root correlations are \(n^{-1/4}v_i\), so cross-copy correlations factor exactly. Hence
\[
g_{n,i}=g_i^0+(n-1)\rho\,c\,v_i,\qquad
C_n=n[C_0+(n-1)\rho c^2].
\tag{MB30}
\]

Let \(v^{\circ2}\) denote the entrywise square and set
\[
b_0=\|K_0\|_{\rm op}+\|v^{\circ2}\|_2^2.
\]
The exact block-plus-rank-one overlap matrix gives
\[
K_{I_n}
=\operatorname{blockdiag}
 (K_0-n^{-1}v^{\circ2}(v^{\circ2})^{\mathsf T})
+n^{-1}v_{\rm all}^{\circ2}(v_{\rm all}^{\circ2})^{\mathsf T},
\]
and therefore
\(\|K_{I_n}\|_{\rm op}\le b_0\).
Choose the uniform original allocation
\[
u_{b,i}^2=b_0^{-1}.
\tag{MB31}
\]
It is admissible, and \(b_0\ge1\).

MB30 now gives
\[
\sqrt n\,h_{n,i}
=\sqrt n\,g_{n,i}^2/C_n\longrightarrow v_i^2.
\]
Consequently
\[
\boxed{\quad
A_n=\frac n{b_0}\sum_{i\in I_0}h_{n,i}^2
\longrightarrow
a_0:=\frac{\sum_{i\in I_0}v_i^4}
          {\|K_0\|_{\rm op}+\sum_{i\in I_0}v_i^4}>0,
\qquad \max_i h_{n,i}\longrightarrow0.
\quad}
\tag{MB32}
\]
The analogous spin matrix has rank-one part
\(n^{-1/2}v_{\rm all}v_{\rm all}^{\mathsf T}\).
Its block remainder is the conditional spin covariance given the root and is positive semidefinite. Thus
\[
\sqrt n\,\|v\|_2^2
\le\|G_{I_n}\|_{\rm op}
\le\sqrt n\,\|v\|_2^2+\|G_0\|_{\rm op}.
\]
The same \(m,\Lambda\) work for every \(n\), so MB29 applies at one fixed \(t_0>0\) and gives
\[
\boxed{\quad
\liminf_{n\to\infty}\delta_{n,t}^{\mathrm G}
\ge\frac12t\,a_0>0
\qquad(0<t\le t_0).
\quad}
\tag{MB33}
\]
This establishes a genuine source-positive collective class for arbitrary fixed block size and arbitrary fixed internal decoration. It does not assume its signal floor. The root degree grows and the gateway couplings vary with \(n\); it is not an observation family in a fixed critical cubic state.

## 10. Scope, sources, and remaining extension

The main new conclusions are the higher even original-current coefficient bound MB4--MB6, the alternating-pairing source bound MB8 and its use in MB16, the four balanced norms MB17, and the normalization-preserving finite-block theorem MB23--MB29. The proof includes all higher even background moments in the actual \(A_b\), includes all higher source features, and keeps the original coordinatewise mask. It neither treats within-block observations as independent nor applies coefficientwise domination in an indefinite-sign actual Gram matrix.

The finite-energy cap in MB2 is an original-model assumption. It supplies a local density lower bound and a root-message cap for at most \(m\) observed sites. It is not a bound on the total coupling or cycle count of the entire branch. Constants deteriorate with \(m,\Lambda\); nothing here permits a growing number of observations in a branch at fixed cost.

The same-current marked-component disintegration in MB5 and the two-visit input MB3 are inherited from the fully read [retained-response-16.md](https://github.com/TheorySwampland/ising-model-cache/blob/63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-16.md), KC1--KC7, with their original frozen sources [source-cluster-collision.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-cluster-collision.md) and [current-color-source.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md). Both full frozen notes were read in the preceding KC work. Their current-color and switching attributions remain unchanged. MB4 is the higher-set consequence proved here. The finite-current pairing derivation needed for MB7--MB8 is included in full.

The exact articulation source expansion, actual block reference, and formal-space method build on the fully read [retained-response-18.md](https://github.com/TheorySwampland/ising-model-cache/blob/63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-18.md), NB5--NB23. The preceding [retained-response-17.md](https://github.com/TheorySwampland/ising-model-cache/blob/63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-17.md), NR4--NR6 and NR24--NR28, supplies the earlier pair-current bound and its spectral budget. The new balanced source norms are what remove the two-observation restriction.

The Gaussian deduction uses the unchanged forward comparison ER27--ER28 in [retained-response-13.md](https://github.com/TheorySwampland/ising-model-cache/blob/63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-13.md) and GA19 of the frozen [gaussian-allocation-observation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md), whose needed statements and proofs were already read for NR. The physical identity is the same inherited actual-law identity. No independent audit, numerical scan, or new literature-priority claim is used.

The graph must genuinely split into independent original relative-spin branches when \(o\) is removed. Sparse masks in a connected cubic lattice do not create that factorization. No current component graph is substituted for an original Ising interaction graph. The all-scale signal floor and the normalized response estimate for the fixed critical cubic model, and the full non-Gaussian conformal scaling-limit problem, remain open.

