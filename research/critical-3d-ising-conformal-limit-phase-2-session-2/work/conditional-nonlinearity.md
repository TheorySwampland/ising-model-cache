# A positive pinned-spin diagnostic for continuum nonlinearity

Date: 2026-10-27 (America/Los_Angeles). Exploration from main
5e7de51cf399f88fe37e7fe1cbe8df2a60bc04ef. The model and free critical
infinite-volume state are exactly those in input/problem.md.

## 1. Outcome and the useful distinction of inputs

For a nonnegative summable source w=(w_i), put
\[
X=\sum_iw_i\sigma_i,\qquad
v=E X^2,\qquad c_i=E[X\sigma_i].
\tag{CN1}
\]
All expectations without a subscript are in the zero-field critical
free state. Define the two nonnegative quantities
\[
\mathcal R(w)=2\sum_i w_i c_i^3,\qquad
\mathcal K(w)=\sum_iw_i
 \bigl[-\kappa_3(X\mid\sigma_i=+1)\bigr].
\tag{CN2}
\]
The exact identity is
\[
\boxed{-\kappa_4(X)=\mathcal R(w)+\mathcal K(w).}
\tag{CN3}
\]
Positivity of the second term uses ordinary GHS for the Ising model with
one spin pinned plus. It does not use the adopted signed Loewner
comparison from the frozen research units.

For w_i=b_a psi(ai), psi>=0 a fixed Schwartz function, suppose b_a->0
and v_a is uniformly bounded. Then the first term vanishes:
\[
\boxed{
0\le\mathcal R_a(\psi)
\le 2v_a e^{t^2v_a}
       \frac{M(t b_a\|\psi\|_\infty)^2}{t^2}
\longrightarrow0
\quad(t>0\text{ fixed}).
}
\tag{CN4}
\]
Here M is the actual homogeneous critical magnetization. Consequently,
along any actual field sequence with convergence of the fourth moment,
\[
\boxed{
\mathcal K_a(\psi)\longrightarrow
-\kappa_4(\Phi(\psi)).
}
\tag{CN5}
\]
This applies both at pressure normalization and at a supplied bounded
variance normalization. At pressure normalization the more explicit
bound is
\[
\mathcal R_a(\psi)
\le C_\psi \left(\frac{a^3}{b_a}\right)^2
=o(1),\qquad b_a=P^{-1}(a^3).
\tag{CN6}
\]

There is a sharp diagnostic of the full field law: for an actual
moment-convergent pressure tangent, the limiting field is Gaussian if
and only if K_a(psi)->0 for every nonnegative compact smooth psi.
Thus any non-Gaussian tangent must retain a positive integrated
single-pin third-cumulant budget. This result identifies the positive
microscopic quantity that would need a lower bound. It does not
establish such a lower bound for the actual model.

An optional finite-source version in Section 6 uses the new
[collective-response.md](collective-response.md) and its explicitly
adopted signed covariance comparison. The main scalar conclusions
(CN3)--(CN6) need only spin flip, GKS, ordinary GHS, critical
magnetization continuity, and the named Lee--Yang inequality for the
Gaussianity criterion.

## 2. The exact positive decomposition

First use finitely many source sites; absolute summability later gives
the fixed-source infinite version. Spin flip gives P(sigma_i=+)=1/2.
For every integrable A,
\[
E[A\mid\sigma_i=+]=E[A(1+\sigma_i)].
\tag{CN7}
\]
In particular,
\[
E[X\mid\sigma_i=+]=c_i,\quad
E[X^2\mid\sigma_i=+]=v,\quad
E[X^3\mid\sigma_i=+]=E[X^3\sigma_i].
\]
The conditional third cumulant therefore equals
\[
\kappa_3(X\mid\sigma_i=+)
=E[X^3\sigma_i]-3v c_i+2c_i^3.
\tag{CN8}
\]
Multiply by w_i and sum. The exact identities
\[
\sum_iw_i E[X^3\sigma_i]=E X^4,\qquad
\sum_iw_i c_i=v
\tag{CN9}
\]
give
\[
\sum_iw_i\kappa_3(X\mid\sigma_i=+)
=\kappa_4(X)+2\sum_iw_i c_i^3.
\]
This proves (CN3).

GKS gives c_i>=0. Conditioning a finite zero-field free Ising system on
sigma_i=+ removes that spin and produces nonnegative fields beta_c
on its neighbors, with all remaining pair couplings ferromagnetic.
The source weights on the remaining spins are nonnegative. GHS
therefore gives
\[
\kappa_3(X\mid\sigma_i=+)\le0.
\tag{CN10}
\]
The fixed contribution w_i is irrelevant to a cumulant of order three.
Pass finite free boxes to the prescribed infinite state, then truncate
the source. At a fixed mesh a Schwartz source is absolutely summable,
so all required random variables are bounded by sum_i w_i and
dominated convergence is immediate. This proves positivity and the
identity for the stated infinite sources.

The ordinary Ising pairing inequality and Jensen's inequality also
give
\[
v^2\le E X^4\le3v^2,\qquad
0\le\mathcal R(w),\mathcal K(w)\le-\kappa_4(X)\le2v^2.
\tag{CN11}
\]
Thus K is an actual nonnegative finite budget, with no cancellation
between pins required for its upper bound.

## 3. Why the one-spin regression term disappears

Let Z(t)=E exp(tX) and use the source tilt with density exp(tX)/Z(t).
Because the weights are nonnegative, GKS and spin flip give
\[
E[\sigma_i X^{2m}]=0,\qquad
E[\sigma_i X^{2m+1}]\ge0.
\]
The absolutely convergent exponential series therefore implies
\[
t c_i\le E[\sigma_i e^{tX}]
       =Z(t)m_i(t)\qquad(t>0),
\tag{CN12}
\]
where m_i(t) is the tilted magnetization.

The source field at every site is at most t b_a||psi||_infinity.
Ferromagnetic field monotonicity, first in finite boxes and then in
the limit, gives
\[
0\le m_i(t)\le M(t b_a\|\psi\|_\infty).
\tag{CN13}
\]
This comparison concerns the actual locally tilted infinite free law.
It does not identify the local tilt with a homogeneous-field
thermodynamic experiment.

GHS along a nonnegative source implies
\[
F'''(t)\le0,\qquad F(t)=\log Z(t),\quad t\ge0.
\]
Since F(0)=F'(0)=0 and F''(0)=v,
\[
Z(t)\le e^{t^2v/2}.
\tag{CN14}
\]
Equations (CN12)--(CN14), uniformly in i, yield
\[
c_i\le t^{-1}e^{t^2v_a/2}
 M(t b_a\|\psi\|_\infty).
\]
Finally use (CN9):
\[
\mathcal R_a
=2\sum_iw_i c_i^3
\le2(\sup_i c_i)^2\sum_iw_i c_i
=2v_a(\sup_i c_i)^2.
\tag{CN15}
\]
This proves (CN4). Critical continuity M(h)->0 and b_a->0 pay its
vanishing. No spatial infrared estimate, critical exponent, or
hypothesis on boundary load is required.

### Pressure-scale rate in terms of the actual normalizer

At b_a=P^{-1}(a^3), the source bound gives a uniform v_a upper bound.
GHS/convexity give, for every fixed C>0,
\[
M(Cb_a)\le \frac{2P(Cb_a)}{Cb_a}
\le C' \frac{P(b_a)}{b_a}
=C'\frac{a^3}{b_a}.
\tag{CN16}
\]
The pressure-ratio bound in the middle is the existing elementary
comparison by max(C,C^2). Since
\[
P(h)/h=\frac1h\int_0^hM(u)\,du\longrightarrow0,
\]
(CN6) follows. It is a rate expressed through the actual pressure
normalizer, not an asserted positive power of a.

## 4. A Gaussianity criterion using only positive single-pin budgets

Consider a mesh sequence on which the actual fields have a
moment-convergent tangent Phi. For pressure tangents, convergence of
all moments and fixed real-source exponential moments has already
been paid. For every fixed nonnegative compact smooth psi, the
finite-mesh Lee--Yang product inequality recorded in
[pressure-scaling.md](pressure-scaling.md) gives
\[
\frac{v_a t^2}{2}+\frac{\kappa_{4,a}t^4}{24}
\le F_a(t)\le\frac{v_a t^2}{2}
\qquad(t\in\mathbb R).
\tag{CN17}
\]
The upper bound is (CN14); spin flip extends it to negative t.
The lower bound follows termwise from log(1+y)>=y-y^2/2 in the
finite-source Lee--Yang product. Source truncation supplies the
Schwartz version. No continuum zero-product passage is used.

Taking the tangent limit gives the same inequality for Phi(psi).
In particular,
\[
\kappa_4(\Phi(\psi))=0
\quad\Longleftrightarrow\quad
\Phi(\psi)\text{ is centered Gaussian, possibly zero}.
\tag{CN18}
\]
The forward implication follows because the two sides of (CN17)
coincide. The converse is immediate.

If K_a(psi)->0 for all nonnegative compact psi, (CN5) and (CN18)
make all those one-dimensional marginals Gaussian. To obtain the
whole field statement, take nonnegative compact psi_1,...,psi_m.
Every combination with positive coefficients is again nonnegative,
and its log moment-generating function is quadratic. The joint log
moment-generating function is analytic near zero by the established
uniform exponential bounds. Its cumulant polynomials vanish in the
positive coefficient orthant and hence identically. The vector is
jointly Gaussian.

Any real compact smooth test f can be written as
(f+A eta)-A eta with eta compact smooth and nonnegative, eta>=1 on
supp(f), and A>=||f||_infinity. Both summands are nonnegative.
The Gaussian joint-vector conclusion therefore covers arbitrary
compact test vectors. Density of compact smooth tests in Schwartz
space and continuity of the field extend it to all Schwartz tests.

Conversely a Gaussian field has zero fourth cumulant on every psi,
and (CN5) gives K_a(psi)->0. Therefore
\[
\boxed{
\Phi\text{ is Gaussian}
\quad\Longleftrightarrow\quad
\lim_a\mathcal K_a(\psi)=0
\ \text{for every }\psi\in C_c^\infty,\ \psi\ge0,
}
\tag{CN19}
\]
where a runs along the chosen actual tangent sequence.

The criterion distinguishes Gaussianity of the whole field from
one particular Gaussian smear. It also includes the zero tangent,
so it does not solve noncollapse.

## 5. Quantitative budget under a supplied subquadratic tangent

Suppose an actual pressure tangent has a nonnegative compact smear
with variance v>=v_*>0 and the source envelope
\[
F(t)\le A|t|+B|t|^p,\qquad 1<p<2.
\tag{CN20}
\]
This is the envelope available on the record scales; its nonzero
variance remains an additional input.

Choose
\[
T\ge\max\{1,\ 8A/v_*,\ (8B/v_*)^{1/(2-p)}\}.
\tag{CN21}
\]
Then F(T)<=v_*T^2/4. Combining with (CN17) gives
\[
-\kappa_4(\Phi(\psi))
\ge\frac{6v}{T^2}\ge\frac{6v_*}{T^2}.
\]
Consequently the actual positive pinned budget satisfies
\[
\boxed{
\lim_a\sum_i b_a\psi(ai)
 [-\kappa_3(X_a\mid\sigma_i=+)]
\ge \frac{6v_*}{T^2}>0.
}
\tag{CN22}
\]
The previous scalar Lee--Yang argument is thus realized by an
explicit positive sum of actual one-pin nonlinear responses. No
independent assumptions on a replica geometry or transformed
Hamiltonian appear.

A lower bound of the form (CN22) without first assuming v_*>0 is
not proved. Conversely a positive liminf of K_a, together with the
existing upper source budget, forces a positive variance liminf
by K_a<=2v_a^2, and forces every tangent to be non-Gaussian. Thus
a positive single-pin third-cumulant budget would pay both
noncollapse and non-Gaussianity at the chosen normalization.

## 6. Finite-source Gaussian deficit and conditional covariance response

This section adopts the signed conditional covariance comparison
explicitly sourced in [collective-response.md](collective-response.md).
It is unnecessary for Sections 2--5.

Use that note's local-source notation with f=psi:
\[
-\partial_t\operatorname{Var}_{a,t,\psi}(X_a)
=A_{a,\psi}(t;\psi,\psi)+Q_{a,\psi}(t;\psi,\psi).
\tag{CN23}
\]
Both terms are nonnegative for t>=0 under its adopted comparison.
A is the one-spin regression contribution; Q is the sum of
source-weighted conditional variance differences. Explicitly,
\[
A_a(t)=\sum_iw_i\frac{2m_i(t)}{v_i(t)}
           \operatorname{Cov}_t(X_a,\sigma_i)^2,
\]
\[
Q_a(t)=\sum_iw_i\frac{v_i(t)}2
\{\operatorname{Var}_t(X_a\mid\sigma_i=-)
 -\operatorname{Var}_t(X_a\mid\sigma_i=+)\}.
\tag{CN24}
\]
Here v_i(t)=1-m_i(t)^2.

Integrating (CN23) three times, with F_a(0)=F_a'(0)=0 and
F_a''(0)=v_a, gives the exact relation
\[
\frac12v_aT^2-F_a(T)
=\frac12\int_0^T(T-s)^2[A_a(s)+Q_a(s)]\,ds.
\tag{CN25}
\]
The companion note proves integral_0^T A_a(s)ds=O_T(a^(1/2))
for every fixed smooth source at actual pressure normalization.
Hence
\[
\boxed{
\frac12\int_0^T(T-s)^2Q_a(s)\,ds
=\frac12v_aT^2-F_a(T)+O_T(a^{1/2}).
}
\tag{CN26}
\]
The exact error in replacing the full deficit by the Q integral is
nonnegative and at most a constant times a^(1/2). Along an actual
tangent sequence the limit is
\[
\frac12vT^2-\log E e^{T\Phi(\psi)}.
\tag{CN27}
\]
Thus a finite-source Gaussian deficit is a positive weighted
single-pin conditional-variance budget. Under (CN20)--(CN21),
this limit is at least v_*T^2/4.

At zero source the relation to the preceding pin formula is exact:
global spin flip gives Q_a(0)=0 and
\[
Q_a'(0)=-\sum_iw_i\kappa_3(X_a\mid\sigma_i=+)
       =\mathcal K_a(\psi),\qquad
A_a'(0)=2\sum_iw_i c_i^3=\mathcal R_a(\psi).
\tag{CN28}
\]
To verify the first identity, differentiate the two conditional
variances. Their derivatives at zero are opposite conditional
third cumulants by spin flip, and v_i'(0)=0. This is also an
independent check of (CN3) directly from F_a''''(0).

Equation (CN5) proves convergence of this derivative using the exact
moment decomposition; it does not interchange differentiation
with the real-axis O(a^(1/2)) estimate.

## 7. Constructive interpretation and next estimate

A plus pin changes only a finite microscopic neighborhood in the
Gibbs specification. Nevertheless the source X_a extends over
macroscopic distances, so its conditional third cumulant can
contain long-range collective information. Each pin's mean
influence tends to zero by (CN12)--(CN15); their weighted nonlinear
response can still add up to a nonzero fourth cumulant.

The multi-stage source stability in
[retained-flow.md](retained-flow.md) controls errors produced by
eliminating conditionally centered source directions. It does not
bound K_a away from zero. The present formula locates the surviving
nonlinearity in an actual positive observable and avoids inferring
it from a bubble sum or a fourth cumulant of an auxiliary residual.

The next model estimate would be a scale-uniform positive lower
bound for K_a on some fixed nonnegative compact psi, or on a
sufficient family of pressure-good scales. No such estimate is
claimed. Fixed pure-power amplitude, full-mesh field uniqueness
and special conformal covariance remain open.

## Source and dependency ledger

* Ordinary GKS, GHS and critical continuity: the original-model
  inputs already sourced in source-growth.md and
  conditional-fluctuation.md. The plus-pin reduction above keeps
  their fields nonnegative.
* Finite-source Lee--Yang lower bound: pressure-scaling.md,
  LY1--LY4. It is used only at finite mesh before moment passage.
* (CN3), (CN4), (CN15), (CN19), (CN22): direct deductions here.
  The main scalar diagnostic uses no unpublicized signed
  covariance theorem or frozen continuum symmetry theorem.
* (CN23)--(CN27): collective-response.md, with its explicit
  signed covariance input and local-source regression estimate.

This note records an exploratory derivation, not a claim of
independent review, formal verification, or literature novelty.

