# A finite response record with subarea information cost

Date: 2026-10-28 (America/Los_Angeles). Continuation from main
`9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`, after reading the complete
unit ENTRY and its direction-2 roadmap. This is an author derivation.
It complements the complete local component weights in
[balaban-component-weight.md](balaban-component-weight.md) and their
actual-law norm in [balaban-weighted-activity.md](balaban-weighted-activity.md).
It does not identify the compressed zero-source law with a product law
or remove the raw collar needed by those local weights.

## 1. Result and purpose

The exact continuous means in BM45 are useful critical coordinates,
but finite dimension alone does not bound how much microscopic
information they encode. Here they are quantized without imposing a
new exceptional event. On a bad cube the original adjacent separator
record remains exact. Consequently both the actual-law exceptional
activity bound and the complete zero-source disintegration survive.

For each fixed bounded boundary-source ball and any fixed `gamma>0`, there
is a local finite record `T_Q^(n)` with all-record source error
`O((log n)^(-gamma))` and

\[
 H_{\mu_X}(T_Q^{(n)})\le n^{o(1)},\qquad n\longrightarrow\infty,
 \tag{BRQ1}
\]

uniformly for actual source tilts with a specified bounded `A_X`.
The bad-record contribution to this entropy can be made `O(n^(-r))`
for any prescribed fixed `r>0`. Entropy is in nats. This is an actual
zero-source/tilted record-information bound, including the exceptional
full boundary, rather than an alphabet-dimension statement. It is a
one-cube or finite-family result. A source error on a growing family
still has to be summed explicitly.

## 2. Fixed object and inherited input

Use the ordinary separator geometry, fixed common `n=2^N`, polynomial
degree `p`, exponent `s>1/2` and the original zero-source state `mu` in
BM and BE. Write `S` for the entire separator record and `nu` for its
true marginal. The local bad event is fixed under that zero-source
law:

\[
 B_Q=\left\{
 \widetilde V_Q(S)>K\right\},\qquad
 \widetilde V_Q=\tau_J^{-1}
 E_\mu\!\left[\sum_{j\ge J,k}2^{-2sj}Z_{Q,jk}^2\mid S\right].
 \tag{BRQ2}
\]

Here `tau_J=C_(p,s,beta_c) 2^(-(2s-1)J)`, exactly as in BE18.
It is not recomputed after choosing a source tilt.

Let `z_L` be the unweighted orthonormal low boundary coordinates,
including the coarsest modes, and `m_L(S)=E[z_L|S]`. Their number is

\[
 d\le 6r_p4^J,\qquad r_p=(p+1)(p+2)/2,
 \tag{BRQ3}
\]

with the full finite face space used if `J` exceeds its resolution.
For `||a||_(p,s)<=R`, its low projection has `||a_L||_2<=R`.
BM37--BM44 give, uniformly over every ordinary separator record,

\[
 \log E[e^{a_L\cdot(z_L-m_L)}\mid S]
       \le C\|a_L\|_2^2/2,
 \tag{BRQ4}
\]

and a finite centered-shape label with log-MGF error at most `eta`.
On `B_Q^c`, the discarded high source contributes at most

\[
 R\sqrt{K\tau_J}+CR^22^{-sJ}.
 \tag{BRQ5}
\]

These are inherited at their stated ordinary-fiber scope. No
correlation inequality is assigned to a hard response-label fiber.

## 3. Quantize the mean without an additional bad set

The complete six-face insertion vector has `6n^2` entries of modulus
`beta_c`. Since `z=n^(-1/2) U^T B` for an orthonormal frame, Parseval
and conditional Jensen give the deterministic bound

\[
 \|m_L(S)\|_2\le \beta_c\sqrt{6n}
 \quad\hbox{for every }S.
 \tag{BRQ6}
\]

For `delta>0`, round each coordinate on a grid of spacing
`2delta/sqrt(d)`. Denote the rounded vector by `m_L^delta`; then

\[
 \|m_L-m_L^\delta\|_2\le\delta,\qquad
 |a_L\cdot(m_L-m_L^\delta)|\le R\delta.
 \tag{BRQ7}
\]

The number of possible mean labels satisfies

\[
 N_{\rm mean}\le
 \left(3+\frac{\beta_c\sqrt{6nd}}{\delta}\right)^d.
 \tag{BRQ8}
\]

The extra `3` covers endpoint rounding. This estimate is only a
finite range count; it assigns no rarity or smallness to the low
mean. Those means can still carry the critical response.

For clarity, a completely explicit size estimate for the centered
shape label is also available. Put

\[
 L(d,M)=\binom{d+M}{M}.
 \tag{BRQ9}
\]

The coefficients `E[(z_L-m_L)^alpha|S]/alpha!`, `|alpha|<=M`, are
bounded in absolute value by `A_M=(C sqrt(max(1,M)))^M`. Indeed BRQ4
bounds each coordinate's absolute `M`th moment; Holder bounds a mixed
moment of total degree at most `M`. Enlarge `C` to include the lower
degrees. Choose `M` such that the scalar exponential Taylor remainder
from BM43 is at most `eta/4` on `||a_L||_2<=R`, and quantize each
nonconstant coefficient with error at most

\[
 \frac{\eta}{4L(d,M)\max(1,R)^M}.
 \tag{BRQ10}
\]

The additional polynomial error is at most `eta/4`. The exact
centered MGF is at least one. For `0<eta<=1`, the approximate
polynomial is at least `1/2`, and the logarithm error is at most
`eta`. The constant coefficient stays exactly one. Thus one may take

\[
 \log N_{\rm shape}\le
 L(d,M)\log\left(
 3+\frac{8A_M L(d,M)\max(1,R)^M}{\eta}
 \right).
 \tag{BRQ11}
\]

Define `T_Q` to consist of the bad/good bit, the rounded mean and
shape label on the good branch, and the complete adjacent separator
record on the bad branch. It is a deterministic local function of
`S`. For its representative source function, use

\[
 g_{T_Q}(a)=a_L\cdot m_L^\delta+\log P_{\rm shape}(a_L)
 \quad\hbox{on the good branch},
 \tag{BRQ12}
\]

and the exact conditional log source function on the bad branch.
Then on every separator record,

\[
 \boxed{\sup_{\|a\|_{p,s}\le R}
 |\Gamma_{Q,S}(a)-g_{T_Q(S)}(a)|
 \le R\sqrt{K\tau_J}+CR^22^{-sJ}+\eta+R\delta.}
 \tag{BRQ13}
\]

All hard compatibility between neighboring labels remains in the
true pushforward `T_*nu`. Quantization is not permission to replace
it by freely chosen label weights.

## 4. Pay the full bad boundary in the actual information budget

Let `p_Q=mu(B_Q)`. BE's zero-source single-chart bound gives

\[
 p_Q\le\sqrt2\,e^{-K/4}.
 \tag{BRQ14}
\]

For the fixed same event under `mu_X=e^X mu/mu(e^X)`,
Cauchy--Schwarz, rather than recomputing its conditional score,
gives

\[
 \mu_X(B_Q)\le A_X\,p_Q^{1/2}
       \le A_X2^{1/4}e^{-K/8},\qquad
 A_X=\frac{\mu(e^{2X})^{1/2}}{\mu(e^X)}.
 \tag{BRQ15}
\]

Fix `A_*>=1` and consider `A_X<=A_*`. For any `r>0` and `n>=2`, take

\[
 K_n=8\left((r+2)\log n+\log A_*+\tfrac14\log2\right).
 \tag{BRQ16}
\]

Both the original law and those tilted laws then have
`mu_X(B_Q)<=n^(-(r+2))`. The bad branch has at most `2^(6n^2)`
possible adjacent boundaries. By the conditional entropy identity,
with `p=mu_X(B_Q)`,

\[
 \begin{aligned}
 H_{\mu_X}(T_Q)
 &\le h_2(p)+(1-p)\log(N_{\rm mean}N_{\rm shape})
                  +6n^2p\log2\\
 &\le \log N_{\rm mean}+\log N_{\rm shape}
       +h_2(n^{-(r+2)})+6(\log2)n^{-r}.
 \end{aligned}
 \tag{BRQ17}
\]

The last step uses `n^(-(r+2))<1/2` and the monotonicity of binary
entropy on that interval. For any finite family of cells,

\[
 H_{\mu_X}((T_Q)_{Q\in\Lambda})
       \le\sum_{Q\in\Lambda}H_{\mu_X}(T_Q).
 \tag{BRQ18}
\]

Shared separator spins and long-range critical correlations do not
invalidate entropy subadditivity. No independence is used. In
particular, the full microscopic alphabet on rare cells does not
force a surface-order average information cost.

## 5. Vanishing local source error and subarea entropy

Fix `R>0`, `gamma>0`, `r>0`, `p`, `s>1/2`, and `A_*`. Set

\[
 \epsilon_n=(\log(n+e))^{-\gamma}.
 \tag{BRQ19}
\]

Use BRQ16, `eta_n=epsilon_n/4` and
`delta_n=epsilon_n/(4R)`. For all sufficiently large `n`, choose

\[
 J_n=\left\lceil
 \frac{1+2\gamma}{2s-1}\log_2\log n+C_0\right\rceil
 \tag{BRQ20}
\]

with `C_0` large enough for the two terms in BRQ5 to be at most
`epsilon_n/4` each. The second term decays faster than needed because
`s(1+2gamma)/(2s-1)>gamma`. This uses the same common `J_n` for all cells at
scale `n`. For the finitely many smaller `n`, take the full face
space and adjust the finite constants. In particular `J_n<N` for
all sufficiently large `n`.

The low dimension and a sufficient Taylor degree obey

\[
 \begin{aligned}
 d_n&=O\!\left((\log n)^{2(1+2\gamma)/(2s-1)}\right),\\
 M_n&=O\!\left(\frac{\log\log n}{\log\log\log n}\right).
 \end{aligned}
 \tag{BRQ21}
\]

This threshold schedule has `K_n/(n 2^(-J_n))->0`. Thus it is
asymptotically below the deterministic score ceiling identified in
LF25 of the companion local-fiber note. The ceiling alone does not
make this logarithmic schedule all-good; no lower bound on the
actual bad-event probability is needed here.

The second statement is asymptotic: the degree is chosen so that
`C exp(CR^2)(CR/sqrt(M+1))^(M+1)<=epsilon_n/16`.
Since `log A_M=O(M log(M+1))`, BRQ8--BRQ11 yield

\[
 \begin{aligned}
 \log N_{\rm mean}&=(\log n)^{O(1)},\\
 \log N_{\rm shape}
 &\le \exp\!\left\{
 O\!\left(\frac{(\log\log n)^2}{\log\log\log n}\right)
 \right\}=n^{o(1)}.
 \end{aligned}
 \tag{BRQ22}
\]

Indeed `log L(d,M)<=M log(d+M)`, and the remaining logarithmic factor
in BRQ11 is smaller on this scale. The exponent in the last bound is
`o(log n)`. BRQ13 and BRQ17 prove BRQ1 together with the asserted
vanishing local source error. In particular

\[
 \frac{H_{\mu_X}(T_Q^{(n)})}{n^2}\longrightarrow0.
 \tag{BRQ23}
\]

This is a coarse response record, not a claim that the original
separator entropy is subarea. Its exact zero-source conditional
decoder can retain substantial information and long-range
dependence.

## 6. Exact weight and source reconstruction after coding

For a finite cell family let `T=(T_Q)`. Its zero-source weight is
still exactly

\[
 \nu_T(t)=\sum_{S:T(S)=t}\nu(S).
 \tag{BRQ24}
\]

The local component kernels constructed in the companion manuscript
can be pushed forward by this additional mean quantization. Total
variation mass of each positive bad kernel is unchanged, and the
conditional kernel keeps its local collar dependence. Thus the
actual-boundary activity estimates are preserved. The good/bad
events are exactly BRQ2, so no new probability estimate is hidden in
the coding operation.

For conditionally independent cell sources put
`Gamma(S)=sum_Q Gamma_(Q,S)(a_Q)` and
`g(T)=sum_Q g_(T_Q)(a_Q)`. If the individual errors are `epsilon_Q`,
write `Delta=sum_Q epsilon_Q`. The two actual retained laws

\[
 d\nu_\Gamma=\frac{e^\Gamma}{\nu(e^\Gamma)}d\nu,
 \qquad
 d\widehat\nu_g=\frac{e^{g(T)}}{\nu(e^{g(T)})}d\nu
 \tag{BRQ25}
\]

then obey

\[
 D(\nu_\Gamma\Vert\widehat\nu_g)
 +D(\widehat\nu_g\Vert\nu_\Gamma)\le\Delta^2,
 \qquad
 \|\nu_\Gamma-\widehat\nu_g\|_{\rm TV}\le\Delta/2.
 \tag{BRQ26}
\]

For completeness, interpolate their log potential. Its derivative
is `Gamma-g`, which lies in an interval of length `2Delta`, so the
second derivative of the log normalizer is at most `Delta^2`.
Integrating gives the symmetric entropy bound. Applying Pinsker in
both directions gives the stated TV constant.

One implements the second law using its tilted `T` marginal and the
exact zero-source decoder `nu(dS|T)`; at zero source this reconstructs
`nu` exactly. Full-spin source reconstruction then uses the same
exact source-dependent interior kernel in both laws. A zero-source
interior kernel cannot replace that sourced kernel in BRQ26.
The estimates also permit a common integrable positive `T`-measurable
weight. They do not compare different zero-source reference laws.

## 7. Remaining boundary

The new conclusion pays the actual information cost of the whole
response record, including rare full boundaries, with a vanishing
local source error. It removes the use of infinitely precise mean
coordinates as an implicit microscopic information store. The
companion component construction supplies genuine local zero-source
weights only while its raw collar or equivalent hidden variables
remain present. The resulting finite code does not eliminate hard
compatibility, prove a finite-range Gibbs potential for `nu_T`, or
produce an absolutely convergent connected logarithmic expansion.

The local error `epsilon_n` in BRQ19 does not itself vanish after
summing an arbitrary growing number of cells. A scale-stable source
allocation and a norm stable under subsequent integration remain
separate tasks. Nonzero macroscopic non-Gaussian response, fixed
pure-power normalization, full-sequence uniqueness and complete
Möbius covariance are not consequences of BRQ1.

## Source and derivation record

The inherited inputs are BM37--BM49 in
[balaban-boundary-mode.md](balaban-boundary-mode.md) and BE9a--BE11,
BE17--BE22 in [balaban-exceptional-response.md](balaban-exceptional-response.md),
at the baseline commit named above. Their published covariance and
Gaussian-flow provenance remains as recorded there. Mean rounding,
explicit alphabet count, actual-law entropy payment, the logarithmic
schedule, and compatibility with the exact local marked kernels are
derived here. The reconstruction argument is the existing BM49
interpolation applied to the new coded record, not a new independence
or posterior-mixing assertion.
