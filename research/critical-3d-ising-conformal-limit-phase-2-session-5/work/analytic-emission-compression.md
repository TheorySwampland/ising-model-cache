# Polylogarithmic records for complete Gaussian source kernels

Date: 2026-10-28 (America/Los_Angeles). Fifth continuation, from
`main@1f531937af2adc23b6327716f3c21a77b242da7f`. The complete unit
ENTRY was reread. This is a forward author derivation. It uses the
published SC construction and original-model moment bounds without
an independent review of unchanged results. The original conformal
scaling-limit proposition remains open.

## 1. Result and the object being compressed

The scalar mesh in [conditional-emission-compression.md](conditional-emission-compression.md)
costs a power of the requested precision. Gaussian smoothing permits
a different construction: match finitely many moments by a positive
quadrature, then round its nodes and weights. Only logarithmically
many atoms and logarithmically many bits per parameter are needed.
The conclusion controls the complete conditional output density and
a continuum of natural magnetic sources, in both directions of KL.

Fix `c>0`, a Gaussian noise standard deviation `tau>0`, and a source
radius `H<infinity`. Let `p` be a finite-support probability law on
the real line. Define

\[
\begin{split}
 m_p(h)&=\int e^{hx}\,p(dx),\\
 u_{p,h}(y)&=\int e^{hx}\varphi_\tau(y-x)\,p(dx),\\
 q_{p,h}(y)&=u_{p,h}(y)/m_p(h),\qquad |h|\le H.
\end{split}
\tag{AE1}
\]

Here `h` tilts the latent variable before adding centered independent
Gaussian noise. These are the physical source kernels, not output
tilts with an uncorrected noise shift.

**Theorem AE-A.** There is a constant `C=C(c,tau,H)` such that for
every `K>=2` and `0<epsilon<=1/4` there is a finite family of positive
finite-atomic probability laws `D_(K,epsilon)`, independent of `p`,
with the following property. Whenever `E_p exp(cX^2)<=K`, one can
assign a decoder `p_hat` in this family for which, simultaneously for
every `|h|<=H`,

\[
\begin{split}
\left|\log\frac{m_{\widehat p}(h)}{m_p(h)}\right|&\le\epsilon,\\
D(q_{p,h}\Vert q_{\widehat p,h})&\le\epsilon,\\
D(q_{\widehat p,h}\Vert q_{p,h})&\le\epsilon,
\end{split}
\tag{AE2}
\]

and

\[
\boxed{
\log|\mathcal D_{K,\epsilon}|
 \le C\log^2(eK/\epsilon).}
\tag{AE3}
\]

Every decoder has at most `C log(eK/epsilon)` atoms. Its support is
in `[-B-1,B+1]`, where `B^2<=C log(eK/epsilon)`, and it satisfies

\[
 E_{\widehat p}e^{cX^2/2}\le C K.
\tag{AE4}
\]

For every fixed nonnegative integer `r`, once the matched degree is
at least `r`, the same construction has

\[
 \left|E_{\widehat p}X^r-E_pX^r\right|
 \le C_r\epsilon.
\tag{AE5}
\]

The constants in AE5 can depend on `r`; the decoder and codebook do
not change when a fixed moment order is subsequently selected. The
theorem concerns Gaussian output kernels. It does not assert that
the latent laws `p` and `p_hat` are close in total variation or in
Wasserstein distance.

## 2. Uniform density and tail estimates

We first give estimates shared by the original and decoded laws.
Suppose a probability law `v` obeys
`E_v exp(aX^2)<=K_*`, with `a>0` and `K_*>=2`. Put
`b=(log(K_*)/a)^(1/2)`. Jensen and the elementary quadratic bound on
`H|X|` give

\[
 e^{-Hb}\le m_v(h)
 \le K_*e^{H^2/(4a)},\qquad |h|\le H.
\tag{AE6}
\]

Since
`u_(v,h)(y)=phi_tau(y) E_v exp[(h+y/tau^2)X-X^2/(2tau^2)]`, another
application of Jensen gives

\[
 u_{v,h}(y)\ge\varphi_\tau(y)
  \exp\left[-(H+|y|/\tau^2)b-b^2/(2\tau^2)\right].
\tag{AE7}
\]

The normalized density is a Gaussian mixture, so it is at most
`(2 pi tau^2)^(-1/2)`. Combining this with AE6--AE7 shows that two
laws with the same exponential-square budget satisfy

\[
 \left|\log\frac{q_{v,h}(y)}{q_{w,h}(y)}\right|
 \le C\{1+\log K_*+y^2\}.
\tag{AE8}
\]

All these densities are strictly positive. There is no division by
a small latent atom or a source-dependent exceptional event.

Choose
`d=min(a/8,1/(8 tau^2))`. Under the normalized source law,
`Y=X+tau Z`, with `Z` independent standard Gaussian. The inequalities
`Y^2<=2X^2+2tau^2Z^2` and
`H|X|<=aX^2/4+H^2/a` imply

\[
 E_{q_{v,h}}e^{dY^2}\le C K_*.
\tag{AE9}
\]

Indeed, the numerator uses at most `E exp(aX^2/2)<=sqrt(K_*)`,
the reciprocal normalizer is at most `exp(Hb)<=C sqrt(K_*)`, and
the Gaussian factor is at most `sqrt(2)`. Consequently

\[
 E_{q_{v,h}}\left[(1+\log K_*+Y^2)
       {\bf1}_{\{|Y|>Y_0\}}\right]
 \le C K_*(1+\log K_*)e^{-dY_0^2/2}.
\tag{AE10}
\]

To obtain this last bound, absorb the polynomial factor into
`C(1+log K_*) exp(dY^2/2)` and use AE9. These estimates will control
the unbounded output region in both relative entropies.

## 3. Positive moment quadrature on a truncated latent interval

Set

\[
 S=\log(eK/\epsilon),\qquad
 T_B(x)=x{\bf1}_{\{|x|\le B\}},\qquad
 p_B=(T_B)_\#p.
\tag{AE11}
\]

The clipped law still obeys `E exp(cX^2)<=K`. Its source kernel and
normalizer differ from those of `p`, uniformly in `y` and `|h|<=H`,
by

\[
 \sup_{|h|\le H,y}|u_{p,h}(y)-u_{p_B,h}(y)|
 +\sup_{|h|\le H}|m_p(h)-m_{p_B}(h)|
 \le C K e^{-cB^2/2}.
\tag{AE12}
\]

For example, on the removed tail,
`e^(H|X|)<=exp(H^2/(2c)) exp(cX^2/2)` and
`exp(cX^2/2) 1_(|X|>B)<=exp(-cB^2/2) exp(cX^2)`.
The extra atom at zero contributes at most the original tail mass.
The Gaussian density has a fixed global upper bound.

For an even integer `m=2j>=2`, a positive law `p_*` on at most `m+1`
points of `[-B,B]` can be chosen so that

\[
 \int x^k\,p_*(dx)=\int x^k\,p_B(dx),
 \qquad 0\le k\le m.
\tag{AE13}
\]

Here only an elementary finite-dimensional fact is needed. If a
finite positive representation of the moment vector has more than
`m+1` nodes, the vectors `(1,x,...,x^m)` are linearly dependent.
Move the weights along a nonzero dependence until one weight first
reaches zero. The zeroth moment forces the dependence to have both
signs; positivity and every listed moment are preserved. Iterating
leaves at most `m+1` nodes. Deterministic tie choices make this an
assignment rather than a new source-dependent selection. The Ising
conditional laws to which the theorem is applied have finite support.

There is also a useful exponential-square bound for this quadrature.
Termwise positivity, moment matching and the Taylor remainder give

\[
 E_{p_*}e^{cX^2}
 \le K+e^{cB^2}\frac{(cB^2)^{j+1}}{(j+1)!}.
\tag{AE14}
\]

For `j+1>=max(e^2 cB^2,cB^2+1)`, the remainder is at most one:
use `(j+1)!>=((j+1)/e)^(j+1)`. Thus quadrature does not replace
the conditional tail budget by the much larger worst-case bound
`exp(cB^2)`.

## 4. Gaussian analyticity controls the full density

For `|y|<=Y_0`, write

\[
 e^{hx}\varphi_\tau(y-x)
  =\varphi_\tau(y)
     \exp\left[(h+y/\tau^2)x-x^2/(2\tau^2)\right].
\tag{AE15}
\]

The last factor is entire in `x`. On the complex circle `|z|=2B`,
its modulus is at most

\[
 \exp\left[2B(H+Y_0/\tau^2)+2B^2/\tau^2\right].
\tag{AE16}
\]

Cauchy's coefficient bound and the geometric series therefore
bound the Taylor remainder beyond degree `m`, uniformly on
`[-B,B]`, by twice AE16 times `2^(-m-1)`. Subtracting the integrals
against the two probability laws cancels every lower coefficient
by AE13. The normalizer has the same argument with the entire
function `exp(hx)`. Consequently

\[
\begin{split}
 &\sup_{|h|\le H,|y|\le Y_0}
       |u_{p_B,h}(y)-u_{p_*,h}(y)|\\
 &\quad+\sup_{|h|\le H}|m_{p_B}(h)-m_{p_*}(h)|
 \le C\exp[C(B^2+Y_0^2+1)],2^{-m}.
\end{split}
\tag{AE17}
\]

This estimates the density, not just finitely many source
derivatives. It is the step which replaces SC's precision-dependent
latent mesh size by a logarithmic number of atoms.

## 5. A finite codebook with rounded positive weights

Pad the quadrature to `M=m+1` labelled nodes with zero weights if
necessary. Round each node to a fixed grid of mesh `delta<=1` on
`[-B-1,B+1]`. Round each weight upward in steps `eta/M`, and then
normalize the rounded weights by their sum. The rounded sum lies
in `[1,1+eta]`; the total absolute change of the weights is at most
`2 eta`. Denote the resulting probability law by `p_hat`.

The grid derivative of `exp(hx) phi_tau(y-x)` is uniformly bounded
in `y` by `C exp(H(B+1))`: both a Gaussian density and its first
derivative have bounded supremum. The same statement holds for
`exp(hx)` without the Gaussian factor. Hence

\[
\begin{split}
 &\sup_{|h|\le H,y}|u_{p_*,h}(y)-u_{\widehat p,h}(y)|\\
 &\quad+\sup_{|h|\le H}|m_{p_*}(h)-m_{\widehat p}(h)|
 \le C e^{H(B+1)}(\delta+\eta).
\end{split}
\tag{AE18}
\]

Using `(x+delta)^2/2<=x^2+delta^2`, AE14 also gives

\[
 E_{\widehat p}e^{cX^2/2}
 \le e^c(K+1)+2\eta e^{c(B+1)^2/2}\le C_cK,
\tag{AE19}
\]

provided `eta exp(c(B+1)^2/2)<=1`. Thus AE4 holds with a constant
fixed before the other approximation parameters are selected.

There are at most `2+2(B+1)/delta` choices per node and
`2+M/eta` choices per unnormalized weight. Normalization introduces
no additional parameter. It follows that

\[
 \log|\mathcal D_{K,\epsilon}|
 \le M\log[2+2(B+1)/\delta]+M\log(2+M/\eta).
\tag{AE20}
\]

All weights stay nonnegative. No signed approximate density is
introduced, and no raw conditional probability is stored to
infinite precision.

## 6. Choosing the parameters and proving both KL directions

The constants below depend only on `c,tau,H`. They can be chosen
sequentially, so the argument is not an implicit error condition.

1. Fix the common budget `K_*=C_cK` from AE19, with exponent
   `a=c/2`, and choose `Y_0^2=A_0 S`. Choose the fixed constant
   `A_0` large enough that AE8--AE10 make each density's tail
   contribution to absolute log-ratio at most `epsilon/4`.
2. On `|y|<=Y_0`, AE6--AE7 now give a common lower bound
   `exp(-C_0 S)` for both unnormalized densities and normalizers.
   Choose a fixed `C_1>C_0+2`, with a further constant margin if
   needed, so that an absolute error at most `exp(-C_1 S)` makes
   each of the two log-errors at most `epsilon/8`.
3. Choose `B^2=A_1 S`, with `A_1` large enough that AE12 is at
   most `exp(-C_1 S)/3`.
4. Choose an even `m` between fixed multiples of `S`, large
   enough for AE14 and for AE17 to be at most
   `exp(-C_1 S)/3`.
5. Choose `delta=eta=exp(-A_2 S)`, with fixed `A_2` large
   enough for AE18 to be at most `exp(-C_1 S)/3` and for the
   condition in AE19. Increase the margins so that the fixed
   moment errors below are also bounded as stated.

These choices have

\[
 B^2+Y_0^2+m+\log(1/\delta)+\log(1/\eta)\le C S.
\tag{AE21}
\]

The original and decoded normalized source densities consequently
satisfy

\[
 \sup_{|h|\le H,|y|\le Y_0}
       |\log q_{p,h}(y)-\log q_{\widehat p,h}(y)|
 \le\epsilon/4.
\tag{AE22}
\]

On the complementary output region, AE8 bounds the same log-ratio
and AE10 integrates it under either density. Splitting either KL
integral at `Y_0` proves its bound in AE2. The log-normalizer bound
was proved in step 2. Finally, AE20--AE21 prove AE3. In particular,
this proof does not use a triangle inequality for relative entropy,
which would be invalid for the three approximations made above.

For AE5, the exact quadrature matches the clipped `r`th moment
when `r<=m`. The removed tail is bounded by
`C_r K exp(-cB^2/2)`. The node and weight rounding costs are at
most

\[
 C_r\{\delta(B+1)^{r-1}+\eta(B+1)^r\}.
\tag{AE23}
\]

Fixed powers of `S` are absorbed by the constant margins in AE21,
with a constant allowed to depend on `r`. This proves AE5. The
zeroth moment is exactly one throughout the construction.

## 7. Applying the code to the actual Ising boundary law

Use the same disjoint physical `L`-cubes and inner raw boundaries
`xi_i` as in SC. Let

\[
 X_i=M_{L,i}/\sqrt{V(L)},\qquad
 K_i(\xi_i)=E[e^{X_i^2/8}\mid\xi_i],\qquad
 a_L=6L^2-12L+8.
\tag{AE24}
\]

The original signed-source covariance comparison, as used in FE8--FE9
and SC9, gives

\[
 E e^{X_i^2/8}\le C_*=2/\sqrt3.
\tag{AE25}
\]

Take `c=1/8`. On `K_i<=K`, store the finite analytic-kernel code
from AE-A. On `K_i>K`, store a flag and the entire raw boundary,
and use its exact conditional kernel. The same source-independent
assignment is used for all `|h_i|<=H`. Every raw boundary therefore
satisfies AE2, including exceptional ones; there is no bad-event
term in the conditional approximation error.

For the actual zero-source law, the expected record entropy obeys

\[
 H(C_i)\le\log2+C\log^2(eK/\epsilon)
        +\frac{C_*}{K}a_L\log2.
\tag{AE26}
\]

The entropy estimate uses the finite good-code alphabet, the raw
boundary alphabet on the bad branch, and
`P(K_i>K)<=C_*/K`. It does not assume any independence of records.

For a genuine finite physical source `S_phys` on the original spins,
put

\[
 A_{S}=\frac{E e^{2S_{\rm phys}}}{(Ee^{S_{\rm phys}})^2}.
\tag{AE27}
\]

Cauchy--Schwarz gives bad-record probability at most
`sqrt(A_S C_*/K)` under that normalized source law. Thus

\[
 H_{S}(C_i)\le\log2+C\log^2(eK/\epsilon)
       +\sqrt{A_SC_*/K}\,a_L\log2.
\tag{AE28}
\]

This is useful for families with a proved uniform physical Laplace
budget, such as the normalized magnetic probes in SC. It is not a
bound for arbitrary order-one fields on arbitrarily many sites.

In particular, for any fixed `alpha>0`, the choice

\[
 K=\max(2,L^4),\qquad \epsilon=L^{-\alpha}
 \quad\Longrightarrow\quad H_S(C_i)=O_\alpha(\log^2 L)
\tag{AE29}
\]

holds for all sufficiently large `L` and every such source family.
The zero-source estimate is included. Unlike SC's scalar mesh,
there is no upper restriction on `alpha` from the good-record
information cost. The rare branch still retains an area-size
worst-case alphabet; no worst-case polylogarithmic claim is made.

## 8. Complete correlated prior, source normalization, and RG error

Retain the exact joint boundary law `mu_xi`. Conditional on those
boundaries, the original block interiors are independent. In a
finite window `I` with `N` blocks, the actual and approximate
unnormalized joint source laws are

\[
 \mu_\xi(d\xi)\prod_{i\in I}u_{p_{\xi_i},h_i}(y_i)\,dy_i,
 \qquad
 \mu_\xi(d\xi)\prod_{i\in I}u_{\widehat p_{C_i},h_i}(y_i)\,dy_i.
\tag{AE30}
\]

Let their masses be `Z_h` and `Z_hat_h`. Applying AE2 block by block
and retaining the reweighted boundary prior gives exactly the SC
normalization calculation:

\[
\begin{split}
 |\log(\widehat Z_h/Z_h)|&\le N\epsilon,\\
 D(P_h^{\xi,Y}\Vert\widehat P_h^{\xi,Y})&\le3N\epsilon,\\
 D(\widehat P_h^{\xi,Y}\Vert P_h^{\xi,Y})&\le3N\epsilon.
\end{split}
\tag{AE31}
\]

For completeness, the source-normalized boundary densities have
log-ratio bounded by `2N epsilon`, and the conditional product
kernels contribute at most `N epsilon` by the entropy chain rule.
At zero source, both local masses are exactly one and the two KL
bounds improve to `N epsilon`. Projection retains these bounds for
`(C,Y)` and for `Y` alone. The actual sourced code prior is the
pushforward of the full reweighted raw-boundary law; it need not
factor into functions of the individual codes. The approximate
sourced prior is the exact zero-source `mu_C` reweighted by the
product of decoded source masses. This distinction is included in
AE31, not discarded.

The approximate sourced raw-boundary law differs from the actual
one by a density ratio at most `exp(2N epsilon)`. Therefore AE28
also gives the same order of entropy for the approximate sourced
code law when `N epsilon` is bounded.

For a normalized physical source family with `Z_h<=M` and
`N epsilon<=1`, the same unnormalized Hellinger identity as SC75
gives

\[
 \mathcal H_{\tau,h}(P^Y,\widehat P^Y)^2
 \le6M N\epsilon,
\tag{AE32}
\]

where
`H_(tau,h)^2=exp(-tau^2|h|^2/2) integral exp(h dot y)(sqrt p-sqrt q)^2 dy`.
Both laws are positive Gaussian convolutions. The natural source
law, corrected source mass, and complete output law in this metric
are exactly those used in [gaussian-source-transport.md](gaussian-source-transport.md).
Every finite GF composition contracts AE32 after its source
pullback, with no multiplication by the number of RG steps. The
fine window must contain the full preimage and the pulled-back
sources must lie in the code's prescribed source interval.

At macroscopic side `R`, with `N=(R/L)^3` and compatible integer
blocks, AE29 has

\[
 N\epsilon=R^3/L^{3+\alpha},\qquad
 H_S(C_I)\le\sum_{i\in I}H_S(C_i)
       =O_\alpha\big((R/L)^3\log^2L\big).
\tag{AE33}
\]

For every fixed `0<ell<2/3`, one may take `L` of order `R^ell`
and any fixed `alpha>3/ell-3`. The total kernel/source error tends
to zero and FE's original-field discrepancy tends to zero. A useful
near-endpoint choice is

\[
 L\asymp R^{2/3}/\log R,\qquad \alpha>3/2:
 \quad H_S(C_I)=O(R\log^5R),\quad N\epsilon\longrightarrow0.
\tag{AE34}
\]

These are sufficient information upper bounds for the stored
records. They do not count the decoder's fresh sampling randomness,
assert optimality, or identify a critical exponent. The integer
formula can be implemented along divisible scales; rounding and
whole-field source budgets are treated in
[noise-adapted-source-renormalization.md](noise-adapted-source-renormalization.md).

## 9. Scope and next interface

The construction improves the actual expected information needed
to predict complete smoothed collective source kernels from a
power of `L` to a power of `log L`. It controls full conditional
densities, not merely conditional means or a truncated Taylor
series of a partition function. Positivity, all source masses,
the exact correlated prior, and the exceptional branch remain in
the finite-window law.

The target is a deterministic code of the raw boundary which predicts
the complete conditional source experiment before a fresh interior
draw. It is not the information needed to store an already sampled
block magnetization: that integer already has at most `L^3+1` values
and can be retained in `O(log L)` bits, with its own exact correlated
prior. Neither retaining that sample nor the present kernel code
automatically controls the interaction of its prior. The information
bounds above compare two boundary-to-kernel encodings of the same
conditional experiment.

It does not localize `-log mu_C`. A small record entropy alone is
not a bound on the range, norm, or response of that interaction.
The microscopic reconstruction obstruction in BI still applies to
its original target. The new code intentionally forgets most
microscopic information while predicting the specified collective
Gaussian kernels. No uniform critical action class or full
non-Gaussian conformal limit follows from AE-A.

For extensions with additional exact local marks, AE-A applies to
the conditional magnetization law given the augmented mark and
raw boundary. The tower identity still gives AE25, so the same
exceptional-record estimate is available. To infer bounds under a
new physical source family one must separately prove its actual
Laplace budget and retain every source term, including crossing
bonds. No thermal budget is assumed in this note.

## Inputs and derivation record

- [conditional-emission-compression.md](conditional-emission-compression.md),
  SC1--SC47 and SC74--SC76: the actual boundary disintegration,
  complete source normalization and Gaussian-corrected RG metric.
  AE12--AE23 replace the scalar-mesh construction; the later
  conditional-mixture assembly is explicitly retained.
- [gaussian-field-equivalence.md](gaussian-field-equivalence.md),
  FE8--FE14: original signed-source Laplace control and the
  field-preserving scale window. The original-model comparison is
  due to Ding, Song and Sun, [Corollary 1.3](https://arxiv.org/html/2107.09243v3),
  at the scope already read and used in FE and SC.
- [gaussian-source-transport.md](gaussian-source-transport.md),
  GT11--GT23: source pullback, corrected Hellinger contraction,
  naturally sourced law and finite-response consequences.
- The positive finite moment reduction, rounding bounds, analytic
  density estimate and both KL directions are derived in this
  note. No literature-priority claim or numerical certificate is
  attached to these derivations.
