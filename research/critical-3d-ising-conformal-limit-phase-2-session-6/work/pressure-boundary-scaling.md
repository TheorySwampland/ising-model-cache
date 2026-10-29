# Boundary cost, finite-field pressure windows, and normalization exponents

Date: 2026-10-28, America/Los_Angeles. Continuation in direction 6.
The unit `ENTRY.md` was reread in full. New session-4 inputs were read
at commit `56d8b6748f6528c962bb6f63b45124b61c485f04`; other units are
read-only. The main interface remains the actual magnetic pressure.

**Status.** This note proves an unconditional finite-field comparison and
an unconditional finite-prefix estimate in terms of the actual boundary
cost. Bounds on that boundary cost are still hypotheses. Neither an
actual critical exponent nor a fixed pure-power amplitude is proved.

## 1. Outcomes

Let `P` be the original critical pressure increment, `b(a)=P^{-1}(a^3)`,
and `psi(x)=exp(-|x|^2/2)`. Define the actual Gaussian variance normalizer

\[
 \mathfrak b(a)=
 \left[\operatorname{Var}_{\mu}
       \left(\sum_x\sigma_x\psi(ax)\right)\right]^{-1/2}.
 \tag{BS1}
\]

It is a comparison normalizer, not a replacement for the one in the
research problem. Let

\[
 v(a)=\operatorname{Var}_{\mu}
       \left(b(a)\sum_x\sigma_x\psi(ax)\right).
 \tag{BS2}
\]

The identity `b(a)/mathfrak b(a)=sqrt(v(a))` is exact.

For every integer `L>=6`, `r=floor(L/3)`, and every `t>=0`, the new
finite-field comparison is

\[
 \boxed{
 \frac1{A_0}\log(1+t^2/2)
 \leq L^3P(t\mathfrak b(1/L))
 \leq e^6u_r t+\frac{e^{12}}{16}t^2,
 \qquad A_0=(1+\sqrt{2\pi})^3.
 }
 \tag{BS3}
\]

Here `u_r` is precisely the ordinary plus-box mean divided by the
infinite free-state block standard deviation used in session 4. In
addition, if `h=t mathfrak b(1/L)`,

\[
 \boxed{L^3hM(h)\leq e^6u_r t+\frac{e^{12}}8t^2.}
 \tag{BS4}
\]

The magnetization estimate is derived directly from finite-box GHS,
not by differentiating the pressure inequality.

A consequence at the exact pressure scale is

\[
 \boxed{
 \frac{e^{-12}}{(1+u_{\lfloor L/3\rfloor})^2}
 \leq v(1/L)\leq C_\psi,
 \qquad C_\psi=2(e-1)A_0^2.
 }
 \tag{BS5}
\]

Combining (BS5) with the actual relative phase modulus from the first
batch converts an averaged boundary budget into a uniform finite-prefix
bound. On the prescribed spatial dyadic grid, write

\[
 c_j=\log(1+u_{r_j}),\qquad
 z_j=\log\frac{C_\psi}{v(a_j)}\geq0.
 \tag{BS6}
\]

For an explicit fixed `K`, given in Section 4,

\[
 \boxed{
 \left(\max_{0\leq j\leq N}z_j\right)^2
 \leq z_0^2+Kz_0+2K(12+\log C_\psi)N
                  +4K\sum_{j=1}^N c_j.
 }
 \tag{BS7}
\]

Thus a uniformly bounded prefix average of the boundary cost gives
normalization agreement up to `exp(O(sqrt(log(1/a))))`. More generally,
the weaker condition `sum_{j<=N}c_j=o(N^2)` already identifies the
logarithmic scaling exponent of either normalizer with that of the
other, whenever one exists. The new session-4 **liminf** averaged
hypothesis alone gives the same agreement on terminal fractions of
selected long scale blocks; it does not supply an all-scale bound.

## 2. Exact model and adopted finite-volume inputs

Throughout, `mu` is the critical nearest-neighbor infinite-volume free
state specified in the problem. Use

\[
 B_R=[-R,R]^3\cap\mathbb Z^3,\qquad
 S_R=\sum_{x\in B_R}\sigma_x,\qquad
 V_R=\operatorname{Var}_{\mu}(S_R),\qquad
 \chi_R=\sum_{x\in B_R}G(x),
 \tag{BS8}
\]

where `G(x)=mu(sigma_0 sigma_x)>=0`. Let `nu_R` be the ordinary plus
law in `B_(2R)` and

\[
 u_R=\frac{\nu_R(S_R)}{\sqrt{V_R}}.
 \tag{BS9}
\]

There is no additional pinned inner shell. The denominator in (BS9)
is never changed to a plus-state variance.

Two actual-model inputs are used.

First, the source-pressure comparison of [source-growth, SG1][growth]
is

\[
 \log\mathbb E_{\mu}e^{\sum_x h_x\sigma_x}
 \leq\sum_xP(|h_x|).
 \tag{BS10}
\]

Its Schwartz-source extension, convexity of `P`, and spin-flip symmetry
are also used.

Second, let `m_L^+(h)` be the center magnetization in the plus box
`B_L` with homogeneous interior field `h>=0`. GHS and zero-field
volume comparison give

\[
 M(h)\leq m_L^+(h),\qquad
 0\leq\frac{d}{dh}m_L^+(h)\leq\chi_L.
 \tag{BS11}
\]

The covariance sum in the derivative is bounded by the zero-field free
covariance sum in that box, and then by `chi_L`. This is exactly the
finite-field comparison in [source-growth, SG27][growth]. Consequently

\[
 M(h)\leq m_L^+(0)+h\chi_L,
 \qquad
 P(h)\leq h m_L^+(0)+\tfrac12h^2\chi_L.
 \tag{BS12}
\]

The first estimate is integrated from the finite-box derivative bound;
the second is integrated from the first using `P(0)=0`.

Session 4's [pressure-scale, PS5][scale] supplies the explicit
same-radius conversion, for `L>=6` and `r=floor(L/3)`,

\[
 m_L^+(0)\leq2\sqrt2\,u_r
                      \sqrt{\frac{\chi_L}{L^3}}.
 \tag{BS13}
\]

Its proof uses `r>=L/4`, `2r<=L`, plus-domain comparison, and
`V_r<=|B_r|chi_(2r)`. No unproved upper bound for `u_r` is imported.

## 3. Proof of the all-field window

### 3.1 Gaussian domination of the local susceptibility

Write

\[
 Y_L=\sum_x\sigma_x\psi(x/L),\qquad
 W_L=\operatorname{Var}_{\mu}(Y_L),\qquad
 \mathfrak b_L=W_L^{-1/2}.
 \tag{BS14}
\]

The sums converge absolutely at each fixed `L`. Their variances are
strictly positive, since `G>=0` and the diagonal contribution is positive.
On `B_(2L)`, `psi(x/L)>=e^{-6}`. Correlation positivity therefore gives

\[
 W_L\geq e^{-12}\operatorname{Var}_{\mu}(S_{2L})
      \geq e^{-12}|B_L|\chi_L
      \geq8e^{-12}L^3\chi_L.
 \tag{BS15}
\]

The middle step keeps pairs with `x in B_L` and `y-x in B_L` in the
variance of `S_(2L)`. In particular, for `h=t mathfrak b_L`,

\[
 Q_L(h):=L^3h^2\chi_L\leq\frac{e^{12}}8t^2.
 \tag{BS16}
\]

Substitute (BS13) into (BS12), multiply by `L^3`, and then use (BS16).
For the pressure this gives

\[
 L^3P(h)\leq2\sqrt2 u_r\sqrt{Q_L(h)}+\tfrac12Q_L(h)
           \leq e^6u_rt+\frac{e^{12}}{16}t^2.
 \tag{BS17}
\]

For magnetization, multiply the first inequality of (BS12) by `L^3h`
before making the same substitution. The result is (BS4), with
quadratic coefficient `e^{12}/8` and the same linear coefficient.
No derivative of an upper bound has been taken.

### 3.2 The lower pressure bound at the same normalization

The variable `X_L=mathfrak b_L Y_L` is symmetric and has variance one.
Thus, for every `t>=0`,

\[
 \log\mathbb E e^{tX_L}
 =\log\mathbb E\cosh(tX_L)
 \geq\log(1+t^2/2).
 \tag{BS18}
\]

Since `0<=psi<=1`, convexity gives
`P(h psi)<=psi P(h)` for every `h>=0`. Hence (BS10) gives the upper
bound on the *same* logarithmic Laplace transform

\[
 \log\mathbb E e^{tX_L}
 \leq P(t\mathfrak b_L)\sum_x\psi(x/L).
 \tag{BS19}
\]

For `0<a<=1`, the elementary decreasing-function integral comparison
in each coordinate yields

\[
 A(a):=a^3\sum_x\psi(ax)
 \leq(a+\sqrt{2\pi})^3\leq A_0.
 \tag{BS20}
\]

Combining (BS18)--(BS20) proves the lower bound in (BS3).
All fields `t>=0` are covered; no small-source Taylor expansion or
thermodynamic/mesh limit exchange is used.

### 3.3 The pressure-normalized Gaussian variance

Set `h=b(1/L)` and `t=h/mathfrak b_L=sqrt(v(1/L))` in (BS17).
Now `L^3P(h)=1`. With `y=e^6t/4`, the inequality is

\[
 1\leq4u_r y+y^2.
 \tag{BS21}
\]

Therefore

\[
 y\geq\sqrt{4u_r^2+1}-2u_r
     =\frac1{\sqrt{4u_r^2+1}+2u_r}
     \geq\frac1{4(1+u_r)}.
 \tag{BS22}
\]

This proves the lower bound in (BS5).

For the upper bound at every real mesh `0<a<=1`, apply (BS10) to
`X_a=b(a)sum_x sigma_x psi(ax)` with source multiplier
`s=1/A_0<=1`. Convexity and `P(b(a))=a^3` give

\[
 \log\mathbb E e^{sX_a}
 \leq s a^3\sum_x\psi(ax)\leq1.
 \tag{BS23}
\]

Symmetry and `cosh z>=1+z^2/2` then yield
`1+s^2v(a)/2<=e`, proving
`v(a)<=2(e-1)A_0^2=C_psi`. This completes (BS5).

## 4. A finite-prefix boundary budget controls all intermediate scales

Take exactly the spatial grid from session 4:

\[
 j_0\geq3,\quad
 a_j=2^{-(j+j_0)},\quad L_j=2^{j+j_0},\quad
 r_j=\lfloor L_j/3\rfloor,\qquad j\geq0.
 \tag{BS24}
\]

Definitions (BS6) and (BS5) give, without any averaged hypothesis,

\[
 0\leq z_j\leq C_0+2c_j,
 \qquad C_0=12+\log C_\psi.
 \tag{BS25}
\]

The actual Gaussian phase estimate [GP20][gaussian] gives

\[
 |z_{j+1}-z_j|\leq K,
 \qquad K=[3+B(a_0)]\log2,
 \tag{BS26}
\]

where `B` is the explicit increasing theta-error bound in GP17--GP19.
This is a fixed finite constant; `B(a_0)` is already exponentially
small for the indicated starting mesh. The following proof needs only
the displayed Lipschitz bound, so a larger verified constant would do.

**Nonnegative Lipschitz-sequence lemma.** If `z_0,...,z_N>=0` and
`|z_(j+1)-z_j|<=K`, then

\[
 \left(\max_{0\leq j\leq N}z_j\right)^2
 \leq z_0^2+Kz_0+2K\sum_{j=1}^Nz_j.
 \tag{BS27}
\]

**Proof.** Let `z(s)` be the piecewise linear interpolation and let
`H` be its maximum, attained at `s_*`. It is nonnegative and
`K`-Lipschitz. If `H>z_0`, then `s_*>=(H-z_0)/K` and

\[
 \int_0^Nz(s)\,ds
 \geq\int_0^{(H-z_0)/K}(H-Ku)\,du
 =\frac{H^2-z_0^2}{2K}.
 \tag{BS28}
\]

The same lower bound is harmless if `H=z_0`. On the other hand,

\[
 \int_0^Nz(s)\,ds
 =\sum_{j=1}^Nz_j+\frac{z_0-z_N}{2}
 \leq\sum_{j=1}^Nz_j+\frac{z_0}{2}.
 \tag{BS29}
\]

Combining them proves (BS27). Applying (BS25) proves (BS7).

For a genuine real mesh write `a=a_0 2^{-s}`. The same actual phase
estimate implies

\[
 \sup_{0\leq s\leq N}
 \log\frac{C_\psi}{v(a_0 2^{-s})}
 \leq K+
 \sqrt{z_0^2+Kz_0+2KC_0N+4K\sum_{j=1}^Nc_j}.
 \tag{BS30}
\]

Thus the finite-prefix result controls intermediate real meshes, rather
than only a collection of discrete labels. Its inputs are the actual
boundary costs on the prescribed radii, and its constants are explicit.

## 5. What different averaged hypotheses actually imply

Every premise in this section is an additional, currently unpaid
original-model boundary estimate.

### 5.1 Subquadratic cumulative cost identifies logarithmic exponents

Suppose

\[
 \sum_{j=1}^N\log(1+u_{r_j})=o(N^2).
 \tag{BS31}
\]

Then (BS30) gives `log(C_psi/v(a))=o(log(1/a))`. Since
`log(b(a)/mathfrak b(a))=log(v(a))/2`, it follows that

\[
 \boxed{
 \frac{\log b(a)-\log\mathfrak b(a)}{\log a}
 \longrightarrow0.
 }
 \tag{BS32}
\]

In particular, if either logarithmic exponent
`lim log b(a)/log a` or `lim log mathfrak b(a)/log a` exists, the other
exists and is equal. This does not assert regular variation of either
function. It also permits `v(a)` to tend to zero subpolynomially.

Condition (BS31) permits exceptionally bad individual boundary radii.
It is weaker than a uniformly bounded prefix average, but it concerns
**all** large prefixes. A liminf condition on a subsequence of prefixes
must not be substituted for it.

### 5.2 Uniformly bounded prefix averages give an explicit subpower error

If, for some finite `C`,

\[
 \sum_{j=1}^N c_j\leq CN\qquad(N\geq1),
 \tag{BS33}
\]

then (BS30) implies

\[
 \sqrt{C_\psi}\,
 \exp\{-C_1\sqrt{1+\log(1/a)}\}
 \leq\frac{b(a)}{\mathfrak b(a)}
 \leq\sqrt{C_\psi}
 \tag{BS34}
\]

for all sufficiently small real `a`, with `C_1` depending only on the
displayed initial and budget constants. Constants were deliberately
absorbed in the lower bound; (BS30) gives their exact finite-scale form.
An eventual prefix bound has the same conclusion after absorbing the
finite initial cost.

This is agreement of the normalizers at logarithmic-exponent precision.
It is weaker than a constant ratio or a nonzero variance limit.

### 5.3 The session-4 liminf average gives selected long scale blocks

Assume only the actual session-4 target

\[
 \liminf_{N\to\infty}\frac1N\sum_{j=1}^N c_j<\infty.
 \tag{BS35}
\]

There are `N_k -> infinity` and one finite `C` for which (BS33) holds
at those `N_k`. Equation (BS30) then bounds the logarithmic variance
deficit by `O(sqrt(N_k))` throughout `0<=s<=N_k`. For every fixed
`epsilon in (0,1)`,

\[
 \boxed{
 \sup_{\epsilon N_k\leq s\leq N_k}
 \left|
 \frac{\log b(a_0 2^{-s})-
       \log\mathfrak b(a_0 2^{-s})}
      {\log(a_0 2^{-s})}
 \right|
 =O_\epsilon(N_k^{-1/2}).
 }
 \tag{BS36}
\]

The intervals are long logarithmic scale blocks, not only isolated good
indices. If both full logarithmic exponents happen to exist, (BS36)
forces them to agree. If only one exists, it gives matching accumulation
values for the other on these blocks, not full convergence of the other.

Session 4 separately proves that the same premise (BS35), combined with
its record matching, yields a selected nonzero non-Gaussian pressure
tangent with all mixed moments. That conclusion is credited to
[pressure-scale, PS-B and PS23--PS30][scale]; it is not proved anew by
(BS36). The new conclusion here is control of the normalization mismatch
through every scale in each selected terminal block.

### 5.4 A quantitative contrapositive

The finite inequality can also be read as a lower bound on the boundary
budget. If `z_n>=H` at some `n<=N`, then

\[
 \sum_{j=1}^N c_j
 \geq\frac{H^2-z_0^2-Kz_0-2KC_0N}{4K}.
 \tag{BS37}
\]

A pressure-normalized variance deficit of order `N` at even one scale
within a prefix therefore forces a cumulative logarithmic boundary cost
of order `N^2`, up to the displayed lower-order terms. This is a
necessary actual-model boundary signature of a polynomial normalization
mismatch. It does not prove that such a signature is absent.

## 6. Why this does not yet give Cauchy convergence or fixed amplitude

The new inequalities do not compare the boundary costs at adjacent
scales with a contracting or summable error. Neither (BS31) nor (BS33)
supplies the signed amplitude series from [pressure-phase-control,
PC30][phase]. They control the size of a possible mismatch, not its
accumulated signed drift.

Even bounded averages and a uniform Lipschitz bound for a nonnegative
scalar `z_j` permit sparse excursions of height of order `sqrt(j)`.
For example, widely separated triangular spikes centered at `4^k`,
with heights proportional to `2^k` and fixed slopes, have bounded
prefix averages and unbounded heights. Their exponential variances
remain positive between spikes and approach zero at the spike centers.
This demonstrates the limitation of the scalar budget used above; it
is not a constructed Ising covariance or pressure counterexample.

Bounded oscillatory `z_j` also obey the same budget, so neither a
unique Gaussian-smear variance nor a fixed ratio of normalizers follows
from it alone. An additional cross-scale mechanism must rule out these
possibilities in the actual model.

The distinction between the three inputs matters:

* A finite **liminf** average, the current session-4 target, pays its
  selected noncollapse theorem and our selected-block comparison.
* A **uniform** prefix bound pays the all-scale subpower comparison
  (BS34), but does not give a constant amplitude.
* The weaker all-prefix asymptotic (BS31) pays equality of logarithmic
  exponents, while allowing subpolynomial collapse.

None of these boundary premises is established by the concentration
of wired mass around its mean. The new [wired-mass, WM14--WM16][wired]
formulas can express each boundary-cost sum using the actual sparse
detection cost or the FK log-mass expectation, up to a constant per
summand. Such additive `O(N)` changes preserve all three qualitative
premises above. They retain the original FK law and free-state variance,
but still do not bound the mean cost.

## 7. Source and continuation ledger

* [Unit problem](../input/problem.md) and [entry](../ENTRY.md): exact
  model, goal, and exploration scope.
* [Session-4 pressure-scale.md][scale], read at
  `56d8b6748f6528c962bb6f63b45124b61c485f04`: PS5 for the explicit
  `2 sqrt(2)` boundary conversion, PS17 for the prescribed spatial
  grid, PS23--PS30 for the unpaid averaged boundary target and its
  already established conditional noncollapse consequence.
* [Session-4 wired-mass.md][wired], same snapshot: WM14--WM16 for
  equivalent actual FK cost formulations. Its concentration theorem
  is not misread as a bound for the centered law's mean.
* [Session-2 source-growth.md][growth], same snapshot: SG1 for the
  arbitrary-source inequality and SG27--SG28 for the finite-box
  magnetization/pressure comparisons. These inputs are used with their
  original free-state and plus-box conventions.
* [Gaussian variance phase, GP20][gaussian]: already established actual
  relative phase modulus; unchanged work was not independently rechecked.
* BS3--BS7, the Lipschitz prefix lemma, and BS31--BS37 are the deductions
  of this note. No external exponent estimate, frozen continuum symmetry
  input, numerical fit, or independent-annulus assumption is used.

[scale]: ../../critical-3d-ising-conformal-limit-phase-2-session-4/work/pressure-scale.md
[wired]: ../../critical-3d-ising-conformal-limit-phase-2-session-4/work/wired-mass.md
[growth]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md
[gaussian]: gaussian-variance-phase.md
[phase]: pressure-phase-control.md
