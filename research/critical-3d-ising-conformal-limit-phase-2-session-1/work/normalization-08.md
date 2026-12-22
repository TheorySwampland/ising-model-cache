# Quadratic offset compensation for actual sparse separator sources

Date: 2026-10-27 (America/Los_Angeles). Tenth natural exploration batch, from main 938e0e7dfd1dc2bce65dcb9296a7456289573e51. The root guide, complete unit ENTRY.md, and both input documents were reread. Other units and frozen Phase 1 remain read-only. This is a forward author derivation, without an independent review or a claim of historical priority.

## 1. Outcome and adopted input

The actual sparse plane source constructed in session 2 already has a one-sided relative lower bound for its entire non-Gaussian budget. Its coefficientwise difference from a bulk source is large, so the two-sided positive-envelope theorem for a full block average does not apply to it. This note supplies an upper bound by averaging all plane offsets before estimating the source error. The linear Taylor term then cancels exactly.

For a fixed nonzero nonnegative smooth profile, let the original source radius be R, plane spacing m, and original standardized fourth defect B_R. The resulting bounds, uniformly in the original source amplitude and real center, are
\[
\begin{aligned}
\left|\frac{V(v)}{V(w)}-1\right|
 &\le C_f\left(\frac mR+m^2R^{-4/3}\right),\\
\sup_{t>0}\left|\frac{H_v(t)}{H_w(t)}-1\right|
 &\le C_f\left(\frac mR+
                 \frac{m^2R^{-4/3}}{B_R}\right),
\end{aligned}
\tag{OC1}
\]
when the right-hand error is small. Here v is the positive plane aggregation of w, V is the actual zero-source variance, and
\[
H_q(t)=\tfrac12 t^2 V(q)-\log E_\mu e^{tW_q},
\qquad W_q=\sum_xq_x\sigma_x.
\tag{OC2}
\]
The second estimate also controls the fourth defect and every complete Mellin functional. It holds both before and after normalizing the two sources by their own actual variances. Because both observables are positive linear sources, their original Lee--Yang representations remain available, and the scalar covariance deficits also transfer relatively.

There is an additional law-level consequence. Every fixed standardized moment and every connected scalar response on a fixed real source window has error
\[
O_{f,n,T}\left(m/R+m^2R^{-4/3}\right).
\tag{OC3}
\]
This improves the square-root source-flow error without replacing the plane observable by a conditional predictor. The cancellation comes from the actual translation symmetry and the finite family of offsets.

### Concurrent result identified before publication

During final synthesis, main advanced to 58b12d3b25572803c33f49fb7b82b34e779b5f4b. Session 2's [plane-defect-transfer.md](https://github.com/TheorySwampland/ising-model-cache/blob/58b12d3b25572803c33f49fb7b82b34e779b5f4b/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/plane-defect-transfer.md), blob 198a3641782aa678358311e61a5fb1d2f12169ef, was then read in full. Its PD16--PD35 independently give the same offset variance cancellation, two-sided whole-axis pressure transfer, improved variance rate, and scalar covariance-deficit comparison, with the same sufficient endpoint. Its PD36--PD46 additionally transfer the actual Lee--Yang root probability and ordinary-pin budgets. These overlapping conclusions are explicitly credited as concurrent work; no priority or additional theorem is claimed from duplicating them.

The present derivation keeps the exponential Hessian envelope in (OC5), gives the finite-family Mellin Jensen bound (OC12) and the larger fixed-p window (OC33), and develops the direct quadratic law, moment, and fixed-window connected-response comparisons (OC34)--(OC43). Those refinements are distinct from PD's root and pin conclusions. Neither note is used to prove the other one's shared offset theorem; the common older signed-covariance, plane-cover, and Binder inputs remain identified below. The publication tree preserves the concurrent main commit.

### Earlier adopted input

The adopted input is as follows.

* Session 2, [retained-interaction-response.md](https://github.com/TheorySwampland/ising-model-cache/blob/938e0e7dfd1dc2bce65dcb9296a7456289573e51/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/retained-interaction-response.md), blob 44a7316fb9d6aa932db680209e0cf7133264e0c5, was read in full. Its RI9--RI15 construct the actual nested plane source and the original-model Gaussian edge flow. RI48--RI55 supply the plane-preserving positive cover, the exact offset average, and the one-sided relative nonlinear budget. Those constructions and lower bounds are not new here.
* [normalization-04.md](normalization-04.md), N1--N15, supplies the complete signed covariance-deficit upper bound and the fractional Hessian bound. The proof used below, including the two-replica identity, was read. The upper covariance order itself is the frozen Phase-1 theorem credited in [provenance-01.md](provenance-01.md), not a consequence of the public entrywise arbitrary-field comparison.
* [normalization-07.md](normalization-07.md), RS6--RS22, supplies the positive-source gauges, actual attained-level pressure gauge, radial Lee--Yang elasticity, and the additional differentiation estimate for relative covariance deficits. The used proof sections were read.
* The actual profile variance lower bound and the inherited full-tail Binder growth are normalization-05, T43--T46, and normalization-06, NG13, with their existing frozen-source provenance. They are used only for the explicit R,m windows at the end, not for the finite-source offset identity.

All source sums and all tilted laws below are defined in the prescribed infinite free critical nearest-neighbor state mu on Z^3. Finite free-volume approximation and summable-source truncation justify the displayed derivatives. The second-order offset application is the shared concurrent result just identified; the underlying signed covariance theorem is explicitly adopted.

## 2. A positive-source Jensen gap with a quadratic error

### 2.1 Exact finite-family compensation

Take a finite family of nonnegative summable sources q_r, with probabilities pi_r, and put
\[
\bar q=\sum_r\pi_rq_r,\qquad
z_r=q_r-\bar q,\qquad
D=\sum_r\pi_r V(z_r).
\tag{OC4}
\]
V(z) denotes the variance of the signed linear observable W_z. In particular, D is an actual covariance norm, not an absolute coefficient norm. Let S_* be an upper bound for V(q_r), V(bar q), and the variance of any additional reference source w under consideration. The variance norm is convex, so every positive segment
\[
q_{r,u}=\bar q+u z_r,\qquad 0\le u\le1,
\]
also has variance at most S_*.

The adopted N11 states, for every nonnegative q and signed z,
\[
0\le V(z)-\operatorname{Var}_{tW_q}(W_z)
\le(1-e^{-V(q)t^2})V(z).
\tag{OC5}
\]
For clarity, its lower covariance ingredient has the elementary two-replica proof
\[
\operatorname{Var}_{tW_q}W_z
=\frac{E[(W_z-W_z')^2\cosh(t(W_q+W_q'))]}
       {2(Ee^{tW_q})^2}
\ge e^{-V(q)t^2}V(z).
\]
The last step uses the original positive-source sub-Gaussian bound. The other side of (OC5), covariance decrease in every signed direction under a nonnegative field, is the separately adopted signed theorem.

Since
\[
D^2H_q(t)[z,z]
=t^2\{V(z)-\operatorname{Var}_{tW_q}(W_z)\},
\]
Taylor's formula and sum_r pi_r z_r=0 give the exact identity
\[
\begin{split}
J_H(t)&:=\sum_r\pi_rH_{q_r}(t)-H_{\bar q}(t)\\
&=t^2\sum_r\pi_r\int_0^1(1-u)
\{V(z_r)-\operatorname{Var}_{tW_{q_{r,u}}}(W_{z_r})\}\,du.
\end{split}
\tag{OC6}
\]
Consequently
\[
\boxed{
0\le J_H(t)\le\frac{D t^2}{2}(1-e^{-S_*t^2}).
}
\tag{OC7}
\]
The cancellation occurs before either a source norm or an expectation is bounded. No assertion that any W_{q_r} is a conditional expectation is used.

### 2.2 Relative control on the entire strength axis

Let the reference w be nonzero and nonnegative, with
\[
S=V(w)>0,\qquad K(w)=-\kappa_4(W_w)>0.
\]
The original scalar Lee--Yang lower bound is
\[
H_w(t)\ge\frac{K(w)t^4}{24(1+St^2/2)}.
\tag{OC8}
\]
The elementary inequality
\[
1-e^{-x}\le\frac{x}{1+x/2},\qquad x\ge0,
\]
follows, for example, by differentiating the difference: its derivative is
(1+x/2)^(-2)-e^(-x)>=0. Since S<=S_*, (OC7)--(OC8) imply
\[
\boxed{
\sup_{t>0}\frac{J_H(t)}{H_w(t)}
\le\frac{12DS_*}{K(w)}.
}
\tag{OC9}
\]
This bound includes the fourth-order zero at t=0 and the quadratic large-strength tail. It is not obtained by differentiating a coarse pressure error.

The corresponding variance identity is exact:
\[
\boxed{
\sum_r\pi_rV(q_r)-V(\bar q)=D.
}
\tag{OC10}
\]
Taking fourth-order coefficients in (OC7) gives
\[
0\le\sum_r\pi_rK(q_r)-K(\bar q)\le12DS_*.
\tag{OC11}
\]

For 2<p<4, write q=p/2 and use the existing convention
\[
F_p(w)=c_p^{-1}\int_0^\infty H_w(t)t^{-p-1}\,dt,
\qquad c_p=-\frac{\pi}{p\sin(\pi p/2)}.
\]
Integration of (OC7), equivalently the adopted N5 along the same segments, gives the sharper parameter-specific bound
\[
\boxed{
0\le J_p:=\sum_r\pi_rF_p(q_r)-F_p(\bar q)
\le\frac{p}{4\Gamma(p/2)}D S_*^{p/2-1}.
}
\tag{OC12}
\]
Near zero the integrand is O(t^(3-p)); at infinity it is O(t^(1-p)), so both endpoints are paid. Equation (OC9) also gives J_p/F_p(w)<=12DS_*/K(w), uniformly over the entire interval 2<p<4. The parameter-specific estimate can be better.

## 3. Application to the actual plane source

### 3.1 Offset geometry and the adopted positive cover

Fix a nonzero nonnegative C^1 profile f with
\[
|f(u)|+|\nabla f(u)|\le C_f(1+|u|)^{-\eta},\qquad \eta>3.
\tag{OC13}
\]
This includes the Poisson profiles of the unit, and nonnegative Schwartz profiles. Let
\[
w_x=b f((x-c)/R),\qquad b>0,\quad c\in\mathbb R^3,
\]
and let A_m be the actual column aggregation of RI9 onto Q_m={x:x_1 in mZ}. Set
\[
v=A_mw,\qquad
v^{(r)}=T_{re_1}A_mT_{-re_1}w,\quad 0\le r<m.
\tag{OC14}
\]
The offset average is exactly the positive bulk convolution
\[
\bar v=\frac1m\sum_{r=0}^{m-1}v^{(r)}
=\frac1m\sum_{k=0}^{m-1}T_{-ke_1}w.
\tag{OC15}
\]
It need not be equal to w for a nonconstant profile.

The already proved RI48--RI49 give a probability pi on translations preserving Q_m such that, with epsilon=C_f m/R<1/4,
\[
\begin{aligned}
|T_{-re_1}w-w|&\le\epsilon\,\pi*w,\\
|T_{-re_1}v^{(r)}-v|&\le\epsilon\,\pi*v,\\
|\bar v-w|&\le\epsilon\,\pi*w.
\end{aligned}
\tag{OC16}
\]
The same constant works for every r, real center, amplitude, and positive-source gauge. These are small offset and average errors. There is no claim that |v-w| has such a small envelope.

For a degree-d functional F equal to V, K, or F_p, the inherited positive-source gauge of F^(1/d), translation invariance, and (OC16) give
\[
\begin{aligned}
(1-\epsilon)^dF(v)&\le F(v^{(r)})\le(1+\epsilon)^dF(v),\\
(1-\epsilon)^dF(w)&\le F(\bar v)\le(1+\epsilon)^dF(w).
\end{aligned}
\tag{OC17}
\]
The corresponding pressure statement has power four:
\[
\begin{aligned}
(1-\epsilon)^4H_v(t)&\le H_{v^{(r)}}(t)\le(1+\epsilon)^4H_v(t),\\
(1-\epsilon)^4H_w(t)&\le H_{\bar v}(t)\le(1+\epsilon)^4H_w(t).
\end{aligned}
\tag{OC18}
\]
For (OC18) one uses the actual convex sublevel gauge at level H_v(t) or H_w(t), followed by its radial elasticity between two and four, exactly as in RS14--RS18. H^(1/4) is not presumed homogeneous.

### 3.2 A terminal flow bound for the offset variance

Use the uniform probabilities 1/m in (OC4), with q_r=v^(r). The column flow of RI11--RI15, translated to each offset, gives
\[
E\exp\{t(W_{v^{(r)}}-W_w)\}
\le e^{D_0t^2/2},\qquad
D_0=C_{\beta_c}m^2\sum_xw_x^2.
\tag{OC19}
\]
Enlarge the fixed constant once so that it is uniform in r. Thus
\[
\begin{split}
D&=\frac1m\sum_rV(v^{(r)}-\bar v)\\
 &=\frac1m\sum_rV(v^{(r)}-w)-V(\bar v-w)
 \le D_0.
\end{split}
\tag{OC20}
\]
The equality is the usual Hilbert-space variance identity, applied to signed source observables. In particular there is no extra factor m from averaging the offsets.

With S=V(w), the triangle inequality gives a permissible common variance cap
\[
S_*=(\sqrt S+\sqrt{D_0})^2.
\tag{OC21}
\]
It bounds V(w), every V(v^(r)), V(bar v), and all positive interpolation segments in (OC6). When delta_0=D_0/S<=1, S_*<=4S.

### 3.3 The two-sided bound

Write
\[
a_\epsilon=\frac{1-\epsilon}{1+\epsilon},\qquad
A_\epsilon=\frac{1+\epsilon}{1-\epsilon}.
\]
The lower half below is the existing positive-offset argument. The upper half now follows from the paid Jensen gap:
\[
\boxed{
a_\epsilon^4
\le\frac{H_v(t)}{H_w(t)}
\le A_\epsilon^4+
\frac{12DS_*}{(1-\epsilon)^4K(w)},\qquad t>0.
}
\tag{OC22}
\]
Indeed the averaged offset pressure is H_barv+J_H; (OC18) bounds it below by (1-epsilon)^4 H_v and bounds H_barv above by (1+epsilon)^4 H_w. Equation (OC9) pays the remaining gap.

The same calculation using (OC10)--(OC12) gives
\[
\boxed{
a_\epsilon^2\le\frac{V(v)}S
\le A_\epsilon^2+\frac{D}{(1-\epsilon)^2S},
}
\tag{OC23}
\]
\[
\boxed{
a_\epsilon^4\le\frac{K(v)}{K(w)}
\le A_\epsilon^4+
\frac{12DS_*}{(1-\epsilon)^4K(w)},
}
\tag{OC24}
\]
\[
\boxed{
a_\epsilon^p\le\frac{F_p(v)}{F_p(w)}
\le A_\epsilon^p+
\frac{pDS_*^{p/2-1}}
     {4\Gamma(p/2)(1-\epsilon)^pF_p(w)}.
}
\tag{OC25}
\]
Thus the scalar variance error is quadratic in the small flow residual, even though W_v is not conditionally centered around W_w. The pressure and fourth bounds have the same relative error. All quantities remain on their actual original normalization.

## 4. Own-variance normalization, response, and explicit scale windows

Put
\[
B=K(w)/S^2,\qquad f_p=F_p(w)/S^{p/2},\qquad
U=W_w/\sqrt S,\quad Y=W_v/\sqrt{V(v)}.
\tag{OC26}
\]
When delta_0<=1, define
\[
E_V=\epsilon+\delta_0,\qquad
E_H=\epsilon+\delta_0/B,\qquad
E_p=\epsilon+\delta_0/f_p.
\tag{OC27}
\]
Equations (OC22)--(OC25) have respective errors O(E_H), O(E_V), O(E_H), and O_p(E_p). Their constants are independent of b. The common pressure error E_H also controls all 2<p<4 Mellin ratios uniformly, by positive integration.

The two variance normalizations introduce a radial factor
sqrt(S/V(v))=1+O(E_V). For the pressure deficit its radial elasticity lies between two and four; for K and F_p it is exactly four and p. Moreover B<=2 and f_p<=(1/2)^(p/2), so E_V is bounded by a constant times E_H, and by a constant times E_p, respectively. Hence
\[
\boxed{
\sup_{t>0}\left|\frac{H_Y(t)}{H_U(t)}-1\right|
+\left|\frac{-\kappa_4(Y)}{-\kappa_4(U)}-1\right|
\le C E_H,
}
\tag{OC28}
\]
and the standardized fractional ratio has error O_p(E_p). The same statements before standardization follow directly from (OC22)--(OC25).

Both U and Y are genuine positive linear sources. Their scalar Lee--Yang fourth-derivative bound from RS20, followed by the paid finite-difference argument RS21--RS22, therefore gives
\[
\boxed{
\sup_{t>0}\left|
\frac{1-\operatorname{Var}_{tY}(Y)}
     {1-\operatorname{Var}_{tU}(U)}-1\right|
\le C\sqrt{E_H}.
}
\tag{OC29}
\]
This additional step is essential: the pressure inequalities alone cannot be differentiated. An analogous unstandardized same-direction deficit comparison also holds. Equation (OC29) is a scalar connected response in the two actual source tilts, not an operator comparison between those different tilted covariance matrices.

For the fixed profiles in (OC13), the adopted original-model estimates give
\[
S\ge c_f b^2R^{13/3},\qquad
\sum_xw_x^2\le C_fb^2R^3,
\qquad
\delta_0\le C_fm^2R^{-4/3}.
\tag{OC30}
\]
This proves (OC1). The inherited Binder input, uniformly in real center, is
\[
R^{3/4}\log(2+R) B_R\longrightarrow\infty.
\tag{OC31}
\]
Therefore the complete two-sided whole-axis result is paid whenever
\[
\boxed{
m=O\left(R^{7/24}/\sqrt{\log(2+R)}\right).
}
\tag{OC32}
\]
This is the same sufficient terminal exponent as the full nonlinear predictor theorem DT83, but applies to a different actual observable. The present positive linear observable additionally retains its original Lee--Yang and positive-source structure.

For a single fixed fractional parameter, f_p>=(B/12)^(p/4). Its sharper error in (OC25) is consequently paid on the larger parameter-dependent window
\[
\boxed{
m=O\left(
R^{,2/3-3p/32}/[\log(2+R)]^{p/8}
\right),\qquad 2<p<4.
}
\tag{OC33}
\]
This statement concerns that fixed F_p, not the entire strength axis at the larger window. The elementary variance and fixed-response estimates require only m=o(R^(2/3)), as made precise next. None of these bounds turns a possibly vanishing original B_R into a positive limiting defect.

## 5. A quadratic comparison of actual laws and fixed responses

### 5.1 Smooth test functions

The cancellation behind (OC6) also works before taking a logarithm. For a twice continuously differentiable real test phi with bounded first and second derivatives, Taylor's formula gives, configuration by configuration,
\[
\frac1m\sum_r\phi(W_{v^{(r)}})-\phi(W_{\bar v})
=\frac1m\sum_r\int_0^1(1-u)
\phi''(W_{\bar v}+uW_{z_r})W_{z_r}^2\,du.
\tag{OC34}
\]
The first-order term vanishes because sum_r z_r=0 as a coefficient identity. Hence the absolute expectation of (OC34) is at most D||phi''||_infinity/2.

To compare the different offsets, translate the whole observable back to Q_m. Translation invariance gives W_{v^(r)} the same law as W_{T_{-re1}v^(r)}. The signed source difference in the second line of (OC16) has variance at most epsilon^2 V(v): take absolute coefficients, use nonnegative G, then the variance gauge and convolution contraction. Similarly
\[
\|W_{T_{-re_1}v^{(r)}}-W_v\|_2
\le\epsilon\sqrt{V(v)},\qquad
\|W_{\bar v}-W_w\|_2\le\epsilon\sqrt S.
\tag{OC35}
\]
Combining these comparisons with (OC34) proves
\[
\boxed{
|E\phi(W_v/\sqrt S)-E\phi(W_w/\sqrt S)|
\le\epsilon\left(1+\sqrt{V(v)/S}\right)\|\phi'\|_\infty
   +\frac{D}{2S}\|\phi''\|_\infty.
}
\tag{OC36}
\]
This conclusion does not use a fourth-defect lower bound. For the unstandardized arguments W_v and W_w, the right side is epsilon(sqrt(V(v))+sqrt S)||phi'||_infinity+D||phi''||_infinity/2. The final observable is W_v on the fixed original separator record; the offset mixture is an intermediate proof identity, not a replacement output law.

In the regime epsilon+delta_0 small, the own-variance correction in (OC23) yields
\[
|E\phi(Y)-E\phi(U)|
\le C\{(\epsilon+\delta_0)\|\phi'\|_\infty
                      +\delta_0\|\phi''\|_\infty\}.
\tag{OC37}
\]
For example, characteristic functions at any fixed real t differ by at most
C(|t|+t^2)(epsilon+delta_0). No total-variation comparison of the unsmoothed laws follows from a C^2 test estimate.

There is also an explicit Gaussian-observation version. If N is an independent standard normal and 0<tau<=1, convolution of a bounded measurable test with the density of tau N has first and second derivative bounds C/tau and C/tau^2. Using (OC36),
\[
\left\|\mathcal L(W_v/\sqrt S+\tau N)
          -\mathcal L(U+\tau N)\right\|_{\rm TV}
\le C\left(\frac\epsilon\tau+\frac{\delta_0}{\tau^2}\right).
\tag{OC38}
\]
The same bound holds after own-variance normalization, with an enlarged constant, since delta_0/tau<=delta_0/tau^2. The noise is part of the displayed observation experiment. This is not a statement that the complete microscopic separator posterior has small information cost.

### 5.2 Fixed moments and connected responses

The bounded-derivative restriction can be removed for each fixed polynomial or bounded complex strength by using the original source moment bounds. Here are the estimates needed for that passage.

Every W_{v^(r)} and every W_{bar v+u z_r} is a positive linear source with variance at most S_*, hence has the original sub-Gaussian moment and exponential bounds. The flow differences W_{v^(r)}-W_w have proxy D_0 by (OC19). Their average also has proxy D_0 by convexity of the exponential. Cauchy--Schwarz for the difference of the two gives a proxy at most 4D_0 for W_{z_r}. Therefore, for every fixed finite p,
\[
\|W_{z_r}\|_p\le C_p\sqrt{D_0}.
\tag{OC39}
\]
The offset discrepancies in (OC35) have sub-Gaussian proxy at most epsilon^2 V(v), rather than only an L^2 bound. Indeed the spin-flip expansion, nonnegative even spin moments, and the positive coefficient envelope bound their MGF by that of the positive envelope source. The same assertion holds for W_barv-W_w with proxy epsilon^2 S.

For phi(x)=x^n, the Taylor remainder in (OC34) is bounded using Holder by
\[
C_n\|W_{z_r}\|_4^2
\sup_{0\le u\le1}\|W_{\bar v+uz_r}\|_{2n-4}^{n-2}
\le C_nD_0 S_*^{(n-2)/2},
\tag{OC40}
\]
for n>=2, with the n=2 case interpreted directly. The translated-offset and averaged-source differences are bounded similarly by their first-order telescoping formulas. After division by S^(n/2), (OC21) yields
\[
\boxed{
|E(W_v/\sqrt S)^n-EU^n|
+|EY^n-EU^n|
\le C_{f,n}(\epsilon+\delta_0).
}
\tag{OC41}
\]
Odd moments are exactly zero by spin flip. Every fixed cumulant is a polynomial in the corresponding moments, so it has the same absolute rate. The relative fourth estimate (OC28) is a separate, stronger conclusion on a possibly shrinking defect scale.

For completeness, the same cancellation works for phi(x)=exp(zx) on every fixed complex disk |z|<=T. The exact remainder is z^2 W_zr^2 times an integral of exp(zW_{bar v+u z_r}); Holder, (OC39), and the positive-source exponential bound give
\[
\sup_{|z|\le T}
\left|Ee^{zW_v/\sqrt S}-Ee^{zU}\right|
\le C_{f,T}(\epsilon+\delta_0),
\tag{OC42}
\]
and likewise for Y. The constants are uniform in R,m,c,b in the stated regime; they need not remain bounded as T grows.

On a compact real strength interval the original and retained MGFs are at least one. Their derivatives have uniform bounds on a surrounding compact complex set by the same sub-Gaussian estimates. A sufficiently small complex neighborhood of that real interval therefore keeps each MGF bounded away from zero, uniformly in the mesh. Taking logarithms and applying Cauchy's estimate to (OC42) proves, for every fixed T and k,
\[
\boxed{
\sup_{|t|\le T}\left|
\partial_t^k\log Ee^{tY}
-\partial_t^k\log Ee^{tU}\right|
\le C_{f,T,k}(\epsilon+\delta_0).
}
\tag{OC43}
\]
These are actual connected scalar responses at the two respective positive-source backgrounds. Their comparison uses no inferred GHS property of a nonlinear predictor.

The argument also applies to a fixed finite list of profiles and their mixed moments: use the same offset in every slot, cancel the vector of first-order differences, and bound the finite Hessian remainder term by term. Uniformity on bounded complex parameter sets then gives the corresponding fixed mixed connected responses. Constants may depend on the chosen finite profile list and its positive reference variance. This does not assert uniform control of a number of source directions growing with the scale.

Equations (OC30), (OC41), and (OC43) prove the rate in (OC3), for m=o(R^(2/3)). The earlier RI17 and RI47 used the original signed source error of order m R^(-2/3) after standardization. The present additional offset cancellation reduces that contribution to m^2 R^(-4/3), while retaining the separate smooth-offset error m/R.

## 6. Nesting, unchanged normalization, and remaining limitation

The actual coefficient maps still satisfy
\[
A_MA_m=A_mA_M=A_M\qquad(m\mid M),
\tag{OC44}
\]
as already proved in RI10. Nothing in the offset argument changes the terminal observable or requires an intermediate random resampling.

For an arbitrary nested sequence ending at M, apply the bounds above directly to each A_mw and the same original w. The displayed upper errors m/R+C m^2 R^(-4/3)/B_R are bounded by the terminal error at M. If that error tends to zero, all levels have the same relative whole-strength, fourth, and Mellin conclusions, and the comparison between any two levels costs at most a fixed multiple of that terminal error. There is no factor counting the number of intermediate levels. The parameter-specific F_p window (OC33) and the fixed-response window have their corresponding terminal versions.

The source amplitude b was arbitrary throughout. Thus one may keep b=c R^(-(3-Delta)) exactly as required in the original problem. Variance-normalized formulas are used to express scale-free errors; they do not supply a bound on the original pure-power variance or change the target normalization. In particular the known variance lower bound and Binder growth do not prove that the original unnormalized field has a finite nonzero limit.

Several distinctions remain necessary.

* The actual positive plane source W_v and the conditional predictor E[W_w|S_m] are different random variables. OC22 and DT79 apply to their respective objects. Their similar sufficient exponent does not identify their laws or transfer conditional-centering identities between them.
* The whole-axis upper bound pays the Jensen gap by DS_*/K. The stronger one-sided lower bound from RI51--RI55 remains valid on a wider range; the present proof does not produce a two-sided upper bound independent of the small non-Gaussian defect.
* Scalar nonlinear budget and connected-response transfer do not give total variation of fine-lattice marked endpoint laws. The sparse source and bulk source have different coefficient support. No such endpoint-law conclusion is imported from the full-block envelope theorem.
* For fixed p, the larger window (OC33) controls that fractional functional. It is not a whole-axis result there. Likewise the larger fixed-moment window does not give a relative fourth-defect floor.
* Ordinary separator laws retain the interaction and noncontraction obstruction of RI22--RI45. The source comparison does not make the critical retained specification a uniformly contracting small-coupling model.

The resulting constructive object is therefore more explicit: a local, exactly nested retained specification carries a positive linear source whose entire non-Gaussian response is controlled from both sides in a paid window, with its original Lee--Yang structure intact. The unresolved step is the scale stability and nonzero macroscopic amplitude of that actual retained law. No full-sequence, rotation, or special conformal covariance conclusion is drawn here.

