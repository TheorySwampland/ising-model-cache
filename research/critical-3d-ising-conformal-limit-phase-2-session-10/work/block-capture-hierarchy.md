# Ordered block capture: a sharp work budget and a paid growing hierarchy

Date: 2026-10-29 (America/Los_Angeles). Read baseline:
`main@e476d31912218c7b6f626411a95fdb46ad755a39`.
The complete unit ENTRY and the relevant BP/LR/NF/MC notes were read.
This is an author derivation with a new exact separator computation.
No earlier checker or spin partition sum was rerun. The general
projection arguments below are proved explicitly; no new dynamical
scaling assumption is imported.

## 1. Results and the remaining exterior plateau

There are three distinct advances.

1. **Arbitrary ordered nonlinear block scans have a paid work budget.**
   This covers products of conditional projections, rather than only
   NF's self-adjoint continuous-time flow or MC's scalar Krylov family.
   If a scan captures fraction `1-rho` of the original source variance,
   the sum of its block-update costs, each evaluated on the **original
   source in the original law**, must be at least
   \[
      \frac{1-\sqrt\rho}{1+\sqrt\rho}\,s.
      \tag{BC1}
   \]
   Nonlinear intermediate observables, arbitrary update order and
   arbitrarily many updates outside the source are allowed. The simpler
   upper bound `capture <= 4 times original cost` has sharp constant
   four even among zero-field two-spin Ising examples, when the coupling
   is allowed to tend to infinity. This sharpness statement is not about
   the present critical-coupling interval.

2. **The conditional projector has an explicit growing implementation.**
   For an original side-`L=2^n` cube and every exterior spin record, a
   deterministic word of original single-site heat-bath updates
   approximates full interior conditional expectation in `L^2` operator
   norm to error at most `1/6`, using no more than
   \[
      \boxed{\quad
      W_L\le L^6\,5^{(7/3)(L^2-1)}.
      \quad}
      \tag{BC2}
   \]
   A sharper product bound below has leading logarithm
   `(7/3) log(5/3) L^2`. All recursive child errors and update costs are
   paid. This is a surface-order exponential construction, rather than
   an unquantified full conditional Poisson solve.

3. **A finite nonlinear separator gate is executed.** Two original free
   eight-spin cubes joined by all four facing bonds form the original
   free `2 x 2 x 4` prism. Its exact 16-state face kernel has Dobrushin
   coefficient strictly below `1/2` throughout
   `2043/10000 <= tanh(beta) <= 1/4`. Consequently two ordered
   two-child heat-bath sweeps leave at most `1/64` of the variance of
   **every centered observable of that free prism**. This includes all
   nonlinear observables. The new proof uses the saved PG child face
   moments and 18 degree-32 Bernstein certificates covering all 120
   unordered face-row pairs. No 16-spin sum is performed.

The second result does **not** prove that the actual exterior-predictable
variance is small. If
`m=E(S|outside Lambda)`, `s=E S^2` and `q=E m^2`, its trial leaves at most
\[
        q+\frac1{36}(s-q).
        \tag{BC3}
\]
The `1/36` is the error on the conditionally centered source `S-m`;
the exterior component remains exactly fixed. In the finite free-prism
result the whole graph is updated and a centered source has `q=0`.
These two scopes must not be interchanged. Original growing-collar
capture, an all-scale Binder floor and the complete conformal-limit
proposition remain open.

## 2. A positive ledger for a completely ordered scan

Work in the original critical infinite-volume free state, or first in
an original finite ambient free graph. Let Lambda be a finite update
domain containing the source support. All conditional kernels use
their actual neighbors and the unchanged exterior record. Let
\[
 P=E(\,\cdot\mid\sigma_{\Lambda^c}),\qquad
 P_B=E(\,\cdot\mid\sigma_{B^c}),\quad B\subset\Lambda.
 \tag{BC4}
\]
These are orthogonal projections on the actual `L^2(mu)` space and
`PP_B=P_BP=P`. Choose a deterministic finite list of blocks
`B_1,...,B_m`, allowing repetitions and overlap, and set
\[
 v_0=S,\qquad v_j=P_{B_j}v_{j-1},\qquad
 d_j=(I-P_{B_j})v_{j-1},\qquad
 Q=P_{B_m}\cdots P_{B_1},\quad F=S-QS.
 \tag{BC5}
\]
The displayed order is the order in which the operators are applied
to the observable. An implementation as a transition kernel on
configurations uses the corresponding reversed operator convention;
every estimate is unchanged after fixing one convention consistently.
The scan is fixed before evaluating its moments. A schedule selected
from the evolving interior state is not covered by this argument.

Every `d_j` is conditionally centered given `B_j^c`, hence also given
`Lambda^c`. The trial F is valid in LR5. Orthogonality at each update
gives the exact nonnegative ledger
\[
 \boxed{\quad
 \mathcal C(Q):=2E(SF)-EF^2
       =s-\|QS\|_2^2
       =\sum_{j=1}^m\|d_j\|_2^2\ge0.
 \quad}
 \tag{BC6}
\]
The individual `d_j` need not be mutually orthogonal. BC6 follows by
telescoping the norm losses `||v_(j-1)||^2-||v_j||^2`; it does not drop
cross terms between different residuals. The exact LR error is
\[
       (s-q)-\mathcal C(Q)=\|(Q-P)S\|_2^2.
       \tag{BC7}
\]

This is also a constructive one-copy moment interface. At fixed beta
and fixed update word, every `v_j` and `d_j` is an explicit function of
a finite original spin record. A single-site projection uses the
original six-neighbor heat-bath coefficient. A block projection uses
the actual finite conditional kernel of that block. The row
\[
       E\left[\sum_j d_j^2-(1-\rho)S^2\right]\ge0
       \tag{BC8}
\]
is affine in the physical one-copy probabilities once the functions
are fixed. Intermediate nonlinear functions are retained. For an
interval certificate their rational coupling dependence must still
be enclosed. Nothing in BC8 makes the needed expectations inexpensive
or supplies their signs without a calculation.

## 3. The original-source work bound survives all nonlinear evolution

Define the original-source cost
\[
       E_0:=\sum_{j=1}^m\|(I-P_{B_j})S\|_2^2
           =\sum_{j=1}^m E\operatorname{Var}
                     (S\mid\sigma_{B_j^c}).
       \tag{BC9}
\]
Only this quantity, not the possibly much larger or smaller energy of
an intermediate `v_j`, occurs in the next upper bound. Put
`D=mathcal C(Q)` and `h=S-QS=sum_j d_j`. Since `d_j` is perpendicular
to the range of `P_(B_j)`,
\[
 \begin{split}
 \langle S,h\rangle
   &=\sum_j\langle(I-P_{B_j})S,d_j\rangle
     \le\sqrt{E_0 D},\\
 D+\|h\|_2^2&=2\langle S,h\rangle.
 \end{split}
 \tag{BC10}
\]
The Cauchy--Schwarz inequality is applied in the direct sum over update
indices; BC6 provides the second factor. In particular
\[
                  \boxed{D\le4E_0.}
                  \tag{BC11}
\]
For the sharper form use the reverse triangle inequality
`||h|| >= sqrt(s)-sqrt(s-D)`. If `theta=D/s>0`, BC10 gives
\[
 \boxed{\quad
 \frac{E_0}{s}\ge
 \frac{(1-\sqrt{1-\theta})^2}{\theta}
   =\frac{1-\sqrt{1-\theta}}{1+\sqrt{1-\theta}}.
 \quad}
 \tag{BC12}
\]
The right side increases with theta. This proves BC1 if the required
captured fraction is `theta>=1-rho`. Equivalently, for `x=E_0/s<=1`,
`D/s<=4x/(1+x)^2`; for `x>=1` the useful bound is simply `D<=s`.
The zero-cost case is obtained directly from BC10.

Updates disjoint from the source have zero contribution to BC9 even
though they can change a nonlinear intermediate observable. They
cannot evade BC12. This is the point not supplied by NF's self-adjoint
spectral calculation.

### A block-size versus sweep-count consequence

Let `S_L=sum_(x in B_L) sigma_x`, `N=L^3` and `chi_L=s_L/N` in the
original critical state. Suppose the source cube is tiled by congruent
ell-cubes and each tile is updated at most r times. Allow arbitrary
ordering and any number of additional updates supported wholly
outside the source. For a source tile B, BP5's inherited arbitrary-field
covariance comparison gives
\[
 E\operatorname{Var}(S_L\mid\sigma_{B^c})
     \le \operatorname{Var}^{\rm f}_B\Big(\sum_{x\in B}\sigma_x\Big)
     =\ell^3\chi_\ell^{\rm f}.
 \tag{BC13}
\]
Therefore `E_0<=rN chi_ell^f`, and a scan with residual norm at most
`rho s_L` necessarily satisfies
\[
 \boxed{\quad
 r\,\frac{\chi_\ell^{\rm f}}{\chi_L}
       \ge\frac{1-\sqrt\rho}{1+\sqrt\rho}.
 \quad}
 \tag{BC14}
\]
For BP's `rho=1/9` this is `r chi_ell^f/chi_L>=1/2`; for NF's stricter
`rho=1/36` it is `>=5/7`. Thus fixed block size and bounded sweep count
cannot capture a fixed fraction at criticality, because the inherited
critical susceptibility diverges. The updates here are entire exact
conditional block projections, with fully nonlinear subsequent
observables. No arbitrary-coefficient Krylov restriction is imposed.
Blocks that intersect the source without belonging to the stated
tiling require their own costs in BC9; they are not counted for free.

### The constant four is not a purely Hilbert-space artifact

Take the free two-spin original edge with transmission `t=tanh beta`
and `S=sigma_u+sigma_v`. Perform k scans `Q^k=(P_v P_u)^k`. Direct
conditional expectation gives
\[
 \begin{split}
 s&=2(1+t),\\
 \frac{\|Q^kS\|_2^2}{s}
      &=\frac{1+t}{2}\,t^{4k-2},\\
 \frac{E_0}{s}&=k(1-t).
 \end{split}
 \tag{BC15}
\]
Consequently
\[
 \lim_{t\uparrow1}\frac{\mathcal C(Q^k)}{E_0}
       =4-\frac{3}{2k}\ \longrightarrow\ 4.
       \tag{BC16}
\]
For example, dividing the numerator in BC15 by `1-t` gives
`sum_(j=0)^(4k-3)t^j+(1/2)t^(4k-2)`, which proves the limit directly.
This example just establishes sharpness of BC11's universal constant.
The limit `t->1` is outside the unit's critical enclosure and supplies
no critical saturation claim.

## 4. A separator angle controls every nonlinear observable

Fix a finite conditional experiment on a partition
`Lambda=A disjoint_union B`, retaining an arbitrary actual exterior
record tau. Let `P_A` and `P_B` resample the two entire parts, and let
P resample all of Lambda. Define their conditional maximal correlation
\[
 c(\tau)=\sup\{|E_\tau(f(\sigma_A)g(\sigma_B))|:
     E_\tau f=E_\tau g=0,\ E_\tau f^2=E_\tau g^2=1\}.
 \tag{BC17}
\]
The two sides can carry arbitrary nonlinear functions. Full support
implies their only common measurable functions are constants.
If `c(tau)<=c<1` for every exterior record, orthogonal projection
algebra gives
\[
 \boxed{\quad
 \|(P_B P_A)^k-P\|_{2\to2}\le c^{2k-1},\qquad k\ge1.
 \quad}
 \tag{BC18}
\]
Indeed, on the complement of P let `E=P_A-P`, `F=P_B-P`. They are
orthogonal projections, `||FE||<=c` and `||EFE||=||FE||^2<=c^2`.
Now `(FE)^k=FE(EFE)^(k-1)`. Apply the bound record by record and
integrate the original exterior marginal. This proves BC18 without
replacing that marginal.

The power `2k-1` is attained by an original two-spin edge. With
`S=sigma_v` one has `||(P_v P_u)^k S||^2=t^(4k-2)` and `c=t`.
The new report records this identity at the two current coupling
endpoints for k from one through four.

### A universal angle bound from the physical cut alone

Suppose the cross bonds between A and B have nonnegative couplings
`J_e`, and put `J_cut=sum_e J_e`. Internal interactions and exterior
fields are arbitrary finite physical ones. Then
\[
                      c(\tau)\le\tanh J_{\rm cut}.
                      \tag{BC19}
\]
Here is a proof with the constants retained. For two A configurations
x,x', the unnormalized likelihood ratio of the conditional B laws is
`exp(H_cross(x,y)-H_cross(x',y))`. As y varies, the range of its
logarithm is at most `4 J_cut`. For two probability laws related by
a positive likelihood ratio taking values in `[m,M]`, their total
variation distance is at most
\[
               \frac{\sqrt M-\sqrt m}{\sqrt M+\sqrt m}.
               \tag{BC20}
\]
To see this, fix the mean of the likelihood ratio. Convexity bounds
its mean absolute deviation by that of a two-point variable at m,M.
Optimizing the resulting expression over the mean gives BC20.
Thus the Dobrushin coefficient of the kernel `A -> B` is at most
`tanh J_cut`. The reverse kernel has the same bound. Dobrushin
coefficients multiply under composition: this follows from their
contraction of the oscillation seminorm. The two-step kernel on A
is self-adjoint, positive semidefinite and has second eigenvalue
`c(tau)^2`. Applying the oscillation bound to its eigenfunctions
gives `c(tau)^2<=tanh(J_cut)^2`, proving BC19.

This estimate is uniform in the exterior because its likelihood
ratio cancels the common exterior and internal factors. It uses the
number and strength of actual cut bonds, not a guessed decorrelation
length. In an original homogeneous cut with b bonds and `t<=1/4`,
\[
 c(\tau)\le c_b:=\tanh\big(b\operatorname{atanh}(1/4)\big)
       =\frac{x_b-1}{x_b+1},\qquad x_b=(5/3)^b.
 \tag{BC21}
\]
For large faces this approaches one; the cost of compensating for
that approach will be explicit.

## 5. Paying for approximate child updates

Exact block resampling is not an inexpensive primitive at growing
volume. Suppose instead K_A,K_B are actual conditional heat-bath
circuits supported in their respective children. They are contractions,
fix functions outside their child, and preserve that child's conditional
kernel. Assume
\[
 \|K_A-P_A\|\le\varepsilon_A,\qquad
 \|K_B-P_B\|\le\varepsilon_B.
 \tag{BC22}
\]
These estimates must hold uniformly over the child's entire actual
exterior, which includes the other child. A free-child estimate alone
does not satisfy BC22. Telescoping products of contractions gives
\[
 \boxed{\quad
 \|(K_BK_A)^k-P\|
     \le c^{2k-1}+k(\varepsilon_A+\varepsilon_B).
 \quad}
 \tag{BC23}
\]
This pays both every child substitution and every repetition. Since
`K_A P_A=P_A K_A=P_A`, repeating a child routine a times improves
its error to `epsilon_A^a`; no self-adjointness of K_A is needed.

BC23 is the actual recursion interface. If `c<=1/2`, children with
error at most `1/6`, each repeated three times, and two parent sweeps
give
\[
       \varepsilon_{\rm parent}
         \le\frac18+4\left(\frac16\right)^3
         =\frac{31}{216}<\frac16.
         \tag{BC24}
\]
Such a uniform separator-angle gate would yield a fixed-cost recursion.
The executed free-prism angle below is not a proof of that gate for
arbitrary exterior records or larger children. The next section instead
uses the weaker universal BC21 and pays the resulting growing cost.

Continuation (2026-10-30): [separator-scale-analysis.md](separator-scale-analysis.md)
now proves that for growing original critical cubes split into central
halves, `inf_tau c_R(tau)->1`, uniformly over all actual exterior
records. Thus BC24 remains a conditional algebraic implication, but
its scale-uniform angle premise is impossible for that geometry.
The finite free-prism gate and the explicit growing-cost construction
below remain valid. SA26--SA27 gives a source spectral-mass alternative.

## 6. An explicit surface-order conditional-projector construction

Let Lambda be an original side-`L=2^n` cube. Recursively bisect its
longest side, cycling through the three coordinate directions at ties,
until each leaf is a single spin. At a split with b original cross
bonds choose the deterministic integers
\[
 k_b=\left\lceil(5/3)^b\right\rceil,
 \qquad a_b=\min\{a\ge0:6^a\ge24k_b\}.
 \tag{BC25}
\]
Each of the `k_b` parent sweeps applies the A-child routine `a_b`
times and then the B-child routine `a_b` times. A leaf routine is
one exact original single-site update. The entire word depends only
on geometry and the valid upper coupling enclosure; it is independent
of the exterior record and of the observable to which it is applied.

Assume by induction that each child routine has error at most `1/6`.
For `x_b=(5/3)^b` and `b>=1`,
\[
 -\log c_b=2\operatorname{atanh}(1/x_b)\ge2/x_b,
 \qquad
 (2k_b-1)\frac2{x_b}\ge4-\frac2{x_b}\ge\frac{14}{5}.
 \tag{BC26}
\]
The positive exponential series through degree four already gives
`exp(14/5)>12`. Thus `c_b^(2k_b-1)<1/12`. The chosen a_b pays
`2k_b 6^(-a_b)<=1/12`, and BC23 proves
\[
                 \|K_\Lambda-P\|\le\frac16.
                 \tag{BC27}
\]
The base case is exact, so this establishes the bound at every dyadic
size and for every exterior record. All intermediate kernels are the
original conditional heat-bath kernels. The proof does not enumerate
or store the `2^(L^3)` conditional state table.

### Explicit update count

At split depth `d=3j+r`, where `0<=j<n` and `r=0,1,2`, the cut size
along any branch is
\[
        b_d=L^2\,4^{-j}2^{-r},\qquad
        \sum_{d=0}^{3n-1}b_d=\frac73(L^2-1).
        \tag{BC28}
\]
Both children at a fixed depth are congruent, so the number of
single-site projections in the compiled word is exactly
\[
             W_L=\prod_{d=0}^{3n-1}2k_{b_d}a_{b_d}.
             \tag{BC29}
\]
There is no omitted factor for the number of descendants: the factor
two at every recursive call counts them. For b>=1,
`k_b<=2(5/3)^b` and `a_b<=b+2`. The latter follows from
`6^(b+2)>=48(5/3)^b>=24k_b`. Hence the sharper bound is
\[
 W_L\le
 4^{3n}\left\{\prod_{d=0}^{3n-1}(b_d+2)\right\}
       (5/3)^{(7/3)(L^2-1)}.
 \tag{BC30}
\]
The logarithm of the product of `(b_d+2)` is `O((log L)^2)`.
Alternatively `b+2<=3^b` for every integer b>=1, and `4^(3n)=L^6`.
This proves the simpler BC2. For `L=2`, the successive `(b,k_b,a_b)`
are `(4,8,3)`, `(2,3,3)`, `(1,2,3)`, giving exactly 10,368
single-site updates. The report records exact recursion costs through
`L=16`; these are arithmetic checks of the schedule, not simulations
of those growing spin systems.

This construction is very expensive. It claims an explicit
surface-order upper cost for this particular approximation, not an
optimal dynamical mixing rate and not a critical power law. BC14
supplies a different, much smaller necessary cost in the fixed-block
family. The large gap between those bounds remains.

### What the routine actually certifies about capture

Since `K_Lambda P=P K_Lambda=P`, BC27 and orthogonality give, for
the actual source and actual exterior marginal,
\[
 \begin{split}
 \|K_\Lambda^rS\|_2^2
     &\le q+6^{-2r}(s-q),\\
 \mathcal C(K_\Lambda^r)
     &\ge(1-6^{-2r})(s-q).
 \end{split}
 \tag{BC31}
\]
Here r is the number of repetitions of the complete compiled routine,
not the number of individual site updates. Its cost is `rW_L`.
This proves BC3 at r=1 and gives a finite one-copy trial approaching
the conditional variance with a stated uniform error and cost.

An existing strict plateau estimate can consequently be converted
into an explicit finite witness at a slightly weaker threshold. If
`q/s<=rho_0<rho`, choose r so that
\[
              6^{-2r}\le\frac{\rho-\rho_0}{1-\rho_0}.
              \tag{BC32}
\]
Then `||K_Lambda^r S||^2<=rho s` and BC8 certifies that threshold.
For example, a supplied `q/s<=1/10` would yield an explicit witness
for BP's `q/s<=1/9` after two complete routines. The premise
`q/s<=1/10` has not been established here. Without such a premise
or a direct physical moment bound on BC8, BC31 leaves q untouched.

## 7. The executed nonlinear face gate

Now consider only the original **free** `2 x 2 x 4` prism, split
into its two `2 x 2 x 2` children A,B. Their facing spin records
are `eta,zeta in {-1,1}^4`. The cut consists of four original bonds.
Let `p_t(eta)` be the actual face marginal of one free child. With
the face ordered as a square, its complete even Walsh expansion is
\[
 p_t(\eta)=\frac1{16}\left[
  1+g_1(t)\sum_{\text{four square edges }ij}\eta_i\eta_j
    +g_2(t)\sum_{\text{two diagonals }ij}\eta_i\eta_j
    +h(t)\eta_1\eta_2\eta_3\eta_4\right].
 \tag{BC33}
\]
The functions g_1,g_2,h are exactly the saved PG nearest-neighbor,
face-diagonal and face-four-point moments. Their old spin enumeration
is adopted, not rerun. Adding the four facing bonds gives the exact
joint face law proportional to
\[
       p_t(\eta)p_t(\zeta)W_t(\eta,\zeta),\qquad
       W_t(\eta,\zeta)=\prod_{i=1}^4(1+t\eta_i\zeta_i).
       \tag{BC34}
\]
Thus the face conditional kernel is
\[
       K_t(\eta,\zeta)=
        \frac{p_t(\zeta)W_t(\eta,\zeta)}
             {\sum_\xi p_t(\xi)W_t(\eta,\xi)}.
       \tag{BC35}
\]
Its reversible marginal is the joined face marginal, proportional
to `p_t(eta) sum_xi p_t(xi)W_t(eta,xi)`, rather than the original
free-child marginal `p_t(eta)`. This change of normalization is
retained exactly.

All interaction between the full children passes through these
records. Conditional expectation of a child observable onto its
facing record is a contraction, while every function of the record
is itself a child observable. Therefore the maximal correlation of
the full children equals that of the face pair. The two children
are identical, so the latter is the largest nonconstant absolute
eigenvalue of the reversible kernel K_t. Its Dobrushin coefficient
\[
          \delta(K_t)=\frac12\max_{\eta,\eta'}
              \sum_\zeta|K_t(\eta,\zeta)-K_t(\eta',\zeta)|
          \tag{BC36}
\]
bounds every nonconstant eigenvalue in absolute value, by the
oscillation contraction argument. Hence a certificate for BC36
controls **all** nonlinear child observables, rather than only their
two-point covariance matrix.

### Exact polynomial acceptance on the whole enclosure

The saved child disagreement counts give integer polynomials Z,
`N_1=3g_1 Z`, `N_2=3g_2 Z` and `H=hZ`, all of degree at most 12.
For a face record eta define
\[
 F_\eta=3Z+N_1\sum_{\rm edges}\eta_i\eta_j
       +N_2\sum_{\rm diagonals}\eta_i\eta_j
       +3H\eta_1\eta_2\eta_3\eta_4.
 \tag{BC37}
\]
Then `p_t(eta)=F_eta/(48Z)`. Put
`A_(eta,zeta)=F_zeta W_t(eta,zeta)` and
`Z_eta=sum_zeta A_(eta,zeta)`. The latter have degree at most 16.
For two rows i,j, the numerator of their difference at column k is
\[
       D_{ijk}=A_{ik}Z_j-A_{jk}Z_i,
       \tag{BC38}
\]
of degree at most 32. The new checker certifies a fixed sign for
each D over the entire interval using its degree-32 Bernstein
coefficients. Identically zero differences are retained as zero.
Writing `s_ijk` for these proved signs, the required strict TV bound
is the polynomial positivity
\[
          Z_i Z_j-\sum_k s_{ijk}D_{ijk}>0.
          \tag{BC39}
\]
Positive denominators and positive face probabilities are certified
in the same manner. The square's eight spatial symmetries and global
spin flip give a verified group of order 16. The 120 unordered row
pairs have 18 orbits. Each orbit representative has a strictly
positive degree-32 Bernstein certificate for BC39, and the explicit
orbit lists cover all pairs. No endpoint interpolation or presumed
monotonicity of maximal correlation is used.

For clarity, if `b_j` is a degree-32 Bernstein coefficient on
`[2043/10000,2500/10000]`, the report stores the exact integer
`10000^32 binom(32,j) b_j`. Its sign is the sign of b_j. The full
gap polynomials, all 33 scaled Bernstein coefficients per orbit,
certified row-difference signs, face polynomials and row denominators
are saved in the new JSON record.

The result is
\[
 \boxed{\quad
 c(t)\le\delta(K_t)<\frac12
       \quad\text{for }\frac{2043}{10000}\le t\le\frac14.
 \quad}
 \tag{BC40}
\]
Endpoint decimals are diagnostics only: the exact TV maxima are
approximately `0.3913553783` at the lower endpoint and
`0.4988539135` at the upper endpoint. At `t=1/4` the latter is
exactly `3000950/6015689`, attained by the all-plus and all-minus
rows. All other row pairs are covered by BC39, not discarded by an
unproved extremal-record assertion.

### Capture after two sweeps, with the correct finite scope

For every `S in L^2(mu_prism)` with `E S=0`, use the explicit
nonlinear trial `F=(I-(P_B P_A)^2)S`. There is no exterior in this
finite free experiment, so P projects onto constants and `PS=0`.
BC18 and BC40 give
\[
 \boxed{\quad
 \|(P_B P_A)^2 S\|_2^2\le\frac1{64}E S^2,
 \qquad E(2SF-F^2)\ge\frac{63}{64}E S^2
                      >\frac{35}{36}E S^2.
 \quad}
 \tag{BC41}
\]
The two child projections are finite conditional eight-spin sums;
their kernels are fully specified by the physical prism. The face
calculation certifies their operator action without enumerating the
whole 16-spin law or optimizing a source-specific polynomial.

The same threshold is not asserted for the original infinite-state
record outside this prism. Extra ambient neighbors change the child
face laws, and a nonzero exterior conditional mean would remain even
with an exact angle estimate. For arbitrary exterior records, BC19
still supplies a valid, weaker cut-only bound, which is already paid
in the growing construction above.

## 8. Reproducibility, attribution and next target

The new [checker](block-capture-certificate.py) and
[exact report](block-capture-certificate.json) passed. From the unit:

```bash
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/block-capture-certificate.py
```

It uses the standard library and exact integer/rational acceptance.
The script reads the saved PG disagreement counts, verifies the new
face-kernel symmetries and interval polynomials, checks the two-spin
scan formulas, and records the recursive schedule costs. It neither
reruns the saved eight-spin enumeration nor performs a new large
spin sum. It does not independently review the inherited physical
comparison or susceptibility input.

Inputs and distinctions:

- [boundary-predictability-transfer.md](boundary-predictability-transfer.md),
  BP1--BP11: the actual common exterior and the inherited arbitrary-field
  covariance comparison used only in BC13.
- [local-residual-capture.md](local-residual-capture.md), LR4--LR9:
  conditional centering and the one-copy variational identity;
  LR26 supplies the inherited critical susceptibility divergence.
- [nonlinear-capture-flow.md](nonlinear-capture-flow.md), NF8--NF23:
  the preceding self-adjoint flow and fixed-block time restriction.
  BC9--BC16 concern a different ordered product family.
- [multiscale-capture-certificate.md](multiscale-capture-certificate.md):
  the fixed-degree scalar Krylov obstruction. It is not used as a
  premise of the new ordered-scan proof.
- [precision-gluing-execution.md](precision-gluing-execution.md) and
  its saved [report](precision-gluing-certificate.json): exact child
  face moments. The present calculation uses no inverse-covariance
  or fixed-pair cumulant PSD theorem.

The next useful hierarchy improvement is a separator-angle estimate
that is quantitatively better than `tanh(beta times cut area)` in
the actual conditional laws, together with a direct bound on BC8
for a growing original source. The continuation
[SA](separator-scale-analysis.md) shows that any angle improvement
for central half-cubes must still tend to one, and identifies the
source weight on slow separator channels as a distinct target.
[EP](exterior-plateau-geometry.md) supplies lower witnesses for the
exterior plateau and, conditional on the requested two-point scaling,
excludes several proposed capture thresholds in specified radial
geometries. A useful source-specific bound must pay both its slow
conditional channels and its actual exterior prediction. The present
construction supplies a finite implementation with explicit cost;
the growing original-source capture bound remains open.
