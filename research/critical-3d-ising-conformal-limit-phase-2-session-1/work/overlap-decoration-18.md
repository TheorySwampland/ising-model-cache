# Distributed source-bearing decorations on a transmitted forest

Nineteenth exploration batch for phase-2-session-1. Starting remote main: `c2dee357a8aec69ab20467a588e44bd14622b964`; own preceding batch: `ab8d2bbfa87bde96c8da181ec60da16875abf0a5`. The root AGENTS.md and unit ENTRY.md were reread in full. This is author theorem development, without an independent review or a literature-priority claim.

The companion [overlap-block-18.md](overlap-block-18.md) transports the actual source kernel through arbitrarily deep trees of two-terminal blocks, with the source on the backbone. This note permits source-bearing rooted blocks at every backbone vertex. Their internal sources and their full overlap records remain present. Exact conditional first and second source moments replace the deterministic backbone weights, and the physical fourth deficit pays the resulting fluctuation terms. The constant does not accumulate with the number or depth of the attachments.

## 1. Graph, source, and the two kinds of blocks

Start with a finite backbone forest on vertices \(V_0\). Its edges may be replaced by the two-terminal transmission blocks of BT1–BT15. Transmission interiors are disjoint and have no source weights. Let \(G_{ij}\) and \(B_{ij}(q_{\rm tr})\), \(i,j\in V_0\), denote respectively the original backbone correlation and its actual full-record conditional correlation. The notation \(q_{\rm tr}\) includes the interior overlap of every transmission block.

At each backbone vertex \(i\), attach a finite zero-field ferromagnetic rooted graph \(H_i\) meeting the transmission network only at \(i\). Different rooted graphs have disjoint interiors and no cross edges. Allow an arbitrary nonnegative source in each attachment, with the backbone source weight assigned there:

\[
X=\sum_{i\in V_0}X_i,\qquad
X_i=w_i\sigma_i+\sum_{x\in H_i\setminus\{i\}}w_x\sigma_x,
\qquad w_x\ge0.
\tag{BD1}
\]

A singleton \(H_i=\{i\}\) is allowed. An attachment may have zero source. All couplings are finite and nonnegative; the original graph is free and has zero external field. The observed overlap \(q\) is the complete original overlap, including both kinds of block interiors.

For a source on an individual rooted attachment, put

\[
\begin{gathered}
a_i=E[X_i\sigma_i],\qquad C_i=EX_i^2,\qquad
F_i=-\tfrac12\kappa_4(X_i),\qquad
T_i=-\kappa_4(X_i,X_i,X_i,\sigma_i),\\
A_i=E[X_i\sigma_i\mid q_{H_i}],\qquad
d_i=q_iE[X_iX_i'\mid q_{H_i}],\\
N_i=E d_i^2,\qquad k_i=E[d_iA_i],\qquad
s_i=\operatorname{Var}A_i.
\end{gathered}
\]

Assume that these original rooted blocks have the uniform certificates

\[
\boxed{
N_i\le L_{\rm s}F_i,\qquad
k_i\le K_{\rm s}T_i,\qquad
s_i^2\le B_{\rm s}a_iT_i,
\qquad L_{\rm s}\ge1,\ K_{\rm s},B_{\rm s}\ge0.
}
\tag{BD2}
\]

These are paid hypotheses for free-forest, cycle, and common-root bouquet attachments, with constants recorded in CY12, CY19, and CY26–CY29 of [overlap-block-17.md](overlap-block-17.md). They can also be supplied by BT5–BT6 for any rooted attachment that meets BT's own source restriction. Source-free attachments trivially satisfy the certificate.

For the transmission network, let \(L_{\rm t}\ge1\) be the maximum local precision-comparison constant BT4, and set

\[
B_{\rm t}=\frac{[L_{\rm t}+\sqrt{L_{\rm t}(L_{\rm t}-1)}]^2}{2}.
\]

Theorem BT-A supplies both the source-response comparison and the raw rooted second-moment bound with these constants. A uniform terminal incident coupling mass \(B\) gives \(L_{\rm t}\le e^{4B}\). There is no bound on total transmission coupling mass, total block count, or depth.

### Theorem BD-A

For the full source in BD1 and its complete original overlap, write
\(F=-\kappa_4(X)/2=C^2\delta\) and
\(N=E(E[XX'\mid q])^2\). Then

\[
\boxed{
N\le L_{\rm dec}F,
\qquad
L_{\rm dec}
=L_{\rm t}+\max\{L_{\rm s},\,2K_{\rm s}+B_{\rm s}\}
 +4\sqrt{B_{\rm s}B_{\rm t}}.
}
\tag{BD3}
\]

The constant is independent of the number and sizes of the rooted attachments and of the size and depth of the transmission network. In particular, source-bearing cycle or forest blocks can be distributed across an arbitrarily deep backbone, rather than sharing one common articulation vertex.

The same-source consequences are

\[
\boxed{
\operatorname{Var}m\le(L_{\rm dec}-1)\delta,
\qquad
\mathcal I_{\rm full}\le\min\{1,\sqrt{L_{\rm dec}\delta}\},
\qquad
\delta\ge\mathcal A_I/L_{\rm dec}.
}
\tag{BD4}
\]

The last statement allows any finite observation set \(I\) in the complete original graph. The optimal allocation and its signal are those of the original source and original spin correlations.

If in addition \(K_{\rm s}\ge1/2\), as holds for the paid classes above, the whole decorated graph has a complete rooted certificate at every backbone vertex. Section 8 proves the raw second-moment constant \(B_{\rm dec}\) in BD24 and the mixed constant \(K_{\rm dec}\) in BD29. Together with \(L_{\rm dec}\), these constants are uniform in the same graph sizes and depths. No lower bound on the full mixed moment is included in this assertion.

## 2. Independent relative source records

In one replica, set \(Y_i=\sigma_iX_i\). Pinning \(\sigma_i=+1\) gives its distribution. Each \(Y_i\) is a real random variable; it need not be nonnegative. The nonnegative quantities used below are its conditional mean and the original source coefficients.

Zero-field spin-flip symmetry makes a rooted attachment's partition factor independent of its root sign. Consequently the \(Y_i\)'s are independent across attachments and independent of the complete one-replica transmission configuration. The exact source representation is

\[
X=\sum_i\sigma_iY_i.
\]

For two replicas, the relative attachment records
\(\zeta_i=(q_xq_i)_{x\in H_i}\) are independent across \(i\), and independent of the transmission records and backbone overlaps. At fixed \(\zeta_i\), exchange of the replicas gives

\[
A_i=E[Y_i\mid\zeta_i]=E[Y_i'\mid\zeta_i]\ge0,
\qquad d_i=E[Y_iY_i'\mid\zeta_i],
\qquad EA_i=a_i,\quad Ed_i=a_i^2.
\tag{BD5}
\]

The inequality \(A_i\ge0\) is the conditional zero-field correlation statement: \(A_i=\sum_xw_xB_{ix}(q)\), and each \(B_{ix}\ge0\). Integrating the attachment at its actual relative record does not change the conditional transmission spin law, again by its one-boundary-vertex spin-flip symmetry. Thus the full conditional backbone correlation is still \(B_{ij}(q_{\rm tr})\).

Two inherited rooted inequalities will be used:

\[
F_i\ge a_i^4,\qquad T_i\ge2a_i^3.
\tag{BD6}
\]

The first is the actual one-overlap query bound, cited and used in CY21's preceding paragraph. For the second, in the positively pinned original block,
\(\kappa_3(Y_i)=-T_i+2a_i^3\le0\) by GHS. The pin produces nonnegative fields, so GHS is used within its appropriate sign range. These statements include zero source and zero root correlation.

## 3. Exact physical deficit and its cross-source budget

Let

\[
Z=\sum_i a_i\sigma_i,
\qquad F_0=-\tfrac12\kappa_4(Z),
\qquad g_i^0=E[Z\sigma_i],
\qquad \ell_i=g_i^0-a_i=\sum_{j\ne i}G_{ij}a_j\ge0.
\]

Here \(Z\) is a deterministic positive source on the original backbone marginal, which is the effective free forest of BT. It is an auxiliary source in a calculation, not a replacement for \(X\).

Conditional on the backbone spins, the source summands are independent. Their conditional variance is constant, \(\sum_i\operatorname{Var}Y_i\), while their conditional third cumulant is \(\sum_i\sigma_i\kappa_3(Y_i)\). Expanding the fourth moment, or the fourth total-cumulant identity, gives

\[
\kappa_4(X)
=\kappa_4(Z)
 +4\sum_i g_i^0\kappa_3(Y_i)
 +\sum_i\kappa_4(Y_i).
\]

Directly from the definitions,
\(\kappa_3(Y_i)=-T_i+2a_i^3\) and
\(\kappa_4(Y_i)=-2F_i+4a_iT_i-6a_i^4\). Therefore

\[
\boxed{
F=F_0+\sum_i(F_i-a_i^4)
 +2\sum_i\ell_i(T_i-2a_i^3).
}
\tag{BD7}
\]

This is the distributed analogue of CY24, with the actual backbone correlations in \(\ell_i\). No whole-graph covariance bound has entered.

Put \(U=\sum_i\ell_iT_i\), \(V=\sum_i\ell_i a_i^3\). Every coefficient of the positive-source fourth deficit \(F_0\) is nonnegative by the repeated-label Lebowitz inequality. Its all-equal terms give \(\sum_i a_i^4\), and its terms with three occurrences of \(i\) and one of \(j\ne i\) give exactly \(4a_i^3a_jG_{ij}\). Hence

\[
F_0\ge\sum_i a_i^4+4V.
\]

Combining this with BD6–BD7 gives the two useful budgets

\[
\boxed{
F\ge F_0+\sum_i(F_i-a_i^4)\ge F_0,
\qquad
F\ge\sum_iF_i+2U.
}
\tag{BD8}
\]

In particular \(U\le F/2\) and \(\sum_iF_i\le F\). The second inequality retains a stronger combined budget than bounding these quantities separately.

## 4. Exact full-overlap response with fluctuating local sources

Let \(T(q)=E[XX'\mid q]\), and let \(T_0(q_{\rm tr})=E[ZZ'\mid q_{\rm tr}]\). Given all records, different attachments are conditionally independent. Using BD5 and \(q_iB_{ij}=q_jB_{ij}\),

\[
\boxed{
T(q)=\sum_iq_id_i+
2\sum_{i<j}q_iB_{ij}A_iA_j.
}
\tag{BD9}
\]

Set \(\alpha_i=A_i-a_i\), \(\beta_i=d_i-a_i^2\), and
\(H_i=\sum_{j\ne i}a_jB_{ij}\). Then

\[
T=T_0+
\sum_iq_i(\beta_i+2H_i\alpha_i)
 +2\sum_{i<j}q_iB_{ij}\alpha_i\alpha_j.
\]

The centered attachment variables are independent of each other and of the transmission records. Distinct displayed first-degree and second-degree terms are orthogonal after averaging the attachment records, except for the explicitly retained within-site \(\alpha_i,\beta_i\) covariance. Since
\(E\beta_i^2=N_i-a_i^4\) and
\(E\alpha_i\beta_i=k_i-a_i^3\), the exact identity is

\[
\boxed{
\begin{aligned}
N={}&N_0+\sum_i(N_i-a_i^4)
 +4\sum_i\ell_i(k_i-a_i^3)\\
&+4\sum_i s_i E H_i^2
 +4\sum_{i<j}s_i s_j E B_{ij}^2,
\qquad N_0=E T_0^2.
\end{aligned}
}
\tag{BD10}
\]

The identity retains the original source residual. Merely replacing \(X\) by \(Z\) would discard every term after \(N_0\).

## 5. The backbone rooted bound pays the variance terms

At each backbone vertex \(i\), use the outside source
\(Z^{(i)}=\sum_{j\ne i}a_j\sigma_j\), and define its rooted physical deficit

\[
T_i^0=-\kappa_4(Z^{(i)},Z^{(i)},Z^{(i)},\sigma_i).
\]

Its root correlation is \(\ell_i\), and its actual conditional root source is exactly \(H_i\). The raw second-moment version of BT6 therefore gives

\[
\boxed{(EH_i^2)^2\le B_{\rm t}\ell_i T_i^0.}
\tag{BD11}
\]

This is why a variance-only rooted certificate or a scalar source-response bound would not have sufficed. Positive fourth-deficit coefficients also give

\[
\sum_i a_iT_i^0
\le\sum_i a_i[-\kappa_4(Z,Z,Z,\sigma_i)]
=2F_0.
\]

Use BD2, BD11, and Cauchy–Schwarz over the vertices:

\[
\begin{aligned}
\sum_i s_i EH_i^2
&\le\sqrt{B_{\rm s}B_{\rm t}}
 \sum_i\sqrt{a_iT_i\ell_iT_i^0}\\
&\le\sqrt{B_{\rm s}B_{\rm t}}
 \sqrt{U\sum_i a_iT_i^0}
\le\sqrt{B_{\rm s}B_{\rm t}}\,F.
\end{aligned}
\tag{BD12}
\]

The last step uses \(2U\le F\) and \(F_0\le F\). No division by \(a_i\) or \(\ell_i\) is used, so zero cases remain included.

For the final term in BD10, \(0\le B_{ij}\le1\) implies \(EB_{ij}^2\le G_{ij}\). Also
\(2s_is_j\le B_{\rm s}(a_iT_j+a_jT_i)\). Hence

\[
\boxed{
\sum_{i<j}s_is_jEB_{ij}^2\le\frac{B_{\rm s}}2 U.
}
\tag{BD13}
\]

Now use \(N_0\le L_{\rm t}F_0\), the local certificates, and drop only the nonpositive \(-a_i^4\) and \(-4\ell_i a_i^3\) terms from BD10:

\[
\begin{aligned}
N
&\le L_{\rm t}F_0+L_{\rm s}\sum_iF_i
 +(4K_{\rm s}+2B_{\rm s})U
 +4\sqrt{B_{\rm s}B_{\rm t}}F\\
&\le\left[L_{\rm t}
 +\max\{L_{\rm s},2K_{\rm s}+B_{\rm s}\}
 +4\sqrt{B_{\rm s}B_{\rm t}}\right]F.
\end{aligned}
\tag{BD14}
\]

The second line uses the combined budget \(\sum_iF_i+2U\le F\) from BD8. This proves BD3. The exact identities BD7 and BD10 may give smaller constants for special attachments; no optimality is claimed for BD3.

## 6. A global conditional fourth norm for subsequent insertions

For this section, assume in addition that the rooted source blocks have a uniform all-vertex bound

\[
\max_{x\in H_i}E\big(E[X_i\sigma_x\mid q_{H_i}]\big)^4
\le b_4F_i.
\tag{BD15}
\]

This is paid for the classes used above: a forest has \(b_4=(3/2)e^{2J_*}\) by EI19 and FT21; a cycle has \(b_4=e^{12J_*}\) by CY16; a common-root bouquet has the CY34 constant; a BT block-tree attachment has \(b_4=3L\) by BT9. A singleton has constant one. Mixed classes use the maximum. Source-free blocks need no estimate beyond zero.

At a backbone vertex \(u\), the full conditional source correlation is
\(a_u^{\rm full}(q)=\sum_iB_{ui}(q_{\rm tr})A_i\). Conditional on the transmission record, the \(A_i\)'s are independent and nonnegative. Apply the independent-sum fourth-moment inequality CY30 with its deterministic weights \(B_{ui}\):

\[
\begin{aligned}
E[(a_u^{\rm full})^4]
&\le8E\left(\sum_iB_{ui}a_i\right)^4
 +8\sum_i E[B_{ui}^4]EA_i^4\\
&\le12N_0+8b_4\sum_iF_i
\le(12L_{\rm t}+8b_4)F.
\end{aligned}
\tag{BD16}
\]

The backbone fourth moment in the second line is BT21 for the source \(Z\), with all transmission records retained. Set \(C_4=12L_{\rm t}+8b_4\).

If \(x\) is inside a source-free transmission block with terminals \(u,v\), conditional independence from all source-bearing attachments, given the backbone spins, gives the same exact projection as BT19:

\[
a_x^{\rm full}=c_x(q_e)a_u^{\rm full}+d_x(q_e)a_v^{\rm full},
\qquad c_x,d_x\ge0,\quad c_x+d_x\le1.
\tag{BD17}
\]

The source itself need not be backbone-measurable here: it suffices that it is outside the transmission interior. One can condition on both the backbone and all attachment spins before using the local projection. Convexity gives \(E(a_x^{\rm full})^4\le2C_4F\).

If \(x\in H_i\setminus\{i\}\), split the source into \(X_i+X_{\rm rest}\). At the actual overlap,

\[
a_x^{\rm full}
=a_{x,i}+B^{H_i}_{xi}a_i^{\rm rest},\qquad
a_{x,i}=E[X_i\sigma_x\mid q_{H_i}],\quad 0\le B^{H_i}_{xi}\le1.
\]

The source \(X_{\rm rest}\) belongs to the same decorated-network class with its \(i\)-th source set to zero. BD16 applied there and \((a+b)^4\le8(a^4+b^4)\) give

\[
E(a_x^{\rm full})^4
\le8b_4F_i+8C_4F_{\rm rest}
\le8C_4F.
\tag{BD18}
\]

The final step uses \(F\ge F_i+F_{\rm rest}\), which follows from the nonnegative repeated-label Lebowitz coefficients for the two disjoint positive source groups. Their source cumulants are their actual whole-graph marginals; an unused zero-source block attached at one vertex does not change those marginals. Since \(C_4\ge b_4\), the displayed coefficient suffices for both terms.

Thus the all-vertex starting norm is

\[
\boxed{
\mathcal B:=\max_xE(a_x^{\rm full})^4\le D_4F,
\qquad D_4=8C_4=96L_{\rm t}+64b_4.
}
\tag{BD19}
\]

One-terminal source-free decorations of the transmission graph may be left in place: their conditional source projections only add factors in \([0,1]\), so the same global bound remains valid.

## 7. Bounded extra cross couplings and physical consequences

Starting with BD3 and BD19, add or increase arbitrary ferromagnetic edge couplings by \(j_1,\ldots,j_m\ge0\). Write
\(S=\sum_\ell j_\ell\), \(k_\ell=\tanh(2j_\ell)\), and
\(P_\ell=\prod_{r\le\ell}(1+2k_r)^2\), \(P_0=1\).
The exact original-source recurrence EI17 now gives

\[
\boxed{
Er_{\rm final}^2\le L_{\rm final}\delta_{\rm final},
\qquad
L_{\rm final}=e^{2S}
\left[\sqrt{L_{\rm dec}}+
2\sqrt{D_4}\sum_{\ell=1}^m k_\ell P_{\ell-1}\right]^2.
}
\tag{BD20}
\]

As in CY37,

\[
L_{\rm final}
\le e^{2S}\left[\sqrt{L_{\rm dec}}+
\frac{\sqrt{D_4}}2(P_m-1)\right]^2
\le\max\{L_{\rm dec},D_4/4\}e^{18S}.
\tag{BD21}
\]

The sharp first expression returns \(L_{\rm dec}\) when \(S=0\). Source weights do not change during insertion, while every final variance, cumulant, conditional source, and allocation signal is evaluated under the final original spin law.

For the unmodified network, the actual identity
\(Er^2-\operatorname{Var}m=\delta\), \(|r|\le m\), and the unchanged original odd projection \(Er^2\ge\mathcal A_I\) prove BD4. The same consequences hold after insertion with \(L_{\rm final}\). No partial-observation physical difference has been identified with full source-label information.

## 8. The complete rooted certificate at every backbone vertex

For this section assume \(K_{\rm s}\ge1/2\), retaining \(L_{\rm t}\ge1\). Fix a backbone vertex \(u\). All quantities below concern the unmodified decorated network, before the optional edge insertions of Section 7. Put

\[
\begin{gathered}
\alpha_u=E[X\sigma_u]=\sum_iG_{ui}a_i,\qquad
A_u^{\rm full}=E[X\sigma_u\mid q]=\sum_iB_{ui}A_i,\qquad
A_u^{\rm back}=\sum_iB_{ui}a_i,\\
T_u^{\rm back}=-\kappa_4(Z,Z,Z,\sigma_u),\qquad
T_u^{\rm full}=-\kappa_4(X,X,X,\sigma_u),\\
W_u=\sum_iG_{ui}T_i,\qquad
V_u=\sum_iG_{ui}a_i^3.
\end{gathered}
\]

The superscript “back” distinguishes the full auxiliary backbone source \(Z\) from the outside source defining \(T_i^0\) in Section 5.

### 8.1. The exact rooted physical budget

Condition on the backbone spins in \(X=\sum_i\sigma_iY_i\). Its conditional variance \(v=\sum_i\operatorname{Var}Y_i\) is constant, and its conditional third cumulant is \(\sum_i\sigma_i\kappa_3(Y_i)\). Thus

\[
E[X^3\sigma_u]
=E[Z^3\sigma_u]+3vE[Z\sigma_u]
 +\sum_iG_{ui}\kappa_3(Y_i),
\qquad EX^2=EZ^2+v.
\]

The variance terms cancel in the mixed fourth cumulant. Using
\(\kappa_3(Y_i)=-T_i+2a_i^3\) gives

\[
\boxed{
\begin{gathered}
T_u^{\rm full}
=T_u^{\rm back}+\sum_iG_{ui}(T_i-2a_i^3),\\
T_u^{\rm back}\ge2V_u,\qquad
0\le T_u^{\rm back}\le T_u^{\rm full},\qquad
0\le W_u\le T_u^{\rm full}.
\end{gathered}
}
\tag{BD22}
\]

For the first inequality on the second line, expand the three occurrences of \(Z\). The terms with all three source labels equal to \(i\) contribute exactly \(2G_{ui}a_i^3\), while all other terms are nonnegative by the repeated-label Lebowitz inequality. BD6 gives \(T_i-2a_i^3\ge0\); and the first line implies
\(T_u^{\rm full}-W_u=T_u^{\rm back}-2V_u\ge0\).

### 8.2. A raw rooted second-moment bound

The attachment records are independent of each other and of \(q_{\rm tr}\). Therefore

\[
\begin{aligned}
E[(A_u^{\rm full})^2]
&=E[(A_u^{\rm back})^2]+\sum_i s_i EB_{ui}^2\\
&\le\sqrt{B_{\rm t}\alpha_uT_u^{\rm back}}
       +\sqrt{B_{\rm s}\alpha_uW_u}.
\end{aligned}
\tag{BD23}
\]

Here the first term is the raw BT6 estimate for \(Z\). For the second, \(EB_{ui}^2\le EB_{ui}=G_{ui}\), and weighted Cauchy–Schwarz gives

\[
\sum_iG_{ui}s_i
\le\sqrt{B_{\rm s}}\sum_iG_{ui}\sqrt{a_iT_i}
\le\sqrt{B_{\rm s}
  \left(\sum_iG_{ui}a_i\right)
  \left(\sum_iG_{ui}T_i\right)}.
\]

Consequently BD22 pays both terms:

\[
\boxed{
\begin{gathered}
\big(\operatorname{Var}A_u^{\rm full}\big)^2
\le\big(E[(A_u^{\rm full})^2]\big)^2
\le B_{\rm dec}\,\alpha_uT_u^{\rm full},\\
B_{\rm dec}=(\sqrt{B_{\rm t}}+\sqrt{B_{\rm s}})^2.
\end{gathered}
}
\tag{BD24}
\]

No division by \(\alpha_u\), \(a_i\), or a correlation is used. In particular zero source and components disconnected from \(u\) are included.

### 8.3. The exact mixed expansion and its marked-kernel estimate

Define the actual mixed moments

\[
k_u^{\rm full}=E[q_uT(q)A_u^{\rm full}],\qquad
k_u^{\rm back}=E[q_uT_0(q_{\rm tr})A_u^{\rm back}].
\]

Multiply BD9 by \(q_u\sum_iB_{ui}A_i\) and average the independent attachment records. The within-attachment diagonal contribution changes from \(a_i^3\) to \(k_i\). In a term involving two different source attachments, selecting one attachment twice changes its squared mean \(a_i^2\) to \(a_i^2+s_i\). The identity \(q_uq_iB_{ui}=B_{ui}\) removes the relevant overlap signs. The resulting exact expansion is

\[
\boxed{
\begin{gathered}
k_u^{\rm full}
=k_u^{\rm back}+\sum_iG_{ui}(k_i-a_i^3)
 +2\sum_i s_i H_{ui},\\
H_{ui}=\sum_{j\ne i}a_jE[B_{ui}B_{ij}]\ge0.
\end{gathered}
}
\tag{BD25}
\]

To pay the last sum, retain the actual marked kernel of BT13–BT15. Write
\(\rho_{ab}=q_aB_{ab}\),
\(\mathscr R^{ui}_{cd}=E[\rho_{ui}\rho_{cd}]\), and let \(a^{(i)}\) be the vector \(a\) with its \(i\)-th entry set to zero. For \(G_{ui}>0\),

\[
H_{ui}=e_i^{\mathsf T}\mathscr R^{ui}a^{(i)},
\qquad
e_i^{\mathsf T}\mathscr R^{ui}e_i
=E[q_uq_iB_{ui}]=G_{ui}.
\]

Gram positivity and the signed-vector comparison BT15 give

\[
\boxed{
H_{ui}^2
\le G_{ui}\,\frac{L_{\rm t}}2\,Q_{ui}^{\rm out},
\qquad
Q_{ui}^{\rm out}
=-\kappa_4(Z^{(i)},Z^{(i)},\sigma_u,\sigma_i)\ge0.
}
\tag{BD26}
\]

The kernel and the outside source in this estimate are those of the original transmission marginal, with all transmission overlap records observed. If \(G_{ui}=0\), nonnegativity and \(EB_{ui}=G_{ui}\) imply \(B_{ui}=0\) almost surely, hence \(H_{ui}=0\). Thus BD26 holds without forming any quotient. The case \(i=u\) is included by the repeated-mark case of BT15.

Expanding the nonnegative fourth-deficit coefficients gives the further source budget

\[
\sum_i a_iQ_{ui}^{\rm out}
\le-\kappa_4(Z,Z,Z,\sigma_u)=T_u^{\rm back}.
\]

Indeed, the left side retains exactly those terms of the full expansion whose first two source labels differ from the third source label \(i\). Cauchy–Schwarz, BD2, and BD26 now yield

\[
\begin{aligned}
\sum_i s_iH_{ui}
&\le\sqrt{\frac{B_{\rm s}L_{\rm t}}2}
   \sum_i\sqrt{G_{ui}T_i\,a_iQ_{ui}^{\rm out}}\\
&\le\sqrt{\frac{B_{\rm s}L_{\rm t}}2}
   \sqrt{W_uT_u^{\rm back}}
\le\sqrt{\frac{B_{\rm s}L_{\rm t}}2}\,T_u^{\rm full}.
\end{aligned}
\tag{BD27}
\]

For the remaining terms of BD25, BT6 supplies
\(k_u^{\rm back}\le(L_{\rm t}/2)T_u^{\rm back}\). The local upper bounds in BD2 and \(W_u=T_u^{\rm full}-T_u^{\rm back}+2V_u\) give

\[
\begin{aligned}
k_u^{\rm back}+\sum_iG_{ui}(k_i-a_i^3)
&\le K_{\rm s}T_u^{\rm full}
 +\left(\frac{L_{\rm t}}2-K_{\rm s}\right)T_u^{\rm back}
 +(2K_{\rm s}-1)V_u\\
&\le K_{\rm s}T_u^{\rm full}
 +\frac{L_{\rm t}-1}{2}T_u^{\rm back}\\
&\le\left[K_{\rm s}+\frac{L_{\rm t}-1}{2}\right]
 T_u^{\rm full}.
\end{aligned}
\tag{BD28}
\]

The second line uses \(2K_{\rm s}-1\ge0\) and \(2V_u\le T_u^{\rm back}\); the last uses \(L_{\rm t}\ge1\). Combining BD25, BD27, and BD28 proves

\[
\boxed{
k_u^{\rm full}\le K_{\rm dec}T_u^{\rm full},
\qquad
K_{\rm dec}
=K_{\rm s}+\frac{L_{\rm t}-1}{2}
 +\sqrt{2B_{\rm s}L_{\rm t}}.
}
\tag{BD29}
\]

No positivity assertion for \(k_u^{\rm full}\) was needed or established. The local certificate BD2 requires only its upper bound.

Thus BD3, BD24, and BD29 give the complete certificate
\((L_{\rm dec},K_{\rm dec},B_{\rm dec})\) for the full positive source at every backbone root, with BD24 providing the stronger raw second-moment form. Under BD15, the all-vertex fourth norm BD19 is available as well. This statement uses a single transmission-kernel comparison for the whole backbone; no factor is multiplied along its paths.

## 9. What has been extended and what remains unpaid

The new theorem admits source-bearing rooted blocks at arbitrarily many distinct backbone vertices. They can be separated by arbitrarily long paths or by arbitrarily many source-free two-terminal cyclic transmission blocks. Source fluctuations inside the rooted attachments are explicitly present in BD10 and are paid by BD8 and the raw rooted BT certificate. A single common-root bouquet is no longer the only arrangement available.

The theorem does not allow arbitrary source weights in the interiors of the two-terminal transmission blocks. Such a source interacts with both terminal spins, whereas BD5 uses an independent relative source at one root. Nor does it turn a cycle with three or more backbone attachment vertices into a two-terminal block. Those additional interfaces still require new identities or estimates. Consequently unrestricted source-bearing cactus graphs and the fixed critical cubic lattice remain outside the conclusion.

The complete rooted certificate BD24/BD29 concerns backbone roots. It does not move the queried root into an arbitrary source-bearing attachment interior. Nor does recursively using a decorated graph as a new source attachment automatically keep the constants uniform: the displayed gluing formulas are functions of the input certificates and can grow under repeated substitution. Uniformity here is in the size and depth of a transmission network whose local source attachments already have uniform certificates. The optional extra couplings retain the source-response and fourth-norm conclusions of Section 7; no extension of BD24/BD29 through those insertions is asserted.

All stated graph families are finite, with constants uniform in their indicated sizes and depths. No infinite-volume passage, original-lattice signal floor, fixed pure-power field limit, or conformal covariance statement follows without the remaining original-model inputs.

## 10. Provenance and joint development

BT's exact full-record kernel, its raw rooted second-moment certificate BT6, and its backbone fourth norm BT21 are the new companion inputs. Their needed proofs were read for this derivation. The positive one-pin and rooted GHS bounds in BD6 retain their sources in CY and the frozen query-bridge manuscript. Nonnegative repeated-label fourth-deficit coefficients are the usual original ferromagnetic Lebowitz input; the source-splitting consequences here are derived explicitly.

The root contributor developed the distributed conditional source expansion BD5/BD9–BD10, physical deficit identity BD7 and combined budget BD8, their uniform gluing estimate BD14, and the global norm/insertion extension BD16–BD21. This combines the companion arbitrary-depth transmission kernel with the previous rooted-block and independent-sum certificates; it is joint theorem development, not an independent audit. The EI recurrence and the earlier CY bounds retain their original attributions. No numerical examples, parameter scans, or unproved identification of current and overlap posterior laws is used.

The root contributor also derived the full rooted physical identity, exact mixed expansion, marked-kernel payment, and resulting certificate BD22–BD29. The overlap-identity contributor integrated their complete proof, using the actual BT13–BT15 kernel and preserving the distinct outside-source notation of BD11. This extension is joint theorem development with the same original-source and full-observation conventions.
