# A source response budget for nested retained records

Date: 2026-10-27 (America/Los_Angeles). Forward exploration from main 5e7de51cf399f88fe37e7fe1cbe8df2a60bc04ef. The root AGENTS.md and this unit's complete ENTRY.md were reread. This note advances the one-stage results of [replica-geometry.md](replica-geometry.md); it does not independently review them.

## 1. Result and remaining scope

The original critical Ising measure admits a quantitative source integration through arbitrarily many **nested exact retained records**. The error depends only on the accuracy of the final retained record, not on the number of intermediate integrations.

Let X be a fixed real pressure-normalized smooth source, let

\[
\mathcal Q_0\supset\mathcal Q_1\supset\cdots\supset\mathcal Q_J,
\qquad
M_j=E[X\mid\mathcal Q_j],\qquad
\mathcal Q_0=\sigma(\sigma_x:x\in\mathbb Z^3),
\tag{RF1}
\]

and suppose the terminal residual obeys the actual flow bound

\[
R=X-M_J,\qquad Ee^{sR}\le e^{s^2\epsilon^2/2},
\qquad s\in\mathbb R,\quad 0\le\epsilon\le1.
\tag{RF2}
\]

Set D_j=M_j-M_(j+1). The results are:

1. For every fixed r>=2 and 1<=p<infinity, the conditional connected source responses have the absolute scale budget

\[
\boxed{\quad
\left\|\sum_{j=0}^{J-1}
 \left|\kappa_r(D_j\mid\mathcal Q_{j+1})\right|\right\|_{L^p}
\le C_{r,p}\epsilon^r .
\quad}
\tag{RF3}
\]

The estimate is uniform in J and in the intermediate sigma-fields. It also holds under a fixed original smooth-source tilt, with its source-dependent constant.

2. The nonnegative exact one-step corrections

\[
w_j=\log E[e^{D_j}\mid\mathcal Q_{j+1}],
\qquad S=\sum_{j=0}^{J-1}w_j
\tag{RF4}
\]

obey ||S||_Lp<=C_p epsilon squared. Their leading term is one half of the positive conditional-variance bracket, with an O(epsilon cubed) remainder in every fixed Lp.

3. Draw the coarsest record with density proportional to exp(M_J), and restore each finer record using its original conditional transition tilted by exp(D_j-w_j). This defines an exactly normalized probability law on the **complete original spin configuration**, with density

\[
\frac{d\widetilde\mu_X}{d\mu}
 =\frac{e^{X-S}}{E e^{M_J}}.
\tag{RF5}
\]

Relative to the true source-tilted spin law d mu_X/d mu=exp(X)/E exp(X), it satisfies

\[
\boxed{\quad
D(\mu_X\|\widetilde\mu_X)
 +D(\widetilde\mu_X\|\mu_X)
\le C\epsilon^4,\qquad
\|\mu_X-\widetilde\mu_X\|_{\rm TV}\le C\epsilon^2.
\quad}
\tag{RF6}
\]

This restores the conditional source response at every stage. It improves the O(epsilon squared) full-spin KL error obtained by tilting only the terminal predictor and leaving all conditional distributions unchanged.

The exact original retained laws and their backward kernels remain inputs. Their spatial locality and a closed effective interaction class are not established. The bounds above concern a stable smooth-source response budget through actual conditional integrations, not a construction of the critical fixed point.

## 2. Actual nested multipole records and the terminal flow bound

Fix an integer k>=0. At dyadic block side m_j=2^j retain, in every aligned cube B of m_j fine sites per side,

\[
Y_{B,\alpha}
 =\sum_{x\in B}(x-x_B)^\alpha\sigma_x,
\qquad |\alpha|\le k.
\tag{RF7}
\]

These records are exactly nested. If B is a union of finer cubes A, the binomial identity gives

\[
Y_{B,\alpha}
=\sum_{A\subset B}\sum_{\gamma\le\alpha}
 \binom{\alpha}{\gamma}
 (x_A-x_B)^{\alpha-\gamma}Y_{A,\gamma}.
\tag{RF8}
\]

Thus the coarser record is a deterministic function of the finer record. At m_0=1 the degree-zero records are the original individual spins, so Q_0 is the full spin sigma-field.

Let

\[
X_a(f)=b_a\sum_x f(ax)\sigma_x,\qquad b_a=P^{-1}(a^3),
\]

or take a fixed finite real linear combination of such fields. All sums are absolutely convergent at every fixed mesh. The source bounds SG4 and SG21 give uniform exponential moments for any fixed bounded set of source coefficients.

For the terminal physical block side ell=a m_J<=1, RG32--RG36 give a deterministic block-polynomial source T which is Q_J-measurable, and a block-Neumann flow for F=X-T of energy

\[
\mathcal E_a(f)
\le C_{k,f}\,b_a^2a^{-5}\ell^{2k+4}.
\]

Since X-M_J=F-E[F|Q_J], Gaussian domination and conditional centering give (RF2) with

\[
\boxed{\quad
\epsilon_a^2=\frac{4\mathcal E_a(f)}{\beta_c}
\le C_{k,f,\beta_c}\,b_a^2a^{-5}\ell^{2k+4}
\le C_{k,f}\,a^{-1/2}\ell^{2k+4}.
\quad}
\tag{RF9}
\]

The last inequality uses only the actual pressure lower bound P(h)>=c h^(4/3), already sourced in RS3. No pressure exponent hypothesis is introduced.

The theorem below allows any intermediate nested sigma-fields between Q_0 and this terminal Q_J. Extra intermediate records, or retaining additional information at the terminal stage, cause no loss provided the terminal polynomial source remains measurable and the same deterministic flow can be used. A spin-dependent choice of the flow is not covered by this assertion.

## 3. Martingale energy controlled by the terminal residual

Reverse the order of the sigma-fields:

\[
\mathcal F_\ell=\mathcal Q_{J-\ell},\qquad
N_\ell=E[R\mid\mathcal F_\ell]
      =M_{J-\ell}-M_J,\qquad 0\le\ell\le J.
\tag{RF10}
\]

Then N is a real martingale with N_0=0, N_J=R. Its increments d_ell=N_ell-N_(ell-1) are precisely the D_j in reverse order. Write

\[
N^*=\max_{0\le\ell\le J}|N_\ell|,
\qquad Q_N=\sum_{\ell=1}^J d_\ell^2 .
\]

The increments are orthogonal in L2. For a vector of fixed source profiles the exact matrix version is

\[
\sum_j E[D_jD_j^{\mathsf T}]
=\operatorname{Cov}(X)-\operatorname{Cov}(M_J)
=E[RR^{\mathsf T}]\succeq0.
\tag{RF11}
\]

### A maximal bound with no union over scales

For s>0 the process E[e^(sR)|F_ell] is a positive martingale and dominates exp(s N_ell) by conditional Jensen. Stopping at the first level where N_ell>=u, or using the finite positive-martingale maximal inequality, gives

\[
\Pr\{\max_\ell N_\ell\ge u\}
\le e^{-su}Ee^{sR}.
\]

Apply the same argument to -N and optimize s=u/epsilon squared:

\[
\boxed{\quad
\Pr(N^*\ge u)\le 2e^{-u^2/(2\epsilon^2)}.
\quad}
\tag{RF12}
\]

Consequently ||N*||_Lp<=C_p epsilon and E exp(c N*) is bounded for every fixed c when epsilon<=1, uniformly in J.

The one external martingale theorem used here is the standard discrete Burkholder--Davis--Gundy square-function inequality, in the exact finite-martingale form of Beiglbock--Siorpaes, Theorem 1.1. Together with (RF12), it gives

\[
\boxed{\quad
\|Q_N\|_{L^p}
\le C_p\|N^*\|_{L^{2p}}^2
\le C_p\epsilon^2,\qquad p\ge1.
\quad}
\tag{RF13}
\]

Its constant does not depend on the number of increments. A primary published version and exact theorem location are recorded below.

### A predictable projection estimate

For nonnegative F_ell-measurable A_ell and p>1,

\[
\left\|\sum_{\ell=1}^J
      E[A_\ell\mid\mathcal F_{\ell-1}]\right\|_{L^p}
\le p\left\|\sum_{\ell=1}^J A_\ell\right\|_{L^p}.
\tag{RF14}
\]

Here is the short proof. For H>=0 with ||H||_Lq<=1, q=p/(p-1), conditioning each summand and then Holder give

\[
E H\sum_\ell E[A_\ell\mid\mathcal F_{\ell-1}]
\le E\left[\left(\sum_\ell A_\ell\right)
       \max_\ell E[H\mid\mathcal F_{\ell-1}]\right]
\le p\left\|\sum_\ell A_\ell\right\|_{L^p}.
\]

The last step is Doob's Lq maximal bound. It follows directly by stopping the nonnegative martingale Y_ell=E[H|F_ell] at its first crossing of lambda: lambda Pr(Y*>=lambda)<=E[H 1_(Y*>=lambda)]. Multiply by q lambda^(q-2), integrate, and use Holder to obtain ||Y*||_Lq<=q/(q-1)||H||_Lq=p||H||_Lq. Duality proves (RF14). Nonnegative truncation justifies the calculation before integrability is known.

The endpoint p=1, when needed, follows simply by taking expectations. Bounds for every fixed p below use either (RF14) or a larger exponent.

## 4. Absolute connected-response budgets over all stages

Conditional centering makes the first conditional cumulant of d_ell zero. For r>=2, the moment-cumulant formula and conditional Holder imply

\[
|\kappa_r(d_\ell\mid\mathcal F_{\ell-1})|
\le C_r E[|d_\ell|^r\mid\mathcal F_{\ell-1}].
\tag{RF15}
\]

Indeed every surviving partition has block sizes at least two. The product of conditional moments with total degree r is bounded by the conditional absolute r-th moment. There are finitely many partitions, with constants depending only on r.

Apply (RF14), then the deterministic inequality

\[
\sum_\ell|d_\ell|^r
\le (2N^*)^{r-2}Q_N.
\]

Equations (RF12)--(RF13) and Holder give

\[
\left\|\sum_\ell
 |\kappa_r(d_\ell\mid\mathcal F_{\ell-1})|\right\|_{L^p}
\le C_{r,p}\epsilon^r,
\]

which is (RF3). The same argument works for any fixed collection of mixed source derivatives, by expanding the mixed conditional cumulant and bounding the finitely many martingales by the sum of their maxima and quadratic variations.

In particular the nonnegative conditional-variance bracket

\[
B=\sum_jE[D_j^2\mid\mathcal Q_{j+1}]
\tag{RF16}
\]

obeys

\[
\|B\|_{L^p}\le C_p\epsilon^2,\qquad
\operatorname{Var}(B)\le C\epsilon^4.
\tag{RF17}
\]

This controls fluctuations of an **aggregate random conditional covariance across all integrations**, not just its mean. It uses no spatial decay of the retained geometry.

### Stability under a fixed original smooth-source tilt

Let d mu_H/d mu=exp(H)/E exp(H), where H is any fixed real combination of pressure-normalized Schwartz fields, with coefficients in a fixed compact set. The original source bound gives E exp(2H)<=C and E exp(H)>=1. For every random A,

\[
\|A\|_{L^p(\mu_H)}
\le (Ee^{2H})^{1/(2p)}\|A\|_{L^{2p}(\mu)}.
\tag{RF18}
\]

Thus (RF3), (RF17), and the estimates below hold under these actual source tilts with the same powers of epsilon. The increments need not remain martingale differences under mu_H; the proof transfers the already established zero-source norm by (RF18). An arbitrary unbounded retained background potential is not included in this tilted statement.

## 5. The accumulated exact conditional source correction

The corrections in (RF4) are nonnegative by conditional Jensen. Since E[d_ell|F_(ell-1)]=0,

\[
0\le w_{J-\ell}
\le E[e^{d_\ell}-1-d_\ell\mid\mathcal F_{\ell-1}]
\le \tfrac12
 E[d_\ell^2e^{|d_\ell|}\mid\mathcal F_{\ell-1}].
\]

The sum of the quantities inside the conditional expectations is at most exp(2N*) Q_N. Using (RF14), Holder, (RF12), and (RF13) proves

\[
\boxed{\quad
\|S\|_{L^p(\mu)}\le C_p\epsilon^2,\qquad
\|S\|_{L^p(\mu_H)}\le C_{p,H}\epsilon^2 .
\quad}
\tag{RF19}
\]

There is no factor J, no need to sum separate scale-dependent Gaussian proxies, and no assumption that increments are independent.

For the leading covariance term, put

\[
a_\ell=E[e^{d_\ell}-1-d_\ell\mid\mathcal F_{\ell-1}]\ge0.
\]

Taylor's remainder gives

\[
\left|a_\ell-\tfrac12E[d_\ell^2\mid\mathcal F_{\ell-1}]\right|
\le\tfrac16E[|d_\ell|^3e^{|d_\ell|}
                    \mid\mathcal F_{\ell-1}],
\]

while 0<=a_ell-log(1+a_ell)<=a_ell squared/2. The predictable projection estimate controls the sum of the first remainders by exp(2N*) times (2N*)Q_N, whose Lp norm is O(epsilon cubed). The second remainder sum is bounded by one half of (sum a_ell) squared, whose Lp norm is O(epsilon to the fourth power) by the proof of (RF19). Hence

\[
\boxed{\quad
\|S-\tfrac12 B\|_{L^p(\mu_H)}
\le C_{p,H}\epsilon^3.
\quad}
\tag{RF20}
\]

If every increment is conditionally symmetric, its conditional cubic moment vanishes and the same proof with a fourth-order remainder improves the right side to C epsilon to the fourth power. Such conditional symmetry is not assumed for the actual multipole hierarchy.

The finite-order response budget (RF3) does not assert a uniform complex zero-free disk for each conditional generating function at every retained record. That stronger pointwise analytic claim is unnecessary for (RF19)--(RF20).

## 6. A normalized multiscale reconstruction of the tilted spin law

Let K_j denote the original conditional distribution of the finer Q_j record given Q_(j+1). These are regular conditional probabilities on countable products of finite or countable record spaces. For every fixed a and J they exist; a consistent almost-sure version suffices.

Define a reconstruction as follows:

* sample the Q_J record from its original marginal tilted by exp(M_J)/Z_J, where Z_J=E exp(M_J);
* given Q_(j+1), sample the next finer record using the normalized kernel

\[
\widetilde K_j
 =e^{D_j-w_j}K_j,\qquad j=J-1,\ldots,0.
\tag{RF21}
\]

The conditional integral of this density is exactly one by the definition of w_j. Since Q_0 contains every original spin, this gives a probability law on the complete configuration.

Multiplying the factors and using M_0=X gives the density (RF5). Normalization can also be checked without any kernel notation:

\[
E_\mu e^{X-S}
=E_\mu e^{M_J}
=Z_J.
\tag{RF22}
\]

To prove this, first condition on Q_1 and remove exp(D_0-w_0), whose conditional mean is one. All remaining factors are Q_1-measurable. Repeat through Q_J. The same argument works for any finite nested hierarchy.

### Global relative entropy without an accumulation in the number of scales

Put Z_0=E exp(X), d=log(Z_0/Z_J), and S as in (RF4). The exact density ratio is

\[
\frac{d\widetilde\mu_X}{d\mu_X}=e^{d-S},
\qquad
d=-\log E_{\mu_X}e^{-S}.
\tag{RF23}
\]

Since S>=0, Jensen gives 0<=d<=E_muX S. Therefore

\[
D(\mu_X\|\widetilde\mu_X)
=E_{\mu_X}S+\log E_{\mu_X}e^{-S}
\le\tfrac12E_{\mu_X}S^2.
\tag{RF24}
\]

The inequality follows from exp(-s)<=1-s+s squared/2 for s>=0 and log y<=y-1. It needs no unproved exponential moment of S.

In the reverse direction,

\[
\begin{split}
D(\widetilde\mu_X\|\mu_X)
 &=d-\frac{E_{\mu_X}[S e^{-S}]}
               {E_{\mu_X}e^{-S}}\\
 &\le E_{\mu_X}S-E_{\mu_X}[S e^{-S}]
 \le E_{\mu_X}S^2,
\end{split}
\tag{RF25}
\]

because E exp(-S)<=1 and 1-exp(-s)<=s. Apply (RF19) with H=X to prove (RF6).

In particular this is an estimate on arbitrary bounded observables of the entire spin configuration, including observables which are not smooth-field tests. Pinsker gives their total-variation control. For polynomial functions of finitely many pressure-normalized smears, the same O(epsilon squared) expectation error follows from the Hellinger Cauchy--Schwarz inequality and uniform moments under both measures. The latter hold because

\[
\frac{d\widetilde\mu_X}{d\mu_X}\le e^d,
\qquad d\le E_{\mu_X}S=O(\epsilon^2),
\tag{RF26}
\]

and the true source tilt has all the required uniform moments.

The reconstruction is a mathematical measure construction. Computing its true predictors or conditional kernels remains a separate problem; none is replaced by an assumed local Ising law.

### Comparison of two integration schedules

Two finite nested schedules with the same accurate terminal retained sigma-field, or with terminal flow scales both bounded by epsilon, each satisfy (RF6). Hence their reconstructed laws differ in total variation by at most C epsilon squared, independently of how many intermediate records are inserted. This is stability of the source reconstruction under a change of integration schedule, not uniqueness of the underlying continuum tangent.

There is also a useful exact scalar telescoping identity for the predictor-only tilted laws d mu_j/d mu=exp(M_j)/Z_j:

\[
\sum_{j=0}^{J-1}D(\mu_{j+1}\|\mu_j)
=\sum_j\log\frac{Z_j}{Z_{j+1}}
=\log\frac{Z_0}{Z_J}.
\tag{RF27}
\]

Each equality uses E[D_j|Q_(j+1)]=0. Its O(epsilon squared) endpoint bound is weaker than the reconstructed full-law O(epsilon to the fourth power) in (RF6), because the reconstruction restores the conditional source response.

## 7. Actual mesh rates through a growing number of scales

For terminal ell comparable to a^theta, 0<theta<1, and fixed degree k, put

\[
\gamma=(2k+4)\theta-\tfrac12.
\]

When gamma>0, the actual pressure normalization gives

\[
\epsilon_a^2=O(a^\gamma),\qquad
J=O(\log(1/a)).
\]

All the previous estimates apply uniformly through this growing number of integrations:

\[
\begin{array}{ll}
\displaystyle
\left\|\sum_j|\kappa_r(D_j\mid Q_{j+1})|\right\|_{L^p(\mu_H)}
 =O(a^{r\gamma/2}),& r\ge2,\\[4pt]
\|S\|_{L^p(\mu_H)}=O(a^\gamma),&
\|S-\tfrac12B\|_{L^p(\mu_H)}=O(a^{3\gamma/2}),\\[4pt]
D(\mu_X\|\widetilde\mu_X)+D(\widetilde\mu_X\|\mu_X)
 =O(a^{2\gamma}),&
\|\mu_X-\widetilde\mu_X\|_{\rm TV}=O(a^\gamma).
\end{array}
\tag{RF28}
\]

For k=0 and theta=1/3, gamma=5/6. Thus a hierarchy from individual spins to physical block side a^(1/3) has full-spin source-reconstruction KL error O(a^(5/3)) and total variation O(a^(5/6)), without a logarithmic penalty for its O(log(1/a)) levels.

For any fixed 0<theta<1 a finite k can make gamma positive. The number of retained moments per block is fixed once k is chosen. No statement is made about a mesh-dependent unbounded polynomial degree or about keeping ell fixed in physical units.

## 8. What is now controlled, and what is not

The one-stage smooth-source bounds now survive an arbitrarily refined chain of exact integrations. Conditional connected responses are absolutely summable over stages in a concrete Lp norm; the accumulated random covariance correction has all fixed moments controlled; and restoring the source-tilted conditional channels yields a fourth-order approximation to the entire tilted spin law.

The proof uses only the terminal Gaussian flow bound, actual conditional expectations in the original state, its source envelope, and a standard discrete martingale square-function theorem. It never assumes that an induced retained measure is again an Ising measure or inherits the original Lee--Yang property.

The following obligations remain:

* estimating the unperturbed retained law and the actual conditional predictors in a spatially local norm;
* expressing the backward kernels by an interaction class which closes under iteration;
* proving rooted disagreement-cluster uniform integrability or another spatial response estimate;
* obtaining the nonzero fixed-power full scaling limit, its higher-moment uniqueness, and special conformal covariance.

In particular, at zero source the reconstruction is exactly the original measure. The theorem controls how a smooth source propagates through its exact retained hierarchy; it does not independently construct or approximate that zero-source hierarchy. An unlimited number of intermediate integrations also does not overcome an inaccurate terminal record: the small parameter must still be supplied by (RF2).

## Source and derivation record

* [replica-geometry.md](replica-geometry.md), RG31--RG39: deterministic multipole records, the terminal block-Neumann flow, and the pressure-scale error. Those unchanged results are used as inputs.
* [source-growth.md](source-growth.md), SG4 and SG21: original-state exponential source control. [conditional-fluctuation.md](conditional-fluctuation.md), CF13--CF16: Gaussian domination and conditional centering.
* M. Beiglbock and P. Siorpaes, *Pathwise versions of the Burkholder--Davis--Gundy inequality*, Bernoulli 21(1) (2015), 360--373, [arXiv:1305.6188v2](https://arxiv.org/pdf/1305.6188), [DOI:10.3150/13-BEJ570](https://doi.org/10.3150/13-BEJ570). Theorem 1.1 on the first PDF page gives the finite discrete martingale inequality E[N]^(p/2)<=a_p E(N*)^p used in (RF13); no continuous-time extension or sharp constant is required.

The maximal exponential estimate, dual predictable projection, conditional-cumulant budget, reconstruction density, and entropy bounds are derived explicitly above. No independent audit, numerical experiment, formal verification, or claim of literature novelty is made.
