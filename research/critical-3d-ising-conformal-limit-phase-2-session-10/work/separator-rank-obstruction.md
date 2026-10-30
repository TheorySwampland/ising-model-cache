# Critical separators require a growing number of slow channels

Date: 2026-10-29 (America/Los_Angeles). Read baseline:
`main@be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1`.
The full ENTRY was reread. This is new exploration beyond
[SA](separator-scale-analysis.md)'s largest-angle obstruction.
Its critical comparison inputs are inherited at their stated
scopes; no unchanged checker was rerun.

## 1. Result: the obstruction is not confined to one mode

Split the original critical cube
`Lambda_R={-R+1,...,R}^3` into its central halves A_R and B_R,
retaining every original nearest-neighbor bond. At any fixed
actual exterior record tau, let

\[
 c_1(R,\tau)\ge c_2(R,\tau)\ge\cdots\ge0
 \tag{RK1}
\]

be the canonical correlations between the complete records in
the two halves, with constants removed. These are singular values
of conditional expectation from one centered record space to the
other, not correlation eigenvalues of independently free children.

The new conclusion is

\[
 \boxed{\quad
 \text{For every fixed }N\ge1,\qquad
       \lim_{R\to\infty}\inf_\tau c_N(R,\tau)=1.
 \quad}
 \tag{RK2}
\]

The same statement holds in growing free parent cubes. It assumes
neither the requested critical exponent nor a scaling limit.
SA proves the case N=1. Here separated translated planar probes
give an N-dimensional space of approximately common functions,
and a min-max argument keeps all N directions.

Consequently a bounded number of complete-child sweeps, even
supplemented by an arbitrary correction of fixed operator rank,
cannot have uniform error below one at growing scale. The
canonical conditional-expectation operator between infinite
critical half-space records has essential norm one: it cannot
be approximated in operator norm by finite-rank operators.

The restriction concerns a finite-dimensional **span of functions**.
It is not a restriction on the number of arbitrary coarse
variables. One coarse variable with a growing number of values
can carry a growing-dimensional function space. Source-specific
capture and overlapping update geometries remain separate options.

## 2. Reused original critical inputs

Use the notation and proven inputs of SA3, SA11, SA13--SA14:

\[
 B_n=1+\sum_{k=1}^n kG(ke_1),\qquad B_n\ge c\sqrt n
                         \quad\text{eventually},
\]
\[
 V_L=\operatorname{Var}_{\mu_c}
       \left(\sum_{z\in Q_L}\sigma_{(0,z)}\right)
           \ge L^2B_{\lfloor L/2\rfloor},
\]
\[
 \operatorname{Var}_{\mu_c}
 \left(\sum_z a_z[\sigma_{(0,z)}-\sigma_{(h,z)}]\right)
          \le2C_{\rm IR}h\sum_z a_z^2.
 \tag{RK3}
\]

Here Q_L is an L by L tangent square, h is a positive integer,
and the last bound holds for every finitely supported real
tangent weight a. The weighted-susceptibility lower growth
comes from Duminil-Copin--Panis and MMS; the contrast estimate
comes from infrared Gaussian domination and the normal Fejer
integral. No constants are numerically estimated here.

Critical uniqueness gives

\[
 m_+(d)=E_{[-d,d]^3,\beta_c}^{+}\sigma_0\downarrow0.
 \tag{RK4}
\]

A useful additional consequence is a direct uniform decorrelation
bound. If `||x-y||_infinity>s`, condition on the exterior of the
radius-s cube around x. The spin at y is exterior measurable,
while attractiveness bounds the conditional mean at x between
`-m_+(s)` and `m_+(s)`. Therefore

\[
             0\le G(y-x)\le m_+(s).
 \tag{RK5}
\]

This requires no quantitative rate of clustering and no
replacement of the exterior by independent spins.

## 3. A matrix of separated planar probes

Choose N pairwise disjoint translates `Q_L+z_i` in the tangent
plane, with the distance between every pair of their sites
greater than s in the infinity norm. Let

\[
 U_i=\sum_{z\in Q_L+z_i}\sigma_{(0,z)},\qquad
 W_i=\sum_{z\in Q_L+z_i}\sigma_{(h,z)},\qquad
 B=B_{\lfloor L/2\rfloor},\quad \rho=m_+(s).
 \tag{RK6}
\]

In the original infinite law, the covariance matrix A of the
U_i has diagonal V_L. By RK5 its off-diagonal entries are at
most `L^4 rho`. Gershgorin's bound, or direct expansion using
`2|a_i a_j|<=a_i^2+a_j^2`, gives

\[
 A\succeq[V_L-(N-1)L^4\rho]I_N.
 \tag{RK7}
\]

The N normal contrasts share one exact infrared estimate. Since
the tangent patches are disjoint, apply RK3 to
`a_z=sum_i a_i 1_(Q_L+z_i)(z)`:

\[
 \operatorname{Var}_{\mu_c}
    \left(\sum_i a_i(U_i-W_i)\right)
            \le2C_{\rm IR}hL^2\sum_i a_i^2.
 \tag{RK8}
\]

There is no extra factor N in this infinite-law contrast bound.
Bounding each contrast separately by Cauchy--Schwarz would lose
this useful matrix control.

### Uniform transfer to the original conditional parent

Place every site in the two patch collections at depth at least
d from the parent boundary, and set `m=m_+(d)`. For each exterior
record tau, center every probe using its own actual conditional
mean. The same extremal coupling as SA17 gives

`|E_tau sigma_x|<=m` and
`|E_tau(sigma_x sigma_y)-G(y-x)|<=4m`.

Every entry of the conditional covariance matrix A_tau therefore
differs from its infinite-law counterpart by at most `5mL^4`.
For the contrast combination, its coefficient l1 norm is
`2L^2 sum_i|a_i|`; its conditional variance is at most its
uncentered second moment. Applying the raw pair-moment error and
`(sum_i|a_i|)^2<=N sum_i a_i^2` yields

\[
 \begin{split}
 A_\tau&\succeq L^2D_N I_N,\\
 D_N&=B-(N-1)L^2\rho-5NL^2m,\\
 \operatorname{Var}_\tau\left(\sum_i a_i(U_i-W_i)\right)
       &\le L^2 E_N\sum_i a_i^2,\\
 E_N&=2C_{\rm IR}h+16NL^2m.
 \end{split}
 \tag{RK9}
\]

All constants are uniform over tau. Products of spins need not be
increasing for this comparison: their absolute change under the
extremal coupling is paid directly, as in SA17. Centering the
contrast can only reduce the raw second-moment upper bound.

## 4. The min-max passage and explicit sufficient geometry

Let `T_tau` be conditional expectation from centered functions
of the A-half to centered functions of the B-half. Consider
`f_a=sum_i a_i(U_i-E_tau U_i)`. The corresponding
`g_a=sum_i a_i(W_i-E_tau W_i)` belongs to the target record
space, so orthogonal projection and RK9 imply

\[
 \begin{split}
 \|f_a-T_\tau f_a\|^2
     &\le\|f_a-g_a\|^2
       \le L^2E_N|a|^2,\\
 \|f_a\|^2&\ge L^2D_N|a|^2.
 \end{split}
 \tag{RK10}
\]

When `D_N>0`, the f_a form an N-dimensional space. If also
`E_N<D_N`, every vector in it obeys

\[
 \|T_\tau f_a\|^2
       \ge(1-E_N/D_N)\|f_a\|^2.
\]

The finite min-max principle for `T_tau^* T_tau` now gives

\[
 \boxed{\quad c_N(R,\tau)^2\ge1-\frac{E_N}{D_N}.\quad}
 \tag{RK11}
\]

This also follows without naming a spectral theorem: any
subspace of codimension at most N-1 intersects the span of the
f_a, where the displayed norm bound holds.

For a prescribed `0<delta<1` and fixed N, set h=1 and choose L
large enough that

\[
 B\ge\frac{8C_{\rm IR}h}{\delta}.
 \tag{RK12}
\]

Choose s and d, in that order, using critical uniqueness so that

\[
 (N-1)L^2m_+(s)\le B/4,\qquad
 m_+(d)\le\frac{\delta B}{64NL^2}.
 \tag{RK13}
\]

For N=1 the first condition is empty. These choices give

\[
 D_N\ge(3/4-5\delta/64)B\ge43B/64>B/2,
 \qquad E_N\le\delta B/2,
 \tag{RK14}
\]

hence `c_N^2>=1-delta`. The patches can be placed along one
tangent coordinate with step `L+s+1`. For example,
`R>=N(L+s+1)+d+h+2` is sufficient to fit them at the stated
depth. All sufficiently large parents therefore obey the same
lower bound for every exterior record. Letting delta decrease
proves RK2. Free parent laws are between the same extremal laws
and satisfy the identical argument.

The order of choices is fixed: first N and delta, then L, then
separation and depth, then the parent. No rate in parent size R
is obtained. In particular this does not prove a surface-order
count of slow modes, a critical mixing exponent, or a prescribed
growth rate for the rank that must be retained.

The missing boundary rate is a substantive input, rather than a
constant suppressed by this proof. The discussion after Theorem
1.12 of [van Engelenburg--Garban--Panis--Severo, 2025](https://arxiv.org/html/2510.23423v1)
explicitly lists polynomial upper decay of the three-dimensional
wired one-arm probability, equivalently this plus-boundary
magnetization, as open at the time of that paper. No such
quantitative premise is imported here.

## 5. Finite-rank corrections cannot repair bounded sweeps

At a fixed exterior record, let P_A and P_B resample the complete
children, and let P resample the whole parent. On the centered
conditional space put `E=P_A-P`, `F=P_B-P`, `K=EFE`. The
nonzero eigenvalues of K are `c_j^2`, with multiplicity.
For `Q_k=(P_B P_A)^k-P`, projection algebra gives

\[
 Q_k=FEK^{k-1},\qquad Q_k^*Q_k=K^{2k-1}.
 \tag{RK15}
\]

Thus the complete nonzero singular-value list of Q_k is
`c_j^(2k-1)`. SA23 records only its largest member. For every
integer r smaller than the available record dimension,

\[
 \boxed{\quad
 \inf_{\operatorname{rank}Z\le r}\|Q_k-Z\|_{2\to2}
                    =c_{r+1}(R,\tau)^{2k-1}.
 \quad}
 \tag{RK16}
\]

For completeness, the lower bound follows because the kernel
of Z meets the first r+1 right singular directions in a nonzero
vector. On this vector Q_k has norm at least its (r+1)-st
singular value. Keeping exactly the first r singular components
attains the upper bound. The correction is allowed to depend on
the entire exterior record, and need not be a Markov operator;
this makes the permitted correction class more generous.

Together with RK2, for every fixed r and k,

\[
 \boxed{\quad
 \lim_{R\to\infty}\inf_\tau
       \inf_{\operatorname{rank}Z\le r}\|Q_k-Z\|=1.
 \quad}
 \tag{RK17}
\]

At a finite geometry satisfying RK11 with N=r+1, the same
error is at least `(1-E_N/D_N)^(k-1/2)`. This is a computable
symbolic interface once actual lower bounds on B and upper
bounds on the two magnetization moduli are supplied.

This rules out correcting a bounded-sweep operator by a fixed
number of scalar feature channels in operator norm. It also
rules out a fixed-rank residual correction represented by fixed
finite-alphabet coarse records. It does not rule out one coarse
record whose state space grows, overlapping blocks that change
the operator, or a small residual for a particular source with
little weight on the obstructing directions.

## 6. The infinite half-space operator has essential norm one

Let H_- and H_+ be the centered L2 spaces generated by the
original critical spin records in `x_1<=0` and `x_1>=h`, for
any fixed finite gap h>=1. Define
`T_infinity:H_- -> H_+` by conditional expectation.

The infinite-law version of RK7--RK10 has m=0. For any N and
delta, choose L so that B is large, then separate the N patches
until `(N-1)L^2rho<=B/4`. Their source span has dimension N
and satisfies `||T_infinity f||^2>=(1-delta)||f||^2`.
For any operator Z of rank less than N there is a nonzero
vector in that span with Zf=0. Therefore

\[
 \|T_\infty-Z\|\ge\sqrt{1-\delta}.
\]

Since N can exceed any fixed rank and delta is arbitrary,

\[
 \boxed{\quad
 \inf_{\operatorname{rank}Z<N}\|T_\infty-Z\|=1
       \quad(N\ge1),\qquad \|T_\infty\|_{\rm ess}=1.
 \quad}
 \tag{RK18}
\]

The upper bound uses conditional-expectation contraction. Compact
operators are norm limits of finite-rank operators on a Hilbert
space, which proves the essential-norm statement. This does not
assert a nonconstant function that is exactly measurable in both
records, or an eigenfunction with eigenvalue one. Approximate
common directions already obstruct compact approximation.

## 7. New finite execution: two independent channels in a ladder

The new finite graph is the original free nearest-neighbor
rectangle `{0,1} x {0,1,2,3} x {0}`. Label one row 0,1,2,3
and the other 4,5,6,7, with ten physical bonds: six within-row
edges and four rungs. Both rows retain their **joined** physical
marginals. Define

\[
 U_1=\sigma_0+\sigma_1,\quad U_2=\sigma_2+\sigma_3,
 \qquad W_1=\sigma_4+\sigma_5,\quad W_2=\sigma_6+\sigma_7.
 \tag{RK19}
\]

Let `A_ij=E(U_iU_j)=E(W_iW_j)` and `C_ij=E(U_iW_j)`.
The row and longitudinal reflections give

\[
 A=\begin{pmatrix}a&b\\b&a\end{pmatrix},\qquad
 C=\begin{pmatrix}u&v\\v&u\end{pmatrix}.
 \tag{RK20}
\]

The high-temperature sum over all 1,024 edge subsets has
normalizer polynomial

\[
                    Z_0(t)=1+3t^4+2t^6+2t^8.
 \tag{RK21}
\]

The numerator of each two-point function sums subsets with the
specified two-site odd boundary. This gives exact integer
polynomials for every entry of A and C with common denominator
Z_0. The saved record contains these polynomials in full.

On `2043/10000<=t<=1/4`, four new degree-10 Bernstein
certificates prove positivity of the two variance numerators
`a+b`, `a-b` and the two margin numerators

\[
                         5(u\pm v)-(a\pm b)>0.
 \tag{RK22}
\]

The denominator Z_0 is positive. Thus `C>A/5` in their common
two-dimensional eigenbasis and both linear canonical
correlations exceed 1/5. Projection onto the complete opposite
record can only increase the explained norm relative to
projection onto its two-dimensional linear span. Min-max gives

\[
 \boxed{\quad c_2>1/5,\qquad
       \inf_{\operatorname{rank}Z\le1}\|Q_k-Z\|
                              >(1/5)^{2k-1}.\quad}
 \tag{RK23}
\]

These statements hold throughout the entire coupling enclosure,
not only at sampled values. The ladder is a new finite example
of a matrix lower gate with more than one retained direction.
Its modest finite constants are not used to prove the critical
rank divergence, which follows analytically from RK3--RK14.

The new [checker](separator-rank-certificate.py) and
[record](separator-rank-certificate.json) passed. From the unit:

```sh
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/separator-rank-certificate.py
```

No previous checker is imported. The finite gate uses a new
high-temperature edge-subset enumeration and exact rational
interval conversion. The checker does not replace unknown
critical constants by fitted values.

## 8. Consequence for the research route

The separator remedy must allow a growing function space, a
growing number of sweeps, a different update geometry, or
source-specific control. Removing one magnetization-like mode,
or any fixed list of modes, cannot give an all-observable
uniform bound for these original central splits. Even a
correction chosen separately and optimally for each exterior
record is covered by RK17.

The statement gives no lower bound on the slow-mode weight of
the desired positive critical source. That is the separate target
in [source-separator-capture.md](source-separator-capture.md).
It also leaves the exterior-predictable variance in BC31
unchanged. A large space of slow modes and the exterior plateau
are distinct costs; neither result is a Binder floor or a
conformal-limit theorem.

Sources and dependency boundaries:

- [SA](separator-scale-analysis.md), SA3--SA20: the adopted
  critical weighted-susceptibility growth, all-weight normal
  contrast bound, extremal boundary comparison and absence
  of a claimed rate in parent size. RK5, the multi-probe matrix
  bound and the min-max conclusions are new here.
- [BC](block-capture-hierarchy.md), BC17--BC24: the actual
  conditional projection experiment and recursion. RK15--RK17
  resolve its entire finite singular-value list rather than
  only the top norm.
- H. Duminil-Copin and C. Panis,
  [arXiv:2404.05700v1](https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf),
  Theorem 1.3 and MMS footnote 1, as used in SA's derivation
  of B growth.
- M. Aizenman, H. Duminil-Copin and V. Sidoravicius,
  [Random Currents and Continuity of Ising Model's Spontaneous Magnetization](https://www.unige.ch/~duminil/publi/Ising3d.pdf),
  Proposition 1.3, Corollary 1.5 and Appendix B, Proposition B.1,
  as used in SA for Gaussian domination and critical uniqueness.
- D. van Engelenburg, C. Garban, R. Panis and F. Severo,
  [One-arm exponents of the high-dimensional Ising model, arXiv:2510.23423v1](https://arxiv.org/html/2510.23423v1),
  equation (1.7) and the discussion after Theorem 1.12: used
  only to document the boundary-rate limitation; no theorem
  from its high-dimensional regime is transferred to dimension three.
