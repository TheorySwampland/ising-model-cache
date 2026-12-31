# Whole-strength retention from even local response and the actual fourth scale

Date: 2026-10-28 (America/Los_Angeles). Phase 2, session 1, eleventh natural exploration batch. Starting `main`: `f3af2a10360d98855dff441eec50ba8e9c18fbc2`. Author derivation; no independent review has been added. The repository guide and this unit's complete `ENTRY.md` were read. The original model and all completion quantifiers in `input/problem.md` remain unchanged.

## 1. Outcome and scope

The complete actual separator predictor now retains the compensated source pressure on the **entire real strength axis** at the larger cell window previously paid only for its fourth cumulant. The argument keeps the conditional skewness, the random conditional variance, and the actual source-tilted retained marginal. It assigns no Lee–Yang representation to the predictor.

Use the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\), the fixed Poisson profile
\[
p(u)=(1+|u|^2)^{-s},\qquad 2<s<5/2,
\]
and the actual variance-one source
\[
w_x=b\,p((x-c)/R),\qquad
b=\left[\operatorname{Var}\sum_xp((x-c)/R)\sigma_x\right]^{-1/2},
\qquad X=\sum_xw_x\sigma_x,
\qquad B_{R,c}=-\kappa_4(X).
\tag{WS1}
\]
The center \(c\) may be any real vector and may depend on \(R\). Let \(\mathcal S_m\) be the ordinary coordinate-separator record and
\[
M_m=E[X\mid\mathcal S_m],\qquad
H_Y(t)=\tfrac12t^2\operatorname{Var}Y-\log Ee^{tY}.
\tag{WS2}
\]
Then
\[
\boxed{
m=O\!\left(\frac{R^{3/8}}{[\log(2+R)]^{1/6}}\right)
\quad\Longrightarrow\quad
\sup_{t\ne0}\left|\frac{H_{M_m}(t)}{H_X(t)}-1\right|\longrightarrow0.
}
\tag{WS3}
\]
The convergence is uniform in \(c\). In particular \(H_{M_m}(t)>0\) for every \(t\ne0\) at sufficiently large scales in this window. The same estimate gives simultaneously
\[
\boxed{
\sup_{2<p<4}
\left|\frac{\mathfrak F_p(M_m)}{F_p(X)}-1\right|\longrightarrow0,
}
\tag{WS4}
\]
where \(F_p\) is the original positive-source Mellin functional, and \(\mathfrak F_p\) is defined for the actual predictor by integrating its compensated pressure. The estimate remains valid after each source is standardized by its own actual variance, and at the unchanged original deterministic source amplitude. It does not depend on the number of intermediate nested separator levels.

There are two new ingredients.

* A bounded even local function has a positive-field response controlled by **two actual local magnetizations**. A two-copy expansion with one ghost mark retains a truncated covariance, because the remaining third cumulant has the GHS sign. This pays the conditional-variance response at every strength.
* For the original Lee–Yang source, its fourth defect itself gives the sharper denominator
  \[
  H_X(t)\ge h\!\left(\sqrt{K/12}\,t^2\right),\qquad
  K=-\kappa_4(X),\qquad h(u)=u-\log(1+u).
  \tag{WS5}
  \]
  The large-strength coefficient in this lower bound is of order \(\sqrt K\), rather than the weaker \(K/\operatorname{Var}X\).

Neither ingredient supplies a nonzero limiting Binder defect. The theorem is a relative transport result for the actual retained law; it leaves its scale stability, the required fixed pure-power amplitude, and the full conformal field limit open.

A complementary information argument in Section 9 removes the need for a uniform conditional bound when a positive, record-measurable source already approximates the original source. It gives whole-axis pressure and Mellin retention for the **true line-record and point-record predictors** on the paid sparse-source windows of the concurrent normalization-09 manuscript. This second argument uses an averaged relative-entropy comparison and the original unconditional residual proxy; it does not make the connected unobserved graph into independent cells.

## 2. Source and attribution

The following are adopted inputs, not new claims of this manuscript.

1. [retained-response-09.md](https://github.com/TheorySwampland/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-09.md), blob `2a6d1807af2dd7e1dbe425dbe0563b299d37d528`, was read in full. Its two-copy agreement/disagreement construction, (CC5)–(CC16), the complete conditional-cumulant identity, (CC17)–(CC25), and the Poisson payments, (CC26)–(CC33), are the immediate starting point. That note already proves complete fourth-cumulant retention at the window in (WS3). The new conclusion is whole-strength pressure and full Mellin retention at that window.
2. [retained-response-08.md](https://github.com/TheorySwampland/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-08.md), blob `345330f9669e6774f4685f4c55720483260cda92`, Sections 5 and 8, supplies the prior compensated-pressure comparison and the smaller \(R^{7/24}/\sqrt{\log R}\) whole-axis window. The analytic fixed-strength argument there is not differentiated or extended beyond its paid range here.
3. Session 2's [uniform-fiber-source.md](https://github.com/TheorySwampland/ising-model-cache/blob/6dac6b3e2dbe314e1fee6ca8ca0a2b71496d0434/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/uniform-fiber-source.md), blob `62a734213f75a7a5557aa0cb9da791eac0f5d11d`, owns the all-record covariance and conditional sub-Gaussian input (UF4)–(UF7), adopted in (CC19). The primary input is Ding–Song–Sun, [arXiv:2107.09243v3, Corollary 1.3](https://arxiv.org/html/2107.09243v3); its statement and arbitrary-real-field scope were read directly in this batch. The extra real source in Section 4 below remains within exactly that scope.
4. Session 2's [fiber-counterterm.md](https://github.com/TheorySwampland/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/fiber-counterterm.md), blob `b786f18a0a9a00b1a1bb4ce6050a7d62e4207b7e`, was read in full. It owns arbitrary fixed-order analytic local counterterms and reconstruction under arbitrary retained weights. The present theorem concerns the bare predictor and its compensated pressure under the original source law. Its real-axis fourth Taylor bound is derived below from the same DSS input; no counterterm is added to the predictor.
5. The Poisson envelope \(w_x(Gw)_x\le C_sR^{-3}p((x-c)/R)\) is [symmetry-07.md](https://github.com/TheorySwampland/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/symmetry-07.md), (FJ3), with its earlier provenance in symmetry-04 and magnetic-localization-03. The source section was read. The variance lower bound is [normalization-05.md](https://github.com/TheorySwampland/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/normalization-05.md), (T43)–(T44); the adopted section was read.
6. The inherited all-real-scale Binder growth is [normalization-06.md](https://github.com/TheorySwampland/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/normalization-06.md), (NG13), read in its stated scope. Its underlying Gaussian growth remains the frozen Phase 1 input, with attribution already recorded there. The paired Lee–Yang product is [normalization-03.md](https://github.com/TheorySwampland/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/normalization-03.md), (M9)–(M11), read directly.
7. The standard GHS input is \(\kappa_h(\sigma_a,\sigma_b,\sigma_j)\le0\) for nonnegative fields in a ferromagnetic pair Ising model, including repeated marks. Its original attribution is Griffiths–Hurst–Sherman, *J. Math. Phys.* **11** (1970), 790–795, [doi:10.1063/1.1665211](https://doi.org/10.1063/1.1665211). Ding–Song–Sun, Remark 1.4, also states the corresponding positive-field covariance monotonicity. GHS is used only for the full original pair model in a nonnegative physical source, never for a mixed-sign conditional fiber or a nonlinear predictor tilt.

No claim of historical priority is made for duplication, ghost-spin, or GHS methods. The finite-graph response estimate needed here and all steps from it to (WS3) are proved below.

## 3. Even local response with one ghost mark

### 3.1 A finite-graph inequality

Let \(\mu_h\) be a finite ferromagnetic pair Ising model with nonnegative fields \(h\). Set
\[
m_a=E_h\sigma_a,\qquad C_h(a,j)=\operatorname{Cov}_h(\sigma_a,\sigma_j).
\]
Let \(F(\sigma_A)\) be a bounded even function of a finite spin set \(A\), and let \(\operatorname{osc}F=\sup F-\inf F\). Then
\[
\boxed{
|\operatorname{Cov}_h(F,\sigma_j)|
\le\frac{\operatorname{osc}F}{2}
\sum_{\substack{a,b\in A\\a\ne b}}m_a C_h(b,j).
}
\tag{WS6}
\]
In particular the right side vanishes for a one-site even function. The diagonal exclusion is optional for subsequent bounds but records the exact two-connection geometry.

Add a ghost spin \(\sigma_g\), with ferromagnetic couplings \(h_x\) from \(g\) to each physical site \(x\), and put zero field on the augmented graph. Conditioning on \(\sigma_g=+1\) gives \(\mu_h\). Since \(F\) is even,
\[
\operatorname{Cov}_h(F,\sigma_j)
=\operatorname{Cov}_{\rm aug}(F,\sigma_g\sigma_j).
\tag{WS7}
\]
Take two independent copies \(\sigma,\tau\) of the augmented zero-field graph and put
\[
\eta_x=(\sigma_x+\tau_x)/2,\qquad
\omega_x=(\sigma_x-\tau_x)/2,\qquad
\Delta F=F(\sigma_A)-F(\tau_A).
\]
The exact duplicated energy splits into independent pair Ising sign systems on the agreement and disagreement sets, with couplings \(2J\), conditional on those sets. Their actual set weight is retained. Conditional free FK representations have independent fair cluster labels, just as in (CC5)–(CC7).

The identity for the product of the two marked spins gives
\[
\operatorname{Cov}_{\rm aug}(F,\sigma_g\sigma_j)
=E[\Delta F\,\eta_g\omega_j]
 +E[\Delta F\,\omega_g\eta_j].
\tag{WS8}
\]
The first label average vanishes unless the agreement cluster of \(g\) and the disagreement cluster of \(j\) both meet \(A\). For specified meeting sites \(a,b\in A\), respectively, the event has probability
\[
\begin{aligned}
E[\eta_a\eta_g\omega_b\omega_j]
&=\frac18\bigl[
E_h\sigma_a\sigma_b\sigma_j
+m_aE_h\sigma_b\sigma_j
-m_bE_h\sigma_a\sigma_j
-m_jE_h\sigma_a\sigma_b\bigr]\\
&=\frac18\bigl[
\kappa_h(\sigma_a,\sigma_b,\sigma_j)
+2m_a C_h(b,j)\bigr]\\
&\le\frac14m_a C_h(b,j).
\end{aligned}
\tag{WS9}
\]
The last line is GHS. The left side is a genuine nonnegative connection probability. If \(a=b\), its agreement and disagreement requirements are incompatible, so it is zero. Repeated other marks present no exception to the identity.

The second term in (WS8) has the corresponding bound with the two cluster types reversed. Its event probability is at most \(m_b C_h(a,j)/4\). A union bound over the meeting sites, followed by \(|\Delta F|\le\operatorname{osc}F\), proves (WS6).

The truncated covariance in (WS9) is essential. Replacing it by the full two-point function would introduce an unnecessary term proportional to \(m_am_bm_j\), losing the useful strength dependence.

### 3.2 Integrated positive-source response

Start now at zero field, fix a nonnegative source \(w\), and write
\[
X=\sum_xw_x\sigma_x,\qquad
\mu_t(d\sigma)=\frac{e^{tX}}{Ee^{tX}}\mu_0(d\sigma),\qquad
g_a=(Gw)_a,\qquad
m_a(t)=E_t\sigma_a.
\tag{WS10}
\]
For \(t\ge0\), FKG gives \(m_a'(t)=\operatorname{Cov}_t(\sigma_a,X)\ge0\), and positive-field covariance domination gives
\[
0\le m_a(t)\le t g_a.
\tag{WS11}
\]
Apply (WS6) along this source ray. Since
\[
\frac{d}{dt}\left[
\left(\sum_{a\in A}m_a(t)\right)^2-\sum_{a\in A}m_a(t)^2
\right]
=2\sum_{a\ne b}m_a(t)m_b'(t),
\]
integration from zero gives
\[
\boxed{
\begin{aligned}
|E_tF-E_0F|
&\le\frac{\operatorname{osc}F}{4}
\left[\left(\sum_{a\in A}m_a(t)\right)^2
                -\sum_{a\in A}m_a(t)^2\right]\\
&\le\frac{\operatorname{osc}F}{4}\,t^2
              \left(\sum_{a\in A}g_a\right)^2.
\end{aligned}
}
\tag{WS12}
\]
The first bound also integrates between two nonnegative strengths, using the difference of the displayed nondecreasing quadratic expression. It controls total variation of the local spin-flip quotient marginal: choose \(F\) to be an indicator of any even local event. No Fourier-coefficient count or exponential dependence on \(|A|\) is introduced.

For comparison, a bounded odd local function \(T(\sigma_A)\) obeys
\[
\boxed{|E_tT|\le\|T\|_\infty\sum_{a\in A}m_a(t)
\le t\|T\|_\infty\sum_{a\in A}g_a.}
\tag{WS13}
\]
Here is an elementary proof retaining the actual tilted law. Define the coordinate oscillation
\(\delta_aT=\sup_{\sigma_{A\setminus\{a\}}}|T(\sigma_a=+1)-T(\sigma_a=-1)|\).
Both \(\frac12\sum_a\delta_aT\,\sigma_a+T\) and \(\frac12\sum_a\delta_aT\,\sigma_a-T\) are increasing. FKG against the increasing source \(X\) gives
\[
|\operatorname{Cov}_t(T,X)|
\le\tfrac12\sum_a\delta_aT\,\operatorname{Cov}_t(\sigma_a,X).
\]
Integrate, use \(E_0T=0\), and bound \(\delta_aT\le2\|T\|_\infty\). This proves (WS13).

Both statements pass by free exhaustion and then by \(\ell^1\) source truncation to the prescribed infinite state. At a fixed summable source, the tilt is bounded above and below by deterministic finite constants, so differentiation and these passages do not require an unproved infinite-volume mixing property.

## 4. The actual cell source on the whole real axis

Take deterministic disjoint finite interiors \(I\), with no original edge joining two distinct interiors, and retain all other spins in \(\mathcal Q\). Let \(A_I\) be the retained neighbor set of \(I\). Given \(\mathcal Q\), the interiors have their actual independent finite pair Ising kernels, including their possibly mixed-sign boundary fields.

For a nonnegative summable source set
\[
Y_I=\sum_{x\in I}w_x\sigma_x,\qquad
M=E[X\mid\mathcal Q],\qquad
D_I=\sum_{x,y\in I}w_xG_{I,0}^{\mathrm f}(x,y)w_y,
\qquad D=\sum_I D_I.
\tag{WS14}
\]
The conditional cumulants at zero source are
\[
V_I=\operatorname{Var}(Y_I\mid\mathcal Q),\qquad
T_I=\kappa_3(Y_I\mid\mathcal Q),\qquad
V=\sum_I V_I,\quad T=\sum_I T_I,
\quad d=EV=\operatorname{Var}X-\operatorname{Var}M.
\tag{WS15}
\]
Each \(V_I\) is even in its boundary record and each \(T_I\) is odd. The inherited DSS input gives, for every record and every additional real source parameter \(u\),
\[
\operatorname{Var}_{I,\mathcal Q,u}(Y_I)\le D_I.
\tag{WS16}
\]
Indeed the fields in that same finite graph are its actual boundary fields plus \(u w\), still arbitrary real fields in the scope of Corollary 1.3. Integrating (WS16) along any further real increment yields the centered sub-Gaussian bound with proxy \(D_I\) at every \(u\).

The same elementary tail estimate as (CC20) therefore gives
\[
0\le V_I\le D_I,\qquad
|T_I|\le4D_I^{3/2},\qquad
|\kappa_{4,I,\mathcal Q,u}(Y_I)|\le19D_I^2
\quad(u\in\mathbb R).
\tag{WS17}
\]
For clarity, the centered fourth moment is at most \(16D_I^2\) by integrating the sub-Gaussian tail; adding \(3\operatorname{Var}^2\) gives the displayed convenient fourth-cumulant bound. No conditional GHS sign is used.

Define the exact conditional source correction
\[
W_t(\mathcal Q)
=\log E[e^{t(X-M)}\mid\mathcal Q].
\tag{WS18}
\]
Conditional independence and (WS16) give, for all real \(t\),
\[
0\le W_t\le Dt^2/2.
\tag{WS19}
\]
Taylor's theorem on the real interval from zero to \(t\), with the fourth derivative bounded by (WS17) at every point of that interval, gives the **global real-axis** expansion
\[
\boxed{
\left|W_t-\frac{t^2}{2}V-\frac{t^3}{6}T\right|
\le\frac{19}{24}t^4\sum_I D_I^2.
}
\tag{WS20}
\]
This does not require a small complex source disk or \(|t|\sup_I\sqrt{D_I}\ll1\). It is a fixed-order real Taylor bound with a derivative estimate valid at every real intermediate source. Its remainder becomes coarse at large \(t\), where (WS19) will be used instead.

The infinite-cell sum is justified when \(D<\infty\). The nonnegative conditional logarithms sum locally uniformly on the real axis by (WS19); \(\sum_I D_I^{3/2}\) and \(\sum_I D_I^2\) are finite. Source truncation gives the same exact conditional MGF. In applications all further spatial budgets below are finite as well.

## 5. A compensated-pressure bound with the spatial contact budget

Keep the actual physical tilt \(\mu_t\) in (WS10), and define
\[
P_X(t)=\log Ee^{tX},\qquad P_M(t)=\log Ee^{tM}.
\]
The conditional identity for \(W_t\) gives exactly
\[
\boxed{P_X(t)-P_M(t)=-\log E_t e^{-W_t}.}
\tag{WS21}
\]
In particular the expectation on the right is under the original source-tilted full law, and hence its actual retained marginal. It is not an expectation under the nonlinear predictor tilt.

If a real random variable \(U\) lies in an interval of length \(L\), then
\[
0\le\log Ee^{U}-EU\le L^2/8.
\]
For an elementary proof, the log normalizer along the segment \(rU\), \(0\le r\le1\), has curvature \(\operatorname{Var}_rU\le L^2/4\); integrate twice. Apply this to \(-W_t\) using (WS19). Equation (WS21) becomes
\[
P_X(t)-P_M(t)=E_tW_t-\varepsilon_t,
\qquad 0\le\varepsilon_t\le D^2t^4/32.
\tag{WS22}
\]
The term \(\varepsilon_t\) keeps the entire random conditional-variance mixture. No orthogonality of retained cells after averaging is assumed.

Write
\[
h_I=\sum_{a\in A_I}(Gw)_a,
\qquad
\mathcal A=\sum_I D_Ih_I^2,
\qquad
\mathcal T=\sum_I D_I^{3/2}h_I,
\qquad
\mathcal C=\sum_I D_I^2,
\]
\[
\boxed{\Lambda=\frac18\mathcal A+\frac23\mathcal T
+\frac{19}{24}\mathcal C+\frac1{32}D^2.}
\tag{WS23}
\]
These are the same actual-source spatial objects appearing in (CC23), with a range payment for the variance-mixture term. All four terms in \(\Lambda\) are homogeneous of degree four in \(w\).

Apply (WS12) to \(V_I\), whose oscillation is at most \(D_I\), and (WS13) to \(T_I\). For \(t\ge0\),
\[
|E_tV-EV|\le\tfrac14t^2\mathcal A,
\qquad |E_tT|\le4t\mathcal T.
\tag{WS24}
\]
Taking the \(\mu_t\)-expectation of (WS20), using (WS22), and subtracting the exact quadratic variance loss \(dt^2/2\), gives
\[
|H_X(t)-H_M(t)|\le\Lambda t^4.
\tag{WS25}
\]
Spin-flip symmetry of \(X\) and the actual predictor makes their compensated pressures even, so (WS25) holds for negative \(t\) as well.

There is also the exact coarse comparison
\[
0\le P_X(t)-P_M(t)\le Dt^2/2,
\qquad 0\le d\le D,
\]
from (WS19) or conditional Jensen. Combining it with (WS25) proves
\[
\boxed{
|H_X(t)-H_M(t)|
\le\min\{\Lambda t^4,\ Dt^2/2\}
\qquad(t\in\mathbb R).
}
\tag{WS26}
\]
There is no restriction \(D\le\operatorname{Var}X\) in this theorem. The local response paid in (WS24), rather than a generic projection norm, is what replaces the earlier leading bound of order \(D\operatorname{Var}X\,t^4\).

As a consistency consequence, the limit \(t\to0\) in (WS25) gives
\[
|\kappa_4(X)-\kappa_4(M)|\le24\Lambda
=3\mathcal A+16\mathcal T+19\mathcal C+\tfrac34D^2,
\tag{WS27}
\]
the range version of the already established (CC24). This fourth consequence is not counted again as a new result; the new statement is (WS26) at all real strengths.

## 6. The fourth scale pays the entire original denominator

### 6.1 A lower envelope from the actual Lee–Yang roots

For the original nonnegative source only, use its adopted factorization
\[
Ee^{zX}=e^{g z^2}\prod_j(1+\lambda_jz^2),\qquad
g\ge0,\quad \lambda_j>0,
\]
\[
H_X(t)=\sum_j h(\lambda_jt^2),\qquad
K=-\kappa_4(X)=12\sum_j\lambda_j^2>0,
\qquad q=\sqrt{K/12}.
\tag{WS28}
\]
At a fixed summable spin source it is bounded, so its Gaussian factor is zero; allowing the displayed factor does not affect the argument or its possible limiting formulation.

The elementary integral identity
\[
\frac{h(u)}{u^2}=\int_0^1\frac{r}{1+ru}\,dr
\tag{WS29}
\]
shows that this ratio is decreasing for \(u\ge0\). Since every \(\lambda_j\le q\),
\[
h(\lambda_jt^2)
\ge\frac{\lambda_j^2}{q^2}\,h(qt^2).
\]
Summing and using \(\sum_j\lambda_j^2=q^2\) proves (WS5). The same integral also gives
\[
\boxed{H_X(t)\ge h(qt^2)
\ge\frac{q^2t^4}{2(1+qt^2)}.}
\tag{WS30}
\]
No single root is claimed to have size exactly \(q\); the lower envelope follows from the complete positive root sequence and its square sum.

### 6.2 Exact combination of the two error regimes

Divide (WS26) by (WS30). For \(x=t^2>0\), the resulting upper bound is
\[
\frac{2}{q^2}\min\{\Lambda,D/(2x)\}(1+qx).
\]
The first branch increases in \(x\) and the second decreases. They meet at \(x=D/(2\Lambda)\) when \(D\Lambda>0\), and the supremum is exactly bounded by
\[
\frac{2\Lambda}{q^2}+\frac Dq.
\]
The zero cases follow by a limit or directly. Thus
\[
\boxed{
\sup_{t\ne0}\left|\frac{H_M(t)}{H_X(t)}-1\right|
\le\eta,\qquad
\eta:=\frac{24\Lambda}{K}+\frac{\sqrt{12}\,D}{\sqrt K}.
}
\tag{WS31}
\]
Both ratios are invariant under multiplying the original source by an arbitrary positive deterministic amplitude. The second term requires only \(D=o(\sqrt K)\), not the older \(D\operatorname{Var}X=o(K)\). The first term keeps the actual spatial contact budget.

### 6.3 Mellin functional and normalization

Let
\[
c_p=-\frac{\pi}{p\sin(\pi p/2)}>0,\qquad
\mathfrak F_p(M)=\frac1{c_p}\int_0^\infty H_M(t)t^{-p-1}\,dt,
\qquad 2<p<4.
\tag{WS32}
\]
The integral is absolutely convergent even before \(\eta<1\): the even Taylor expansion pays order four at zero, and conditional Jensen together with the original positive-source sub-Gaussian bound pays quadratic growth at infinity. When \(\eta<1\), (WS31) makes \(H_M(t)>0\) for all \(t\ne0\), and integration gives
\[
\boxed{
\sup_{2<p<4}\left|\frac{\mathfrak F_p(M)}{F_p(X)}-1\right|\le\eta.
}
\tag{WS33}
\]
This is uniform over the entire open Mellin interval. The definition for \(M\) remains its actual pressure integral, with no invented root spectrum.

To compare each variable at its own variance, put \(S=\operatorname{Var}X\), \(S_M=S-d\), and \(\delta=d/S<1\). For \(a\ge1\), (WS29) or the elementary elasticity of \(h\) gives
\[
a^2H_X(t)\le H_X(at)\le a^4H_X(t).
\tag{WS34}
\]
Apply this with \(a=(1-\delta)^{-1/2}\), then use (WS31). A convenient simultaneous bound is
\[
\boxed{
\sup_{t\ne0}\left|
\frac{H_{M/\sqrt{S_M}}(t)}{H_{X/\sqrt S}(t)}-1\right|
\le\frac{\eta}{(1-\delta)^2}
       +\frac1{(1-\delta)^2}-1.
}
\tag{WS35}
\]
The same bound controls every own-variance Mellin ratio, since its amplitude exponent \(p/2\) lies between one and two. In particular these errors vanish when \(\eta\to0\) and \(D/S\to0\).

## 7. Payment in the prescribed Poisson source

For ordinary coordinate separators, the already paid geometric and source bounds are
\[
D\le C_s b^2m^2R^3,\qquad
D_{\max}\le C_s b^2m^5,\qquad
h_I\le C_s\frac{m^2}{bR^3},\qquad b^2\le C_sR^{-13/3}.
\tag{WS36}
\]
The first two use the free interior infrared susceptibility; the third is the inherited Poisson envelope with its exact profile factor divided out. Therefore, exactly as in (CC28),
\[
\begin{aligned}
\mathcal A&\le C_s m^6R^{-3},\\
\mathcal T&\le C_s b^2m^{13/2},\\
\mathcal C&\le C_s b^4m^7R^3,\\
D^2&\le C_s b^4m^4R^6.
\end{aligned}
\tag{WS37}
\]
Equations (WS23), (WS31), and (WS36) yield the explicit whole-strength error
\[
\boxed{
\eta_{R,c,m}\le C_s\left[
\frac{m^6R^{-3}+m^{13/2}R^{-13/3}
                  +m^7R^{-17/3}+m^4R^{-8/3}}{B_{R,c}}
+\frac{m^2R^{-4/3}}{\sqrt{B_{R,c}}}
\right].
}
\tag{WS38}
\]
All quantities remain those of the original source and actual separator conditional law.

Define the inherited growth factor
\[
L_R=\inf_c R^{3/4}\log(2+R)B_{R,c}\longrightarrow\infty.
\tag{WS39}
\]
If \(m=O(R^{3/8}/[\log(2+R)]^{1/6})\), the leading quartic numerator in (WS38) is \(O(R^{-3/4}/\log(2+R))\). The other quartic terms have powers \(-91/48\), \(-73/24\), and \(-7/6\), respectively, before their favorable logarithms. Each is smaller. The new large-strength term satisfies
\[
\frac{m^2R^{-4/3}}{\sqrt{B_{R,c}}}
\le C_s\frac{R^{-5/24}[\log(2+R)]^{1/6}}{\sqrt{L_R}}
\longrightarrow0.
\tag{WS40}
\]
This proves (WS3)–(WS4). Also
\[
0\le1-\operatorname{Var}M_m=EV\le D
\le C_sm^2R^{-4/3}\longrightarrow0,
\tag{WS41}
\]
so (WS35) proves the own-variance version.

The same proof applies to the deterministic nonperiodic finite-interior families of (CC2): diameter at most \(Cm\), retained neighbor cardinality at most \(Cm^2\), and no direct original edges between interiors. For a compact source the general theorem (WS31) still holds, but the global Poisson division in (WS36) need not. No larger compact-profile window is asserted here.

For any nested separator chain ending at \(m\), the exact tower identity identifies its terminal predictor with \(E[X\mid\mathcal S_m]\). Apply (WS38) directly at that terminal record. No error is summed over the intermediate levels, and no independence of the nonlinear retained fields is assumed.

## 8. What changed and what remains

The complete-predictor conclusion has advanced as follows.

| Object for the same actual Poisson source | Prior paid terminal cell scale | Present scope |
|---|---|---|
| Complete fourth cumulant, including all contacts | \(R^{3/8}/\log^{1/6}R\) | Retained as the existing CC result |
| Complete compensated pressure, all real strengths | \(R^{7/24}/\sqrt{\log R}\) | Enlarged to \(R^{3/8}/\log^{1/6}R\) by (WS3) |
| Every complete Mellin functional, uniformly over \(2<p<4\) | \(R^{7/24}/\sqrt{\log R}\) | Enlarged to the same \(R^{3/8}/\log^{1/6}R\) window |
| Positive original fourth marked sector outside terminal-cell collisions | \(R^{3/4}/\log^{1/3}R\) | Unchanged; it still excludes the contact sector |

The proof does not infer whole-strength control merely from a fourth-cumulant comparison. It adds two estimates that were previously missing: the global fourth-order pressure bound (WS26), using actual positive-field local response, and the original fourth-scale lower envelope (WS30). The conditional third cumulants are paid by their actual odd local response, and the random conditional source correction is retained through (WS21)–(WS22).

The response estimate uses nonnegative physical sources. The conditional kernels may have arbitrary signed boundary fields, but only DSS is applied to those kernels. An arbitrary integrable retained reweighting would generally destroy the original global GHS/ghost argument, so the whole-strength theorem is not claimed under the unrestricted retained weights allowed in the separate counterterm-reconstruction manuscript.

Relative pressure closeness alone is not differentiated to claim a whole-axis covariance-deficit estimate for the nonlinear predictor. It also does not identify its marked tensor with the original tensor on the contact sector. Both would need additional arguments.

The remaining bottleneck is the actual retained critical law. The entire original non-Gaussian pressure budget can now be carried through a sparser ordinary separator than before, including the finite-strength and large-strength portions on one estimate. It may nevertheless tend to zero on both sides. A positive macroscopic defect, fixed pure-power amplitude, full-real-mesh uniqueness, all mixed moments, and the complete Möbius/SCT covariance in the original problem remain unproved.

## 9. An averaged information alternative for a sparse actual record

### 9.1 A generic theorem independent of finite conditional cells

Let \(X\) be a centered symmetric positive original Ising source with variance \(S>0\), fourth defect \(K>0\), and its original Lee–Yang factorization. Let \(\mathcal Q\) be a spin-flip invariant actual spin record, \(M=E[X\mid\mathcal Q]\), and let \(Z\) be a centered \(\mathcal Q\)-measurable source. Assume the following two averaged estimates, on the same original probability space:
\[
E e^{u(X-Z)}\le e^{D_0u^2/2}\quad(u\in\mathbb R),
\qquad
D(\mu_{tZ}\Vert\mu_{tX})\le \tfrac12D_0t^2
\quad(t\in\mathbb R).
\tag{WS42}
\]
Here \(\mu_{tY}=e^{tY-P_Y(t)}\mu\). No uniform estimate on a conditional kernel given \(\mathcal Q\) is assumed. Initially one can take bounded sources, as in the applications; the same proof applies with the stated finite exponential moments.

There is an exact relative-entropy decomposition
\[
\boxed{
D(\mu_{tZ}\Vert\mu_{tX})
=D(\mu_{tZ}\Vert\mu_{tM})+P_X(t)-P_M(t).
}
\tag{WS43}
\]
Indeed the difference of the two relative entropies on the right and left is
\(P_X(t)-P_M(t)-tE_{tZ}(X-M)\), and the last expectation is zero: the density of \(\mu_{tZ}\) is \(\mathcal Q\)-measurable and \(E[X-M\mid\mathcal Q]=0\). Equivalently, the true predictor tilt minimizes reverse relative entropy to \(\mu_{tX}\) among changes of record density that keep the original zero-field conditional kernel. The equality (WS43), not that variational interpretation, is all that is needed.

Conditional Jensen and the nonnegativity of the first entropy on the right of (WS43) give
\[
0\le P_X(t)-P_M(t)\le D_0t^2/2.
\]
Moreover \(d=\operatorname{Var}X-\operatorname{Var}M\le E(X-Z)^2\le D_0\), by orthogonal projection. Therefore
\[
\boxed{|H_X(t)-H_M(t)|\le D_0t^2/2
\qquad(t\in\mathbb R).}
\tag{WS44}
\]
This proves the required quadratic error from averaged information alone. It does not imply \(\log E[e^{t(X-M)}\mid\mathcal Q]\le D_0t^2/2\) record by record.

For the fourth-order estimate put \(\xi=X-Z\). Since \(Z\) is record-measurable,
\[
X-M=\xi-E[\xi\mid\mathcal Q].
\]
Hölder followed by conditional Jensen gives
\[
\begin{aligned}
Ee^{u(X-M)}
&\le (Ee^{2u\xi})^{1/2}
       (Ee^{-2uE[\xi\mid\mathcal Q]})^{1/2}\\
&\le (Ee^{2u\xi})^{1/2}(Ee^{-2u\xi})^{1/2}
\le e^{2D_0u^2}.
\end{aligned}
\tag{WS45}
\]
Thus the actual residual has unconditional sub-Gaussian proxy \(4D_0\). The original positive source has proxy \(S\). If \(4D_0\le S\), the existing generic conditional-projection theorem [normalization-05.md](normalization-05.md), (T28), applies with \(A=S\), \(\epsilon^2=4D_0\), and \(C_4=512e\). Its proof of the fourth-order compensation was read directly for this application. Since the actual record respects spin flip, its even compensated pressure is exactly the \(H_M\) used here. Combining T28 with (WS44) gives
\[
\boxed{
|H_X(t)-H_M(t)|
\le\min\{2048e\,D_0S\,t^4,\ D_0t^2/2\}
\quad\text{if }4D_0\le S.
}
\tag{WS46}
\]
This reuses the earlier generic fourth compensation; it does not assert the sharper spatial coefficient \(\Lambda\) from finite interiors.

The root denominator (WS30) and the exact maximization in Section 6 now give
\[
\boxed{
\begin{aligned}
\sup_{t\ne0}\left|\frac{H_M(t)}{H_X(t)}-1\right|
&\le49152e\,\frac{D_0S}{K}
          +\sqrt{12}\,\frac{D_0}{\sqrt K}\\
&\le(49152e+\sqrt{24})\frac{D_0S}{K}.
\end{aligned}
}
\tag{WS47}
\]
The last step uses the elementary \(K\le2S^2\), since \(EX^4\ge S^2\). In any family with \(D_0S/K\to0\), the condition \(4D_0\le S\) is eventually automatic: \(D_0/S\le2D_0S/K\). Equations (WS33) and (WS35) consequently give uniform complete Mellin retention and own-variance retention on that same family.

The generic theorem (WS42)–(WS47) does not use a separator geometry or a source-compression construction. It needs only the two explicit averaged estimates in (WS42). The entropy orientation matters: (WS43) bounds the predictor-to-original reverse entropy. No quadratic bound on the opposite original-to-predictor entropy is inferred from this identity.

### 9.2 Application to the actual line and point records

The concurrent same-batch [normalization-09.md](normalization-09.md), Sections 4 and 6, was read for this application. Its (SP19) gives a positive source \(Z\) on
\[
Q_{m,k}=(m\mathbb Z)^k\times\mathbb Z^{3-k},\qquad k=1,2,3,
\]
with the original edge-flow residual proxy
\[
D_0\le C_f b^2R^3\mathfrak e_k(m),\qquad
\mathfrak e_1(m)=m^2,\quad
\mathfrak e_2(m)=m^2\log(2m),\quad
\mathfrak e_3(m)=m^3.
\]
Its variance estimate (SP27) gives \(D_0/S\le C_f\mathfrak e_k(m)R^{-4/3}\). Its actual positive-source interpolation (SP30)–(SP31), using the separately attributed inherited signed covariance order, supplies the second estimate in (WS42). These SP results precede and are independent of the generic theorem above; no true-predictor pressure comparison is used to establish their hypotheses.

Consequently, for the **true** predictor on the sparse spin record \(\mathcal Q_{m,k}\),
\[
\boxed{
\sup_{t\ne0}\left|
\frac{H_{E[X\mid\mathcal Q_{m,k}]}(t)}{H_X(t)}-1\right|
\le C_f\frac{\mathfrak e_k(m)R^{-4/3}}{B_{R,c}},
\qquad B_{R,c}=K/S^2,
}
\tag{WS48}
\]
for all sufficiently large scales on which the right side tends to zero. The same error controls every complete \(2<p<4\) Mellin ratio and the corresponding own-variance comparisons. There is no additional \(m/R\) term for this true conditional predictor: its residual and quadratic compensation are tied directly to the original source by (WS43)–(WS46).

For the Gaussian, Poisson, and nonzero nonnegative compact smooth profiles with the inherited Binder growth, the sufficient sparse spacings are
\[
m=O(R^{7/24}/\log(2+R))\quad\text{for lines},
\qquad
m=O(R^{7/36}/[\log(2+R)]^{1/3})\quad\text{for points}.
\tag{WS49}
\]
They are exactly the corresponding paid nonlinear source windows in normalization-09. The theorem is uniform in real centers and unchanged source amplitude, and the conditional-expectation tower again avoids a sum over nested depths.

For line and point records the unobserved graph remains connected, and its actual backward kernel may be nonlocal. The new conclusion is obtained without a record-uniform fiber pressure estimate. It preserves the non-Gaussian budget in the averaged original law, while leaving a positive macroscopic defect and the scale stability of that retained law as separate open problems.

## Concurrent source addendum

During publication synchronization, both new session-2 manuscripts at commit `c394e0d3b62d4cf01af7377e8dff2867598377a1` were read in full, without an independent review. [balaban-source-composition.md](https://github.com/TheorySwampland/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-source-composition.md), blob `10d339c928eed091a544ca9bccf601679648b768`, proves a joint, degree-uniform conditional source remainder, exact composition in the finite Taylor algebra, and exact response matching through the retained degree. Its logarithmically growing degree reaches the limiting physical block exponent for source-dependent counterterm reconstruction. Those are separate increments beyond the earlier fiber-counterterm input already attributed in Section 2. They do not assert the bare predictor's relative compensated pressure on the entire real strength axis, and the larger counterterm block scale is not transferred to (WS3).

[balaban-separator-mass.md](https://github.com/TheorySwampland/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-separator-mass.md), blob `fdd34ab576a47282d765dd188c0ce3cdeca857ac`, eliminates the intersecting separator network and retains the entire open-cell interior configurations. Its six-type nonbacktracking certificate supplies a susceptibility norm \(105\), exponential conditional tails, and a uniform arbitrary-field source bound on that hidden network. This reverses the ordinary separator elimination used in Sections 4–7. It also differs from Section 9's sparse line or point record, whose unobserved connected complement is not a subgraph of that network. Its uniform conditional estimate therefore cannot be assigned to the sparse predictor. The same conditional-cumulant, exact-tower, and DSS ingredients are shared; the network mass theorem, its exact source-composition consequences, and its arbitrary retained-weight scope remain credited to those manuscripts. Neither concurrent result is an additional premise of the new WS proofs above, and neither supplies the remaining macroscopic lower response or retained-law scale stability.
