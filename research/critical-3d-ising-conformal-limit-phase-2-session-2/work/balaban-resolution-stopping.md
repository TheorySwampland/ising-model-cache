# Adaptive resolution with paid depth and complete response codes

Date: 2026-10-29 (UTC). This continues the publication
`5ac7ff843f664eb4213c0999b180b8ca491448d2`, with remote-main intake
`0b0279a3e709174b94e363dde490f7096df736fb`. The complete ENTRY and
root guide were read. These are forward author derivations, not an
independent audit or a claim to solve the conformal-limit problem.

## 1. What changes

The fixed-resolution code in BRQ keeps a complete raw boundary on a
bad cell. Here every cell instead chooses its first successful
resolution in one fixed dyadic face frame. The code always contains
quantized response data; no branch is prescribed to store the raw
boundary. Its source approximation holds on every record, including
the rough records constructed in BTR.

This has a quantitative price. The excess resolution has joint
geometric tails, and those tails pay graded complete positive
submeasures, low-mode dimension moments and the actual entropy of
the finite response code. The source error and subarea entropy can
both use the previous logarithmic schedule.

The distinction from BE's common-level theorem is essential. The
resolution of the observable may vary between cells, but all scores
are conditioned on the **same original separator sigma-algebra**.
No cell chooses its own conditional law or its own stage of a nested
conditional flow. Nor does the code acquire a small zero-source
Gibbs action merely from its entropy bound.

## 2. One conditional law, many resolutions

Fix the original critical zero-field free state mu, the ordinary
separator S, a common cell size n=2^N, polynomial degree p, and s>1/2.
Use the actual finite face spaces in BM13, including their possible
rank reduction near the finest scale. On all six faces let

\[
 W_{Q,J}^2=\sum_{j\ge J,k}2^{-2sj}Z_{Q,jk}^2,
 \qquad \tau_J=C_\tau2^{-(2s-1)J},
 \qquad V_{Q,J}=\tau_J^{-1}E_\mu[W_{Q,J}^2\mid S].
 \tag{BRS1}
\]

There are no details at or above N, so V_(Q,N)=0. Each score is a
function of the six adjacent separator faces. Its definition stays
fixed when the original law is subsequently tilted.

The normalized flow trace in BE5 is at most one for **each** J.
All flows for a cell, at every such resolution, stay inside the same
cell enlarged by n. Consequently the original 64-color separation
works for an arbitrary deterministic assignment Q -> J_Q. For one
color class I, the block Gram matrix has trace at most |I| and
operator norm at most one. Original-state Gaussian integration and
conditional Jensen, now with that mixed-resolution matrix, give

\[
 E_\mu\exp\left\{\lambda\sum_{Q\in I}V_{Q,J_Q}\right\}
 \le(1-2\lambda)^{-|I|/2},\qquad 0\le\lambda<\tfrac12.
 \tag{BRS2}
\]

This is the only extension of the inherited Gaussian-flow argument
needed below. It does not multiply one-cell marginal probabilities.
At lambda=1/4, arbitrary nonnegative thresholds k_Q satisfy

\[
 \mu\{V_{Q,J_Q}>k_Q\text{ for all }Q\in I\}
 \le 2^{|I|/2}\exp\left\{-\tfrac14\sum_{Q\in I}k_Q\right\}.
 \tag{BRS3}
\]

The hypotheses and the original-state provenance of the flow bound
are those of BE1--BE10 and BM6--BM20. No Gaussian estimate is applied
to a hard response-label posterior.

## 3. First successful resolution

Choose J0<=N, K>2 log 2 and a positive slope kappa. Define

\[
 J_Q^*=\min\{J_0\le j\le N:
                V_{Q,j}\le K+\kappa(j-J_0)\},
 \qquad D_Q=J_Q^*-J_0.
 \tag{BRS4}
\]

The minimum exists on every raw separator record. The depth D_Q is
a bounded, local, integer-valued function of S. No monotonicity of
the normalized scores in j is assumed. If D_Q>=d>=1, the test at
J0+d-1 failed, which is sufficient for the following bounds.

Let mu_X=e^X mu/mu(e^X) for any fixed real X with the finite budget
A_X=mu(e^(2X))^(1/2)/mu(e^X). By Cauchy--Schwarz and BRS3, on one
color class,

\[
 \mu_X\{D_Q\ge d_Q\text{ for all }Q\in I\}
 \le A_X2^{|I|/4}
 \exp\left\{-\tfrac18\sum_{Q\in I}
                    [K+\kappa(d_Q-1)]\right\}.
 \tag{BRS5}
\]

If a requested depth exceeds N-J0 the left side is zero. For a
general finite I, select the color maximizing the sum of the
positive costs K/8-(log 2)/4+kappa(d_Q-1)/8. With c0=64, put

\[
 q=2^{1/(4c_0)}e^{-K/(8c_0)},\qquad
 r=e^{-\kappa/(8c_0)}.
 \qquad
 \mu_X\{D_Q\ge d_Q\ \forall Q\in I\}
 \le A_X q^{|I|}r^{\sum_Q(d_Q-1)}.
 \tag{BRS6}
\]

The weighted choice of color matters when the depths differ. Choosing
only the color with the most cells would not retain the displayed
sum of depth costs. Both q and r are strictly below one. The same
bound includes X=0; stronger constants are available there but are
unnecessary for this interface.

## 4. Graded costs and connected positive submeasures

For nonnegative increasing h_Q on the nonnegative integers with
h_Q(0)=0, write Delta h_Q(d)=h_Q(d)-h_Q(d-1). Expand h_Q(D_Q) into
its tail indicators, use BRS6 for every fixed depth assignment, and
sum nonnegative terms. This proves

\[
 E_{\mu_X}\prod_{Q\in I}h_Q(D_Q)
 \le A_X q^{|I|}
       \prod_{Q\in I}\left[\sum_{d\ge1}\Delta h_Q(d)r^{d-1}\right].
 \tag{BRS7}
\]

For u>=0 with r exp(u)<1, two useful consequences are

\[
 \begin{split}
 E_{\mu_X}\prod_{Q\in I}(e^{uD_Q}-1)
 &\le A_X z(u)^{|I|},\qquad
 z(u)=\frac{q(e^u-1)}{1-re^u},\\
 E_{\mu_X}\prod_{Q\in I}
       [e^{uD_Q}1_{D_Q\ge1}]
 &\le A_X w(u)^{|I|},\qquad
 w(u)=\frac{q e^u(1-r)}{1-re^u}.
 \end{split}
 \tag{BRS8}
\]

The first identity uses increments (exp(u)-1)exp(u(d-1)). For the
second, the first increment is exp(u), and the later ones are
(exp(u)-1)exp(u(d-1)). This accounts for the factor 1-r.
Expanding over subsets of a finite cell family Lambda gives the
complete positive normalizer estimate

\[
 E_{\mu_X}e^{u\sum_{Q\in\Lambda}D_Q}
 \le1+A_X[(1+z(u))^{|\Lambda|}-1]
 \le A_X(1+z(u))^{|\Lambda|}.
 \tag{BRS9}
\]

For a finite connected cell set C, let M_C(sigma,d omega) be any
normalized positive output kernel, which may retain all original
spins and the entire local resolution transcript. Define the actual
joint submeasure

\[
 \mathcal A_C(d\omega)=E_{\mu_X}\left[
   1_{D_Q\ge1\ (Q\in C)}e^{u\sum_{Q\in C}D_Q}
   M_C(\sigma,d\omega)\right].
 \qquad \|\mathcal A_C\|_{\rm var}\le A_Xw(u)^{|C|}.
 \tag{BRS10}
\]

Any additional maximal-component or neighboring-good restriction
can be inserted as an indicator and only decreases this bound.
For the usual coarse sup-norm adjacency of degree 26, the rooted
connected sum therefore obeys

\[
 \sum_{C\ni Q_0\atop C\ {\rm connected}}
      e^{\alpha|C|}\|\mathcal A_C\|_{\rm var}
 \le A_X\frac{t}{1-676t},\qquad
 t=e^\alpha w(u),\quad 676t<1.
 \tag{BRS11}
\]

Here the standard depth-first traversal bound gives at most
676^(k-1) rooted connected sets of size k. The norm pays resolution
depth as well as cell count, while preserving complete positive
outputs. This is an actual-law submeasure statement. It is not a
factorization of different components, a signed logarithmic
expansion, or a uniform conditional bound at arbitrary raw exteriors.
In particular A_X is retained and is not replaced by a bound
independent of an arbitrary far reweighting volume.

For p0>0, the low-mode dimension cost also follows directly:

\[
 E_{\mu_X}(4^{p_0D_Q}-1)
 \le\frac{A_Xq(4^{p_0}-1)}{1-r4^{p_0}}
 \quad\hbox{when }r4^{p_0}<1.
 \tag{BRS12}
\]

## 5. An all-record response code without a raw fallback

Fix a boundary-source ball of radius R>0. At the selected resolution
j=J_Q^*, retain its index, the rounded low mean from BRQ7, and the
quantized centered Taylor coefficients from BRQ10. Use the same
mean accuracy delta, centered log-MGF accuracy eta, and sufficient
Taylor degree M>=1 at every j. The ordinary-cell centered covariance
operator bound is dimension independent, so this single M works
also at j=N.

The code is a finite local function T_Q(S). Its representative is

\[
 g_{T_Q}(a)=a_{<j}\cdot m_{Q,<j}^{\delta}
                   +\log P_{Q,j,\mathrm{shape}}(a_{<j}),
 \qquad j=J_Q^*.
 \tag{BRS13}
\]

The polynomial is positive on the real source ball by the same
BRQ quantization rule. Since the selected test succeeded, BM41 and
the rounding bounds imply, on every separator record,

\[
 \sup_{\|a\|_{p,s}\le R}|\Gamma_{Q,S}(a)-g_{T_Q(S)}(a)|
 \le R\sqrt{[K+\kappa D_Q]\tau_{J_0+D_Q}}
      +CR^22^{-s(J_0+D_Q)}+\eta+R\delta.
 \tag{BRS14}
\]

At j=N the discarded high part is exactly zero. Set h=2s-1 and
C_h=sup_(t>=0) t 2^(-ht)=1/(e h log 2). Thus the deterministic
uniform error is at most

\[
 \epsilon_*=R\sqrt{(K+\kappa C_h)\tau_{J_0}}
                +CR^22^{-sJ_0}+\eta+R\delta.
 \tag{BRS15}
\]

The fine-resolution code can still distinguish many raw boundaries.
The conclusion is that such detail is paid by the actual depth law,
not that no microscopic information can ever enter the code.

## 6. Actual entropy of the whole code

Put d0=6 r_p 4^J0, where r_p=(p+1)(p+2)/2. At depth D the number of
low coordinates is at most d0 4^D. BRQ8 and BRQ11 bound the logarithm
of the mean/shape alphabet at this depth. With
A_M=(C sqrt(max(1,M)))^M, one explicit convenient bound is

\[
 \begin{split}
 \log N_D&\le B_n(1+D)4^{MD},\\
 B_n={}&d_0\left[\log\left(3+
              \frac{\beta_c\sqrt{6nd_0}}\delta\right)+\log2\right]\\
 &+(d_0+M)^M\left[\log\left(3+
       \frac{8A_M(d_0+M)^M\max(1,R)^M}{\eta}\right)+M\log4\right].
 \end{split}
 \tag{BRS16}
\]

Indeed binom(d+M,M)<=(d+M)^M<=4^(MD)(d0+M)^M. The logarithmic
factor in the shape count grows by at most MD log 4; the analogous
mean factor grows by at most D log 2. This proves BRS16 even at the
finest resolution. It bounds the number of labels, not their
independence or their Gibbs weights.

From BRS6, E D_Q<=m:=A_Xq/(1-r). The entropy maximum at fixed mean
for a nonnegative integer is the geometric law, so

\[
 H_{\mu_X}(D_Q)\le g(m):=(1+m)\log(1+m)-m\log m,
 \qquad g(0)=0.
 \tag{BRS17}
\]

This also follows directly by comparing the actual depth law with
the geometric law of mean m and using nonnegativity of relative
entropy. Let u=M log 4 and assume r exp(u)<1. Applying the tail
sum to (1+D)exp(uD) gives

\[
 \begin{split}
 H_{\mu_X}(T_Q)
 &\le g(m)+B_n[1+A_Xq C(u,r)],\\
 C(u,r)&=\frac{2e^u-1}{1-re^u}
             +\frac{(e^u-1)re^u}{(1-re^u)^2}.
 \end{split}
 \tag{BRS18}
\]

For clarity, E exp(uD) is bounded by 1+A_Xq(exp(u)-1)/(1-r exp(u)).
Differentiating its nonnegative tail series bounds E[D exp(uD)]
by A_Xq[exp(u)/(1-r exp(u))+(exp(u)-1)r exp(u)/(1-r exp(u))^2].
Their sum proves the displayed expression, without differentiating
an inequality of arbitrary functions.

For a finite cell family, entropy subadditivity then gives
H((T_Q)_(Q in Lambda))<=sum_Q H(T_Q). Shared faces and critical
correlations are retained throughout.

## 7. A compatible vanishing-error schedule

Fix gamma>0, R>0, s>1/2, p and A_*<infinity. Let K=k0 log n for any
fixed k0>0, and choose

\[
 \begin{split}
 \varepsilon_n&=(\log(n+e))^{-\gamma},\qquad
 \eta_n=\varepsilon_n/4,quad
 \delta_n=\varepsilon_n/(4R),\\
 J_0&=\left\lceil\frac{1+2\gamma}{2s-1}\log_2\log n+C_0\right\rceil,\\
 M_n&=O\left(\frac{\log\log n}{\log\log\log n}\right),\qquad
 \kappa_n=16c_0(M_n+2)\log4.
 \end{split}
 \tag{BRS19}
\]

Take the actual integer M_n large enough for BRQ's centered Taylor
remainder, and C0 large enough for BRS15. All asymptotic statements
refer to sufficiently large n; smaller n can use J0=N. Then
kappa_n=o(K), r exp(M_n log 4)=4^(-M_n-4), and the two deterministic
terms in BRS15 can each be at most epsilon_n/4. Consequently

\[
 \sup_S\sup_{\|a\|_{p,s}\le R}
 |\Gamma_{Q,S}(a)-g_{T_Q(S)}(a)|\le\varepsilon_n,
 \qquad
 \sup_{A_X\le A_*}H_{\mu_X}(T_Q)=n^{o(1)}=o(n^2).
 \tag{BRS20}
\]

To check the entropy, d0 is polylogarithmic and
log B_n=O((log log n)^2/log log log n)=o(log n). Moreover
q=n^(-k0/(8c0)+o(1)), whereas C(M_n log 4,r)=n^o(1). The rare-depth
addition in BRS18 is B_n n^(-k0/(8c0)+o(1)), and the depth entropy
also tends to zero. Increasing k0 pays any desired fixed polynomial
decay of that addition. This is stronger than a low average
coordinate count: it includes the growing-degree shape alphabet.

The same schedule makes t in BRS11 tend to zero for every fixed u
and alpha. It also allows u=(M_n+1) log 4 for large n, since its
additional exp(u) cost is n^o(1). Since 1+D<=4^D, this depth budget
also pays the graded factors used in the actual alphabet estimate.

## 8. The exact zero-source object and source reconstruction

For any finite family let T=(T_Q), nu be the actual separator
marginal, and retain its exact disintegration

\[
 \nu_T=T_*\nu,\qquad
 \nu(dS)=\int\nu(dS\mid T=t)\nu_T(dt).
 \tag{BRS21}
\]

The local code map introduces no freely assignable labels and no
product approximation for nu_T. It is compatible with pushing
complete positive kernels forward by T; this cannot increase their
variation mass. The old full raw output may also be kept in the
kernel when required for subsequent exact reconstruction.

For conditionally independent cell source terms define
Gamma(S)=sum_Q Gamma_(Q,S)(a_Q) and g(T)=sum_Q g_(T_Q)(a_Q). If the
individual all-record errors are epsilon_Q, put Eps=sum_Q epsilon_Q.
The actual tilt by Gamma and the approximate tilt by g of the same
nu, also with any common positive integrable T-measurable weight,
satisfy

\[
 D(\nu_\Gamma\Vert\widehat\nu_g),\quad
 D(\widehat\nu_g\Vert\nu_\Gamma)\le\tfrac12\mathrm{Eps}^2,
 \qquad
 D_{\rm sym}\le\mathrm{Eps}^2.
 \tag{BRS22}
\]

The difference of log potentials has range at most 2 Eps, so its
variance along interpolation is at most Eps squared. Integrating
with the two opposite triangular weights proves the two directed
bounds. Sampling the tilted T marginal and the **same exact
zero-source separator decoder** implements the approximate tilt.
Appending the same exact source-dependent interior kernel preserves
these entropy comparisons. No zero-source interior replacement is
licensed by this statement.

In a finite family Lambda, one further useful consequence is the
paid maximal resolution depth

\[
 \mu_X\{\max_{Q\in\Lambda}D_Q\ge d\}
 \le\min\{1,A_X|\Lambda|q r^{d-1}\},\qquad d\ge1.
 \tag{BRS23}
\]

This is just a union bound on the already joint-controlled depths.
It makes the number of resolution steps reviewable on a chosen
window; it is not a claim of a uniformly bounded maximum over the
whole infinite lattice.

## 9. Scope and the next weight problem

The mixed-resolution Gaussian calculation and the stopped code are
new. They replace the raw exceptional branch by a locally selected
response resolution while paying its actual information and graded
component cost. They accommodate BTR's rough records by allowing
their resolution to rise. They do not contradict BTR's lower bound
for a single uniformly comparable complete raw reference.

The entire argument uses a common original separator record and a
common physical cell size. It does not give a joint estimate for
arbitrary choices of conditioning levels, arbitrary geometries, or
arbitrary raw exterior laws. The one actual source budget A_X also
remains. A local source error still has to be summed over the cells
used by a physical experiment.

The unresolved zero-source problem is the interaction and decoder
of nu_T after eliminating its remaining raw collar. The present
positive submeasure bound controls mass with complete outputs, but
does not remove that collar, establish a signed polymer logarithm,
or prove hard-posterior mixing. The edge-retained hard-action module
of the companion continuation uses a different, explicitly retained
geometry and does not silently supply these missing properties.

### Inputs

- [BM](balaban-boundary-mode.md), especially BM6--BM20 and BM37--BM49:
  deterministic flow supports, weighted detail frame and ordinary
  conditional source approximation.
- [BE](balaban-exceptional-response.md), BE1--BE10 and BE13a:
  original-state Gaussian domination, the common-record Jensen step
  and the actual source-tilt budget.
- [BRQ](balaban-response-code.md), BRQ6--BRQ13 and BRQ21--BRQ26:
  finite mean/shape quantization and exact reconstruction scope.
- [BTR](balaban-thin-region.md), BTR12--BTR20:
  rough high-detail records and the limits of a fixed resolution.

These inputs are adopted at their recorded hypotheses and public
provenance. The source of the original Gaussian estimate remains
Fröhlich--Simon--Spencer, as specified in BE and CF; no new external
correlation theorem is invoked here.
