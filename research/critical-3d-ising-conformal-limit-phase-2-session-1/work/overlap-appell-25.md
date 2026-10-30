# Repeated-coordinate source cumulants and the distinct-label fourth tensor

Twenty-sixth exploration batch for phase-2-session-1. Date: 2026-10-30 (Asia/Shanghai). Preceding own batch and continuation anchor: cf97ea70f331d1354eb3f069ea4cafaa6b868d29. The root AGENTS.md and the unit ENTRY.md were read in full. This is an author exploration derivation, not an independent audit or a claim of literature priority.

## Outcome

Every repeated-index entry of the actual fourth connected source tensor is determined exactly by the already paid quadratic tensor. Its entire Frobenius norm is bounded by a universal constant times the original signal. Thus the unpaid fourth-order term in AP6 can be confined to four distinct observation sites.

On the original critical MP mesh the reduction is sharper. The three-equal-one-different sector is explicit; all other repeated-label sectors together cost only \(O(m^{-4}A)\). This distinction matters because increasing mesh spacing does not eliminate the binary identity \(q_i^3=q_i\).

An exact one-coordinate differential equation also explains these contact terms at every finite order. It is equivalent to a fractional-linear dependence on a single hyperbolic tangent. This is a finite binary normalization identity, not a claim that the divergent all-order Appell sum converges. The genuinely distinct-label connected tensor remains unpaid.

## 1. Same original source and allocation

Take two independent replicas of a finite free zero-field ferromagnetic pair-Ising model. Keep the original nonnegative source, variance, overlap, and allocation:
\[
X=\sum_xw_x\sigma_x,\qquad w_x\ge0,\qquad C=EX^2>0,
\]
\[
q_i=\sigma_i\tau_i,\qquad v_i=u_iq_i,\qquad
K'_{ij}=Ev_iv_j=u_i u_jG_{ij}^2,\qquad
0\preceq K'\preceq I.
\tag{AC1}
\]
The finite observed set \(I\) need not contain the source support. Write
\[
f=X^2/C-1,\qquad h_i=(EX\sigma_i)^2/C,\qquad
A=\sum_{i\in I}u_i^2h_i^2.
\]
The joint latent law has \((f,v)\overset{\rm law}=(f,-v)\), by flipping the second replica. Define
\[
B_{ij}=\operatorname{cum}(f,v_i,v_j)=E[fv_iv_j],
\]
\[
T_{ijkl}=\operatorname{cum}(f,v_i,v_j,v_k,v_l).
\tag{AC2}
\]
These tensors can equivalently be computed with \(f\) replaced by its complete-overlap conditional mean. The original-source estimate GA18, also recorded as QG17 and AP6, is
\[
\|B\|_{\rm F}^2\le4A.
\tag{AC3}
\]
This bound is inherited and not re-proved or claimed as new.

All matrix and tensor indices below are ordered. In particular, four different sites contribute \(4!\) tensor entries. Central symmetry and \(Ef=0\) give AP5's exact expression
\[
T_{ijkl}=E[fv_iv_jv_kv_l]
-\sum_{\{a,b\}\subset\{i,j,k,l\}}K'_{ab}B_{cd},
\tag{AC4}
\]
where the sum has six labeled terms and \(c,d\) are the complementary slots. Equal physical indices do not collapse labeled terms.

## 2. The contact identity

Because \(v_i^2=u_i^2\), one has \(B_{ii}=0\). Substituting two equal labels into AC4 gives
\[
\boxed{\quad
T_{iijk}=-2K'_{ij}B_{ik}-2K'_{ik}B_{ij}.
\quad}
\tag{AC5}
\]
Indeed the raw moment is \(u_i^2B_{jk}\), canceled exactly by the \(K'_{ii}B_{jk}\) subtraction. The \(K'_{jk}B_{ii}\) term is zero; each remaining product occurs twice.

This formula includes all further coincidences:
\[
\boxed{\quad
T_{iiij}=-2u_i^2B_{ij},\qquad
T_{iijj}=-4K'_{ij}B_{ij},\qquad
T_{iiii}=0.
\quad}
\tag{AC6}
\]
For the triple contact, the raw moment \(u_i^2B_{ij}\) is subtracted three times, not five times. Thus its coefficient is minus two. These are identities under the actual original law, with every vacuum subtraction retained.

The algebra through AC6 applies more generally to any centrally symmetric binary vector \(v_i=u_iq_i\), with a jointly even centered latent observable \(f\). Ising structure is used when AC3 converts the quadratic tensor into the unchanged source signal.

## 3. Exact multiplicity accounting

Let
\[
\mathcal C_{\rm rep}=\sum_{\substack{i,j,k,l\in I\\
\text{at least two labels coincide}}}T_{ijkl}^2.
\]
For each observed site put
\[
s_i=u_i^2,\qquad
\alpha_i=\sum_{j\ne i}(K'_{ij})^2,\qquad
\beta_i=\sum_{j\ne i}B_{ij}^2,
\]
\[
p_i=\sum_{j\ne i}K'_{ij}B_{ij},\qquad
r_i=\sum_{j\ne i}(K'_{ij})^2B_{ij}^2.
\tag{AC7}
\]
The three possible nonzero multiplicity types give the exact contributions
\[
\begin{aligned}
\mathcal C_{3+1}
&=16\sum_i s_i^2\beta_i,\\
\mathcal C_{2+2}
&=48\sum_i r_i,\\
\mathcal C_{2+1+1}
&=48\sum_i(\alpha_i\beta_i+p_i^2-2r_i).
\end{aligned}
\tag{AC8}
\]
To see the constants, a triple site \(i\) and a singleton \(j\ne i\) have four placements, each with square \(4s_i^2B_{ij}^2\). An unordered pair of doubled sites has six placements, each with square \(16(K'_{ij})^2B_{ij}^2\). Finally, fix the doubled site \(i\) and an unordered pair \(\{j,k\}\) of distinct sites different from \(i\). There are twelve placements, each with square
\(4(K'_{ij}B_{ik}+K'_{ik}B_{ij})^2\). The elementary identity
\[
\sum_{\substack{j<k\\j,k\ne i}}
(a_jb_k+a_kb_j)^2
=\Big(\sum a_j^2\Big)\Big(\sum b_j^2\Big)
+\Big(\sum a_jb_j\Big)^2-2\sum a_j^2b_j^2
\]
then proves the last line. Four equal labels contribute zero.

Adding the three types,
\[
\boxed{\quad
\mathcal C_{\rm rep}
=16\sum_i s_i^2\beta_i
+48\sum_i(\alpha_i\beta_i+p_i^2-r_i).
\quad}
\tag{AC9}
\]
This is a disjoint multiplicity partition, not a union bound that counts a triple contact more than once.

Since \(p_i^2\le\alpha_i\beta_i\), the nontriple part satisfies
\[
0\le\mathcal C_{\rm rep}-\mathcal C_{3+1}
\le96\sum_i\alpha_i\beta_i
\le96\alpha\|B\|_{\rm F}^2,\qquad
\alpha=\max_i\alpha_i.
\tag{AC10}
\]
No sign of an individual \(B_{ij}\) is needed for this estimate.

The prior allocation also gives \(K'^2\preceq K'\). Looking at the \(i\)-th diagonal,
\[
s_i^2+\alpha_i=(K'^2)_{ii}\le K'_{ii}=s_i,
\qquad 0\le s_i\le1.
\]
Consequently AC9--AC10 imply
\[
\mathcal C_{\rm rep}
\le\sum_i(96s_i-80s_i^2)\beta_i
\le\frac{144}{5}\|B\|_{\rm F}^2.
\]
The last inequality is the elementary maximum of the displayed quadratic on \([0,1]\). In particular,
\[
\boxed{\quad
\mathcal C_{\rm rep}\le\frac{576}{5}A\le128A.
\quad}
\tag{AC11}
\]
The constants are not asserted to be optimal. This is a universal original-source contact payment, requiring no posterior spectral hypothesis and no bound on the number of observed sites.

## 4. On the unchanged critical mesh, only the explicit triple sector can lead

Now specialize to MP's original critical sparse mesh and its fixed uniform allocation \(u_i=u_0\). Write
\(K'=u_0^2I+E\). MP5 proves
\[
\alpha=\max_i\sum_{j\ne i}(K'_{ij})^2
=\max_i\sum_jE_{ij}^2\le C_fm^{-4}.
\]
No observation site is deleted. Equations AC8--AC10 give
\[
\boxed{\quad
\mathcal C_{\rm rep}
=16u_0^4\|B\|_{\rm F}^2+\mathcal E_R,\qquad
0\le\mathcal E_R\le96\alpha\|B\|_{\rm F}^2
\le384\alpha A=O_f(m^{-4}A).
\quad}
\tag{AC12}
\]
Thus two doubled sites and one doubled site with two other distinct sites are small in the complete tensor norm. The triple sector is fully explicit rather than discarded. AC12 does not assert a lower bound for \(\|B\|_{\rm F}^2/A\), and hence does not assert that the triple sector is nonvanishing along every critical sequence.

These contact terms are not MP's distinct-label current or FK events. Their smallness follows from the squared row norm of the already specified covariance matrix. No actual FK coincidence probability \(G_{ij}^2\) has been replaced by \(G_{ij}^4\).

## 5. The precise unpaid fourth-order remainder

Define the genuinely distinct-label tensor norm
\[
\mathcal D_4
=\sum_{\substack{i,j,k,l\in I\\\text{all distinct}}}T_{ijkl}^2.
\]
For an unordered four-site set \(S\), let
\(c_S=\operatorname{cum}(f,q_i:i\in S)\). Multilinearity gives
\[
\boxed{\quad
\mathcal D_4
=24\sum_{\substack{S\subset I\\|S|=4}}c_S^2
\prod_{i\in S}u_i^2,\qquad
\|T\|_{\rm F}^2=\mathcal D_4+\mathcal C_{\rm rep}.
\quad}
\tag{AC13}
\]
This is the square-free fourth source coefficient, with the exact ordered/unordered normalization.

Apply AP2 to the entire actual output-polynomial space of degree at most four. AC3 and AC11 yield, for every \(t\ge0\),
\[
\boxed{\quad
V_m^{(\le4)}(t)
\le\left(2t^2+\frac{24}{5}t^4\right)A
+\frac{t^4}{24}\mathcal D_4.
\quad}
\tag{AC14}
\]
On the MP mesh the sharper form is
\[
\boxed{\quad
V_m^{(\le4)}(t)
\le\left[
2t^2+\left(\frac83u_0^4+16\alpha\right)t^4
\right]A+\frac{t^4}{24}\mathcal D_4,
\qquad \alpha=O_f(m^{-4}).
\quad}
\tag{AC15}
\]
The polynomial spaces of degrees two and four need not be orthogonal in the actual output law; AP2 already pays their mixing. The decomposition in AC13 is instead an orthogonal split of tensor coordinates.

The source-weighted open paths in MP12--MP20 pay candidate norms for the distinct-label tensor. A domination of the actual \(T_{ijkl}\), with all six vacuum subtractions, by those paths has not been proved here. AC14--AC15 isolate exactly that finite-order target. They do not insert a smaller polynomial predictor as an upper bound for the full physical even response.

## 6. An exact binary recurrence at every finite order

The contact mechanism is not limited to four slots. Define near the origin
\[
M(z)=Ee^{z\cdot v},\qquad
N(z)=E[fe^{z\cdot v}],\qquad R(z)=N(z)/M(z).
\]
For every fixed finite experiment, \(M,N\) are entire and \(M(0)=1\), so the ratio is analytic in a neighborhood of zero. Its derivatives are the mixed source cumulants. The identities
\(\partial_i^2M=u_i^2M\) and \(\partial_i^2N=u_i^2N\) give
\[
\boxed{\quad
\partial_i^2R+
2(\partial_i\log M)\partial_iR=0.
\quad}
\tag{AC16}
\]
Let \(J\) be any finite labeled occurrence list, allowing repetitions. Differentiate AC16 in its slots and set \(z=0\). With
\(\mathcal C_L=\operatorname{cum}(f,v_\ell:\ell\in L)\),
\[
\boxed{\quad
\mathcal C_{\{i,i\}\cup J}
=-2\sum_{S\subseteq J}
\operatorname{cum}(v_i,v_s:s\in S)\,
\mathcal C_{\{i\}\cup(J\setminus S)}.
\quad}
\tag{AC17}
\]
The subset sum is over occurrences, so it automatically retains binomial multiplicities. For \(S=\varnothing\) the first factor means \(Ev_i\). Joint central symmetry kills the odd terms and reduces the two-slot case of AC17 to AC5. This is a finite-derivative identity; exchanging an infinite sum with the actual likelihood is unnecessary.

There is also an exact coordinate solution. Fix real fields \(z_{-i}\) on all other coordinates and use their actual tilted latent law \(E_{-i}\). Put
\[
a=E_{-i}f,\qquad b=E_{-i}q_i,\qquad
c=\operatorname{Cov}_{-i}(f,q_i),\qquad
\tau_i=\tanh(u_i z_i).
\]
Separating the two values of \(q_i\) gives
\[
\boxed{\quad
R(z)=a+c\,\frac{\tau_i}{1+b\tau_i}.
\quad}
\tag{AC18}
\]
For real finite \(z_i\), \(|b|\le1\) and \(|\tau_i|<1\), so the denominator is positive. Its dependence on the other coordinates is retained. At complex fields, zeros of this denominator can and do obstruct a uniform Taylor radius, as in AP9--AP10.

For coordinate Gaussian observations the spin-square part of the likelihood is constant, and the actual posterior is obtained by evaluating the same \(R\) at \(z_i=\sqrt t\,Y_i\). Thus AC18 resums repeated powers of one coordinate inside the genuine likelihood. It does not factorize the multivariate denominator, replace the overlap input by independent bits, or pay a dimension-uniform sum over distinct coordinate sets. The companion [full-channel manuscript](retained-response-25.md) develops that separate square-free normalization route; the contact identities and estimates above do not depend on its theorem.

## Provenance and remaining task

AP1--AP8 in [overlap-appell-24.md](overlap-appell-24.md) supply the actual Appell construction, finite-degree projection bound, six-term vacuum subtraction and original-source normalization. The quadratic source budget is the inherited GA18/QG17 estimate, recorded in [overlap-quadratic-23.md](overlap-quadratic-23.md). MP5 and MP12--MP20 in [overlap-signal-24.md](overlap-signal-24.md) supply the original critical mesh's off-diagonal squared-row bound and paid path geometry. These inputs were read for the present derivation; unchanged statements were not independently audited.

The new statements are AC5--AC12's complete contact reduction and its critical refinement, AC13--AC15's precise remaining four-distinct target, and AC16--AC18's finite binary normalization identities. No numerical scan was performed. The four-distinct connected source tensor, the complete critical posterior response, the all-scale original signal floor, and the full non-Gaussian conformal-limit target remain open.

