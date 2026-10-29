# Iterated analytic recoding with inherited Gaussian noise

Date: 2026-10-28 (America/Los_Angeles). Session-5 batch 6, from
`main@cc76a93ecf8eb9eecfefd60f5b6348d2a19e5200`.
The full unit ENTRY and root guide were reread. This is a forward
derivation extending AE and NR; unchanged proofs are used as inputs,
not independently reviewed. The manuscript belongs to this unit's `work/` record.

## 1. What is new

The analytic decoder can be chosen so that its dependence on Gaussian
noise variance t is explicit:

\[
 \log|\mathcal D_{K,\epsilon,d,t}|
 \le C_{c,H}\,t^{-1}
           \log^2\!\frac{eK}{t\epsilon d},\qquad 0<t\le1.
 \tag{RC1}
\]

It still controls both natural-source conditional KL divergences and
the physical source normalizer for every `|h|<=H`. A second property
is essential for iteration: for every real u, including sources
outside the accuracy interval,

\[
 E_{\widehat p}e^{uX}\le e^{d|u|}E_pe^{uX},\qquad
 |E_{\widehat p}X-E_pX|\le d.
 \tag{RC2}
\]

This is a Laplace upper bound, not a claim that all convex observables
decrease. The Gaussian quadrature step has the required sign for
exponentials; the other two pre-rounding contractions below are in
convex order.

These properties close a genuine code-to-code iteration. After the
first encoding, a parent block kernel is computed from the finite
decoder laws attached to its child codes. A new code is assigned to
that kernel, and its joint prior is the exact pushforward of the old
correlated code prior. No later step accesses a fresh original Ising
conditional kernel. On an exceptional parent code, the complete child
tuple is retained, and its cost is paid explicitly.

For the minimum-noise RG schedule, if `N_j` is the number of blocks
at stage j and `t_j` its inherited noise variance, then

\[
 \frac{N_j}{t_j}\le\frac{N_0}{t_0}.
 \tag{RC3}
\]

Thus the inverse-variance cost in RC1 is compensated by the decreasing
number of blocks. At every current level, the expected record entropy
is at most `C(N_0/t_0) log^2(e+R+N_0)`, even through a number of steps
growing logarithmically with R. The complete source errors are
summable with no additional depth factor for the precision schedule
below. This remains a theorem about a correlated retained prior and
its emission kernels, not a locality theorem for that prior.

## 2. A noise-explicit conditional decoder

Fix `c,H>0`, `K>=2`, `0<t<=1`, and `0<epsilon,d<=1/4`. Let p be
any finite-support scalar law with `E_p exp(cX^2)<=K`. As in AE,
write

\[
 m_p(h)=E_pe^{hX},\quad
 u_{p,h,t}(y)=E_pe^{hX}\varphi_t(y-X),\quad
 q_{p,h,t}=u_{p,h,t}/m_p(h),
 \tag{RC4}
\]

where `phi_t` has variance t. The source is applied to X before
adding centered Gaussian noise.

**Conditional decoder theorem.** There is a source-independent finite
family of positive atomic laws, of cardinality bounded by RC1, such
that a decoder `p_hat` can be assigned to every such p with

\[
 \begin{split}
 &|\log(m_{\widehat p}(h)/m_p(h))|\le\epsilon,\\
 &D(q_{p,h,t}\Vert q_{\widehat p,h,t})\le\epsilon,
 \qquad D(q_{\widehat p,h,t}\Vert q_{p,h,t})\le\epsilon,
                &&|h|\le H,\\
 &E_{\widehat p}e^{uX}\le e^{d|u|}E_pe^{uX},
                &&u\in\mathbb R.
 \end{split}
 \tag{RC5}
\]

The decoder has at most `C t^(-1) S` atoms supported in
`[-C sqrt(S),C sqrt(S)]`, where

\[
 S=\log\frac{eK}{t\epsilon d}.
 \tag{RC6}
\]

Moreover `E_(p_hat) exp(cX^2/2)<=e^c K`. Constants in this theorem
depend on c and H, not on the decreasing noise variance.

The proof uses mean-preserving truncation, Gauss quadrature with its
exponential sign, a special weight rounding, and a two-part Gaussian
smoothing argument. The last argument replaces the exponentially
small density lower bound in a direct noise-dependent reading of AE.

## 3. Mean-preserving truncation and signed exponential quadrature

### 3.1. Centered winsorization is a convex-order contraction

Let `v_B(x)=max(-B,min(x,B))`, and put

\[
 a_B=E_pX-E_pv_B(X),\qquad W=v_B(X)+a_B.
 \tag{RC7}
\]

This preserves the mean. For B sufficiently large relative to
`sqrt(log K)`, the exponential-square budget gives

\[
 |a_B|\le E[|X|\mathbf1_{|X|>B}]
       \le C_cK e^{-cB^2/2},
 \qquad |W|\le B+1.
 \tag{RC8}
\]

For every convex function f for which the expectations exist,
`E f(W)<=E f(X)`. Here is a direct proof. The increasing
1-Lipschitz map `T(x)=v_B(x)+a_B` has a fixed point r. For `x<=r`,
`x<=T(x)<=r`; for `x>=r`, `r<=T(x)<=x`. A supporting slope of f
at r therefore gives, on both sides,

`f(T(x))-f(x) <= s_r (T(x)-x)`.

Integration makes the right side zero because the means agree.
The fixed point follows from the opposite signs of `T(x)-x` at
the two infinities. In particular, winsorization does not increase
any real Laplace transform or the exponential-square budget.

For later use, it also approximates the half-noise sourced kernels.
Set `s=t/2`. The unnormalized kernel difference between X and
`v_B(X)` has L1 norm at most
`2 E[e^(H|X|) 1_(|X|>B)]`. The common shift `a_B` changes a
Gaussian mixture in L1 by at most its source mass times
`C |a_B|(H+s^(-1/2)) exp(H|a_B|)`. Consequently the kernel and
normalizer errors, after normalizing, are bounded by

\[
 C_{c,H}t^{-1/2}K^{C_{c,H}}e^{-cB^2/2}.
 \tag{RC9}
\]

The normalizers are bounded below by
`exp(-H sqrt(log(K)/c))`, by Jensen; the same bound applies to W,
which preserves the mean. A harmless change in the exponent
constant in RC9 absorbs this factor. Taking `B^2=A S`, with a fixed
large enough A, makes RC9 as small a fixed exponential in S as
needed below.

### 3.2. Gauss quadrature has the required sign

For the compact law of W, choose an n-node Gauss quadrature matching
moments through degree `2n-1`. If there are already at most n support
points, keep that law exactly. Otherwise real nodes and positive weights
exist in the convex hull of its support.

For completeness, the finite-measure moment construction can be seen
from a symmetric matrix. In `L2(p_W)`, compress multiplication by x
to polynomials of degree below n. Its n-by-n symmetric matrix has
eigenvalues in the convex hull of the support. Weight each eigenvalue
by the squared projection of the constant polynomial onto its
eigenspace. The weights are positive and sum to one. The moments
through `2n-1` agree: powers below n of the compressed operator
applied to the constant polynomial are the corresponding monomials;
self-adjointness supplies products up to degree `2n-2`, and the
remaining degree `2n-1` uses the orthogonal projection of `x^n`.
The usual nondegenerate Jacobi matrix has distinct nodes. The
smaller-support case was already separated.

Let `p_G` be this quadrature. Its sign for an exponential follows
without a moment-series sign assumption. Hermite interpolation at
the n nodes, matching both values and first derivatives, gives a
polynomial `P_(2n-1)` with remainder

\[
 e^{ux}-P_{2n-1}(x)
 =\frac{u^{2n}e^{u\xi_x}}{(2n)!}
                       \prod_{k=1}^n(x-x_k)^2\ge0.
 \tag{RC10}
\]

Integrate against `p_W`, use moment exactness, and then evaluate at
the quadrature nodes. Thus

\[
 m_{p_G}(u)\le m_{p_W}(u)\le m_p(u)
       \quad\text{for every real }u.
 \tag{RC11}
\]

Integrating this inequality against an independent Gaussian source
also gives `E_(p_G) exp(aX^2)<=E_(p_W) exp(aX^2)` for every a for
which the right side is finite. This is enough for the tail budgets.
No decrease for arbitrary convex functions under Gauss quadrature
is claimed. The classical positivity and error formula are recorded
in NIST DLMF §3.5(v), equations 3.5.18--3.5.20; RC10 states the
finite-measure sign argument used here.

## 4. An L1 estimate with explicit noise dependence

We next bound the full sourced Gaussian density, rather than only
its source derivatives. Suppose two compact laws on `[-D,D]` match
moments through degree `m-1`, where m is even. For `s=t/2` let

`f_y(x)=exp(hx) phi_s(y-x)`.

Leibniz and the Gaussian Hermite derivative identity give

\[
 \begin{split}
 \|\partial_x^m f_\cdot(x)\|_{L^1(dy)}
 &\le e^{HD}\sum_{k=0}^m{m\choose k}
                  H^{m-k}s^{-k/2}\sqrt{k!}\\
 &\le e^{HD}\big(H+\sqrt{m/s}\big)^m.
 \end{split}
 \tag{RC12}
\]

Indeed `phi_s^(k)` has L1 norm at most `s^(-k/2) sqrt(k!)`, by
Gaussian orthogonality and Cauchy--Schwarz. Taylor's integral
remainder and cancellation of the matched moments then give

\[
 \|u_{v,h,s}-u_{w,h,s}\|_1
 \le2e^{HD}
       \left(\frac{eDH}{m}+\frac{eD}{\sqrt{s m}}\right)^m.
 \tag{RC13}
\]

The same argument for `exp(hx)` gives a smaller bound for the
normalizers. Dividing by their Jensen lower bounds costs at most
another `exp(HD)` here. Therefore normalized half-noise TV and
log-normalizer errors are at most eta if

\[
 m\ge C_H\left(D^2/t+HD+\log(1/\eta)+1\right).
 \tag{RC14}
\]

Use RC14 with `D=B+1`, `m=2n`, and the Gauss quadrature in Section 3.
Since `B^2=O(S)`, taking `n=ceil(C S/t)` suffices for an error as
small as `exp(-C_1 S)`, with any prescribed fixed C1 after increasing
the constant. This is the origin of the inverse-variance atom count.

## 5. Rounding weights without losing the Laplace bound

The rounded code must retain the all-real inequality RC11. Ordinary
upward weight rounding followed by normalization would not do that.

Write the Gauss rule as `sum_(k=1)^n w_k delta_(x_k)`. Choose an integer
D0 and round each weight down:

\[
 \widetilde w_k=D_0^{-1}\lfloor D_0w_k\rfloor,\quad
 r_k=w_k-\widetilde w_k,\quad
 \rho=\sum_k r_k\le n/D_0.
 \tag{RC15}
\]

If `rho>0`, place all the removed mass at its barycenter
`x_bar=sum_k r_k x_k/rho`. If `rho=0`, use an arbitrary unused node
with zero weight. The new law is

`p_F=sum_k w_tilde_k delta_(x_k)+rho delta_(x_bar)`.

Every weight, including rho, is an integer multiple of `1/D0`.
This operation preserves the mean and decreases every convex
expectation by Jensen. It changes the law in TV by at most rho;
for sourced half-noise densities, the resulting normalized L1
error is at most `C rho exp(2H(B+1))`.

Finally round all n+1 nodes to a fixed grid of mesh delta_x. This
has a coupling with displacement at most delta_x. Choose

\[
 \delta_x=\min\{d,e^{-A_2S}\},\qquad
 D_0=\lceil n e^{A_2S}\rceil,
 \tag{RC16}
\]

with A2 fixed and large. The half-noise sourced L1 and mass errors
are at most
`C exp(2H(B+2))[rho+delta_x(1+t^(-1/2))]`, hence can again be
made at most `exp(-C_1 S)`. The constants are independent of t.

The final law is `p_hat`. The bounded node displacement and RC11
prove the all-real bound in RC5. The mean differs by at most d,
because every preceding operation preserved it. Before node
rounding, the exponential-square budget is at most K. The inequality
`(x+z)^2/2<=x^2+z^2` with `|z|<=1` proves
`E_(p_hat) exp(cX^2/2)<=e^c K`.

There are at most `C(B+2)/delta_x` choices per node and `D0+1`
choices per weight. All rounded weights sum to one. Thus

\[
 \log|\mathcal D|
 \le(n+1)\{\log[C(B+2)/\delta_x]+\log(D_0+1)\}
 \le C_{c,H}t^{-1}S^2.
 \tag{RC17}
\]

In the last estimate `log n<=C S`, since `n=O(S/t)` and S includes
`log(1/t)`. This also gives the claimed support and atom bounds.
Finite deterministic tie choices make the procedure an encoding
map from the input law, fixed before a source is selected.

## 6. Recover both full-noise KL bounds without a KL triangle inequality

The preceding three approximations can be combined by the ordinary
L1 triangle inequality at half the final noise. No triangle inequality
for KL is used.

First, a uniform moment fact: if `E_v exp(aX^2)<=K_*`, then under
any normalized source `|h|<=H`,

\[
 P_{v,h}(|X|>u)
 \le\min\{1,\exp(C_{a,H}\log(eK_*)-a u^2/2)\},
 \qquad E_{v,h}|X|^4\le C_{a,H}\log^2(eK_*).
 \tag{RC18}
\]

The tail bound uses the exponential-square moment in the numerator
and Jensen in the denominator; integrating the minimum with one
gives the fourth moment. The same fourth-moment estimate holds
after adding a Gaussian of variance at most one. It applies to p
and `p_hat`, with `a=c/2` and `K_*=C_cK`.

Let `eta` be the TV distance of their normalized half-noise sourced
laws. A maximal coupling and Cauchy--Schwarz give

\[
 W_2^2(q_{p,h,t/2},q_{\widehat p,h,t/2})
 \le C_{c,H}\log(eK)\sqrt\eta.
 \tag{RC19}
\]

Indeed the coupled variables differ with probability eta, and their
fourth moments are controlled by RC18. Gaussian smoothing of any
coupling gives the elementary inequality

\[
 D(\mu*\gamma_s\Vert\nu*\gamma_s)
 \le\frac{W_2^2(\mu,\nu)}{2s},
 \tag{RC20}
\]

and the same bound in the reverse direction. To prove it, retain a
coupling `(U,V)` and compare Gaussian conditional outputs with means
U and V and the same variance s; their joint KL is
`E|U-V|^2/(2s)`, and projection can only decrease it.

Convolve both laws in RC19 with a further Gaussian of variance t/2.
This produces exactly `q_(p,h,t)` and `q_(p_hat,h,t)`, with the same
natural latent source and centered noise. Equations RC19--RC20 give

\[
 D(q_{p,h,t}\Vert q_{\widehat p,h,t}),\quad
 D(q_{\widehat p,h,t}\Vert q_{p,h,t})
 \le C_{c,H}\frac{\log(eK)}t\sqrt\eta.
 \tag{RC21}
\]

Choose the fixed parameter margins in RC9, RC14, and RC16 so that
their sum is at most
`eta=[epsilon t/(C log(eK))]^2`. This is possible with
`B^2=O(S)`, `n=O(S/t)`, and the logarithmic rounding precision
already used: a sufficiently large fixed exponential in S dominates
this target. The same estimates make the log-normalizer error at
most epsilon. This proves the conditional theorem RC5 and the
explicit bound RC1.

The Wasserstein estimate in RC19 is for already half-noise-smoothed
source laws. It is not a claim that the latent moment quadrature
approximates p in Wasserstein distance.

## 7. The closed code-to-code hierarchy

Fix a grouping factor b, put `r=b^3`, and choose nested block sides
`L_j=b^j L_0`, `0<=j<=J`. The original variance normalization gives

\[
 a_j=s_{L_{j-1}}/s_{L_j},\qquad
 \nu_j=r a_j^2\in[r^{-1},1],\qquad
 t_j=\nu_j t_{j-1},\quad0<t_0\le1.
 \tag{RC22}
\]

The upper and lower bounds on nu are respectively original positive
correlation and Cauchy--Schwarz. Choose the finite initial window to
be a union of full J-level cubes. Then `N_j=N_0 r^(-j)` exactly.

At level zero, encode each actual raw-boundary conditional law
`p_(xi_i)` by the theorem, except that records with conditional
`E exp(cX^2)>K_0` are retained exactly. Let `C_(0,i)` be the
resulting code, `Gamma_0` its actual joint prior, and
`p_(0,c)` its finite latent decoder. The approximate latent variables
are conditionally independent given these codes; their Gaussian
observation noise is independent with variance t0.

Suppose this model has been defined at level j-1. For a parent cube,
let D be its tuple of r child codes. Define the finite latent law

\[
 p^-_{j,D}
 =\mathcal L\!\left(a_j\sum_{k=1}^r U_k\right),
       \qquad U_k\text{ independent with laws }p_{j-1,D_k}.
 \tag{RC23}
\]

This is a sum of latent decoder variables. Observation noise is not
included in p-minus. Exact minimum-noise blocking of the previous
outputs produces precisely this latent law followed by a Gaussian
of variance `t_j=nu_j t_(j-1)`, independently for different parents.
Encoding the already smoothed output as if it were a new latent law
would double-count noise and is not done.

Compute the conditional budget
`k_j(D)=E_(p^-_(j,D)) exp(cX^2)`. If it is at most K_j, apply RC5
at noise t_j and precision `(epsilon_j,d_j)`. Otherwise retain the
entire child tuple D as a tagged bad code and use its exact finite
convolution law RC23. In either case this defines a deterministic
local code map `f_j(D)` and a finite latent decoder `p_(j,f_j(D))`.
Set

\[
 C_j=f_j(\operatorname{group}C_{j-1}),\qquad
 \Gamma_j=(f_j\circ\operatorname{group})_\#\Gamma_{j-1}.
 \tag{RC24}
\]

The level-j model is `Gamma_j` followed by the product of its local
latent decoders and independent noise of variance t_j. This specifies
a complete normalized law. All correlations of the code prior are
retained. On a bad code, its child tuple and the already specified
child decoders suffice to compute the exact parent kernel. Thus the
construction is closed on codes and decoders after initialization;
there is no refresh from the original spin kernels.

For a parent source h, the input normalizer in RC23 is exactly

`m^-_(j,D)(h)=product_(k=1)^r m_(j-1,D_k)(a_j h)`.

This identity is also the correct physical source pullback. It will
control both the source prior and the accumulated error.

## 8. All-real Laplace stability pays the next bad-record threshold

Let `Xhat_j` be the latent level-j approximate field, and `X_j` the
actual original normalized block field on the same block lattice.
Applying RC2 conditionally at each parent, and then retaining the
exact joint code prior, proves for every finite real source vector h

\[
 E e^{h\cdot\widehat X_j}
 \le e^{\beta_j\|h\|_1}E e^{h\cdot X_j},\qquad
 \beta_0=d_0,\qquad
 \beta_j=d_j+r a_j\beta_{j-1}.
 \tag{RC25}
\]

All coefficients in the block map are positive, so
`||A_j^T h||_1=r a_j ||h||_1`. This pays the possible amplification
`r a_j>=1`; it is not silently treated as a contraction. Also
`r a_j<=sqrt(r)` by RC22. If every `d_j<=d_*`, then

\[
 \beta_j\le C_b d_* r^{j/2},\qquad
 \beta_j N_j\le C_b d_*N_0 r^{-j/2}\le C_b d_*N_0.
 \tag{RC26}
\]

The same bound, without the last rounding increment, holds before
the j-th recoding. Original DSS gives the one-site actual bound
`E exp(uX_j)<=exp(u^2/2)`. Thus, when `beta_j<=1`, integrating
RC25 against a Gaussian source gives a uniform constant

\[
 E e^{c\widehat X_j^2}\le C_c,
 \qquad E e^{c(X^-_j)^2}\le C_c,
 \qquad 0<c<1/2.
 \tag{RC27}
\]

For example fix c=1/8 throughout the construction. There is no
successive loss of this exponent. RC27 is an unconditional budget
under the retained zero-source code prior. Conditional Markov then
gives `P(k_j(D)>K_j)<=C/K_j`, exactly what is needed to select the
next good and bad records.

For bounded physical source families, the original DSS Laplace
budget is uniform after the pullback to every level, as in NR28.
The factor in RC25 costs at most `exp(H beta_j N_j)` when coordinate
sources are bounded by H. Hence RC26 also pays the accumulated
node-shift error in those source families. It is not enough merely
to bound a single-site beta when the source involves many sites.

## 9. Source priors, complete errors, and a summable schedule

Let a source at level j be pulled back through all finer block maps.
The exact same source interval can be used at each level because
`a_j<=1`. The normalizer estimate in RC5 gives, pointwise in each
child tuple,

\[
 e^{-\epsilon_j}\le
 \frac{m_{j,f_j(D)}(h)}
      {\prod_{k=1}^r m_{j-1,D_k}(a_jh)}
       \le e^{\epsilon_j}.
 \tag{RC28}
\]

The bad branch satisfies this with equality. Iterate the product
over all parent cubes and all levels, down to the actual original
raw-boundary conditional source masses. With
`Delta_j=sum_(k=0)^j N_k epsilon_k`, one obtains

\[
 \begin{split}
 &e^{-\Delta_j}\le\widehat Z_{j,h}/Z_{j,h}\le e^{\Delta_j},\\
 &\left|\log\frac{d\widehat\nu_{j,h}^{\rm raw}}
                          {d\nu_{j,h}^{\rm raw}}\right|
       \le2\Delta_j.
 \end{split}
 \tag{RC29}
\]

The raw prior in this formula is a mathematical lift used to compare
the source laws; the current record need not store those raw strings.
Its source density is the final decoder normalizer evaluated on the
deterministic current codes. The comparison pays the cumulative
source-dependent reweighting of the correlated prior.

A single recoding has both complete lifted source KL errors at most
`3 N_j epsilon_j`, by the conditional entropy chain rule from AE31.
Its corrected source Hellinger error is at most
`sqrt(6 M_j N_j epsilon_j)`, where M_j bounds the corrected input
source mass. When `Delta_J<=1`, RC29 and the original physical
Laplace budget bound all these M_j by one fixed M.

Exact Gaussian blocking contracts that metric with its inherited
noise parameter, by NR26. The valid Hellinger triangle inequality
therefore gives

\[
 \boxed{\quad
 \mathcal H_{\sqrt{t_j},h}
       (P_j,Q_j)
 \le C_\Theta\sum_{k=0}^j\sqrt{N_k\epsilon_k}.
 \quad}
 \tag{RC30}
\]

Here `P_j` is the actual original Gaussian block law and `Q_j` the
fully iterated code model, in the complete requested window.
At each term the source is pulled back to its actual level. No sum
of KL divergences between different endpoint laws is asserted.
The normalizer estimate RC29 and the normalized natural source
law comparisons follow from this complete metric as in GT.

Take the following concrete schedules, with p>1 fixed:

\[
 W=e+R+N_0,\qquad
 K_j=W^8,\qquad\epsilon_j=W^{-p},\qquad d_j=W^{-3}
       \quad(0\le j\le J).
 \tag{RC31}
\]

For large W these parameters lie in the theorem's ranges. Since
`r^J<=N_0`, RC26 gives `beta_j<=C W^(-5/2)` and
`beta_j N_j<=C W^(-2)`. Also

\[
 \Delta_J\le\frac{N_0W^{-p}}{1-r^{-1}},\qquad
 \sum_{k=0}^J\sqrt{N_k\epsilon_k}
       \le\frac{\sqrt{N_0W^{-p}}}{1-r^{-1/2}}.
 \tag{RC32}
\]

Both errors tend to zero as R tends to infinity. The initial number
of blocks may grow with R, and J may grow logarithmically. In
particular there is no extra J factor in this source-error bound.

## 10. Every bad tuple is paid under the current source law

Let `B_j=log|C_j|` be a worst-case alphabet bound for a single current
record. Let `G_j` be the good-code log alphabet from RC1. At level
zero the raw Ising boundary has at most `6L_0^2` spins, so its log
alphabet is at most `B_raw=6L_0^2 log2`. For j>=1 the bad record is
an entire r-tuple of old codes. Thus

\[
 B_0\le\log2+G_0+B_{\rm raw},\qquad
 B_j\le\log2+G_j+rB_{j-1}.
 \tag{RC33}
\]

These are deliberately worst-case bounds; the bad branch may retain
much more information than a typical good record.

By RC22, `t_j>=t_0 r^(-j)>=t_0/N_0`, while `t_j<=t_0<=1`.
For the schedule RC31,

`S_j=log(eK_j/(t_j epsilon_j d_j))<=C_(p,t0) log W`.

Consequently

\[
 G_j\le C_{c,H,p,t_0}\,t_j^{-1}\log^2 W
       \le C r^j t_0^{-1}\log^2 W.
 \tag{RC34}
\]

Solving RC33 gives

`B_j<=r^j[B_raw+C(j+1)t_0^(-1)log^2 W]`.

Assume `L_j<=R` for the levels used in the physical window. Then
`B_raw<=C R^2`, `r^j<=N_0<=W`, and `j<=C log W`. For fixed t0,

\[
 B_j\le C W^3.
 \tag{RC35}
\]

Now apply RC27 to the bad-event test. Its zero-source probability is
at most `C/K_j`. Under the actual original physical source,
Cauchy--Schwarz and the original DSS Laplace budget improve this
to the required source bound `C/sqrt(K_j)`. The event is measurable
in the codes, hence in the original raw records, even though its
test function k_j was computed from approximate decoder laws.
The raw source density comparison RC29 gives the same bound, up
to `exp(2Delta_j)`, under the current approximate natural source.
It also covers a current record viewed under a later source lift
when the remaining total error is bounded.

The entropy of a current record is therefore bounded by

\[
 H_h(C_{j,i})\le\log2+G_j
       +\frac{C}{\sqrt{K_j}}
          \begin{cases}B_{\rm raw},&j=0,\\rB_{j-1},&j\ge1.
          \end{cases}
 \tag{RC36}
\]

With `K_j=W^8`, RC35 makes the last term at most `C/W`.
Multiplying by `N_j<=W` pays the complete exceptional-record
contribution, without deleting it or assuming it contains only a
bounded number of old bits.

Finally minimum-noise blocking gives the exact formula

\[
 \begin{split}
 t_j&=t_0 r^j\frac{V(L_0)}{V(L_j)},\\
 \frac{N_j}{t_j}
 &=\frac{N_0}{t_0}
       \frac{V(L_j)}{r^{2j}V(L_0)}
 \le\frac{N_0}{t_0}.
 \end{split}
 \tag{RC37}
\]

The inequality is just Cauchy--Schwarz for the sum of `r^j` original
block magnetizations, each of variance `V(L_0)`. Entropy
subadditivity, RC34, and RC36 prove the main current-record budget

\[
 \boxed{\quad
 H_h(C_{j,I_j})
 \le C_\Theta\frac{N_0}{t_0}\log^2 W+C_\Theta,
       \qquad 0\le j\le J.
 \quad}
 \tag{RC38}
\]

This counts the current-level records. The next decoder is computed
from them, so an independently stored history is unnecessary;
exceptional records already contain whatever child tuples they
need. The bound is not a claim about computation time, temporary
working memory, an efficient sampler for Gamma_j, or a local weak
interaction for its prior.

There is also a basic data-processing observation that prevents
overinterpreting this entropy bound. The current records are
deterministic functions of the initial ones. Under any one fixed
raw-source law, their joint entropy is therefore already bounded
by that of the initial records. RC29 controls the change to the
current decoded source law. The content of RC34--RC38 is the
explicit uniform good-decoder alphabet and atom budget at the
decreasing noise, together with the source-dependent cost of every
retained bad tuple. It is not a new entropy contraction of the
unknown correlated prior. In particular, merely retaining every
old tuple would satisfy data processing but would not supply the
new finite-decoder replacement and source-error theorem.

## 11. A true growing-depth physical window

Take the same actual-variance normalization as NR, fix t0 in `(0,1]`,
and choose, for all sufficiently large integer R,

`L_0=floor(R^(2/3)/log R)`, `A_R=log R`.

Let `L_J=b^J L_0` be the largest such scale below `R/log R`.
Choose the initial fine window as a union of complete J-level cubes
covering the physical cutoff of radius A_R, with one final-block
buffer. Then

\[
 J=\tfrac13\log_b R+O(1),\qquad
 N_0=O(R\log^6 R),\qquad W=O(R\log^6 R).
 \tag{RC39}
\]

At every one of these levels, recode from the preceding finite codes
using RC31, for example p=3. The total corrected source Hellinger
error tends to zero at most as `C sqrt(N_0 W^(-3))`; the physical
normalizer log-error is at most `C N_0 W^(-3)`. The current record
entropy at every level, including the final one, is

\[
 H_h(C_{j,I_j})=O(R\log^8 R).
 \tag{RC40}
\]

Minimum-noise RG conserves the macroscopic observation-noise
coefficient `kappa`, by NR29--NR31. The original variance bounds
give `sqrt(kappa_0)=O(1/log R)`, and `L_J/R=O(1/log R)`.
The all-real Laplace envelope RC25, with its paid physical-source
L1 term, supplies uniform moments of every fixed normalized probe
under every current source family. The NR Hermite-space and source
comparison therefore applies to the fully recoded law, not just
to the original one-pass decoder. Its final full-field and fixed
nonlinear-response error is

\[
 O\!\left(\sqrt{N_0W^{-p}}+L_J/R+\sqrt{\kappa_0}
                         +A_R^{-q}\right)
       =O(1/\log R),\qquad q\ge1.
 \tag{RC41}
\]

For moments, the uniform exponential budgets are used before
applying the Hellinger weighted-Cauchy estimate; no unbounded
moment is inferred from TV alone. For whole-space tightness, retain
NR's two Hermite exponents and compact embedding.

No divisibility of R by L0 is needed. Blocking uses integer physical
cubes; rounding the final scale to a power of b changes bounded
constants. These are comparisons along the entire integer-R
sequence with normalization `sqrt(V(R))`. They do not prove the
original pure-power normalization or uniqueness of its continuum
limit.

The same argument permits slower initial separation and slower
cutoffs from NR22. If `N_0=O(R h_R)` and the initial/final meshes
and conserved noise meet NR's bridge, RC38 is
`O(R h_R log^2 R)` at every current level. All parameters in RC31
remain polynomial in W, so the repeated recoding itself does not
force another power of R. This is an upper bound for deterministic
kernel records, not an optimality claim and not an encoding of
already-sampled magnetizations.

## 12. Noise-uniform code size is impossible for the full kernel class

The inverse-variance upper bound is not asserted to be sharp. There
is nevertheless a simple unavoidable noise dependence even at zero
source and fixed approximation error for the full input class.

For small t, place `2m` points in `[-1,1]` at spacing `D sqrt(t)`,
with D a sufficiently large fixed constant and
`m>=c_D t^(-1/2)`. Pair consecutive points. For each sign string
`theta in {+1,-1}^m`, put weights
`(1+a theta_k)/(2m)` and `(1-a theta_k)/(2m)` on pair k, where
`0<a<1` is fixed. All these laws have `E exp(cX^2)<=exp(c)`.

A greedy Hamming packing gives `exp(c m)` strings with pairwise
distance at least `m/4`: each removed Hamming ball has at most
`exp(m H_bin(1/4))` elements, strictly fewer than `2^m` on the
exponential scale. Corresponding latent laws are separated in TV
by at least `a/4`.

After Gaussian noise, classify the observation by its nearest grid
point. The classification error is at most `2 Phi(-D/2)` uniformly
in the input point. Taking D so that this is at most `a/32`, the
observed laws remain separated in TV by at least `a/8`, by the
triangle inequality and data processing. One decoder cannot be
within forward KL epsilon of two such laws if epsilon is a
sufficiently small fixed constant, by Pinsker and the TV triangle
inequality. Hence a uniform finite decoder family must obey

\[
 \log|\mathcal D_{t,\epsilon}|\ge c\,t^{-1/2}
 \tag{RC42}
\]

for that fixed accuracy and small t. This is a lower bound for the
general conditional-kernel class, not for the actual Ising family,
its expected record entropy, or the original scaling-limit problem.
It shows why the fixed-t constant in AE cannot simply be declared
uniform as the inherited noise tends to zero. A gap remains between
this power and the constructive `t^(-1)` upper bound RC1.

## 13. What is and is not iterated

The hierarchy actually replaces each current conditional latent
emission law by a new finite decoder and pushes forward its current
correlated code prior. It preserves the inherited Gaussian channel,
and the error is controlled for whole natural source experiments.
The all-real Laplace inequality prevents a deterioration of the
unconditional tail budget, while explicit bad-tuple bookkeeping
pays for exceptional records under the changing physical source
law. The number of recodings may grow with physical scale.

The remaining interaction is `-log Gamma_j`, the exact pushforward
of the preceding code prior. No contraction, locality, or uniformly
regular complete action for it has been proved. Noise can vanish,
and noise-dependent score constants can grow. No fixed point,
non-Gaussianity theorem, conformal covariance, thermal extension,
or pure-power full-limit conclusion follows from this recoding
theorem alone.

## Sources and dependencies

* [analytic-emission-compression.md](analytic-emission-compression.md),
  AE-A and AE29--AE32: fixed-noise conditional source experiment,
  exact bad branch, correlated source-prior composition, and
  source-Hellinger bookkeeping. RC1--RC21 give a new decoder and
  noise-explicit proof, rather than hiding t inside those constants.
* [noise-adapted-source-renormalization.md](noise-adapted-source-renormalization.md),
  NR23--NR32: inherited Gaussian noise, complete physical source
  pullback, the conserved macroscopic noise coefficient, and the
  actual-variance field bridge and full-space cutoff interface.
* [gaussian-source-transport.md](gaussian-source-transport.md):
  corrected unnormalized source metric and its contraction.
* [gaussian-field-equivalence.md](gaussian-field-equivalence.md):
  original DSS signed-source envelope and Hermite-space control.
* NIST Digital Library of Mathematical Functions,
  [§3.5(v), equations 3.5.18--3.5.20](https://dlmf.nist.gov/3.5#v):
  positive Gauss quadrature weights, degree `2n-1` exactness, and
  the `2n`-derivative remainder. The primary reference was opened
  and read. Section 3 gives the finite-measure construction and
  exponential-sign argument at the exact scope used here.

The mean-preserving finite-code modification, the half-noise KL
argument, closed code-to-code hierarchy, cumulative source control,
current-level entropy compensation, and elementary noise-dependent
packing bound are derived in this note. No numerical example or
independent proof-review round is used.
