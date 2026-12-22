# The actual retained magnetic experiment: whole-axis Fisher response and a local reconstruction

Date: 2026-10-28 (America/Los_Angeles). Twelfth natural exploration batch, starting from main `c57b8aa9f61e0632805d176b9c71d14f48c480ec`. The complete unit `ENTRY.md` was reread. This is an author derivation, without an added independent review. The prescribed critical free nearest-neighbor Ising law, the fixed pure-power normalization, and the completion quantifiers in `input/problem.md` are unchanged.

## 1. Outcome

The actual magnetic experiment on a retained record has a source-dependent score. Its nonlinear Fisher response can now be compared with the original source on the **entire real strength axis**. This is derived directly from the actual conditional law. It is not obtained by differentiating the previous pressure approximation for the zero-field predictor.

Let `X` be a nonzero positive summable source in the original zero-field Ising state, let `Q` be a spin-flip invariant actual record, and put
\[
\mu_t(d\sigma)=e^{tX-P_X(t)}\mu(d\sigma),\qquad
\nu_t=\mu_t\circ Q^{-1},\qquad
M_t=E_t[X\mid Q].
\tag{RF1}
\]
Here `Q` denotes either the record variable or its sigma algebra. Define
\[
S=\operatorname{Var}_0X,\quad K=-\kappa_4(X)>0,
\quad I_X(t)=\operatorname{Var}_tX,
\quad I_Q(t)=\operatorname{Var}_t M_t,
\]
\[
r_X(t)=S-I_X(t),\qquad
r_Q(t)=I_Q(0)-I_Q(t).
\tag{RF2}
\]
`I_Q` is the Fisher information of the actual family `nu_t`: its score is `M_t-E_tX`. In general it is not the variance of the zero-field predictor under its own exponential tilt.

Suppose that the actual conditional pair model satisfies, for every record and every real `t`,
\[
\operatorname{Var}_t(X\mid Q)\le D.
\tag{RF3}
\]
This is available for ordinary finite separator interiors from the earlier DSS argument. The companion [normalization-10.md](normalization-10.md), PM17--PM22, supplies it for the connected complement of every fixed periodic point record, with
\[
D=\chi_m\sum_{x\notin(m\mathbb Z)^3}w_x^2,
\qquad X=\sum_xw_x\sigma_x.
\tag{RF4}
\]
For `D<=S`, the new general theorem is
\[
\boxed{
\sup_{t\ne0}\left|\frac{r_Q(t)}{r_X(t)}-1\right|
\le84\frac{DS}{K}+\sqrt3\frac D{\sqrt K}
\le(84+\sqrt6)\frac{DS}{K}.
}
\tag{RF5}
\]
Consequently the slow full-real-scale point spacing constructed in PM32 preserves the entire original nonlinear Fisher deficit, in addition to its already paid pressure and Mellin budget. The retained marginal remains the actual interacting critical law.

For ordinary separator interiors, the earlier even-local response pays a sharper coefficient. With the source-geometric quantities `A,T,C` defined in WS23, put
\[
\Gamma=\tfrac14\mathcal A+4\mathcal T+\tfrac{19}{2}\mathcal C.
\]
Then
\[
\boxed{
\sup_{t\ne0}\left|\frac{r_Q(t)}{r_X(t)}-1\right|
\le\frac{6\Gamma}{K}+\frac{\sqrt3D}{\sqrt K}.
}
\tag{RF6}
\]
There is no random-variance mixture term `D^2` in `Gamma`. The actual Fisher loss is an averaged conditional variance, so that particular mixture does not enter its exact identity. For the variance-normalized Poisson source, the paid spacing `m=O(R^(3/8)/log(2+R)^(1/6))` therefore also preserves this complete Fisher response.

A second result treats a finite vector of arbitrary **signed** source profiles. Uniform conditional mass supplies a parameter-independent zero-field reconstruction kernel for the whole magnetic experiment. Its average forward KL loss is at most `d|h|^2/2`, the entire Fisher information matrix loses at most `d I`, and the actual record family is within KL `d^2|h|^4/32` in either direction of the bare vector-predictor family. Under the point-mass diagonal, the reconstruction can be restricted to a physically vanishing enlargement of a macroscopic finite box. Sections 6--9 give the exact objects and bounds.

These results carry the original response to a sparse local record. They do not show that its macroscopic amplitude is positive, select an exponent, or prove scale stability of the critical retained marginal.

## 2. Input and provenance

The following adopted statements have distinct scopes.

* [retained-response-10.md](https://github.com/TheorySwampland/ising-model-cache/blob/c57b8aa9f61e0632805d176b9c71d14f48c480ec/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-10.md), blob `981a2a1205016fcff6425e79cc5e61f324d080a3`, was read in full. WS6--WS13 give the bounded even and odd local responses under the original physical source tilt. WS14--WS17 give the actual finite-cell conditional cumulants. WS28--WS30 give the original positive-source Lee--Yang factorization and its fourth scale. WS36--WS40 pay the source-geometric separator quantities. The previous note expressly did not differentiate its predictor-pressure estimate into a whole-axis susceptibility theorem; the score argument below supplies a different, direct statement for the actual record family.
* [retained-response-09.md](https://github.com/TheorySwampland/ising-model-cache/blob/c57b8aa9f61e0632805d176b9c71d14f48c480ec/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-09.md), blob `8348a0145f429c1659ee1712beb4d38a6d001539`, supplies the earlier complete fourth-contact ledger and the same actual source budgets. Its even-function duplication argument is an existing input, not a new theorem here.
* The companion [normalization-10.md](normalization-10.md), PM2--PM19, owns the strict critical-temperature gap of the periodically punctured hidden graph, its exponential correlation bound, and the arbitrary-field uniqueness and conditional source bound. It was read in full for this application. The point-mass proof is not repeated here. In particular, the uniform point-record bound used below is not inferred from the older unconditional edge-flow estimate.
* The arbitrary-real-field input in those manuscripts is Ding--Song--Sun, Corollary 1.3. It gives entrywise truncated covariance domination on the same finite ferromagnetic pair graph. For signed vectors below, absolute values and a Schur bound are taken explicitly. No full signed Loewner comparison is imported from that entrywise statement.
* The original variance and Binder bounds used in PM30 remain the previously attributed Phase 1/session-2 inputs. They are used only to pay a stated relative error. No lower bound independent of scale for the Binder defect is asserted.

The generic score and entropy calculations are proved below. The same-record conditional-expectation tower and the law of total covariance are elementary identities; the new applications are their whole-axis nonlinear compensation and their joint use with the point-record mass.

## 3. The actual score, its Fisher loss, and its derivatives

Write the actual conditional log moment-generating function as
\[
C_t(Q)=\log E_0[e^{tX}\mid Q],\qquad
M_t=\partial_t C_t,
\]
\[
V_t=\partial_t^2C_t,\qquad
T_t=\partial_t^3C_t,\qquad
U_t=\partial_t^4C_t.
\tag{RF7}
\]
Thus `V_t,T_t,U_t` are the second, third, and fourth cumulants of `X` in its actual source-tilted conditional kernel. All identities initially hold for finite sources on a finite graph. At fixed lattice scale a summable spin source is bounded; source truncation and the displayed uniform conditional bounds pass them to the prescribed infinite state.

The density of the actual record is
\[
\frac{d\nu_t}{d\nu_0}(Q)=\exp\{C_t(Q)-P_X(t)\}.
\]
Differentiating this exact density gives
\[
\partial_t\log\frac{d\nu_t}{d\nu_0}
=M_t-E_tX.
\tag{RF8}
\]
The law of total variance consequently gives
\[
\boxed{I_X(t)-I_Q(t)=d(t),\qquad d(t):=E_tV_t.}
\tag{RF9}
\]
The expectation may be taken under either the full physical law or its actual record marginal. No predictor-tilted law is substituted. In particular,
\[
\boxed{r_Q(t)-r_X(t)=d(t)-d(0).}
\tag{RF10}
\]
The subtraction `I_Q(0)` is essential. Replacing it by `S` would retain the constant information loss at zero strength.

Under RF3, the conditional log normalizer at any real source has second derivative at most `D`. Integrating in a further real increment gives a centered sub-Gaussian bound with proxy `D` in every such conditional kernel. Its tail integral gives a centered fourth moment at most `16D^2`, and hence
\[
0\le V_t\le D,\qquad |T_t|\le4D^{3/2},\qquad |U_t|\le19D^2
\quad(t\in\mathbb R).
\tag{RF11}
\]
The third bound is a magnitude estimate; it does not assign a negative sign to a mixed-boundary fourth cumulant.

Differentiating an actual tilted expectation gives the following exact formula:
\[
\boxed{
d''(t)=E_tU_t+2\operatorname{Cov}_t(T_t,X)
       +\kappa_t(V_t,X,X).
}
\tag{RF12}
\]
Indeed `d'=E_tT_t+Cov_t(V_t,X)`, and differentiating its two terms yields RF12. Here
\[
\kappa_t(V_t,X,X)
=\operatorname{Cov}_t\bigl(V_t,(X-E_tX)^2\bigr).
\tag{RF13}
\]
The original positive-source Ising law obeys `Var_tX<=S` for all real `t`, by its original GHS/Lee--Yang input and spin flip. RF11, Cauchy--Schwarz, and RF13 give
\[
|E_tU_t|\le19D^2,
\qquad
2|\operatorname{Cov}_t(T_t,X)|\le8D^{3/2}\sqrt S,
\]
\[
|\kappa_t(V_t,X,X)|\le D\operatorname{Var}_tX\le DS.
\tag{RF14}
\]
For the last inequality, both `E_t[V_t(X-E_tX)^2]` and `E_tV_t Var_tX` belong to the interval `[0,D Var_tX]`; their difference has magnitude at most its length.

Set
\[
\Gamma_{\rm gen}
=\tfrac12\bigl(19D^2+8D^{3/2}\sqrt S+DS\bigr).
\tag{RF15}
\]
Spin flip maps `nu_t` to `nu_{-t}` and `V_t(Q)` to `V_{-t}(-Q)`, so `d` is even and `d'(0)=0`. Taylor integration of RF12--RF14, together with `0<=d(t)<=D`, proves
\[
\boxed{
|d(t)-d(0)|\le\min\{\Gamma_{\rm gen}t^2,D\}.
}
\tag{RF16}
\]
This estimate holds on the entire real axis. If `D<=S`, then `Gamma_gen<=14DS`. This is a direct derivative calculation with uniformly bounded conditional cumulants, not a derivative of a pressure error bound.

## 4. The original fourth scale pays the complete Fisher denominator

Use the original paired Lee--Yang product, with the source and normalization unchanged:
\[
P_X(t)=g t^2+\sum_j\log(1+\lambda_jt^2),
\qquad \lambda_j>0,\quad g\ge0,
\]
\[
K=12\sum_j\lambda_j^2,
\qquad q=\sqrt{K/12},\qquad 0<\lambda_j\le q.
\tag{RF17}
\]
At a fixed bounded source the Gaussian factor is absent, but it cancels from the calculation in either case. Differentiating this original factorization is justified by its convergent root sums and yields
\[
r_X(t)
=\sum_j\frac{2\lambda_j^2t^2(3+\lambda_jt^2)}{(1+\lambda_jt^2)^2}
\ge\frac{2q^2t^2}{1+qt^2}>0
\qquad(t\ne0).
\tag{RF18}
\]
The inequality uses `(3+u)/(1+u)^2>=1/(1+u)` and `lambda_j<=q` term by term. It does not posit a root of size exactly `q`.

Suppose any argument has paid
\[
|d(t)-d(0)|\le\min\{\Gamma t^2,D\}.
\tag{RF19}
\]
For `x=t^2>0`, RF10 and RF18 give the relative bound
\[
\frac1{2q^2}\min\{\Gamma,D/x\}(1+qx).
\]
The first branch increases with `x`, the second decreases, and they meet at `x=D/Gamma` when both constants are nonzero. Their common value proves
\[
\boxed{
\sup_{t\ne0}\left|\frac{r_Q(t)}{r_X(t)}-1\right|
\le\frac\Gamma{2q^2}+\frac D{2q}
=\frac{6\Gamma}{K}+\frac{\sqrt3D}{\sqrt K}.
}
\tag{RF20}
\]
Zero cases follow directly. Taking `Gamma=Gamma_gen<=14DS` proves the first inequality in RF5. Finally `K<=2S^2`, because `EX^4>=S^2`, implies
\[
\sqrt3 D/\sqrt K\le\sqrt6 DS/K,
\]
proving its second inequality.

All ratios in RF20 are invariant under multiplying `X` by a positive deterministic amplitude. When the right side is less than one, the actual record Fisher information is strictly smaller than its zero-field value at every nonzero physical source strength. Neither monotonicity of `I_Q(t)` as a function of `|t|` nor a Lee--Yang representation for the record score is asserted.

## 5. The sharper finite-interior payment and the point-record application

### Ordinary separators

For the actual disjoint finite interiors of WS14, let
\[
D_I=w_I G_{I,0}^{\rm f}w_I,\qquad
D=\sum_I D_I,\qquad
h_I=\sum_{a\in\partial I}(Gw)_a,
\]
\[
\mathcal A=\sum_I D_Ih_I^2,\quad
\mathcal T=\sum_I D_I^{3/2}h_I,\quad
\mathcal C=\sum_I D_I^2.
\tag{RF21}
\]
Write `V_I,T_I` for the zero-source conditional variance and third cumulant in cell `I`. The same arbitrary-field fourth-cumulant estimate as RF11 gives, record by record on every real interval,
\[
\left|V_{I,t}-V_I-tT_I\right|
\le\tfrac{19}{2}D_I^2t^2.
\tag{RF22}
\]
The already proved original physical-tilt bounds WS12--WS13 give
\[
|E_tV_I-E_0V_I|\le\tfrac14D_Ih_I^2t^2,
\qquad |E_tT_I|\le4D_I^{3/2}h_I|t|.
\tag{RF23}
\]
For negative `t`, the same statements follow by spin flip. Conditional independence makes `V_t=sum_I V_{I,t}`; no independence of the boundary records is used. Sum RF22--RF23 to obtain
\[
|d(t)-d(0)|\le
\left(\tfrac14\mathcal A+4\mathcal T+\tfrac{19}{2}\mathcal C\right)t^2.
\tag{RF24}
\]
Together with `0<=d(t)<=D`, this is RF19 with the coefficient in RF6. Its absence of a `Var(V)` or `D^2` mixture term follows from the exact Fisher identity RF9, rather than from discarding a contribution to a cumulant or a pressure.

For the variance-one Poisson source of WS1, the existing payments yield
\[
\boxed{
\sup_{t\ne0}\left|r_Q(t)/r_X(t)-1\right|
\le C_s\left[
\frac{m^6R^{-3}+m^{13/2}R^{-13/3}+m^7R^{-17/3}}{B_{R,c}}
+\frac{m^2R^{-4/3}}{\sqrt{B_{R,c}}}
\right].
}
\tag{RF25}
\]
The same inherited all-real-scale Binder growth used in WS39--WS40 therefore pays
\[
\boxed{
m=O\!\left(R^{3/8}/[\log(2+R)]^{1/6}\right)
\ \Longrightarrow\ 
\sup_{t\ne0}|r_Q(t)/r_X(t)-1|\longrightarrow0,
}
\tag{RF26}
\]
uniformly in real centers. The full ordinary separator record is kept, and terminal-cell contacts are included.

### Periodic point records

For `Q_m=(mZ)^3`, PM17--PM22 give RF3 with RF4 at every fixed `m`. For the broad positive source `w_x=b p((x-c)/R)`, the same companion gives
\[
\frac{DS}{K}\le C_s\frac{\chi_mR^{-4/3}}{B_{R,c}}.
\tag{RF27}
\]
The deterministic slow diagonal `m(R)` in PM32 makes this tend to zero uniformly in the real center. In particular `D<=S` eventually, since `D/S<=2DS/K`. RF5 proves the point-record counterpart of RF26 on this full real-scale diagonal, at the unchanged original amplitude as well as at variance one.

The statement concerns the score of the actual point marginal under the original physical source. It does not assign a polynomial bound to `chi_m`, and does not add conditional locality to the older polynomial sparse spacings by assumption. The old polynomial source-transport result and the new slow-diagonal conditional-mass result have different quantitative premises.

For nested actual records `Q_2` contained in `Q_1`, the source-dependent tower holds at each physical strength:
\[
E_t[X\mid Q_2]=E_t[E_t[X\mid Q_1]\mid Q_2].
\tag{RF28}
\]
Fisher information decreases under this coarsening by another exact conditional variance. The terminal bounds above are applied directly; no factor counting the number of intervening levels is introduced.

## 6. A vector of signed sources and the exact retained experiment

Let `X=(X_1,...,X_k)` be a finite vector of bounded summable spin sources, possibly signed, and define
\[
P(h)=\log E_0e^{h\cdot X},\qquad
\mu_h=e^{h\cdot X-P(h)}\mu_0,\qquad
\nu_h=\mu_h\circ Q^{-1},\quad h\in\mathbb R^k.
\tag{RF29}
\]
Assume that its actual conditional family has the uniform matrix bound
\[
0\preceq\operatorname{Cov}_h(X\mid Q)\preceq d I_k
\quad\text{for every real }h\text{ and every record}.
\tag{RF30}
\]
This is a hypothesis about all actual source fields in the same conditional pair model. It is supplied for points below. It is not inferred from the scalar pressure approximation alone.

Put `M=E_0[X|Q]`, and write
\[
C_h(Q)=\log E_0[e^{h\cdot X}\mid Q]
=h\cdot M(Q)+W_h(Q).
\tag{RF31}
\]
The conditional Hessian in RF30, integrated from zero, gives
\[
0\le W_h\le a(h):=\tfrac d2|h|^2,
\qquad |\nabla W_h|\le d|h|,
\qquad 0\preceq\nabla^2W_h\preceq dI_k.
\tag{RF32}
\]
All these are recordwise bounds. The actual physical record and the bare predictor family are
\[
\frac{d\nu_h}{d\nu_0}=e^{h\cdot M+W_h-P(h)},
\qquad
\frac{d\bar\nu_h}{d\nu_0}=e^{h\cdot M-P_M(h)},
\quad P_M(h)=\log E_0e^{h\cdot M}.
\tag{RF33}
\]
They need not agree. Their exact density ratio is
\[
\boxed{
\frac{d\nu_h}{d\bar\nu_h}
=\frac{e^{W_h}}{E_{\bar\nu_h}e^{W_h}}.
}
\tag{RF34}
\]
Let `K_0(Q,d sigma)` and `K_h(Q,d sigma)` denote the original zero-field and actual source-tilted conditional kernels. Thus `mu_h=nu_h K_h`, whereas `bar nu_h K_0` is the full-spin lift of the bare predictor experiment.

## 7. Forward and reverse information, with the actual denominator

For a bounded random variable `W` of range length at most `a`, consider `L(s)=log E e^{sW}` on `0<=s<=1`. Since every tilted variance is at most `a^2/4`, the integral formulas for `L'(1)-L(1)` and `L(1)-L'(0)` give
\[
D(P_W\Vert P)\le a^2/8,
\qquad D(P\Vert P_W)\le a^2/8,
\quad P_W=e^W P/Ee^W.
\tag{RF35}
\]
Apply this elementary bound to RF34. The exact actual record families satisfy
\[
\boxed{
D(\nu_h\Vert\bar\nu_h),\ D(\bar\nu_h\Vert\nu_h)
\le\frac{d^2|h|^4}{32}.
}
\tag{RF36}
\]
This quadratic information cost in the conditional variance ceiling concerns the record change of measure. It is distinct from the linear-order cost of reconstructing all hidden spins.

Inside one fixed record, the conditional exponential family gives
\[
D(K_h\Vert K_0)=h\cdot\nabla W_h-W_h
=\int_0^1 s\,h^T\nabla^2W_{s h}h\,ds
\le a(h),
\]
\[
D(K_0\Vert K_h)=W_h\le a(h).
\tag{RF37}
\]
The linear term `h.M` cancels in both expressions. The entropy chain rule now proves
\[
\boxed{
D(\mu_h\Vert\nu_hK_0)\le a(h),
\qquad
D(\nu_hK_0\Vert\mu_h)\le a(h).
}
\tag{RF38}
\]
Both reconstructions in RF38 use the same actual record distribution `nu_h`; the decoder `K_0` is independent of `h`. This is the actual hidden-information loss of the record experiment.

Combining RF36--RF37 also gives
\[
\boxed{
D(\mu_h\Vert\bar\nu_hK_0)
\le a(h)+a(h)^2/8.
}
\tag{RF39}
\]
In the reverse direction there is the sharper exact identity
\[
D(\bar\nu_hK_0\Vert\mu_h)=P(h)-P_M(h)\le a(h).
\tag{RF40}
\]
Indeed the density of the reconstructed law relative to `mu_0` is record measurable, and its expectation of `X-M` is zero. Formula RF40 is the multivariate version of the earlier reverse-entropy projection identity, now accompanied by the forward bound from the uniform conditional kernel.

With total variation normalized as half the `L^1` distance, the elementary Pinsker inequality gives
\[
\boxed{
\|\mu_h-\nu_hK_0\|_{\rm TV}\le\frac{\sqrt d\,|h|}{2},
\qquad
\|\nu_h-\bar\nu_h\|_{\rm TV}\le\frac{d|h|^2}{8}.
}
\tag{RF41}
\]
Thus the deterministic observation map has zero forward error, and the single parameter-independent reverse kernel has uniform error at most `sqrt(d)T/2` on `|h|<=T`. This is an explicit statistical-experiment equivalence estimate, including simultaneously all mixed signed source parameters in that ball. No uniform estimate under arbitrary additional nonlinear reweightings of the retained record is claimed.

## 8. Full Fisher matrices and source-dependent score

The exact vector score of the actual record family is
\[
s_Q(h)=E_h[X\mid Q]-E_hX
=M+\nabla W_h-E_hX.
\tag{RF42}
\]
Write
\[
\mathcal I_X(h)=\operatorname{Cov}_hX,
\qquad
\mathcal I_Q(h)=\operatorname{Cov}_{\nu_h}(E_h[X\mid Q]).
\]
Total covariance, with RF30, yields the uniform full-parameter result
\[
\boxed{
0\preceq\mathcal I_X(h)-\mathcal I_Q(h)
=E_{\nu_h}\operatorname{Cov}_h(X\mid Q)
\preceq d I_k\qquad(h\in\mathbb R^k).
}
\tag{RF43}
\]
This applies at arbitrarily large real source strength; it has no factor growing with `|h|`. The fields in the conditional pair model may have either sign.

In particular, for compensated matrices
\[
\mathcal R_X(h)=\mathcal I_X(0)-\mathcal I_X(h),\qquad
\mathcal R_Q(h)=\mathcal I_Q(0)-\mathcal I_Q(h),
\]
one has
\[
\boxed{\|\mathcal R_Q(h)-\mathcal R_X(h)\|_{\rm op}\le d.}
\tag{RF44}
\]
The constant is `d`, rather than `2d`, because the difference of two matrices in the interval `[0,d I]` lies between `-d I` and `d I`. Positivity of either compensated matrix at a general signed multiparameter field is not inferred from this norm bound.

RF5 strengthens RF44 to a relative whole-axis bound along an original positive ray. It uses the evenness and derivative payment of the actual scalar Fisher loss, followed by the original positive-root denominator. Neither RF43 nor RF44 says that the nonlinear zero-field predictor has an inherited Lee--Yang spectrum, or that its own tilted covariance equals the actual-record Fisher information.

## 9. Payment for point records and a physically local decoder

Let
\[
X_i=\sum_xw_{i,x}\sigma_x,
\qquad Q_m=(m\mathbb Z)^3,
\qquad H_m=\mathbb Z^3\setminus Q_m.
\]
For any direction `v` and any actual mixed source field, PM17--PM19 give
\[
\operatorname{Var}_h(v\cdot X\mid Q_m)
\le\chi_m\sum_{x\in H_m}\left(\sum_i v_iw_{i,x}\right)^2.
\tag{RF45}
\]
Consequently RF30 holds with
\[
d=\chi_m\|A\|_{\rm op},
\qquad A_{ij}=\sum_{x\in H_m}w_{i,x}w_{j,x},
\qquad d\le\chi_m\sum_i\sum_{x\in H_m}w_{i,x}^2.
\tag{RF46}
\]
This uses the Schur bound for the hidden covariance on the **combined signed source** `sum_i v_i w_i`; no signed matrix domination has been deduced from entrywise DSS.

For any fixed finite collection of real Schwartz profiles and the original amplitude,
\[
w_{i,x}=c_\Phi R^{-(3-\Delta)}f_i((x-c)/R),
\qquad \tfrac12<\Delta<1,
\]
one gets, uniformly in real centers,
\[
d_R\le C_{f_1,\ldots,f_k,c_\Phi}\,
\chi_{m(R)}R^{2\Delta-3}\longrightarrow0
\tag{RF47}
\]
on the PM32 slow diagonal. This proves simultaneous convergence of the experiment distances in RF41 on every fixed parameter ball, as well as the full-parameter Fisher loss in RF43. It assumes no positive variance floor or convergence of the original field. A parameter radius `T_R` may itself tend to infinity whenever `d_R T_R^2` tends to zero.

The reverse kernel can also be made physically local for a macroscopic finite observation window. Let `Lambda_R` contain at most `C R^3` lattice sites. Retain the point spins in its lattice `r`-enlargement. Define `K_0^{Lambda_R,r}` by sampling the zero-source hidden pair model in that enlarged finite region with the retained points pinned to their observed values and a fixed, source-independent exterior boundary convention, then restricting to `Lambda_R`. Hidden exponential comparison in PM16--PM19, followed by monotone coupling of the extremal exterior spin conditions, gives
\[
\sup_\eta\left\|K_0(\eta,\cdot)|_{\Lambda_R}
-K_0^{\Lambda_R,r}(\eta,\cdot)\right\|_{\rm TV}
\le C_m|\Lambda_R|e^{-r/(2\xi_m)}.
\tag{RF48}
\]
The finite comparison graph is a subgraph of the same hidden graph; arbitrary pins and fields remain within PM17. For completeness, couple its plus and minus outer-boundary laws monotonically. At a site in `Lambda_R`, the disagreement probability is half the corresponding difference of means. Field interpolation bounds that difference by the zero-field covariance tail from that site to the outer boundary. A union bound over `Lambda_R` proves RF48. Any mixture of actual outer-boundary configurations, and the fixed free or pinned convention, lies between those extremal laws.

Apply the exact decoder bound RF41, data processing to `Lambda_R`, and then RF48:
\[
\boxed{
\sup_{|h|\le T_R}
\left\|\mu_h|_{\Lambda_R}
-\bigl(\nu_h K_0^{\Lambda_R,r}\bigr)|_{\Lambda_R}\right\|_{\rm TV}
\le\frac{\sqrt{d_R}T_R}{2}
+C_{m(R)}|\Lambda_R|e^{-r/(2\xi_{m(R)})}.
}
\tag{RF49}
\]
Only the record in the enlarged window enters the second law's decoder; `nu_h` may therefore be replaced there by its marginal on those observed points. The point marginal is still its actual critical one.

Choose `r(R)` to dominate a sufficiently large multiple of
`xi_m[log(2+R)+log(2+C_m)]`. The PM32 thresholds, enlarged by fixed constants as allowed there, make `r(R)/R` tend to zero and the second term of RF49 tend to zero. Together with `d_R T_R^2->0`, this gives a **single parameter-independent reconstruction of every fixed macroscopic box from the actual sparse record in a physically vanishing enlargement**, uniformly over all parameters in the indicated growing ball.

The construction does not replace the hidden joint kernel by independent one-site decoders. It samples a finite massive pair model and retains all its conditional correlations. Nor is an infinite-volume total-variation approximation by a finite-range product asserted. RF48--RF49 are finite-window statements, while RF38--RF41 use the exact full conditional kernel.

## 10. What the collective-response advance does and does not settle

The earlier whole-axis pressure theorem concerned the law of `M_0=E_0[X|Q]` under its own scalar tilt. Its statement could not be differentiated to produce a response theorem. The present work instead uses `M_t=E_t[X|Q]`, the exact score of the physical record family. Its Fisher loss has a positive conditional-variance representation, its second source derivative has the exact three-term formula RF12, and this pays a relative nonlinear response on the entire original real source axis. The two objects are deliberately kept distinct.

Combined with the companion hidden mass, the point record now has all of the following simultaneously on a deterministic full-real-scale diagonal: density tending to zero; a unique quasilocal backward kernel; a physically local finite-window decoder; asymptotic sufficiency for every fixed finite signed magnetic experiment; uniform absolute Fisher-matrix retention; and relative whole-axis positive-source Fisher, pressure, and Mellin retention. The original field amplitude is unchanged. None of these assertions requires the unconditioned record marginal to mix or satisfy a Dobrushin contraction.

An attempted alternative in this continuation was to close RB31 directly for the Gaussian observation of the **two-replica overlap**. The original covariance operator condition and Wick/GKS upper moments do not pay the actual posterior denominator: squared pairings produce higher-order terms without a dimension-independent source-sensitive remainder. The first-moment PSD posterior budget likewise does not bound the required second moment of its source-weighted Hessian. No new overlap even-response theorem is claimed here. RF5 concerns the actual **magnetic** experiment, whose conditional physical pair model retains the arbitrary-field covariance bound; it must not be substituted into the different overlap posterior.

The remaining non-Gaussian and scale-selection issue is still the magnitude and stability of the original retained critical response. Both sides of RF5 may tend to zero. Information equivalence and locality do not select a nonzero Binder limit, a fixed exponent or normalization constant, a full-sequence field law, all mixed moments, or the complete OS and Möbius/SCT properties. They provide a sparse local actual-law setting in which those still-missing collective estimates can now be sought without an unproved conditional-mixing premise.

