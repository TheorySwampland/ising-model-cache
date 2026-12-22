# Collective overlap response: a forced boundary layer and two scoped failure records

Fourteenth exploration batch for phase-2-session-1. Date: 2026-10-28 (America/Los_Angeles). Baseline: `ising-model-cache@9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`. Author derivation without an independent review. This note records a quantitative consequence and two scoped failure routes; it does not claim a macroscopic non-Gaussian lower bound.

## 1. Adopted actual experiment

Let the original zero-field ferromagnetic pair Ising source be

\[
X=\sum_xw_x\sigma_x,\qquad w_x\ge0,\quad C=EX^2>0,
\qquad \delta=\frac{3C^2-EX^4}{2C^2}.
\]

Take independent original replicas and the actual overlap \(q_i=\sigma_i\tau_i\). For a finite observation set \(I\), use precisely the Gaussian experiment

\[
Y_i(t)=\sqrt t\,u_iq_i+Z_i,\qquad
M=D_u(G_I\circ G_I)D_u\preceq I,
\]

and put

\[
h_i=\frac{(EX\sigma_i)^2}{C},\qquad
A=\sum_i u_i^2h_i^2,
\quad m_t=E[X^2/C\mid Y(t)],\quad r_t=E[XX'/C\mid Y(t)].
\]

All expectations remain under the actual base state and actual output law. The symbol \(H^m_t\) below is the normalized posterior third-moment matrix in frozen GA11; it is not an ordinary Ising spin Hessian under a magnetic field.

Frozen `gaussian-allocation-observation.md` GA14, GA18--GA20 gives

\[
V(t):=\operatorname{Var}(m_t)
\le\int_0^t(t-s)E\|H^m_s\|_{\rm HS}^2\,ds,
\quad V(0)=V'(0)=0,
\quad E\|H^m_0\|_{\rm HS}^2\le4A,
\tag{OI1}
\]

\[
\delta\ge E r_t^2-V(t),\qquad
E r_t^2\ge\frac{tA}{1+t}.
\tag{OI2}
\]

The full source and finite/summable-source critical scopes are those of GA, not enlarged here.

## 2. A quantitative boundary-layer necessity

**Proposition.** If \(A>0\) and \(0<\delta\le A/4\), set \(t_*=4\delta/A\le1\). Then

\[
V(t_*)\ge\delta,
\qquad
\int_0^{t_*}(t_*-s)E\|H^m_s\|_{\rm HS}^2\,ds\ge\delta,
\tag{OI3}
\]

and consequently

\[
\mathop{\rm ess\,sup}_{0<s<t_*}E\|H^m_s\|_{\rm HS}^2
\ge\frac{A^2}{8\delta}.
\tag{OI4}
\]

**Proof.** Rearranging OI2 gives

\[
V(t)\ge\frac{tA}{1+t}-\delta.
\]

Because \(t_*\le1\), the right side at \(t_*\) is at least \(t_*A/2-\delta=\delta\). OI1 then proves the integral inequality. Its weight has mass \(t_*^2/2\), which yields OI4. No derivative or Taylor remainder is estimated at a varying volume.

There is a useful excess version. For every \(L>0\), if in addition \(\delta\le A/(16L)\), then

\[
\int_0^{t_*}(t_*-s)
E\big(\|H^m_s\|_{\rm HS}^2-LA\big)_+\,ds\ge\frac\delta2,
\tag{OI5}
\]

\[
\mathop{\rm ess\,sup}_{0<s<t_*}
E\big(\|H^m_s\|_{\rm HS}^2-LA\big)_+
\ge\frac{A^2}{16\delta}.
\tag{OI6}
\]

Indeed, subtracting the constant ceiling \(LA\) from the integrand costs at most
\(LA t_*^2/2=8L\delta^2/A\le\delta/2\). The same weighted-average argument proves OI6.

**Meaning.** Along any actual source/observation sequence with \(A\ge a_*>0\) and \(\delta\to0\), an averaged posterior Hessian boundary layer is forced at times at most \(4\delta/A\), with height at least \(A^2/(8\delta)\), even though its initial squared norm is at most \(4A\). This is a necessary response instability, not a contradiction: neither uniform source-sensitive second moments nor uniform integrability of that posterior matrix have yet been proved. It does not assign this instability to rare outputs alone; the displayed excess expectation can arise through large responses on different sets of outputs.

The statement is a short consequence of the paid physical interface. The companion [retained-response-13.md](retained-response-13.md), ER29--ER31, also compares the actual Gaussian response with independent overlap revelation in both directions, up to a fixed time rescaling. In particular, OI3 forces an even reveal response of at least `delta` at probabilities `t_* u_i^2`; no independent product prior is substituted. It can guide which uniform estimate must be tested. It is not a substitute for proving such an estimate, and it does not count as a non-Gaussian floor.

## 3. Exact marked-current capacity candidate and the unpaid comparison

The useful graphical observable is already present in frozen Phase 1 and must retain that attribution. In a finite graph, write

\[
\mathsf w(n)=\prod_eJ_e^{n_e}/n_e!,\qquad
\mathcal Z_B=\sum_{\partial n=B}\mathsf w(n),\qquad
G_{ab}=\mathcal Z_{\{a\}\triangle\{b\}}/\mathcal Z_\varnothing.
\]

The frozen original marked sourced-plus-vacuum law is

\[
\mathcal Q_w(a,b,n,n_0)
=\frac{w_aw_b\,\mathsf w(n)\mathsf w(n_0)}
{C\mathcal Z_\varnothing^2},
\quad \partial n=\{a\}\triangle\{b\},\quad\partial n_0=\varnothing.
\tag{OI7}
\]

Let \(K\) be the component of the first mark \(a\) in the support of \(n+n_0\), including the marked vertex when labels repeat. Set \(H_i=1_{\{i\in K\}}\). Frozen `current-color-source.md` CC21 proves

\[
E_{\mathcal Q_w}H_i=h_i.
\tag{OI8}
\]

Equivalently this is the switching identity

\[
\mathcal Z_{ab}\mathcal Z_\varnothing
\mathbf P^{ab,\varnothing}(a\leftrightarrow i)
=\mathcal Z_{ai}\mathcal Z_{bi},
\]

summed with \(w_aw_b/(C\mathcal Z_\varnothing^2)\). The symmetric-difference convention covers all coincidences.

Take two independent \(\mathcal Q_w\) samples and let \(N_i=H_iH_i'\). Then

\[
EN_i=h_i^2,
\qquad EN_iN_j=Q_{ij}^2,
\quad Q_{ij}:=\mathcal Q_w(i,j\in K).
\tag{OI9}
\]

For every nonnegative finite weight \(v\) with nonzero numerator, Cauchy--Schwarz gives the exact capacity lower bound

\[
\mathbf P(K\cap K'\cap I\ne\varnothing)
\ge
\frac{\big(\sum_i v_i h_i^2\big)^2}
{\sum_{ij}v_iv_jQ_{ij}^2}.
\tag{OI10}
\]

What is paid about the denominator is weaker than a source-sensitive pair-occupation estimate. By inclusion in the whole union and frozen CC22,

\[
Q_{ij}\le
\min\left\{h_i,h_j,
G_{ij}^2+\frac{G_{ij}}C\operatorname{Cov}(X^2,\sigma_i\sigma_j)
\right\}
\]

\[
\le\min\{h_i,h_j,G_{ij}^2+2G_{ij}\sqrt{h_i h_j}\}.
\tag{OI11}
\]

The last step is the ordinary repeated-label Lebowitz inequality, precisely as used in GA17. The extra \(G_{ij}^2\) is the baseline whole-union connectivity; deleting it would confuse marked-component occupation with connectivity in an arbitrary component.

A proposed stronger input would be

\[
Q_{ij}\le c\,G_{ij}\sqrt{h_i h_j}.
\tag{OI12, UNPROVED}
\]

If it held, substitution in OI10 and setting \(z_i=v_i h_i\) would yield

\[
\mathbf P(K\cap K'\cap I\ne\varnothing)
\ge\frac1{c^2}
\sup_{z\ge0}\frac{(h\cdot z)^2}{z^T(G_I\circ G_I)z}.
\tag{OI13, CONDITIONAL}
\]

Even OI13 is not the physical deficit. Two independent \(\mathcal Q_w\) samples contain two sourced currents and **two additional independent vacuum currents**. Their marked components can meet through those vacuum currents even if the two sourced currents fail to interact. The exact fourth-cumulant switching event involves the original two sourced currents. A lower comparison from the augmented intersection event to that original event has not been proved here and cannot be inferred from support inclusion. Support inclusion supplies the opposite event direction.

Thus this route has two distinct missing steps: OI12, and a quantitative original-deficit comparison for the augmented event. Neither should be borrowed from a direction-3 current-geometry estimate without checking its exact source law. OI7--OI8 and the source coloring below are existing work, not new coupling claims.

## 4. Why quantitative FKG cannot yet be substituted

The actual allocation is FKG; its forced densities satisfy \(f\uparrow\), \(g\downarrow\), \(g(q)=f(-q)\), \(Ef=Eg=1\), and \(Ef^2\le3-\delta\). Their physical deficit is

\[
\delta=-\operatorname{Cov}_\mu(f,g).
\]

For one revealed coordinate, conditional FKG proves \(\delta\ge h_i^2\). For many reveals the exact nonnegative martingale-product decomposition is already frozen in `query-bridge.md` (12)--(17), and the exact two-query correction is already (31)--(34). It would be double counting to present these as a new mechanism.

De--Nadimpalli--Servedio, *Quantitative Correlation Inequalities via Semigroup Interpolation*, arXiv:2012.12216v1, gives a useful nearby template. In its product-space setting the first-level cross-energy controls covariance through a function of order \(x/\log^2(1/x)\); Talagrand's sharper cube result has one logarithm. The paper's abstract, Table 1, Section 1.3 and the statement/proof framework around Definition 1 explicitly require an appropriate stationary symmetric noise family, monotone compatibility, and a spectral expansion with total absolute coefficient budget. The FKG applications are product measures.

Neither the Gaussian observation posterior kernel nor the random-reveal kernel in the actual overlap law has been shown to possess that stationary product spectrum. FKG of each posterior gives the sign of the physical deficit flow but does not provide the missing spectral coefficient budget.

A monotone triangular inverse-conditional (Rosenblatt) coding of a finite positive FKG law by independent uniforms is possible and can be chosen to intertwine global reflection. Applying a product-space inequality after that coding would involve the coding's first-level energy. No lower bound of that energy in terms of the physical allocation quantity \(A\) or its optimized capacity has been established. It is not legitimate to replace one by the other merely because both are called an influence.

This is a scope/failure record, not a disproof of a suitable dependent-measure quantitative FKG inequality. A source-specific inequality \(\delta\ge F(A)\), with \(F(a)>0\) for \(a>0\), remains sufficient and potentially useful, even if the stronger uniform \(t^2A\) even-response bound fails.

## Source ledger

- GA: [frozen Gaussian-overlap manuscript](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md), read in full.
- CC: [frozen marked-current/coloring manuscript](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md), read in full. CC12--CC13 identify the source coloring; CC21--CC22 are the occupation and whole-union connectivity inputs used here.
- QB: [frozen allocation reveal manuscript](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md), relevant source moment, reveal and two-query sections read.
- F: [frozen FK completion](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-fk-completion.md), Sections 1--3 read; not used to replace either current law by independent FK samples.
- DNS: [arXiv:2012.12216v1](https://arxiv.org/pdf/2012.12216), primary PDF directly inspected, especially pages 1--5 (PDF numbering 2--6). Product-space restriction retained; no unproved import into actual overlap law.


