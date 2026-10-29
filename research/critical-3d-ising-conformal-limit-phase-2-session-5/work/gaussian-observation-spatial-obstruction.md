# Gaussian observation preserves a scalar spatial obstruction at every positive noise

**Date:** 2026-10-28 (America/Los_Angeles).  
**Unit:** critical-3d-ising-conformal-limit-phase-2-session-5.  
**Continuation baseline:** main at cda7b232ea2e2dd6aaf430f2127e4e5f292209d8.  
**Status:** forward derivation on the actual original nearest-neighbor Ising law. The full ENTRY and root guide were reread. No unchanged proof or numerical value of the critical inverse temperature is rechecked.

## 1. Outcome and the actual observables covered

The original GF Gaussian block-magnetization family itself has no exact finite interaction-range scalar action at any fixed positive noise variance. More precisely, for
\[
 Y_{L,z}=M_{B_{L,z}}/s_L+\sqrt t\,Z_z,\qquad L\ge2,\quad t>0,
\]
every prescribed finite range has a strictly positive relative-entropy-density approximation floor, uniform over the strengths of every complete action of that range. The quantitative floor is given in GO30.

The same proof applies to the following actual block fields before their independent Gaussian observation:

1. the normalized original block magnetization itself;
2. the exact conditional mean of normalized block magnetization given the block's inner boundary;
3. the exact conditional mean given a retained disjoint fine-block boundary skeleton.

For every fixed integer terminal block side \(L\ge2\), every fixed noise variance \(t>0\), and every prescribed finite interaction range, the Gaussian-observed field has a positive finite-collar conditional-information witness. Packing that witness gives a positive lower bound on its relative-entropy density against every complete scalar Gibbs action of that range, irrespective of interaction strength.

The first case concerns the actual Gaussian family of GF, not an approximate decoded law. The third case concerns the additive exact predictor before scalar or decoder rounding.

The argument does not condition a noisy observation on an exact latent value. A finite high-observation event makes a surrounding original-spin shell nearly pinned, with an explicit error. Inside it, a finite generalized-power expansion isolates a nonzero endpoint dependence. The endpoint probes are bounded, so this dependence gives a conditional mutual-information lower bound directly.

A capped corridor is essential for a uniform statement over all \(L\ge2\) and all \(t>0\). A straight corridor alone has a possible leading-coefficient cancellation when \(L=2\). The caps excite a transverse mode, and an even matrix power makes the new coefficient strictly positive at every positive noise variance.

This positive covariance witness is not a failure-of-MTP2 proof. No posterior ferromagnetic inequality is assumed. Original ferromagnetic association is used only to bound the response in a finite endpoint cube before Gaussian conditioning.

## 2. Common local structure of the three original observables

Write \(s_L=\sqrt{\operatorname{Var}_\mu M_{B_L}}\), \(K=L^3/s_L\), and
\[
 \delta=\frac{2}{s_L},\qquad
 \varepsilon=(1+e^{12\beta})^{-1},\qquad
 q_\beta=e^{4\beta},\qquad \lambda=q_\beta-1,\qquad
 d_\beta=2\beta\operatorname{sech}^2(6\beta).
 \tag{GO1}
\]
Here \(\beta=\beta_c\), although the proof works in every stationary original zero-field nearest-neighbor Ising Gibbs state at finite \(\beta>0\).

Let \(T\) be the retained spin set in an \(L\)-cube and \(F(\xi)\) the scalar map. In the conditional-mean cases,
\[
 F(\xi)=\frac{1}{s_L}\left[
       \sum_{x\in T}\xi_x+
       E\left(\sum_{x\in B_L\setminus T}\sigma_x\,\middle|\,\xi\right)
                         \right].
 \tag{GO2}
\]
The conditional kernels on the omitted interiors are the original finite Ising kernels. In the raw magnetization case \(T=B_L\), so there is no omitted interior.

Set \(A=|T|\). The three instances have the following values. In the fine-skeleton row \(l\ge2\) divides \(L\), and \(\chi=L/l\).

| Scalar map \(F\) | \(A\) | Eligible face-label count \(p\) |
| --- | ---: | ---: |
| Outer-boundary conditional mean | \(6L^2-12L+8\) | \(4L-4\) |
| Fine-skeleton conditional mean | \(\chi^3(6l^2-12l+8)\) | \(\chi^2(4l-4)\) |
| Raw \(M_{B_L}/s_L\) | \(L^3\) | \(L^2\) |

The eligible defect set \(E\subset T\) consists of retained sites having no nearest neighbor in an omitted interior. Thus \(E\) is the edge-and-corner set in the first row, the union of fine edge-and-corner sets in the second, and all original sites in the third. Each terminal cube edge lies in \(E\). Its intersection with either terminal face perpendicular to \(e_1\) has \(p\) sites, identified by a common transverse label set \(\mathcal P\).

For a minus set \(S\subset T\), let \(F(S)\) denote the value with precisely those retained spins minus. Original monotonicity and the explicit retained-spin sum give
\[
 F^+-F(S)\ge\delta |S|,\qquad F^+=F(\mathbf +).
 \tag{GO3}
\]
Equality holds whenever \(S\subset E\), since those flips leave every omitted-interior boundary field unchanged. If \(S\) contains an ineligible site, the decrease of the omitted-interior expected magnetization is at least \(d_\beta\). Indeed one affected original interior field changes by \(2\beta\), and its total magnetization response contains a single-site variance at least \(\operatorname{sech}^2(6\beta)\). Other boundary changes can only increase the decrease. Therefore
\[
 \frac{F^+-F(S)}{\delta}
   \ge |S|+\frac{d_\beta}{2}
           \quad\text{if }S\not\subset E.
 \tag{GO4}
\]
There are no ineligible sites in the raw magnetization case or when all the fine interiors are empty.

The same original monotonicity shows that flipping any retained spin from minus to plus increases \(F\) by at least \(2/s_L\). Consequently \(F^+\) occurs only at the all-plus retained record. All maps satisfy \(|F|\le K\), are invariant under the cube reflections used below, and depend only on original spins in their own cube.

When all retained spins are plus, an eligible defect has six plus neighbors in the retained or external reference, and none in an omitted interior. For any eligible set, its original relative Boltzmann weight is exactly
\[
 e^{-12\beta |S|}\,q_\beta^{e(S)},
 \tag{GO5}
\]
apart from the explicitly retained interactions with defects in neighboring blocks or with the two free endpoint cubes. Here \(e(S)\) counts original bonds with both endpoints in the eligible minus set. All omitted-interior partition functions are unchanged. This is the actual original weight, not a replacement defect model.

## 3. Bounded endpoint probes and their strict original response

The observed scalar field is
\[
 Y_z=F_z+\sqrt t\,Z_z,
 \qquad t>0,
 \tag{GO6}
\]
with independent standard Gaussians, independent of the original spins. Use the bounded probe \(\phi(y)=\tanh y\). Its conditional expectation given the original endpoint scalar is
\[
 g_t(x)=E_Z\tanh(x+\sqrt t\,Z),\qquad
 g_t'(x)=E_Z\operatorname{sech}^2(x+\sqrt t\,Z).
\]
For \(|x|\le K\),
\[
 g_t'(x)\ge b_t,\qquad
 b_t=P(|Z|\le1)\operatorname{sech}^2(K+\sqrt t)>0.
 \tag{GO7}
\]

Consider an endpoint \(L\)-cube with all exterior spins plus. Its finite original partition sum is \(\alpha_0\). For a possible adjacent defect facing endpoint site \(u_a\), multiply the original weight by \(q_\beta^{\mathbf1_{\{\sigma_{u_a}=-1\}}}\), and denote the resulting partition sum by \(\alpha_a\). This is precisely the exterior neighbor change from plus to minus, after omitting its common constant factor. Thus
\[
 1\le \alpha_a/\alpha_0\le q_\beta.
\]

Let \(\Delta_a^t\) be the decrease of the expectation of \(g_t(F)\) under this exterior neighbor change. The original finite endpoint law, with its actual one-site boundary fields, remains ferromagnetic. As a function of its spins,
\[
 g_t(F)-\frac{b_t}{s_L}\sigma_{u_a}
\]
is increasing whenever \(u_a\) belongs to the retained record. Original association and the uniform single-site variance bound give
\[
 \Delta_a^t\ge \frac{b_t d_\beta}{s_L}
      =:d_t>0.
 \tag{GO8}
\]
The argument concerns only the original endpoint laws. Gaussian-conditioned block weights are not declared ferromagnetic.

If
\[
 R_a(h)=\frac{\sum_\sigma W(\sigma)
           q_\beta^{\mathbf1_{\{\sigma_{u_a}=-1\}}}
                    e^{h g_t(F(\sigma))}}
                  {\sum_\sigma W(\sigma)e^{h g_t(F(\sigma))}},
\]
then
\[
 R_a'(0)=-(\alpha_a/\alpha_0)\Delta_a^t.
 \tag{GO9}
\]
This is the endpoint derivative that will enter the finite expansion. Independent endpoint Gaussian noises imply that the covariance of \(\phi(Y)\) is exactly the covariance of \(g_t(F)\), so bounded endpoint functions can be used throughout the finite spin calculation.

## 4. A capped corridor and its high-observation expansion

### 4.1 Geometry

Fix an odd integer \(k\ge3\). The observed intermediate blocks and the two unobserved endpoint blocks are
\[
 I_k=\{0,e_1,\ldots,k e_1\},\qquad
 U_k=\{e_2,k e_1+e_2\}.
 \tag{GO10}
\]
Let \(S_k\) be the blocks outside \(I_k\cup U_k\) which share a block face with that set. Put \(s=|S_k|\), so safely
\[
 s\le6(k+3).
\]
The set is symmetric under reflection \(x_1\mapsto k-x_1\). In particular the two endpoints have reflected identical original environments.

First impose the latent condition \(F_z=F^+\) on \(S_k\). It pins every retained spin there to plus, including every outer block boundary spin. The original spins in \(I_k\cup U_k\) then have the exact original finite-volume law with plus exterior, independently of all farther records. The shell interiors need not be pinned.

Give every intermediate block the observed value \(Y_i=H\), with \(H\) large and positive. Put
\[
 z=\exp[-\delta(H-F^+)/t],\qquad
 \zeta=\exp[-12\beta-\delta^2/(2t)],\qquad
 a_t=\exp[-\delta^2/t].
 \tag{GO11}
\]
We take \(0<z\le1\), so \(H\ge F^+\).

For \(n\) eligible defects in one intermediate block, the Gaussian likelihood relative to the maximal scalar value and the original one-defect energies are
\[
 (\zeta z)^n\,a_t^{n(n-1)/2}.
 \tag{GO12}
\]
Every pair of eligible defects inside that block therefore has the exact pair factor \(a_t q_\beta^{\mathbf1_{\{\text{original bond}\}}}\). The corresponding connected pair factor is
\[
 f_{ab}=a_t q_\beta^{\mathbf1_{\{\text{original bond}\}}}-1.
\]
Between neighboring blocks, the Gaussian factors are separate and the connected factor for matching face defects is the original \(\lambda=q_\beta-1\).

### 4.2 A finite generalized-power partition function

Integrate all omitted interiors and the two original endpoint cubes. Insert endpoint sources \(h_-,h_+\) for \(g_t(F)\), and divide the partition function by the product of the two all-plus-boundary endpoint source partition sums and the intermediate all-plus retained-record weights. Denote the resulting function by \(Z(z;h_-,h_+)\). It satisfies
\[
 Z(0;h_-,h_+)=1.
\]
For fixed sources near zero it is a finite sum of real powers of \(z\). A retained minus set \(S_i\) contributes exponent
\[
 a(S_i)=\frac{F^+-F(S_i)}{\delta}.
\]
GO3--GO4 show that eligible sets have exponent \(|S_i|\), while a set containing an ineligible defect has exponent at least \(|S_i|+d_\beta/2\). The remaining coefficients are finite original partition factors and Gaussian factors.

At zero endpoint source, write subscripts for source derivatives and define
\[
 N(z)=Z_{-+}(z)Z(z)-Z_-(z)Z_+(z).
\]
The exact isolated-corridor endpoint covariance is
\[
 \mathcal C_k(H)
 =\operatorname{Cov}\big(\phi(Y_{e_2}),
                 \phi(Y_{ke_1+e_2})
       \mid F_{S_k}=F^+,\,Y_{I_k}=H\big)
 =\frac{N(z)}{Z(z)^2}.
 \tag{GO13}
\]

We now identify its leading term without assuming that noninteger exponents form an ordinary power series.

### 4.3 Why every contributing term needs at least \(2k\) defects

Before inserting their numerical weights, introduce an independent formal variable for every retained configuration in each intermediate block. The finite partition function is linear in the variables of each block; \(N\) is quadratic in them. Thus a coefficient of \(N\) selects at most two retained configurations per intermediate block, one from each factor in its definition.

If both selected configurations have no defect on a face that separates the two endpoints, that whole face is fixed plus in the corresponding restricted model. The original nearest-neighbor graph then separates the two endpoint regions, and its endpoint partition function factors. Its covariance numerator is identically zero. Comparing polynomial coefficients proves that the selected coefficient of \(N\) vanishes.

For each straight intermediate block \(i e_1\), \(1\le i\le k-1\), the union of its two selected defect sets must therefore meet both opposite \(e_1\) faces. These faces are disjoint, so at least two defect occurrences are required.

For each cap block, at \(0\) and \(ke_1\), the union must meet its endpoint-facing \(+e_2\) face and its corridor-facing \(e_1\) face. At least one defect occurrence is required, and equality requires the defect to lie on the intersection edge of those two faces.

Consequently any nonzero numerator coefficient has at least
\[
 1+2(k-1)+1=2k
\]
defect occurrences. This argument is made with the complete original interaction: an omitted face pins actual original spins, so interior couplings cannot bypass it.

GO4 now has a precise role. A contributing term containing an ineligible defect has exponent strictly above \(2k\), even if its scalar gap is not an integer multiple of \(\delta\). Set
\[
 \eta_*=\min\{1,d_\beta/2\}>0.
 \tag{GO14}
\]
Every exponent above the leading eligible \(2k\)-defect contribution is at least \(2k+\eta_*\). In the raw magnetization case all exponents are integers, and the same conservative value remains valid.

### 4.4 The complete coefficient at order \(2k\)

At order \(2k\), there is one eligible cap defect at each end and precisely one eligible left-face and one eligible right-face defect in each straight block. There is no remaining degree for a neutral defect, a longer original path, an additional endpoint-facing defect, or a repeated site.

In particular, each endpoint sees exactly one facing defect at this degree. Its full multi-defect partition factor therefore reduces exactly to \(R_a(h)\) of GO9. Higher endpoint partition factors are present in the full finite partition function and only occur above this degree; they have not been discarded from the action.

For a straight block, the matrix of connected factors between its eligible left and right labels is
\[
 \mathsf F_t=
 \begin{cases}
 (a_t-1)\mathbf1\mathbf1^{\mathsf T},& L\ge3,\\[2mm]
 a_t\lambda\,\mathsf I+(a_t-1)\mathbf1\mathbf1^{\mathsf T},
                  & L=2.
 \end{cases}
 \tag{GO15}
\]
For \(L\ge3\), opposite faces are not joined by an original nearest-neighbor bond. For \(L=2\), there is exactly one matching original bond per face label, and every case in Section 2 has \(p=4\). Thus all original same-order couplings are included in GO15.

Define \(v\in\mathbb R^{\mathcal P}\) by
\[
 v_a=R_a'(0)
\]
for the labels on the cap's intersection edge \(x_2=L\), and \(v_a=0\) for the other labels. There are \(L\) supported labels, all with \(v_a\le-d_t<0\). Reflection of the original endpoint cube makes the right cap vector equal to the left one.

The finite connected-coefficient calculation gives
\[
 \boxed{\quad
 \mathcal C_k(H)=C_k z^{2k}+O(z^{2k+\eta_*}),\qquad
 C_k=\zeta^{2k}\lambda^k
          v^{\mathsf T}\mathsf F_t^{\,k-1}v>0.
 \quad}
 \tag{GO16}
\]

Here is a direct justification of the connected-coefficient step. For eligible defects, expand every pair factor as \(1+f\). For a monomial in distinct site activities, the coefficient in the logarithm of a finite partition sum is the sum over connected graphs on those sites: expanding the product gives all graphs, and decomposing each graph into its connected components proves this logarithmic identity. Repeated-site monomials cannot contribute at this minimal degree because each cap and straight block already needs the stated number of distinct face sites.

A connected graph joining the two endpoint sources at this degree must use the one left-right link in each straight block and the matching original link between every two neighboring intermediate blocks. Its defect graph is therefore the unique corridor path. There is no spare vertex or extra possible original bond at this degree. Each interblock link contributes \(\lambda\); each straight block contributes \(\mathsf F_t\); each endpoint source differentiates its one factor \(R_a\), giving \(v_a\). Summing its labels gives exactly GO16. The normalized partition function has constant term one, so this leading covariance coefficient is also the leading coefficient of \(N\). This proof only uses the integer eligible sector; GO3--GO4 and Section 4.3 control all other sectors.

### 4.5 Why the coefficient cannot vanish

The choice of odd \(k\) makes \(k-1\) even.

For \(L\ge3\),
\[
 v^{\mathsf T}\mathsf F_t^{\,k-1}v
 =(1-a_t)^{k-1}p^{k-2}
                \left(\sum_a v_a\right)^2>0.
\]
The sum cannot vanish because all supported entries are strictly negative.

For \(L=2\), the uniform eigenvalue of \(\mathsf F_t\) is
\[
 a_t(p+\lambda)-p,
\]
which can vanish at one noise variance. The eigenvalue on the orthogonal complement of the constant vector is \(a_t\lambda>0\). The cap vector has two equal nonzero entries on one edge and two zero entries, so its transverse component is nonzero. Consequently
\[
 v^{\mathsf T}\mathsf F_t^{\,k-1}v
 \ge(a_t\lambda)^{k-1}\|v_\perp\|^2>0.
\]
This is why the capped geometry resolves the cancellation of the straight uniform mode.

Using GO8, a completely explicit positive lower bound for the coefficient is
\[
 C_k\ge \Gamma_k^{\rm raw}:=
 \zeta^{2k}\lambda^k d_t^2
 \begin{cases}
 (1-a_t)^{k-1}p^{k-2}L^2,&L\ge3,\\
 (a_t\lambda)^{k-1},&L=2.
 \end{cases}
 \qquad
 \Gamma_k=\min\{1,\Gamma_k^{\rm raw}\}.
 \tag{GO17}
\]
No numerical evaluation of the endpoint partition sums is needed.

## 5. A quantitative finite choice of the intermediate observation

The remainder can be bounded without an unproved uniform cluster expansion.

Let \(m=k+1\) be the number of intermediate blocks and \(Z_1=Z(1;0,0)\). At \(z=1\), the Gaussian weight relative to the maximal retained value is at most one. In the isolated original finite-volume law, the probability that all \(A m\) retained intermediate spins are plus is at least \(\varepsilon^{A m}\). Thus
\[
 1\le Z_1\le \varepsilon^{-A m}.
 \tag{GO18}
\]
All zero-source coefficients of \(Z\) are positive, and every nonconstant exponent is at least one. Therefore
\[
 Z(z)\le1+Z_1 z,\qquad 0\le z\le1.
\]

For any retained intermediate configuration, the normalized endpoint source factor is a ratio of original endpoint partition sums with a bounded observable \(g_t(F)\in[-1,1]\). Its first derivative in either endpoint source has absolute value at most twice its zero-source coefficient; the mixed derivative costs at most four. Hence the sums of absolute coefficients of \(Z_-\), \(Z_+\), and \(Z_{-+}\) are at most \(2Z_1,2Z_1,4Z_1\), respectively. The sum of absolute coefficients of \(N\) is at most \(8Z_1^2\). Combining this with the exponent separation in Section 4 gives
\[
 |N(z)-C_kz^{2k}|
       \le8\varepsilon^{-2A m}z^{2k+\eta_*},
       \qquad 0\le z\le1.
 \tag{GO19}
\]

Choose
\[
 z_*=\min\left\{\varepsilon^{A m},
       \left(\frac{\Gamma_k\varepsilon^{2A m}}{16}\right)^{1/\eta_*}
                    \right\}>0,\qquad
 H=F^++\frac t\delta\log(z_*^{-1}),\qquad
 c_*=\frac{\Gamma_k z_*^{2k}}8>0.
 \tag{GO20}
\]
Then \(Z(z_*)\le2\), \(N(z_*)\ge\Gamma_k z_*^{2k}/2\), and
\[
 \mathcal C_k(H)\ge c_*.
 \tag{GO21}
\]
These are finite values, specified entirely by the original model, block map, and noise variance. The generalized-power expansion has therefore supplied a concrete inequality, not only a nonvanishing asymptotic.

## 6. Replace the pinned latent shell by finite noisy observations

Let \(V\) be any finite observation set containing \(I_k\cup S_k\) and excluding the two endpoints. Additional coordinates in \(V\) may be arbitrary.

Before observing \(Y_{S_k}\), the original finite-energy bound gives, uniformly in all the other observations,
\[
 P(F_{S_k}=F^+\mid Y_{V\setminus S_k})
       \ge\varepsilon^{A s}.
\]
Indeed all those other observables depend on original spins outside the shell blocks, and prescribing the retained shell spins costs at most the displayed finite-energy factor.

If every shell observation satisfies \(y_j\ge H_S\ge F^+\), the likelihood of any nonmaximal shell record relative to the maximal one is at most
\[
 \exp[-\delta(H_S-F^+)/t].
\]
At least one scalar gap is at least \(\delta\), and every other gap is nonnegative. Thus
\[
 P(F_{S_k}\ne F^+\mid Y_V=y_V)
 \le\varepsilon^{-A s}
               \exp[-\delta(H_S-F^+)/t].
 \tag{GO22}
\]
This estimate is uniform in the unrestrained additional observations.

On the event \(F_{S_k}=F^+\), original nearest-neighbor separation makes the endpoint law exactly the isolated corridor law with the specified intermediate observations. Mixture with the remaining shell records changes the expectation of any function bounded by one by at most twice the bad-shell probability. It changes a covariance of two such functions by at most six times that probability.

Choose
\[
 H_S=F^++\frac t\delta
           \left[A s\log(\varepsilon^{-1})+\log(24/c_*)\right].
 \tag{GO23}
\]
Then this covariance error is at most \(c_*/4\).

It remains to give the intermediate observations positive width. For any conditional expectation under the isolated finite Gaussian experiment,
\[
 \partial_{y_i}E[G\mid Y_{I_k}=y]
           =t^{-1}\operatorname{Cov}(G,F_i\mid Y_{I_k}=y).
\]
Since \(|F_i|\le K\) and the endpoint probes are bounded by one, each derivative of their covariance has absolute value at most \(3K/t\). Let
\[
 \eta=\min\left\{1,\frac{\sqrt t}{2},
                       \frac{t c_*}{24K m}\right\}>0.
 \tag{GO24}
\]
Define the finite-observation cylinder
\[
 \mathcal O_k=
 \{\,|Y_i-H|\le\eta\text{ for }i\in I_k\,\}
 \cap
 \{\,H_S\le Y_j\le H_S+\eta\text{ for }j\in S_k\,\}.
 \tag{GO25}
\]
The isolated covariance changes by at most \(c_*/8\) on this cylinder. Together with GO21--GO23 this proves, for every additional finite conditioning set \(V\) as above,
\[
 \boxed{\quad
 \operatorname{Cov}\big(\tanh Y_{e_2},
                  \tanh Y_{ke_1+e_2}\mid Y_V\big)
       \ge c_*/2
            \quad\text{on }\mathcal O_k.
 \quad}
 \tag{GO26}
\]
The extra observations in \(V\setminus(I_k\cup S_k)\) are unrestricted. The finite pinned-shell approximation is uniform in them.

The observation cylinder has an explicit positive probability. Every latent scalar has absolute value at most \(K\), so every Gaussian mixture component supplies the same lower density bound on the displayed intervals:
\[
 P(\mathcal O_k)\ge \pi_k:=
 \frac{(2\eta)^m\eta^s}{(2\pi t)^{(m+s)/2}}
 \exp\left\{-\frac{
       m(|H|+\eta+K)^2+s(|H_S|+\eta+K)^2}{2t}\right\}>0.
 \tag{GO27}
\]

For bounded endpoint probes, Pinsker's inequality gives
\[
 I(Y_{e_2};Y_{ke_1+e_2}\mid Y_V)
 \ge \frac{\pi_k c_*^2}{8}>0.
 \tag{GO28}
\]
All quantities in GO28 refer to the actual Gaussian-observed original field. No exact noisy observation is assigned positive mass; GO25 is a genuine positive-measure cylinder.

## 7. Every prescribed complete interaction range has a positive error floor

Fix an integer range \(r\ge1\), and take the smallest odd \(k>r\):
\[
 k=2\left\lfloor\frac{r+1}{2}\right\rfloor+1,
 \qquad 3\le k\le r+2.
\]
Let
\[
 D=\{-r,\ldots,k+r\}^3,\qquad B=k+2r+1,\qquad
 V=D\setminus U_k.
 \tag{GO29}
\]
The whole capped corridor and its shell fit inside \(D\). The \(r\)-neighborhood of each endpoint lies in \(V\), and the endpoints are at distance \(k>r\).

For any proper range-\(r\) complete product-reference Gibbs specification, its endpoint conditional given \(Y_V\) factors. Tiling translates of \(D\) on the \(B\mathbb Z^3\) grid leaves every chosen endpoint pair surrounded by its finite collar. Distinct chosen pairs have separation exceeding \(r\). The finite entropy chain rule, product marginal decomposition, and convexity therefore give the MA7--MA8 inequality in this geometry:
\[
 \underline d(P^Y\Vert Q)
 :=\liminf_{n\to\infty}n^{-3}
           D(P^Y_{C_n}\Vert Q_{C_n})
 \ge B^{-3} I_{P^Y}(Y_{e_2};Y_{ke_1+e_2}\mid Y_V).
\]
If a finite relative entropy is infinite, the bound is immediate. Otherwise the reference's almost-sure conditional product identity transfers to the actual finite conditioning records by absolute continuity. No conditional entropy of an infinite exterior is used.

Combining this with GO28 yields
\[
 \boxed{\qquad
 \underline d(P^Y\Vert Q)\ge
             \frac{\pi_k c_*^2}{8(k+2r+1)^3}>0.
 \qquad}
 \tag{GO30}
\]
It is uniform over all interaction strengths and all Gibbs phases. Whenever the specific relative entropy exists, GO30 is its lower bound. For bounded finite-range interactions relative to a Gaussian-confining positive reference, with integrable one-site log reference, the usual finite-boundary comparison gives that limit exactly as in SI and MA.

In particular \(P^Y\) itself cannot have any finite interaction-range scalar Gibbs or positive Markov specification: taking \(Q=P^Y\) would give zero on the left and a strictly positive right side.

The constants need not be useful numerically, but the range dependence can be made explicit at fixed block map and fixed \(t>0\). From the displayed formulas,
\[
 -\log\Gamma_k=O_{L,t}(k+1),\quad
 -\log z_*=O_{L,t}(k+1),\quad
 -\log c_*=O_{L,t}((k+1)^2),
\]
where in the fine-skeleton case the constants also depend on the fixed initial side \(l\). Therefore \(H=O(k+1)\), \(H_S=O((k+1)^2)\), and \(-\log\eta=O((k+1)^2)\). Since \(m,s=O(k+1)\), GO27 implies
\[
 \underline d(P^Y\Vert Q)
   \ge \exp[-C_{F,t}(r+1)^5]
 \tag{GO31}
\]
for a finite constant \(C_{F,t}\) computable from GO1, GO7, GO17, and GO20--GO27. Increasing it handles the finitely many small values of \(r\). In particular an entropy-density accuracy \(\epsilon\downarrow0\) at a fixed block map and fixed noise requires
\[
 r+1\ge
    [\,C_{F,t}^{-1}\log(1/\epsilon)\,]^{1/5}.
 \tag{GO32}
\]
This fifth-root logarithmic necessary bound is deliberately conservative and is not asserted optimal. Its rare-event constants deteriorate with block scale and with noise. No uniform large-noise, growing-block, or macroscopic physical-range conclusion follows.

## 8. Compatible finite-range upper approximations

The observation still has the SI finite-range approximants. Each of the three maps is a local function of original spins in a block, and its variance is at most one: the two predictors are conditional expectations of \(M_{B_L}/s_L\), while the raw magnetization map has variance exactly one.

Thus the original boundary information argument and the independent Gaussian conditional-entropy bound give complete finite-range Gibbs interactions of range at most \(2R\) with
\[
 d(P^Y\Vert Q^{(R)})
 \le \min\left\{\frac12\log(1+t^{-1}),
                  \frac{6L^2\log2}{R+1}\right\}.
 \tag{GO33}
\]
The one-site reference is the actual chosen block map plus Gaussian noise under an isolated free-boundary original block. Original crossing-energy comparison gives the same bounded conditional-factor ratio as SI17--SI18; the normalized directed factors and their Gibbs realization then apply without changing the map or the original couplings.

The new lower bound therefore rules out exact finite-range scalar closure and zero error at a prescribed range. It does not rule out arbitrarily accurate range-growing approximations. As before, an entropy-density upper bound alone does not give source preservation on a growing physical window.

**Corollary for the original exact Gaussian RG.** At each fixed block size \(L\ge2\) and each finite level with positive noise variance, the actual raw Gaussian output law in GF has a positive range-\(r\) floor GO30 for every prescribed \(r\). Thus the exact block-sum Gaussian map does not close inside any class of complete scalar actions of a prescribed finite interaction range. This conclusion concerns the actual original-spin marginal, irrespective of which exact expression is used for its action. It does not assert a floor uniform along a growing-block or decreasing-noise RG sequence.

For the fine-skeleton predictor row, the result applies to the additive predictor before rounding. A local stochastic evolution can still generate a field whose equal-time scalar prior has infinite interaction range; no dynamic locality claim is contradicted.

The HM fiber theorem for rounded scalar and RC decoder-mean readouts, by itself, does not provide the two-defect equality GO3 or the exponent separation required by this Gaussian calculation. The all-ranges conclusion is not inferred for those rounded maps.

## 9. Scope and input record

The new result is an actual original-model Gaussian-observation obstruction, with a finite positive-probability information witness and a uniform-over-strength entropy floor for every prescribed range. Its proof retains all block energies, all endpoint factors, and every Gaussian quadratic term.

It does not prove non-quasilocality, failure of summable interactions, or failure of a local augmented state. The displayed positive covariance does not establish failure of MTP2. It also does not improve the original conformal-limit, pure-power normalization, or reflection-positivity goals.

Inputs and new derivations:

1. [mean-prior-spatial-obstruction.md](mean-prior-spatial-obstruction.md), MP3--MP6, MP10--MP18, and MP31: the actual retained mean, finite-energy bound, eligible original defects, finite shell isolation, and strict original endpoint response. The present proof changes the geometry and treats the full Gaussian likelihood; it does not reuse an exact second-level noisy pinning assertion.
2. [hierarchical-mean-spatial-obstruction.md](hierarchical-mean-spatial-obstruction.md): fine-skeleton geometry and the distinction between an exact predictor and the actual rounded scalar/RC readout. Only the exact predictor's original conditional structure is used in the main theorem.
3. [mean-action-entropy-obstruction.md](mean-action-entropy-obstruction.md), MA2--MA11: the finite-collar packing inequality and the entropy-density interpretation. GO29 records the geometry needed for the new capped corridor.
4. [spatial-information-localization.md](spatial-information-localization.md), SI10--SI22: the compatible finite-range upper approximation and its complete action.
5. [gaussian-block-renormalization.md](gaussian-block-renormalization.md) and [noise-adapted-source-renormalization.md](noise-adapted-source-renormalization.md): the exact raw block-magnetization Gaussian family and the variable-noise RG scope.
6. Original ferromagnetic association is the finite Ising input cited in MP from the Fortuin--Kasteleyn--Ginibre paper. Every use here is on an original finite endpoint or omitted-interior Ising graph with real one-site fields. No Gaussian-conditioned posterior is assumed ferromagnetic.

The finite generalized-power cancellation, capped coefficient, its positive transverse mode, the quantitative remainder, finite noisy-shell replacement, positive-measure information witness, and noisy entropy floor are the new forward derivations in this note. All graph-expansion and entropy steps needed for them are proved above; no numerical experiment or independent audit was performed.

