# Actual hardening: an extensive Fisher sector with a vanishing source cost

Date: 2026-10-28 (America/Los_Angeles), fifth exploration batch.
Research snapshot:
1f531937af2adc23b6327716f3c21a77b242da7f.
Status: author derivation using the stated complete hardening input;
not independently reviewed or formally verified.

## 1. The new result and its scope

The actual quartic sign law has a microscopic interaction sector that
cannot be removed by changing temperature, its retained marginal, or
its one-site conditional means. Its size can be measured sharply:
on a cubic window of \(N\) hidden sites the optimal conditional product
replacement has relative entropy of order \(N/g^2\). The complete
\(O(g^{-2})\) action remainder is included. At fixed sufficiently large
\(g\), the true and replacement conditional laws become mutually
distinguishable on growing windows.

Nevertheless, the product replacement using the **exact true
conditional one-site means** has conditional source error at most
\(C g^{-1}\|h_I\|_2^2\), uniformly in every retained record and every
real source. Its full smooth field can be coupled to the actual sign
field with error \(C c_a a^{-3/2}\) in a fixed weighted Sobolev dual.
Both bounds vanish at the requested trial scaling
\(c_a=c a^{3-\Delta}\), \(1/2<\Delta<1\), even at fixed large \(g\).
They do not construct a limiting field.

The lower bound applies to **every** conditional product decoder.
The source and field upper bounds apply to the specified decoder
with the actual means. Its retained prior is still the exact,
strong, correlated critical prior. The theorem is not a comparison
between two critical models or between two physical scales.

The infinitesimal statement is equally concrete. Every scalar
thermal compensation of the leading physical hardening score leaves
an extensive positive conditional Fisher norm. This includes the
finite-source variance calibrations in session 7, but neither their
criticality nor a derivative of the infinite critical temperature is
assumed. The result demonstrates why microscopic Fisher contraction
cannot be substituted for the observable norm in O1.

### Provenance

The complete sign action and its first-order pair coefficients are
the repository inputs LE3--LE4/LE23 of session 7,
[local-effective-action.md][LE], also restated as WE30--WE31 of
session 6, [weak-even-fk-comparison.md][WE]. The finite physical
calibration curves and their exact source corrections are HF24--HF32
of session 7, [critical-hardening-flow.md][HF].

The parity innovation expansion is this unit's existing PS17--PS18
in [physical-score-transport.md](physical-score-transport.md).
It is used without repeating its derivation. The new steps below are
the quantitative Fisher lower bound, a uniform finite nonlinear
entropy theorem for the complete physical family, its discrimination
test, and a sharpened source comparison for the exact mean-matched
product replacement. Conditional product replacements as a method
already appear in [local-information-flow.md](local-information-flow.md);
they are not claimed as a new mechanism.

## 2. The actual conditional family

Let \(G\) be a finite free subgraph of the cubic lattice and let
\(I,R\) be its two parities. The arguments also apply to a cubic
torus with even side length. Fix
\[
 0<b\le\beta\le B<\infty,\qquad \tau=g^{-1}.
 \tag{CR1}
\]
The constants below depend on this compact interval and one fixed
positive interaction exponent \(\kappa\), not on volume or the
retained record.

Write the **complete** zero-source physical quartic sign action as
\[
 H_{\beta,\tau}^{\rm s}
 =\beta E+\tau F_\beta+\mathcal R_{\beta,\tau}+\text{constant},
 \qquad
 \|\mathcal R_{\beta,\tau}\|_\kappa\le C_\kappa\tau^2,
 \tag{CR2}
\]
where
\[
 \begin{split}
 E&=\sum_{\{x,y\}\in E_G}\sigma_x\sigma_y,\\
 F_\beta
 &=-\frac{3\beta}{8}E
   +\frac{\beta^2}{8}\sum_x
       \sum_{\{y,z\}\subset N_G(x)}\sigma_y\sigma_z,\\
 \|\mathcal R\|_\kappa
 &=\sup_x\sum_{S\ni x}e^{\kappa|S|}
                                  \|\mathcal R_S\|_\infty .
 \end{split}
 \tag{CR3}
\]
Every allowed remainder term is retained. Pinning \(R\) does not
increase any incident norm sum.

For a retained record \(\eta\), the hidden conditional law \(K^\eta\)
therefore has positive log weight
\[
 \sum_{i\in I}h_i^\eta\sigma_i+
 \sum_{\{i,j\}\subset I}J_{ij}\sigma_i\sigma_j+
 \mathcal R^\eta(\sigma_I),
 \tag{CR4}
\]
with
\[
 h_i^\eta=\beta(1-3\tau/8)\sum_{y\sim i}\eta_y,\qquad
 J_{ij}=\tau\frac{\beta^2}{8}n_{ij}\ge0.
 \tag{CR5}
\]
Here \(n_{ij}\) is the number of common retained neighbors. In
particular \(n_{ij}\ge1\) for an axial pair at distance two whose
middle site lies in the graph. The same-parity pair row sum obeys
\[
 \sup_i\sum_jJ_{ij}
 \le \tau\frac{B^2D(D-1)}8,\qquad D=6.
 \tag{CR6}
\]

The complete interaction has a symmetric nonnegative single-site
influence majorant
\[
 C_{ij}=J_{ij}
       +2\sum_{S:\,i,j\in S}\|\mathcal R_S\|_\infty,\quad i\ne j,
 \qquad C_{ii}=0 .
 \tag{CR7}
\]
Indeed a flip at \(j\) changes the conditional field at \(i\) by
at most twice the displayed pair term plus the corresponding
remainder oscillation. The map \(u\mapsto(1+\tanh u)/2\) has
derivative at most \(1/2\). The deliberately conservative factor
two in CR7 pays the full remainder oscillation.

Since \(\sup_{n\ge1}ne^{-\kappa n}<\infty\), CR2 and CR6 give
\[
 q:=\sup_i\sum_j C_{ij}\le C_1\tau+C_2\tau^2\le\frac12
 \tag{CR8}
\]
once \(\tau\le\tau_0\). Symmetry gives the same column bound.
The majorant works at **all real magnetic fields**, under arbitrary
further hidden pins, and for every \(\eta\). Set
\[
 D_C=(I-C)^{-1}.
 \tag{CR9}
\]
Its row and column sums are at most \((1-q)^{-1}\); the row and
column sums of \(D_C-I\) are at most \(q/(1-q)\).

For completeness, the comparison used here follows by updating one
site of two configurations with a maximal coupling. In a stationary
coupling their disagreement probabilities satisfy
\(p_i\le b_i+\sum_jC_{ij}p_j\), where \(b_i\) bounds the discrepancy
of the two one-site specifications at a common outside configuration.
Iteration gives \(p\le D_Cb\). A fixed opposite pin at \(y\) yields,
for \(i\ne y\), \(p_i\le(D_C)_{iy}\). Finite exhaustions give
uniqueness and these same bounds on the infinite hidden lattice.
No ferromagnetic property of the complete multispin law is needed.

The actual infinite-volume critical sign law can consequently be
disintegrated as
\[
 \mu_{\beta,\tau}^{\rm s}(d\eta,d\sigma_I)
       =\nu_{\beta,\tau}(d\eta)K^\eta(d\sigma_I).
 \tag{CR10}
\]
Its own complete Gibbs specification is the CR2 input; conditional
uniqueness identifies its hidden kernel. At
\(\beta=\beta_c(g)\), the known critical localization places \(\beta\)
in CR1 for all large \(g\). No differentiability of that path is used.

## 3. A conditional covariance which survives the complete remainder

Let \(K_{\rm pair}^\eta\) be CR4 with only \(\mathcal R^\eta\)
removed. This is a ferromagnetic pair model, although its real
fields need not have one sign. For a pair \(i,j\) with \(n_{ij}\ge1\),
condition on every other hidden spin. Its two-spin law is
\[
 p(s,t)=Z^{-1}\exp\{us+vt+J_{ij}st\}.
 \tag{CR11}
\]
The fields \(u,v\) are bounded in absolute value by a constant
\(H_*\), uniformly in every record and volume; use CR5--CR6.
After reducing \(\tau_0\), also \(J_{ij}\le1\). Direct evaluation
gives
\[
 \operatorname{Cov}_p(s,t)
 =\frac{4(e^{2J_{ij}}-e^{-2J_{ij}})}{Z^2}
 \ge J_{ij}e^{-4H_*-2}.
 \tag{CR12}
\]
Here \(Z\le4e^{2H_*+1}\) and
\(e^{2J}-e^{-2J}\ge4J\).

The two conditional means in CR11 are increasing functions of all
outside spins. Association of the ferromagnetic pair law therefore
makes their covariance nonnegative. The law of total covariance
and \(J_{ij}\ge b^2\tau/8\) imply
\[
 \operatorname{Cov}_{K_{\rm pair}^\eta}(\sigma_i,\sigma_j)
       \ge c_0\tau .
 \tag{CR13}
\]

Adding the complete remainder changes each single-site
specification by at most \(C\tau^2\). The pair reference's
influence row is \(O(\tau)\), so the comparison following CR9
changes each of the two one-site means and their joint product
expectation by \(O(\tau^2)\). This controls their covariance as
well. Reducing the single threshold \(\tau_0\) once more gives
\[
 \boxed{
 \operatorname{Cov}_{K^\eta}(\sigma_i,\sigma_j)\ge c\tau
 \quad\text{whenever }n_{ij}\ge1 .
 }
 \tag{CR14}
\]
The statement is uniform over every retained record and volume.
The exact hidden law need not be associated: association was used
only for the explicitly declared pair comparison, and the complete
remainder error was then paid.

## 4. The optimal conditional product error is of order \(N/g^2\)

Write
\[
 m_i(\eta)=K^\eta(\sigma_i),\qquad
 Q^\eta=\bigotimes_{i\in I}\operatorname{Ber}_{\{\pm1\}}
                                      (m_i(\eta)).
 \tag{CR15}
\]
These are the **true** conditional means, including the complete
action. They need not be local functions of the record.

For a finite hidden window \(W\), let \(K_W^\eta\) and \(Q_W^\eta\)
be the marginals and set
\[
 \mathcal I_W(\eta)
       =D(K_W^\eta\Vert Q_W^\eta).
 \tag{CR16}
\]
For any product law \(\bigotimes_{i\in W}q_i^\eta\), the exact
entropy identity is
\[
 D\!\left(K_W^\eta\middle\Vert\bigotimes_iq_i^\eta\right)
 =\mathcal I_W(\eta)
       +\sum_{i\in W}D(K_i^\eta\Vert q_i^\eta).
 \tag{CR17}
\]
Thus CR15 is the unique minimizing product wherever the
probabilities are nondegenerate.

### Lower bound

Choose a matching \(\mathcal M\) of disjoint hidden pairs in \(W\),
each with \(n_{ij}\ge1\). Entropy subadditivity across these pairs
and the remaining single sites gives
\[
 \mathcal I_W(\eta)
 \ge\sum_{\{i,j\}\in\mathcal M}
      D(K_{ij}^\eta\Vert K_i^\eta\otimes K_j^\eta).
 \tag{CR18}
\]
The product expectation of \(\sigma_i\sigma_j\) differs from its
joint expectation by their covariance. Since this observable has
absolute value one, its difference is at most twice total
variation. Pinsker's inequality then gives
\[
 D(K_{ij}^\eta\Vert K_i^\eta\otimes K_j^\eta)
 \ge\frac12
       \operatorname{Cov}_{K^\eta}(\sigma_i,\sigma_j)^2 .
 \tag{CR19}
\]
Combining with CR14,
\[
 \mathcal I_W(\eta)\ge c|\mathcal M|\tau^2 .
 \tag{CR20}
\]

### Upper bound

The complete interaction involving hidden spins, beyond their
record fields \(h_i^\eta\), has incident norm \(O(\tau)\).
Consequently each one-site conditional field lies in
\([h_i^\eta-C\tau,h_i^\eta+C\tau]\). Every mean conditional on
only part of the hidden spins lies between the corresponding two
hyperbolic tangents, by averaging the full conditional law.
The same holds for its unconditional mean.

In particular every prefix-conditional probability differs from
the marginal probability by at most \(C\tau\). All these
probabilities lie in \([\epsilon_*,1-\epsilon_*]\) for a fixed
\(\epsilon_*>0\), because the record fields are bounded.
For Bernoulli probabilities in this interval,
\[
 D(\operatorname{Ber}(p)\Vert\operatorname{Ber}(q))
 \le\frac{(p-q)^2}{q(1-q)}.
 \tag{CR21}
\]
This is the elementary bound \(D\le\chi^2\). Applying the
entropy chain rule in any order of \(W\) yields
\[
 \boxed{
 c|\mathcal M|g^{-2}
 \le \mathcal I_W(\eta)
 \le C|W|g^{-2}.
 }
 \tag{CR22}
\]
The argument holds for a marginal of the infinite hidden kernel:
all prefix means are still averages of its bounded one-site
conditional fields. There is no ambient-volume cost.

For a cubic window the matching has positive density. For example,
in \(\{0,\ldots,n-1\}^3\), use the pairs
\[
 (4k,2l,2m),\quad(4k+2,2l,2m)
 \tag{CR23}
\]
that lie in the window. Both sites have even parity and their
middle site has odd parity. For \(n\ge4\) their number is at least
\(n^3/32\). Thus \(\mathcal I_W=\Theta(|W|/g^2)\) on such
windows, uniformly in the record.

### Arbitrary retained priors and actual criticality

For any probability \(\nu\) on records, the two laws
\(\nu K_W\) and \(\nu Q_W\) have relative entropy
\(\nu(\mathcal I_W)\). If the comparison product law instead has
a different retained prior \(\widehat\nu\), the entropy chain
rule adds \(D(\nu\Vert\widehat\nu)\); CR17 still supplies CR20.
Changing the retained prior or one-site decoder cannot remove
this lower bound.

In particular CR22 applies with the actual
\(\nu_{\beta_c(g),g^{-1}}\), with an arbitrary chosen finite
temperature calibration in CR1, or with any other retained
prior. It requires no critical susceptibility estimate and no
interpolation through a presumed critical manifold.

## 5. Distinguishability, not merely a divergent entropy bound

A growing relative entropy alone does not imply total variation
convergence to one. Here an explicit statistic proves it for the
mean-matched product law. For the matching in CR18 define
\[
 T_\eta=\sum_{\{i,j\}\in\mathcal M}
                  (\sigma_i-m_i(\eta))(\sigma_j-m_j(\eta)),
 \qquad M=|\mathcal M|.
 \tag{CR24}
\]
Under \(Q^\eta\), its expectation is zero and variance is at most
\(M\). Under \(K^\eta\), CR14 gives
\[
 K^\eta T_\eta\ge c\tau M.
 \tag{CR25}
\]

The symmetric influence majorant also gives, for every finite
local function \(F\),
\[
 \operatorname{Var}_{K^\eta}(F)
 \le\frac1{4(1-q)^2}
                 \sum_i(\operatorname{osc}_iF)^2 .
 \tag{CR26}
\]
One direct proof reveals the support of \(F\) one site at a time.
Changing the currently revealed site changes the conditional
expectation by at most
\(\sum_j(D_C)_{ji}\operatorname{osc}_jF\), using the pin comparison.
Each martingale increment has conditional variance at most
one quarter of its squared range. Sum the increments and use
\(\|D_C\|_{2\to2}\le(1-q)^{-1}\). Further pins use submatrices
of the same majorant, so the argument is uniform in every prefix.

Each site of \(T_\eta\) occurs in one pair and has oscillation at
most four. CR26 therefore bounds its true variance by \(CM\).
The event \(T_\eta\ge c\tau M/2\), together with Chebyshev's
inequality under both laws, proves
\[
 \boxed{
 \|K_W^\eta-Q_W^\eta\|_{\rm TV}
       \ge 1-\frac{C}{M\tau^2}.
 }
 \tag{CR27}
\]
The statistic is a measurable function of the retained record
and the hidden window, so the same bound holds for the joint
laws with any common record prior.

For fixed \(g\), dyadic cubic windows give a summable error in
CR27. The associated events distinguish the full conditional
laws almost surely: under \(Q^\eta\), \(T_\eta/M\to0\) along
that subsequence; under \(K^\eta\), its liminf is at least
\(c/(2g)\). The corresponding joint infinite laws are mutually
singular. This is a statement about microscopic configurations,
not about their scaled smooth fields.

## 6. An all-real-source comparison with the small coupling factor

The same product replacement has a much smaller observable cost.
For a finite real hidden source \(h\), write
\[
 \Lambda_K^\eta(h)=\log K^\eta e^{h\cdot\sigma_I},\qquad
 \Lambda_Q^\eta(h)=\sum_i\log K_i^\eta e^{h_i\sigma_i}.
 \tag{CR28}
\]

Let \(m_i(h)\) denote the mean under \(K^{\eta,h}\). The effective
one-site log-odds field
\[
 u_i(h)=\operatorname{arctanh}m_i(h)-h_i
 \tag{CR29}
\]
is independent of \(h_i\). For \(j\ne i\), direct differentiation
and the two-point conditioning identity give
\[
 \begin{split}
 \partial_{h_j}u_i(h)
 &=\frac{\operatorname{Cov}_{K^{\eta,h}}(\sigma_i,\sigma_j)}
         {1-m_i(h)^2}\\
 &=\frac12\{K^{\eta,h}(\sigma_j\mid\sigma_i=+1)
            -K^{\eta,h}(\sigma_j\mid\sigma_i=-1)\}.
 \end{split}
 \tag{CR30}
\]
The right side has absolute value at most \((D_C)_{ji}\), by
the all-field pin comparison. Thus no lower bound on the
variance at a large magnetic source is required.

Integrate in the source coordinates other than \(i\):
\[
 |u_i(h)-u_i(0)|
       \le\sum_{j\ne i}(D_C)_{ji}|h_j|.
 \tag{CR31}
\]
The mean under the tilted product is
\(\tanh(u_i(0)+h_i)\). Since \(\tanh\) is one-Lipschitz, CR31
bounds its difference from \(m_i(h)\). Integrate the gradient
of CR28 along \(th\), \(0\le t\le1\), and use the off-diagonal
row and column sums of CR9:
\[
 \begin{split}
 |\Lambda_K^\eta(h)-\Lambda_Q^\eta(h)|
 &\le\frac12\sum_{i\ne j}|h_i|(D_C)_{ji}|h_j|\\
 &\le\frac{q}{2(1-q)}\|h\|_2^2.
 \end{split}
 \tag{CR32}
\]
In particular,
\[
 \boxed{
 |\Lambda_K^\eta(h)-\Lambda_Q^\eta(h)|
       \le \frac Cg\|h\|_2^2
 \quad\text{for every real }h\text{ and every }\eta .
 }
 \tag{CR33}
\]
This is not a small-source Taylor approximation. It pays the
complete multispin interaction through the same \(O(g^{-1})\)
influence majorant, with its \(O(g^{-2})\) remainder included.
For absolutely summable sources, truncate and pass to the limit.

For any common record prior \(\nu\) and any real retained source
\(h_R\), multiply the conditional partition functions by
\(e^{h_R\cdot\eta}\) and integrate. Their pointwise multiplicative
comparison gives
\[
 \left|\log(\nu K)e^{h\cdot\sigma}
           -\log(\nu Q)e^{h\cdot\sigma}\right|
       \le \frac Cg\|h_I\|_2^2.
 \tag{CR34}
\]
No exponential moment of \(\nu\) is needed beyond existence of
the displayed partition functions; finite and summable lattice
sources have them. In particular, one need not transfer an
original-law moment envelope to an arbitrary changed prior.
The same prior appears on the two sides and the bound is
pointwise before its integration.

For \(h_{a,x}=c_a f(ax)\), with \(f\) Schwartz,
\[
 |\Delta\log Z_a(f)|
 \le C_f g^{-1}c_a^2a^{-3}.
 \tag{CR35}
\]
At the target trial normalization this is
\(C_f g^{-1}a^{3-2\Delta}\). At original pressure normalization
\(c_a=b_a\), the inherited bound \(b_a\le Ca^{9/4}\) used in
[quantitative-full-law-coupling.md](quantitative-full-law-coupling.md)
makes it at most \(C_f g^{-1}a^{3/2}\). Constants are uniform for
\(g\ge g_0\). These statements include fixed large \(g\).
They do not compare different retained critical laws.

## 7. A coupling of the full smooth fields

The source comparison has a direct full-field counterpart,
without any moment hypothesis on the retained prior. Couple the
two laws by choosing the same \(\eta\) and, conditionally on it,
draw the hidden configurations independently from \(K^\eta\)
and \(Q^\eta\). Their conditional means agree exactly.

For \(i\ne j\), the pin formula and CR9 imply
\[
 |\operatorname{Cov}_{K^\eta}(\sigma_i,\sigma_j)|
       \le(D_C)_{ji},\qquad
 \operatorname{Var}_{K^\eta}\sigma_i\le1 .
 \tag{CR36}
\]
The absolute covariance matrix has Schur norm at most
\((1-q)^{-1}\). Therefore, for coefficients \(v_i\) in any
real Hilbert space,
\[
 E\left\|\sum_{i\in I}v_i(\sigma_i-\widehat\sigma_i)\right\|^2
 \le[1+(1-q)^{-1}]\sum_{i\in I}\|v_i\|^2
 \le3\sum_i\|v_i\|^2.
 \tag{CR37}
\]
This follows by expanding the Hilbert norm, taking the absolute
Gram matrix and applying the Schur bound. The two conditional
covariances add because of the conditional independent draw.
The retained spins make no contribution to the difference.

For example, let
\[
 \mathcal H_q=\{f:\langle z\rangle^qf\in H^2(\mathbb R^3)\},
 \qquad q>3/2.
 \tag{CR38}
\]
Point evaluation has dual norm at most
\(C_q\langle z\rangle^{-q}\), by the elementary Sobolev
evaluation bound in dimension three. The squared norms are
lattice summable, so CR37 with \(v_x=c_a\delta_{ax}\) proves
\[
 \boxed{
 \|\Phi_a-\widehat\Phi_a\|_{L^2(\mathcal H_q^*)}
       \le C_qc_a a^{-3/2}.
 }
 \tag{CR39}
\]
For each fixed mesh the fields themselves exist as tempered
random distributions; at \(q>3\) their Hilbert representations
also follow directly from absolute summation. One can take
\(q=4\) throughout, the source space already used in QF and TE.
For \(3/2<q\le3\), CR39 concerns the centered difference obtained
by its \(L^2\) series; a separate bound on either full field
would be needed to place both marginals in that Hilbert space.

At pressure normalization CR39 is \(O(a^{3/4})\). At trial
fixed power it is \(O(a^{3/2-\Delta})\). It is valid for the
actual infinite critical sign marginal at fixed large \(g\),
and for every sequence \(g(a)\ge g_0\). Hence the actual and
mean-matched replacement fields have the same possible weak
limits whenever either family is tight in the declared space.
No uniqueness or existence of that field limit is inferred.

CR39 has no \(g^{-1/2}\) improvement: the chosen conditional
independent coupling redraws both residual noises. CR33 has
the extra \(g^{-1}\) because it compares their centered
conditional cumulant generating functions. These are different
estimates with their stated rates.

## 8. Thermal compensation leaves an explicit Fisher sector

Return to the hard endpoint \(\tau=0\) on a fixed finite graph.
Then \(K_\beta^\eta\) is a product with
\[
 m_i^0=\tanh\!\left(\beta\sum_{y\sim i}\eta_y\right),
 \quad \xi_i=\sigma_i-m_i^0,\quad
 v_i=1-(m_i^0)^2\ge v_*:=\operatorname{sech}^2(DB)>0.
 \tag{CR40}
\]
PS17--PS18 give
\[
 F_\beta-K_\beta F_\beta
       =\sum_i A_i(\eta)\xi_i
          +\sum_{\{i,j\}}B_{ij}\xi_i\xi_j,
 \qquad B_{ij}=\frac{\beta^2}{8}n_{ij}.
 \tag{CR41}
\]
The nearest-neighbor energy, after the same pinning, is only
linear in hidden spins. Consequently, for every thermal
coefficient \(t\in\mathbb R\), the degree-two part of
\(F_\beta+tE\) remains
\[
 Z^\eta=\sum_{\{i,j\}}B_{ij}\xi_i\xi_j.
 \tag{CR42}
\]
Distinct centered monomials are orthogonal under the product
kernel, even when their supports overlap. For every retained
function \(r(\eta)\) and arbitrary coefficients \(c_i(\eta)\),
\[
 \begin{split}
 &K_\beta^\eta
 \left[(F_\beta+tE-r(\eta)-\sum_i c_i(\eta)\xi_i)^2\right]\\
 &\hspace{12mm}\ge K_\beta^\eta[(Z^\eta)^2]
       =\sum_{\{i,j\}}B_{ij}^2v_i v_j
       \ge \frac{b^4v_*^2}{64}|\mathcal M|.
 \end{split}
 \tag{CR43}
\]
The same lower bound holds after averaging over the actual
retained Ising marginal. Allowing the retained score and every
conditional linear score to vary is stronger than merely
minimizing over the scalar thermal coefficient. Thus no
temperature calibration can eliminate this Fisher sector.

At the finite-source calibrations of HF24--HF32 the corrected
second moment is fixed. CR43 still applies to their hard
endpoint action score. The known scalar normalization and
Gaussian contact corrections change the **observable**; they
are not changes of this microscopic action score and cannot
cancel its conditional degree-two norm.

There is an exact curvature interpretation. On a fixed finite
graph let \(P_\tau\) be the complete sign law, and let
\(\widehat P_\tau\) have its same retained marginal and exact
conditional one-site means as in CR15. If
\(\beta(\tau)\to\beta_0\in[b,B]\), then
\[
 \boxed{
 \lim_{\tau\downarrow0}
  \frac{D(P_\tau\Vert\widehat P_\tau)}{\tau^2}
  =\frac12 E_{\nu_{I,\beta_0}}
          \sum_{\{i,j\}}B_{ij}(\beta_0)^2v_i v_j .
 }
 \tag{CR44}
\]
To prove this, expand at each current product kernel
\(K_{\beta(\tau)}^\eta\). The \(O(\tau)\) conditional density
score is CR41. The product of the exact one-site marginals
has its degree-one projection as its score. Their difference
is exactly \(Z^\eta\). The finite-alphabet relative-entropy
expansion gives one half its squared \(L^2\) norm. The complete
remainder in CR2 is \(O(\tau^2)\) and does not change this
coefficient. Finite-graph retained marginals converge to
\(\nu_{I,\beta_0}\), which pays the averaging in CR44.

This argument requires no derivative of \(\beta(\tau)\);
expanding about its current value removes its thermal change
on both sides. In particular CR44 holds when the infinite
critical coupling \(\beta_c(g)\) is used in each fixed free
graph, since \(\beta_c(g)\to\beta_I\).
The remainder in this curvature limit is only asserted at
fixed graph. CR22, rather than an unproved uniform Taylor
remainder, supplies the growing-volume theorem.

## 9. What this settles and what remains

On a fixed physical observation region with \(|W_a|\asymp a^{-3}\),
the conditional microscopic entropy of the optimal product decoder
is of order \(a^{-3}g^{-2}\). It tends to zero exactly when
this quantity does, and CR27 proves near-perfect microscopic
distinguishability when \(a^{-3}g^{-2}\to\infty\).
Meanwhile CR35 and CR39 vanish at the requested smooth-field
scalings already for fixed large \(g\).

This contrast occurs inside the actual complete hardening family,
after any scalar thermal compensation, and after choosing the
best conditional one-site decoder. It is not based on an arbitrary
global density perturbation or a neglected remainder.
It rules out treating microscopic conditional Fisher or entropy
as automatically equivalent to the critical observable quotient.

It does **not** refute O1 in its stated observable norm. In fact
CR33 and CR39 show that this particular extensive information
sector is invisible in that norm at physical scales. The unknown
part remains the evolution of the exact retained critical
prior and the projection of its even score. Neither CR22 nor
the product representation controls that prior, compares
successive Ising meshes, or proves the fixed-strength quartic
universality conjecture.

The main theorem's scope is the sign marginal of the physical
quartic law. A comparison with sources on the physical amplitudes
still uses the separate radial source-matching results of session 7.
No such source conversion is silently inserted here.

[LE]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/local-effective-action.md
[WE]: ../../critical-3d-ising-conformal-limit-phase-2-session-6/work/weak-even-fk-comparison.md
[HF]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-hardening-flow.md
