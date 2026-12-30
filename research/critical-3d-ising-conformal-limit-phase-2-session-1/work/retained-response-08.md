# Exact contact transport and relative non-Gaussian budgets under actual local integration

Date: 2026-10-27 (America/Los_Angeles). Phase 2, session 1, ninth natural exploration batch. Author derivation; independent review is pending. The complete root AGENTS.md and unit ENTRY.md were reread. The model is the prescribed infinite free critical nearest-neighbor Ising state on \(\mathbb Z^3\). Only this new manuscript is written; no numerical search or independent audit is used.

## 1. Main conclusions

The actual checkerboard integration preserves every mixed cumulant whose eliminated sites occur at most once. Its entire change in the fourth tensor is therefore supported on contact diagonals. The same observation has an exact, arbitrary-depth version for the nested separator heat baths: when each terminal interior contains at most one marked insertion, even predictors taken at different intermediate scales have exactly the original joint moments and cumulants.

There are quantitative consequences for the full source defect, as well as for its positive marked part.

**Checkerboard fourth defect.** Let \(w\ge0\) be summable, put
\[
 X=\sum_iw_i\sigma_i,\qquad
 g_i=E[X\sigma_i],\qquad S=EX^2,\qquad
 A_{\rm ct}(w)=\sum_i(w_ig_i)^2.
 \tag{DT1}
\]
Let \(\mathcal O\) retain the odd sublattice and \(M=E[X\mid\mathcal O]\). Then
\[
 \boxed{
 |\kappa_4(X)-\kappa_4(M)|
 \le C_{\beta_c} A_{\rm ct}(w).
 }
 \tag{DT2}
\]
This is an original-covariance source budget. The predictor's fourth tensor is not presumed nonpositive on its contact diagonals.

For a fixed positive Poisson profile at radius \(R\), normalized by its actual variance, the already proved one-mark envelope gives
\[
 |\kappa_4(X)-\kappa_4(M)|\le C R^{-3}.
 \tag{DT3}
\]
For a fixed nonzero nonnegative smooth compact profile, the elementary infrared and variance inputs give the bound \(C R^{-7/3}\). Relative to the original Binder defect \(B_R=-\kappa_4(X)\), both errors vanish along the full real tail, using the existing
\[
 \inf_c R^{3/4}\log(2+R) B_{R,c}\longrightarrow\infty.
 \tag{DT4}
\]

**Compensated pressure.** At variance one define
\[
 H_Y(t)=\tfrac12t^2\operatorname{Var}Y-\log Ee^{tY}.
 \tag{DT5}
\]
For the same checkerboard predictor, a quantitative local even-observable estimate gives
\[
 |H_X(t)-H_M(t)|
 \le C_f\,\frac{R^2}{v_{R,c}}\,
                t^4e^{(1+q_R/2)t^2},\qquad t\in\mathbb R,
 \tag{DT6}
\]
where \(v_{R,c}\) is the variance of the unnormalized source and
\(q_R=\sum_{i\ {\rm even}}w_i^2=O(R^{-4/3})\).
In particular, the relative error is
\(O_T(R^{-7/3}/B_{R,c})\) on any fixed strength window, including its fourth-order limit at zero. A growing window
\(|t|\le\sqrt{\alpha\log R}\) is also paid for every fixed \(\alpha<19/12\).
The original source supplies the positive denominator; no Lee--Yang property is assigned to \(M\).

**Positive marked budget at any nested depth.** For any nested sequence of separator grids ending at block side \(m\), all choices of the four intermediate predictor levels preserve the original fourth tensor exactly outside terminal-cell collisions. For the normalized Poisson source, the lost original positive mass is at most
\[
 C_s(1+m)^3R^{-3}.
 \tag{DT7}
\]
Thus the exactly preserved positive part contains \(1-o(1)\) of the original fourth budget whenever
\[
 m=O\!\left(R^{3/4}/[\log(2+R)]^{1/3}\right).
 \tag{DT8}
\]
For compact profiles the corresponding elementary bound is
\(C_f(1+m)^3R^{-7/3}\), sufficient at
\(m=O(R^{19/36}/[\log(2+R)]^{1/3})\), and in particular at \(m\asymp R^{1/2}\).
There is no factor counting the intermediate scales.

The positive marked statement is not a claim about the complete coarse predictor cumulant: additional, possibly signed contact terms remain inside a terminal interior. Section 8 records the smaller window in which the complete predictor pressure and Mellin budgets are controlled using the newly published uniform-fiber input.

**A directional ultraviolet statement.** The eliminated centered residual \(r=X-M\) satisfies, at every real strength,
\[
 \boxed{
 H_r(t)\le
 \bar v\sum_{i\ {\rm even}}
       \left\{\tfrac12t^2w_i^2-\log\cosh(tw_i)\right\},
 \qquad
 \bar v=E\,\operatorname{sech}^2H_0.
 }
 \tag{DT9}
\]
Thus its positive compensated-pressure and positive Mellin budgets are bounded by explicit single-site budgets. Random conditional variance can decrease this deficit; it cannot evade the upper bound. This is stronger in direction than merely knowing that the ultraviolet fluctuation tends to an independent white noise.

## 2. Sources and the distinction from the existing results

The following are adopted results, not new claims of this manuscript.

1. Session 2, [checkerboard-noise.md](https://github.com/TheorySwampland/ising-model-cache/blob/c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/checkerboard-noise.md), fetched blob 00eab15265aeb2b34fc650e7377b71e7638e280f, was read in full. It owns the exact conditional Bernoulli product, local retained action, conditional Hoeffding estimate, qualitative stable white-noise limit, leading quadratic source correction, and the source-dependent reconstruction estimates (CB3)--(CB32).
2. Session 2, [retained-entropy-flow.md](https://github.com/TheorySwampland/ising-model-cache/blob/c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/retained-entropy-flow.md), fetched blob 9c159bf8c4471358c13495069e752ba35c55bc10, was read in full. Its (EF13)--(EF17) provide the exact separator-only product kernels, their nesting, and locality; (EF33)--(EF34) already prove entropy telescoping. The present marked-cumulant identity is a different consequence of these actual kernels.
3. During this batch, the parallel session-2 [uniform-fiber-source.md](https://github.com/TheorySwampland/ising-model-cache/blob/6dac6b3e2dbe314e1fee6ca8ca0a2b71496d0434/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/uniform-fiber-source.md), blob 62a734213f75a7a5557aa0cb9da791eac0f5d11d, was read in full. Section 8 below adopts its (UF5)--(UF7) and exact nesting. The all-record bound there is already paid from Ding--Song--Sun on ordinary finite separator interiors. It is not extended to a hard-moment fiber.
4. The actual variance lower bound \(v_{R,c}\ge c_fR^{13/3}\), original positive-source sub-Gaussian bound, and profile Binder growth are the existing same-unit [normalization-05.md](https://github.com/TheorySwampland/ising-model-cache/blob/c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/normalization-05.md), (T43)--(T46), and [normalization-06.md](https://github.com/TheorySwampland/ising-model-cache/blob/c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/normalization-06.md), §10, (NG13). The underlying Gaussian Binder growth remains a frozen Phase-1 input at ad44e35149b82033b1705c47aabe30227b469c73.
5. The Poisson estimate \(\nu_i=w_ig_i\le C_sR^{-3}p((i-c)/R)\) is the existing [symmetry-07.md](https://github.com/TheorySwampland/ising-model-cache/blob/c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/symmetry-07.md), (FJ3), with its stated earlier provenance. That input section and its near-collision argument (FJ26)--(FJ28) were read. The collision-volume mechanism and its Poisson exponent are not newly attributed here; their application to exact arbitrary-depth predictor transport is the increment.
6. The scalar Lee--Yang representation used below is the existing normalization-03, (M9), and [normalization-07.md](https://github.com/TheorySwampland/ising-model-cache/blob/c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/normalization-07.md), §§3--4, (RS15)--(RS19). The adopted sections were read. The general conditional-projection fourth compensation with constant \(512e\) is normalization-05, (T28); its proof section was read.
7. For the elementary local-observable bound in Section 3, the standard double-current switching identity is used. The primary source directly read is Duminil-Copin, Goswami and Raoufi, [Exponential Decay of Truncated Correlations for the Ising Model in any Dimension for all but the Critical Temperature](https://doi.org/10.1007/s00220-019-03633-y), Communications in Mathematical Physics 374 (2020), §2.2, proof of Lemma 1.2. Only the finite-current identity and its component decomposition are used. Neither its ordered-phase exponential-decay theorem nor any critical mixing rate is assumed. The two-cross-factor bound needed here is derived below by retaining the complementary correlation in that decomposition.

All expectations and all predictors below use the same original measure. No independent-cell replacement of the zero-source law is made.

## 3. A local even-observable bound with two cross correlations

### 3.1 Finite zero-field current argument

Work first on a finite free ferromagnetic pair graph. Write
\(G(a,b)=\langle\sigma_a\sigma_b\rangle\). For disjoint sets \(U,V\), define
\[
 L(U,V)=\sum_{u\in U,\ v\in V}G(u,v).
 \tag{DT10}
\]
If both sets have odd cardinality, the free Edwards--Sokal representation gives
\[
 0\le\langle\sigma_U\sigma_V\rangle\le L(U,V).
 \tag{DT11}
\]
Indeed the event that every FK cluster contains an even number of \(U\cup V\) marks requires some cluster to join a \(U\) mark to a \(V\) mark. A union bound gives (DT11).

For disjoint sets \(A,B\) of positive even cardinality, one has
\[
 \boxed{
 0\le\operatorname{Cov}(\sigma_A,\sigma_B)
 \le
 \sum_{\substack{A'\subset A,\ |A'|\ {\rm odd}\\
                 B'\subset B,\ |B'|\ {\rm odd}}}
 L(A',B')L(A\setminus A',B\setminus B').
 }
 \tag{DT12}
\]
Here is the complete component argument. Let \(Z_G(C)\) be the current partition sum with source set \(C\). Switching writes the covariance as the double-current weight, divided by \(Z_G(\varnothing)^2\), with sources \(A\cup B,\varnothing\), restricted to the event that some component contains an odd number of \(B\) marks.

Such a component \(C\) has \(A'=A\cap C\) and \(B'=B\cap C\) both odd. For fixed \(A',B',C\), all current edges leaving \(C\) have weight zero in both currents. The sum factors into an inside component weight and
\[
 Z_{G\setminus C}\bigl((A\setminus A')\cup(B\setminus B')\bigr)
 Z_{G\setminus C}(\varnothing).
 \tag{DT13}
\]
Both complementary mark sets are odd. Dividing their correlation by the free partition sum, applying (DT11) on \(G\setminus C\), and then restoring zero-field edges by GKS bounds it by
\(L(A\setminus A',B\setminus B')\) in the full graph.

After this replacement the sum of the remaining inside-component and sourceless-outside weights, over the permitted \(C\)'s, is at most
\[
 Z_G(A'\cup B')Z_G(\varnothing).
 \tag{DT14}
\]
It is a subset of the full double-current sum with those sources; the condition that the source-containing component avoid the other marks only restricts it. Applying (DT11) once more gives \(L(A',B')\). Finally sum over odd \(A',B'\). Every original bad component is covered, and all weights are positive. This proves (DT12).

The point of (DT12) is that the complementary correlation was retained instead of bounded by one. It supplies a second cross correlation. This derivation makes no claim of historical priority for the resulting local estimate.

### 3.2 The checkerboard local functions

Let
\[
 E=\{x:x_1+x_2+x_3\ {\rm even}\},\qquad O=\mathbb Z^3\setminus E,
\]
and for \(i\in E\) set
\[
 H_i=\beta_c\sum_{a:a\sim i}\sigma_a,\quad
 m_i=\tanh H_i,\quad v_i=1-m_i^2,\quad b_i=m_iv_i.
 \tag{DT15}
\]
The functions \(v_i\) and \(b_i\) are respectively even and odd functions of at most six neighboring spins, bounded in absolute value by one.

Expand a local function in its finite Walsh basis. An even function has only even-cardinality monomials; an odd function has only odd-cardinality monomials. Every coefficient has absolute value at most its supremum norm. Applying (DT12) to disjoint even monomials, and (DT11) to odd monomials, gives constants depending only on the fixed local degree and coupling.

To express their bounds using the original sites rather than their neighbors, use GKS:
\[
 G(i,j)\ge G(i,a)G(a,j),\qquad
 G(i,a)\ge\tanh\beta_c\quad(a\sim i).
 \tag{DT16}
\]
Thus moving either endpoint by one edge changes the needed upper bound by only a fixed factor.

The resulting bounds are
\[
 \begin{aligned}
 |\operatorname{Cov}(v_i,v_j)|&\le C_{\beta_c}G(i,j)^2,\\
 |E[b_i\sigma_j]|&\le C_{\beta_c}G(i,j),\\
 |\operatorname{Cov}(v_i,\sigma_j\sigma_k)|
      &\le C_{\beta_c}G(i,j)G(i,k)\qquad(j\ne k).
 \end{aligned}
 \tag{DT17}
\]
For the last inequality, take \(B=\{j,k\}\) in (DT12). Each odd subset of \(B\) is a singleton, so the two factors join one local mark to \(j\) and another to \(k\). Equation (DT16) gives the displayed product.

For completeness, overlaps do not require an unproved disjoint-set extension. If \(j\) belongs to a local Walsh monomial \(A\), then
\(\sigma_A\sigma_j\sigma_k=\sigma_{(A\setminus\{j\})\triangle\{k\}}\).
If \(k\notin A\), the remaining local set is odd, and (DT11) bounds its correlation with \(k\) by \(C G(i,k)\). The subtracted term is at most \(G(j,k)\le C G(i,k)\). Since \(j\sim i\), \(G(i,j)\) is bounded below, giving the required product. If both marks are local, boundedness and (DT16) suffice. For the first line, overlapping neighbor sets give a path of length at most two between \(i,j\), so the same boundedness argument applies. The second line is handled in the same way.

All these finite-graph inequalities pass through the free exhaustion. The original infrared bound then gives
\[
 |\operatorname{Cov}(v_i,v_j)|
       \le C(1+|i-j|)^{-2},\qquad
 |E[b_i b_j]|\le C(1+|i-j|)^{-1}.
 \tag{DT18}
\]
The second estimate follows directly from the odd Walsh expansion and (DT11). No boundary-uniform critical mixing estimate has been used.

## 4. Exact fourth transport and the original-covariance contact bound

### 4.1 Conditional cumulants

The existing checkerboard product law is
\[
 \mu(d\sigma_E\mid\mathcal O)
 =\bigotimes_{i\in E}\frac{e^{H_i\sigma_i}}{2\cosh H_i}.
 \tag{DT19}
\]
Define the actual local predictor field by
\[
 \phi_i=
 \begin{cases}
   \sigma_i,&i\in O,\\
   m_i,&i\in E.
 \end{cases}
 \qquad M=\sum_iw_i\phi_i,\qquad r=X-M.
 \tag{DT20}
\]
The conditional mean of \(r\) is zero. Its second, third and fourth conditional cumulants are exactly
\[
 V=\sum_{i\in E}w_i^2v_i,\qquad
 T=-2\sum_{i\in E}w_i^3m_iv_i,\qquad
 C=-2\sum_{i\in E}w_i^4v_i(1-3m_i^2).
 \tag{DT21}
\]
Expanding \(X=M+r\), conditioning, and subtracting three times its variance squared gives
\[
 \boxed{
 \kappa_4(X)-\kappa_4(M)
 =6\operatorname{Cov}(M^2,V)+4E[MT]+EC+3\operatorname{Var}V.
 }
 \tag{DT22}
\]
In particular the variance-mixture term has the explicit positive sign \(3\operatorname{Var}V\). Dropping it, or declaring the other terms to have that sign, would change the identity.

The full mixed version is also exact. For sources \(w^{(1)},\ldots,w^{(4)}\), let \(M_a=E[X_a\mid\mathcal O]\) and let
\[
 \begin{aligned}
 V_{ab}&=\sum_{i\in E}w_i^{(a)}w_i^{(b)}v_i,\\
 T_{abc}&=-2\sum_{i\in E}
       w_i^{(a)}w_i^{(b)}w_i^{(c)}m_iv_i,\\
 C_{1234}&=-2\sum_{i\in E}
       \prod_{a=1}^4 w_i^{(a)}\,v_i(1-3m_i^2).
 \end{aligned}
\]
Since all conditional means and original means are centered,
\[
 \begin{aligned}
 &\kappa_4(X_1,X_2,X_3,X_4)
       -\kappa_4(M_1,M_2,M_3,M_4)\\
 &\quad=
 \sum_{\{a,b\}\subset\{1,2,3,4\}}
       \operatorname{Cov}(M_cM_d,V_{ab})
 +\sum_{a=1}^4 E[M_aT_{\{1,2,3,4\}\setminus\{a\}}]\\
 &\qquad\quad+
 \sum_{\{ab\}\{cd\}}
       \operatorname{Cov}(V_{ab},V_{cd})
 +E C_{1234}.
 \end{aligned}
 \tag{DT23}
\]
In the first sum \(c,d\) are the complementary indices; the last sum runs over the three pairings. This formula keeps all shared observation and variance correlations.

### 4.2 Exact tensor preservation away from eliminated contacts

If a list of marks \(x_1,\ldots,x_n\) contains no repeated even site, (DT19) gives
\[
 E\!\left[\prod_{a=1}^n\sigma_{x_a}\,\middle|\,\mathcal O\right]
       =\prod_{a=1}^n\phi_{x_a}.
 \tag{DT24}
\]
Odd marks may repeat: they are already measurable in \(\mathcal O\).
The same property holds for every sublist. The moment-partition formula for cumulants therefore gives
\[
 \boxed{
 \kappa(\sigma_{x_1},\ldots,\sigma_{x_n})
       =\kappa(\phi_{x_1},\ldots,\phi_{x_n})
 \quad\text{when no even site is repeated}.
 }
 \tag{DT25}
\]
This is an exact finite-mesh identity at every order. In particular, the nonpositive original fourth Ursell tensor is inherited pointwise on that sector.

For arbitrary source profiles whose eliminated-site supports are pairwise disjoint, the mixed moment and mixed cumulant with one insertion from each profile are also exactly preserved. The profiles can have different radii and locations. Repeated insertions of one profile need not satisfy the disjointness condition; no equality of the complete joint source laws follows.

### 4.3 Proof of the contact budget

For \(j\ne k\), conditioning in (DT24) and using that \(v_i\) is retained give
\[
 \operatorname{Cov}(v_i,\phi_j\phi_k)
       =\operatorname{Cov}(v_i,\sigma_j\sigma_k).
 \tag{DT26}
\]
For \(j=k\), the covariance is zero if \(j\in O\), and equals
\(-\operatorname{Cov}(v_i,v_j)\) if \(j\in E\), because \(\phi_j^2=1-v_j\).
Consequently (DT17), with \(w\ge0\), gives
\[
 |\operatorname{Cov}(v_i,M^2)|\le C_{\beta_c}g_i^2,
 \qquad
 |\operatorname{Cov}(M^2,V)|
       \le C_{\beta_c}\sum_{i\in E}w_i^2g_i^2.
 \tag{DT27}
\]

The odd local observable \(b_i\) is retained, so
\(E[M b_i]=E[X b_i]\). The second line of (DT17) and
\(g_i\ge w_i\) give
\[
 |E[MT]|\le C_{\beta_c}\sum_{i\in E}w_i^3g_i
                \le C_{\beta_c}A_{\rm ct}(w).
 \tag{DT28}
\]
The conditional fourth cumulant in (DT21) has absolute value at most
\(2\sum_{i\in E}w_i^4\), also bounded by \(2A_{\rm ct}(w)\).
Finally,
\[
 \begin{aligned}
 \operatorname{Var}V
 &\le C_{\beta_c}\sum_{i,j\in E}w_i^2w_j^2G(i,j)^2\\
 &\le C_{\beta_c}\sum_{i\in E}
        w_i^2\left(\sum_jw_jG(i,j)\right)^2
 \le C_{\beta_c}A_{\rm ct}(w).
 \end{aligned}
 \tag{DT29}
\]
Insert (DT27)--(DT29) into (DT22). This proves (DT2), with no presumed sign of its left-hand difference.

The proof was written for finite sources. Absolute summability, bounded spins, and the bounded local predictor allow source truncation in every fourth moment and in the displayed nonnegative sums. This proves the stated infinite-source result.

## 5. Actual profile rates and compensated pressure

Fix a nonzero nonnegative smooth compact profile, or
\(f(u)=(1+|u|^2)^{-s}\), \(2<s<5/2\), and write
\[
 f_i=f((i-c)/R),\quad
 v_{R,c}=E\left(\sum_i f_i\sigma_i\right)^2,\quad
 w_i=v_{R,c}^{-1/2}f_i,\quad EX^2=1.
 \tag{DT30}
\]
All constants below are uniform in the real center \(c\).

### 5.1 Fourth error at its original non-Gaussian scale

The original infrared convolution bound and variance lower bound give
\[
 \sup_i\sum_jf_jG(i,j)\le C_fR^2,\qquad
 v_{R,c}\ge c_fR^{13/3}.
 \tag{DT31}
\]
Since \(\sum_iw_ig_i=1\),
\[
 A_{\rm ct}(w)
 \le\sup_i(w_ig_i)
 \le C_f R^2/v_{R,c}
 \le C_fR^{-7/3}.
 \tag{DT32}
\]
For Poisson profiles, the stronger existing (FJ3) instead yields
\[
 A_{\rm ct}(w)\le C_sR^{-3}.
 \tag{DT33}
\]
Thus the actual unrescaled predictor fourth defect obeys
\[
 \left|\frac{-\kappa_4(M)}{B_{R,c}}-1\right|
 \le
 \begin{cases}
 C_sR^{-3}/B_{R,c}
       =o(R^{-9/4}\log(2+R)),&\text{Poisson},\\
 C_fR^{-7/3}/B_{R,c}
       =o(R^{-19/12}\log(2+R)),&\text{compact}.
 \end{cases}
 \tag{DT34}
\]
In particular it is positive for all sufficiently large \(R\).

The exact variance loss is
\[
 1-EM^2=EV=\bar v\sum_{i\in E}w_i^2=O(R^{-4/3}).
 \tag{DT35}
\]
If \(M\) is subsequently normalized by its own variance, its Binder ratio has an additional relative \(O(R^{-4/3})\) change. The sharper fourth-error powers in (DT34) concern the original source normalization, as stated.

### 5.2 Quantitative variance-density averaging

For sufficiently decaying fixed smooth \(h\), elementary inner/outer splitting gives
\[
 \sum_{i,j}|h((i-c)/R)h((j-c)/R)|
          (1+|i-j|)^{-\alpha}
 \le C_h R^{6-\alpha},\qquad \alpha=1,2.
 \tag{DT36}
\]
For the inner sum split at distance \(R\); the near part uses the bounded profile and the kernel sum, and the far part uses \(R^{-\alpha}\sum|h|\).
Applying (DT18) to \(h=f^2\) gives
\[
 \|V-EV\|_2\le C_f v_{R,c}^{-1}R^2.
 \tag{DT37}
\]
At the volume square-root normalization, this proves the \(O(R^{-1})\) \(L^2\) variance-density rate that was not supplied by the qualitative mixing argument in (CB16).

### 5.3 A pressure estimate with fourth-order compensation

Put
\[
 q=\sum_{i\in E}w_i^2,\qquad d^2=EV,\qquad
 W(t)=\log E[e^{tr}\mid\mathcal O].
 \tag{DT38}
\]
The exact product formula and conditional Hoeffding give, for every real \(t\),
\[
 0\le W(t)\le qt^2/2,\qquad
 \left\|W(t)-\tfrac12d^2t^2\right\|_2
 \le C_f\left\{
     t^2\frac{R^2}{v_{R,c}}
       +|t|^3\frac{R^3}{v_{R,c}^{3/2}}\right\}.
 \tag{DT39}
\]
The second estimate is Taylor's formula for log cosh, whose third derivative is uniformly bounded, followed by (DT37). Since \(R/\sqrt{v_{R,c}}\le C_fR^{-7/6}\), its right side is at most
\[
 C_f\delta_R(t^2+|t|^3),\qquad
 \delta_R=R^2/v_{R,c}.
 \tag{DT40}
\]

The predictor is sub-Gaussian with proxy one by conditional Jensen. Thus, using
\(Z_X(t)=E e^{tM+W(t)}\), Cauchy--Schwarz gives
\[
 \left|Z_X(t)-e^{d^2t^2/2}Z_M(t)\right|
 \le C_f\delta_R(t^2+|t|^3)
                   e^{(1+q/2)t^2}.
 \tag{DT41}
\]
Both positive real partition functions in this comparison are at least one. Hence their logarithmic difference is bounded by the same expression.

To retain the fourth-order zero at small \(t\), use a fixed small complex disk. The analytic log-cosh expansion is valid uniformly when
\(|\operatorname{Im}(zw_i)|<\pi/4\), and gives the complex version of (DT39) on that disk. The proxy-one bounds on \(X,M\) provide a common disk on which \(Z_X,Z_M\) stay within \(1/2\) of one. Therefore
\[
 D(z)=\log Z_X(z)-\log Z_M(z)-d^2z^2/2
\]
is analytic there, with supremum \(C_f\delta_R\).
Spin flip makes \(D\) even, and the exact variance identity makes \(D''(0)=0\). Its constant term is also zero. Cauchy's coefficient estimate consequently gives
\(|D(t)|\le C_f\delta_R t^4\) on a smaller fixed disk.
Outside that disk, \((t^2+|t|^3)/t^4\) is bounded, so (DT41) proves (DT6) for all real \(t\).

For reference, the inherited scalar Lee--Yang representation at variance one gives
\[
 H_X(t)=\sum_j h(\lambda_jt^2),\qquad
 h(x)=x-\log(1+x),\quad
 2\sum_j\lambda_j\le1,\quad B_{R,c}=12\sum_j\lambda_j^2.
\]
A Gaussian factor, if present, cancels. Since
\(h(x)\ge x^2/[2(1+x)]\),
\[
 \boxed{
 H_X(t)\ge
 \frac{B_{R,c}t^4}{24(1+t^2/2)}.
 }
 \tag{DT42}
\]
This two-line consequence uses only the original source's representation.
Combining (DT6) and (DT42) yields
\[
 \sup_{0<|t|\le T}
 \left|\frac{H_M(t)}{H_X(t)}-1\right|
 \le C_f(1+T^2)e^{(1+q/2)T^2}
             \frac{R^2}{v_{R,c}B_{R,c}}.
 \tag{DT43}
\]
The ratio extends to \(t=0\) by fourth-order coefficients.
For fixed \(T\) this tends to zero with the rate stated after (DT6).
If \(T^2=\alpha\log R\), then \(qT^2\to0\), and (DT4), (DT31) pay every fixed \(\alpha<19/12\). This does not claim a relative bound uniform on the entire strength axis from (DT43).

## 6. What the ultraviolet noise can generate, and its quantitative separation

### 6.1 An all-strength one-sided deficit bound

The source residual \(r\) is symmetric under the original global spin flip. Its exact conditional pressure is
\[
 W(t)=\sum_{i\in E}
 \{\log\cosh(H_i+tw_i)-\log\cosh H_i-tw_im_i\}.
 \tag{DT44}
\]
The distribution of each \(H_i\) is symmetric. The elementary identity
\[
 \cosh(H+x)\cosh(H-x)=\cosh^2H+\sinh^2x
\]
therefore gives
\[
 EW(t)=\frac12\sum_{i\in E}
       E\log(1+v_i\sinh^2(tw_i)).
 \tag{DT45}
\]
For \(0\le v\le1\), concavity of \(\log\) implies
\[
 \log(1+vA)\ge v\log(1+A)\qquad(A\ge0).
 \tag{DT46}
\]
Apply it with \(A=\sinh^2(tw_i)\), use
\(\log(1+\sinh^2x)=2\log\cosh x\), and then apply Jensen to
\(\log E e^{W(t)}\). Since \(Er^2=\sum_{i\in E}w_i^2Ev_i\), this proves
\[
 H_r(t)
 \le\sum_{i\in E}Ev_i\,
       \{\tfrac12t^2w_i^2-\log\cosh(tw_i)\}.
 \tag{DT47}
\]
Translation invariance makes \(Ev_i=\bar v\), proving (DT9).
This calculation does not need a mixing estimate.

For a single symmetric spin,
\[
 0\le\tfrac12x^2-\log\cosh x\le x^4/12.
 \tag{DT48}
\]
For example, \(x-\tanh x=\int_0^x\tanh^2u\,du\le x^3/3\) for \(x\ge0\), and integration proves the upper bound. Consequently
\[
 [H_r(t)]_+\le\frac{\bar v t^4}{12}\sum_{i\in E}w_i^4,
 \qquad
 -\kappa_4(r)\le2\bar v\sum_{i\in E}w_i^4.
 \tag{DT49}
\]
The fourth inequality also follows directly from
\[
 \kappa_4(r)
 =-2\sum_{i\in E}w_i^4E[v_i(1-3m_i^2)]
       +3\operatorname{Var}V.
 \tag{DT50}
\]
It is an upper bound on the positive Ising-sign defect. It does not assert
\(\kappa_4(r)\le0\): random conditional variance contributes with the opposite sign.

The entire positive Mellin budget is similarly controlled. For \(2<p<4\), set
\[
 \mathfrak F_p^+(r)
 =c_p^{-1}\int_0^\infty[H_r(t)]_+t^{-p-1}\,dt,\qquad
 c_p=-\frac{\pi}{p\sin(\pi p/2)}>0.
 \tag{DT51}
\]
Integrating (DT47), and writing \(F_p(\sigma)\) for the known positive single-spin functional, gives
\[
 \boxed{
 \mathfrak F_p^+(r)
 \le \bar v\,F_p(\sigma)\sum_{i\in E}|w_i|^p.
 }
 \tag{DT52}
\]
This uses the whole strength axis. Absolute convergence near zero follows from symmetry and the fourth-order pressure expansion; at infinity the conditional sub-Gaussian bound supplies a quadratic ceiling.

For the variance-one profiles in (DT30), sampled \(L^p\) bounds and (DT31) show
\[
 \sum_i|w_i|^p\le C_{p,f}R^{3-13p/6}.
 \tag{DT53}
\]
The original scalar Lee--Yang sequence satisfies
\[
 F_p(X)=\sum_j\lambda_j^{p/2}
       \ge\left(\sum_j\lambda_j^2\right)^{p/4}
       =(B_{R,c}/12)^{p/4}.
 \tag{DT54}
\]
Thus, for each fixed \(2<p<4\),
\[
 \frac{\mathfrak F_p^+(r)}{F_p(X)}
 \le C_{p,f}R^{3-13p/6}B_{R,c}^{-p/4}
 =o\!\left(R^{3-95p/48}[\log(2+R)]^{p/4}\right)
 \longrightarrow0.
 \tag{DT55}
\]
The original positive non-Gaussian budget cannot be attributed to a positive defect generated by the removed ultraviolet residual. The statement does not add independent-source cumulants: \(M\) and \(r\) are dependent, and their mixed terms remain those in (DT22)--(DT23).

### 6.2 Quantitative stable independence, with the Gaussian cross term retained

For real summable coefficient sequences \(u\), write
\[
 r(u)=\sum_{i\in E}u_i(\sigma_i-m_i),\qquad
 \mathcal Q(u,u')=\bar v\sum_{i\in E}u_iu_i'.
 \tag{DT56}
\]
If \(\max_i|u_i|\) is sufficiently small, the conditional characteristic-function expansion and (DT17) give
\[
 \begin{aligned}
 &\left\|
 E[e^{ir(u)}\mid\mathcal O]
       -e^{-\mathcal Q(u,u)/2}\right\|_{L^1(\mu)}\\
 &\qquad\le C_{\beta_c}\left[
     \left\{\sum_{i,j\in E}u_i^2u_j^2G(i,j)^2\right\}^{1/2}
          +\sum_{i\in E}|u_i|^3\right]
 =:\mathfrak e(u).
 \end{aligned}
 \tag{DT57}
\]
To see this directly, use the analytic log cosh in
\(|\operatorname{Im}z|<\pi/4\). Its sum is
\(-\frac12\sum_i u_i^2v_i+O(\sum_i|u_i|^3)\).
The real part of this exact logarithm is nonpositive. The exponential is Lipschitz along the segment to its deterministic nonpositive quadratic comparison. The variance estimate in (DT17) then pays the \(L^1\) fluctuation of the quadratic sum.

For every \(\mathcal O\)-measurable \(A\) with \(|A|\le1\),
\[
 |E[Ae^{ir(u)}]-E[A]e^{-\mathcal Q(u,u)/2}|
       \le\mathfrak e(u).
 \tag{DT58}
\]
The bound is uniform over mesh-dependent retained observables. Its coefficient functional retains the actual source geometry; there is no dimension-dependent reconstruction constant.

For a fixed Schwartz ultraviolet test \(h\), put
\[
 u_i=R^{-3/2}h((i-c)/R),\qquad \Xi_R(h)=r(u).
 \tag{DT59}
\]
The infrared estimate and (DT36) yield
\[
 \mathfrak e(u)\le C_h(R^{-1}+R^{-3/2})=O_h(R^{-1}).
 \tag{DT60}
\]
The deterministic covariance \(\mathcal Q(u,u')\) converges to
\(\frac{\bar v}{2}\int hh'\), with the usual \(O(R^{-1})\) Riemann-sum bound for the profiles used here. Thus the qualitative stable white-noise separation in (CB19)--(CB22) has an explicit \(O(R^{-1})\) characteristic-functional error. This error is \(o(B_{R,c})\) by (DT4).

For the original macroscopic field rather than its predictor, a small cross covariance must be kept. Take the normalized coefficients \(w\) in (DT30), the ultraviolet coefficients \(u\) in (DT59), and fixed real \(s,t\). The exact decomposition
\[
 sX(w)+t\Xi_R(h)=sM(w)+r(sw+tu)
\]
and (DT57)--(DT58) give
\[
 \begin{aligned}
 E e^{isX(w)+it\Xi_R(h)}
 &=E e^{isM(w)}e^{-\mathcal Q(sw+tu,sw+tu)/2}
           +O_{s,t,f,h}(R^{-1})\\
 &=E e^{isX(w)}
   e^{-t^2\mathcal Q(u,u)/2-st\mathcal Q(w,u)}
           +O_{s,t,f,h}(R^{-1}).
 \end{aligned}
 \tag{DT61}
\]
For the second line, the macro-only error is
\(\mathfrak e(sw)=O_{s,f}(R^2/v_{R,c})\), which is smaller. The extra exponential factor is bounded on every fixed \(s,t\) set. Moreover
\[
 \operatorname{Cov}(X(w),\Xi_R(h))=\mathcal Q(w,u)
 \tag{DT62}
\]
exactly, by conditional centering. Equation (DT61) therefore preserves both the actual macroscopic marginal and its exact Gaussian cross-covariance counterterm.

The bound \(|\mathcal Q(w,u)|\le C R^{-2/3}\) is not known to be \(o(B_{R,c})\) from the adopted estimates. Discarding that term on the disappearing-defect scale would be unjustified. The valid independent Gaussian surrogate is the joint law
\((M(w)+Z(w),Z(u))\), with \(Z\) independent of the retained spins and covariance \(\mathcal Q\); its Gaussian cross term remains explicit.

The same expansions are uniform in a fixed small complex neighborhood of finitely many source parameters. Conditional Hoeffding and the original proxy-one source bounds keep all required partition functions uniformly nonzero on a smaller neighborhood. Taking logarithms and applying Cauchy estimates shows that every fixed mixed cumulant of total order at least three, involving at least one ultraviolet insertion, is \(O(R^{-1})=o(B_{R,c})\). This conclusion allows different fixed tests in the different slots. It is a response statement for the actual joint law, with its quadratic cross term separated, rather than a total-variation claim for the atomic ultraviolet law.

For the pure ultraviolet fourth cumulant, (DT50) is sharper:
\[
 |\kappa_4(\Xi_R(h))|=O_h(R^{-2}),\qquad
 [-\kappa_4(\Xi_R(h))]_+=O_h(R^{-3}).
 \tag{DT63}
\]
The \(R^{-2}\) term is the variance mixture; the on-site fourth contribution is \(O(R^{-3})\).

## 7. Exact mixed-scale transport and the positive off-cell budget

### 7.1 Different retained levels in different source slots

Use a common lattice origin and nested separator grids
\[
 1=m_0\mid m_1\mid\cdots\mid m_J=m.
 \tag{DT64}
\]
Let \(\mathcal S_{m_j}\) be the ordinary separator-only record of (EF12), and define
\[
 \phi_x^{(m_j)}=E[\sigma_x\mid\mathcal S_{m_j}].
 \tag{DT65}
\]
These are the actual conditional predictors. A terminal interior is
\(I_z=mz+\{1,\ldots,m-1\}^3\).

Choose any marks \(x_1,\ldots,x_n\) and any levels
\(j_1,\ldots,j_n\in\{0,\ldots,J\}\). Assume that each terminal interior contains at most one marked insertion; terminal-separator marks may repeat. Then
\[
 \boxed{
 E\prod_{a=1}^n\phi_{x_a}^{(m_{j_a})}
       =E\prod_{a=1}^n\sigma_{x_a},\qquad
 \kappa(\phi_{x_1}^{(m_{j_1})},\ldots,\phi_{x_n}^{(m_{j_n})})
       =\kappa(\sigma_{x_1},\ldots,\sigma_{x_n}).
 }
 \tag{DT66}
\]

To prove it, condition on the terminal record \(\mathcal S_m\). If \(x\) is in a terminal interior, the fine-grid predictor in (DT65) depends only on spins in that terminal interior and its fixed terminal boundary. This follows from the existing local finite-interior posterior: fine cells fit inside terminal cells because of (DT64). If \(x\in\Sigma_m\), all predictors in (DT65) equal \(\sigma_x\).

Distinct terminal interiors are independent given \(\mathcal S_m\). The product therefore factors conditionally, and the tower property gives
\[
 E[\phi_x^{(m_j)}\mid\mathcal S_m]
       =E[\sigma_x\mid\mathcal S_m]=\phi_x^{(m)}.
 \tag{DT67}
\]
The same conditional product is obtained from the original spins. This proves the moment equality. Every sublist satisfies the same geometric condition, so the cumulant equality follows. Neither proof counts the intermediate levels.

This also applies to sources whose supports occupy disjoint collections of terminal interiors, with arbitrary known coefficients and radii. It preserves mixed cumulants with one insertion from each such source. It does not cover a repeated insertion whose support collides with itself inside a terminal interior.

### 7.2 How much of the original fourth budget lies in that sector

Let
\[
 \mathscr D(i,j,k,l)=-\kappa_4(\sigma_i,\sigma_j,\sigma_k,\sigma_l)\ge0
\]
be the original fourth defect tensor. With the variance-one positive source \(w\), define
\[
 \nu_i=w_ig_i,\qquad \sum_i\nu_i=1,\qquad
 B_R=\sum_{i,j,k,l}w_iw_jw_kw_l\mathscr D(i,j,k,l).
 \tag{DT68}
\]
Let \(\mathcal C_m\) be the set of four-tuples for which some pair of marks lies in the same terminal interior. For any four choices of intermediate levels, (DT66) says that the retained and original tensors agree on \(\mathcal C_m^c\). Hence
\[
 \begin{aligned}
 \mathscr K_{\rm good}^{j_1j_2j_3j_4}
 &:=-\sum_{\mathbf x\notin\mathcal C_m}
     \prod_{a=1}^4w_{x_a}\,
     \kappa_4(\phi_{x_1}^{(m_{j_1})},\ldots,
                          \phi_{x_4}^{(m_{j_4})})\\
 &=\sum_{\mathbf x\notin\mathcal C_m}
           \prod_{a=1}^4w_{x_a}\,\mathscr D(\mathbf x)
 \ge0.
 \end{aligned}
 \tag{DT69}
\]
This is a positive marked budget in the actual mixed-scale predictor process.

The collision estimate uses only original correlation inequalities. GKS gives
\(E[\sigma_i\sigma_j\sigma_k\sigma_l]\ge G(i,j)G(k,l)\), including repeated marks. Therefore
\[
 \mathscr D(i,j,k,l)
 \le G(i,k)G(j,l)+G(i,l)G(j,k).
 \tag{DT70}
\]
For a specified colliding pair \(i,j\), sum the remaining two marks against \(w\). Each cross pairing contributes \(\nu_i\nu_j\). A union bound over the six pairs gives
\[
 \begin{aligned}
 0\le B_R-\mathscr K_{\rm good}^{j_1j_2j_3j_4}
 &\le12\sum_{|i-j|\le\sqrt3m}\nu_i\nu_j\\
 &\le C(1+m)^3\sup_i\nu_i.
 \end{aligned}
 \tag{DT71}
\]
There is no factor involving \(J\), or a separate source approximation.

For the Poisson source, the already paid envelope (FJ3) yields
\[
 0\le1-\frac{\mathscr K_{\rm good}^{j_1j_2j_3j_4}}{B_R}
 \le\frac{C_s(1+m)^3}{R^3B_R}.
 \tag{DT72}
\]
This proves (DT7)--(DT8) with the inherited Binder growth (DT4), simultaneously over all choices of the four intermediate levels. For a compact profile, (DT32) gives instead
\[
 0\le1-\frac{\mathscr K_{\rm good}^{j_1j_2j_3j_4}}{B_R}
 \le\frac{C_f(1+m)^3R^{-7/3}}{B_R},
 \tag{DT73}
\]
which pays the compact-profile window stated in Section 1.

The volume counting in (DT71)--(DT72) is the same established near-collision mechanism used in symmetry-07; the present increment is its attachment to the exact mixed-scale identity (DT66). The larger Poisson window is not transferred to the full predictor cumulant by omitting the contact sector. That sector's retained tensor can have either sign, and only its original mass is bounded in (DT71).

## 8. A separate whole-strength corollary from the new uniform fiber norm

The parallel uniform-fiber-source input gives an additional complete-predictor conclusion on a smaller scale window. It is useful to state it separately to avoid conflating its scope with (DT72).

### 8.1 An abstract one-step estimate

Let \(X\) be a positive original source with variance \(S>0\), fourth defect
\(K=-\kappa_4(X)>0\), and its original scalar Lee--Yang representation. Let \(Q\) be a spin-flip invariant actual record, \(M=E[X\mid Q]\), and assume the uniform conditional bound
\[
 E[e^{t(X-M)}\mid Q]\le e^{Dt^2/2},\qquad t\in\mathbb R,\qquad D\le S.
 \tag{DT74}
\]
Original positive-source sub-Gaussianity has proxy \(S\). The existing conditional-projection theorem (T28), with \(\epsilon^2=D\) and \(A=S\), gives the fourth-order bound
\[
 |H_X(t)-H_M(t)|\le512e\,DS\,t^4.
 \tag{DT75}
\]
The stronger conditional assumption (DT74) supplies a sharper large-strength bound. If
\(W(t)=\log E[e^{t(X-M)}\mid Q]\), then \(0\le W(t)\le Dt^2/2\), so
\[
 0\le\log Ee^{tX}-\log Ee^{tM}\le Dt^2/2.
 \tag{DT76}
\]
The exact variance loss is also at most \(D\). Subtracting its quadratic term yields
\[
 |H_X(t)-H_M(t)|
 \le \min\{512e\,DS\,t^4,\ Dt^2/2\}.
 \tag{DT77}
\]
No sign of this difference has been assumed.

The original source's Lee--Yang lower bound is
\[
 H_X(t)\ge\frac{Kt^4}{24(1+St^2/2)}.
 \tag{DT78}
\]
With \(x=St^2\), the maximum of
\(\min\{512e,1/(2x)\}(1+x/2)\) is \(512e+1/4\). Thus
\[
 \boxed{
 \sup_{t\ne0}\left|\frac{H_M(t)}{H_X(t)}-1\right|
 \le (12288e+6)\frac{DS}{K}.
 }
 \tag{DT79}
\]
This is a whole-axis comparison for the actual nonlinear predictor. It uses the existing projection compensation and the newly available uniform fiber norm; it does not construct a Lee--Yang representation for \(M\).

If the right side is \(\eta<1\), then \(H_M(t)>0\) for all \(t\ne0\). The generalized predictor Mellin functional is therefore positive, and integration against its positive weight gives
\[
 \boxed{
 \sup_{2<p<4}
 \left|\frac{\mathfrak F_p(M)}{F_p(X)}-1\right|\le\eta.
 }
 \tag{DT80}
\]
The integral for \(M\) is defined by its actual compensated pressure, not by a root formula. The same fourth-order endpoint bounds and quadratic tail bounds ensure its convergence.

### 8.2 Payment and the two different separator windows

For checkerboard integration, (CB10) gives
\[
 D=\sum_{i\in E}w_i^2,\qquad
 \frac{DS}{K}\le
 C_f\frac{R^3}{v_{R,c}B_{R,c}}
 \le C_f\frac{R^{-4/3}}{B_{R,c}}
 \longrightarrow0.
 \tag{DT81}
\]
Thus the complete actual checkerboard predictor preserves the whole-strength pressure and all \(2<p<4\) Mellin budgets relatively. This whole-axis rate is weaker than the fixed-window pressure rate (DT43) and the fourth rate (DT34). It is uniform in the source amplitude: multiplying all source coefficients by a common number cancels from \(DS/K\).

For an ordinary separator-only terminal record, the already proved (UF5)--(UF7) give
\[
 D_m\le C m^2\sum_iw_i^2,\qquad
 \frac{D_mS}{K}
 \le C_f\frac{m^2R^{-4/3}}{B_{R,c}}.
 \tag{DT82}
\]
Consequently (DT79)--(DT80) apply throughout
\[
 \boxed{
 m=O\!\left(R^{7/24}/\sqrt{\log(2+R)}\right).
 }
 \tag{DT83}
\]
The right side of (DT82) tends to zero by (DT4). It also eventually ensures \(D_m\le S\), as required in (DT74), since \(K\le2S^2\). Every finer level of the same nested chain satisfies the same terminal bound, independently of its depth.

These are distinct conclusions:

| Object controlled | Record and terminal scale | What is retained |
|---|---|---|
| Whole-axis pressure and every Mellin budget of the complete predictor | Separator-only, \(m=O(R^{7/24}/\sqrt{\log(2+R)})\) | Full scalar source deficit, with error controlled by \(D_mS/K\) |
| Positive off-cell fourth budget at arbitrary mixed intermediate levels | Poisson source, \(m=O(R^{3/4}/[\log(2+R)]^{1/3})\) | Exact original tensor outside terminal collisions, carrying \(1-o(1)\) of its positive original mass |
| Positive off-cell fourth budget for a compact profile using only the elementary envelope | \(m=O(R^{19/36}/[\log(2+R)]^{1/3})\) | The same exact marked statement, with the weaker spatial envelope |

The second and third rows do not establish the first row at their larger terminal scales.
The uniform fiber input in this section applies to ordinary finite separator Ising interiors with arbitrary signed boundary fields. It does not apply to interiors with exact block-moment constraints; the explicit constrained-fiber sign obstruction in retained-response-06 remains unaffected.

## 9. Boundaries of the conclusions and the remaining research task

The exact equalities in (DT25) and (DT66) are stronger than convergence of a fixed list of smoothed observables, but their geometry is essential. They preserve distinct eliminated-site insertions, or distinct terminal-interior insertions, not arbitrary products of retained predictors. Repeated source insertions generate the conditional variance, skewness and fourth terms displayed in (DT23).

The original retained laws need not be pair Ising laws. Checkerboard-noise already exhibits a negative four-spin coefficient in the decimated action. The arguments here work with the original conditional kernels and the actual odd or separator marginal. They do not transfer GHS to a nonlinear predictor tilt.

The ultraviolet independent limit by itself has no rate relative to a shrinking non-Gaussian defect. Section 6 supplies such a rate for characteristic functionals and fixed mixed cumulants, while preserving the exact quadratic cross term when the original macroscopic field is included. An assertion of independent original field and ultraviolet noise with error \(o(B_R)\) would be stronger and has not been substituted for (DT61).

No monotonicity of the complete fourth defect under arbitrary conditional integration has been proved. The signed decomposition (DT22) explains the issue. The one-sided bound (DT47) concerns the removed residual's own pressure defect, and the positive geometric identity (DT69) concerns an explicitly restricted marked sector.

The results are homogeneous in the original source amplitude where stated. They do not replace the unit's required pure-power normalization by a variance normalization in the final target. The variance-one formulas are scale-free diagnostics, and (DT79)--(DT82) can be written at the unchanged original amplitude. Neither the Binder input nor these transfer statements supply a positive limiting defect, full-mesh convergence, a critical exponent, or conformal covariance.

The concrete remaining object is the actual retained macroscopic law. Its noncontact cumulants, a nearly full positive fourth-mark budget, and, on the smaller complete-predictor window, its entire non-Gaussian pressure budget are now tied to the original law without changing the output marginal or summing errors over depth. Obtaining scale stability or a positive macroscopic lower bound for that retained law remains necessary.

