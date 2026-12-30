# Normalized even response on an articulation observation class

Eighteenth exploration batch for phase-2-session-1. Date: 2026-10-29 (UTC). Starting published main: `1f531937af2adc23b6327716f3c21a77b242da7f`. The root AGENTS.md and unit ENTRY.md were read in full. These are author derivations, without an independent review or a claim of literature priority.

This manuscript continues the source-local current-cycle estimates in [retained-response-16.md](retained-response-16.md) and proves a normalization-preserving actual even-response bound on the stated articulation observation class. The original source, the shared independent reveal mask, and the actual Gaussian or reveal output law are retained throughout. The fixed critical cubic-lattice extension remains open.

## Outcome

A normalization-preserving source-cycle comparison can be proved for the following actual class. Remove one vertex \(o\) from a finite free zero-field ferromagnet, and observe at most one site in each resulting component. These components may contain arbitrary cycles. Keep an arbitrary nonnegative original linear spin source, including source weight outside the observed sites.

Assume that every observed site satisfies \(G_{oi}\le\theta_*<1\). If the same independent reveal mask has probabilities \(p_i=s u_i^2\), with the original allocation \(D_u(G\circ G)D_u\preceq I\), then
\[
\operatorname{Var}\bigl(E[X^2/C\mid J,q_J]\bigr)
\le L_{\theta_*}(s)s^2A,
\qquad A=\sum_i u_i^2g_i^4/C^2,
\]
with an explicit dimension-free \(L_{\theta_*}(s)\). The actual denominator is paid before averaging over the mask. When \(\theta_*\le1/2\),
\[
\boxed{\quad
\operatorname{Var}\bigl(E[X^2/C\mid J,q_J]\bigr)
\le3s^2A,\qquad 0\le s\le1/16.
\quad}
\]
The actual Gaussian experiment at the same admissible strengths separately satisfies
\[
\boxed{\quad
\operatorname{Var}(m_t^{\mathrm G})\le3t^2A,\qquad
\delta_t^{\mathrm G}\ge\frac34tA,\qquad 0<t\le1/16.
\quad}
\]
The Gaussian statement follows from the proved reveal upper bound, the inherited Gaussian-to-reveal upper comparison, and the inherited Gaussian odd lower bound. No equality between the two channels is asserted.

Equal-source stars with \(n\) leaves and \(\tanh J_n=n^{-1/4}\) give a concrete family with \(A_n\ge1/2\), maximal source mark tending to zero, and \(\|G_{\rm leaves}\|\asymp\sqrt n\). At \(t=1/16\) their actual Gaussian physical contrast is at least \(3/128\). The center degree grows and the couplings vary with \(n\); this is not the fixed nearest-neighbor critical cubic lattice.

The exact mechanism connects to KC: the actual even response is bounded by a fixed multiple of the expected number of parallel two-edge cycles between two independent marked source-current components, under the same reveal mask. The proof uses special original-spin factorization at the articulation vertex to retain the likelihood denominator. It does not replace a current component graph by an Ising graph.

## 1. Original source and a normalized two-site current inequality

Work first on any finite free, zero-field ferromagnetic pair-Ising graph with finite nonnegative couplings. Let
\[
X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad C=EX^2>0,
\]
\[
G_{ij}=E\sigma_i\sigma_j,\quad K_{ij}=G_{ij}^2,\quad
g_i=EX\sigma_i,\quad h_i=g_i^2/C.
\tag{NR1}
\]
Use two independent original replicas and \(q_i=\sigma_i\tau_i\). The even and odd source densities are
\[
m=E[X^2/C\mid q],\qquad r=E[XX'/C\mid q].
\]
For a finite independent mask \(J\), the actual even response is
\[
V^{\mathrm E}(p)=
\operatorname{Var}(E[X^2/C\mid J,q_J])
=E_J\operatorname{Var}(E[X^2/C\mid q_J]),
\quad P(i\in J)=p_i.
\tag{NR2}
\]
The equality uses independence of \(J\) from the spins, so the conditional mean of the displayed source is one for every \(J\).

Let \(Q_w\) and its marked sourced-plus-vacuum component \(S\) be exactly the original current experiment in KC1--KC3. In particular
\[
Q_w(i\in S)=h_i,\qquad
B_{ij}:=Q_w(i,j\in S)
\le2G_{ij}\sqrt{h_i h_j},
\quad B_{ii}=h_i.
\tag{NR3}
\]
These switching/two-visit inputs, including repeated source marks, retain their original attributions.

For distinct observed sites, put
\[
c_{ij}:=\operatorname{Cov}(m,q_iq_j)
=\frac{G_{ij}}{C}\operatorname{Cov}(X^2,\sigma_i\sigma_j),
\qquad k=K_{ij}.
\]

### Proposition NR-A: the source-current comparison retains the two-site denominator

For every such original ferromagnet and positive source,
\[
\boxed{\quad
0\le c_{ij}\le(1-K_{ij})B_{ij}.
\quad}
\tag{NR4}
\]
Consequently
\[
\boxed{\quad
\operatorname{Var}(E[X^2/C\mid q_i,q_j])
=\frac{c_{ij}^2}{1-K_{ij}^2}
\le\frac{1-K_{ij}}{1+K_{ij}}B_{ij}^2
\le B_{ij}^2.
\quad}
\tag{NR5}
\]

**Proof.** Fair coloring of the source-current components has law \(m\mu\). After exposing the full marked component \(S\), the remaining two currents are vacuum currents on the free deleted domain \(D=V\setminus S\), as in KC-A. Their fair coloring is the original overlap law on that deleted graph. The marked component color is an independent fair sign. Thus the exact source pair response is
\[
K_{ij}+c_{ij}
=B_{ij}
+E_{Q_w}\left[
 1_{\{i,j\notin S\}}G_D(i,j)^2
\right].
\tag{NR6}
\]
If precisely one site lies in \(S\), the product of its fair color with the outside color has zero mean.

GKS for free domain deletion gives \(G_D(i,j)^2\le K_{ij}\). Since
\(Q_w(i,j\notin S)\le1-B_{ij}\), NR6 yields
\[
K_{ij}+c_{ij}\le
B_{ij}+K_{ij}(1-B_{ij}).
\]
This proves the upper bound in NR4. The lower bound follows from original-source GKS applied to the covariance in the definition of \(c_{ij}\).

The two-site base density relative to fair labels is
\(1+K_{ij}q_iq_j\). Global allocation flip makes the even numerator exactly \(c_{ij}q_iq_j\). Hence its actual variance is \(c_{ij}^2/(1-K_{ij}^2)\). Distinct spins in a finite model with finite couplings have \(K_{ij}<1\); disconnected sites give the zero case. Substituting NR4 proves NR5. \(\square\)

NR5 is a full-reveal normalized inequality, not a time-zero expansion. It pays precisely the two-site source-cycle comparator. No conditional domain-deletion comparison after arbitrary mixed-sign overlap records is inferred from this proof.

## 2. The articulation observation class

Let \(o\) be a vertex. Write \((V_b)_b\) for the connected components of the graph after deleting \(o\). There are no edges between different \(V_b\)'s. Observe at most one site from each \(V_b\), and do not observe \(o\). Index the observed branches by their observed site \(i\in I\); branches with no observation remain part of the source.

The graph inside each branch is unrestricted. Source weights \(w_x\ge0\) are arbitrary on all branches and at \(o\). Define, in one original replica,
\[
Y_b=\sum_{x\in V_b}w_x\sigma_o\sigma_x,\qquad
\eta_i=\sigma_o\sigma_i\quad(i\in I),
\]
\[
Y=w_o+\sum_bY_b,\qquad X=\sigma_oY,\qquad
m_b=EY_b,\quad M=EY=w_o+\sum_bm_b,
\]
\[
\theta_i=E\eta_i=G_{oi},\qquad r_i=\theta_i^2.
\tag{NR7}
\]
The symbol \(r_i\) in this section is a branch correlation parameter, not the odd source density \(r\).

Conditional on \(\sigma_o\), the branches are independent. Changing the sign of \(\sigma_o\) and of all spins in a branch preserves their relative-spin law. Therefore the relative branch configurations, and hence the pairs \((Y_i,\eta_i)\), are independent across branches and independent of the fair root sign. This is an exact disintegration of the original ferromagnet, not a graph approximation.

With an independent replica, put \(q_o=\sigma_o\tau_o\) and \(\xi_i=\eta_i\eta'_i\). Then
\[
q_i=q_o\xi_i,\qquad
q_o\text{ is fair},\quad
(\xi_i)_{i\in I}\text{ are independent},\quad E\xi_i=r_i.
\tag{NR8}
\]
Thus the original observed spin and overlap covariances are
\[
G_{ij}=\theta_i\theta_j\quad(i\ne j),\qquad
K_I=\operatorname{diag}(1-r_i^2)+rr^{\mathsf T},
\tag{NR9}
\]
where the vector in the last expression has entries \(r_i\).

For any deterministic revealed set \(J\subset I\), the actual overlap density relative to independent fair labels is
\[
\begin{aligned}
D_J(q)
&=\frac12\prod_{i\in J}(1+r_iq_i)
 +\frac12\prod_{i\in J}(1-r_iq_i)\\
&=\prod_{i\in J}\sqrt{1-r_i^2}\,
 \cosh\left(\sum_{i\in J}\operatorname{atanh}(r_i)q_i\right).
\end{aligned}
\tag{NR10}
\]
Assume \(0\le\theta_i\le\theta_*<1\) for all observed branches. Then
\[
D_J(q)\ge\prod_{i\in J}\sqrt{1-r_i^2}>0.
\tag{NR11}
\]
The number of revealed sites need not be bounded. The cost of NR11 will be averaged over the same mask, using its spectral budget.

## 3. Original-source coefficients are controlled by their pair terms

For an observed branch, define the two original branch covariances
\[
\alpha_i=\operatorname{Cov}(Y_i,\eta_i),\qquad
\beta_i=\operatorname{Cov}(Y_i^2,\eta_i).
\tag{NR12}
\]
They are nonnegative. Indeed
\[
\alpha_i=\sum_{x\in V_i}w_x
 [G_{xi}-G_{ox}G_{oi}]\ge0
\]
by GKS on the products \(\sigma_o\sigma_x,\sigma_o\sigma_i\), and
\[
\beta_i=\sum_{x,y\in V_i}w_xw_y
 \operatorname{Cov}(\sigma_x\sigma_y,\sigma_o\sigma_i)\ge0.
\]
Also \(m_b=\sum_{x\in V_b}w_xG_{ox}\ge0\), so \(M-m_i\ge0\).

For an even set \(T\subset I\), let
\[
c_T=\frac{E\sigma_T}{C}\operatorname{Cov}(X^2,\sigma_T).
\]
For a pair, this is precisely \(c_{\{i,j\}}=c_{ij}\) from NR4. Define
\[
d_i=\frac{\theta_i}{C}
 [\beta_i+2\alpha_i(M-m_i)]\ge0,\qquad
e_{ij}=\frac{2\theta_i\theta_j\alpha_i\alpha_j}{C}\ge0.
\tag{NR13}
\]
Then, for every even \(T\) with \(|T|\ge2\),
\[
\boxed{\quad
c_T=
\sum_{i\in T}d_i r_{T\setminus\{i\}}
+\sum_{\{i,j\}\subset T}e_{ij}r_{T\setminus\{i,j\}},
\qquad r_A=\prod_{i\in A}r_i.
\quad}
\tag{NR14}
\]

**Proof.** For even \(T\), \(\sigma_T=\prod_{i\in T}\eta_i\), while \(X^2=Y^2\). Independence of the relative branches gives
\[
\begin{aligned}
\operatorname{Cov}(Y^2,\eta_T)
={}&\sum_{i\in T}
 [\beta_i+2\alpha_i(M-m_i)]\theta_{T\setminus\{i\}}\\
&+2\sum_{\{i,j\}\subset T}
 \alpha_i\alpha_j\theta_{T\setminus\{i,j\}}.
\end{aligned}
\]
This follows by expanding \(Y^2\) into its one-branch squares and its cross-branch products. It requires no signed change of probability measure. Multiply by \(E\sigma_T/C=\theta_T/C\) to obtain NR14. The polynomial identity includes \(\theta_i=0\) directly. Odd sets have zero numerator because the independent root sign appears to an odd power. \(\square\)

For \(|T|=2\),
\(c_{ij}=d_i r_j+d_jr_i+e_{ij}\). Consequently
\[
\begin{aligned}
\sum_{\{i,j\}\subset T}c_{ij}r_{T\setminus\{i,j\}}
={}&(|T|-1)\sum_{i\in T}d_i r_{T\setminus\{i\}}\\
&+\sum_{\{i,j\}\subset T}e_{ij}r_{T\setminus\{i,j\}}.
\end{aligned}
\]
All coefficients are nonnegative, so
\[
\boxed{\quad
0\le c_T\le
\sum_{\{i,j\}\subset T}c_{ij}r_{T\setminus\{i,j\}}.
\quad}
\tag{NR15}
\]
This is where the actual nonnegative linear source enters. It is not a statement for an arbitrary even function of the leaf overlaps.

For the exact conditional mean \(m_J=E[X^2/C\mid q_J]\), Fourier expansion under the fair reference labels gives
\[
m_J(q)-1=\frac{N_J(q)}{D_J(q)},\qquad
N_J(q)=\sum_{\substack{T\subset J\\ |T|\ {\rm even},\ |T|\ge2}}c_Tq_T.
\tag{NR16}
\]
Thus
\[
\operatorname{Var}_{\mu_J}m_J
=E_*\frac{N_J^2}{D_J}
\le \left(\prod_{i\in J}\lambda_i\right)
 \sum_{\substack{T\subset J\\ |T|\ {\rm even},\ |T|\ge2}}c_T^2,
\qquad
\lambda_i=(1-r_i^2)^{-1/2}.
\tag{NR17}
\]
The true output law has not been changed: NR17 follows from its exact denominator in NR16, then NR11 and orthogonality under the explicitly stated fair integration reference.

## 4. Averaging the denominator over the same mask

Let \(J\) have the original independent probabilities \(p_i\), and assume
\[
H=D_{\sqrt p}K_ID_{\sqrt p},\qquad
\|H\|_{\rm op}\le s.
\]
By NR9, \(K_I\succeq rr^{\mathsf T}\), hence
\[
\sum_i p_i r_i^2\le s.
\tag{NR18}
\]
This controls the mask-averaged denominator cost without any bound on \(\sum_i p_i\).

Put
\[
Z_\lambda=\prod_i(1-p_i+p_i\lambda_i),\qquad
\widehat p_i=\frac{p_i\lambda_i}{1-p_i+p_i\lambda_i}.
\]
For every fixed set \(T\),
\[
E_J\left[\left(\prod_{i\in J}\lambda_i\right)1_{\{T\subset J\}}\right]
=Z_\lambda\prod_{i\in T}\widehat p_i.
\tag{NR19}
\]
The hatted probabilities are an algebraic device for evaluating the upper-bound sum; the actual experiment and its mask remain the original \(p_i\)'s.

Define
\[
\lambda_*=(1-\theta_*^4)^{-1/2},\qquad
c_*=\frac1{\sqrt{1-\theta_*^4}
                 (1+\sqrt{1-\theta_*^4})}.
\]
The elementary identity
\[
\frac{(1-r^2)^{-1/2}-1}{r^2}
=\frac1{\sqrt{1-r^2}(1+\sqrt{1-r^2})}
\]
and its limit at \(r=0\) give
\[
Z_\lambda\le e^{c_*s},\qquad
\widehat p_i\le\lambda_*p_i,\qquad
R:=\sum_i\widehat p_i r_i^2\le\lambda_*s.
\tag{NR20}
\]

By NR15 and Cauchy--Schwarz over the unordered pairs in \(T\),
\[
c_T^2\le { |T|\choose2}
 \sum_{\{i,j\}\subset T}c_{ij}^2r_{T\setminus\{i,j\}}^2.
\]
Insert this into NR17--NR19 and sum first over the selected pair. For each pair, the remaining set has even size. If
\[
F(R)=\left(1+\frac{R^2}{2}\right)\cosh R+2R\sinh R,
\]
then
\[
\sum_{\substack{A\subset I\setminus\{i,j\}\\|A|\ {\rm even}}}
 {|A|+2\choose2}\prod_{k\in A}\widehat p_k r_k^2
\le
\sum_{\substack{k\ge0\\k\ {\rm even}}}
 {k+2\choose2}\frac{R^k}{k!}
=F(R).
\]
The inequality uses the elementary symmetric-sum bound by \(R^k/k!\). Therefore the fully normalized response satisfies
\[
\boxed{\quad
V^{\mathrm E}(p)
\le\lambda_*^2e^{c_*s}F(\lambda_*s)
 \sum_{i<j}p_i p_jc_{ij}^2.
\quad}
\tag{NR21}
\]
Every step is under the same source and the same initial reveal probabilities. In particular, there is no bound on a raw global two-current likelihood or on all unmarked cycles.

## 5. A normalized comparison with source-local current cycles

Take the two independent genuine source-current samples from KC, with marked components \(S_1,S_2\), and use the same independent mask \(J\) with probabilities \(p_i\). Let
\[
\Gamma_2(p)=
E\binom{|J\cap S_1\cap S_2|}{2}
=\sum_{i<j}p_i p_jB_{ij}^2.
\tag{NR22}
\]
This is the expected number of unordered two-edge cycles between the two marked vertices of the KC bipartite component graph. It is a cycle count, not the probability of at least one cycle.

The general original-source inequality NR4 gives
\(\sum_{i<j}p_i p_jc_{ij}^2\le\Gamma_2(p)\). Thus NR21 proves the promised normalization-preserving comparison:
\[
\boxed{\quad
V^{\mathrm E}(p)
\le C_{\theta_*}(s)\,\Gamma_2(p),\qquad
C_{\theta_*}(s)=\lambda_*^2e^{c_*s}F(\lambda_*s).
\quad}
\tag{NR23}
\]
The independent source-current samples in NR22 have not been identified with posterior-coupled samples. The comparison is an inequality proved by the original-spin factorization and the actual denominator NR10--NR21.

Let \(\mathcal S_p=\sum_i p_i h_i^2\). The inherited two-visit bound NR3 gives
\[
\begin{aligned}
\Gamma_2(p)
&\le2\sum_{i\ne j}p_i p_jK_{ij}h_i h_j\\
&\le2(D_{\sqrt p}h)^{\mathsf T}
       H(D_{\sqrt p}h)
\le2s\mathcal S_p.
\end{aligned}
\tag{NR24}
\]
For \(p_i=s u_i^2\), \(D_uK_ID_u\preceq I\), one has
\(\mathcal S_p=sA\). Combining NR23 and NR24 yields
\[
\boxed{\quad
V^{\mathrm E}(su_i^2)
\le L_{\theta_*}(s)s^2A,\qquad
L_{\theta_*}(s)=
2\lambda_*^2e^{c_*s}F(\lambda_*s).
\quad}
\tag{NR25}
\]
The constants are independent of the branch sizes, their internal cycle counts, the source amplitude, the number of observations, and the full spin covariance norm. No estimate on the total coupling of branch cycles is required.

### A convenient explicit window

If \(\theta_*\le1/2\), then \(\lambda_*,c_*\le16/15\). Also
\(F(R)\le e^R(1+2R+R^2/2)\). For \(0\le s\le1/16\),
\[
\begin{aligned}
L_{\theta_*}(s)
&\le2(16/15)^2 e^{(32/15)s}
 \left(1+\frac{32s}{15}+\frac{128s^2}{225}\right)\\
&\le\frac{512}{225}\,\frac{15}{13}\,\frac{511}{450}<3.
\end{aligned}
\tag{NR26}
\]
The last line uses \(e^{2/15}\le(1-2/15)^{-1}=15/13\). Thus NR25 has the uniform coefficient three stated in the outcome.

## 6. Actual reveal and Gaussian physical margins

The inherited allocation identities give, for either actual output,
\[
\delta_{\rm out}=E r_{\rm out}^2-\operatorname{Var}(m_{\rm out}),
\qquad
0\le\delta_{\rm out}\le
\delta_X=\frac{3C^2-EX^4}{2C^2}.
\]
They apply to the original positive source and the original overlap law on this finite ferromagnet.

For completeness, the reveal odd lower bound follows directly in the same experiment. With \(p_i=su_i^2\), set
\(Z=\sum_{i\in J}h_iq_i\). Then
\[
E[r_JZ]=sA,\qquad
EZ^2=\sum_i p_i h_i^2+\sum_{i\ne j}p_i p_jK_{ij}h_i h_j
\le(1+s)sA.
\]
Projection gives \(E r_J^2\ge sA/(1+s)\). Hence, on the window in NR26,
\[
\boxed{\quad
\delta^{\mathrm E}(su_i^2)
\ge\left(\frac{s}{1+s}-3s^2\right)A
\ge\frac34sA,\qquad 0<s\le1/16.
\quad}
\tag{NR27}
\]
The final inequality follows from
\(1/(1+s)-3s\ge16/17-3/16=205/272>3/4\).

Now use the actual coordinate Gaussian experiment
\[
Y_i(t)=\sqrt t\,u_iq_i+Z_i,\qquad Z_i\text{ independent standard normal}.
\]
The upper half of ER27, whose forward comparison does not require a reverse-cavity assumption, gives
\[
V^{\mathrm G}(t)\le
V^{\mathrm E}\bigl(v(tu_i^2):i\in I\bigr).
\]
Here \(v(x)\) is the fair-bit Gaussian explained variance. ER28 gives \(v(x)\le x\); independent-reveal monotonicity therefore gives
\[
V^{\mathrm G}(t)\le V^{\mathrm E}(tu_i^2)
\le3t^2A,\qquad 0\le t\le1/16.
\]
Separately, GA19 gives the actual Gaussian odd lower bound
\(E(r_t^{\mathrm G})^2\ge tA/(1+t)\). These are two bounds inside the Gaussian physical identity, not a subtraction of two channel-order statements. Consequently
\[
\boxed{\quad
V^{\mathrm G}(t)\le3t^2A,\qquad
\delta_t^{\mathrm G}\ge
\left(\frac{t}{1+t}-3t^2\right)A
\ge\frac34tA,\qquad 0<t\le1/16.
\quad}
\tag{NR28}
\]
There is no assertion that a Gaussian experiment and a reveal experiment with the same numerical parameter have equal responses.

For a general fixed \(\theta_*<1\), NR25 and the same argument give
\[
\delta_t^{\mathrm G}\ge
\left(\frac{t}{1+t}-L_{\theta_*}(t)t^2\right)A
\]
on any fixed sufficiently small window, since \(L_{\theta_*}(t)\) is continuous and finite at zero. The explicit coefficient-three window is used only to give transparent numerical constants.

## 7. A genuine collective family with a positive signal floor

Let the original graph be a star with center \(o\) and \(n\ge16\) leaves. Set
\[
\theta_n=\tanh J_n=n^{-1/4},\qquad
X_n=\sum_{i=1}^n\sigma_i,\qquad I_n=\{1,\ldots,n\}.
\]
These are actual free ferromagnets with uniformly bounded original edge couplings, since \(\theta_n\le1/2\). The source is the positive sum of all observed leaf spins; no source predictor or surrogate Gaussian field is substituted.

Write
\[
d_n=1+(n-1)n^{-1/2},\qquad
b_n=1+(n-1)n^{-1}=2-\frac1n.
\]
The exact original quantities are
\[
C_n=nd_n,\qquad g_i=d_n,\qquad h_i=d_n/n,
\]
\[
\|G_{I_n}\|_{\rm op}=d_n\asymp\sqrt n,\qquad
\|K_{I_n}\|_{\rm op}=b_n.
\tag{NR29}
\]
Choose \(u_i^2=1/b_n\), so the original allocation is admissible with top eigenvalue one. Its signal is
\[
A_n=\frac{d_n^2}{nb_n}\ge\frac12,
\qquad \max_i h_i=\frac{d_n}{n}\longrightarrow0.
\tag{NR30}
\]
Indeed \(d_n\ge\sqrt n\) and \(b_n\le2\).

NR28 therefore gives a uniform actual-output margin:
\[
\boxed{\quad
\operatorname{Var}(m_{n,t}^{\mathrm G})\le3t^2A_n,\qquad
\delta_{n,1/16}^{\mathrm G}\ge\frac{3}{128}.
\quad}
\tag{NR31}
\]
The reveal experiment has the same stated lower constant at \(s=1/16\), by its separate proof NR27.

This family simultaneously has vanishing individual source marks, a positive original admissible signal, an unbounded collective spin covariance eigenvalue, and a paid fixed-time even-response estimate. The original center degree grows with \(n\), and the couplings \(J_n\) vary with \(n\). It is not a sequence of observations in the fixed critical cubic state.

## 8. Scope, provenance, and remaining extension

The main theorem concerns the original ferromagnet on the stated articulation class. Hidden branches may have arbitrary cycles, large covariance modes, and arbitrary source support. The only observation restriction is at most one site per branch, with \(G_{oi}\le\theta_*<1\). The source coefficients \(\alpha_i,\beta_i\ge0\) use its original nonnegative linear source and GKS. Arbitrary even functions on the same mixture prior do not inherit NR14--NR15.

The normalized source-cycle comparison NR23 is the new link to KC. It is proved without suppressing the denominator and without relabelling two independent source-current samples as a common-output posterior pair. Its two-edge cycle count is controlled by the same mask probabilities and the same original source profile.

The cubic lattice does not split into a growing number of independent branches after deleting one vertex. Nor does sparse observation in a connected branch make the branch variables in NR8 independent. Thus the factorization and coefficient identity cannot be inferred merely from separated masks, the original spectral budget, or the KC component graph. A corresponding normalization-preserving estimate with many observations in a single interacting branch remains open.

The current-color representation, marked-component factorization, and two-visit bound are inherited from the sources recorded in [retained-response-16.md](https://github.com/TheorySwampland/ising-model-cache/blob/1f531937af2adc23b6327716f3c21a77b242da7f/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-16.md), KC1--KC7. Their original frozen source is [source-cluster-collision.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-cluster-collision.md), together with [current-color-source.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md). Both full frozen notes were read in the preceding KC batch and their exact source normalization is retained here. NR4--NR6 are the new consequence of that factorization.

The Gaussian transfer uses the upper comparison ER27--ER29 of [retained-response-13.md](https://github.com/TheorySwampland/ising-model-cache/blob/1f531937af2adc23b6327716f3c21a77b242da7f/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-13.md) and GA19 of the frozen [gaussian-allocation-observation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md); their needed statements were read directly for this deduction. The actual physical identity and posterior FKG comparison are the same adopted GA inputs. No new external theorem or numerical scan is used to establish NR4--NR31.

The earlier forest full-allocation theorem FT and source deletion transport DT remain distinct. The present result pays a uniform weak-observation even bound on its observation class, including internally cyclic branches; it does not extend the forest Gram identity or transport one overlap output into a different one. The original critical cubic-lattice deficit floor and the complete conformal scaling-limit problem remain open.

