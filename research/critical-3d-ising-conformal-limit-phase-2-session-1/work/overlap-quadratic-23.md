# A quadratic overlap Gram budget and the part of the Gaussian response it pays

Twenty-fourth exploration batch for phase-2-session-1. Date: 2026-10-28 (America/Los_Angeles). Starting remote main: `89a25c04e947ccdd0e4eee49ca8d233b15c1842e`; preceding own batch: `b12b656a2e39c96ae898f13a3ee988b22b349e07`. The repository guide and unit entry were read in full. These are author exploration derivations, not an independent review or a claim of literature priority.

## Outcome and attribution

For the actual two-replica overlap of any finite zero-field ferromagnetic pair-Ising model, an admissible original allocation controls the entire Gram matrix of centered quadratic overlap coordinates by the dimension-free constant eight. The proof uses a weighted Schur estimate for a four-cycle correlation kernel. It needs no forest representation or posterior covariance hypothesis.

This controls the best quadratic polynomial readout of the actual Gaussian output at every observation time. For an original nonnegative source its explained variance is at most \(2t^2A\). The source-specific initial curvature \(V''(0)\le4A\) is **already GA18 of frozen Phase 1**, and is not claimed as new. The new content is the universal quadratic Gram estimate and the finite-time quadratic-readout statement, together with an exact separation of the still unpaid nonlinear response.

Neither result bounds the complete Gaussian posterior predictor by a quadratic polynomial. In particular, the square-block posterior amplification in [overlap-posterior-23.md](overlap-posterior-23.md) is compatible with every statement below.

## 1. Original allocation and pair coordinates

Let \(\sigma,\tau\) be independent replicas of a finite free zero-field ferromagnetic pair-Ising model. For a finite observed set \(I\), put
\[
q_i=\sigma_i\tau_i,\qquad
G_{ij}=E\sigma_i\sigma_j,\qquad
K_{ij}=G_{ij}^2,
\qquad i,j\in I.
\]
All correlations refer to the original spin model, including its unobserved vertices. Fix one nonnegative allocation \(u\) satisfying
\[
U=\operatorname{diag}(u),\qquad K'=UKU\preceq I.
\tag{QG1}
\]
Coordinates with \(u_i=0\) can be deleted throughout the proof and restored as zero rows at the end. No source-dependent or output-dependent allocation is introduced.

Use ordered pairs \((i,j)\in I^2\), so that a pair and its transpose are both present. Define
\[
W_{ij}=u_i u_j(q_iq_j-K_{ij}),\qquad
\Gamma_{ij,kl}=E[W_{ij}W_{kl}].
\tag{QG2}
\]
Repeated labels are permitted; in particular \(W_{ii}=0\). The use of ordered pairs fixes all constants below.

Writing \(G_{ijkl}=E\sigma_i\sigma_j\sigma_k\sigma_l\), replica independence gives
\[
\Gamma_{ij,kl}
=u_i u_j u_k u_l(G_{ijkl}^2-G_{ij}^2G_{kl}^2).
\tag{QG3}
\]
The original GKS and repeated-label Lebowitz inequalities imply
\[
0\le p_0:=G_{ij}G_{kl}\le G_{ijkl}
\le p_0+p_1+p_2,
\quad p_1=G_{ik}G_{jl},\quad p_2=G_{il}G_{jk}.
\]
Consequently \(\Gamma\) is entrywise nonnegative, as well as positive semidefinite, and
\[
0\le G_{ijkl}^2-p_0^2
\le2p_0p_1+2p_0p_2+2p_1^2+2p_2^2.
\tag{QG4}
\]
The last step uses \((p_1+p_2)^2\le2p_1^2+2p_2^2\). These are inequalities for the original Ising correlations, not for an arbitrary centrally symmetric FKG law.

## 2. A four-cycle kernel has norm at most one

On ordered pairs define the symmetric nonnegative kernel
\[
\mathcal C_{ij,kl}
=u_i u_j u_k u_l G_{ij}G_{kl}G_{ik}G_{jl}.
\tag{QG5}
\]
Then
\[
\boxed{\quad \|\mathcal C\|_{\rm op}\le1.\quad}
\tag{QG6}
\]
Here is a complete weighted Schur proof. Since \(K'\) is symmetric and nonnegative with operator norm at most one, there is a vector \(p>0\) with \(K'p\le p\). Choose a positive Perron vector separately on each irreducible component, and concatenate them; each component's Perron eigenvalue is at most one. Set
\[
v_i=u_i p_i>0,
\qquad z_{ij}=G_{ij}\sqrt{v_i v_j}.
\]
If \(G_{ij}=0\), the corresponding row and column of \(\mathcal C\) vanish and can be removed. On its remaining support \(z\) is strictly positive. Direct multiplication gives
\[
\begin{aligned}
(\mathcal C z)_{ij}
&=u_i u_jG_{ij}
\sum_{k,l}u_k u_lG_{kl}^2G_{ik}G_{jl}\sqrt{v_kv_l}\\
&=u_i u_jG_{ij}
(G_{i\cdot}\sqrt v)^{\mathsf T}K'(G_{j\cdot}\sqrt v)\\
&\le u_i u_jG_{ij}\sqrt{(Kv)_i(Kv)_j}
\le G_{ij}\sqrt{v_iv_j}=z_{ij}.
\end{aligned}
\tag{QG7}
\]
The first inequality is the operator bound in QG1 and Cauchy--Schwarz. For the second, \(u_i^2(Kv)_i=u_i(K'p)_i\le u_i p_i=v_i\).

For clarity, the symmetric weighted Schur step follows directly from
\(2|a_ra_s|\le a_r^2z_s/z_r+a_s^2z_r/z_s\):
\[
|a^{\mathsf T}\mathcal C a|
\le\sum_r a_r^2\frac{(\mathcal C z)_r}{z_r}
\le\|a\|_2^2.
\]
This proves QG6 even if \(\mathcal C\) is not positive semidefinite. No unproved entrywise-to-Loewner comparison is used.

## 3. Universal quadratic Gram and Bessel bounds

Let \(P\) exchange the two indices of an ordered pair. In matrix form the entrywise inequality QG4 is
\[
0\le\Gamma\le
2\mathcal C+2\mathcal CP
+2(K'\otimes K')+2(K'\otimes K')P.
\tag{QG8}
\]
Each kernel on the right has operator norm at most one: QG6 handles the first two, QG1 the tensor products, and \(P\) is an orthogonal permutation. For any signed real coefficient vector \(a\), nonnegative entries first allow replacement by \(|a|\). Applying the four operator bounds to \(|a|\) then proves
\[
\boxed{\quad 0\preceq\Gamma\preceq8I.\quad}
\tag{QG9}
\]
This is a covariance operator bound on all centered quadratic overlap coordinates. The constant is not claimed to be optimal.

Equivalently, for any square-integrable latent observable \(f\) under the same two-replica law,
\[
\boxed{\quad
\sum_{i,j}u_i^2u_j^2\operatorname{Cov}(f,q_iq_j)^2
\le8\operatorname{Var}(f).
\quad}
\tag{QG10}
\]
Indeed the linear map \(a\mapsto\sum a_{ij}W_{ij}\) has squared norm at most eight by QG9, and its adjoint applied to \(f-Ef\) has the displayed coordinates. This also gives a direct proof by taking the supremum of the covariance against coefficient vectors of norm one.

For a finite observed set the proof uses only the actual original two- and four-point functions. It therefore passes to the specified infinite critical free state along free finite-volume exhaustion. QG10 remains valid for any \(L^2\) observable under that state, by the same covariance argument; no infinite observation operator or changing-source limit is asserted.

## 4. What this says at zero Gaussian time

Let
\[
Y(t)=Z+\sqrt t\,Uq_I,
\qquad Z\sim N(0,I),\quad Z\ \hbox{independent of the replicas}.
\tag{QG11}
\]
For an even overlap observable \(f\), write
\[
V_f(t)=\operatorname{Var}(E[f\mid Y(t)]),\qquad
\beta_{ij}=u_i u_j\operatorname{Cov}(f,q_iq_j).
\]
The actual overlap law is invariant under \(q\mapsto-q\), and \(f(-q)=f(q)\). Thus its initial linear covariance vanishes. The already derived Gaussian flow GA11--GA13 yields
\[
V_f'(0)=0,\qquad V_f''(0)=\|\beta\|_{\rm F}^2
\le8\operatorname{Var}(f).
\tag{QG12}
\]
The displayed identity may also be seen directly at fixed finite size: the centered posterior predictor has leading term
\(\frac t2\sum_{ij}\beta_{ij}(Z_iZ_j-\delta_{ij})\); its Gaussian squared norm is \(t^2\|\beta\|_{\rm F}^2/2\). Consequently
\[
V_f(t)=\tfrac12t^2\|\beta\|_{\rm F}^2+o(t^2)
\]
at each fixed finite experiment. QG9 does not control this remainder uniformly in graph size, source scale, or number of observations.

## 5. The best quadratic output readout at every time

Let \(\mathcal Q_t\) be the linear subspace of centered quadratic polynomials of the actual vector \(Y(t)\). For a real symmetric coefficient matrix \(A\), its elements are
\[
Q_A=Y(t)^{\mathsf T}AY(t)-E[Y(t)^{\mathsf T}AY(t)].
\]
Here \(A\) is a polynomial coefficient matrix, distinct from the scalar source signal used in Section 6. Define
\[
V_f^{(2)}(t)=\|\operatorname{Proj}_{\mathcal Q_t}(f-Ef)\|_2^2.
\tag{QG13}
\]
This is an ordinary Hilbert-space projection, not a conditional expectation onto a sigma-field of quadratic statistics.

Put \(v=Uq_I\). The three pieces of
\[
Q_A=(Z^{\mathsf T}AZ-\operatorname{tr}A)
+2\sqrt t\,Z^{\mathsf T}Av
+t(v^{\mathsf T}Av-Ev^{\mathsf T}Av)
\]
are pairwise orthogonal. Gaussian odd moments and independence prove this immediately. Hence
\[
\begin{aligned}
\operatorname{Var}(Q_A)
&=2\|A\|_{\rm F}^2
+4t\operatorname{tr}(A^2K')
+t^2\operatorname{Var}(v^{\mathsf T}Av),\\
2\|A\|_{\rm F}^2
&\le\operatorname{Var}(Q_A)
\le(2+4t+8t^2)\|A\|_{\rm F}^2.
\end{aligned}
\tag{QG14}
\]
The upper bound uses QG1 and QG9. For the same actual latent observable,
\[
\operatorname{Cov}(f,Q_A)=t\langle A,\beta\rangle_{\rm F}.
\]
The covariance operator of the quadratic polynomials is therefore bounded below by \(2I\) and above by \((2+4t+8t^2)I\) on symmetric matrices. Its inverse, or the elementary variational formula for orthogonal projection, gives the two-sided result
\[
\boxed{\quad
\frac{t^2\|\beta\|_{\rm F}^2}{2+4t+8t^2}
\le V_f^{(2)}(t)
\le\frac{t^2}{2}\|\beta\|_{\rm F}^2
\le4t^2\operatorname{Var}(f),\qquad t\ge0.
\quad}
\tag{QG15}
\]
The upper estimate for a known \(\beta\) uses only the independent Gaussian noise term in QG14. The universal last inequality and the lower comparison additionally use the new original-Ising Gram estimate.

## 6. The original positive source: an inherited curvature, a finite-time readout

Let \(X=\sum_xw_x\sigma_x\), \(w_x\ge0\), \(C=EX^2>0\), and let \(m\) denote the actual full-overlap predictor of \(X^2/C\). The source may extend outside \(I\). Write
\[
g_i=EX\sigma_i,\qquad h_i=g_i^2/C,
\qquad A_X=\sum_i u_i^2h_i^2.
\tag{QG16}
\]
The frozen original-source identity GA16 and GKS/Lebowitz bound GA17 are
\[
\operatorname{Cov}(m,q_iq_j)
=\frac{G_{ij}}C\operatorname{Cov}(X^2,\sigma_i\sigma_j),
\qquad
0\le\operatorname{Cov}(m,q_iq_j)\le2G_{ij}\sqrt{h_i h_j}.
\]
Using the same allocation, GA18 already proves
\[
\|\beta^m\|_{\rm F}^2
\le4\sum_{ij}u_i^2u_j^2K_{ij}h_i h_j
=4(Uh)^{\mathsf T}K'(Uh)\le4A_X.
\tag{QG17}
\]
Thus the new finite-time quadratic-readout consequence is
\[
\boxed{\quad V_m^{(2)}(t)\le2t^2 A_X,\qquad t\ge0.\quad}
\tag{QG18}
\]
This is valid without a uniform bound for \(\operatorname{Var}(m)/A_X\), without a posterior covariance budget, and with the original critical law in the fixed-source finite-observation scope of GA. It leaves the original source and variance denominator unchanged.

## 7. Exact location of the missing response

Let \(m_t=E[m\mid Y(t)]\), and let \(p_{2,t}\) be its centered orthogonal projection onto \(\mathcal Q_t\). Since \(\mathcal Q_t\) consists of functions of \(Y(t)\), it is also the projection in QG13. Orthogonality gives
\[
\boxed{\quad
\operatorname{Var}(m_t)
=V_m^{(2)}(t)
+E[(m_t-1-p_{2,t})^2].
\quad}
\tag{QG19}
\]
The second term is nonnegative and is not bounded here by a uniform multiple of \(t^2A_X\). It is the actual output-space residual after the best quadratic polynomial, with the original output density retained. It is not a formal Hermite tail computed under an independent Gaussian replacement law.

At each fixed finite experiment, GA18 and QG15 imply that this residual is \(o(t^2)\). Its source-relative, size-uniform control is a separate problem. A small quadratic predictor is a lower bound on the amount explained by the full posterior, so it cannot be substituted as an upper bound in the physical deficit interface.

QP supplies the stronger complete-predictor estimate on classes where its actual all-output covariance hypothesis and source variance comparison have been paid. The present result identifies a piece that remains controlled on general cyclic graphs even when that hypothesis fails. For the critical sparse observation mesh constructed in [overlap-signal-23.md](overlap-signal-23.md), QG18 is automatically available once its allocation is fixed; the nonlinear residual and a scale-uniform signal floor are still unpaid.

## Provenance and remaining scope

* [Frozen unit 3.3.6, gaussian-allocation-observation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md), GA11--GA18: exact Gaussian flow, original source insertion and its already proved initial spectral estimate. The relevant formulas were read directly before assigning the present increment.
* [retained-response-22.md](retained-response-22.md), QP1--QP12: the separate all-output posterior hypothesis and its full even-response consequence.
* [overlap-posterior-23.md](overlap-posterior-23.md), SQ1--SQ20: the simultaneous author exploration showing why a prior allocation bound cannot simply be reused pointwise in the cyclic posterior.
* [Session 6, replica-joint-decoupling.md](https://github.com/TheorySwampland/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/replica-joint-decoupling.md), RJ27--RJ29 and RJ31--RJ33, consulted read-only during integration: its spatially contracted four-cycle trace pays conditional covariance concentration, and its operator on complete spin configurations uses four distinct replica pairs. Those are separate objects from the ordered spatial-pair kernel QG5 and its weighted Schur bound; neither result is used as an unproved posterior closure here.

QG6--QG10 are new algebraic consequences of the existing original Ising inequalities; QG13--QG19 develop their finite-time quadratic-readout meaning and its boundary. No independent audit or numerical example scan was performed. No original critical positive deficit, fixed pure-power normalization, complete real-spacing field convergence, Schwartz moment convergence, full OS property, or Möbius/SCT covariance is proved by this note.
