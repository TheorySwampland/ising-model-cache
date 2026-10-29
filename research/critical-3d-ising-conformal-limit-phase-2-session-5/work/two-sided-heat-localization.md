# Two-sided score localization from Gaussian heat and boundary information

Date: 2026-10-28 (America/Los_Angeles). Session-5 forward exploration,
continuing the batch published in `64f94979ed2fff7b8623f0e20c02447b33f4c6db`
at remote baseline `82d9df67e7ada7d8c56190158f78e12aea6f51d0`.
The complete unit entry and root guide were read. This is an author
derivation, not an independent review or a claim of literature priority.
The original non-Gaussian conformal-limit proposition remains open.

## 1. What this adds

The previous SI note obtained a spatial entropy rate and a quantitative
one-sided score approximation, while leaving the two-sided conditional
information input unproved. There is a route around that input. Heat all
Gaussian output coordinates simultaneously, apply the finite-dimensional
de Bruijn identity to a cube and a finite part of its exterior, and then
exhaust the exterior. The original Ising Markov boundary bounds the total
information available for this dissipation.

The result is an actual-law, two-sided score estimate, integrated over the
common Gaussian noise variance. For normalized block side `L` and coarse
locality radius `R`, the squared full-versus-local score error satisfies

\[
 \int_0^\infty e_{L,R}(t)\,dt
 \le \frac{12L^2\log2}{R+1}.
\]

Consequently, for almost every **single fixed noise variance** `t>0`,
simultaneously for every fixed integer `L` and every `epsilon>0`,

\[
 e_{L,R}(t)
 =o_{L,t,\epsilon}\!\left(
       \frac{(\log R)^{1+\epsilon}}{R}\right).
\]

At these noise levels the true two-sided score has an absolutely
convergent expansion into smooth finite-cylinder functions in `L^2` of
the actual output law, with a diameter weight of every order less than
`1/2`. The same noise can be chosen for a prescribed countable sequence
of block scales with summable locality errors, at the explicit radius
cost given below.

These are averaged-law statements. They do not assert a uniform bound
over exterior records, give a rate at a preassigned exceptional noise
level, or bound a complete interaction norm uniformly in `L`. A companion
complete-action construction can use the cube Fisher bound directly;
this note does not obtain a potential merely by truncating scores.

## 2. Actual Gaussian output and its two-sided conditional score

Use the original zero-field free critical nearest-neighbor Ising state
`mu` and the PC/SI normalization:

\[
 B_z=Lz+\{0,\ldots,L-1\}^3,\qquad
 X_z=\frac{M_{B_z}}{s_L},\qquad
 s_L^2=E_\mu M_{B_0}^2,\qquad
 Y_z^t=X_z+\sqrt t\,Z_z.
 \tag{TH1}
\]

The `Z_z` are independent standard Gaussians, independent of the spins.
Then `E X_z=0`, `E X_z^2=1`, and `|X_z|<=K_L:=L^3/s_L` for fixed `L`.
Write `P_{L,t}` for the entire stationary output law. In this note `t`
is **noise variance**, so the earlier parameter `tau` equals `sqrt(t)`.
Every coordinate in `P_{L,t}` has this same variance.

For a finite set `A` containing `i`, its positive smooth density has
score

\[
 \begin{split}
 s_{i,A}^t(Y_A^t)
 &:=\partial_{y_i}\log p_{L,A}^t(Y_A^t)\\
 &=-\frac{Y_i^t}{t}
       +\frac{E[X_i\mid Y_A^t]}{t}
  =-\frac1{\sqrt t}E[Z_i\mid Y_A^t].
 \end{split}
 \tag{TH2}
\]

The full two-sided score is well defined in `L^2` by

\[
 s_i^t=-\frac{Y_i^t}{t}
       +\frac{E[X_i\mid Y_{\mathbb Z^3}^t]}{t},
 \qquad
 E[s_i^t\mid Y_A^t]=s_{i,A}^t.
 \tag{TH3}
\]

This is also the score, in its real argument, of the actual one-site
conditional density given all other outputs. Indeed, conditional on
those outputs, `X_i` has a probability law supported in `[-K_L,K_L]`
and `Z_i` remains an independent Gaussian. The resulting Gaussian
mixture has a positive smooth density. No continuity of this conditional
density as a function of the infinite exterior record is assumed.

For a finite cube `C`, and for the centered coarse cube
`Q_R={z:|z|_infinity<=R}`, define

\[
 \begin{split}
 F_{L,C}(t)
 &:=\sum_{i\in C}E_{P_{L,t}}
                   |s_i^t-s_{i,C}^t|^2\\
 &=\frac1{t^2}\sum_{i\in C}
 E\left|E[X_i\mid Y_{\mathbb Z^3}^t]
             -E[X_i\mid Y_C^t]\right|^2,\\
 e_{L,R}(t)
 &:=E_{P_{L,t}}|s_0^t-s_{0,Q_R}^t|^2.
 \end{split}
 \tag{TH4}
\]

All score comparisons use the same actual probability law at the same
noise variance. In particular, these are not score comparisons between
an original ferromagnetic model and its nonferromagnetic posterior.

## 3. Finite sets: both sides of the information dissipate

Fix `C=C_n={0,...,n-1}^3` and a finite `D` in its coarse complement.
Let `V_C` denote the physical spin cube of side `Ln`. The original
nearest-neighbor Markov property and data processing give, at every
noise variance,

\[
 \begin{split}
 I_{C,D}(t)
 &:=I(Y_C^t;Y_D^t)\\
 &\le I(\sigma_{V_C};\sigma_{V_C^c})
 \le |\partial_{\rm in}V_C|\log2
 \le 6L^2n^2\log2=:A_{L,n}.
 \end{split}
 \tag{TH5}
\]

One can replace the last boundary bound by
`[(Ln)^3-(Ln-2)_+^3] log 2`. The displayed constant also covers cubes
of physical side one. Only the original spin Markov property is used;
the block magnetizations need not form a Markov field. This is the
classical boundary-information argument of Wolf et al., Eq. (2),
already used in SI.

For finite sets, write `J_A(t)=E|grad log p_A^t|^2`. The heat equation
has generator `Delta/2`, hence `d h(Y_A^t)/dt=J_A(t)/2`. Thus

\[
 \boxed{\quad
 -2I_{C,D}'(t)
 =J_{C\cup D}(t)-J_C(t)-J_D(t)
 =A_{C,D}(t)+B_{C,D}(t),
 \quad}
 \tag{TH6}
\]

where the two nonnegative terms are

\[
 \begin{split}
 A_{C,D}(t)
 &=\sum_{i\in C}E|s_{i,C\cup D}^t-s_{i,C}^t|^2\\
 &=\frac1{t^2}\sum_{i\in C}
 E|E[X_i\mid Y_{C\cup D}^t]-E[X_i\mid Y_C^t]|^2,\\
 B_{C,D}(t)
 &=\sum_{j\in D}E|s_{j,C\cup D}^t-s_{j,D}^t|^2.
 \end{split}
 \tag{TH7}
\]

For example, `E[s_{i,C union D}|Y_C]=s_{i,C}` follows from (TH2).
The `C` contribution to `J_{C union D}-J_C` is therefore exactly
the squared orthogonal-projection error `A_{C,D}`; the same argument
gives the `D` contribution. This verifies the sign and the factor two.

For completeness, each finite density is a Gaussian convolution of a
bounded random vector. Its entropy is finite; differentiating the heat
equation and integrating by parts gives the de Bruijn identity above.
Gaussian tails and the bound
`|grad log p_A(y)|<=(|y|+K_L sqrt(|A|))/t` justify this calculation
uniformly on every compact positive noise interval. Thus no formal
infinite-volume entropy derivative is needed.

Integrating the finite identity yields, for `0<a<b<infinity`,

\[
 \begin{split}
 \int_a^b A_{C,D}(t)\,dt
 &\le\int_a^b[A_{C,D}(t)+B_{C,D}(t)]\,dt\\
 &=2[I_{C,D}(a)-I_{C,D}(b)]
 \le2A_{L,n}.
 \end{split}
 \tag{TH8}
\]

The other side of the boundary also dissipates information. Dropping
its nonnegative term is the only loss at this step. It would be
incorrect to identify the full derivative of the simultaneously heated
mutual information with just `A_{C,D}`.

## 4. Exhausting the actual exterior

Choose increasing finite `D_m` exhausting `C^c`. For each fixed `t`,
conditional-expectation martingale convergence in `L^2` gives
`A_{C,D_m}(t) increasing to F_{L,C}(t)`. Monotonicity follows directly
from nested orthogonal projections. The finite mutual informations
increase to
`I_C(t):=I(Y_C^t;Y_{C^c}^t)`, which is finite by (TH5).

Apply monotone convergence to the left side of (TH8), and ordinary
convergence to its two finite endpoints. This proves the useful
finite-to-infinite statement

\[
 \boxed{\quad
 \int_a^b F_{L,C}(t)\,dt
 \le2[I_C(a)-I_C(b)]\le2A_{L,n}.
 \quad}
 \tag{TH9}
\]

The finite-set integrands are continuous for positive `t`; their
monotone limit supplies the required measurable version of `F`.
No interchange of an infinite-dimensional derivative and a limit has
been made. In particular, (TH9) does not assert that an infinite exterior
Fisher term exists or that `I_C` has no singular dissipation.

The Markov chain `Y_C^t -- X_C -- Y_{C^c}^t` gives

`I_C(t)<=I(X_C;Y_C^t)<=n^3 log(1+1/t)/2`.

The last inequality follows from the independent Gaussian noise and
`E X_i^2=1`, using the Gaussian maximum-entropy bound for each
coordinate and subadditivity. Therefore `I_C(t)` tends to zero as
`t` tends to infinity. Letting `b` tend to infinity in (TH9), and then
`a` decrease to zero, gives

\[
 \boxed{\begin{split}
 \int_a^\infty F_{L,C_n}(t)\,dt
 &\le2I_{C_n}(a)
 \le\min\{12L^2n^2\log2,\ n^3\log(1+1/a)\},
 \quad a>0,\\
 \int_0^\infty F_{L,C_n}(t)\,dt
 &\le12L^2n^2\log2.
 \end{split}}
 \tag{TH10}
\]

Passing to zero noise uses only monotone convergence of the nonnegative
integral and the noise-independent boundary bound. It does not require
a differential entropy at `t=0`, where the outputs are discrete.

After dividing by the coarse volume, the precise interface-to-volume
cost is

\[
 \boxed{\qquad
 \int_0^\infty\frac{F_{L,C_n}(t)}{n^3}\,dt
 \le\frac{12L^2\log2}{n}.
 \qquad}
 \tag{TH11}
\]

## 5. Quantitative two-sided locality

Set `n=R+1`. For every `i` in `C_n`, the translated radius-`R` cube
`i+Q_R` contains all of `C_n`. The projection identity (TH3) implies

`E|s_i-s_{i,i+Q_R}|^2 <= E|s_i-s_{i,C_n}|^2`.

Stationarity makes the left side equal to `e_{L,R}` at every site.
Summing and using (TH11) proves

\[
 \boxed{\begin{split}
 e_{L,R}(t)&\le
       \frac{F_{L,C_{R+1}}(t)}{(R+1)^3},\\
 \int_0^\infty e_{L,R}(t)\,dt
 &\le\frac{C_0L^2}{R+1},\qquad C_0:=12\log2.
 \end{split}}
 \tag{TH12}
\]

For each fixed `t`, `e_{L,R}` decreases as `R` increases. This is a
spatial projection monotonicity, not a claim of monotonicity in noise.
There are also the elementary envelopes

\[
 0\le e_{L,R}(t)\le\min\{t^{-1},t^{-2}\},\qquad
 0\le F_{L,C_n}(t)/n^3\le\min\{t^{-1},t^{-2}\}.
 \tag{TH13}
\]

The first bound follows from `s_i=-E[Z_i|Y]/sqrt(t)` and orthogonal
projection; the second uses the posterior-mean form and `Var X_i=1`.

For any interval `I=[a,b]` with `0<a<b<infinity`, a public common
noise `T` chosen uniformly in `I` satisfies

\[
 E_T e_{L,R}(T)\le\frac{C_0L^2}{|I|(R+1)},\qquad
 \operatorname{Leb}\{t\in I:e_{L,R}(t)>u\}
 \le\frac{C_0L^2}{(R+1)u},\quad u>0.
 \tag{TH14}
\]

In particular a good fixed noise exists in every positive interval.
The random-noise formulation always conditions on the public parameter
`T`. It does not replace the output family by an unmarked mixture and
then assert preservation of Gaussian-cumulant identities.

## 6. Almost every fixed noise works for all spatial radii

For any `epsilon>0`, Tonelli's theorem applied to (TH12) gives

\[
 \begin{split}
 &\int_0^\infty
 \sum_{k\ge0}\frac{2^k}{(k+1)^{1+\epsilon}}
                  e_{L,2^k}(t)\,dt\\
 &\hspace{1cm}\le
 C_0L^2\sum_{k\ge0}\frac1{(k+1)^{1+\epsilon}}<\infty.
 \end{split}
 \tag{TH15}
\]

Thus the series in (TH15) is finite for almost every `t`, and its
individual terms tend to zero. For dyadic radii this gives a little-o
bound; the spatial monotonicity of `e` extends it to all integer radii:

\[
 \boxed{\qquad
 e_{L,R}(t)
 =o_{L,t,\epsilon}\!\left(
           \frac{[\log(2+R)]^{1+\epsilon}}{R+1}\right),
 \quad\text{for almost every }t>0.
 \qquad}
 \tag{TH16}
\]

Taking a countable intersection over integer `L>=1` and positive
rational `epsilon` produces **one full-Lebesgue-measure set of noise
variances** on which (TH16) holds for every fixed `L` and every
`epsilon>0`. No constant or convergence modulus is asserted to be
uniform in `L` or in the chosen `t`.

More generally, any summable nonnegative sequence `(a_k)` can replace
`(k+1)^(-1-epsilon)` in (TH15). A convenient power-weight version is

\[
 \sum_{k\ge0}2^{\alpha k}e_{L,2^k}(t)<\infty,
 \qquad 0\le\alpha<1,
 \tag{TH17}
\]

for almost every fixed noise, simultaneously over a countable set of
parameters. The expectation of this series over noise is at most
`C_0 L^2 sum_k 2^((alpha-1)k)`.

The posterior means inherit the same information: their squared
localization error is exactly `t^2 e_{L,R}(t)`. On a bounded noise
interval this factor costs at most its upper endpoint squared.

## 7. A weighted, absolutely convergent cylinder expansion of the true score

Fix a noise in the full-measure set above, and abbreviate
`s_k=s_{0,Q_{2^k}}^t` for `k>=0`. Let `d_k=s_k-s_{k-1}` for `k>=1`.
These are orthogonal martingale increments under `P_{L,t}`. In
particular,

\[
 \|d_k\|_{L^2(P_{L,t})}^2
 =e_{L,2^{k-1}}(t)-e_{L,2^k}(t)
 \le e_{L,2^{k-1}}(t).
 \tag{TH18}
\]

There is a direct integrated bound stronger than mere unweighted
square summability. For a compact positive interval `I` and arbitrary
nonnegative weights `b_k`, Cauchy--Schwarz in the noise variable gives

\[
 \begin{split}
 \int_I\sum_{k\ge1}b_k
                 \|d_k\|_{L^2(P_{L,t})}\,dt
 &\le L\sqrt{C_0|I|}
       \sum_{k\ge1}\frac{b_k}{\sqrt{2^{k-1}+1}}.
 \end{split}
 \tag{TH19}
\]

All norms here are evaluated in the indicated noise-dependent actual
law; only their scalar values are integrated. The result follows first
for finite sums from (TH12), and then for the whole series by Tonelli.

Choose `b_k=2^(gamma k)` with `0<=gamma<1/2`. The right side is finite.
One may also choose the endpoint weight
`b_k=2^(k/2)/(k+1)^(1+epsilon)`. Countably many compact intervals cover
the positive noise axis. Taking the corresponding countable
intersections, one obtains at a single full-measure set of noise values

\[
 \begin{split}
 &\sum_{k\ge1}2^{\gamma k}
            \|d_k\|_{L^2(P_{L,t})}<\infty,
                    &&0\le\gamma<\tfrac12,\\
 &\sum_{k\ge1}\frac{2^{k/2}}{(k+1)^{1+\epsilon}}
            \|d_k\|_{L^2(P_{L,t})}<\infty,
                    &&\epsilon>0.
 \end{split}
 \tag{TH20}
\]

These statements hold simultaneously for all integer `L`. Each
increment is a smooth cylinder function supported in a cube of
diameter `2^(k+1)`. Thus the first line is an absolute `L^2` expansion
with an actual polynomial diameter weight, not only an orthogonal
square telescope. Martingale convergence identifies its sum:

\[
 s_0^t=s_{0,Q_1}^t+\sum_{k\ge1}d_k
 \quad\text{in }L^2(P_{L,t})\text{ and almost surely},
 \qquad
 \sum_{k\ge1}2^{\gamma k}|d_k(Y)|<\infty
 \quad P_{L,t}\text{-a.s.}
 \tag{TH21}
\]

The last assertion follows by integrating the nonnegative weighted
absolute series and using `||d_k||_1<=||d_k||_2`. Translation and a
countable intersection give the same almost-sure conclusion at every
coarse site. This does not give a uniformly convergent series over all
records or a continuous infinite-volume specification. Nor does the
coordinatewise expansion by itself verify that arbitrary truncated
scores are the gradient of a single action.

## 8. One common noise for increasing block scales

Let `(L_j,R_j)` be any prescribed sequence of integer block sides
and coarse radii. On a compact positive interval `I`, another use of
Cauchy--Schwarz and (TH12) gives

\[
 \boxed{\quad
 \int_I\sum_j\sqrt{e_{L_j,R_j}(t)}\,dt
 \le\sqrt{C_0|I|}\sum_j\frac{L_j}{\sqrt{R_j+1}}.
 \quad}
 \tag{TH22}
\]

Consequently, if the series on the right is finite, then for almost
every **one fixed** noise variance in `I` the complete sequence of
two-sided score errors is summable in actual-law `L^2`. A simple
sufficient radius schedule is, for any `eta>0`,

\[
 R_j=\left\lceil L_j^2(j+1)^{2+\eta}\right\rceil.
 \tag{TH23}
\]

There is no change of noise between scales in this conclusion. It is
therefore compatible with the exact fixed-noise Gaussian block map and
noise reset in GF. One may intersect the full-measure sets for a
countable collection of prescribed schedules. The theorem does not
assert a simultaneous statement for every member of an uncountable
family of schedules, or a constructive identification of a numerical
good noise value.

The price is visible: the coarse locality radius grows faster than
`L_j^2` in this example. It is not a uniformly local renormalization
map at fixed coarse radius. The geometric block scale `L_j=b^j` is
allowed without further assumptions, but then this sufficient radius
schedule is itself very large.

For the companion complete-action construction, the precise reusable
interface is the following. If its true-law relative Fisher error
`J_{L,n}^{act}(t)` satisfies the pointwise convexity bound

\[
 0\le J_{L,n}^{act}(t)\le F_{L,C_n}(t)/n^3,
 \quad\text{then}\quad
 \int_0^\infty J_{L,n}^{act}(t)\,dt
 \le C_0L^2/n.
 \tag{TH24}
\]

The same dyadic Tonelli argument and common-noise summability apply
directly. No spatial monotonicity of this complete-action error is
needed along a prescribed dyadic sequence. Establishing that such an
error belongs to a normalized complete action is a separate step,
handled in the companion construction.

## 9. A finite-source interface, and its limit

For a smooth finite-cylinder test function `F` with the integrability
needed for Gaussian integration by parts, the actual conditional score
satisfies `E[partial_i F+F s_i^t]=0`. Replacing it by a local marginal
score therefore has the explicit residual

\[
 \left|E_{P_{L,t}}
       [\partial_iF+F s_{i,i+Q_R}^t]\right|
 \le\|F\|_{L^2(P_{L,t})}\sqrt{e_{L,R}(t)}.
 \tag{TH25}
\]

This is first proved for compactly supported smooth cylinder functions;
Gaussian tails extend it to finite real or imaginary linear sources.
For a finite real source `h`, let
`Z(h)=E exp(sum_j h_j Y_j)` and `dP^h=exp(h dot Y)dP/Z(h)`. Then

\[
 \left|h_i+E_{P^h}s_{i,i+Q_R}^t\right|
 \le\frac{Z(2h)^{1/2}}{Z(h)}\sqrt{e_{L,R}(t)}.
 \tag{TH26}
\]

For the unnormalized Fourier test `F=exp(i sum_j h_jY_j)`, the factor
`||F||_2` in (TH25) is exactly one. These statements control local
Schwinger--Dyson residuals **in the actual law**. They do not compare
the generating functional of an approximating Gibbs law with that of
the actual law. Growing support, a summed source derivative, or a
variance-normalized physical spin source requires the associated
likelihood and norm estimates; no uniform source-transport conclusion
is hidden in (TH25)--(TH26).

## 10. Target-noise distinctions and the remaining obstruction

The main proof heats all coordinates in `C union D` at the same
variance. The inside and outside terms in (TH6) are both present, and
the finite-to-infinite passage yields an inequality. This keeps every
quantity at time `t` in the true homogeneous family `P_{L,t}`.

There is an alternative proof that helps check the distinction. Fix
the exterior outputs at variance `a` and heat only the coordinates in
`C` from variance `a` to `t>=a`. Conditional de Bruijn then has exactly
the inside score error as its derivative. The homogeneous exterior at
variance `t` is a Gaussian degradation of that fixed variance-`a`
exterior, so its posterior-mean improvement is smaller by conditional
projection. This also bounds the desired homogeneous inside error
after integration. One must include this degradation comparison:
holding the exterior fixed and then simply renaming its noise as `t`
would change the experiment. The all-coordinate proof avoids that
extra step.

A tempting route to a universal bound at every prescribed positive
noise would differentiate the finite-cube Fisher error once more and
repeat the scalar SI triangle argument. Its derivative involves the
entire matrix Hessian of a multivariate Gaussian mixture. The scalar
estimate does not supply a dimension-independent derivative bound;
even a crude Gaussian fourth-moment bound carries a growing volume
factor. No such estimate is established here. Nor is a monotonicity of
the relative Fisher gap in the common noise established here. The
spatial projection monotonicity used above cannot substitute for such
an estimate at a preassigned noise value.

Likewise, (TH12) is not obtained by asserting that conditional mutual
information decreases whenever the conditioning set grows. That
assertion is false in general. The proof uses only score projections,
the finite heat identity, and an original-model boundary-information
bound.

The proved advance is a two-sided spatial rate at almost every common
fixed noise, with summable actual-law cylinder tails and an explicit
`L^2` interface cost. The remaining RG requirements include a useful
uniform complete-action topology, control of source response under the
approximating laws, and the critical fixed-point/non-Gaussian/
conformal conclusions. Neither reflection positivity of an
approximating action nor a resolution of the original proposition is
claimed.

## Sources and dependencies

1. Own-unit `work/collective-channel-curvature.md` (PC): the exact
   Gaussian output law and conditional score identities. Its posterior
   contains negative within-block quadratic interactions; those terms
   are retained throughout this argument.
2. Own-unit `work/spatial-information-localization.md` (SI), especially
   SI10 and SI24--SI34: the original-model boundary information bound,
   scalar conditional heat identities, and the distinction between
   one-sided and two-sided scores. The new argument above does not
   assume the previously missing two-sided conditional-information
   estimate.
3. Own-unit `work/gaussian-block-renormalization.md` (GF): the exact
   fixed-noise block map with noise reset. The common-noise conclusions
   above supply a compatible choice of its noise parameter; they do
   not change the map or its normalization.
4. Dongning Guo, Shlomo Shamai, and Sergio Verdu, *Mutual Information
   and Minimum Mean-square Error in Gaussian Channels*,
   [arXiv:cs/0412108](https://arxiv.org/abs/cs/0412108), the
   de Bruijn/score discussion and vector Gaussian identities. The
   finite-dimensional identity required here is derived explicitly
   in Section 3.
5. Michael M. Wolf, Frank Verstraete, Matthew B. Hastings, and
   J. Ignacio Cirac, *Area laws in quantum systems: mutual information
   and correlations*, [arXiv:0704.3906](https://arxiv.org/abs/0704.3906),
   Eq. (2), for the classical Markov boundary-information principle.
   The Gaussian channel, common-noise, and infinite-exterior steps
   used here are specified in Sections 2--5.

No numerical example or unchanged proof was retested for this note.
