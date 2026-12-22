# Connected Lee–Yang sign obstructions and a positive-gap certificate

Date: 2026-10-28 (America/Los_Angeles). Seventh exploration batch.
Read baseline: `TheorySwampland/ising-model-cache@32083393201365103a4f30769edec0cf21c25e83`.
The complete unit entry and root guide were read. Other units are
read-only. These are author derivations and explicit applications of
credited physical inputs; no independent review is claimed.

## 1. Outcome

The degree-24 negative-characteristic-function gate in
[lee-yang-source-gates.md](lee-yang-source-gates.md), LY24, is valid
but need not detect even a large Binder deficit. The issue persists
on **connected ferromagnetic graphs with simple source zeros**:

* A homogeneous path, with four marked source spins and an increasingly
  long path between its two marked pairs, has Binder uniformly greater
  than `1/2`, while the deepest negative characteristic value tends to zero.
* For every fixed even cosine Taylor order, sufficiently long paths
  make its upper polynomial strictly positive at **every frequency**.
  This is stronger than failing at the one prescribed LY24 frequency.
* A new exact 23-vertex example has `B>2/3`. Its degree-24 upper
  polynomial has no nonnegative zero, certified by Sturm arithmetic.
  A different, degree-8 affine objective certifies `B>1/2` for the
  same example, with a strict rational margin.

The replacement uses a positive gap below the Gaussian characteristic
value, before any Lee–Yang zero. If `U` is a certified physical upper
bound for `V=E X^2`, then

\[
 \boxed{
 1-\frac{E X^2}{2U}+\frac{E X^4}{24U^2}
 -\frac{E X^6}{720U^3}+\frac{E X^8}{40320U^4}
 \le\frac{59}{100}
 \quad\Longrightarrow\quad B>\frac12 .}
 \tag{LS1}
\]

This is a **one-copy, degree-8 linear moment objective** for fixed
rational `U`. A family of such positive-gap gates is complete for
any strict Binder separation after a sufficiently accurate variance
upper bound is paid; Section 5 states the quantifiers.

The path examples are comparisons, not the infinite critical cubic
state or a diffuse cubic source. No new growing-cube LP, repeated
scale step, or stronger original-model Binder bound is asserted.

## 2. A connected path with a collapsing negative sign margin

Take a zero-field ferromagnetic path. Mark four vertices in order,
`a,b,c,d`, so `ab` and `cd` are single edges and the path from `b`
to `c` has `L` edges. All edge transmissions equal `t in (0,1)`.
There are `L+3` vertices. The source is

\[
 X=\sigma_a+\sigma_b+\sigma_c+\sigma_d.
 \tag{LS2}
\]

The independent edge-increment description of the free Ising path
gives an exact four-spin chain marginal, with transmissions

\[
 r=t,\qquad \tau=t^L,\qquad r=t.
 \tag{LS3}
\]

This reduction sums over actual intermediate spins. It does not
replace a conditional boundary law or introduce a new source there.
The following algebra is also valid for any `0<r<1`, `0<tau<=1`.
Put `A=1+r`. Expanding the four source factors and using the path
correlations gives

\[
 \begin{split}
 \phi(h)=E\cos(hX)
 &=\bigl(\cos^2h-r\sin^2h\bigr)^2
       -\tau A^2\sin^2h\cos^2h\\
 &=1-(2A+\tau A^2)q+A^2(1+\tau)q^2,
 \qquad q=\sin^2h .
 \end{split}
 \tag{LS4}
\]

For example, the sum of the six pair correlations is
`2r+tau(1+r)^2`, and the four-spin moment is `r^2`; substituting
these into the spin-factor expansion proves LS4.

The two roots in `q` are

\[
 q_\pm=
 \frac{2+\tau A\ \pm\sqrt{4r\tau+A^2\tau^2}}
      {2A(1+\tau)}.
 \tag{LS5}
\]

They are distinct and belong to `(0,1)`: the upward quadratic is
positive at both endpoints, its vertex lies in `(0,1)`, and its
minimum is strictly negative. Consequently all its real `h` zeros
are simple. Nevertheless its exact minimum over all real frequencies is

\[
 \boxed{
 \min_h\phi(h)=-\frac{4r\tau+A^2\tau^2}{4(1+\tau)}.}
 \tag{LS6}
\]

Thus the negative depth is `O(t^L)`, and the interval between the
two roots in `q` has width `O(t^(L/2))`. Connectedness and simplicity
do not supply a uniform negative value or a uniform zero gap.

The probabilities of the absolute source values are

\[
 p_2=P(|X|=2)=\frac{1-r^2}{2},\qquad
 p_4=P(|X|=4)=\frac{A^2(1+\tau)}8,
 \qquad p_0=1-p_2-p_4.
 \tag{LS7}
\]

They are all nonnegative in the stated parameter range. In particular,

\[
 \begin{split}
 V&=4A+2A^2\tau,\\
 D&=3V^2-E X^4
   =8A(1+3r)+16A^2(1+3r)\tau+12A^4\tau^2.
 \end{split}
 \tag{LS8}
\]

For `b_0=(1+3r)/(2A)`, direct subtraction gives

\[
 D-b_0V^2
 =8A^2(1+3r)\tau+2A^3(5+3r)\tau^2>0.
 \tag{LS9}
\]

Hence `B>b_0>1/2`, even while LS6 tends to zero. At `r=1/5`,
`b_0=2/3`. The analytic family also allows **every retained path
bond to equal the original `beta_c`**: set `t=tanh(beta_c)` and
send `L` to infinity. This remains a narrow finite free subgraph,
with four sparse marks, not the prescribed full cubic state.

### 2.1 Why a fixed even Taylor order can miss every frequency

Let `m>=2` be even and set

\[
 C_m(x)=\sum_{j=0}^m\frac{(-1)^jx^{2j}}{(2j)!},\qquad
 A_m(s;\tau)=E C_m(\sqrt{s}X),\quad s\ge0.
 \tag{LS10}
\]

The global cosine Taylor inequalities used in LY20 give
`C_m(x)>cos(x)` for every nonzero `x` when `m>=2` is even.
For strictness, `cos x>1-x^2/2` away from zero; twice integrating
the alternating second-derivative identity propagates strictness
to all subsequent truncations.

At `tau=0`, LS4 is a square. Since `p_4>0`, it follows that
`A_m(s;0)>0` for every `s>0`, and its value at zero is one.
It is a polynomial with positive leading coefficient, so it has
a strictly positive minimum on `[0,infinity)`.

The coefficients are affine in `tau` by LS7. On a compact interval
in `s`, continuity preserves positivity for all sufficiently small
`tau>=0`. Outside a sufficiently large compact interval the leading
coefficient remains bounded below and dominates all lower coefficients,
uniformly for `tau` near zero. Therefore

\[
 \boxed{
 \text{for each fixed even }m\ge2\text{ and }r\in(0,1),
 \quad A_m(s;\tau)>0\text{ for every }s\ge0
 \text{ if }0\le\tau\le\tau_*(m,r).}
 \tag{LS11}
\]

For a homogeneous path choose `L` with `t^L<=tau_*(m,t)`.
Thus increasing frequency alone cannot repair a fixed-order sign
test on this family. LS11 does not say the exact characteristic
function is nonnegative; LS6 proves that it is negative somewhere.

## 3. A positive characteristic gap controls the Binder deficit

Return to an arbitrary finite nonnegative spin source in a finite
zero-field ferromagnet, or a fixed finite source in the original
infinite-volume free state. Adopt the physical Lee–Yang product
established with its sources in LY15--LY16:

\[
 F(z)=E e^{zX}=\prod_j(1+r_jz^2),\qquad
 r_j>0,\qquad \sum_jr_j=V/2,\qquad
 \sum_jr_j^2=D/12.
 \tag{LS12}
\]

Here `r_j` denotes an inverse squared zero, not the path parameter
of Section 2. The bounded finite source has no residual Gaussian
factor. Uniform convergence justifies the sums and logarithms below.

Suppose `V<=U`, fix `s=theta/U`, and test the contrary hypothesis
`B<=b`. Choose a known `q_*<1` with

\[
 \theta\sqrt{b/12}\le q_*.
 \tag{LS13}
\]

Each `sr_j<=s sqrt(D/12)<=q_*`, so the characteristic function
at `sqrt(s)` is strictly positive. For `0<=x<=q_*`,

\[
 -\log(1-x)-x
 =\sum_{k=2}^\infty\frac{x^k}{k}
 \le\frac{x^2}{2(1-q_*)}.
 \tag{LS14}
\]

Summing LS14 in the actual zero product gives

\[
 \boxed{
 B\le b, V\le U
 \quad\Longrightarrow\quad
 E\cos(\sqrt{\theta/U}\,X)
 \ge\exp\left[-\frac\theta2
              -\frac{b\theta^2}{24(1-q_*)}\right].}
 \tag{LS15}
\]

This is a quantitative contrapositive gate. Unlike a negative-sign
test it uses a frequency strictly before any zero under its null
hypothesis. It remains effective when later zeros nearly coincide.
The proof is an elementary application of the classical zero product;
no new Lee–Yang theorem or Gaussianity theorem is claimed.

## 4. The explicit degree-8 gate

For `b=1/2`, `theta=1`, take `q_*=5/24`, since
`sqrt(1/24)<5/24`. LS15 then reads

\[
 B\le\tfrac12\quad\Longrightarrow\quad
 E\cos(X/\sqrt U)\ge e^{-10/19}>\frac{59}{100}.
 \tag{LS16}
\]

The last strict inequality is certified by the odd Taylor lower
bound `sum_(j=0)^7 (-10/19)^j/j!>59/100`; the exact rational margin
is saved in the report. On the other hand, the even cosine upper
truncation `m=4` gives

\[
 E\cos(X/\sqrt U)\le A_4(1/U),\qquad
 0\le A_4(1/U)-E\cos(X/\sqrt U)\le\frac1{3840}.
 \tag{LS17}
\]

The error uses the already adopted nonnegative-source pairing bound:
`E X^10/(10! U^5)<=1/(2^5 5!)`. Combining LS16 and LS17 proves LS1.
The error is useful for designing a sufficient strict LP margin;
it is not subtracted a second time after the upper polynomial itself
has been certified.

For fixed rational `U`, all coefficients of LS1 are rational.
Expanding a rationally weighted source gives an affine one-copy
spin-moment objective involving at most eight source marks. The
physical variance upper bound must be established separately. The
LP need only contain the actual target; the Lee–Yang implication is
used in postprocessing and is not asserted for arbitrary feasible
boundary mixtures.

The same construction works with another rational threshold below
the exponential in LS15. The particular constants in LS1 are chosen
to give a small transparent finite certificate, not an optimal bound.

## 5. Completeness with paid variance resolution

Here is a precise difference from LS11. Fix
`0<b_0<b_1<=2`. Choose a rational number `r_*>sqrt(b_0/12)` and
a rational `0<theta<=1` with `theta r_*<1`, small enough that

\[
 \frac{b_0}{1-\theta r_*}<b_1.
 \tag{LS18}
\]

Under `B<=b_0`, LS15 supplies the lower bound

\[
 L=\exp\left[-\theta/2-
      b_0\theta^2/(24(1-\theta r_*))\right].
 \tag{LS19}
\]

For **every** physical source at `theta<=1`, each factor in LS12
at this frequency is positive: `sr_j<=s sum r_j<=1/2`.
The inequality `log(1-x)<=-x-x^2/2` consequently gives

\[
 B\ge b_1,\quad V/U\ge u_0
 \quad\Longrightarrow\quad
 E\cos(\sqrt{\theta/U}\,X)
 \le H(u_0):=
  \exp[-\theta u_0/2-b_1\theta^2u_0^2/24].
 \tag{LS20}
\]

By LS18, `H(1)<L`. Choose a fixed rational `u_0<1` sufficiently
close to one that `H(u_0)<L`, and then a fixed even `m` satisfying

\[
 \frac{(\theta/2)^{m+1}}{(m+1)!}<L-H(u_0).
 \tag{LS21}
\]

A rational threshold `c` can now be chosen strictly between
`H(u_0)+(theta/2)^(m+1)/(m+1)!` and `L`. Thus the one-copy test
`A_m(theta/U)<=c` certifies `B>b_0`, and it is satisfied by every
physical source with `B>=b_1` and `u_0<=V/U<=1`.

All choices depend only on the two thresholds and the paid relative
variance resolution, not on source size. This is a completeness
statement for the **diagnostic family**, not a uniform convergence
rate for the spatial Gibbs hierarchy. Proving its affine objectives
on growing actual cubes and preserving the physical normalization
remain open. A single loose upper variance bound need not detect a
large actual Binder deficit.

### 5.1 A finite free/wired stopping rule for the original source

Keep the original finite source support fixed, and exhaust it by
finite boxes with all actual nearest-neighbor couplings. Let
`V_N^-` be its free variance and `U_N=V_N^w` its symmetrized-wired
variance, including the free ghost and original boundary-edge
multiplicities. Put `delta_N=U_N-V_N^-`.
The already credited envelope-weighted FK color coupling from
[free-volume-source-coupling.md](free-volume-source-coupling.md)
gives, for the original infinite-volume source `X` and its finite
free counterpart `X_N^-`,

\[
 |E\cos(\sqrt s X)-E\cos(\sqrt s X_N^-)|
 \le\sqrt{s\delta_N},\qquad V\le U_N.
 \tag{LS21a}
\]

Therefore the completely finite acceptance test

\[
 \boxed{
 A_{4,N}^-(1/U_N)+\sqrt{\delta_N/U_N}
 \le\frac{59}{100}
 \quad\Longrightarrow\quad B_{\rm original}>\frac12}
 \tag{LS21b}
\]

is valid. `A_(4,N)^-` uses finite free moments through order eight;
the separate wired calculation supplies the physical variance and
boundary-error payment. No sign comparison of alternating raw
moments under boundary ordering is assumed.

More generally replace `A_4,1,59/100` by the `A_m,theta,c` chosen
in LS18--LS21, with transfer cost `sqrt(theta delta_N/U_N)`.
The published critical-state uniqueness input makes `delta_N` tend
to zero and both endpoint variances tend to the positive original
variance at this fixed support. Finite moments converge too. If the
original source has `B>=b_1`, the general test consequently succeeds
at some finite ambient box, because Section 5 supplies a strict
limiting gap. This is a mathematical stopping rule at the stipulated
critical coupling. Certified numerical execution must also enclose
the coupling and arithmetic errors; those are not generated here.

The bounded publication-scope read at main
`150eea200aa9a1db5d78485121f9ad0b0a77b930` found the same fixed-support
termination mechanism used in session 6's
[finite-gaussian-correlation-certificates.md](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/finite-gaussian-correlation-certificates.md),
FG23--FG28. Its new sparse Gaussian-radius schedule and signed
quadrature criterion concern radial two-point normalization. The
free/wired interface, color coupling, and critical uniqueness are
credited inputs here; LS21b applies them to the new positive-gap
Binder diagnostic. No uniform ambient-box size or computational
cost for growing sources follows from termination at each support.

## 6. New exact finite evidence

[lee-yang-sign-obstruction.py](lee-yang-sign-obstruction.py) and
its [report](lee-yang-sign-obstruction.json) use rational arithmetic
on the exact distribution LS7, with

\[
 r=1/5,\qquad 0\le\tau\le5^{-20}.
 \tag{LS22}
\]

The positive endpoint is the four-mark marginal of a homogeneous
23-vertex finite free path. The new calculation proves:

| Quantity or certificate | Exact conclusion; displayed decimals are illustrative |
|---|---|
| Binder | `B>2/3` whenever `tau>0`; endpoint `0.6666666666666751...` |
| Deepest characteristic value | endpoint `-2.0971520000000176... x 10^(-15)` |
| Degree-24 upper polynomial | strictly positive for every `s>=0`, throughout LS22 |
| Degree-8 objective at `U=V(tau)` | `A_4(1/U)<59/100`, throughout LS22; endpoint `0.5881340479864783...` |
| Recovered Binder certificate | LS1 certifies `B>1/2` throughout LS22 |

For degree 24, the two endpoint polynomials have equal Sturm
variations `6` at zero from the right and at positive infinity,
so they have no positive roots. Their constants are one. Affine
dependence on `tau` proves positivity on the entire interval.
The report records the coefficients, sign sequences and primitive
chain hashes; the script reconstructs the chains exactly.

For degree 8, multiply `59/100-A_4(1/V(tau))` by the positive
`V(tau)^4`. All Bernstein coefficients of the resulting rational
polynomial on LS22 are strictly positive. This proves the whole
parameter interval without sampling. The check also verifies LS8--LS9
and the rational exponential threshold in LS16. It ran once with
**PASS**. No prior partition sum or unchanged checker was rerun.

## 7. Current source scope and continuation

Hou–Jiang–Newman [HJN], Proposition 1 and Theorem 1, record simplicity
of full-magnetization zeros on connected positive-coupling graphs and
describe their motion under one changed bond. The simplicity input
there is credited to Nishimori–Griffiths. Those theorems do not state
a uniform zero separation or negative characteristic margin. LS4--LS6
prove the needed sparse-source facts directly, without extrapolating
the full-magnetization theorem to an unobserved-source marginal.

Jiang–Newman [JN], Theorem 1, proves that the raw first zero of growing
finite free domains tends to zero at and above criticality. That result
does not bound the zero after multiplication by the actual source
standard deviation. LY17 requires precisely this normalization for a
Binder floor. No rate of zero motion relative to variance is imported.

The general fourth-cumulant Gaussian criterion and positive-source
domination are also already available, in particular in session 3's
[gaussian-alternative.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/gaussian-alternative.md).
The present result is the explicit connected sign obstruction and
the rational one-copy replacement, not a new whole-field Gaussian
alternative. A quantitative original-cube source-aggregation bound,
such as the mixed-curvature target in
[source-cone-propagation.md](source-cone-propagation.md), is still needed.

### Sources

* **[HJN]** Q. Hou, J. Jiang and C. M. Newman,
  [Motion of Lee–Yang zeros, arXiv:2208.00917v1](https://arxiv.org/pdf/2208.00917),
  Theorem 1, Proposition 1 and Lemmas 1--5; primary statement and
  relevant derivations read. The paper attributes its simplicity
  theorem to H. Nishimori and R. B. Griffiths, J. Math. Phys. 24
  (1983), 2637--2647. The latter is not separately adopted unread.
* **[JN]** J. Jiang and C. M. Newman,
  [Thermodynamic limit of the first Lee–Yang zero, arXiv:2210.03602v2](https://arxiv.org/html/2210.03602v2),
  Theorem 1 and the critical part of Proposition 2. Only the
  unnormalized finite-free zero scope is used above.
* [lee-yang-source-gates.md](lee-yang-source-gates.md), LY15--LY24:
  the adopted physical Lee–Yang product, cumulant identities, global
  cosine truncation bounds, and their infinite-volume fixed-support
  justification. The classical inputs and their primary sources
  remain credited there.

No simulation, fitted exponent, altered Gibbs prescription, or
all-scale non-Gaussian conclusion is used in this note.
