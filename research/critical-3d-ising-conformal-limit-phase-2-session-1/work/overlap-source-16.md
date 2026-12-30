# Actual source response on free forests and deletion transport

Seventeenth exploration batch for phase-2-session-1. Date: 2026-10-29 (UTC). Starting main: `51f508d6adac2c2e2b56461c02457646da5acf4b`; own preceding batch: `8de4c3c5d47a721221363166dc0a0ba0b031f6cd`. Author derivation without an independent review. The root AGENTS.md and unit ENTRY.md were read in full. This note proves a genuine original-source comparison on free Ising forests with bounded edge couplings. It uses the full actual overlap allocation, not an independent replacement allocation or a weak-core restriction.

Section 9 separately constructs an actual-source martingale coupling under free-domain deletion and uses the inherited marked-current deletion identity to pay its squared transport cost. That auxiliary transport does not replace the original overlap output.

The main new statement is

\[
\boxed{\quad
E r^2\leq e^{2J_*}\delta,\qquad
\mathcal I_{\mathrm{full}}\leq e^{J_*}\sqrt{\delta},
\qquad
\delta\geq e^{-2J_*}\mathcal A_I
\quad}
\tag{FT1}
\]

for every finite observed set \(I\), every nonnegative original linear source, and every free forest whose couplings satisfy \(0\leq J_e\leq J_*<\infty\). In particular, the same model's common even response cannot cancel its odd response by an arbitrarily large factor:

\[
\operatorname{Var}m\leq(e^{2J_*}-1)\delta.
\tag{FT2}
\]

There is no bound on the full spin covariance operator in the hypotheses. The theorem therefore supplies a source-compatible closure of SI16 on this graph class. The precise missing extension to the prescribed cubic lattice is a comparison between two source-pair kernels defined below; the tree proof does not establish that comparison on graphs with cycles.

## 1. Original source, conditional covariance, and information

Let \(H=(V,E)\) be a finite forest with free boundary, no external field, and finite nonnegative pair couplings \(J_e\). Let \(\sigma,\tau\) be independent samples of this original Ising model. Put

\[
X=\sum_iw_i\sigma_i,\quad X'=\sum_iw_i\tau_i,\quad
w_i\geq0,\quad C=EX^2>0,\quad q_i=\sigma_i\tau_i.
\tag{FT3}
\]

Retain the actual densities

\[
m(q)=\frac{E[X^2\mid q]}{C},\qquad
r(q)=\frac{E[XX'\mid q]}{C},\qquad
f=m+r,\quad g=m-r.
\tag{FT4}
\]

The inherited physical identities are

\[
Em=1,\quad Er=0,\quad |r|\leq m,\qquad
\delta=\frac{3C^2-EX^4}{2C^2}
=Er^2-\operatorname{Var}m.
\tag{FT5}
\]

Write

\[
B_{ij}(q)=E[\sigma_i\sigma_j\mid q],\qquad
\rho_{ij}(q)=q_iB_{ij}(q).
\tag{FT6}
\]

On the event \(B_{ij}(q)\ne0\), the two sites have the same allocation sign; the explicit forest formula below also proves this directly. Hence \(\rho_{ij}=\rho_{ji}\), and

\[
Cm=\sum_{a,b}w_aw_b B_{ab},\qquad
Cr=\sum_{a,b}w_aw_b\rho_{ab}.
\tag{FT7}
\]

The information quantity from SI7–SI13 remains

\[
\mathcal I_{\mathrm{full}}=E\frac{r^2}{m}.
\tag{FT8}
\]

It is the squared posterior source-label mean under the actual source-mixture law \(m\mu\), where \(\mu\) is the original overlap law. The positive lower bound on \(m\) at a fixed source follows from the same original source representation as in GA; alternatively, on a forest the nonnegative entries and unit diagonal of \(B(q)\) give \(m\geq\sum_iw_i^2/C>0\).

## 2. Exact independent-edge disintegration on a forest

Remove any zero-coupling edges first and work in a positive-coupling component. Choose a root in that tree and write

\[
\eta_e=\sigma_x\sigma_y,\qquad
\eta'_e=\tau_x\tau_y,\qquad
\xi_e=\eta_e\eta'_e=q_xq_y,\qquad
\theta_e=\tanh J_e.
\]

The original root spins are independent fair signs, the original edge variables are independent with \(E\eta_e=E\eta'_e=\theta_e\), and they are independent of the root signs. Therefore the overlap root is fair and its edge variables \(\xi_e\) are independent with mean \(\theta_e^2\).

Conditionally on all overlaps, the first-replica edge variables are still independent. Their conditional means are

\[
E[\eta_e\mid \xi_e]
=\frac{\theta_e(1+\xi_e)}{1+\theta_e^2}
=\kappa_e\,1_{\{\xi_e=1\}},\qquad
\kappa_e=\frac{2\theta_e}{1+\theta_e^2}=\tanh(2J_e).
\tag{FT9}
\]

The first-replica root sign is conditionally fair. Consequently, for vertices in one original tree,

\[
G_{ij}=E\sigma_i\sigma_j=\prod_{e\in[i,j]}\theta_e,\qquad
B_{ij}(q)=\prod_{e\in[i,j]}\kappa_e1_{\{\xi_e=1\}}.
\tag{FT10}
\]

For vertices in distinct original components, both correlations are zero. Repeated labels give \(G_{ii}=B_{ii}=1\). These are exact disintegrations of the original two-replica law.

## 3. The new source-pair Gram kernel

Fix marks \(a,b\) in one positive-coupling component, allowing \(a=b\), and let \(P=[a,b]\) be their path. For any vertex \(i\) in that component, let \(\pi(i)\in P\) be the unique attachment point of its branch to \(P\). Define

\[
H^P_{i,u}=1_{\{u=\pi(i)\}}G_{iu}\qquad(u\in P).
\tag{FT11}
\]

For vertices in other original components, set the entire row to zero. Let \(G_P^{(J)}\) be the usual path covariance with correlations \(\prod\theta_e\), and let \(G_P^{(2J)}\) be the covariance of the path with its original couplings doubled, with correlations \(\prod\kappa_e\).

Define the symmetric matrix

\[
\mathscr R^{ab}_{cd}=E[\rho_{ab}(q)\rho_{cd}(q)]
=E[q_aq_c B_{ab}(q)B_{cd}(q)].
\tag{FT12}
\]

The matrix in the indices \(c,d\) is not being assumed positive semidefinite merely because FT12 is an expectation. The following identity proves its precise structure on a forest.

### Theorem FT-A: exact full-allocation Gram representation

For every pair of marks, including repeated labels,

\[
\boxed{\quad
\mathscr R^{ab}
=G_{ab}H^P G_P^{(2J)}(H^P)^{\mathsf T}.
\quad}
\tag{FT13}
\]

For marks in distinct positive-coupling components, both sides are understood as zero.

**Proof.** Suppose first that \(G_{ab}>0\). By FT10,

\[
E B_{ab}(q)=G_{ab}.
\]

The tilted allocation law \(B_{ab}(q)\mu(dq)/G_{ab}\) forces \(\xi_e=1\) on every edge of \(P\). All off-path overlap edges retain their independent original distributions with means \(\theta_e^2\); the overlap root remains fair. Thus

\[
\mathscr R^{ab}_{cd}
=G_{ab}\,E_{ab}[q_aq_c B_{cd}(q)].
\tag{FT14}
\]

Let \(u=\pi(c)\), \(v=\pi(d)\).

If \(u\ne v\), then \([c,d]\) consists of the disjoint branches \([c,u]\), \([d,v]\), and the path segment \([u,v]\subset P\). Under the tilted law \(q_a=q_u=q_v\), so \(q_aq_c=\prod_{e\in[c,u]}\xi_e\). On an off-path edge belonging to \([c,d]\), the factor \(1_{\{\xi_e=1\}}\) in \(B_{cd}\) makes this possible additional \(\xi_e\) equal to one. Its expectation is

\[
E[\kappa_e1_{\{\xi_e=1\}}]
=\kappa_e\frac{1+\theta_e^2}{2}=\theta_e.
\]

On a forced path edge, the factor is simply \(\kappa_e\). Independence therefore gives

\[
E_{ab}[q_aq_c B_{cd}(q)]
=G_{cu}G_{dv}\prod_{e\in[u,v]}\kappa_e.
\tag{FT15}
\]

If \(u=v\), let \(z\) be the last common vertex of the paths from \(u\) to \(c,d\). The common stem \([u,z]\) belongs to \([u,c]\) but not to \([c,d]\). Each of its edges contributes \(E\xi_e=\theta_e^2\). Each edge of the two disjoint legs \([z,c]\), \([z,d]\) contributes \(\theta_e\) as above. The result is

\[
E_{ab}[q_aq_c B_{cd}(q)]
=\left(\prod_{e\in[u,z]}\theta_e^2\right)
 \left(\prod_{e\in[z,c]}\theta_e\right)
 \left(\prod_{e\in[z,d]}\theta_e\right)
=G_{cu}G_{du}.
\tag{FT16}
\]

This is FT15 with \(G_P^{(2J)}(u,u)=1\). The argument includes \(c=d\), vertices on \(P\), zero-length legs, and repeated marks \(a=b\). If \(c,d\) are in another component, independent component flip symmetry gives zero when needed; if \(c,d\) are in different components, \(B_{cd}=0\). This agrees with the zero rows in FT11.

Finally, if \(a,b\) lie in distinct positive-coupling components, \(B_{ab}=0\) and \(\mathscr R^{ab}=0\). This proves the complete identity. \(\square\)

## 4. Comparison with the actual fourth-cumulant Gram kernel

Let

\[
D^{ab}_{cd}=-\kappa_4(\sigma_c,\sigma_d,\sigma_a,\sigma_b).
\]

The inherited tree identity from Section 4, equation (4.2), of the frozen fourth-cumulant matrix manuscript is

\[
\boxed{\quad
\frac12D^{ab}
=G_{ab}H^P G_P^{(J)}(H^P)^{\mathsf T}.
\quad}
\tag{FT17}
\]

For clarity, its direct tree calculation uses the same branch projection as FT13. If \(\pi(c)=\pi(d)=u\), conditioning on the path spins makes \(E[\sigma_c\sigma_d\mid\sigma_P]\) constant, including when \(c,d\) share an off-path branch. Thus the disconnected fourth-moment term cancels and the two remaining cross-pair products give \(D^{ab}_{cd}/2=G_{ab}G_{cu}G_{du}\).

If the path order is \(a,u,v,b\), write \(A=G_{cu}\), \(B=G_{dv}\), \(r=G_{au}\), \(s=G_{uv}\), \(t=G_{vb}\). Independent original tree edges give

\[
G_{ab}=rst,\quad G_{cd}=ABs,\quad
E[\sigma_c\sigma_d\sigma_a\sigma_b]=ABrt,
\]

\[
G_{ca}G_{db}+G_{cb}G_{da}=ABrt(1+s^2).
\]

Substitution gives \(D^{ab}_{cd}/2=ABrt\,s^2=G_{ab}ABs\), proving FT17. Reversing \(u,v\) is symmetric. For \(a=b\), FT17 is the repeated-mark identity \(D^{aa}=2G_{\cdot a}G_{\cdot a}^{\mathsf T}\). Disconnected marks give zero.

### Lemma FT-B: inhomogeneous path covariance comparison

For every finite path with \(0\leq J_e\leq J_*\),

\[
\boxed{\quad
G_P^{(2J)}\preceq e^{2J_*}G_P^{(J)}.
\quad}
\tag{FT18}
\]

**Proof.** Number the path vertices \(0,\ldots,\ell\). For \(\ell\geq1\), the inverse quadratic form of the covariance with \(\theta_i=\tanh J_i\) is

\[
\begin{aligned}
x^{\mathsf T}(G_P^{(J)})^{-1}x
&=x_0^2+\sum_{i=1}^{\ell}
 \frac{(x_i-\theta_i x_{i-1})^2}{1-\theta_i^2}\\
&=\frac{x_0^2+x_\ell^2}{2}
+\frac14\sum_{i=1}^{\ell}
 \left[e^{-2J_i}(x_i+x_{i-1})^2
       +e^{2J_i}(x_i-x_{i-1})^2\right].
\end{aligned}
\tag{FT19}
\]

The first expression follows by triangular factorization of the path correlation matrix; expanding either line proves the second. In particular, the formula holds for inhomogeneous couplings and every signed vector \(x\).

Replacing \(J_i\) by \(2J_i\) increases each difference-square coefficient and changes the sum-square coefficient according to

\[
e^{-4J_i}\geq e^{-2J_*}e^{-2J_i}.
\]

The endpoint coefficients also remain at least their originals multiplied by \(e^{-2J_*}\). Therefore

\[
(G_P^{(2J)})^{-1}
\succeq e^{-2J_*}(G_P^{(J)})^{-1}.
\]

The covariance matrices are positive definite for finite couplings, so inversion yields FT18. For a path consisting of one vertex, both covariance matrices equal \((1)\), and the statement holds directly. \(\square\)

Combining FT13, FT17, and FT18 yields the full matrix comparison

\[
\boxed{\quad
0\preceq\mathscr R^{ab}\preceq
\frac{e^{2J_*}}{2}\,D^{ab}.
\quad}
\tag{FT20}
\]

This is a comparison of two kernels of the same original source-pair experiment. The doubled couplings occur only in the exact path kernel FT13; the source, its normalization, and its original underlying probability law have not been replaced.

## 5. Positive-source contraction and the information modulus

Since \(w_aw_b\geq0\), FT20 may be contracted in the marks. Contracting also with the vector \(w\) in the indices \(c,d\), and using FT7, gives

\[
\begin{aligned}
C^2Er^2
&=\sum_{a,b}w_aw_b\,w^{\mathsf T}\mathscr R^{ab}w\\
&\leq\frac{e^{2J_*}}2
 \sum_{a,b}w_aw_b\,w^{\mathsf T}D^{ab}w\\
&=\frac{e^{2J_*}}2[-\kappa_4(X,X,X,X)]
=e^{2J_*}C^2\delta.
\end{aligned}
\tag{FT21}
\]

This proves the first assertion of FT1. The original physical identity in FT5 then proves FT2. Equivalently,

\[
\delta\leq Er^2\leq e^{2J_*}\delta,\qquad
\operatorname{Var}m
\leq(1-e^{-2J_*})Er^2.
\tag{FT22}
\]

The full-information bound follows without any lower-tail hypothesis on \(m\):

\[
\mathcal I_{\mathrm{full}}
=E\frac{r^2}{m}
\leq E|r|
\leq\sqrt{Er^2}
\leq e^{J_*}\sqrt{\delta}.
\tag{FT23}
\]

The first inequality uses the actual density constraint \(|r|\leq m\). Thus SI16 is proved on this graph class with the dimension-free modulus

\[
\Psi(s)=\min\{1,e^{J_*}\sqrt{s}\}.
\tag{FT24}
\]

For any channel whose observation is generated from the original \(q\), source-law conditional expectation gives \(\mathcal I_{\mathrm{obs}}\leq\mathcal I_{\mathrm{full}}\), so FT23 also controls every such observed source-label information. It does not identify that information with the observed physical deficit.

The inherited CC19 comparison also yields the entropy consequence
\(I(L;q)\leq(\log2)e^{J_*}\sqrt{\delta}\), in nats, for the same original source-sign experiment. The source-label interpretation and its entropy comparison predate the present continuation.

The same Gram comparison gives a useful mixed statement. For the nonnegative source \(X\) above and any signed linear source \(Y=\sum_i v_i\sigma_i\),

\[
0\leq
E\!\left[E(XX'\mid q)E(YY'\mid q)\right]
\leq\frac{e^{2J_*}}2[-\kappa_4(X,X,Y,Y)].
\tag{FT25}
\]

Indeed this is FT20 contracted with \(w_aw_b\) in the marks and with \(v\) in the other two coordinates. The signed-source allowance belongs only to the test source \(Y\); nonnegativity of the marking source \(w\) is essential to the contraction used here.

### Direct physical consequence for every admissible allocation

Let \(I\) be finite and use the actual overlap signal

\[
h_i=\frac{(EX\sigma_i)^2}{C},\qquad
K_{ij}=G_{ij}^2,\qquad
M=D_uKD_u\preceq I,\qquad
A=\sum_{i\in I}u_i^2h_i^2.
\]

Replica independence gives \(E[rq_i]=h_i\). Put \(Z_u=\sum_i u_i^2h_iq_i\). Then

\[
E[rZ_u]=A,\qquad
E Z_u^2=(D_uh)^{\mathsf T}M(D_uh)\leq A.
\]

For \(A>0\), Cauchy–Schwarz gives \(Er^2\geq A\); the zero case is immediate. Applying FT21 and taking the exact admissible-allocation supremum yields

\[
\boxed{\quad
\delta\geq e^{-2J_*}A,\qquad
\delta\geq e^{-2J_*}\mathcal A_I.
\quad}
\tag{FT26}
\]

This conclusion is stronger than using FT23 together with the SI source-label lower bound. It is obtained directly under full allocation, with no weak-observation remainder or bounded-spin-covariance hypothesis.

## 6. Higher conditional-square identities on general graphs

The following identities remain valid on arbitrary finite original zero-field pair-Ising graphs and identify additional source structure beyond generic monotone likelihoods. They are exact statements, not a general-graph extension of FT21.

Write \(M_X(s)=E e^{sX}\), and define

\[
A_s(q)=E[e^{s(X+X')}\mid q],\qquad
B_t(q)=E[e^{t(X-X')}\mid q].
\tag{FT27}
\]

Conditionally on \(q\), the agreement and disagreement domains are independent zero-field Ising models at couplings \(2J\). The sources \(X+X'\) and \(X-X'\) lie in the two separate domains. Hence, pointwise,

\[
A_s(q)B_t(q)
=E[e^{(s+t)X+(s-t)X'}\mid q].
\]

Averaging with the original independent replicas gives

\[
\boxed{\quad
E[A_sB_t]=M_X(s+t)M_X(s-t),\qquad
A_s(q)B_s(q)=E[e^{2sX}\mid q].
\quad}
\tag{FT28}
\]

Also \(EA_s=M_X(s)^2\), \(EB_t=M_X(t)^2\). For \(s,t\geq0\), the original induced-domain monotonicities make \(A_s\) increasing and \(B_t\) decreasing. Thus their covariance is the exact nonpositive expression

\[
\operatorname{Cov}(A_s,B_t)
=M_X(s+t)M_X(s-t)-M_X(s)^2M_X(t)^2.
\tag{FT29}
\]

Its \(s^2t^2\) coefficient is \(-C^2\delta\). FT28 supplies the entire mixed exponential-moment hierarchy, not only the fourth-order identity.

There is also an exact conditional-domain fourth-deficit identity. Put

\[
U=\frac{X+X'}{\sqrt{2C}},\qquad
f(q)=E[U^2\mid q],\qquad
\mathfrak d_+(q)=\frac{3f(q)^2-E[U^4\mid q]}{2}.
\tag{FT30}
\]

The conditional agreement-domain source is a nonnegative linear source in an actual zero-field Ising model. Consequently \(\mathfrak d_+\geq0\). Where \(f>0\), it equals \(f^2\) times that conditional source's normalized fourth deficit; set it to zero where \(f=0\).

Original-replica independence gives \(EU^4=3-\delta\), while allocation flip symmetry and FT5 give \(Ef^2=1+2Er^2-\delta\). Therefore

\[
\boxed{\quad
E\mathfrak d_+=3Er^2-\delta.
\quad}
\tag{FT31}
\]

The disagreement-domain identity is identical by allocation flip symmetry. On the forests covered by FT21, the conditional deficit average is consequently controlled by the original one:

\[
2\delta\leq E\mathfrak d_+
\leq(3e^{2J_*}-1)\delta.
\tag{FT32}
\]

On a general graph, FT31 alone does not supply the upper bound in FT32. This distinguishes an exact higher source identity from the new forest estimate that closes it.

## 7. Scope and the remaining graph-geometric gap

The theorem covers every finite free forest, arbitrary nonnegative source weights, arbitrary finite observation sets, and a fixed upper bound on the original edge couplings. Repeated labels, disconnected original components, and zero-coupling edges are included above. No full-spin covariance bound, sparsity of the source, or small overlap signal is assumed.

It extends directly to the free state on a locally finite forest with the same coupling bound and a fixed nonnegative summable source. For a fixed finite source, FT9–FT10 follow from the explicit product disintegration of the countably many original tree edges. A finite set of source vertices and their connecting paths uses finitely many edges in each relevant component. For a summable source, source truncation converges uniformly in the bounded spin sums and their normalized conditional-square densities once a nonzero finite part is retained. Thus the same inequalities pass without a varying-source scaling-limit exchange.

The cubic lattice is not a forest. On a graph with cycles, an off-path component can attach to a marked path at several vertices. Its conditional spin transfer can be nonlinear in several path spins, and conditioning the pair factor \(B_{ab}\) no longer merely forces independent overlap edges along one unique path. Accordingly, FT13 is not available from the tree proof. Neither replacing the original model by a spanning tree nor bounding just one path preserves the source kernel in FT12.

A useful sufficient extension would compare the actual, source-contracted full-overlap kernel with the actual fourth-cumulant matrix, uniformly in the intended original sources:

\[
\sum_{a,b}w_aw_b\,\mathscr R^{ab}
\preceq \frac{L}{2}\sum_{a,b}w_aw_b D^{ab},
\tag{FT33}
\]

or just its quadratic form on \(w\). FT20 proves the stronger pairwise comparison with \(L=e^{2J_*}\) on forests. No claim that the individual \(\mathscr R^{ab}\) are positive semidefinite, or that FT33 holds, is made for general graphs. The general SI16 comparison and the original critical cubic-lattice non-Gaussian lower bound remain open.

## 8. Provenance

The actual source and physical identity are the frozen GA1–GA3 and GA7–GA9 inputs, with the complete-allocation definitions retained there. The marked-component source-label interpretation and the comparison between its squared posterior mean and mutual information were already supplied by CC17–CC19 of the frozen [current-color-source.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md); their full needed argument was read. CC calls the unnormalized odd density \(d\) and the posterior sign mean \(r=d/m\), whereas this note follows GA and calls the odd density \(r\). The preceding SI batch reused that label interpretation: its new increments were the testing lower bound and the genuine-source comparison obstruction, not the source-label experiment itself. The exact optimal allocation is SG3 of overlap-signal-13.md, although the direct admissible-allocation proof of FT26 is included and does not require repeating its optimization argument.

The inherited fourth-cumulant tree Gram formula is Section 4, equation (4.2), of [fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), read in full. Its needed tree calculation is reproduced in Section 4 above.

The full-allocation Gram representation FT13, its path-covariance comparison and source contraction FT18–FT26, and the explicit higher-source identities FT28–FT32 are derived in this note. The forest information modulus is new within this continuation; no literature-priority claim is made. The root contributor independently supplied the sum-square/difference-square form in FT19 while discussing the path comparison; this is overlapping development, not an independent review. No numerical scan, finite-example search, or new external theorem is used as proof.

## 9. Positive-source deletion transport

This is a separate finite-model consequence of the inherited source-current deletion identity. It transports actual source laws under an explicitly constructed auxiliary coupling. It does not compare two posteriors at the same overlap output.

### Deterministic deletion and a source-adapted martingale

Let \(H=(V,E)\) be a finite free zero-field ferromagnetic pair model, with finite nonnegative couplings. Fix \(w\ge0\), \(w\ne0\), and a deterministic set \(S\subset V\). Write \(D=V\setminus S\), and retain the original couplings on the free induced graph \(H[D]\). Set
\[
X_H=\sum_{i\in V}w_i\sigma_i,\qquad
X_D=\sum_{i\in D}w_i\sigma_i^D,\qquad
C=E X_H^2,\qquad C_D=E X_D^2.
\tag{DT1}
\]
The deleted spin field will be extended by zero on \(S\). This is a free deleted model, not the original spin measure conditioned on spins in \(S\), and not the original model with only its observable truncated.

There is a coupling of these two actual source laws such that
\[
\boxed{E[X_H\mid X_D]=X_D,\qquad
E(X_H-X_D)^2=C-C_D.}
\tag{DT2}
\]
In particular the deleted scalar source law is below the original one in convex order, and
\[
W_2^2(\operatorname{Law}(X_H),\operatorname{Law}(X_D))\le C-C_D.
\tag{DT3}
\]

Here is an explicit coupling. Use the random-cluster representation with cluster weight two and edge probabilities \(p_e=1-e^{-2J_e}\). Couple the full FK configuration \(\omega_H\) and the deleted configuration \(\omega_D\) so that \(\omega_D\subseteq\omega_H\); all edges incident to \(S\) are closed in the latter configuration. For clarity, this standard monotonicity follows directly from the single-edge conditional probabilities: they are \(p_e\) when its endpoints are already connected off that edge and \(p_e/(2-p_e)\) otherwise. Both increase with the other open edges and with \(p_e\), so common-uniform heat-bath updates give an ordered finite-state stationary coupling. Zero couplings are included by continuity or by retaining their deterministically closed edges.

Thus every cluster \(B\) of \(\omega_D\) in \(D\) is contained in a unique cluster \(A\) of \(\omega_H\). Conditional on both partitions, give these deleted clusters independent fair signs \(\eta_B\). Put
\[
M_A=\sum_{i\in A}w_i,\qquad
W_B=\sum_{i\in B}w_i,\qquad
Z_A=\sum_{B\subseteq A\cap D}W_B\eta_B.
\tag{DT4}
\]
For \(M_A>0\), choose a sign \(\varepsilon_A\) whose conditional mean, given the partitions and all the deleted signs, is \(Z_A/M_A\). Equivalently, with probability \(W_B/M_A\) copy \(\eta_B\), and with the remaining probability \(\sum_{i\in A\cap S}w_i/M_A\) choose a fresh fair sign. Use independent choices for different full clusters. For \(M_A=0\), choose a fresh fair sign.

Conditional on the two partitions but after averaging the deleted colors, the \(\varepsilon_A\)'s are independent fair signs: the deleted clusters used by distinct full clusters are disjoint. Therefore \(\sigma_i=\varepsilon_{A(i)}\) has exactly the full free Ising law, while \(\sigma_i^D=\eta_{B(i)}\) on \(D\) has exactly the free deleted law. On conditioning on the full fine-color record,
\[
E\left[\sum_A M_A\varepsilon_A\,
\middle|\,\omega_H,\omega_D,(\eta_B)_B\right]
=\sum_A Z_A=X_D.
\tag{DT5}
\]
The tower property proves the martingale assertion, and
\(E X_HX_D=E X_D^2=C_D\) proves its exact cost DT2. No monotone coupling of sourced random currents is used.

### One coupling for every dominated signed source

The same coupling controls all coefficient vectors \(v\) with \(|v_i|\le w_i\). Set
\[
Y_H(v)=\sum_i v_i\sigma_i,\qquad
Y_D(v)=\sum_{i\in D}v_i\sigma_i^D.
\]
Then, simultaneously for every such \(v\),
\[
\boxed{E\{Y_H(v)-Y_D(v)\}^2\le C-C_D.}
\tag{DT6}
\]
Unlike DT2 for the envelope \(w\), DT6 does not assert a martingale for each different signed source.

To prove DT6, condition on the two FK partitions and let
\(e_i=\sigma_i-\sigma_i^D\), using the zero extension on \(S\). All conditional means are zero. The error covariance matrix has nonnegative entries. Entries belonging to different full clusters vanish. Within one full cluster \(A\), if both sites are outside \(S\), the entries are
\[
E[e_i e_j\mid\omega_H,\omega_D]
=\begin{cases}
2(1-W_B/M_A),&B(i)=B(j)=B,\\[2pt]
1-(W_{B(i)}+W_{B(j)})/M_A,&B(i)\ne B(j).
\end{cases}
\tag{DT7}
\]
If exactly one site is deleted, the entry is \(1-W_B/M_A\); if both are deleted, it is one. For \(M_A=0\), take every displayed ratio to be zero, consistently with the fresh independent full-cluster sign. All entries are nonnegative because the involved fine-cluster masses sum to at most \(M_A\). It follows that
\[
v^{\mathsf T}E[ee^{\mathsf T}]v
\le |v|^{\mathsf T}E[ee^{\mathsf T}]|v|
\le w^{\mathsf T}E[ee^{\mathsf T}]w=C-C_D.
\]
For any fixed list \(v^{(1)},\ldots,v^{(k)}\) dominated by \(w\), this gives one joint coupling of the actual source vectors with squared Euclidean transport cost at most \(k(C-C_D)\). This statement does not presume a signed Loewner comparison between the full and deleted spin covariance matrices.

### The same marked-current deletion pays the cost

Now sample \(S\) as the marked component in the original source-plus-vacuum current mixture \(Q_w\): ordered marks have probabilities \(w_xw_yG_{xy}/C\), and repeated marks retain their marked component. The inherited identity is
\[
E_{Q_w}[C-C_{V\setminus S}]=C\delta,
\qquad
\delta=\frac{3C^2-E X_H^4}{2C^2}.
\tag{DT8}
\]
This is equation (13) of the fully read frozen [source-cluster-collision.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-cluster-collision.md). It follows there from the original two-source switching and free-complement factorization; DT8 is adopted, not a new deletion identity.

Conditional on this \(S\), use the auxiliary FK coupling above. Its full spin marginal is always the original free law, independent of \(S\); its deleted spin marginal is the correct free induced law for that same \(S\). Consequently
\[
\boxed{E(X_H-X_D)^2=C\delta,\qquad
E\{Y_H(v)-Y_D(v)\}^2\le C\delta\quad(|v|\le w).}
\tag{DT9}
\]
Writing \(\overline\lambda_D=E_{Q_w}\operatorname{Law}_{H[V\setminus S]}(X_D)\), this also proves
\[
W_2^2(\operatorname{Law}(X_H),\overline\lambda_D)\le C\delta.
\tag{DT10}
\]
For example, every one-Lipschitz test \(\varphi\) satisfies
\[
\left|E\varphi(X_H/\sqrt C)
-E_{Q_w}E_{H[V\setminus S]}\varphi(X_D/\sqrt C)\right|
\le\sqrt\delta.
\]
The division by \(\sqrt C\) is only a scale-independent diagnostic; it does not change the fixed pure-power normalization required in the original problem.

There is also an exact replica-product version. For a fixed deletion set, take \(k\) independent copies of the martingale coupling, and let
\(P_H=\prod_{r=1}^kX_H^{(r)}\), \(P_D=\prod_{r=1}^kX_D^{(r)}\). Independence and DT2 give
\[
E(P_H-P_D)^2=C^k-C_D^k
\le k C^{k-1}(C-C_D).
\]
Averaging over the same \(Q_w\) deletion yields
\[
\boxed{E(P_H-P_D)^2\le k C^k\delta.}
\tag{DT11}
\]
In particular the genuine two-replica source product can be transported with squared error at most \(2C^2\delta\).

### The posterior boundary remains

DT9--DT11 compare actual full and deleted source laws, and retain the same marked-current deletion that enters the physical deficit. They do not compare conditional expectations while fixing the original overlap output \(q\). The constructed full and deleted spin fields usually have different overlap records. Small Wasserstein cost for a few smeared sources does not control the total variation or a likelihood ratio of all their microscopic overlap coordinates.

Therefore these bounds do not imply \(\mathcal I_{\rm full}\le\delta\), a universal modulus for cyclic graphs, or a bound on \(\operatorname{Var}(m_t)\) at the original Gaussian output. The exact independent-pair counterexample in SI remains valid. A use of this coupling in the actual observation argument still needs a bound for the change of the observation or its conditional kernel.

The argument applies on every finite free outer graph, with constants independent of its size. For the original critical model, first fix the finite source and finite observation list and apply the formulas in larger outer free boxes. For growing compact-source families one may choose a diagonal sequence of such boxes, retaining the actual finite deletion laws and physical deficits. No assertion of convergence or uniqueness of an infinite marked random set is needed, and no uniform macroscopic signal or conformal-limit conclusion is obtained from this transport alone.
