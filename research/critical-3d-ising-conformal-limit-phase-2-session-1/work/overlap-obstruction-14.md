# A source-compatibility obstruction to a generic quantitative FKG closure

Date: 2026-10-28 (America/Los_Angeles). Fifteenth exploration batch for phase-2 session-1, following `main@05897c0494ea356df13b8359859bce37649d4ac5`. The unit `ENTRY.md` was reread in full. Author derivation, without independent review. No numerical search is used.

## 1. Result and exact scope

There is an explicit sequence of positive, globally flip-symmetric MTP2 laws on finite binary cubes, with uniformly bounded single-coordinate cavity means, and nonnegative densities \(f_k,g_k\) satisfying all of the following:

\[
f_k\uparrow,\qquad g_k(q)=f_k(-q)\downarrow,
\qquad E f_k=E g_k=1,
\]

\[
E f_k^r,\ E g_k^r\le(2r-1)!!,
\qquad E m_k^r\le r!,\qquad m_k=(f_k+g_k)/2,
\tag{QF1}
\]

for every integer \(r\ge1\), as well as the corresponding exponential-moment ceilings. Their covariance-weighted coordinate signal is bounded below after a valid allocation normalization, but their opposite-source covariance tends to zero:

\[
\|D_u K_kD_u\|_{\rm op}=1,
\qquad A_k:=\sum_i u_i^2\operatorname{Cov}(f_k,q_i)^2\ge a_*>0,
\]

\[
\delta_k:=-\operatorname{Cov}(f_k,g_k)\longrightarrow0.
\tag{QF2}
\]

Here \(K_k=\operatorname{Cov}(q)\). It even has an entrywise nonnegative positive-definite square root in the Schur sense: \(K_k=G_k\circ G_k\).

Consequently, a dimension-free conclusion \(\delta\ge F(A)>0\) cannot follow solely from MTP2/FKG, bounded cavity means, global symmetry, these likelihood moment ceilings, and the initial overlap covariance allocation bound.

**This is not a counterexample to the original Ising problem or to a source-specific inequality for it.** These densities are not proved to arise from a positive linear Ising source \(X\) through the required conditional square. In fact they explicitly violate two genuine original-source constraints: the spin/source Schur complement and the source four-point Lebowitz estimate. Sections 7--8 quantify those violations. A theorem retaining those constraints remains open.

The construction also gives an explicit failure of a naive influence transfer through monotone product coding: the coding first-level cross-energy can vanish while the physical coordinate-capacity analogue in QF2 remains positive.

## 2. Exact finite family

Fix constants

\[
0<\theta<1,\qquad0<\varepsilon\le1.
\]

If a prescribed uniform cavity ceiling \(\gamma^2>0\) is required, choose any fixed \(\theta<\gamma^2\). Rational \(\theta,\varepsilon\) may be used throughout.

For an integer \(k\ge3\), use \(k\) independent blocks, each with \(n=k\) observed bits. In block \(b\), sample

\[
T_b\in\{-1,0,+1\},\qquad
P(T_b=+1)=P(T_b=-1)=p=1/k,
\quad P(T_b=0)=1-2/k.
\tag{QF3}
\]

Conditional on all latent variables, the bits are independent, with

\[
P(q_{b,i}=s\mid T_b)=\frac{1+s\theta T_b}{2},
\qquad s\in\{-1,+1\},\quad1\le i\le k.
\tag{QF4}
\]

Let \(\mu_k\) be the marginal law of the \(k^2\) bits. It has positive mass at every configuration. Its global spin-flip symmetry is the symmetry \((T,q)\mapsto(-T,-q)\).

Write

\[
\pi_b^+(q_b)=P(T_b=+1\mid q_b),\qquad
\pi_b^-(q_b)=P(T_b=-1\mid q_b).
\]

Define the two exact marginal densities

\[
f_k=1-\varepsilon+\varepsilon\sum_{b=1}^k\pi_b^+,
\qquad
g_k=1-\varepsilon+\varepsilon\sum_{b=1}^k\pi_b^-.
\tag{QF5}
\]

They are at least \(1-\varepsilon\), and each has mean one. Their even and odd parts are

\[
m_k=1-\varepsilon+\frac\varepsilon2\sum_b(\pi_b^++\pi_b^-),
\qquad r_k=\frac\varepsilon2\sum_b(\pi_b^+-\pi_b^-).
\tag{QF6}
\]

No limiting construction is hidden in these definitions. Every probability and every density value is rational when \(\theta,\varepsilon\) are rational.

## 3. MTP2, monotonicity and cavity control

Condition on all bits except two distinct bits in one block. The remaining two bits have a mixture-of-iid law with conditional latent mean variable \(M=\theta T_b\). Set

\[
a=E(M\mid\text{other bits}),\qquad
b=E(M^2\mid\text{other bits}).
\]

Their four probabilities are

\[
P_{++}=(1+2a+b)/4,\quad P_{--}=(1-2a+b)/4,
\quad P_{+-}=P_{-+}=(1-b)/4.
\]

Therefore

\[
P_{++}P_{--}-P_{+-}P_{-+}
=\frac{b-a^2}{4}\ge0.
\tag{QF7}
\]

For bits in different blocks the analogous conditional determinant is zero. The elementary two-coordinate square inequalities QF7 are equivalent to log-supermodularity for a positive mass function on a binary cube: applying them successively gives the full lattice inequality. Hence \(\mu_k\) is MTP2. The same argument holds after any coordinate pinning.

For every coordinate,

\[
E(q_{b,i}\mid q_{-(b,i)})
=\theta E(T_b\mid q_{-(b,i)}),
\qquad
\big|E(q_{b,i}\mid q_{-(b,i)})\big|\le\theta.
\tag{QF8}
\]

Thus the conditional probabilities stay in the fixed interval
\([(1-\theta)/2,(1+\theta)/2]\), independently of \(k\).

When a bit changes from minus to plus, its likelihood ratio is increasing in \(T_b\): the ratios at \(T_b=-1,0,+1\) are respectively

\[
\frac{1-\theta}{1+\theta},\quad1,\quad
\frac{1+\theta}{1-\theta}.
\]

It follows directly that \(\pi_b^+\) increases and \(\pi_b^-\) decreases in every observed bit. Hence \(f_k\) is increasing and \(g_k\) decreasing. Reflection interchanges \(\pi_b^+\) and \(\pi_b^-\), so \(g_k(q)=f_k(-q)\).

## 4. Exact signal and covariance normalization

Set \(h_i=\operatorname{Cov}(f_k,q_i)\), with a full coordinate index understood. The conditional-expectation identity in QF5 gives

\[
h_i=\varepsilon E[1_{\{T_b=+1\}}q_{b,i}]
=\frac{\varepsilon\theta}{k}.
\tag{QF9}
\]

Also \(\operatorname{Cov}(1-g_k,q_i)=h_i\). The coordinate covariance matrix is block diagonal. Within a block,

\[
K_{ii}=1,\qquad K_{ij}=2\theta^2/k\quad(i\ne j).
\tag{QF10}
\]

Its largest eigenvalue is

\[
\lambda_k=1+\frac{2\theta^2(k-1)}k
<1+2\theta^2.
\tag{QF11}
\]

Choose all strengths \(u_i=\lambda_k^{-1/2}\le1\). Then

\[
\|D_uK_kD_u\|_{\rm op}=1,
\qquad
\boxed{
A_k=\frac{\varepsilon^2\theta^2}{\lambda_k}
\ge\frac{\varepsilon^2\theta^2}{1+2\theta^2}>0.
}
\tag{QF12}
\]

For comparison with a Schur-square kernel, define a block-diagonal matrix \(G_k\) with diagonal one and within-block off-diagonal entries

\[
\rho_k=\theta\sqrt{2/k}.
\tag{QF13}
\]

Its eigenvalues are \(1-\rho_k>0\) and \(1+(k-1)\rho_k>0\), so \(G_k\) is a positive-definite nonnegative correlation matrix. It satisfies \(G_k\circ G_k=K_k\). This matrix identity is not a construction of the required original Ising law or its source.

## 5. Vanishing opposite-source covariance

Independence of blocks gives

\[
\delta_k=-\operatorname{Cov}(f_k,g_k)
=\varepsilon^2 k\left[p^2-E(\pi_b^+\pi_b^-)\right].
\tag{QF14}
\]

MTP2 and the opposite monotonicities imply \(E\pi_b^+\pi_b^-\le p^2\). Since that product is nonnegative,

\[
\boxed{0\le\delta_k\le\varepsilon^2/k\longrightarrow0.}
\tag{QF15}
\]

The rate can also be read directly, without using a qualitative strictness theorem. Relative to the uniform bit law in one block, write

\[
L_\pm(q)=\prod_{i=1}^k(1\pm\theta q_i),\qquad
D(q)=1-2p+pL_+(q)+pL_-(q).
\]

Then \(\pi_b^\pm=pL_\pm/D\), \(L_+L_-=(1-\theta^2)^k\), and

\[
E_{\mu_k}\pi_b^+\pi_b^-
=p^2(1-\theta^2)^k E_{\rm unif}\frac1D
\le\frac{p^2(1-\theta^2)^k}{1-2p}.
\tag{QF16}
\]

Consequently

\[
\frac{\varepsilon^2}k
\left[1-\frac{(1-\theta^2)^k}{1-2/k}\right]
\le\delta_k\le\frac{\varepsilon^2}k,
\tag{QF17}
\]

where the left bound may simply be replaced by zero if its bracket is negative. In particular \(\delta_k\sim\varepsilon^2/k\).

The algebraic physical-looking identity

\[
\delta_k=E r_k^2-\operatorname{Var}(m_k)
\]

holds because \(f_k=m_k+r_k\), \(g_k=m_k-r_k\), and \(E m_k=1\). This identity alone therefore does not certify an original Ising source.

## 6. The full likelihood-moment ceiling is retained

Let \(B_+=\sum_b1_{\{T_b=+1\}}\), \(B_-=\sum_b1_{\{T_b=-1\}}\), and \(B_0=B_++B_-\). Then

\[
B_+\sim\operatorname{Bin}(k,1/k),\qquad
B_0\sim\operatorname{Bin}(k,2/k),
\]

\[
f_k=E[1-\varepsilon+\varepsilon B_+\mid q],
\quad
g_k=E[1-\varepsilon+\varepsilon B_-\mid q],
\]

\[
m_k=E[1-\varepsilon+(\varepsilon/2)B_0\mid q].
\tag{QF18}
\]

Conditional Jensen reduces the moment estimates to these nonnegative random variables. The factorial moments of \(\operatorname{Bin}(k,a/k)\) are bounded by those of \(\operatorname{Poi}(a)\); expansion in falling factorials has nonnegative Stirling coefficients. Hence all nonnegative integer moments are dominated by the corresponding Poisson moments. Since \(1-\varepsilon\ge0\), the same domination holds after the displayed shifts and rescalings.

For \(P\sim\operatorname{Poi}(1)\), the logarithm of the moment generating function of \(1-\varepsilon+\varepsilon P\) is

\[
z+\sum_{r\ge2}\frac{\varepsilon^r z^r}{r!}.
\]

The corresponding logarithm for \(\chi_1^2\) is

\[
-\tfrac12\log(1-2z)
=z+\sum_{r\ge2}\frac{2^{r-1}z^r}{r}.
\]

Every coefficient in the first series is at most the corresponding nonnegative coefficient in the second. Exponentiation preserves coefficientwise order for nonnegative series. It follows that

\[
E f_k^r,E g_k^r\le(2r-1)!!,
\qquad
E e^{z f_k},E e^{z g_k}\le(1-2z)^{-1/2}
\quad(0\le z<1/2).
\tag{QF19}
\]

Similarly, for \(P_2\sim\operatorname{Poi}(2)\), the logarithmic series of \(1-\varepsilon+(\varepsilon/2)P_2\) is

\[
z+\sum_{r\ge2}\frac{\varepsilon^r z^r}{2^{r-1}r!},
\]

which is coefficientwise bounded by \(-\log(1-z)\). Thus

\[
E m_k^r\le r!,\qquad E e^{z m_k}\le(1-z)^{-1}
\quad(0\le z<1).
\tag{QF20}
\]

Even the deficit-sensitive second-moment bounds survive. The raw odd variable is \(\varepsilon(B_+-B_-)/2\), whose second moment is \(\varepsilon^2/2\). Conditional Jensen gives \(E r_k^2\le\varepsilon^2/2\). Reflection makes \(E[(m_k-1)r_k]=0\), so

\[
E m_k^2=1+E r_k^2-\delta_k\le2-\delta_k,
\]

\[
E f_k^2=1+2E r_k^2-\delta_k\le3-\delta_k.
\tag{QF21}
\]

The same holds for \(g_k\). Thus strengthening a generic FKG argument merely by the known source likelihood tails will not exclude this family.

## 7. The original linear-source Schur constraint fails

In the actual Ising source problem one has \(h_i=g_i^2/C\), where \(g_i=EX\sigma_i\ge0\). The joint covariance of \(X\) and the observed original spins gives

\[
vv^T\preceq G_I,\qquad v_i=\sqrt{h_i}.
\tag{QF22, ACTUAL SOURCE INPUT}
\]

Our Schur-square matrix QF13 and influence vector QF9 do not satisfy this necessary condition. Since \(v\) is constant and \(G_k\) has constant row sum within every block,

\[
\boxed{
v^TG_k^{-1}v
=\frac{\varepsilon\theta k}
{1+(k-1)\theta\sqrt{2/k}}
\sim\varepsilon\sqrt{k/2}\longrightarrow\infty.
}
\tag{QF23}
\]

For a positive-definite matrix, QF22 is equivalent to \(v^TG_I^{-1}v\le1\). Thus the failure is explicit. Equivalently, actual source WO38 would give

\[
A_k\le\max_i h_i\,\|G_k\|_{\rm op}
=\frac{\varepsilon\theta}{k}
\left[1+(k-1)\theta\sqrt{2/k}\right]=O(k^{-1/2}),
\]

contradicting the true generic value QF12. This contradiction identifies precisely why the constructed densities cannot be silently relabeled as the original positive linear source.

## 8. The source four-point response constraint also fails

For distinct coordinates in the same block, direct conditional expectation yields

\[
H_{ij}^{(0)}:=\operatorname{Cov}(m_k,q_iq_j)
=\frac{\varepsilon\theta^2}{k}\left(1-\frac2k\right).
\tag{QF24}
\]

Indeed only that block contributes in QF6, and
\(E[1_{\{|T_b|=1\}}q_iq_j]=2\theta^2/k\), whereas the product of the two means is \(4\theta^2/k^2\).

For the true Ising conditional-square source, GA17 requires

\[
0\le H_{ij}^{(0)}\le2G_{ij}\sqrt{h_i h_j}.
\tag{QF25, ACTUAL SOURCE INPUT}
\]

In the present family the ratio of QF24 to the proposed right side is

\[
\frac{1-2/k}{2\sqrt{2/k}}\longrightarrow\infty.
\tag{QF26}
\]

To keep all displayed parameters rational, choose \(k=2\ell^2\), \(\ell\ge3\). Then \(G_{ij}=\theta/\ell\) and the ratio is exactly \((\ell^2-1)/(2\ell)>1\).

The weighted initial Hessian violation is also explicit. With the same allocation strengths as QF12,

\[
\|D_uH^{(0)}D_u\|_{\rm HS}^2
=\frac{\varepsilon^2\theta^4(k-1)(1-2/k)^2}{\lambda_k^2},
\]

\[
\frac{\|D_uH^{(0)}D_u\|_{\rm HS}^2}{A_k}
=\frac{\theta^2(k-1)(1-2/k)^2}{\lambda_k}
\longrightarrow\infty.
\tag{QF27}
\]

Therefore this counterexample does not satisfy the paid actual bound GA18. It does not exclude a theorem that combines MTP2 with the genuine Schur and Lebowitz source structure; it explains why those extra structures cannot be discarded when pursuing a quantitative-FKG replacement for the posterior-Hessian route.

## 9. An explicit loss through monotone product coding

The latent construction itself is a monotone product coding. Generate each \(T_b\) from an independent uniform variable, with rare upper and lower intervals of length \(1/k\); generate every observed bit using an independent uniform threshold with success probability \((1+\theta T_b)/2\). Both maps are monotone and intertwine reflection of every uniform variable with global \(q\)-flip. The number of product coordinates is finite for every \(k\).

Let \(F=1-\varepsilon+\varepsilon B_+\) and \(G=1-\varepsilon+\varepsilon B_-\) on this product space. The first-level ANOVA cross-energy of \(F\) and \(1-G\) is exactly

\[
\mathcal E_1(F,1-G)=\varepsilon^2/k.
\tag{QF28}
\]

Only the latent uniforms contribute; within each such coordinate the upper and lower rare events are disjoint, giving covariance \(\varepsilon^2p^2\).

The observed densities \(f_k(q)\) and \(g_k(q)\) are exponentially close to these raw functions in \(L^2\). To see this, classify \(T_b=+1\) by whether the empirical bit average exceeds \(\theta/2\). Conditional independence and the bounded-variable exponential inequality bound the classification error by \(2e^{-c_\theta k}\), with a fixed positive \(c_\theta\). The posterior mean is the optimal squared-error predictor, so

\[
E\left(1_{\{T_b=+1\}}-\pi_b^+(q_b)\right)^2
\le2e^{-c_\theta k}.
\]

Different block residuals are independent and centered. Thus

\[
\|F-f_k(q)\|_2,
\ \|G-g_k(q)\|_2
\le\varepsilon\sqrt{2k}\,e^{-c_\theta k/2}.
\tag{QF29}
\]

Orthogonal projection onto the first-level ANOVA space is an \(L^2\) contraction. The centered \(L^2\) norms of \(F,G,f_k,g_k\) are at most \(\varepsilon\). Therefore

\[
\left|\mathcal E_1(f_k(q),1-g_k(q))-\frac{\varepsilon^2}k\right|
\le2\varepsilon^2\sqrt{2k}\,e^{-c_\theta k/2}.
\tag{QF30}
\]

The coding cross-energy consequently tends to zero while the original coordinate-covariance quantity \(A_k\) stays above the fixed constant in QF12. This is a concrete reason that monotone coding alone does not justify replacing its product-space influence by the desired dependent-law allocation signal.

The standard product-space quantitative correlation inequality is not contradicted: it sees the vanishing energy QF30. The failed step would be a lower transfer from that energy to QF12 without additional source structure.

## 10. Consequence for the actual research route

The new result closes an overbroad sufficient-condition attempt. A proof that uses only posterior FKG, finite energy, likelihood moment bounds and an overlap covariance spectral normalization cannot yield a positive function of \(A\). This remains false even when the observable densities are uniformly bounded below, the Schur-square comparison matrix is positive definite, and all parameters are exact rational finite quantities.

The actual route must retain more of the original Ising conditional-square source. Two precise retained inputs are QF22 and QF25; the counterexample shows that neither follows from the generic package. Whether those additional inputs, or a stronger source identity preserved by a monotone semigroup, suffice for \(\delta\ge F(A)\) is not resolved here. No modification of the original lattice model, source definition, or task quantifier is proposed.

## Source ledger

- The original-source Schur condition is the joint covariance argument in session-1 WO33--WO38, [retained-response-12.md](retained-response-12.md).
- The genuine conditional-square response bound is GA16--GA18 in [the frozen Gaussian-overlap manuscript](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md), already read in full.
- The source likelihood ceilings being matched are QB7--QB10 and CC14--CC16 in the frozen [query-bridge.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md) and [current-color-source.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md), read during the preceding batch.
- De--Nadimpalli--Servedio, [arXiv:2012.12216v1](https://arxiv.org/pdf/2012.12216), is the primary product-space quantitative-FKG template. Its product-space hypotheses remain intact. No external quantitative correlation theorem is used to prove QF3--QF30; the construction and estimates above are elementary finite probability and conditional expectation.
