# Actual overlap response under finite edge insertion

Date: 2026-10-29 UTC. Starting published main: `1f531937af2adc23b6327716f3c21a77b242da7f`. The unit ENTRY.md and the current forest theorem in [overlap-source-16.md](overlap-source-16.md) were read in full. This is an author derivation without an independent audit. No numerical search or replacement overlap experiment is used.

## 1. Outcome

The forest full-overlap response comparison is stable under adding finitely many ferromagnetic edges, with an explicit dimension-independent constant depending on their total coupling. The argument tracks one additional norm of the *actual conditional source correlation*, so the conditional kernel changes are paid rather than ignored.

Let a finite zero-field free ferromagnetic graph have a spanning forest whose retained edge couplings are at most \(J_*\). Suppose the remaining edges have couplings \(j_1,\ldots,j_m\ge0\), and put
\[
S=\sum_{\ell=1}^m j_\ell,\qquad k_\ell=\tanh(2j_\ell),\qquad
P_\ell=\prod_{i=1}^{\ell}(1+2k_i)^2,\quad P_0=1.
\]
For every nonzero nonnegative original linear source \(X=\sum_xw_x\sigma_x\), the final model satisfies
\[
\boxed{
R_X:=\frac{E[E(XX'\mid q)^2]}{C^2}
\le L_{\rm ins}\,\delta_X,
\qquad
\delta_X=\frac{3C^2-EX^4}{2C^2},\quad C=EX^2,
}
\tag{EI1}
\]
where the ordered insertion constant can be taken as
\[
\boxed{
L_{\rm ins}=e^{2J_*+2S}
\left(1+\sqrt6\sum_{\ell=1}^m k_\ell P_{\ell-1}\right)^2.
}
\tag{EI2}
\]
Two order-independent upper bounds are
\[
L_{\rm ins}\le
e^{2J_*+2S}\left[1+\frac{\sqrt6}{4}(P_m-1)\right]^2
\le e^{2J_*+18S}.
\tag{EI3}
\]
Thus a graph with cycle rank at most \(m\) and all couplings at most \(J_*\) admits the constant \(e^{(18m+2)J_*}\). The number of vertices, the source support size, and the full spin covariance norm do not enter this constant.

For one added edge of coupling \(j\), the sharper specialization is
\[
L_{\rm ins}=e^{2J_*+2j}\bigl(1+\sqrt6\tanh(2j)\bigr)^2.
\tag{EI4}
\]
This scalar source comparison does not assert the pairwise matrix inequality FT20 for cyclic graphs. It also does not give a uniform constant on fixed-coupling cubic boxes: the coupling mass outside a spanning forest is unbounded along that exhaustion.

## 2. Raw source quantities and the additional conditional norm

Work first on any finite free zero-field ferromagnetic pair graph, not necessarily a forest. Let \(\sigma,\tau\) be its original independent replicas and \(q_x=\sigma_x\tau_x\). Write
\[
T(q)=E[XX'\mid q],\qquad M(q)=E[X^2\mid q],\qquad
N=ET(q)^2,
\]
\[
F=\frac{3C^2-EX^4}{2}=C^2\delta_X,\qquad
a_x(q)=E[X\sigma_x\mid q]=\sum_iw_iB_{ix}(q),
\quad B_{ix}(q)=E[\sigma_i\sigma_x\mid q].
\tag{EI5}
\]
Conditional on \(q\), the first replica has the actual zero-field ferromagnetic law with coupling \(2J_{xy}\) on edges whose endpoints have equal overlap sign and no coupling on the other edges. Hence \(B_{ix}\ge0\), \(a_x\ge0\), and \(B_{ix}=0\) when the two sites have different overlap signs.

The extra quantity is
\[
\mathcal B=\max_{x\in V}E[a_x(q)^4].
\tag{EI6}
\]
All quantities in EI5 and EI6 use the same original overlap law. Finite support gives finiteness automatically. Moreover \(F>0\) for every nonzero \(w\ge0\): the standard nonnegative four-point connection expansion below includes \(\sum_xw_x^4>0\). Thus division by \(F\) in the later recurrence is legitimate.

## 3. Exact insertion at the original overlap output

Increase a coupling on distinct sites \(u,v\) by \(j\ge0\), allowing the old coupling to be zero. Denote the new law by a plus subscript. Put
\[
s=\sigma_u\sigma_v,\quad Q=q_uq_v,\quad
z=E e^{js}=\cosh j+G_{uv}\sinh j,\quad k=\tanh(2j).
\]
Under fixed \(q\), the replica tilt is
\[
e^{j(\sigma_u\sigma_v+\tau_u\tau_v)}=e^{j(1+Q)s}.
\]
Consequently
\[
\frac{d\mu_+}{d\mu}(q)=\frac{\Lambda(q)}{z^2},\qquad
\Lambda(q)=
\begin{cases}
1,&Q=-1,\\
\cosh(2j)+\sinh(2j)B_{uv}(q),&Q=1.
\end{cases}
\tag{EI7}
\]
In particular \(1\le\Lambda(q)\le e^{2j}\). Equivalently, with \(t=\tanh j\), the exact density is
\((1+2tB_{uv}(q)+t^2Q)/(1+tG_{uv})^2\).

When \(Q=-1\), the conditional spin law is unchanged. When \(Q=1\), it is tilted by the single edge \(2j\) inside the common sign domain. Define
\[
W(q)=1_{\{Q=1\}}\frac{k}{1+kB_{uv}(q)}
\operatorname{Cov}(X^2,\sigma_u\sigma_v\mid q).
\tag{EI8}
\]
GKS gives \(W\ge0\), and the exact two source updates are
\[
\boxed{M_+(q)=M(q)+W(q),\qquad
T_+(q)=T(q)+q_uW(q).}
\tag{EI9}
\]
Indeed, writing \(X_\pm=\sum_{i:q_i=\pm1}w_i\sigma_i\), the two sign domains are independent and \(XX'=X_+^2-X_-^2\). On \(Q=1\), the added edge changes only the square in its own sign domain. This proves the shared increment and its sign directly. The cancellation between the even and odd source responses is therefore retained at the original output.

Conditional Lebowitz and GKS give the source-local bounds
\[
0\le W(q)\le
1_{\{Q=1\}}\frac{2k\,a_u(q)a_v(q)}{1+kB_{uv}(q)},
\tag{EI10}
\]
and, for every site \(x\),
\[
\boxed{
0\le a_{x,+}(q)-a_x(q)
\le1_{\{Q=1\}}\frac{k}{1+kB_{uv}(q)}
\bigl[B_{xu}(q)a_v(q)+B_{xv}(q)a_u(q)\bigr].
}
\tag{EI11}
\]
For EI10, expand \(X^2\) and apply
\(\operatorname{Cov}(\sigma_i\sigma_l,\sigma_u\sigma_v\mid q)
\le B_{iu}B_{lv}+B_{iv}B_{lu}\).
For EI11, expand \(X\sigma_x\) and use the same inequality. The lower bounds are GKS in that same conditional ferromagnet. If an endpoint or test site lies in another conditional component, the zero correlations make the formulas valid without an extra connectivity assumption.

The terminal updates can additionally be kept exact:
\(a_{u,+}=(a_u+ka_v)/(1+kB_{uv})\) and
\(a_{v,+}=(a_v+ka_u)/(1+kB_{uv})\) on \(Q=1\).

## 4. One-edge norm interface

Let \(\|\cdot\|_p\) refer to the old overlap law. Minkowski, EI7, EI9, and EI10 imply
\[
\boxed{
\sqrt{N_+}\le\frac{e^j}{z}
\left(\sqrt N+2k\|a_ua_v\|_2\right)
\le\frac{e^j}{z}\left(\sqrt N+2k\sqrt{\mathcal B}\right).
}
\tag{EI12}
\]
The second inequality follows from
\(E a_u^2a_v^2\le(Ea_u^4\,Ea_v^4)^{1/2}\le\mathcal B\).

Before taking a maximum, EI11 gives the more local propagation inequality
\[
\begin{aligned}
(E_+a_{x,+}^4)^{1/4}
\le \frac{e^{j/2}}{\sqrt z}\Bigg[
\|a_x\|_4+
\left\|1_{\{Q=1\}}\frac{k(B_{xu}a_v+B_{xv}a_u)}{1+kB_{uv}}\right\|_4
\Bigg].
\end{aligned}
\tag{EI13}
\]
Discarding the factors \(B_{xu},B_{xv}\le1\), the indicator, and the denominator yields
\[
a_{x,+}\le a_x+k(a_u+a_v),\qquad
\boxed{\sqrt{\mathcal B_+}\le\frac{e^j}{z}(1+2k)^2\sqrt{\mathcal B}.}
\tag{EI14}
\]
The local version EI13 is the sharper interface for a source-dependent insertion strategy. The maximum-norm loss in EI14 is made only to obtain a closed universal recurrence.

## 5. The physical deficit pays the partition-function change

For a finite graph define the unnormalized current weight
\(\mathsf w_J(n)=\prod_eJ_e^{n_e}/n_e!\) and the sourceless current partition function
\(Z_0(J)=\sum_{\partial n=\varnothing}\mathsf w_J(n)\).
The standard two-current switching representation of the four-point Ursell function gives
\[
\begin{aligned}
Z_0(J)^2F
=\sum_{a,b,c,d}w_aw_bw_cw_d
\sum_{\substack{\partial n_1=\{a\}\triangle\{b\}\\
\partial n_2=\{c\}\triangle\{d\}}}
\mathsf w_J(n_1)\mathsf w_J(n_2)
1_{\{a\leftrightarrow c\text{ in }n_1+n_2\}}.
\end{aligned}
\tag{EI15}
\]
This is the finite-volume form of the switching/Ursell identity in Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Lemma 3.3 and equation (3.11). It is an adopted current identity. The connection convention includes a vertex connected to itself.

Repeated marks cause no loss: when a pair repeats, switching gives the corresponding product of two two-point functions; for example \(-\kappa_4(\sigma_a,\sigma_a,\sigma_c,\sigma_d)/2=G_{ac}G_{ad}\). When all four repeat, the current connection event is certain and its contribution is \(w_a^4Z_0^2\). This also proves the strict positivity of \(F\) noted after EI6.

Every summand in EI15 is nonnegative because \(w\ge0\). Increasing one coupling increases its unnormalized current weights term by term. Since \(Z_0(J+j\mathbf1_{uv})/Z_0(J)=z\),
\[
\boxed{F_+\ge z^{-2}F.}
\tag{EI16}
\]
For a genuinely new edge, it suffices to retain the configurations with zero multiplicity on that edge. For an increase of an existing edge, termwise weight monotonicity proves the same statement. No stochastic domination between sourced current laws is asserted.

This step concerns the positive current numerator of the physical deficit. A bounded comparison of unconditioned spin densities alone would not imply EI16 or control the new conditional source term in EI9.

## 6. The two-norm recurrence on arbitrary finite graphs

Define dimensionless quantities
\[
n=\sqrt{N/F}=\sqrt{R_X/\delta_X},\qquad
b=\sqrt{\mathcal B/F}.
\]
Combining EI12, EI14, and EI16 cancels the partition-function ratio exactly:
\[
\boxed{n_+\le e^j(n+2kb),\qquad
b_+\le e^j(1+2k)^2b.}
\tag{EI17}
\]
This is a general finite-edge perturbation interface for the actual source. It applies to a cyclic starting graph as well: any available bounds on its two initial norms may be inserted into EI17.

For example, if a starting source obeys \(N\le L F\) and \(\mathcal B\le K F\), then one edge gives
\[
R_{X,+}\le e^{2j}\bigl(\sqrt L+2k\sqrt K\bigr)^2\delta_{X,+}.
\tag{EI18}
\]
More generally, retaining \(\|a_ua_v\|_2\) in EI12 gives the exact source-to-edge cost before replacing it by \(\sqrt{\mathcal B}\). Neither a source envelope nor a different allocation law is substituted for these conditional quantities.

## 7. A forest supplies the missing conditional fourth norm

The new forest input is
\[
\boxed{\max_x E[a_x(q)^4]\le\frac32\,E[T(q)^2]=\frac32N.}
\tag{EI19}
\]
It holds for every finite free forest with arbitrary finite nonnegative couplings, without a coupling bound. The bound on retained couplings is used only when invoking FT21 for \(N/F\).

**Proof.** Remove zero-coupling edges and work first in one positive-coupling tree. Set \(\theta_e=\tanh J_e\), \(\kappa_e=\tanh(2J_e)\). The exact forest disintegration FT9–FT10 gives independent overlap edges \(\xi_e=q_xq_y\), with
\[
E\xi_e=\theta_e^2,\qquad
B_{xy}(q)=\prod_{e\in[x,y]}\kappa_e1_{\{\xi_e=1\}}.
\]
Fix a site \(o\) and four source marks \(a,b,c,d\), allowing repetitions. In the coefficient
\[
K_o(a,b,c,d):=E[B_{oa}B_{ob}B_{oc}B_{od}],
\]
orient every edge away from \(o\), and let \(h_e\in\{0,1,2,3,4\}\) be the number of marks beyond that edge, counted with multiplicity. Its edge factor is one if \(h_e=0\), and
\[
\theta_e\kappa_e^{h_e-1}\quad\text{if }h_e>0,
\tag{EI20}
\]
because \(P(\xi_e=1)\kappa_e=\theta_e\).

For one of the three pairings, define
\[
\mathscr R^{ab,cd}=E[q_aq_cB_{ab}B_{cd}].
\]
The same independent-edge calculation gives edge factor \(\theta_e\) on a split with one or three marks on either side. On a two-versus-two split, its factor is \(\theta_e\kappa_e\) if both pairs cross the split, and \(\theta_e^2\) if both pairs remain on their respective sides. An edge outside the subtree spanned by the marks has factor one.

All two-versus-two edge splits of a tree induce the same unordered partition of these four marked labels: two incompatible splits cannot both be realized by tree edges. Hence two of the three pairings cross every such split. For either crossing pairing, its coefficient dominates EI20 on every edge: the factors agree when \(h_e=1,2\), while \(\theta_e\kappa_e^2\le\theta_e\) for \(h_e=3\), and \(\theta_e\kappa_e^3\le1\) for \(h_e=4\). If no two-versus-two split occurs, every pairing dominates. Every pairing coefficient is nonnegative. Consequently
\[
2K_o(a,b,c,d)\le
\mathscr R^{ab,cd}+\mathscr R^{ac,bd}+\mathscr R^{ad,bc}.
\tag{EI21}
\]
This argument includes repeated marks and zero-length paths. Multiply by \(w_aw_bw_cw_d\ge0\) and sum all ordered marks. The left-hand side becomes \(2E a_o^4\). Each right-hand contraction is \(N\), by relabeling the four marks and the exact identity \(T=\sum_{a,b}w_aw_bq_aB_{ab}\). This proves EI19 on one tree.

For a forest, \(a_o\) receives contributions only from the component containing \(o\). The raw odd response decomposes as a sum of centered independent component responses, so \(N\) is the sum of their nonnegative squared norms. Applying the component result proves EI19 on the whole forest. Zero couplings were already removed, which is exactly the original disconnected law. \(\square\)

## 8. Iteration and the bounded-feedback-coupling theorem

Start from the chosen retained forest. The inherited FT21 gives \(N_0/F_0\le L_0=e^{2J_*}\), and EI19 gives \(\mathcal B_0/F_0\le(3/2)L_0\). Iterating EI17 yields
\[
b_\ell\le e^{j_1+\cdots+j_\ell}P_\ell b_0,
\]
\[
n_m\le e^S\left[n_0+2b_0\sum_{\ell=1}^m k_\ell P_{\ell-1}\right]
\le e^{J_*+S}\left[1+\sqrt6\sum_{\ell=1}^m k_\ell P_{\ell-1}\right].
\tag{EI22}
\]
Squaring proves EI1–EI2. The simpler bounds follow from
\[
P_\ell-P_{\ell-1}=4k_\ell(1+k_\ell)P_{\ell-1}
\ge4k_\ell P_{\ell-1},
\]
and
\[
P_m\le\exp\!\left(4\sum_\ell k_\ell\right)\le e^{8S}.
\]
Since \(\sqrt6/4<1\), the bracket in the first upper bound EI3 is at most \(P_m\), proving the last estimate. Keeping EI22 gives the sharper order-dependent insertion constant, and the one-edge expression EI4 follows immediately.

The insertions may join distinct current components or distinct original graph components. All conditional increment formulas and the current numerator comparison remain valid; no original connection is assumed. If an inserted coupling is zero, \(k=0\), \(z=1\), the law is unchanged, and EI17 is exactly the identity bound. Increasing an already present coupling is also allowed. For the graph theorem, adding each edge outside a spanning forest once is sufficient.

Components with identically zero source weights can be omitted when they are disconnected from all source-bearing components in the final graph: they are independent and do not affect \(T\), \(N\), \(C\), or \(F\). Other locality improvements should use EI10–EI13 before their maximum-norm relaxation.

## 9. Consequences and the remaining original-model boundary

For the same actual source, let \(r=T/C\), \(m=M/C\). The inherited exact identity is \(\delta_X=Er^2-\operatorname{Var}m\). Thus every constant \(L\) supplied above yields
\[
\boxed{
\operatorname{Var}m\le(L-1)\delta_X,\qquad
\mathcal I_{\rm full}=E\frac{r^2}{m}\le\min\{1,\sqrt{L\delta_X}\},\qquad
\delta_X\ge\frac{\mathcal A_I}{L}.
}
\tag{EI23}
\]
The information inequality uses \(|r|\le m\) and Cauchy–Schwarz, as in FT23. The allocation consequence uses the inherited same-source projection inequality \(\mathcal A_I\le Er^2\), valid for every finite observation set \(I\). Sources need not lie in that observation set. These are scalar source-contracted consequences; no signed mixed-source matrix extension is asserted.

Uniformly bounded total feedback coupling \(S\) therefore gives a genuine full-overlap information modulus on graph families of unbounded size. This includes bounded cycle rank at bounded couplings, and also many very weak extra edges whose total coupling remains bounded. The original fixed-coupling cubic graph does not satisfy that structural hypothesis on growing boxes.

The sharper next interface is EI11–EI13: one must pay the actual local conditional factors \(B_{xu}a_v+B_{xv}a_u\) and \(a_ua_v\), rather than all added couplings indiscriminately. Bounds for marked current components in another experiment do not identify these conditional norms without an additional law-preserving argument. No such identification, cubic-scale uniformity, or conformal-limit conclusion is claimed here.

## 10. Provenance

FT9–FT10 and FT21 of the inherited [overlap-source-16.md](overlap-source-16.md) supply the exact forest edge disintegration and its established response/deficit bound. The finite current switching identity EI15 is inherited; its primary source and normalization are given in Section 5. GKS and the four-spin Lebowitz inequality are used only in the actual zero-field conditional ferromagnets specified in Section 2.

The exact edge-tilt formula was also supplied independently by the root contributor during discussion; this is overlapping development, not an independent audit. The coupled conditional norm interface EI10–EI18, the forest auxiliary estimate EI19–EI21, and the finite-insertion closure EI22–EI23 are the derivations of this continuation. They preserve the original source, its final normalization, and the actual full overlap throughout.
