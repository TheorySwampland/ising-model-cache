# Actual even response beyond fixed observation blocks: a finite unobserved core

Twenty-first exploration batch for phase-2-session-1. Date: 2026-10-29 (UTC). Starting published main: 9d328408537c028a3687382f527a8eb20de97dbd. Own preceding published batch: 5aeefa3d4bc57ff6a8d635cee59b7e528b647d8f. The unit ENTRY.md was reread in full; the unchanged repository instructions and source boundaries remain in force. These are author derivations, without an independent review or a claim of literature priority.

This manuscript removes the fixed number of observations per articulation branch in a stated finite-core class. It does not claim a uniform result for all bounded-coupling forests. A separate exact binary-channel recursion proves a dimension-free posterior root-information bound on arbitrary free forests, and identifies the source estimate still needed for a full recursive extension.

## Outcome

Let \(H\) be a finite set of unobserved vertices. Every component outside \(H\) is attached to exactly one vertex of \(H\), may have arbitrary internal cycles and source support, and contains at most one observed site. There can be arbitrarily many such components at every core vertex. The induced core graph is an arbitrary finite ferromagnet. Keep the original nonnegative linear source on the entire graph.

Write \(a(i)\in H\) for the attachment vertex of the component containing observation \(i\), and assume
\[
\theta_i=G_{a(i),i}\le\theta_*<1.
\]
For the original allocation \(D_uKD_u\preceq I\), define the attachment activity
\[
\rho_u=\sum_i u_i^2G_{a(i),i}^4.
\]
The original spectral constraint automatically gives \(\rho_u\le|H|\).
Let
\[
\Xi_H=
\left(
 2^{-|H|}\sum_{\sigma_H}
  e^{\sum_{\{a,b\}\subset H}J_{ab}\sigma_a\sigma_b}
\right)^2.
\]
For the same independent coordinate mask \(p_i=su_i^2\), the actual even response satisfies
\[
\boxed{\quad
V^{\mathrm E}(su_i^2)
\le L_{H,\theta_*,\rho_u}(s)s^2A,
\qquad A=\sum_i u_i^2g_i^4/C^2,
\quad}
\]
where
\[
L_{H,\theta_*,\rho}(s)
=(3\rho+24)\Xi_H\lambda_*^2
 e^{c_*\rho s}F(\lambda_*\rho s),
\]
\[
\lambda_*=(1-\theta_*^4)^{-1/2},\qquad
c_*=\frac1{\sqrt{1-\theta_*^4}
                  (1+\sqrt{1-\theta_*^4})},
\]
\[
F(x)=\left(1+\frac{x^2}{2}\right)\cosh x+2x\sinh x.
\]
The constants do not depend on the number of observations or the sizes and internal cycle counts of the attached components. They depend explicitly on the original core normalization and attachment activity. The Gaussian consequence is a fixed-window actual physical margin
\[
\delta_t^{\mathrm G}\ge\frac12tA
\]
with an explicit positive window determined by the same parameters.

The new source ingredient is an exact core-and-branch expansion of every even observation coefficient, followed by
\[
c_T\le\sum_{\{i,j\}\subset T}
 \left[h_ir_j+h_jr_i+4G_{ij}\sqrt{h_ih_j}\right]
 \prod_{\ell\in T\setminus\{i,j\}}r_\ell,
\qquad r_i=\theta_i^2.
\]
It keeps the branch source fluctuations, including their first and second covariances. The positive effective core source is used only as one exact term in this expansion, with its original normalization factor; it does not replace the source experiment.

A two-hub tree with arbitrarily many observed leaves at each hub is already outside every fixed-\(m\) articulation class. The theorem gives a uniform estimate on this family, with a positive admissible signal and a growing collective spin mode. More generally the same certificate works over any fixed finite core.

For arbitrary free forests the actual root posterior information obeys
\[
E\!\left(E[q_v\mid J,q_J]^2\right)
\le\sum_i p_iK_{vi}^2\le s.
\]
This is proved through the exact binary symmetric channel combination denominator. It does not by itself control the higher source insertions required for the even response.

## 1. Original graph and positive source

Work on a finite free zero-field pair-Ising graph, with finite nonnegative couplings. Let
\[
X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad C=EX^2>0,
\]
\[
G_{ij}=E\sigma_i\sigma_j,\quad K_{ij}=G_{ij}^2,\quad
g_i=EX\sigma_i,\quad h_i=g_i^2/C.
\tag{HC1}
\]
Use independent original replicas and \(q_i=\sigma_i\tau_i\).

The unobserved core is a finite vertex set \(H\). Every component \(V_b\) of the graph after deleting \(H\) touches exactly one core vertex \(a_b\). There are no edges from that component to a different core vertex. The component can have multiple edges to \(a_b\). It contains at most one observed vertex. Every observed vertex lies outside \(H\). These hypotheses are on the original interaction graph.

For each component set
\[
Y_b=\sum_{x\in V_b}w_x\sigma_{a_b}\sigma_x,\qquad
m_b=EY_b.
\]
For an observed component, index it by its observed site \(i\), and put
\[
a_i=a(i)=a_b,\qquad
\eta_i=\sigma_{a_i}\sigma_i,\qquad
\theta_i=E\eta_i=G_{a_i i},\qquad r_i=\theta_i^2,
\]
\[
\alpha_i=\operatorname{Cov}(Y_i,\eta_i),\qquad
\beta_i=\operatorname{Cov}(Y_i^2,\eta_i).
\tag{HC2}
\]
All relative branch configurations are independent of each other and of the core spins. Indeed their conditional distributions depend only on the attached core spin, and simultaneous spin flip in that component removes its sign. Their partition functions are independent of the core spin. Consequently the marginal spin law on \(H\) is exactly the free Ising law with the original couplings within \(H\).

Original GKS gives
\[
m_b\ge0,\qquad \alpha_i\ge0,\qquad \beta_i\ge0.
\]
For example \(Y_i^2\) is a nonnegative weighted sum of original monomials \(\sigma_x\sigma_y\), and \(\eta_i=\sigma_{a_i}\sigma_i\).

Assume
\[
0\le\theta_i\le\theta_*<1.
\tag{HC3}
\]
On a forest, a uniform bound \(J_e\le J_*<\infty\) on original edge couplings supplies HC3 with \(\theta_*=\tanh J_*\), since the attachment-to-observation path has at least one edge. For internally cyclic components, a uniform bound \(\sum_xJ_{ix}\le\Lambda\) at observed vertices supplies \(\theta_*=\tanh\Lambda\) by the original one-spin conditional expectation. The theorem uses HC3 directly.

## 2. Exact effective core source, retaining the fluctuations

Define
\[
M_a=w_a+\sum_{b:a_b=a}m_b,\qquad
Z=\sum_{a\in H}M_a\sigma_a,\qquad
C_H=E_HZ^2,
\]
where \(E_H\) is expectation under the actual free core marginal. Then
\[
X=Z+\sum_b\sigma_{a_b}(Y_b-m_b),
\]
\[
C=C_H+\sum_b\operatorname{Var}(Y_b),\qquad
g_a=E_H[Z\sigma_a]\quad(a\in H).
\tag{HC4}
\]
These identities are exact, by relative-branch independence. In particular the variance terms have not been deleted from the source normalization.

For an observed site,
\[
g_i=\alpha_i+\theta_i g_{a_i},\qquad
h_i\ge r_i h_{a_i},
\tag{HC5}
\]
where \(h_a=g_a^2/C\) for a core vertex as well. Also
\(g_{a_i}-m_i\ge0\).

Let
\[
\mu_S=E_H\sigma_S,\qquad \mu_\varnothing=1.
\]
For a set \(T\) of observation sites, define the core parity set
\[
S(T)=\{a\in H:\ |\{i\in T:a_i=a\}|\ {\rm odd}\}.
\]
Then
\[
E\sigma_T=\mu_{S(T)}\prod_{i\in T}\theta_i.
\tag{HC6}
\]
For an even \(T\), the set \(S(T)\) is even.

## 3. All even source coefficients: exact expansion and pair majorant

For an even observation set \(T\), put
\[
c_T=\frac{E\sigma_T}{C}\operatorname{Cov}(X^2,\sigma_T),
\qquad r_U=\prod_{i\in U}r_i.
\]
Define, for an even core set \(S\),
\[
A_S=\frac{\mu_S}{C}\operatorname{Cov}_H(Z^2,\sigma_S),
\]
\[
D_i(S)=\frac{\theta_i}{C}\left[
 \beta_i\mu_S^2
 +2\alpha_i\mu_S\sum_{a\in H}
    (M_a-m_i1_{\{a=a_i\}})
       \mu_{S\triangle\{a_i\}\triangle\{a\}}
\right],
\]
\[
E_{ij}(S)=
\frac{2\theta_i\theta_j\alpha_i\alpha_j}{C}
 \mu_S\mu_{S\triangle\{a_i\}\triangle\{a_j\}}.
\tag{HC7}
\]
Symmetric difference handles repeated core labels: when \(a_i=a_j\), both copies cancel. All these coefficients are nonnegative by original core GKS and \(M_{a_i}\ge m_i\).

### Lemma HC-A: the original source expansion

For every even \(T\),
\[
\boxed{\quad
c_T=A_{S(T)}r_T
+\sum_{i\in T}D_i(S(T))r_{T\setminus\{i\}}
+\sum_{\{i,j\}\subset T}
 E_{ij}(S(T))r_{T\setminus\{i,j\}}.
\quad}
\tag{HC8}
\]

**Proof.** Expand \(X\) as in HC4, and expand \(X^2\) into its core term, terms with one centered branch insertion, and terms with two distinct centered branch insertions. The core covariance term is
\(\operatorname{Cov}_H(Z^2,\sigma_S)\theta_T\).
For an observed branch \(i\), the centered branch-square covariance is
\[
\operatorname{Cov}((Y_i-m_i)^2,\eta_i)
=\beta_i-2m_i\alpha_i.
\]
Combining it with the core-times-branch term gives
\[
\left[
 \beta_i\mu_S
 +2\alpha_i\sum_a(M_a-m_i1_{\{a=a_i\}})
        \mu_{S\triangle\{a_i\}\triangle\{a\}}
\right]\theta_{T\setminus i}.
\]
The two-branch term is
\(2\alpha_i\alpha_j
 \mu_{S\triangle\{a_i\}\triangle\{a_j\}}
 \theta_{T\setminus\{i,j\}}\).
Unobserved branch fluctuations contribute only the constant variance terms in HC4 and cancel from the covariance. Multiply by
\(E\sigma_T/C=\mu_S\theta_T/C\) to obtain HC8. This is a polynomial identity, including zero values of the \(\theta_i\)'s. \(\square\)

### Bounding the one- and two-branch coefficients

For any even \(S\), core GKS gives
\[
\mu_S\mu_{S\triangle\{a\}\triangle\{b\}}\le G_{ab}.
\tag{HC9}
\]
It is simply the nonnegative covariance of the two indicated spin monomials, whose product is \(\sigma_a\sigma_b\).

Therefore
\[
D_i(S)\le
\frac{\theta_i}{C}
 [\beta_i+2\alpha_i(g_{a_i}-m_i)]
=c_{a_i i}.
\]
The last quantity is the actual original-source pair coefficient, because
\(\sigma_{a_i}\sigma_i=\eta_i\) is independent of the core. The inherited normalized pair-current bound NR4 gives
\[
0\le c_{a_i i}\le B_{a_i i}\le h_i,
\]
where \(B_{a_i i}\) refers to the genuine full-graph source-current law. Hence
\[
D_i(S)\le h_i.
\]
For observations in distinct attached components,
\(G_{ij}=\theta_i\theta_jG_{a_i a_j}\). Using HC9 and
\(\alpha_i\le g_i\), we likewise obtain
\[
\boxed{\quad
D_i(S)\le h_i,\qquad
E_{ij}(S)\le2G_{ij}\sqrt{h_ih_j}.
\quad}
\tag{HC10}
\]

### Bounding the effective core term with its correct normalization

If \(C_H=0\), \(Z=0\) and \(A_S=0\). Otherwise apply the higher-even source-current estimate MB4 to the exact free core marginal with its positive source \(Z\), then multiply by \(C_H/C\). The result is
\[
A_S\le
\sum_{\{a,b\}\subset S}\overline B_{ab}
\le2\sum_{\{a,b\}\subset S}
 G_{ab}\sqrt{h_ah_b},
\tag{HC11}
\]
where
\(\overline B_{ab}=(C_H/C)Q_Z^{H}(a,b\in S_Z)\).
The normalization is explicit:
\((C_H/C)(E_HZ\sigma_a)^2/C_H=g_a^2/C=h_a\).
No actual posterior or source experiment is changed by using this bound on the core term.

For every \(a\in S(T)\), choose one representative \(i_a\in T\) attached to \(a\). Multiply HC11 by \(r_T\). HC5 gives
\[
r_{i_a}r_{i_b}
 G_{ab}\sqrt{h_ah_b}
\le G_{i_a i_b}\sqrt{h_{i_a}h_{i_b}}.
\]
Consequently
\[
A_{S(T)}r_T
\le2\sum_{\{i,j\}\subset T}
 G_{ij}\sqrt{h_ih_j}\,r_{T\setminus\{i,j\}}.
\tag{HC12}
\]
Only pairs of chosen representatives are needed on the left side of this comparison; enlarging to all pairs adds nonnegative terms. If a root correlation vanishes, the same inequality follows without division.

Combining HC8, HC10, and HC12 gives
\[
c_T\le
\sum_{i\in T}h_i r_{T\setminus\{i\}}
+4\sum_{\{i,j\}\subset T}
 G_{ij}\sqrt{h_ih_j}\,r_{T\setminus\{i,j\}}.
\]
Define
\[
b_{ij}=h_ir_j+h_jr_i+4G_{ij}\sqrt{h_ih_j}.
\]
For even \(|T|\ge2\), summing the first two seed terms over pairs counts every one-branch term \(|T|-1\) times. Thus
\[
\boxed{\quad
0\le c_T\le
\sum_{\{i,j\}\subset T}
 b_{ij}\,r_{T\setminus\{i,j\}}.
\quad}
\tag{HC13}
\]
This pair majorant is independent of the number of observations and the number of core vertices. The size and coupling cost of the core enter later through the actual denominator and attachment activity.

## 4. The actual core likelihood pays the common denominator

Let
\[
\mathcal Z_H=
E_{\text{fair }\sigma_H}
 e^{\sum_{\{a,b\}\subset H}J_{ab}\sigma_a\sigma_b},
\qquad \Xi_H=\mathcal Z_H^2.
\]
The actual overlap density on the core, relative to fair \(q_H\), is
\[
D_H(q_H)=\frac{
 E_{\text{fair }\sigma_H}
 e^{\sum_{\{a,b\}\subset H}
       J_{ab}(1+q_aq_b)\sigma_a\sigma_b}
}{\mathcal Z_H^2}.
\]
The numerator is at least one by Jensen, since its exponent has fair-spin mean zero. Equivalently it is a ferromagnetic relative partition function. Hence
\[
D_H(q_H)\ge\Xi_H^{-1}.
\tag{HC14}
\]
In particular
\(\Xi_H\le e^{2\sum_{\{a,b\}\subset H}J_{ab}}\).
If the core is a forest, the sharper exact value is
\[
\Xi_H=\prod_{e\subset H}\cosh^2J_e.
\]

The relative branch overlaps
\(\xi_i=(\sigma_{a_i}\sigma_i)(\tau_{a_i}\tau_i)\)
are independent across observed components, independent of \(q_H\), and have means \(r_i\). Thus \(q_i=q_{a_i}\xi_i\). For a deterministic revealed set \(J\), its exact output density relative to fair query signs is
\[
D_J(q_J)
=E_{\mu_H^q}\prod_{i\in J}(1+r_iq_iq_{a_i}).
\tag{HC15}
\]
All factors are nonnegative. Apply HC14 and average independent fair core signs to get
\[
D_J(q_J)\ge\Xi_H^{-1}
 \prod_{a\in H}
 \left[
 \frac12\prod_{\substack{i\in J\\a_i=a}}(1+r_iq_i)
 +\frac12\prod_{\substack{i\in J\\a_i=a}}(1-r_iq_i)
 \right].
\]
Each bracket is the exact star mixture, bounded below by the product of
\(\sqrt{1-r_i^2}\) over that group. Therefore
\[
\boxed{\quad
D_J^{-1}\le\Xi_H\prod_{i\in J}\lambda_i,
\qquad \lambda_i=(1-r_i^2)^{-1/2}.
\quad}
\tag{HC16}
\]
The actual correlated core law was not discarded: its comparison cost is the explicitly retained \(\Xi_H\).

For the actual source conditional mean,
\[
m_J-1=\frac{N_J}{D_J},\qquad
N_J=\sum_{\substack{T\subset J\\|T|\ {\rm even},\,|T|\ge2}}c_Tq_T,
\]
so the actual variance is
\[
V_J=E_*\frac{N_J^2}{D_J}
\le\Xi_H\left(\prod_{i\in J}\lambda_i\right)
       \sum_{\substack{T\subset J\\|T|\ {\rm even},\,|T|\ge2}}c_T^2.
\tag{HC17}
\]
The fair signs are only the explicit integration reference in this identity.

## 5. Same-mask average and the original \(K\) budget

Let \(J\) have its original independent probabilities \(p_i\), and put
\[
H_p=D_{\sqrt p}K_ID_{\sqrt p},\qquad
\|H_p\|_{\rm op}\le s,\qquad
\mathcal S_p=\sum_i p_ih_i^2,\qquad
\mathcal R_p=\sum_i p_ir_i^2.
\]
Define
\[
\lambda_*=(1-\theta_*^4)^{-1/2},\qquad
c_*=\frac1{\sqrt{1-\theta_*^4}
                 (1+\sqrt{1-\theta_*^4})}.
\]
Then
\(\lambda_i\le\lambda_*\) and \(\lambda_i-1\le c_*r_i^2\).

As in the exact mask identity NR19, put
\[
Z_\lambda=\prod_i(1-p_i+p_i\lambda_i),\qquad
\widehat p_i=\frac{p_i\lambda_i}{1-p_i+p_i\lambda_i}.
\]
For every fixed \(T\),
\[
E_J\left[\left(\prod_{i\in J}\lambda_i\right)1_{\{T\subset J\}}\right]
=Z_\lambda\prod_{i\in T}\widehat p_i,
\]
and
\[
Z_\lambda\le e^{c_*\mathcal R_p},\qquad
\widehat p_i\le\lambda_*p_i,\qquad
\sum_i\widehat p_i r_i^2\le\lambda_*\mathcal R_p.
\tag{HC18}
\]
These are algebraic evaluations under the original mask, not a replacement experiment.

Use HC13 in HC17, apply Cauchy--Schwarz over the unordered pairs in \(T\), and sum first over the selected pair. The remaining set has even size. The elementary symmetric-sum calculation gives
\[
F(x)=\sum_{\substack{k\ge0\\k\ {\rm even}}}
 {k+2\choose2}\frac{x^k}{k!}
=\left(1+\frac{x^2}{2}\right)\cosh x+2x\sinh x.
\]
Thus the fully normalized response obeys
\[
\boxed{\quad
V^{\mathrm E}(p)\le
\Xi_H\lambda_*^2 e^{c_*\mathcal R_p}
 F(\lambda_*\mathcal R_p)
 \sum_{i<j}p_ip_jb_{ij}^2.
\quad}
\tag{HC19}
\]

The pair-seed sum has the original spectral cost. From
\((x+y+z)^2\le3(x^2+y^2+z^2)\),
\[
\begin{aligned}
\sum_{i<j}p_ip_jb_{ij}^2
&\le3\sum_{i<j}p_ip_j(h_i^2r_j^2+h_j^2r_i^2)
  +48\sum_{i<j}p_ip_jK_{ij}h_ih_j\\
&\le3\mathcal R_p\mathcal S_p+24s\mathcal S_p.
\end{aligned}
\]
The last step uses
\[
\sum_{i<j}p_ip_jK_{ij}h_ih_j
\le\frac12(D_{\sqrt p}h)^{\mathsf T}
           H_p(D_{\sqrt p}h)
\le\frac s2\mathcal S_p.
\]
Consequently
\[
\boxed{\quad
V^{\mathrm E}(p)\le
\Xi_H\lambda_*^2 e^{c_*\mathcal R_p}
 F(\lambda_*\mathcal R_p)
 (3\mathcal R_p+24s)\mathcal S_p.
\quad}
\tag{HC20}
\]

### Admissible allocation and attachment activity

For \(p_i=su_i^2\), \(D_uK_ID_u\preceq I\), set
\[
A=\sum_i u_i^2h_i^2,\qquad
\rho_u=\sum_i u_i^2r_i^2.
\]
Then \(\mathcal S_p=sA\), \(\mathcal R_p=s\rho_u\), and HC20 gives
\[
\boxed{\quad
V^{\mathrm E}(su_i^2)
\le L_{H,\theta_*,\rho_u}(s)s^2A,
\quad
L_{H,\theta_*,\rho}(s)
=(3\rho+24)\Xi_H\lambda_*^2
 e^{c_*\rho s}F(\lambda_*\rho s),
\quad 0\le s\le1.
\quad}
\tag{HC21}
\]
The probabilities are legitimate because the original diagonal allocation constraint gives \(u_i^2\le1\).

For a fixed attachment vertex \(a\), the observed components at \(a\) have
\[
K_{I_a}=\operatorname{diag}(1-r_i^2)_{i\in I_a}
       +(r_i)_{i\in I_a}(r_i)_{i\in I_a}^{\mathsf T}.
\]
The principal allocation constraint therefore gives
\(\sum_{i\in I_a}u_i^2r_i^2\le1\). Summing over \(a\in H\),
\[
\boxed{\quad \rho_u\le|H|.\quad}
\tag{HC22}
\]
Thus a fixed finite core and fixed \(\theta_*<1\) give a uniform bound for arbitrarily many observations. More generally HC21 stays uniform along growing-core families whenever \(\Xi_H\), \(\rho_u\), and \(\theta_*\) have the stated uniform bounds. This is an explicit sufficient condition, not a consequence of the spectral constraint alone for arbitrary cores.

## 6. Actual Gaussian and reveal physical margins

The inherited forward comparison ER27--ER28 gives
\[
V^{\mathrm G}(t)\le
V^{\mathrm E}\bigl(v(tu_i^2)\bigr)
\le V^{\mathrm E}(tu_i^2),\qquad v(x)\le x.
\]
Separately GA19 gives
\(E(r_t^{\mathrm G})^2\ge tA/(1+t)\).
Use these bounds within the actual Gaussian physical identity:
\[
\boxed{\quad
V^{\mathrm G}(t)\le L_{H,\theta_*,\rho_u}(t)t^2A,\qquad
\delta_t^{\mathrm G}\ge
\left(\frac{t}{1+t}
      -L_{H,\theta_*,\rho_u}(t)t^2\right)A.
\quad}
\tag{HC23}
\]
No equality between reveal and Gaussian responses is asserted.

For explicit parameters put
\[
L_0=(3\rho_u+24)\Xi_H\lambda_*^2,\qquad
d_0=(c_*+3\lambda_*)\rho_u,
\]
\[
t_0=\min\left\{\frac13,\frac1{d_0},\frac1{4eL_0}\right\},
\]
with \(1/d_0=+\infty\) when \(d_0=0\).
Since \(F(x)\le e^{3x}\), we have
\(L(t)\le L_0e^{d_0t}\), so for \(0<t\le t_0\),
\(L(t)t\le1/4\) and \(1/(1+t)\ge3/4\). Hence
\[
\boxed{\quad
\delta_t^{\mathrm G}\ge\frac12tA
\qquad(0<t\le t_0).
\quad}
\tag{HC24}
\]
The reveal odd linear test separately gives
\(E r_J^2\ge sA/(1+s)\), so its actual physical margin has the same coefficient \(1/2\) for \(0<s\le t_0\). The proof does not subtract two channel-order statements.

## 7. A strict extension with a positive collective signal

Fix a finite core \(H\) with spin covariance \(G_H\) and
\(K_H=G_H\circ G_H\). At each core vertex attach \(n\ge16\) observed leaves, all with
\[
\theta_n=\tanh J_n=n^{-1/4}.
\]
Use the original source with weight \(w_a\ge0\) at every leaf attached to \(a\), where \(w\ne0\), and zero source weight on the core for this certificate. Let \(U\) be the observation-to-core incidence matrix, so \(U^{\mathsf T}U=nI\), and put \(\varepsilon_n=n^{-1/2}\).

The exact original observed matrices are
\[
G_n=(1-\varepsilon_n)I
      +\varepsilon_n UG_HU^{\mathsf T},
\]
\[
K_n=(1-n^{-1})I+n^{-1}UK_HU^{\mathsf T}.
\]
Thus
\[
\|G_n\|_{\rm op}
=1-\varepsilon_n+\sqrt n\,\|G_H\|_{\rm op},
\qquad
\|K_n\|_{\rm op}=1-n^{-1}+\|K_H\|_{\rm op}.
\tag{HC25}
\]
Choose the uniform admissible allocation
\[
u_i^2=\frac1{1+\|K_H\|_{\rm op}}.
\]
Its attachment activity is the constant
\(\rho_u=|H|/(1+\|K_H\|_{\rm op})\), and \(\theta_*\le1/2\).

For a leaf at \(a\), the exact source quantities are
\[
g_{n,a}=(1-\varepsilon_n)w_a
        +n\varepsilon_n(G_Hw)_a,
\]
\[
C_n=n(1-\varepsilon_n)\|w\|_2^2
       +n^2\varepsilon_n\,w^{\mathsf T}G_Hw.
\]
It follows that
\[
\sqrt n\,h_{n,a}\longrightarrow
 \frac{(G_Hw)_a^2}{w^{\mathsf T}G_Hw},
\]
and therefore
\[
\boxed{\quad
A_n\longrightarrow
a_H:=
\frac{\sum_{a\in H}(G_Hw)_a^4}
     {(1+\|K_H\|_{\rm op})(w^{\mathsf T}G_Hw)^2}>0,
\qquad \max_i h_i\longrightarrow0.
\quad}
\tag{HC26}
\]
The constants in HC24 are uniform in \(n\), so
\[
\liminf_{n\to\infty}\delta_{n,t}^{\mathrm G}
\ge\frac12t\,a_H>0
\qquad(0<t\le t_0).
\]

Already a core consisting of two vertices joined by one fixed positive edge makes this a strict extension of MB. Removing either unobserved hub leaves an articulation branch with all \(n\) observed leaves at the other hub. Hence there is no fixed bound on observations per branch in the earlier theorem, for any choice of unobserved articulation vertex. The new theorem nevertheless retains both interacting groups and gives the positive signal above.

When the core is a tree the complete graph in this certificate is an original forest with uniformly bounded edge couplings. The degrees of the hubs grow, and the leaf couplings vary with \(n\). It is not a sequence in the fixed critical cubic state.

## 8. An exact posterior root-information budget on arbitrary forests

The following separate result identifies an actual-law recursive input that does not require a finite core. It is included because it addresses the shared denominator locally, while exposing the still-unpaid source part.

On an original free tree, choose an orientation from a vertex \(v\). The edge variables \(\sigma_x\sigma_y\) are independent with means
\(\theta_e=\tanh J_e\): the map from root spin and edge variables to the spin configuration is a bijection, and the original Hamiltonian is a sum over those edge variables. For two replicas, the overlap edge variables are therefore independent with means
\[
r_e=\theta_e^2.
\]
Thus the actual overlap is a fair-root binary broadcast process. Its two-point kernel is precisely
\[
E q_xq_y=K_{xy}=\prod_{e\in[x,y]}r_e.
\tag{TI1}
\]

### Exact two-channel information combination

Let \(S\) be a fair bit and let two records be conditionally independent given \(S\). Suppose each record channel is symmetric under simultaneous bit and record flip. Under its own unconditional record law, let \(M_j=E[S\mid{\cal Y}_j]\). Each \(M_j\) has a symmetric distribution. Relative to the product of the two marginal record laws, the actual joint density and posterior mean are
\[
D=1+M_1M_2,\qquad
E[S\mid{\cal Y}_1,{\cal Y}_2]
=\frac{M_1+M_2}{1+M_1M_2}.
\]
Conditional on squared amplitudes \(x=M_1^2,y=M_2^2\), average the independent reference signs. The exact explained variance contribution is
\[
\frac{x+y-2xy}{1-xy}\le x+y.
\]
The degenerate perfect-information case is understood by its actual-law limit. Hence
\[
\boxed{\quad
I({\cal Y}_1,{\cal Y}_2)
:=E(E[S\mid{\cal Y}_1,{\cal Y}_2]^2)
\le E M_1^2+E M_2^2.
\quad}
\tag{TI2}
\]
The likelihood denominator is present in the calculation; this is not a product-law evaluation of the posterior.

The combined channel is again symmetric, so TI2 can be iterated. A binary broadcast edge of correlation \(r_e\) multiplies a child posterior message by \(r_e\), and therefore multiplies its explained variance by \(r_e^2\).

### Independent reveals throughout the tree

Let \(I_x\) be the posterior root information at \(x\) from the reveal mask and records in its oriented descendant subtree. If \(x\) itself is revealed with probability \(p_x\), independence of the mask gives
\[
I_x=p_x+(1-p_x)I_x^{\rm children}
\le p_x+\sum_{y:\,y\ {\rm child\ of}\ x}r_{xy}^2I_y.
\]
Induction yields, for the record on the full finite tree,
\[
E(E[q_v\mid J,q_J]^2)
\le\sum_i p_i\prod_{e\in[v,i]}r_e^2
=\sum_i p_iK_{vi}^2.
\tag{TI3}
\]
The formula includes a revealed root by the zero-length path convention, and applies componentwise on a forest.

Finally the joint overlap covariance of \((q_v,q_I)\) gives
\(K_I\succeq(K_{vi})_{i\in I}(K_{vi})_{i\in I}^{\mathsf T}\).
Therefore the original spectral budget implies
\[
\boxed{\quad
\|D_{\sqrt p}K_ID_{\sqrt p}\|_{\rm op}\le s
\ \Longrightarrow\
E(E[q_v\mid J,q_J]^2)\le s
\quad\text{for every }v.
\quad}
\tag{TI4}
\]
For the records in branches adjacent to \(v\), their separately computed messages \(R_b\) obey
\[
\sum_b E R_b^2\le s,\qquad
|R_b|\le r_{e_b}
\]
when the branch is joined by the original edge \(e_b\).
Both statements concern the actual branch record laws. They hold regardless of the number or depth of observations.

This proves the dimension-free root-message input for an arbitrary forest. It does not establish analogous bounds for the original quadratic-source insertions \(L_b^{\rm e},L_b^{\rm o},Z_b^{\rm e},Z_b^{\rm o}\). In particular a source-free root-information bound cannot be substituted for the balanced source norms needed in an even-response proof.

## 9. What remains unpaid for general forests

HC21 permits arbitrarily many observations in an articulation branch through a finite interacting core. It also states an explicit sufficient condition for growing cores: bounded \(\Xi_H\), bounded \(\rho_u\), and a uniform attachment correlation cap. These conditions are additional original-model controls.

They do not follow automatically from bounded edge couplings and the allocation constraint. For instance, let the core be a path of \(k\) vertices with fixed edge correlation \(\gamma\in(0,1)\), and attach one observed leaf of fixed edge correlation \(\vartheta\in(0,1)\) at each core vertex. The observed overlap matrix has diagonal one and off-diagonal entries
\(\vartheta^4\gamma^{2|a-b|}\). Its operator norm is at most
\[
1+\frac{2\vartheta^4\gamma^2}{1-\gamma^2},
\]
uniformly in \(k\), so a fixed positive uniform \(u_i^2\) is admissible. Nevertheless
\(\rho_u=k u_i^2\vartheta^4\) grows, and
\(\Xi_H=(1-\gamma^2)^{-(k-1)}\) grows as well.
This is a precise boundary of the finite-core estimate, not a counterexample to a possible uniform even-response theorem.

TI4 shows that the actual posterior root messages remain small at the spectral budget even in such growing forests. A recursive source argument could therefore improve on the global core comparison. It must preserve normalization and source centering under the actual subtree record law. Paying a product of inverse local densities can shift the means of even source features; simply inserting TI4 into the earlier product-reference proof does not control those shifted terms.

No uniform \(O(s^2A)\) estimate for arbitrary observed subsets of all bounded-coupling forests is claimed here. The original fixed critical cubic source response and its all-scale signal floor remain open as well.

## 10. Provenance

The higher-even current coefficient inequality used in HC11 is MB4--MB6 of the fully read [retained-response-19.md](https://github.com/TheorySwampland/ising-model-cache/blob/5aeefa3d4bc57ff6a8d635cee59b7e528b647d8f/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-19.md). Its proof retains the source-current marked-component deletion law. The earlier actual pair inequality used in HC10 is NR4--NR6 of [retained-response-17.md](https://github.com/TheorySwampland/ising-model-cache/blob/5aeefa3d4bc57ff6a8d635cee59b7e528b647d8f/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-17.md). Their underlying current-color representation and two-visit bound retain the attributions in KC1--KC7 of [retained-response-16.md](https://github.com/TheorySwampland/ising-model-cache/blob/5aeefa3d4bc57ff6a8d635cee59b7e528b647d8f/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-16.md), and the full frozen [source-cluster-collision.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-cluster-collision.md) and [current-color-source.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md), read in the preceding KC work.

The independent-mask identity and elementary symmetric-sum function \(F\) are the already established NR19--NR21 calculation. The new use here rests on the exact multi-core source expansion HC8, its pair majorant HC13, and the actual core likelihood HC14--HC16. The source term \(Z\) in HC4 is an exact positive conditional-mean term; all fluctuation terms and the full original normalization are retained.

The Gaussian deduction reuses only the unchanged forward comparison ER27--ER28 from [retained-response-13.md](https://github.com/TheorySwampland/ising-model-cache/blob/5aeefa3d4bc57ff6a8d635cee59b7e528b647d8f/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-13.md), the actual Gaussian linear-projection bound GA19, and the actual physical identity from the frozen [gaussian-allocation-observation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md). Their needed proofs were read for NR.

The elementary forest edge disintegration and binary symmetric channel calculation TI1--TI4 are derived explicitly here. They make no literature-priority claim and use no unproved general FKG information inequality. No independent review, numerical scan, or unchanged-proof audit was used for this exploration.

A finite unobserved core does not exist with the stated attachment factorization for a growing set of observations in the fixed critical cubic lattice. No thinning, spanning-tree replacement, or current-component interpretation is used to infer that factorization. The complete non-Gaussian conformal scaling-limit problem remains open.

