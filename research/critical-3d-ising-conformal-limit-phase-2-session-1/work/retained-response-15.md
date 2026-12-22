# Exact FK reveal innovations and vanishing cavity loss on separated masks

Phase 2, session 1, batch 16. Author derivations, 2026-10-29 (UTC), without an independent review or a claim of literature priority. The unit `ENTRY.md` was reread in full. Starting main: `53cf77c3a579a643986171e287003d2462717fa8`; own preceding batch: `ace26b913dc6fd493e4cab078ed273825172ff6d`.

## Scope and new content

The model throughout is the original zero-field, nearest-neighbor ferromagnetic Ising model on the cubic lattice, first in a finite free volume and then in its critical free infinite-volume state. The source is the same nonnegative linear spin source as in the unit. Every posterior and every expectation below uses the actual overlap experiment.

This note supplies:

1. An exact, source-weighted one-edge innovation formula. It separates the joining of two sign components from the posterior change in FK geometry when an edge closes a cycle. The square is taken only after the actual posterior average.
2. A sharpened original-model cavity bound for separated observation sets. Its loss is the fourth power of a plus-boundary magnetization in an empty ball, and therefore tends to zero as the lattice separation grows. This gives an asymptotically sharp two-sided Gaussian/reveal comparison, including the physical deficit.
3. Two quantified limitations of absolute FK estimates: the old geometry-before-projection bound loses powers of the correlation even for a genuine two-site Ising source; a positive single-spin-correlation all-walk series cannot converge at a fixed spectral reveal budget on any positive-signal family with vanishing maximal source mark.

The bridge and cycle budgets stated below remain unpaid for the critical macroscopic source. No uniform even-response estimate, fixed-time physical deficit floor, or conformal scaling limit is claimed.

### Adopted inputs and attribution

- [ER] The exact scalar channel calculation, coordinate replacement, actual allocation FKG property, reveal martingale, and earlier FK representation are adopted from the unit's [retained-response-13.md](https://github.com/TheorySwampland/ising-model-cache/blob/ace26b913dc6fd493e4cab078ed273825172ff6d/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-13.md), especially ER15--ER18 and ER21--ER30. The general binary-channel comparison has its external attributions there; it is not claimed anew here.
- [MC] Separated actual masks, their deterministic extraction, the conditional signal floor, and the retained growing spin mode are adopted from [retained-response-14.md](https://github.com/TheorySwampland/ising-model-cache/blob/ace26b913dc6fd493e4cab078ed273825172ff6d/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-14.md).
- [SG/WO] The source Schur inequality and general collective-mode obstruction are adopted from WO33–WO38 in [retained-response-12.md](retained-response-12.md). The compact-source maximal-mark bound is SG28 in [overlap-signal-13.md](overlap-signal-13.md). The weighted all-walk consequence below is derived explicitly.
- [ADS] M. Aizenman, H. Duminil-Copin and V. Sidoravicius, [Random Currents and Continuity of Ising Model's Spontaneous Magnetization](https://arxiv.org/abs/1311.1937v3), Communications in Mathematical Physics 334 (2015), 719--742, DOI [10.1007/s00220-014-2093-y](https://doi.org/10.1007/s00220-014-2093-y). The only new external input used here is vanishing critical spontaneous magnetization for the specified nearest-neighbor three-dimensional model. The finite-volume DLR and channel consequences are proved below. No quantitative decay exponent is imported.

## 1. The actual posterior on FK geometry

Let
\[
X=\sum_xw_x\sigma_x,\qquad X'=\sum_xw_x\tau_x,\qquad
C=E X^2>0,\qquad w_x\ge0,
\]
where the source support is finite and the replicas are independent. Put \(q_i=\sigma_i\tau_i\). The observation set \(I\) is finite. Conditional on a pair of independent FK bond configurations
\(\Omega=(\omega,\omega')\), write
\[
\sigma_x=\epsilon_{C(x)},\qquad
\tau_x=\zeta_{D(x)},\qquad
W_C=\sum_{x\in C}w_x,\quad W'_D=\sum_{x\in D}w_x.
\tag{RI1}
\]
The signs of the FK clusters are independent fair signs.

For a revealed set \(J\subset I\), form the bipartite multigraph \(H_J(\Omega)\): its vertices are the FK clusters of the two replicas, and a revealed site \(j\) is an edge joining \(C(j)\) and \(D(j)\), labelled by \(q_j\). Only clusters meeting \(I\) or the source need to be retained as vertices; include the remaining relevant clusters as isolated vertices.

As in ER14, relative to independent fair labels on the edges, the conditional likelihood is
\[
L_J(\Omega,q_J)
=2^{\ell(H_J)}
  {\bf1}\{\text{the product of labels on every cycle is }+1\}.
\tag{RI2}
\]
Indeed, a compatible label vector leaves one independent fair cluster-sign choice per connected component. Its probability is \(2^{-(|V|-k)}\), compared with \(2^{-|J|}\) under fair edge labels, and \(\ell=|J|-|V|+k\). Thus the actual geometry posterior is
\[
\pi_J(d\Omega)
=\frac{L_J(\Omega,q_J)}
        {E_{\mathrm{FK}\otimes2}L_J(\Omega,q_J)}
  P_{\mathrm{FK}\otimes2}(d\Omega).
\tag{RI3}
\]
The denominator is retained. No forest approximation or independent-label replacement is made.

Choose a deterministic anchor in each connected component \(c\) of \(H_J\). For compatible labels, let \(\eta_v\in\{-1,1\}\) be the relative sign of a cluster vertex \(v\), with the anchor assigned \(+1\). Then
\[
\epsilon_C=\eta_C\xi_c,\quad \zeta_D=\eta_D\xi_c,
\qquad
A_c=\sum_{C\in c}W_C\eta_C,\quad
B_c=\sum_{D\in c}W'_D\eta_D,
\tag{RI4}
\]
where the \(\xi_c\) are conditionally independent fair signs. In particular
\[
X=\sum_cA_c\xi_c,\qquad X'=\sum_cB_c\xi_c.
\]
Changing the anchor changes the signs of \(A_c,B_c,\eta_v\) together and leaves all quantities used below unchanged.

Use the symmetric latent even source
\[
F=\frac{X^2+X'^2}{2C},\qquad R=\frac{XX'}{C}.
\]
Replica interchange leaves every overlap record invariant, so
\[
E[F\mid q_J]=E[X^2/C\mid q_J].
\tag{RI5}
\]
At fixed geometry and record define
\[
M_\Omega=\frac1{2C}\sum_c(A_c^2+B_c^2),\qquad
R_\Omega=\frac1C\sum_cA_cB_c,
\tag{RI6}
\]
and
\[
F_\Omega^{+}=M_\Omega+R_\Omega
 =\frac1{2C}\sum_c(A_c+B_c)^2,\qquad
F_\Omega^{-}=M_\Omega-R_\Omega
 =\frac1{2C}\sum_c(A_c-B_c)^2.
\tag{RI7}
\]
These are precisely the conditional expectations of \(F,R,F+R,F-R\) given \((\Omega,q_J)\). The actual conditional source means are obtained by averaging them under \(\pi_J\).

For fixed finite \(I\) and source support, these identities extend to the original critical infinite-volume free state. Only the partitions induced on the finite set consisting of observation and source sites enter the formulas. In a monotone free FK exhaustion, connectivity of each pair in that set converges to its infinite-volume connectivity; there are only finitely many such pairs. The finite-dimensional induced partitions therefore converge. The fixed-support source expressions are bounded, \(C\) converges to a positive value, and every prescribed finite overlap record has positive probability by finite energy. Conditional formulas thus pass to the limit with their actual denominators. This also supplies a finite-volume definition if one wishes to avoid discussing unused infinite clusters.

## 2. One more reveal: bridge response and cycle feedback

Fix an unrevealed site \(i\). Let \(U,V\) be the components of \(H_J\) containing its left and right endpoint clusters, respectively, and set
\[
\eta_i=\eta_{C(i)}\eta_{D(i)},\qquad
T_i=\eta_i{\bf1}_{\{U=V\}}.
\tag{RI8}
\]
If \(U\ne V\), then \(q_i=\eta_i\xi_U\xi_V\) is conditionally fair. If \(U=V\), its value is already determined by the labels along a path, and is \(T_i\). Consequently
\[
E[q_i\mid\Omega,q_J]=T_i,\qquad
T_i^2={\bf1}_{\{U=V\}}.
\tag{RI9}
\]
The event in RI9 is exactly the event that adjoining the edge \(i\) increases the cycle rank by one. It is a local cycle-closing event relative to the already revealed graph, not the event that some cycle exists anywhere.

Define the even and odd bridge coefficients
\[
\beta_i^{m}
 =\frac{\eta_i}{C}(A_UA_V+B_UB_V){\bf1}_{\{U\ne V\}},
\]
\[
\beta_i^{r}
 =\frac{\eta_i}{C}(A_UB_V+A_VB_U){\bf1}_{\{U\ne V\}}.
\tag{RI10}
\]
Expanding the two source polynomials in the independent component signs gives
\[
E[Fq_i\mid\Omega,q_J]=M_\Omega T_i+\beta_i^m,
\]
\[
E[Rq_i\mid\Omega,q_J]=R_\Omega T_i+\beta_i^r.
\tag{RI11}
\]
For a bridge, only the cross term involving \(\xi_U\xi_V\) survives multiplication by \(q_i\). For a cycle-closing edge, \(q_i=T_i\) is already fixed. This proves RI11 without any sum over paths and without exposing geometry to the observer.

Write \(\bar M=E_{\pi_J}M_\Omega\) and \(a_i=E_{\pi_J}T_i\) in this section only; \(a_i\) here denotes the current cavity mean, not the source mark used in section 6. Then the exact conditional covariance is
\[
\boxed{\;
\operatorname{Cov}(F,q_i\mid q_J)
 =\underbrace{E_{\pi_J}\beta_i^m}_{b_i}
  +\underbrace{\operatorname{Cov}_{\pi_J}(M_\Omega,T_i)}_{c_i}.
\;}
\tag{RI12}
\]
The first term is the response from joining two sign components. The second is feedback from reweighting the actual geometry posterior according to a cycle constraint. In both terms the averaging over geometry precedes squaring.

For completeness, Bayes' rule gives the exact posterior update after observing \(q_i=q\):
\[
\pi_{J\cup\{i\}}(d\Omega)
 =\frac{1+qT_i}{1+qa_i}\,\pi_J(d\Omega).
\tag{RI13}
\]
On compatible geometries the even conditional mean changes by
\[
M_\Omega^{\rm new}=M_\Omega+q\beta_i^m.
\tag{RI14}
\]
This follows by merging the two root signs if \(U\ne V\); otherwise the same component remains and \(\beta_i^m=0\). Since \(\beta_i^mT_i=0\), averaging RI14 with RI13 yields
\[
\bar M_{\rm new}-\bar M
 =\frac{q(b_i+c_i)}{1+qa_i}
 =\frac{q-a_i}{1-a_i^2}(b_i+c_i).
\tag{RI15}
\]
Thus the actual conditional squared increment is exactly
\[
E[(\bar M_{\rm new}-\bar M)^2\mid q_J]
 =\frac{(b_i+c_i)^2}{1-a_i^2}.
\tag{RI16}
\]
The denominator here is the original cavity variance. It has not been replaced by a geometry-conditioned value.

### Physical signed increment

The same derivation applies to \(R\) and to \(F\pm R\). Their bridge coefficients are
\[
\beta_i^\pm
 =\frac{\eta_i}{C}(A_U\pm B_U)(A_V\pm B_V)
  {\bf1}_{\{U\ne V\}},
\tag{RI17}
\]
and their actual covariances are
\[
d_i^\pm
 =E_{\pi_J}\beta_i^\pm
  +\operatorname{Cov}_{\pi_J}(F_\Omega^\pm,T_i).
\tag{RI18}
\]
For an exact reveal, the increase of the physical deficit is
\[
-\frac{d_i^+d_i^-}{1-a_i^2}.
\tag{RI19}
\]
It is nonnegative by the actual allocation FKG property: after the common record, the full allocation density for \(F+R\) is increasing and that for \(F-R\) is decreasing. This is the same actual-law sign input as ER30. It does not assign a sign to the individual terms in RI18. In particular
\[
-\beta_i^+\beta_i^-
=-\frac{(A_U^2-B_U^2)(A_V^2-B_V^2)}{C^2}
 {\bf1}_{\{U\ne V\}}
\]
has no sign supplied by the algebra. Retaining the full posterior covariance product is necessary.

## 3. A source-weighted reveal budget with exact denominators

Let sites be revealed at independent exponential times of rates \(u_i^2\), and let \(\mathcal R_s\) contain the revealed set and its labels up to time \(s\). The clocks are independent of the spins. At every history use the definitions in section 2 for unrevealed \(i\). Put
\[
V(t)=\operatorname{Var}(E[F\mid\mathcal R_t]).
\]
ER22 and RI12 give the exact representation
\[
\boxed{\quad
V(t)=\int_0^t
 E\sum_{i\notin J_s}u_i^2
 \frac{(b_i+c_i)^2}{1-a_i^2}\,ds.
\quad}
\tag{RI20}
\]
This is a new geometric resolution of the existing reveal martingale, rather than another zero-time expansion.

Suppose a uniform cavity bound \(1-a_i^2\ge\nu_*>0\) holds. The original finite-energy argument always allows \(\nu_*=1-\tanh(6\beta_c)^4\). For an \(L\)-separated observation set, section 4 permits the better \(\nu_*=1-(m_L^+)^4\). Define
\[
\mathcal B(s)=E\sum_{i\notin J_s}u_i^2 b_i^2,\qquad
\mathcal C(s)=E\sum_{i\notin J_s}u_i^2 c_i^2.
\]
Minkowski's inequality in the joint time/history/site \(L^2\) space proves
\[
\sqrt{V(t)}
\le \nu_*^{-1/2}
\left[
\left(\int_0^t\mathcal B(s)\,ds\right)^{1/2}
+\left(\int_0^t\mathcal C(s)\,ds\right)^{1/2}
\right].
\tag{RI21}
\]
In particular the two explicit estimates
\[
\mathcal B(s)\le L_BsA,\qquad
\mathcal C(s)\le L_CsA,\qquad 0\le s\le t_0,
\tag{RI22}
\]
would imply
\[
V(t)\le
\frac{(\sqrt{L_B}+\sqrt{L_C})^2}{2\nu_*}\,t^2A,
\qquad 0\le t\le t_0.
\tag{RI23}
\]
Here \(A=\sum_i u_i^2g_i^4/C^2\) is exactly the original source signal. RI22 has not been proved for the growing collective class.

There is a source-weighted localization of the cycle contribution. Let
\[
\alpha_i=E_{\pi_J}T_i^2
=\pi_J(U=V).
\]
Cauchy--Schwarz gives
\[
\boxed{\quad
|c_i|^2
\le\alpha_i E_{\pi_J}
 \left[(M_\Omega-\bar M)^2{\bf1}_{\{U=V\}}\right].
\quad}
\tag{RI24}
\]
It also gives \(|c_i|^2\le\operatorname{Var}_{\pi_J}(M_\Omega)
(\alpha_i-a_i^2)\). These inequalities pay a source fluctuation on the actual cycle-closing event. They do not pay the existence of an unrelated microscopic cycle.

For comparison, the unweighted cycle-rank evolution is exactly
\[
E\ell(H_{J_t})=
\int_0^t E\sum_{i\notin J_s}u_i^2\alpha_i\,ds.
\tag{RI25}
\]
To prove it, a new edge raises the rank precisely on \(U=V\); condition on the current actual record and then use the independent clock hazard. Extensive cycle rank alone neither proves nor disproves a large value of the weighted covariance in RI24. Also a small \(|a_i|=|E_{\pi_J}T_i|\) does not imply a small \(\alpha_i=E_{\pi_J}T_i^2\).

The symmetric source makes one elementary uniform bound transparent:
\[
\operatorname{Var}F
=\frac{E X^4-C^2}{2C^2}\le1,
\qquad E M_\Omega^2\le E F^2\le2.
\tag{RI26}
\]
The inequality is the ordinary nonnegative-source Lebowitz bound \(E X^4\le3C^2\); conditional Jensen proves the geometry bound, averaged over actual records and geometries. Such an unweighted moment estimate does not supply the \(sA\) factor in RI22.

The Gaussian even response is bounded above by the exponential-reveal response at the same time, since \(v(tu_i^2)\le1-e^{-tu_i^2}\) and ER27 applies. Hence a proof of RI22 with the stated uniform constants would indeed pay the original Gaussian target. No surrogate output law is involved in that implication.

## 4. Empty-ball DLR cavity estimate

Write
\[
\Lambda_L(i)=i+[-L,L]^3\cap\mathbb Z^3,\qquad
m_L^+=\langle\sigma_i\rangle_{\Lambda_L(i),\beta_c}^{+}.
\]
Translation invariance makes \(m_L^+\) independent of \(i\). Let the finite observation set satisfy
\[
I\cap\Lambda_L(i)=\{i\}\qquad(i\in I).
\tag{SCV1}
\]
In particular this holds if its pairwise \(\ell^\infty\) distances exceed \(L\).

**Cavity theorem.** Let \(W\) be any collection of coordinate observations at sites of \(I\setminus\{i\}\), with any mixture of Gaussian channels, exact reveals, and erasures, and independent observation noise. Then under the original pair of replicas
\[
\boxed{\quad
\left|E[q_i\mid W]\right|\le(m_L^+)^2,\qquad
\operatorname{Var}(q_i\mid W)\ge1-(m_L^+)^4.
\quad}
\tag{SCV2}
\]
The bound is uniform in all channel strengths, observations, source sizes, and the number of coordinates. It does not assume a bound on the collective spin covariance.

**Finite-volume proof.** Take a free volume containing \(\Lambda_L(i)\) and all its nearest-neighbor exterior neighbors. Condition on the two spin configurations outside \(\Lambda_L(i)\), and, if necessary, on all observation noises. The two inside configurations are conditionally independent original Ising Gibbs kernels, with the two fixed exterior spin boundaries. All the variables in \(W\) are measurable outside the ball together with those noises. Ferromagnetic boundary monotonicity and spin-flip symmetry give, for every exterior boundary \(\xi\),
\[
-m_L^+\le
\langle\sigma_i\rangle_{\Lambda_L(i)}^\xi
\le m_L^+.
\tag{SCV3}
\]
The conditioned expectation of \(q_i\) is the product of two such means. Its absolute value is at most \((m_L^+)^2\). Taking the conditional expectation down to \(W\) proves SCV2. Since \(q_i^2=1\), its conditional variance is \(1-E[q_i\mid W]^2\).

**Infinite-volume proof.** The specified free critical state is a Gibbs state for the original finite-range interaction. The product of its two independent replicas has, conditioned on the two exteriors of the ball, the product of the two finite-volume DLR kernels. The same boundary sandwich SCV3 therefore applies directly. The observation noises remain independent and the tower argument is identical. Alternatively the finite-volume uniform statement passes through the original free exhaustion for each finite observation experiment. The argument uses the original spin kernels before conditioning on the output; it never treats the overlap posterior as a pair-Ising model.

By monotonicity of plus-boundary volumes and [ADS],
\[
m_L^+\downarrow m^+(\beta_c)=0,\qquad
\varepsilon_L:=(m_L^+)^4\downarrow0.
\tag{SCV4}
\]
No rate in \(L\) is asserted. The theorem would hold with \(m_L^+\) at any temperature; only the vanishing in SCV4 uses the critical result.

For the MC masks, take any integer radius below their guaranteed lattice separation. Their separation tends to infinity, while the physical spacing tends to zero. Thus SCV4 applies to their actual growing, separated collective family. When a mask is random but selected independently of the spins, first condition on the mask and apply the same theorem. Source-weighted deterministic extraction does not affect this independence.

## 5. Exact Gaussian/reveal coefficients and a dimension-free consequence

For a fair binary input observed through \(\sqrt{s}Q+Z\), let
\[
v(s)=E_*\tanh^2(\sqrt{s}Y).
\]
Here the star is only the scalar fair-input output law; tensorized experiments below always have the original correlated overlap law.

For any current side information \(W\), write \(a=E[Q\mid W]\). ER25 gives the ratio between the scalar channel's explained-variance gain and the full-reveal gain:
\[
Q_s(a)=(1-a^2)E_*
\frac{r^2}{1-a^2r^2},\qquad r=\tanh(\sqrt{s}Y).
\tag{SCV5}
\]
Under SCV2, \(a^2\le\varepsilon_L\). The integrand decreases as \(a^2\) increases, and \(z/(1-\varepsilon_Lz)\) is convex. Therefore
\[
\boxed{\qquad
p_L^-(s):=\frac{(1-\varepsilon_L)v(s)}
                   {1-\varepsilon_Lv(s)}
\le Q_s(a)\le v(s)=:p^+(s).
\qquad}
\tag{SCV6}
\]
The upper bound follows pointwise from
\((1-a^2)/(1-a^2r^2)\le1\). The exact loss between the two paid coefficients is
\[
0\le p^+(s)-p_L^-(s)
=\frac{\varepsilon_L v(s)(1-v(s))}
       {1-\varepsilon_Lv(s)}
\le\varepsilon_Lv(s).
\tag{SCV7}
\]

For a latent square-integrable \(H\), write
\[
V_H^{\mathrm E}(p)
=\operatorname{Var}(E[H\mid J,q_J]),
\qquad P(i\in J)=p_i
\]
with independent reveal indicators, and write \(V_H^{\mathrm G}(t)\) for the actual Gaussian experiment. The side information encountered in every coordinate replacement satisfies SCV2. Consequently
\[
V_H^{\mathrm E}\bigl(p_L^-(tu_i^2)\bigr)
\le V_H^{\mathrm G}(t)
\le V_H^{\mathrm E}\bigl(v(tu_i^2)\bigr).
\tag{SCV8}
\]
For the even source take \(H=F\), or equivalently \(X^2/C\) after projection. The same order holds for the physical deficit:
\[
D^{\mathrm E}\bigl(p_L^-(tu_i^2)\bigr)
\le D^{\mathrm G}(t)
\le D^{\mathrm E}\bigl(v(tu_i^2)\bigr).
\tag{SCV9}
\]
To justify SCV9, at every replacement the conditional change equals the scalar coefficient times
\(-\operatorname{Cov}(\mathfrak f,q_i\mid W)
\operatorname{Cov}(\mathfrak g,q_i\mid W)\), which is nonnegative under the pinned/external-field allocation FKG property. Thus SCV9 is not obtained by subtracting two separate explained-variance inequalities.

### A quantitative near-equality after a small time rescaling

Fix a finite horizon \(T>0\), assume \(0\le u_i\le1\), and put
\[
\kappa_L(T)=e^{2T}\varepsilon_L.
\]
If \(\kappa_L(T)<1\), then for all \(0\le s\le T\),
\[
p_L^-(s)\ge v\bigl((1-\kappa_L(T))s\bigr).
\tag{SCV10}
\]
Here is a direct verification of the scalar input needed for this step. If \(Z\) is standard normal and \(x=s+\sqrt{s}Z\), binary posterior symmetry gives
\(v(s)=E\tanh x\). Differentiation and Gaussian integration by parts, followed by
\(E[\operatorname{sech}^2x\,\tanh x]
=E[\operatorname{sech}^2x\,\tanh^2x]\),
give
\[
v'(s)=E\operatorname{sech}^4(s+\sqrt{s}Z).
\]
The displayed posterior identity follows from
\(E[Q\,h(r)r]=E[h(r)r^2]\) for an even function \(h\), and symmetry between the two conditional output laws. Jensen and \(0\le\operatorname{sech}^2x\le1\) imply
\[
(1-v(s))^2\le v'(s)\le1-v(s).
\tag{SCV11}
\]
In particular \(v(s)\le1-e^{-s}\le s\) and \(v'(s)\ge e^{-2T}\) on \([0,T]\). Therefore
\[
v(s)-v((1-\kappa_L(T))s)
\ge\kappa_L(T)s e^{-2T}
=\varepsilon_Ls\ge\varepsilon_Lv(s).
\]
Combine this with \(p_L^-(s)\ge(1-\varepsilon_L)v(s)\) to obtain SCV10, also at \(s=0\) by continuity.

Define a reveal profile \(\mathcal F(t)\) using the probabilities \(v(tu_i^2)\), either for the even variance or for the physical deficit; let \(\mathcal G(t)\) be its actual Gaussian counterpart. Both reveal profiles are nondecreasing. SCV8--SCV10 give
\[
\boxed{\quad
\mathcal F((1-\kappa_L(T))t)
\le\mathcal G(t)\le\mathcal F(t),
\qquad 0\le t\le T.
\quad}
\tag{SCV12}
\]
For the even variance, RI26 gives \(0\le\mathcal F\le1\). For the physical deficit the original comparison gives
\[
0\le\mathcal F\le\delta_X
=\frac{3C^2-E X^4}{2C^2}\le1.
\]
Consequently, for any \(0<a<b\le T\),
\[
\boxed{\quad
\int_a^b[\mathcal F(t)-\mathcal G(t)]\,\frac{dt}{t}
\le-\log(1-\kappa_L(T)).
\quad}
\tag{SCV13}
\]
To prove this, bound the integrand by
\(\mathcal F(t)-\mathcal F(ct)\), \(c=1-\kappa_L(T)\), change variables \(x=\log t\), and subtract the two translated integrals. Only two endpoint intervals of length \(-\log c\) remain; the upper endpoint contributes at most that length and the lower endpoint contribution is nonnegative and subtracted. This proof does not depend on \(|I|\).

Thus on the separated MC family, the Gaussian and exact-reveal profiles have an \(o(1)\) integrated gap on every fixed positive strength interval, even when the spin covariance has a growing collective eigenvalue. It also bounds the logarithmic measure of strengths at which the gap exceeds a given positive tolerance. A pointwise uniform gap bound is not claimed: a nondecreasing profile can have a narrow transition. Most importantly, this comparison does not bound the common even-response profile itself.

## 6. Why a positive single-\(G\) walk expansion cannot close the signal regime

Return to the source marks
\[
g_i=E[X\sigma_i],\qquad h_i=\frac{g_i^2}{C},\qquad
h_{\max}=\max_{i\in I}h_i,\qquad
A=\sum_i u_i^2h_i^2.
\]
Assume the original allocation condition
\[
D_u(G\circ G)D_u\preceq I.
\tag{NW1}
\]
It is the squared-correlation kernel that governs this admissibility.

The original source Schur inequality is
\[
G\succeq gg^{\mathsf T}/C.
\]
Set \(H=D_uGD_u\) and \(z=D_ug/\sqrt C\). Then
\[
H\succeq zz^{\mathsf T},\qquad
\|H\|_{\rm op}\ge\|z\|^2=\sum_i u_i^2h_i
\ge A/h_{\max}.
\tag{NW2}
\]
For reveal probabilities \(p_i=s u_i^2\), let
\[
H_p=D_{\sqrt p}GD_{\sqrt p}=sH.
\]
It follows that
\[
\boxed{\qquad
\|H_p\|_{\rm op}\ge \frac{sA}{h_{\max}}.
\qquad}
\tag{NW3}
\]
In particular, for the compact sources whose established bound is
\(h_{\max}\le C_f/R\), a positive signal floor \(A_R\ge a_*>0\) implies
\[
\|H_p\|_{\rm op}\ge c_f sR.
\tag{NW4}
\]
This statement is conditional on the same signal floor as the MC extraction; it does not establish that floor.

The obstruction also holds for an actual source-weighted all-walk sum. By the spectral theorem and Jensen for \(x^n\), for integers \(n\ge1\),
\[
z^{\mathsf T}H_p^nz
\ge \|z\|^2
  \left(\frac{z^{\mathsf T}H_pz}{\|z\|^2}\right)^n
\ge\|z\|^2(s\|z\|^2)^n.
\tag{NW5}
\]
Hence the nonnegative series
\(\sum_{n\ge0}z^{\mathsf T}H_p^nz\) diverges whenever
\(sA/h_{\max}\ge1\). To license a Neumann bound using this kernel would require
\[
s<h_{\max}/A,\qquad\text{and therefore }sA<h_{\max}\longrightarrow0.
\tag{NW6}
\]
Thus the required perturbative range would erase the original fixed-budget odd certificate.

The relevance to FK paths is precise. Here is the distinct-cluster product fact used for this interpretation. Let \(A_1,\ldots,A_k\) be specified nonempty groups of sites in a finite free FK graph, and require each group to lie in one FK cluster, with these \(k\) clusters pairwise distinct. Then the probability is at most
\[
\prod_{r=1}^k
\phi^{\mathrm{free}}\{A_r\text{ lies in one cluster}\}.
\]
To prove this, expose the full cluster of one chosen point in \(A_1\). If it fails to contain \(A_1\), or meets any later group, the required event fails. Otherwise all its exterior incident bonds are closed, and the conditional law on the remaining induced graph is free FK. Apply the same argument inductively to the remaining groups. Each remaining group's free connection probability in the deleted domain is bounded above by its probability in the original domain, by free FK domain monotonicity. Integrating the first exposed cluster proves the assertion. The same statement follows in the free infinite-volume exhaustion for finitely many specified sites.

A specified alternating simple path or cycle in the bipartite cluster graph has pairwise distinct cluster vertices on each replica side. Its successive pairs of incident observed sites are the groups just considered. Applying the lemma on each replica side and then independence of the replicas bounds its probability by the product of the corresponding single-replica \(G\) factors. This distinct-cluster qualification is essential; no unrestricted FK BK inequality is assumed. Replacing the sum over such paths by an unrestricted positive matrix-walk series brings in \(H_p\), not \(D_{\sqrt p}(G\circ G)D_{\sqrt p}\), and encounters NW3--NW6.

This rules out that particular absolute all-walk summation at fixed signal budget. It does not rule out a finite simple-path expansion with additional structure, an estimate retaining squared posterior averages, or a source-sensitive reorganization. Separation removes short lattice cycles but does not change the source Schur lower bound.

## 7. Exact actual-source diagnostic for the old geometry projection bound

This example is used to measure an analytic loss in ER17, not to test the macroscopic conjecture numerically. Choose two sites \(i,j\) in the original Ising model, put
\[
\rho=G_{ij}\in(0,1),\qquad
X=\sigma_i+\sigma_j,\qquad C=2(1+\rho),
\]
and reveal \(q_i,q_j\) exactly. Set \(z=q_iq_j\). The actual label density relative to two fair bits is
\[
D(z)=1+\rho^2z.
\tag{DL1}
\]
Indeed \(E q_i=E q_j=0\) and \(E q_iq_j=\rho^2\). Also
\[
E\left[(X^2/C-1)q_iq_j\right]=\rho(1-\rho),
\]
by \(X^2=2+2\sigma_i\sigma_j\) and replica independence. Fourier expansion on the two output bits therefore gives
\[
m(q_i,q_j)-1
=\frac{\rho(1-\rho)z}{1+\rho^2z},
\]
\[
\Psi_X(\{i,j\})
=\frac{\rho^2(1-\rho)^2}{1-\rho^4}
=\frac{\rho^2(1-\rho)}
       {(1+\rho)(1+\rho^2)}.
\tag{DL2}
\]
All these are full-strength exact-reveal identities, not a Taylor expansion in reveal time.

Let \(U,V\) be the indicators that \(i,j\) belong to the same FK cluster in the first and second replicas. They are independent Bernoulli variables of mean \(\rho\). The observed graph is cyclic precisely on \(U=V=1\). Its likelihood is
\[
L_J=1+UVz.
\]
The source's unobserved geometric second moment is
\[
\rho_\Omega=\frac{1+U}{1+\rho}
\]
in the first replica. The symmetric version is
\((2+U+V)/(2(1+\rho))\); after averaging conditional on the labels both give the same geometry response. Direct Bayes calculation gives the actual projected geometry and open-path responses
\[
\mathcal G(q)
=E[\rho_\Omega\mid q]-1
=\frac{\rho^2(1-\rho)}{1+\rho}
  \frac{z}{D(z)},
\]
\[
\mathcal P(q)
=\frac{\rho(1-\rho)}{1+\rho}
  \frac{z}{D(z)}.
\tag{DL3}
\]
Thus \(\mathcal G=\rho\mathcal P\) and
\(m-1=\mathcal P+\mathcal G\). Their cross term is positive. In the actual output law,
\[
E\mathcal P^2
=\frac{\rho^2(1-\rho)}
       {(1+\rho)^3(1+\rho^2)},\qquad
E\mathcal G^2
=\frac{\rho^4(1-\rho)}
       {(1+\rho)^3(1+\rho^2)}.
\tag{DL4}
\]
For example, \(E_*[1/D(z)]=1/(1-\rho^4)\) verifies both formulas directly.

In contrast, the old ER17 open-path bound conditions on geometry before applying \(L^2\) contraction. For this source it is
\[
P_X^{\rm ER17}=\frac{\rho(1-\rho)}{(1+\rho)^2}.
\tag{DL5}
\]
Only the event \(U=0,V=1\) contributes: it joins the two distinct left source clusters. Therefore
\[
\frac{P_X^{\rm ER17}}{\Psi_X(\{i,j\})}
=\frac{1+\rho^2}{\rho(1+\rho)}
\longrightarrow\infty
\quad\text{as }\rho\downarrow0.
\tag{DL6}
\]
The symmetric preprojection source improves DL5 by a factor of two, which does not change this loss of one power of \(\rho\).

For the geometry part, put \(Z=(U-\rho)/(1+\rho)\) and
\(B=\{U=V=1\}\). The second branch of ER17 is
\[
E[Z^2{\bf1}_B]
+\frac{(E[Z{\bf1}_B])^2}{1-P(B)}
=\frac{\rho^2(1-\rho)}{(1+\rho)^3}.
\]
It is smaller than \(EZ^2\), so
\[
K_X^{\rm ER17}
=\frac{\rho^2(1-\rho)}{(1+\rho)^3},
\qquad
\frac{K_X^{\rm ER17}}{E\mathcal G^2}
=\frac{1+\rho^2}{\rho^2}\longrightarrow\infty.
\tag{DL7}
\]
The symmetric geometric source gives the same second branch and hence the same conclusion.

Spatially separated sites in the actual critical cubic state can have \(\rho\to0\), so these losses occur within the specified model and with its genuine source. ER17 remains a valid upper bound. The diagnostic shows why exposing geometry before squaring can lose the correlation factors needed for a squared-correlation allocation budget. RI12 and RI20 retain the posterior averaging that these estimates discard.

## 8. What is paid and the next mathematical target

SCV2--SCV13 are proved bounds on the actual growing separated observation class. They improve the channel conversion and its conditional denominators; they do not require or imply a weak-core approximation.

RI12--RI25 identify the remaining source-dependent quantities without a global forest event. A useful next theorem would bound \(\mathcal B(s)\) and \(\mathcal C(s)\) in RI22, or directly the full physical covariance product in RI19, uniformly at a fixed subunit squared-correlation spectral budget. The source weights, posterior covariance, and order of averaging are essential: DL6--DL7 and NW3--NW6 quantify losses from removing them.

The previous conditional signal floor and deterministic separated-family extraction remain exactly as in MC. This note does not turn them into an unconditional macroscopic non-Gaussian lower bound.
