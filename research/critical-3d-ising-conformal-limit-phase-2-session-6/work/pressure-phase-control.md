# Quantitative pressure rigidity, phase mixing, and a one-orbit amplitude criterion

Date: 2026-10-28, America/Los_Angeles. Direction 6; pressure-ratio interface.
These are forward deductions for the actual pressure and its inverse, followed
by explicitly conditional convergence criteria. The critical exponent, a
nonzero pressure-normalized field, and the full problem are not proved here.
No independent re-certification of unchanged companion work is claimed.

## 0. What is new and what is still an input

The actual convexity/GHS pressure inequalities give more than the old bounds
on the effective exponent: they give a quantitative, scale-independent
modulus for its variation. In the notation below,

\[
 -2\leq \frac{d}{d\log h}\frac{hP'(h)}{P(h)}\leq1,
 \qquad
 -9\leq\frac{d}{d\log a}
       \frac{d\log b(a)}{d\log a}\leq\frac94.
 \tag{PC1}
\]

The statements hold almost everywhere and hence as integrated inequalities.
They do not require an exponent limit or a variance lower bound. They lead
to a square-root conversion from a pressure-ratio error to an effective
exponent error, and to an explicit finite phase-net estimate for the
`2,3` ratio mechanism.

There is also a useful weaker route to a fixed amplitude. Convergence of the
signed dyadic amplitude-defect series on **one** orbit, together with a
single all-scale ratio limit at the incommensurate scale `3`, already forces
the same amplitude on every real scale. No prior regular-variation theorem,
absolute summability of the effective exponent, or noncollapse premise is
needed for that scalar implication. Its hypotheses remain unproved for the
actual critical model.

The Gaussian-source phase estimates are developed separately in
[gaussian-variance-phase.md](gaussian-variance-phase.md). The present note does not rely on
Gaussian covariance, a rotation theorem, or a continuum field limit.

## 1. Exact pressure elasticity and its logarithmic derivative

Use the original critical nearest-neighbor free-state pressure increment
`P`, with `P(0)=0`, and set

\[
 M(h)=P'(h),\qquad
 E(h)=\frac{hM(h)}{P(h)},\qquad
 R(h)=\frac{hM'(h)}{M(h)},\qquad h>0.
 \tag{PC2}
\]

The companion pressure notes establish that `P` is strictly increasing and
convex, and that `M` is nonnegative, nondecreasing, and concave on positive
fields. Those are the only model-specific scalar properties used in this
section. In particular,

\[
 1\leq E(h)\leq2,\qquad 0\leq R(h)\leq1.
 \tag{PC3}
\]

The bound on `E` is [pressure-scaling, PS19][scaling]. For `R`, concavity
gives `h M'(h) <= M(h)-M(0+) <= M(h)` at differentiability points;
convexity of `P` gives the other sign. Critical continuity is unnecessary
for these bounds. Concavity makes `M` locally absolutely continuous on
`(0,infinity)`, so no analyticity theorem is needed for the following
derivatives.

Differentiate `E` with respect to `log h`:

\[
 \boxed{\quad
 \frac{dE}{d\log h}=E(1+R-E).
 \quad}
 \tag{PC4}
\]

Consequently,

\[
 E(1-E)\leq\frac{dE}{d\log h}\leq E(2-E),
 \qquad
 -2\leq\frac{dE}{d\log h}\leq1.
 \tag{PC5}
\]

For example, for every `0<h_1<h_2`,

\[
 -2\log\frac{h_2}{h_1}
 \leq E(h_2)-E(h_1)
 \leq\log\frac{h_2}{h_1}.
 \tag{PC6}
\]

This is an actual-model estimate. It asserts regularity of the running
elasticity, not convergence of that elasticity.

For the prescribed pressure inverse,

\[
 b(a)=P^{-1}(a^3),\qquad
 Q(a)=\frac{d\log b(a)}{d\log a}=\frac3{E(b(a))},
 \tag{PC7}
\]

one has `3/2 <= Q <= 3`. Applying the chain rule to (PC4) gives

\[
 \boxed{\quad
 \frac{dQ}{d\log a}
 =Q\{3-Q(1+R(b(a)))\}.
 \quad}
 \tag{PC8}
\]

Thus

\[
 Q(3-2Q)\leq\frac{dQ}{d\log a}\leq Q(3-Q),
 \qquad
 -9\leq\frac{dQ}{d\log a}\leq\frac94.
 \tag{PC9}
\]

The effective dimension is `Delta_eff=3-Q`, so it has the same absolute
logarithmic Lipschitz constant `9`. All bounds are uniform as the field or
mesh approaches zero; no fixed positive lower cutoff is being used.

## 2. From finite ratio errors to derivative errors

It is convenient to use a decreasing-field logarithmic coordinate. Define

\[
 U_P(t)=-\log P(e^{-t}),\qquad
 U_b(t)=-\log b(e^{-t}).
 \tag{PC10}
\]

The exact derivative bounds are

| Function | First derivative | Second derivative, a.e. |
| --- | --- | --- |
| `U_P` | `E(e^{-t})` in `[1,2]` | in `[-1,2]` |
| `U_b` | `Q(e^{-t})` in `[3/2,3]` | in `[-9/4,9]` |

Let either function be denoted by `U`, let a candidate power index be
`kappa`, and write

\[
 F(t)=U(t)-\kappa t.
 \tag{PC11}
\]

Suppose a local ratio estimate at a particular `t` provides

\[
 \sup_{0\leq s\leq T}|F(t+s)-F(t)|\leq\varepsilon(t).
 \tag{PC12}
\]

If `|U''|<=C`, then for every `0<eta<=T`, absolute continuity gives

\[
 \left|U'(t)-\kappa\right|
 \leq\frac{\varepsilon(t)}{\eta}+\frac C2\eta.
 \tag{PC13}
\]

Indeed the finite difference is the average of `U'` on `[t,t+eta]`,
and its distance from `U'(t)` is at most `C eta/2`. Choosing
`eta=sqrt(2 epsilon/C)` when that value is at most `T` yields

\[
 \boxed{\quad
 |U'(t)-\kappa|\leq\sqrt{2C\varepsilon(t)}.
 \quad}
 \tag{PC14}
\]

In particular,

\[
 |E(e^{-t})-p|\leq2\sqrt{\varepsilon_P(t)},\qquad
 |Q(e^{-t})-q|\leq\sqrt{18\varepsilon_b(t)}.
 \tag{PC15}
\]

The displayed estimates require respectively
`epsilon_P(t)<=T^2` and `epsilon_b(t)<=9T^2/2`. Without those small-error
conditions, (PC13) with `eta=T` is still valid. The asymmetric derivative
bounds in the table can improve one side of these constants, but are not
needed for the applications below.

This addresses a specific logical gap: a finite-ratio estimate controls an
average running exponent, and the actual GHS derivative modulus pays for
recovering the pointwise exponent. A ratio estimate at only one fixed
nonzero `s` does not meet (PC12); a log-periodic profile can have exactly
that ratio while its derivative oscillates.

### 2.1 A sufficient summability rule

If a verified pressure-ratio estimate (PC12) has

\[
 \int_{t_0}^{\infty}\sqrt{\varepsilon_P(t)}\,dt<\infty,
 \tag{PC16}
\]

then (PC15) proves absolute logarithmic integrability of `E-p`.
Therefore `P(h)/h^p` tends to a finite positive constant. This also implies
a finite positive pure-power amplitude for `b`. The square-root loss in
(PC16) is a sufficient route through derivative control; it is not claimed
necessary.

The field/mesh change of variables makes the amplitude obligation
particularly transparent. For `q=3/p`, `Delta=3-q`, and `h=b(a)`,

\[
 \frac{da}{a}=\frac{E(h)}3\frac{dh}{h},\qquad
 |\Delta_{\rm eff}(a)-\Delta|\,\frac{da}{a}
 =\frac1p|E(h)-p|\,\frac{dh}{h}.
 \tag{PC17}
\]

Thus absolute integrability of the two scalar drifts is exactly
equivalent, up to `1/p`; it is not a change to a different normalization.
The signed primitives give the corresponding exact amplitude criterion.
The response-based signed primitive in
[pressure-amplitude.md](pressure-amplitude.md) is complementary.

## 3. A finite phase-net inequality for two scale ratios

This section is an elementary deterministic lemma, applicable to either
actual function in (PC10). It strengthens the qualitative dense-group
argument by showing exactly how its errors and phase mesh enter.

Assume `U'` lies in `[m,M]`, choose `kappa` in that interval, and set

\[
 K_\kappa=\max\{\kappa-m,M-\kappa\}.
 \tag{PC18}
\]

Then the centered function `F` in (PC11) is `K_kappa`-Lipschitz.
Take

\[
 T=\log2,\qquad S=\log3,\qquad
 e_T(t)=F(t+T)-F(t),\quad e_S(t)=F(t+S)-F(t),
 \tag{PC19}
\]

and their tail envelopes

\[
 E_T(x)=\sup_{t\geq x}|e_T(t)|,\qquad
 E_S(x)=\sup_{t\geq x}|e_S(t)|.
 \tag{PC20}
\]

These are finite because `F` is Lipschitz. For an integer `N>=1`, let

\[
 m_j=\lfloor jS/T\rfloor,\qquad r_j=jS-m_jT\in[0,T),
 \qquad j=0,\ldots,N,
 \tag{PC21}
\]

and let `delta_N` be the covering radius in the ordinary interval `[0,T]`
of the finite set `{0,T,r_0,...,r_N}`. It is half the largest gap after
sorting these points. The irrationality of `S/T` implies `delta_N -> 0`.
No unproved rate of Diophantine approximation for `log 3/log 2` is used.

**Finite phase-net bound.** For every `x` and `N`,

\[
 \boxed{\quad
 \sup_{0\leq\theta\leq T}|F(x+\theta)-F(x)|
 \leq K_\kappa\delta_N
       +N E_S(x)
       +\left(1+\frac{NS}{T}\right)E_T(x).
 \quad}
 \tag{PC22}
\]

**Proof.** Telescope first in `S` from `x` to `x+jS`, then in `T`
from `x+r_j` to `x+jS`. All intermediate arguments are at least `x`, so

\[
 |F(x+r_j)-F(x)|\leq jE_S(x)+m_jE_T(x).
 \tag{PC23}
\]

The point `T` costs at most `E_T(x)`. Approximate an arbitrary `theta`
by the finite set and pay at most `K_kappa delta_N` using the known
Lipschitz constant. This proves (PC22).

For a finite-data version, only defect values between `x` and
`x+NS+T` are used. The tail suprema in (PC22) may consequently be replaced
by suprema over that finite interval. A bound known only at its left
endpoint would not suffice.

If both full-real-scale defects tend to zero, first fix `N` in (PC22),
then send `x` to infinity, and finally send `N` to infinity. The result is
uniform loss of phase dependence on `[0,T]`. Splitting a fixed larger
interval into finitely many intervals of length `T` gives local uniform
regular variation.

For the normalizer application, `m=3/2`, `M=3`, `kappa=q`, and

\[
 e_T(t)=\log\frac{b(a)}{b(a/2)}-q\log2,
 \quad
 e_S(t)=\log\frac{b(a)}{b(a/3)}-q\log3,
 \qquad a=e^{-t}.
 \tag{PC24}
\]

For pressure, `m=1`, `M=2`, `kappa=p`, and the corresponding ratios are
`P(h)/P(h/2)` and `P(h)/P(h/3)`. These are the actual pressure and actual
normalizer; no alternative model or unobserved scale family is introduced.

Combining (PC22) with (PC14) also gives a fully explicit bound for the
effective exponent. Define the right side of (PC22), minimized over
`N>=1`, as `Omega(x)`. Then the appropriate estimate in (PC15) holds
with `epsilon=Omega(x)` when it is sufficiently small. This remains a
conditional quantitative consequence of **two** ratio estimates; GHS
alone does not supply small `E_T` or `E_S`.

## 4. One convergent orbit plus one irrational-scale ratio fixes the amplitude

The next implication is stronger than first proving two-scale regular
variation and then separately uniformizing an amplitude limit. Only one
of the two scale ratios is assumed over all real scales.

Continue with `F=U-kappa t` and its known Lipschitz constant. Fix `x_0`.
Suppose:

1. The signed series along one `T`-orbit converges to a finite real number:

   \[
   \sum_{n=0}^{\infty}e_T(x_0+nT)\quad\hbox{converges}.
   \tag{PC25}
   \]

2. The other scale loses its centered defect on all real scales:

   \[
   e_S(t)\longrightarrow0\qquad(t\longrightarrow\infty).
   \tag{PC26}
   \]

Then `F(t)` has a finite limit as `t -> infinity`. Therefore the
corresponding scalar normalizer has a finite, positive pure-power
amplitude.

There is an explicit error bound. Define

\[
 F_\infty=F(x_0)+\sum_{n=0}^{\infty}e_T(x_0+nT),
 \quad
 A_n=\sup_{k\geq n}|F(x_0+kT)-F_\infty|.
 \tag{PC27}
\]

The convergence of (PC25) is exactly `A_n -> 0`. For any fixed `N` and
`n>=m_N=floor(NS/T)`,

\[
 \boxed{\quad
 \sup_{0\leq\theta\leq T}
 |F(x_0+nT+\theta)-F_\infty|
 \leq A_{n-m_N}
      +N E_S(x_0+(n-m_N)T)
      +K_\kappa\delta_N.
 \quad}
 \tag{PC28}
\]

**Proof.** For a net point `r_j`, start at the earlier point of the known
orbit `x_0+(n-m_j)T`. After `j` steps of length `S`, one arrives at
`x_0+nT+r_j`. Hence

\[
 \begin{split}
 &|F(x_0+nT+r_j)-F_\infty|\\
 &\quad\leq A_{n-m_N}
          +jE_S(x_0+(n-m_N)T).
 \end{split}
 \tag{PC29}
\]

The endpoint `theta=T` is another known orbit point, so it obeys the
same bound. The Lipschitz net error proves (PC28). First let `n` tend
to infinity with `N` fixed, then let `N` tend to infinity. This proves
the all-real-scale limit.

The proof uses neither all-phase summability of `e_T` nor even an
all-real-scale limit for `e_T` as a separate premise. That limit follows
afterwards. This is the point of starting the net construction from an
earlier point of the convergent orbit.

### 4.1 Exact normalizer formulation

With `a_n=a_0 2^{-n}`, condition (PC25) is convergence of

\[
 \sum_{n=0}^{\infty}
 \left\{\log\frac{b(a_n)}{b(a_n/2)}-q\log2\right\}.
 \tag{PC30}
\]

Condition (PC26) is the single full-real-mesh ratio limit

\[
 \frac{b(a)}{b(a/3)}\longrightarrow3^q.
 \tag{PC31}
\]

Together they imply

\[
 \boxed{\quad\frac{b(a)}{a^q}\longrightarrow L_*\in(0,\infty).\quad}
 \tag{PC32}
\]

Conversely, (PC32) implies both (PC30) and (PC31), by telescoping and
taking fixed-scale ratios. Thus (PC30)--(PC31) form a necessary and
sufficient scalar criterion for a finite positive amplitude, for this
actual normalizer with its already established elasticity bounds.

The criterion does not presume `q` known. It says what must be proved
for a candidate `q`. If (PC30) holds for some `q`, the existing slope
bounds already force `q` into `[3/2,3]`; the stricter target range still
needs the model inputs discussed in the direction document.

### 4.2 Absolute series and usable rates

A sufficient way to establish (PC30) is

\[
 |e_T(x_0+nT)|\leq\eta_n,
 \qquad\sum_n\eta_n<\infty.
 \tag{PC33}
\]

Then `A_n <= sum_{k>=n} eta_k`, and (PC28) gives a complete quantitative
error bound after choosing a finite `N`. For example a verified
`eta_n=O(n^{-1-delta})`, with `delta>0`, supplies the orbit amplitude
tail. The second-scale estimate still has to be supplied separately.
Conditional cancellation in (PC30) is equally valid; replacing it by
absolute summability would add an unnecessary hypothesis.

No rate such as `delta_N=O(1/N)` is assumed for the specific irrational
rotation. For any proposed finite precision, `delta_N` is a concrete
finite geometric quantity. It can be bounded rigorously using interval
arithmetic for `log 2`, `log 3` and the finite list in (PC21).

## 5. What these estimates do and do not remove

The new unconditional statements are the pressure and inverse-normalizer
derivative bounds (PC5)--(PC9), the resulting logarithmic regularity, and
the finite phase estimate (PC22) expressed in terms of actual ratio
errors. The amplitude estimate (PC28) additionally assumes the convergent
orbit (PC25). These formulas remove an unspecified phase-interpolation
step from a future quantitative proof.

They do **not** force a sign or summability of the actual dyadic defects.
For example, the small log-periodic scalar pressures in
[pressure-dilation, Section 9][dilation] obey convexity/GHS and have an
exact dyadic ratio while retaining nonconstant phase. Likewise the
stronger scalar counterexamples in [pressure-amplitude.md](pressure-amplitude.md)
show why asymptotic effective exponents cannot be substituted for an
amplitude primitive. These are limitations of a method, not
counterexamples to the specified Ising model.

In particular:

* V3 is not proved here; no new lower bound for the pressure-normalized
  Gaussian variance has been obtained in this note.
* Regular variation is a consequence when the ratio errors in Section 3
  are proved to vanish, not an unconditional result.
* A fixed scalar amplitude follows from the Section 4 inputs, which remain
  model obligations.
* Even a fixed amplitude leaves the nonzero limiting field, higher-law
  uniqueness, and special conformal covariance to be established.

The next useful input is therefore concrete: a summable or convergent
signed dyadic defect estimate from the actual lattice pressure or an
exact coarse representation, together with a vanishing ratio defect at
one incommensurate scale. If only ratio-shape errors are available, (PC22)
and (PC14) state the precise losses before one can claim an integrable
running exponent.

## 6. Source and assumption ledger

* [The unit's fixed problem](../input/problem.md) and
  [direction](../input/direction.md): exact model, quantifiers, and the
  distinction between regular variation and fixed amplitude.
* [source-growth.md, Sections 1 and 5][growth]: actual pressure,
  convexity/GHS inequalities, and `b=P^{-1}(a^3)`.
* [pressure-scaling.md, Section 4][scaling]: `1<=hP'/P<=2` and the exact
  pressure-inverse effective dimension.
* [pressure-dilation.md, Sections 2, 8 and 9][dilation]: qualitative
  two-scale criterion and the existing scalar log-periodic obstruction.
* [pressure-amplitude.md](pressure-amplitude.md): complementary response
  primitive and stronger scalar limitations; those constructions are not
  used as an Ising theorem here.

The ODE, finite-ratio constants, finite-net inequalities, and one-orbit
amplitude implication are derived in full above. Their proof uses no
unreported numerical fit, frozen continuum symmetry claim, or external
critical exponent.

[growth]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md
[scaling]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-scaling.md
[dilation]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-dilation.md
