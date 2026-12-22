# Normalized even response with two observations in each articulation branch

Nineteenth exploration batch for phase-2-session-1. Date: 2026-10-29 (UTC). Starting published main: c2dee357a8aec69ab20467a588e44bd14622b964. The unit ENTRY.md was reread in full; the unchanged repository instructions and source boundaries remain in force. These are author derivations, without an independent review or a claim of literature priority.

This manuscript extends the actual-law theorem in [retained-response-17.md](retained-response-17.md), NR7--NR28, from one observed site to at most two observed sites in each articulation branch. It retains an arbitrary original nonnegative linear spin source, each pair's actual overlap marginal, the original independent coordinate mask, and the shared output denominator. Internally cyclic branches are allowed. The fixed critical cubic-lattice extension remains open.

## Outcome

Let deletion of a vertex \(o\) split a finite free zero-field ferromagnet into branches. Observe at most two vertices in each branch and do not observe \(o\). Assume
\[
G_{oi}\le\theta_*<1
\quad\text{at every observed site},\qquad
K_{ij}=G_{ij}^{\,2}\le\kappa_*<1
\quad\text{for each observed pair in one branch}.
\]
The two caps are separate hypotheses: small correlation with the articulation vertex does not by itself bound the correlation between two sites in one branch.

For the original admissible allocation
\(D_uKD_u\preceq I\), the same independent reveal mask
\(p_i=su_i^2\), and the original positive source, the actual even response satisfies
\[
\boxed{\quad
\operatorname{Var}\bigl(E[X^2/C\mid J,q_J]\bigr)
\le L_{\theta_*,\kappa_*}(s)s^2A,
\qquad A=\sum_i u_i^2g_i^4/C^2,
\quad}
\]
where \(L_{\theta_*,\kappa_*}(s)\) is explicit, finite at zero, and independent of the number and sizes of branches, their internal cycles, and the full spin covariance norm.

The proof absorbs each observed pair's internal correlation into its actual marginal. Only the common root sign remains to be normalized. Original-source GKS supplies an additional bound on centered branch-source coefficients; this pays the new source terms created by a fully observed pair. The local odd-feature Gram matrix has negative off-diagonal entries, so coefficientwise estimates are made in a dominating orthogonal coefficient space, with a proved contraction to the actual \(L^2\) space.

A convenient explicit window is
\[
\boxed{\quad
\theta_*\le\tfrac12,\quad\kappa_*\le\tfrac14
\ \Longrightarrow\
V^{\mathrm E}(su_i^2)\le64s^2A
\quad(0\le s\le1/64).
\quad}
\]
The inherited Gaussian upper comparison and the separate Gaussian odd lower bound then give, for the same admissible strengths,
\[
\boxed{\quad
V^{\mathrm G}(t)\le64t^2A,\qquad
\delta_t^{\mathrm G}\ge\tfrac23tA
\quad(0<t\le1/256).
\quad}
\]
No equality between reveal and Gaussian experiments is asserted.

An explicit depth-two star retains both interacting observed sites in every branch, has \(A_n\ge9/37\), \(\max_i h_i\to0\), and \(\|G_{I_n}\|\asymp\sqrt n\). Its actual Gaussian contrast at \(t=1/256\) is at least \(3/4736\). This family certifies a positive signal with interacting observation blocks; its center degree grows and its gateway couplings vary with \(n\), so it is not the fixed critical cubic lattice.

## 1. Model, source, and observation class

Use the original finite free zero-field pair-Ising model with finite nonnegative couplings. Let
\[
X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad C=EX^2>0,
\]
\[
G_{ij}=E\sigma_i\sigma_j,\quad K_{ij}=G_{ij}^2,\quad
g_i=EX\sigma_i,\quad h_i=g_i^2/C.
\tag{NB1}
\]
Two independent original replicas give \(q_i=\sigma_i\tau_i\).
The observation set \(I\) excludes a distinguished vertex \(o\).
Let \((V_b)_b\) be the components of the graph after deleting \(o\), and suppose
\[
|I\cap V_b|\le2.
\tag{NB2}
\]
There is no restriction on the graph inside a branch. Source weights are allowed everywhere, including \(o\) and branches containing no observation.

Use the relative-spin variables
\[
\eta_i=\sigma_o\sigma_i,\qquad
Y_b=\sum_{x\in V_b}w_x\sigma_o\sigma_x,\qquad
Y=w_o+\sum_bY_b,\qquad X=\sigma_oY,
\]
\[
m_b=EY_b,\qquad M=EY=w_o+\sum_bm_b,\qquad
\theta_i=E\eta_i=G_{oi},\qquad r_i=\theta_i^2.
\tag{NB3}
\]
As in NR7--NR8, the relative configurations in distinct branches are independent and are independent of the fair root spin. This follows by conditioning on the original root spin and applying simultaneous spin flip in each branch. Thus it is an exact original-spin disintegration.

The symbol \(r_i\) is a root-correlation parameter, distinct from the odd source density. Assume
\[
0\le\theta_i\le\theta_*<1,\qquad
0\le K_{ij}\le\kappa_*<1
\quad\text{if }\{i,j\}=I\cap V_b.
\tag{NB4}
\]
For example, these are paid original-model conditions whenever the sum of couplings incident to each observed vertex is at most a fixed \(J_{\mathrm{loc}}<\infty\): for every \(j\ne i\),
\[
G_{ij}
=E\!\left[\sigma_j\tanh\!\left(\sum_xJ_{ix}\sigma_x\right)\right]
\le\tanh J_{\mathrm{loc}}.
\]
One can then take
\(\theta_*=\tanh J_{\mathrm{loc}}\) and
\(\kappa_*=\tanh^2J_{\mathrm{loc}}\).
This observation is a direct original one-spin conditional expectation; it does not replace the two caps by an implication from root correlations alone.

Fix for now a deterministic revealed set \(J\subset I\), and write \(J_b=J\cap V_b\). Empty blocks contribute only constants. All quantities below are defined for this very set \(J\).

## 2. Each actual two-site marginal is retained

Write \(S=q_o=\sigma_o\tau_o\). Conditional on \(S\), the block overlap records are independent. For a singleton \(J_b=\{i\}\), set
\[
A_b=1,\qquad Q_i=q_i.
\]
For a pair \(J_b=\{i,j\}\), put \(k_b=K_{ij}\) and define
\[
A_b(q_i,q_j)=1+k_bq_iq_j,\qquad
Q_i=\frac{q_i}{A_b},\qquad Q_j=\frac{q_j}{A_b},\qquad
E_b=\frac{q_iq_j}{A_b}.
\tag{NB5}
\]
Let \(\mu_b\) be the actual marginal overlap law on \(J_b\). Its density relative to fair labels is exactly \(A_b\); for a singleton it is the fair law. Use
\[
\nu_J=\bigotimes_b\mu_b
\]
only as an integration reference. In particular, the pair correlations in every \(A_b\) remain present.

For either a singleton or a pair set
\[
R_b=\sum_{i\in J_b}r_iQ_i.
\]
Fourier expansion of the original two-replica branch law gives
\[
\frac{d\mu_{J_b\mid S=\varepsilon}}{d\mu_b}
=1+\varepsilon R_b,\qquad \varepsilon\in\{-1,1\}.
\]
Indeed, for a pair its density relative to fair labels is
\(1+k_bq_iq_j+\varepsilon(r_iq_i+r_jq_j)\).
Therefore the true complete output density relative to \(\nu_J\) is
\[
D_J=
\frac12\prod_b(1+R_b)+\frac12\prod_b(1-R_b)
=\prod_b\sqrt{1-R_b^2}\,
 \cosh\!\left(\sum_b\operatorname{atanh}R_b\right).
\tag{NB6}
\]
The product reference \(\nu_J\) is not substituted for the actual output law \(\mu_J=D_J\nu_J\).

### A root-message bound using original GKS

For a pair in one branch, original GKS applied to the appropriate two-spin monomials gives
\[
G_{ij}\ge G_{oi}G_{oj},\qquad
G_{oi}\ge G_{oj}G_{ij},\qquad
G_{oj}\ge G_{oi}G_{ij}.
\]
After squaring,
\[
k_b\ge r_ir_j,\qquad r_i\ge k_br_j,\qquad r_j\ge k_br_i.
\]
Let
\[
r_*=\theta_*^2,\qquad
\eta_*=\frac{2r_*}{1+r_*^2}<1.
\]
If the pair signs agree, then
\[
|R_b|=\frac{r_i+r_j}{1+k_b}
\le\frac{r_i+r_j}{1+r_ir_j}
\le\eta_*.
\]
If the pair signs disagree, the last two GKS inequalities give
\[
|R_b|=\frac{|r_i-r_j|}{1-k_b}
\le\max(r_i,r_j)\le r_*\le\eta_*.
\]
Singletons satisfy the same cap. In both cases,
\[
R_b^2\le2\sum_{i\in J_b}r_i^2.
\tag{NB7}
\]
Define
\[
T_J=\sum_{i\in J}r_i^2,\qquad
q_*=(1-\eta_*^2)^{-1}.
\]
Using \(-\log(1-x)\le x/(1-\eta_*^2)\) for
\(0\le x\le\eta_*^2\) in NB6 yields
\[
\boxed{\quad D_J^{-1}\le \exp(q_*T_J).\quad}
\tag{NB8}
\]
This retains the actual normalization before any mask average.

## 3. The local \(L^2\) space and a dominating orthogonal space

For a pair, direct integration under its actual marginal \(\mu_b\) gives
\[
E_{\mu_b}Q_i=E_{\mu_b}Q_j=E_{\mu_b}E_b=0,
\]
\[
E_{\mu_b}E_b^2=\frac1{1-k_b^2},\qquad
\operatorname{Gram}_{\mu_b}(Q_i,Q_j)
=\frac1{1-k_b^2}
 \begin{pmatrix}1&-k_b\\-k_b&1\end{pmatrix}.
\tag{NB9}
\]
The even feature \(E_b\) is orthogonal to the odd features \(Q_i,Q_j\) and to the constant. The odd Gram matrix has operator norm \(1/(1-k_b)\). Its negative cross terms matter: a coefficientwise majorant is not automatically an \(L^2(\mu_b)\) majorant.

Put
\[
a=(1-\kappa_*)^{-1}\ge1.
\]
For each block introduce a formal Hilbert space with orthogonal basis consisting of the constant and the available symbols \(Q_i\), and, for a pair, \(E_b\). Give the constant squared norm one and each nonconstant symbol squared norm \(a\). The map sending each symbol to the actual function in NB5 is a contraction into \(L^2(\mu_b)\), by NB9; for a singleton its actual odd-feature squared norm is one. The tensor product map is consequently a contraction into \(L^2(\nu_J)\).

Below, a formal norm means: keep the displayed coefficients, replace every local feature by its formal basis symbol, and use this tensor Hilbert norm. In particular,
\[
\|F\|_{L^2(\nu_J)}\le\|F\|_{\mathrm{form}},\qquad
\rho_b^2:=\|R_b\|_{\mathrm{form}}^2
=a\sum_{i\in J_b}r_i^2,\qquad
R:=\sum_b\rho_b^2=aT_J.
\tag{NB10}
\]
Coefficientwise estimates will be used only in this orthogonal formal space.

## 4. Original positive-source coefficients

For a nonempty \(T\subset J_b\), let
\[
a_T=E\eta_T,\qquad
z_T=a_T\operatorname{Cov}(Y_b,\eta_T),
\]
\[
\ell_T=
\frac{a_T}{C}
\left[
 \operatorname{Cov}(Y_b^2,\eta_T)
 +2(M-m_b)\operatorname{Cov}(Y_b,\eta_T)
\right].
\tag{NB11}
\]
For a singleton \(a_{\{i\}}=\theta_i\); for a pair
\(a_{\{i,j\}}=G_{ij}\). Every \(\eta_T\) here is an ordinary even spin monomial:
\(\sigma_o\sigma_i\) for a singleton and \(\sigma_i\sigma_j\) for a pair.

Original GKS and \(w_x\ge0\) give \(m_b\ge0\), \(z_T\ge0\), and \(\ell_T\ge0\). For the quadratic covariance, expand
\(Y_b^2=\sum_{x,y\in V_b}w_xw_y\sigma_x\sigma_y\).
For the first covariance, expand \(Y_b\) into the monomials
\(\sigma_o\sigma_x\). All relevant GKS covariances are nonnegative.

A further bound pays the new pair-source insertions:
\[
\boxed{\quad
0\le z_T\le m_b(1-a_T^2)\le m_b.
\quad}
\tag{NB12}
\]
To prove it, put \(v_x=\sigma_o\sigma_x\) and \(u=\eta_T\).
GKS applied to the spin monomials \(u\) and \(v_xu\) gives
\[
E v_x-Eu\,E(v_xu)
=\operatorname{Cov}(u,v_xu)\ge0.
\]
Multiplying by \(w_x\), summing over \(x\in V_b\), and subtracting \(m_ba_T^2\) gives NB12. Repeated spin factors cancel in these monomials, so no distinctness assumption on the source site and observation sites is needed.

For distinct vertices define the inherited original pair coefficient
\[
c_{ij}
=\frac{G_{ij}}{C}\operatorname{Cov}(X^2,\sigma_i\sigma_j)\ge0.
\]
Independence of the relative branches gives
\[
\ell_{\{i,j\}}=c_{ij}\quad(i,j\in V_b),\qquad
\ell_{\{i\}}=c_{oi}.
\]
Write \(z_i=z_{\{i\}}\), \(\ell_i=\ell_{\{i\}}\). For sites in different branches \(b\ne c\), expanding \(Y^2\) gives the exact identity
\[
\boxed{\quad
c_{ij}=\ell_ir_j+\ell_jr_i+\frac{2z_iz_j}{C},
\qquad i\in V_b,\ j\in V_c.
\quad}
\tag{NB13}
\]
The identity is unaffected by the presence of a second observed site in either branch.

Introduce the local odd source functions
\[
Z_b^{\mathrm o}=\sum_{i\in J_b}z_iQ_i,\qquad
L_b^{\mathrm o}=\sum_{i\in J_b}\ell_iQ_i.
\]
If \(J_b=\{i,j\}\), also set
\[
z_b=z_{\{i,j\}},\qquad c_b=c_{ij},\qquad
Z_b^{\mathrm e}=z_bE_b,\qquad L_b^{\mathrm e}=c_bE_b.
\]
For a singleton or empty block, take the even source functions to be zero. Finally let
\[
Z_b^\varepsilon=Z_b^{\mathrm e}+\varepsilon Z_b^{\mathrm o},
\qquad
L_b^\varepsilon=L_b^{\mathrm e}+\varepsilon L_b^{\mathrm o}.
\]

The bounds needed later are
\[
\|Z_b^{\mathrm o}\|_{\mathrm{form}}\le\sqrt{2a}\,m_b,\qquad
c_b\ge \frac{2(M-m_b)z_b}{C}
\quad\text{for a revealed pair}.
\tag{NB14}
\]
The first follows from NB12 and at most two singleton coefficients; the second follows from NB11 and the nonnegative quadratic covariance.

### Exact centered source numerator

The elementary original-source identity
\[
Y^2-C
=\sum_b\left[
 (Y_b^2-EY_b^2)+2(M-m_b)(Y_b-m_b)
\right]
+2\sum_{b<c}(Y_b-m_b)(Y_c-m_c)
\]
and conditional branch independence give
\[
\begin{aligned}
N_J
=\frac12\sum_{\varepsilon=\pm1}\Bigg[
 &\sum_bL_b^\varepsilon
      \prod_{d\ne b}(1+\varepsilon R_d)\\
 &+\frac2C\sum_{b<c}Z_b^\varepsilon Z_c^\varepsilon
      \prod_{d\ne b,c}(1+\varepsilon R_d)
\Bigg].
\end{aligned}
\tag{NB15}
\]
For clarity, the centered branch-source density relative to \(\mu_b\), conditional on root overlap \(\varepsilon\), is exactly
\[
\sum_{\varnothing\ne T\subset J_b}
 \varepsilon^{|T|}z_T\,\frac{q_T}{A_b}
=Z_b^\varepsilon.
\]
The corresponding normalized quadratic-source density is \(L_b^\varepsilon\). This verifies NB15 directly against the actual block marginal, without a surrogate branch source.

Thus
\[
m_J-1:=E[X^2/C\mid q_J]-1=\frac{N_J}{D_J},\qquad
\operatorname{Var}_{\mu_J}(m_J)
=E_{\nu_J}\frac{N_J^2}{D_J}.
\tag{NB16}
\]
The same \(D_J\) occurs in both formulas.

## 5. A dimension-free bound on the centered source numerator

A tensor monomial in NB15 contains an even nonconstant feature \(E_b\) in at most two branches. Split the formal numerator into sectors according to the exact set of branches carrying such a feature. Different sectors are orthogonal in the formal space. They are also orthogonal under the product reference by block parity, but the coefficient estimates below use the formal space.

### 5.1 No even block feature

For an even set \(\mathcal T\) of branches carrying odd features, with
\(|\mathcal T|\ge2\), the exact coefficient tensor is
\[
\sum_{b\in\mathcal T}
 L_b^{\mathrm o}\bigotimes_{d\in\mathcal T\setminus b}R_d
+\frac2C\sum_{\{b,c\}\subset\mathcal T}
 Z_b^{\mathrm o}\otimes Z_c^{\mathrm o}
 \bigotimes_{d\in\mathcal T\setminus\{b,c\}}R_d.
\]
Define the two-branch seed
\[
P_{bc}=
L_b^{\mathrm o}\otimes R_c
+R_b\otimes L_c^{\mathrm o}
+\frac2C Z_b^{\mathrm o}\otimes Z_c^{\mathrm o}.
\]
By NB13,
\[
P_{bc}=\sum_{i\in J_b,\ j\in J_c}c_{ij}\,Q_i\otimes Q_j,
\qquad
\|P_{bc}\|_{\mathrm{form}}^2
=a^2\sum_{i\in J_b,\ j\in J_c}c_{ij}^2.
\]
Summing \(P_{bc}\) over pairs in \(\mathcal T\), with the remaining \(R_d\)'s, counts each linear-source term \(|\mathcal T|-1\) times and each quadratic-source term once. All formal coefficients are nonnegative. Therefore this sum coefficientwise dominates the exact tensor.

Cauchy--Schwarz over the unordered pairs, followed by orthogonality of different active sets, gives
\[
\|N_0\|_{\mathrm{form}}^2
\le F(R)\sum_{b<c}\|P_{bc}\|_{\mathrm{form}}^2,
\]
where the same elementary symmetric-sum computation as in NR21 gives
\[
F(R)=\sum_{\substack{k\ge0\\k\ {\rm even}}}
 {k+2\choose2}\frac{R^k}{k!}
=\left(1+\frac{R^2}{2}\right)\cosh R+2R\sinh R
\le e^{3R}.
\]
The last inequality follows from
\(F(R)\le e^R(1+2R+R^2/2)\le e^{3R}\).
Hence
\[
\|N_0\|_{\mathrm{form}}^2
\le a^2e^{3R}
 \sum_{\substack{i<j,\ i,j\in J\\
                 i,j\ {\rm in\ different\ branches}}}c_{ij}^2.
\tag{NB17}
\]
The use of a formal coefficient space here is essential; NB9 does not license the same coefficientwise argument directly in the actual odd-feature Gram norm.

### 5.2 Exactly one even block feature

For a set \(\mathcal A\) of branches, abbreviate
\[
P_{\rm ev}(\mathcal A)
=\tfrac12\prod_{d\in\mathcal A}(1+R_d)
 +\tfrac12\prod_{d\in\mathcal A}(1-R_d),
\]
\[
P_{\rm od}(\mathcal A)
=\tfrac12\prod_{d\in\mathcal A}(1+R_d)
 -\tfrac12\prod_{d\in\mathcal A}(1-R_d).
\]
Their formal squared norms are bounded by
\(\prod_{d\in\mathcal A}(1+\rho_d^2)\le e^R\).

For a pair-revealed branch \(b\), the exact sector is
\[
N_b=E_b\left[
 c_bP_{\rm ev}(\{d:d\ne b\})
 +\frac{2z_b}{C}\sum_{c\ne b}
   Z_c^{\mathrm o}P_{\rm od}(\{d:d\ne b,c\})
\right].
\]
Using the triangle inequality, NB14, and
\(\sum_{c\ne b}m_c\le M-m_b\), one obtains
\[
\boxed{\quad
\|N_b\|_{\mathrm{form}}^2
\le a(1+\sqrt{2a})^2 e^R c_b^2.
\quad}
\tag{NB18}
\]
Indeed, the second term inside brackets has norm at most
\[
e^{R/2}\frac{2z_b}{C}\sqrt{2a}\sum_{c\ne b}m_c
\le e^{R/2}\sqrt{2a}\,c_b.
\]
This removes the number of branches from the estimate. If \(M-m_b=0\), all other branch means and their \(z\)-coefficients vanish by NB12, so the cross term is zero and the same bound holds.

### 5.3 Exactly two even block features

For two pair-revealed branches \(b<c\),
\[
N_{bc}
=\frac{2z_bz_c}{C}\,E_bE_c
 P_{\rm ev}(\{d:d\ne b,c\}).
\]
Thus
\[
\|N_{bc}\|_{\mathrm{form}}^2
\le a^2e^R\left(\frac{2z_bz_c}{C}\right)^2.
\]
For each fixed \(b\) with \(M-m_b>0\), NB12 and NB14 imply
\[
\sum_{\substack{c\ne b\\J_c\ {\rm a\ pair}}}
 \left(\frac{2z_bz_c}{C}\right)^2
\le c_b^2
 \frac{\sum_{c\ne b}m_c^2}{(M-m_b)^2}
\le c_b^2.
\]
The zero-denominator case again has all the corresponding terms zero. Summing over \(b\) counts each unordered pair twice, so
\[
\sum_{b<c}\|N_{bc}\|_{\mathrm{form}}^2
\le \frac{a^2}{2}e^R
 \sum_{\substack{b\\J_b\ {\rm a\ pair}}}c_b^2.
\tag{NB19}
\]

### 5.4 Combined estimate under the actual denominator

The contraction NB10 and orthogonal sector sum yield
\[
\|N_J\|_{L^2(\nu_J)}^2
\le7a^2e^{3aT_J}\sum_{\{i,j\}\subset J}c_{ij}^2.
\]
Indeed,
\[
a(1+\sqrt{2a})^2+\frac{a^2}{2}
\le\left(\frac72+2\sqrt2\right)a^2<7a^2
\]
for \(a\ge1\); the cross-branch coefficient in NB17 is smaller.
Combining this with the exact normalized formula NB16 and NB8 gives
\[
\boxed{\quad
\operatorname{Var}_{\mu_J}(m_J)
\le7a^2 e^{\zeta T_J}
       \sum_{\{i,j\}\subset J}c_{ij}^2,
\qquad
\zeta=q_*+3a.
\quad}
\tag{NB20}
\]
This is a deterministic-mask inequality. The potentially large collection of within-branch background factors \(1+k_bq_iq_j\) has been absorbed exactly into the actual block marginals; it has not been bounded by a product of worst-case inverse densities.

## 6. Averaging over the same independent coordinate mask

Now let \(J\) have the original independent probabilities \(p_i\), and suppose
\[
H=D_{\sqrt p}K_ID_{\sqrt p},\qquad \|H\|_{\rm op}\le s.
\]
The joint overlap covariance of \((q_o,q_I)\) is
\[
\begin{pmatrix}1&r^{\mathsf T}\\r&K_I\end{pmatrix}\succeq0.
\]
Its Schur complement gives \(K_I\succeq rr^{\mathsf T}\), even with two interacting observations in a branch. Hence
\[
\sum_i p_i r_i^2\le s.
\tag{NB21}
\]

Put
\[
c_\zeta=
\begin{cases}
\displaystyle\frac{e^{\zeta r_*^2}-1}{r_*^2},&r_*>0,\\[6pt]
\zeta,&r_*=0.
\end{cases}
\]
For any distinct sites \(i,j\), independence of the original coordinate mask gives the exact product, followed by the bounds
\[
\begin{aligned}
E_J\!\left[e^{\zeta T_J}1_{\{i,j\in J\}}\right]
&=p_ip_j e^{\zeta(r_i^2+r_j^2)}
 \prod_{\ell\ne i,j}(1-p_\ell+p_\ell e^{\zeta r_\ell^2})\\
&\le p_ip_j e^{2\zeta r_*^2}
 \exp\!\left(\sum_\ell p_\ell(e^{\zeta r_\ell^2}-1)\right)\\
&\le p_ip_j e^{2\zeta r_*^2+c_\zeta s}.
\end{aligned}
\]
Here \((e^{\zeta x}-1)/x\) is increasing for \(x\ge0\).
No blockwise replacement of the mask is made; two sites in one branch are revealed independently with their original probabilities.

Since \(E m_J=1\) for every fixed \(J\), NB20 therefore proves
\[
\boxed{\quad
V^{\mathrm E}(p)
\le C_{\theta_*,\kappa_*}(s)
 \sum_{i<j}p_ip_jc_{ij}^2,\qquad
C_{\theta_*,\kappa_*}(s)
=7a^2e^{2\zeta r_*^2+c_\zeta s}.
\quad}
\tag{NB22}
\]

## 7. The original source-current comparator and Gaussian consequence

The general normalized two-site inequality NR4, proved from the original sourced-plus-vacuum current law, supplies
\[
0\le c_{ij}\le(1-K_{ij})B_{ij}\le B_{ij},\qquad
B_{ij}=Q_w(i,j\in S).
\]
For two independent genuine source-current samples, with marked components \(S_1,S_2\), use the very same independent mask and set
\[
\Gamma_2(p)
=E\binom{|J\cap S_1\cap S_2|}{2}
=\sum_{i<j}p_ip_jB_{ij}^2.
\]
Consequently NB22 gives the new normalized source-cycle comparison on the two-observation class:
\[
\boxed{\quad
V^{\mathrm E}(p)\le
C_{\theta_*,\kappa_*}(s)\,\Gamma_2(p).
\quad}
\tag{NB23}
\]
The independent current samples have not been identified with posterior-coupled samples. The comparison has been proved through the actual original-spin output law NB6 and NB16.

As in NR24, the inherited two-visit bound
\(B_{ij}\le2G_{ij}\sqrt{h_ih_j}\) gives
\[
\Gamma_2(p)
\le2(D_{\sqrt p}h)^{\mathsf T}H(D_{\sqrt p}h)
\le2s\mathcal S_p,\qquad
\mathcal S_p=\sum_i p_i h_i^2.
\]
For an admissible original allocation and \(p_i=su_i^2\), one has
\(\mathcal S_p=sA\). Thus
\[
\boxed{\quad
V^{\mathrm E}(su_i^2)
\le L_{\theta_*,\kappa_*}(s)s^2A,\qquad
L_{\theta_*,\kappa_*}(s)
=14a^2e^{2\zeta\theta_*^4+c_\zeta s}.
\quad}
\tag{NB24}
\]
For fixed caps below one, this coefficient is finite and continuous at zero. This proves a uniform actual even-response estimate despite a potentially growing full spin covariance mode.

### Explicit constants

When \(\theta_*\le1/2\) and \(\kappa_*\le1/4\), use the caps
\[
a=\frac43,\qquad r_*=\frac14,\qquad
\eta_*=\frac8{17},\qquad
q_*=\frac{289}{225},\qquad
\zeta=\frac{1189}{225}<\frac{16}{3}.
\]
It follows from \(e^x\le(1-x)^{-1}\) for \(0\le x<1\) that
\[
e^{\zeta/16}\le\frac32,\qquad
c_\zeta=16(e^{\zeta/16}-1)\le8.
\]
For \(0\le s\le1/64\), NB24 then gives
\[
L_{\theta_*,\kappa_*}(s)
\le14\frac{16}{9}\left(\frac32\right)^2\frac87
=64.
\]
Therefore
\[
\boxed{\quad
V^{\mathrm E}(su_i^2)\le64s^2A
\quad(0\le s\le1/64).
\quad}
\tag{NB25}
\]

For the actual Gaussian experiment
\(Y_i(t)=\sqrt t\,u_iq_i+Z_i\), ER27--ER28 give
\[
V^{\mathrm G}(t)
\le V^{\mathrm E}\bigl(v(tu_i^2)\bigr)
\le V^{\mathrm E}(tu_i^2),
\]
where \(v(x)\le x\) and the last inequality is independent-reveal monotonicity. This forward comparison has no reverse-cavity assumption. Separately, GA19 gives
\[
E(r_t^{\mathrm G})^2\ge\frac{tA}{1+t}.
\]
Using these bounds inside the actual Gaussian physical identity yields
\[
\delta_t^{\mathrm G}
\ge
\left(\frac{t}{1+t}-L_{\theta_*,\kappa_*}(t)t^2\right)A.
\]
With the explicit caps and \(0<t\le1/256\),
\[
\frac1{1+t}-64t
\ge\frac{256}{257}-\frac14
=\frac{767}{1028}>\frac23.
\]
Hence
\[
\boxed{\quad
V^{\mathrm G}(t)\le64t^2A
\quad(0\le t\le1/64),\qquad
\delta_t^{\mathrm G}\ge\frac23tA
\quad(0<t\le1/256).
\quad}
\tag{NB26}
\]
The reveal experiment separately has
\(E r_J^2\ge sA/(1+s)\), by the linear projection in NR27, and therefore the same physical lower coefficient \(2/3\) on \(0<s\le1/256\). These are separate statements in the two actual experiments, not a subtraction of two channel-order inequalities.

## 8. A collective family retaining both interacting observations

For \(n\ge16\), take the original graph with root \(o\) and branches
\[
o-a_b-b_b,\qquad b=1,\ldots,n.
\]
Set
\[
\tanh J_{o,a_b}=n^{-1/4},\qquad
\tanh J_{a_b,b_b}=\eta=\frac12,
\]
observe both \(a_b,b_b\) in every branch, and use the original positive source
\[
X_n=\sum_{b=1}^n(\sigma_{a_b}+\sigma_{b_b}).
\tag{NB27}
\]
This is a family of actual free ferromagnets with uniformly bounded individual edge couplings. Both sites in each block interact through a fixed nonzero original coupling. Their root correlations are \(n^{-1/4}\) and \(\eta n^{-1/4}\), while their within-block overlap correlation is \(\eta^2=1/4\). Thus the explicit caps in NB25 hold.

Let \(\rho=n^{-1/2}\). The exact original source quantities are
\[
g_a=(1+\eta)\bigl[1+(n-1)\rho\bigr],\qquad
g_b=(1+\eta)\bigl[1+(n-1)\rho\eta\bigr],
\]
\[
C_n=n(1+\eta)
 \bigl[2+(n-1)\rho(1+\eta)\bigr].
\tag{NB28}
\]
For the observed overlap matrix let
\[
W=\begin{pmatrix}1&\eta^2\\\eta^2&1\end{pmatrix},
\qquad r_b=\rho(1,\eta^2)^{\mathsf T},
\]
and concatenate the \(r_b\)'s into \(r\). Exact cross-branch factorization gives
\[
K_{I_n}
=\operatorname{blockdiag}(W-r_br_b^{\mathsf T})
 +rr^{\mathsf T}.
\]
Consequently
\[
\|K_{I_n}\|_{\rm op}
\le1+\eta^2+n\rho^2(1+\eta^4)
=2+\eta^2+\eta^4=\frac{37}{16}.
\]
Choose the uniform allocation
\[
u_i^2=\frac{16}{37}.
\tag{NB29}
\]
It is admissible for the actual \(K_{I_n}\).

For \(n\ge16\), NB28 gives
\[
g_a\ge\frac32\sqrt n,\qquad
C_n\le3n^{3/2},\qquad
h_a=\frac{g_a^2}{C_n}\ge\frac{3}{4\sqrt n}.
\]
Thus
\[
\boxed{\quad
A_n=\frac{16}{37}n(h_a^2+h_b^2)\ge\frac9{37},
\qquad
\max_i h_i=O(n^{-1/2})\longrightarrow0.
\quad}
\tag{NB30}
\]
The exact formulas also show
\(\|G_{I_n}\|_{\rm op}\asymp\sqrt n\):
the all-ones Rayleigh quotient is \(C_n/(2n)\asymp\sqrt n\), and the analogous block-plus-rank-one decomposition gives the matching upper bound.

Applying NB26 at \(t=1/256\) proves
\[
\boxed{\quad
\delta_{n,1/256}^{\mathrm G}
\ge\frac23\cdot\frac1{256}\cdot\frac9{37}
=\frac3{4736}.
\quad}
\tag{NB31}
\]
This verifies that the two-observation extension includes a growing collective spin mode with a positive admissible signal floor while retaining both interacting observations. It is a substantive model-class certificate, not an assumption that the signal floor follows from the response theorem. The center degree grows, the gateway couplings depend on \(n\), and there is no identification with a fixed critical cubic state.

## 9. Scope, provenance, and remaining normalization problem

The new steps are the exact block normalization NB5--NB8, the original-source bound NB12, the orthogonal coefficient-space contraction and sector estimates NB9--NB20, and their same-mask consequence NB22--NB26. The source is the original nonnegative linear spin source on the entire graph. An arbitrary even function of the same overlap prior need not satisfy NB12--NB15. The result does not depend on a bound on the total coupling of cycles inside a branch.

The cap on the internal pair correlation is explicitly paid. Removing it with uniform constants would require retaining more of the normalized two-site factor from NR4--NR5 inside the sector estimates; NB9 alone has norm \(1/(1-k_b)\), so the present proof does not furnish that extension. The number two is also used structurally: a block has just one even nonconstant feature and a two-dimensional odd sector. More observed vertices in one branch create additional even background and source features; the present proof does not silently treat them as independent pairs.

The articulation factorization is an exact assumption on the original spin graph. A separated observation mask in the cubic lattice does not create it. Nor is an independent current-component bipartite graph declared to be an Ising interaction graph. The two independent \(Q_w\) samples appear only in the comparator \(\Gamma_2\), after the actual shared-output denominator has already been paid.

The immediate source is the fully read [retained-response-17.md](https://github.com/TheorySwampland/ising-model-cache/blob/ab8d2bbfa87bde96c8da181ec60da16875abf0a5/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-17.md), especially NR4--NR6, NR7--NR17, and NR22--NR28. Its general normalized pair-current inequality and the source-current two-visit estimate are inherited here, with their original provenance in [retained-response-16.md](https://github.com/TheorySwampland/ising-model-cache/blob/ab8d2bbfa87bde96c8da181ec60da16875abf0a5/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-16.md), KC1--KC7. The corresponding full frozen [source-cluster-collision.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-cluster-collision.md) and [current-color-source.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md) were read in the preceding KC work. No new current-law coupling is presumed.

The Gaussian deduction uses the already adopted upper comparison ER27--ER28 in [retained-response-13.md](https://github.com/TheorySwampland/ising-model-cache/blob/ab8d2bbfa87bde96c8da181ec60da16875abf0a5/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-13.md) and the actual Gaussian linear-projection bound GA19 in the frozen [gaussian-allocation-observation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md). Their needed statements and proofs were read in the preceding batch; the forward comparison is reused unchanged. The actual physical identity is the same inherited GA identity. No new external theorem, numerical scan, or independent review is used for NB1--NB31.

The complementary full-overlap tree/feedback-block estimates control a different quantity. This manuscript instead pays a weak-observation even response under the original \(K\) allocation, now with two interacting observations per articulation branch. A normalization-preserving estimate for arbitrarily many interacting observations in a connected branch, the all-scale signal floor in the fixed critical cubic model, and the complete conformal scaling-limit problem remain open.

