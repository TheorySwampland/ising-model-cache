# Physical Lee–Yang source cuts and a one-copy scale gate

Date: 2026-10-28 (America/Los_Angeles). Sixth exploration batch.
Read baseline: `TheorySwampland/ising-model-cache@d544628bd040d602f735c20fbd9ace3ccf9d4d3a`.
Only this unit's `work/` and `output/` are writable. The complete
entry was reread. These are author derivations and applications of
explicitly credited theorems, not an independent review or a claim
to have solved the conformal-limit problem.

**Seventh-batch continuation.**
[lee-yang-sign-stability.md](lee-yang-sign-stability.md) proves that
connectedness and simple source zeros do not pay a uniform negative
sign margin. A new exact path example has `B>2/3` but defeats the
degree-24 upper polynomial at every frequency. Its positive-gap
replacement uses only moments through degree eight and certifies
`B>1/2` on that same example. A free/wired transfer rule retains
the original-state boundary and variance costs. LY24 remains a
valid sufficient test; it is not a complete diagnostic.

## 1. Results and their role

There are three different outcomes.

* The **already proved** pinned-spin regression inequality, combined
  with the **already saved** PA variance anchor, improves the actual
  critical eight-spin certificate to `B>537/1000`. This is a new
  deduction from those inputs, not a new pin inequality, and requires
  no new Ising partition calculation. The companion
  [source-aggregation-gate.md](source-aggregation-gate.md) then
  combines the PA defect anchor with regression to strengthen this
  same eight-spin base further, to `B>307/500`.
* The classical Lee–Yang theorem supplies physical Newton inequalities
  for an even equal-spin source. They become affine two-replica cuts
  and retain more information than the sign of its fourth cumulant.
* A negative characteristic-function certificate can instead be
  sought with a **one-copy linear moment objective of fixed degree**.
  A precise degree-24 gate gives `B>=1/3`. Its moment truncation has a
  uniform paid error. Proving its sign for a growing original source
  family remains a physical task; no such sign is asserted here.

The last construction changes the finite certificate to be sought.
It does not replace scale propagation with a finite microscopic test.

## 2. The physical class, including a source supported in an infinite state

Let `mu` be a finite zero-field ferromagnetic pair Ising law, or the
specified infinite-volume free limit with a fixed finite source

\[
 X=\sum_i w_i\sigma_i,\quad w_i\ge0,\qquad
 W=\sum_iw_i>0,\quad V=E X^2>0,\quad
 D=3V^2-E X^4,\quad B=D/V^2.
 \tag{LY1}
\]

Write `F(z)=E exp(zX)`. The multivariate Lee–Yang theorem says that
the finite Ising partition function is nonzero when every field has
positive real part. We adopt that classical theorem, in the explicit
form of Borcea–Brändén, Theorem 1.1(a), whose statement and relevant
proof section were read [LY].

To handle zero source weights, put a positive real field `epsilon` on
the other sites. For `Re z>0` all fields then lie in that half-plane.
Letting `epsilon` decrease to zero gives uniform convergence on
compact sets. The limiting function is not identically zero because
it is positive on the positive real axis. Hurwitz therefore preserves
zero-freeness there. Spin flip gives the same conclusion in the left
half-plane. Thus every zero of `F` is imaginary.

For the infinite state, first exhaust finite free volumes at the
**fixed source support**. Cylinder probabilities converge, so `F`
converges uniformly on compact complex sets; its value at zero is one.
The same Hurwitz argument applies. No new field is placed at infinity,
and no infinite-volume partition function is divided by another one.

This argument does not apply to an arbitrary mixed-DLR boundary
mixture. It applies to the actual physical target, and to an explicitly
specified free-ghost symmetrized wired Ising comparison. In particular,
Lee–Yang constraints below are additional target-valid cuts; they are
not automatic consequences of a finite table's probability positivity.

## 3. Stronger microscopic base from adopted pin regression

The established pin decomposition, already recorded in
[collective-transport.md](collective-transport.md), CT9, is

\[
 D=\mathcal K+2\sum_iw_i c_i^3,
 \quad c_i=E(\sigma_iX),\quad \mathcal K\ge0,
 \quad\sum_iw_ic_i=V.
 \tag{LY2}
\]

Here `K` is a sum of nonnegative all-plus-pinned third-cumulant
deficits; pinned GHS is the inherited input. Jensen with the
probability weights `w_i/W` immediately gives

\[
 \boxed{D\ge\frac{2V^3}{W^2},\qquad B\ge\frac{2V}{W^2}.}
 \tag{LY3}
\]

No symmetry is needed for this consequence. For eight equal spins,
`W=8`, so `B>=V/32`. The saved PA rational report has the actual
physical lower variance anchor

\[
 V\ge L=17.18704039271576\ldots>\frac{2148}{125}.
 \tag{LY4}
\]

Therefore, for the source on `{0,1}^3` in the original critical state,

\[
 \boxed{B\ge L/32=0.53709501227236\ldots>\frac{537}{1000}>\frac12.}
 \tag{LY5}
\]

Only the displayed decimals are rounded. The new checker compares
the saved exact rational `L` with `2148/125`; it neither executes
the PA checker nor recalculates its partition functions. The PA
free-to-physical comparison and critical interval remain inherited
analytic premises. The earlier `51/500` bound is valid but weaker.

The companion aggregation note also eliminates the unknown variance
between `D>=d` and LY3, proving `B>307/500` from the saved PA defect
anchor. LY5 is retained as the simpler variance-only deduction; it
is not the strongest microscopic result of this batch.

For a finite replica relaxation, `W^2 D-2V^3>=0` is a further physical
moment-degree-three inequality. Its affine lift requires three
replicas and the physical product state as a feasible point. Applying
it to the averaged marginal of a correlated replica mixture would
again be invalid. For a numerical lower Binder certificate, LY3 can
instead be used after extracting a one-copy physical variance bound.

LY5 is a suitable `b=1/2` initial threshold for
[source-aggregation-gate.md](source-aggregation-gate.md). It supplies
no growing-source propagation by itself. For a box of `N` sites the
same estimate is `B>=2V/N^2`; this may tend to zero.

## 4. Equal-spin source polynomials and physical Newton cuts

For this section take an **even** number `N=2r` of distinct sites and
`X=sum sigma_i`. Let

\[
 Q_0(x)=1,\qquad
 Q_k(x)=\frac{\prod_{\ell=0}^{k-1}(x^2-4\ell^2)}{(2k)!},
 \qquad e_k=E Q_k(X).
 \tag{LY6}
\]

On the allowed values `x=-N,-N+2,...,N`, the identity

\[
 \cosh(xh)=\sum_{k=0}^{r}Q_k(x)\sinh^{2k}h
 \tag{LY7}
\]

is a finite polynomial identity. One proof uses
`cosh(2(m+1)h)=2(1+2sinh^2 h)cosh(2mh)-cosh(2(m-1)h)`;
equivalently its coefficient recursion gives LY6. Each `Q_k(x)>=0`:
when `|x|<2k` one factor is zero, and otherwise all factors are
nonnegative. Thus

\[
 F(h)=P(\sinh^2h),\quad
 P(u)=\sum_{k=0}^r e_ku^k
      =\prod_{j=1}^r(1+a_ju),\qquad a_j\ge1.
 \tag{LY8}
\]

To see the factorization, `e_r>0` by finite energy on this fixed
support, so `P` has degree `r`. If `P(u)=0`, solve `sinh^2h=u`.
Lee–Yang requires such an `h` to be imaginary, whence `u` is real
and belongs to `[-1,0)`. The constant term is one, giving LY8.
The source marginal need not itself have a pair-interaction density.

The first coefficients are

\[
 e_1=V/2,\qquad
 e_2=(E X^4-4V)/24,\qquad
 e_3=(E X^6-20E X^4+64V)/720.
 \tag{LY9}
\]

Classical Newton inequalities give

\[
 e_k^2\ge
 \frac{(k+1)(r-k+1)}{k(r-k)}e_{k-1}e_{k+1},
 \qquad1\le k<r.
 \tag{LY10}
\]

For completeness, differentiate `P` `k-1` times. By Rolle its
`d=r-k+1` roots remain negative. For its reciprocal root parameters
`b_j>0`, Cauchy gives `(sum b_j)^2>=2d/(d-1) sum_(i<j)b_i b_j`.
Its first three coefficients are `(k-1)!e_(k-1)`, `k!e_k`, and
`(k+1)!e_(k+1)/2`. Substitution proves LY10, including multiplicities
by continuity.

For `k=1`, writing `p_1=sum a_j=V/2` and
`p_2=sum a_j^2=(D+4V)/12`, this is the particularly simple cut

\[
 \boxed{D\ge\frac6N V^2-4V,\qquad B\ge\frac6N-\frac4V.}
 \tag{LY11}
\]

Its explicit nonnegative remainder is

\[
 D-\frac6N V^2+4V
 =\frac{12}{r}\sum_{i<j}(a_i-a_j)^2.
 \tag{LY12}
\]

For `N=2`, LY11 is an equality, obtained directly from `X^4=4X^2`.
For general even `N`, the full family LY10 has the affine two-replica
form

\[
 E_\Pi\!\left[
 Q_k(X_1)Q_k(X_2)-
 \frac{(k+1)(r-k+1)}{2k(r-k)}
 \{Q_{k-1}(X_1)Q_{k+1}(X_2)
  +Q_{k+1}(X_1)Q_{k-1}(X_2)\}
 \right]\ge0.
 \tag{LY13}
\]

The physical independent product satisfies these rows. They can be
added to the probability-positive replica table with the SG physical
anchors and cell machinery. Increasing `k` increases the spin moment
order and support requirements, but not the number of replicas.

The Newton and regression bounds have different useful ranges.
Their difference is

\[
 \left(\frac6N-\frac4V\right)-\frac{2V}{N^2}
 =-\frac{2(V-N)(V-2N)}{N^2V}.
 \tag{LY14}
\]

Thus Newton is stronger for `N<V<2N`, and regression is stronger
for `V>2N`, including the PA eight-spin base. The Newton bound is
sharp throughout its first range: `N/2` independent identical
ferromagnetic dimers with transmission `t in [0,1]` have
`V=N(1+t)` and all `a_j=1+t`. This is a sharpness example for the
inequality, not a surrogate for the critical cubic state.

## 5. A nearest-zero form of the Binder target

Return to the general finite nonnegative source LY1. Its moment
generating function is entire, even, and obeys `|F(z)|<=exp(W|z|)`.
Hadamard factorization, grouping imaginary zeros in opposite pairs,
therefore gives

\[
 F(z)=\prod_{j\ge1}\left(1+\frac{z^2}{\xi_j^2}\right),
 \qquad0<\xi_1\le\xi_2\le\cdots,
 \qquad\sum_j\xi_j^{-2}<\infty.
 \tag{LY15}
\]

Zeros are counted with multiplicity. The exponential type is at
most one, so the residual exponential is linear in `z`; evenness
and `F(0)=1` remove it. There is no Gaussian quadratic factor for
this bounded finite source. A nonconstant even function of this
type cannot be zero-free. These observations also justify LY15
directly for a fixed finite source in the infinite physical state.
The zero/cumulant correspondence is classical; [DBF] records this
same logarithmic-derivative mechanism. No zero extraction from
Monte Carlo data or finite-size scaling ansatz is adopted.

Logarithmic differentiation at zero yields

\[
 V=2\sum_j\xi_j^{-2},\qquad
 D=12\sum_j\xi_j^{-4},\qquad
 (-1)^{k-1}\kappa_{2k}(X)
 =2(2k-1)!\sum_j\xi_j^{-2k}.
 \tag{LY16}
\]

Writing `T_1=xi_1 sqrt(V)`, the first term and then the largest-term
bound give

\[
 \boxed{\frac{12}{T_1^4}\le B\le\frac6{T_1^2}.}
 \tag{LY17}
\]

Consequently a uniform upper bound on the first zero measured in
the **actual variance normalization** is equivalent, up to these
explicit constants, to a positive Binder floor. In particular,
`B>=b` implies `T_1<=sqrt(6/b)`, and `T_1<=T` implies
`B>=12/T^4`. This is a finite-source equivalence, not a proof of
either uniform premise at criticality.

The full CJN alternating Ursell monotonicity used in PA additionally
shows that `xi_1` cannot increase when ferromagnetic couplings or
nonnegative source weights are increased: each sum in LY16 is
nondecreasing, and

\[
 \xi_1^{-2}=\lim_{k\to\infty}
 \left(\sum_j\xi_j^{-2k}\right)^{1/k}.
 \tag{LY18}
\]

The limit follows by bounding the sum above by
`xi_1^(-2k+2) sum_j xi_j^(-2)` and below by `xi_1^(-2k)`.
This monotonicity concerns the unnormalized zero. The variance
increases too, so it does not give monotonicity of `T_1` or `B`.

## 6. A fixed-degree one-copy sign gate

Suppose `V<=U` is a separately certified physical upper bound.
Choose a rational `s>0`, an even integer `m>=0`, and set

\[
 A_m(s)=\sum_{j=0}^m\frac{(-1)^j s^j}{(2j)!}E X^{2j},
 \qquad sU\le T^2.
 \tag{LY19}
\]

The even Taylor truncation of cosine is a global upper bound, so

\[
 E\cos(\sqrt s X)\le A_m(s).
 \tag{LY20}
\]

For clarity, if `C_m(x)=sum_(j=0)^m (-1)^j x^(2j)/(2j)!`, the
identity `(C_m-cos)''=-(C_(m-1)-cos)` and zero value/derivative at
zero inductively give the alternating global upper and lower bounds,
starting from `1-cos>=0`. Taylor's remainder and the inherited Ising
pairing bound give the uniform quantitative estimate

\[
 0\le A_m(s)-E\cos(\sqrt s X)
 \le\frac{E(\sqrt s X)^{2m+2}}{(2m+2)!}
 \le\frac{(sV/2)^{m+1}}{(m+1)!}
 \le\frac{(T^2/2)^{m+1}}{(m+1)!}.
 \tag{LY21}
\]

If a probability-positive physical moment relaxation proves

\[
 \boxed{A_m(s)\le0,}
 \tag{LY22}
\]

then the real continuous characteristic function, equal to one at
zero, has a zero in `(0,sqrt(s)]`. LY17 gives

\[
 \boxed{B\ge\frac{12}{(sV)^2}\ge\frac{12}{T^4}.}
 \tag{LY23}
\]

This objective is affine in **one-copy** moments. Source
normalization uses the separately certified `U`, rather than
inserting an unknown variance into the coefficients. For example,
take rational `U>0`, `s=6/U`, and `m=12`. Then

\[
 A_{12}(6/U)\le0\quad\Longrightarrow\quad B\ge1/3,
 \qquad
 \text{truncation error}\le\frac{3^{13}}{13!}<\frac1{3000}.
 \tag{LY24}
\]

The largest moment is degree 24, independent of source size. For
any prescribed source family, an actual characteristic value below
`-1/3000` at these frequencies is sufficient for the exact truncated
objective to be negative. A certificate additionally needs its finite
relaxation error paid. The spin support of these moments can still
grow with the source; a fixed moment order is not fixed computational
cost or a uniform convergence rate for the spatial hierarchy.

For even equal-spin sources there is another entirely rational
option: for `0<q<1`, LY8 gives

\[
 E\cos((\arcsin\sqrt q)X)=\sum_{k=0}^{N/2}(-q)^ke_k.
 \tag{LY25}
\]

This has no truncation error but requires moment order `N`. Its
nonpositive sign, together with `V<=U`, yields
`B>=12(1-q)^2/(U^2q^2)`, since
`arcsin(sqrt q)=arctan(sqrt(q/(1-q)))<=sqrt(q/(1-q))`.

Neither sign gate is necessary for non-Gaussianity with a strict
margin. For example, two independent equal spins give
`E cos(tX/sqrt V)=cos^2(t/sqrt2)>=0` and `B=1`; the zeros merely
touch zero. Thus a successful sign certificate is sufficient, but
failure of this target does not establish Gaussianity or rule out a
positive Binder induction by another method.

## 7. Transfer and the missing scale step

For one fixed source in two ordered physical free graphs, the
credited source-weighted FK coupling in
[free-volume-source-coupling.md](free-volume-source-coupling.md)
has `E(X_1-X_0)^2=delta=V_1-V_0`. Hence

\[
 |E\cos(hX_1)-E\cos(hX_0)|\le |h|\sqrt\delta.
 \tag{LY26}
\]

A finite free sign margin larger than this cost transfers to the
original state after fixed-support exhaustion, with the physical
variance upper bound used in LY23. This is an additional use of
the already credited coupling, not a new coupling construction.
It compares source laws; it does not fix a microscopic exterior or
overlap observation in the decoder.

First-zero monotonicity also allows a finite free upper bound on
`xi_1` to be transferred without a sign-margin comparison, but the
subsequent bound on `xi_1 sqrt(V_phys)` still needs the physical
variance. Neither method supplies that normalization for free.

An exact test of what remains is independent replication. For `q`
independent identical components and their summed source,
`F_q=F_1^q`, `V_q=qV_1`, and the raw first zero is unchanged.
Therefore `T_(1,q)=sqrt(q)T_(1,1)` and `B_q=B_1/q`. Coupling and
source monotonicity alone do not provide the needed speed of zero
motion relative to the variance. The criticality family FG6 in
[finite-scale-gates.md](finite-scale-gates.md) is already known and
retained; it is not replaced by the finite positive base or by the
new polynomial cuts.

The next substantive target is therefore either the actual
connected aggregation surplus of the companion note, or a uniform
sign/zero-window certificate on a declared growing source family
with physical normalization and a paid spatial relaxation error.
No all-scale Binder floor, fixed pure-power normalization, or
conformal covariance is proved here.

## 8. Finite evidence and source record

[lee-yang-source-certificate.py](lee-yang-source-certificate.py)
and its [rational report](lee-yang-source-certificate.json) check
the new coefficient identities on the eight-spin spectrum, the
four-root sum-of-squares identity, the exact deduction LY5 from
the frozen PA report, and the degree-24 gate's rational coefficients
and truncation margin. They do **not** execute an original-model
sign-gate LP, recheck the Lee–Yang theorem, or rerun a previous
partition calculation.

* **[LY]** J. Borcea and P. Brändén, [Lee-Yang Problems and the
  Geometry of Multivariate Polynomials, arXiv:0810.1007v1](https://arxiv.org/pdf/0810.1007),
  Theorem 1.1(a) and Section 3: primary statement and proof of the
  classical multivariate Lee–Yang theorem. The half-plane theorem
  is adopted; the finite-source specialization and cuts above are
  explained explicitly.
* **[DBF]** A. Deger, F. Brange and C. Flindt, [Lee-Yang theory,
  high cumulants, and large-deviation statistics of the magnetization
  in the Ising model, arXiv:2006.15125v2](https://arxiv.org/pdf/2006.15125),
  Section II A–B: the classical zero/cumulant correspondence. Its
  numerical estimates and finite-size assumptions are not inputs.
* [physical-defect-anchors.md](physical-defect-anchors.md), PA,
  and [physical-anchor-certificate.json](physical-anchor-certificate.json),
  saved at commit `61239c79148b4c5a4e86344b4dedbd4490bb458e`;
  the report's Git blob is `649ebb3a7f4bf01d2a8a6c45b237f79b89a4f73d`.
  The finite variance anchor and its analytic physical comparison
  are adopted without recomputation.
* [collective-transport.md](collective-transport.md), CT9 and its
  original pinned-spin/GHS attribution; LY3 is just weighted Jensen
  applied to that established identity. Session 3's pin-budget and
  pin-evolution results already distinguish this regression term
  from the macroscopically dominant nonlinear deficit.
* Camia–Jiang–Newman, [Monotonicity of Ursell functions in the
  Ising model](https://arxiv.org/html/2207.12247v2), Theorem 1,
  already adopted with repeated marks in PA. Only its exact
  ferromagnetic physical scope is used in LY18.
* The pairing moment bound in LY21 is the same inherited
  nonnegative-source Ising bound used in CM7–CM8 of
  [collar-moment-stability.md](collar-moment-stability.md).

The product representation, Newton inequalities, and relation of
Lee–Yang zeros to cumulants are classical. The contribution recorded
here is their physical finite-certificate use, the stronger inherited
base deduction, and the explicit one-copy gate with its paid error
and limitations. No literature priority is claimed.
