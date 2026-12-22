# Original-source label information and an exact finite Gaussian obstruction

Sixteenth exploration batch for phase-2-session-1. Date: 2026-10-29 (UTC). Baseline: TheorySwampland/ising-model-cache at `53cf77c3a579a643986171e287003d2462717fa8`; own preceding batch: `ace26b913dc6fd493e4cab078ed273825172ff6d`. Author derivation without an independent review or a claim of literature priority. The root AGENTS.md and unit ENTRY.md were read in full. This note retains the original pair-Ising source, its conditional-square densities, the source Schur constraint, and GA17. It makes no independent-bit replacement and assumes no uniform positive-time Hessian estimate.

The new result is an all-time lower bound for information about the original source label, obtained under the correctly weighted source output law. It is accompanied by an exact six-spin counterexample to identifying that information with a quantity bounded by the physical fourth deficit with constant one. The counterexample also works at an explicitly specified, finite, admissible Gaussian observation time. A possible comparison with a larger universal constant remains unproved. A final section records the stronger inherited marked-pair source constraint and explains its relation to the signal geometry.

## 1. Actual source and the relevant change of measure

Let the original model be a finite free, zero-field ferromagnetic pair-Ising model. Let

\[
X=\sum_xw_x\sigma_x,\qquad w_x\geq0,\qquad
C=EX^2>0,\qquad
g_i=EX\sigma_i,\qquad h_i=g_i^2/C.
\tag{SI1}
\]

For two independent original replicas, put \(q_i=\sigma_i\tau_i\), and retain precisely the original source densities

\[
f=\frac{E[(X+X')^2\mid q]}{2C},\qquad
g=\frac{E[(X-X')^2\mid q]}{2C},\qquad
m=\frac{f+g}{2},\qquad r=\frac{f-g}{2}.
\tag{SI2}
\]

The density \(g\) in SI2 is distinct from the vector \(g_i\) in SI1. Write \(\mu\) for the base allocation law. The inherited identities are

\[
Ef=Eg=Em=1,\quad Er=0,\quad
m=E[X^2/C\mid q],\quad r=E[XX'/C\mid q],
\]

\[
\delta=\frac{3C^2-EX^4}{2C^2}
=Er^2-\operatorname{Var}m=1-Efg.
\tag{SI3}
\]

The matrix \(G_{ij}=E\sigma_i\sigma_j\), its Schur square \(K=G\circ G\), and the source vector \(v_i=g_i/\sqrt C\) obey

\[
vv^{\mathsf T}\preceq G,\qquad
hh^{\mathsf T}\preceq K.
\tag{SI4}
\]

These follow from the joint covariance matrices of \((X/\sqrt C,\sigma_I)\) and \((XX'/C,q_I)\), respectively. Thus SI4 is actual source compatibility, not an assumption on generic monotone functions.

For a finite observed set \(I\), use the actual Gaussian channel

\[
Y_t=\sqrt t\,Z+N,\qquad Z=D_uq_I,\qquad
M=D_uKD_u\preceq I,\qquad
d=D_uh,\qquad A=\|d\|^2.
\tag{SI5}
\]

Here \(N\) is an independent standard Gaussian vector and \(u_i\geq0\). SI4 gives \(dd^{\mathsf T}\preceq M\preceq I\), so \(0\leq A\leq1\). Conditional expectations under the base output law \(\nu_t\) are denoted \(f_t,g_t,m_t,r_t\).

To interpret the information quantity, use the original two source hypotheses with equal prior:

\[
P(L=+1,dq)=\tfrac12f(q)\mu(dq),\qquad
P(L=-1,dq)=\tfrac12g(q)\mu(dq).
\tag{SI6}
\]

Its allocation marginal is \(m\mu\), and its output marginal is \(m_t\nu_t\). The channel conditional on \(q\) is unchanged. Bayes' rule gives

\[
E[L\mid Y_t]=\frac{r_t}{m_t}.
\]

Consequently the squared posterior source-label mean is exactly

\[
\boxed{\quad
\mathcal I_t
:=E_{\nu_t}\frac{r_t^2}{m_t}
=E_{m_t\nu_t}\left(E[L\mid Y_t]\right)^2.
\quad}
\tag{SI7}
\]

At a fixed nonzero finite or summable source, the inherited original-source representation gives \(m\geq\sum_xw_x^2/C>0\), hence \(m_t>0\). Also \(|r_t|\leq m_t\), so \(0\leq\mathcal I_t\leq1\). The quantity in SI7 is one half of triangular discrimination between the two output densities \(f_t\) and \(g_t\); its displayed normalization, rather than its name, is what is used below.

## 2. A nonperturbative source-label testing theorem

Set

\[
(H_0)_{ij}
=u_i u_j\operatorname{Cov}_{\mu}(m,q_iq_j).
\tag{SI8}
\]

The original-source identities GA16–GA18 give

\[
0\leq (H_0)_{ij}
\leq 2u_i u_jG_{ij}\sqrt{h_i h_j},
\qquad
\|H_0\|_{\mathrm{HS}}^2\leq4A.
\tag{SI9}
\]

The diagonal entries are zero. The matrix \(H_0\) need not be positive semidefinite; the source covariance \(M+H_0\) is.

### Theorem SI-A

For every actual source and admissible finite Gaussian experiment in SI1–SI5, and every \(t>0\),

\[
\boxed{\quad
\mathcal I_t
\geq
t\,d^{\mathsf T}[I+t(M+H_0)]^{-1}d
\geq
\frac{tA}{1+t(1+2\sqrt A)}
\geq\frac{tA}{1+3t}.
\quad}
\tag{SI10}
\]

There is no positive-time posterior susceptibility hypothesis in this statement.

**Proof.** Global allocation flip makes \(m\) even. Under the mixture \(m\mu\), therefore,

\[
E_mZ=0,\qquad
\operatorname{Cov}_m(Z)=E[mZZ^{\mathsf T}]=M+H_0.
\tag{SI11}
\]

This is precisely the initial source covariance in GA29. Since the independent Gaussian noise is not changed by the source tilt,

\[
E_mY_t=0,\qquad
\operatorname{Cov}_m(Y_t)=I+t(M+H_0).
\]

The source label has zero mean, and its joint first moment with the observation is

\[
E[L Y_t]
=\sqrt t\,E_\mu[rZ]
=\sqrt t\,d.
\tag{SI12}
\]

Orthogonal projection of \(L\) onto the linear span of \(Y_t\), in the actual mixture probability space SI6, gives the first inequality in SI10. Equivalently, weighted Cauchy–Schwarz applied to an arbitrary linear test \(a^{\mathsf T}Y_t\) gives

\[
\mathcal I_t
\geq
\frac{t(a^{\mathsf T}d)^2}
{a^{\mathsf T}[I+t(M+H_0)]a},
\]

and optimizing \(a\) proves the inverse-covariance formula.

For completeness, the last estimate in SI9 follows directly from its entrywise source bound:

\[
\begin{aligned}
\|H_0\|_{\mathrm{HS}}^2
&\leq4\sum_{ij}u_i^2u_j^2G_{ij}^2h_i h_j\\
&=4d^{\mathsf T}Md\leq4A.
\end{aligned}
\]

Thus \(M+H_0\preceq(1+2\sqrt A)I\). Inverting the positive matrix \(I+t(M+H_0)\) proves the second inequality in SI10; \(A\leq1\) proves the third. All expectations used in this proof have their actual base or source-mixture weights displayed. \(\square\)

### Full-allocation consequence and the remaining comparison

Let

\[
\mathcal I_{\mathrm{full}}=E_\mu(r^2/m).
\tag{SI13}
\]

Conditional expectation in the source experiment gives \(\mathcal I_t\leq\mathcal I_{\mathrm{full}}\). Sending \(t\) to infinity in the lower bound, for any fixed admissible allocation, yields

\[
\mathcal I_{\mathrm{full}}\geq
\frac{A}{1+2\sqrt A}\geq A/3.
\tag{SI14}
\]

In particular, with the exact optimal signal \(\mathcal A_I\) from SG3,

\[
\boxed{\quad
\mathcal I_{\mathrm{full}}\geq
\frac{\mathcal A_I}{1+2\sqrt{\mathcal A_I}}.
\quad}
\tag{SI15}
\]

For a finite graph with every coordinate observed at positive strength, the information itself converges to SI13 as \(t\to\infty\): the finite latent allocation can be decoded with error tending to zero, or one may use the increasing Brownian observation filtration and martingale convergence. Equality of that limit is not needed for SI14.

This isolates a different possible closure from the averaged Hessian estimate. A new, original-source theorem of the form

\[
\mathcal I_{\mathrm{full}}\leq\Psi(\delta),
\qquad \Psi(s)\longrightarrow0\quad(s\downarrow0)
\tag{SI16}
\]

would turn a signal floor into a physical deficit floor. For example, a universal linear comparison \(\mathcal I_{\mathrm{full}}\leq c\delta\) would imply

\[
\delta\geq
\frac{\mathcal A_I}{c(1+2\sqrt{\mathcal A_I})}
\geq\frac{\mathcal A_I}{3c}.
\tag{SI17}
\]

Neither SI16 nor any finite universal constant \(c\) is proved here. Existing source entropy and moment ceilings do not supply this comparison. The next section shows that \(c=1\) is actually false for the full information and for unrestricted Gaussian observation times.

## 3. Exact original pair-Ising obstruction to constant one

Fix \(0<\rho<1\). A single ferromagnetic pair with coupling \(J=\operatorname{atanh}\rho\) has correlation \(E\sigma_1\sigma_2=\rho\). Its positive source is

\[
W=\sigma_1+\sigma_2,\qquad C_b=EW^2=2(1+\rho).
\tag{SI18}
\]

Write \(q_1,q_2\) for its two-replica overlaps. Direct summation of the two original spin laws gives

\[
P(q_1,q_2)=\frac{1+\rho^2q_1q_2}{4}.
\]

Conditional on \(q\), the first-replica pair has coupling \(J(1+q_1q_2)\). In particular,

\[
E[\sigma_1\sigma_2\mid q]
=\frac{2\rho}{1+\rho^2}\,1_{\{q_1q_2=1\}}.
\]

Define

\[
p=\frac{1+\rho^2}{2},\qquad
a=\frac{1+\rho}{1+\rho^2},\qquad
b=\frac1{1+\rho}.
\tag{SI19}
\]

The original conditional-square source densities therefore have the following exact table.

| Allocation | Probability | \(m_b\) | \(r_b\) |
| --- | ---: | ---: | ---: |
| \((+1,+1)\) | \((1+\rho^2)/4\) | \(a\) | \(a\) |
| \((-1,-1)\) | \((1+\rho^2)/4\) | \(a\) | \(-a\) |
| \((+1,-1)\) | \((1-\rho^2)/4\) | \(b\) | \(0\) |
| \((-1,+1)\) | \((1-\rho^2)/4\) | \(b\) | \(0\) |

Indeed \(m_b=E[W^2\mid q]/C_b\), while
\(WW'=(q_1+q_2)(1+\sigma_1\sigma_2)\). Thus every entry is computed from the original positive source.

The table and \(EW^4=8(1+\rho)\) give

\[
R:=Er_b^2=\frac{(1+\rho)^2}{2(1+\rho^2)},\qquad
\delta_b=\frac{1+3\rho}{2(1+\rho)},
\]

\[
V:=\operatorname{Var}m_b
=\frac{\rho^2(1-\rho)}{(1+\rho)(1+\rho^2)}>0,\qquad
R=\delta_b+V.
\tag{SI20}
\]

Now take \(n\) independent copies of this actual pair-Ising model and the global equal positive source \(X_n=\sum_{j=1}^nW_j\). Its variance is \(C_n=nC_b\). Conditional on all the overlaps, different pairs are independent and each conditional \(W_j\) and \(W_j'\) has mean zero. Hence all cross-pair terms in \(X_n^2\) and \(X_nX_n'\) vanish after conditioning. The original source densities are exactly

\[
m_n=\frac1n\sum_{j=1}^n m_{b,j},\qquad
r_n=\frac1n\sum_{j=1}^n r_{b,j},\qquad
\delta_n=\frac{\delta_b}{n}.
\tag{SI21}
\]

The last equality also follows immediately from additivity of the fourth cumulant of independent original blocks.

Let \(K_n\) be the number of pairs with aligned overlap. Then \(K_n\sim\operatorname{Binomial}(n,p)\). Given these alignment indicators, the nonzero \(r_{b,j}\) have independent symmetric signs. Consequently,

\[
m_n=b+(a-b)K_n/n,\qquad
E[r_n^2\mid K_n]=a^2K_n/n^2,
\]

\[
\boxed{\quad
n\mathcal I_{\mathrm{full},n}
=a^2 E\left[\frac{K_n}{nb+(a-b)K_n}\right].
\quad}
\tag{SI22}
\]

All denominators are at least \(nb>0\).

### An explicit six-spin strict inequality

Take \(n=3\) and \(\rho=1/2\). Then \(p=5/8\), \(a=6/5\), \(b=2/3\), and SI22 is the exact finite sum

\[
\begin{aligned}
3\mathcal I_{\mathrm{full},3}
=\frac{36}{25}\left[
\frac{135}{512}\frac{15}{38}
+\frac{225}{512}\frac{15}{23}
+\frac{125}{512}\frac56
\right]
=\frac{2991}{3496}.
\end{aligned}
\]

Therefore

\[
\boxed{\quad
\mathcal I_{\mathrm{full},3}=\frac{997}{3496}
>\frac5{18}=\delta_3,\qquad
\frac{\mathcal I_{\mathrm{full},3}}{\delta_3}
=\frac{8973}{8740}>1.
\quad}
\tag{SI23}
\]

This is a single exact analytic construction, not a parameter or graph scan.

### An explicitly finite admissible Gaussian time

The constant-one comparison fails before full reveal as well. For the same three-pair source, let all six observation strengths satisfy \(u_i^2=4/5\).

More generally, for \(n\) identical pairs, choose \(u_i^2=(1+\rho^2)^{-1}\). The covariance \(K\) is block diagonal with pair blocks

\[
\begin{pmatrix}1&\rho^2\\ \rho^2&1\end{pmatrix},
\]

so \(M\preceq I\), with eigenvalue one on each constant pair vector. Every coordinate has

\[
h_i=\frac{1+\rho}{2n},\qquad A_n=\frac{R}{n}.
\tag{SI24}
\]

The diagonal and cross-pair entries of \(H_0\) vanish. Within a pair,

\[
\operatorname{Cov}(m_n,q_1q_2)
=\frac{\rho-\rho^2}{n},
\]

because \(E[m_bq_1q_2]=\rho\). Thus the source vector \(d\), which is constant on each pair, is an eigenvector of \(M+H_0\) with eigenvalue

\[
1+\eta_n,\qquad
\eta_n=\frac{\rho-\rho^2}{n(1+\rho^2)}.
\]

The first, exact inverse-covariance lower bound in SI10 becomes

\[
\mathcal I_t\geq
\frac{tR/n}{1+t(1+\eta_n)}.
\tag{SI25}
\]

For \(n=3,\rho=1/2\), this is

\[
\mathcal I_t\geq
\frac{3t/10}{1+16t/15}.
\]

At the finite time \(t=100\),

\[
\boxed{\quad
\mathcal I_{100}\geq\frac{90}{323}
>\frac5{18}=\delta_3.
\quad}
\tag{SI26}
\]

The strict difference between the displayed lower bound and \(\delta_3\) is \(5/5814\). Thus SI26 uses the actual source, actual output law, admissible covariance budget, and a finite Gaussian time. It does not contradict the physical comparison \(\delta_t\leq\delta\), because \(\mathcal I_t\) is a different functional from \(\delta_t=Er_t^2-\operatorname{Var}m_t\).

### Necessary size of any universal constant

Since \(K_n/n\to p\) in \(L^2\), SI22 and the positive lower denominator imply

\[
n\mathcal I_{\mathrm{full},n}\longrightarrow
a^2\frac{p}{b+(a-b)p}=a^2p=R.
\]

Here \(b+(a-b)p=Em_b=1\). The integrand as a function of \(K_n/n\) is bounded and continuous, which justifies this limit directly. Consequently

\[
\frac{\mathcal I_{\mathrm{full},n}}{\delta_n}
\longrightarrow
\frac{(1+\rho)^3}{(1+\rho^2)(1+3\rho)}.
\tag{SI27}
\]

At \(\rho=1/2\), the limit is \(27/25\). Thus any comparison
\(\mathcal I_{\mathrm{full}}\leq c\delta\), uniform over finite zero-field pair-Ising ferromagnets and positive sources, must have

\[
\boxed{c\geq27/25.}
\tag{SI28}
\]

The same necessary bound applies to a comparison uniform over all finite Gaussian times, by approaching full reveal for each fixed \(n\). The construction does not rule out constant one restricted to a separately specified small-time interval; nor does it rule out a universal \(c>1\), a nonlinear modulus SI16, or a stronger statement specific to the prescribed critical cubic model.

These finite-graph examples already satisfy all genuine original-source moment and Schur identities. They are not counterexamples to the original three-dimensional critical-lattice task.

## 4. The stronger inherited marked-pair constraint

The frozen manuscript [fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), read in full, proves in equations (1.2), (6.1), and (6.2) the following facts. This section states their consequences with explicit attribution; it does not claim a new fourth-cumulant correlation theorem.

For fixed marks \(a,b\), the matrix \(D^{ab}_{ij}=-\kappa_4(\sigma_i,\sigma_j,\sigma_a,\sigma_b)\) is positive semidefinite. For \(0<G_{ab}<1\), projection onto its two marked coordinates gives, for any signed linear source \(Z\) and \(s_i=\operatorname{Cov}(Z,\sigma_i)\),

\[
-\kappa_4(Z,Z,\sigma_a,\sigma_b)
\geq\frac{2G_{ab}}{1-G_{ab}^2}
(s_a^2+s_b^2-2G_{ab}s_as_b)
\geq G_{ab}(s_a^2+s_b^2).
\tag{SI29}
\]

For repeated marks the last inequality is equality; for disconnected marks both sides vanish. Summing with the nonnegative coefficients \(w_aw_b\) gives the inherited source matrix bound

\[
T(X)_{ij}:=-\kappa_4(X,X,\sigma_i,\sigma_j),
\qquad
\boxed{\quad T(X)\succeq2G D_{wg}G.\quad}
\tag{SI30}
\]

The additional elementary covariance identity

\[
\operatorname{Cov}(X\sigma_i,X\sigma_j)
=CG_{ij}+g_ig_j-T(X)_{ij}
\]

therefore gives the two-sided source constraint

\[
\boxed{\quad
2G D_{wg}G\preceq T(X)\preceq CG+gg^{\mathsf T}.
\quad}
\tag{SI31}
\]

The lower bound in SI31 is stronger than positive semidefiniteness of \(T(X)\) alone. Dropping it when making a source-compatible relaxation loses a paid original-model restriction.

Contracting SI30 with the original source \(w\) yields

\[
\delta\geq\sum_i\frac{w_i g_i^3}{C^2}.
\tag{SI32}
\]

On the positive support of \(w\), let

\[
\pi_i=w_i g_i/C,\qquad h_i=g_i^2/C,\qquad
T_w=D_{\sqrt{w/g}}G D_{\sqrt{w/g}}.
\]

Then \(\sum_i\pi_i=1\), \(\operatorname{tr}(T_w)=\sum_i\pi_i/h_i\), and weighted Cauchy–Schwarz gives

\[
\boxed{\quad
\delta\geq\sum_i\pi_i h_i
\geq\frac1{\operatorname{tr}(T_w)}.
\quad}
\tag{SI33}
\]

By contrast, the source-adapted optimal-signal criterion SG16 is
\(\mathcal A_{\operatorname{supp}w}\geq1/\operatorname{tr}(T_w^2)\). The eigenvalues of \(T_w\) lie in \([0,1]\) and include one. A bounded sum of their squares alone supplies no upper bound on their sum. Thus SI33 and SG16 retain distinct spectral requirements; they do not establish a deficit floor from an overlap-signal floor. No generic covariance relaxation is being substituted for the original source in this conclusion.

## 5. Provenance, scope, and exact unpaid step

**Provenance clarification, batch 17 (2026-10-29).** The source-label interpretation and its comparison with mutual information were already established in CC17–CC19 of the frozen [current-color-source.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md). CC denotes the odd density by \(d\) and the posterior sign mean by \(r=d/m\); this manuscript follows GA and denotes the odd density by \(r\). The label experiment is inherited. The new contributions of this SI note are the correctly weighted testing lower bound and the exact original-source constant-one obstruction. The formulas and counterexample are unchanged.

The complete frozen [Gaussian allocation manuscript](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md) supplies GA1–GA3, GA15–GA18, and the correctly weighted initial covariance in GA29. Its full needed arguments were read. The optimal signal and source-adapted trace-square criterion are SG3 and SG14–SG16 in the current unit's overlap-signal-13.md. The marked-pair input and its full projection proof are explicitly attributed in Section 4. The linear source-label test SI10 and the exact original-pair obstruction SI23–SI28 are the new deductions here. No additional public theorem is imported.

For the actual infinite-volume critical free state, SI10–SI17 apply to every fixed finite observation set and fixed finite or nonnegative summable source using the fixed-source restoration already paid in GA Section 7. They use finite-dimensional source moments and conditional expectations; no uniform thermodynamic or scaling limit is exchanged. The finite pair examples establish only the stated universal-comparison obstruction.

The general-graph source-label comparison SI16, or the earlier integrated actual-posterior even-response estimate, remains unpaid. The subsequent [forest theorem FT1–FT26](overlap-source-16.md) closes SI16 for free forests with uniformly bounded edge couplings; it does not extend that closure to the original cubic lattice. The signal floor is also still a separate original-model spatial question. This note proves neither a scale-independent physical fourth deficit nor any part of the final full-sequence conformal scaling-limit assertion.

