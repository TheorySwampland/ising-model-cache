# A quantitative depth obstruction for nonlinear Krylov capture

Date: 2026-10-29 (America/Los_Angeles). Read baseline:
`main@72fac8dfd3ce22046613bbb7708529c565556f4f`.
The repository guide, complete unit ENTRY, exact problem, and BP/LR/NF
capture notes were read. This is a new author derivation and a new
finite algebra/geometry certificate. No old spin sum was rerun and
no independent review of inherited critical inputs is claimed.

## 1. Result: fixed nonlinear depth cannot capture the critical block

The preceding NF note constructs a local Krylov hierarchy, but leaves
open whether optimizing its coefficients at a fixed degree could
evade the necessary growing-time bound for heat-bath evolution. The
answer is no for this hierarchy, even if the coefficients depend
arbitrarily on the source size and the collar is arbitrarily large.

Work in the original critical infinite-volume free state. Let

\[
 B_L=\{1,\ldots,L\}^3,\quad N=L^3,\quad
 S_L=\sum_{x\in B_L}\sigma_x,\quad
 s_L=E S_L^2,\quad\chi_L=s_L/N.
 \tag{MC1}
\]

Let Lambda be any finite update domain containing B_L, and use the
original unit-rate single-site heat-bath generator

\[
 A_\Lambda=-\mathcal L_\Lambda
      =\sum_{i\in\Lambda}(I-P_i).
 \tag{MC2}
\]

Its conditional kernels include every original nearest neighbor,
including neighbors outside Lambda. For an arbitrary deterministic
real coefficient vector alpha, put

\[
 F_\alpha=\sum_{j=1}^{r}\alpha_j A_\Lambda^jS_L,\qquad
 \mathcal C_\Lambda(\alpha)=E(2S_LF_\alpha-F_\alpha^2).
 \tag{MC3}
\]

The new theorem is

\[
 \boxed{\quad
 \sup_{\Lambda\supset B_L}\sup_{\alpha\in\mathbb R^r}
       \mathcal C_\Lambda(\alpha)
       \le 2^{1600r^3}N,
       \qquad L\ge32r^2.
 \quad}
 \tag{MC4}
\]

The constants are deliberately coarse. The proof in fact applies
uniformly for `1/5<=tanh beta<=1/4` to any spin-flip-symmetric
original Gibbs state; criticality enters only through susceptibility
divergence. It does not assume bounded coefficients, positivity of
the polynomial filter on the full spectrum, or a uniform gap of the
heat-bath dynamics.

If this trial captures fraction theta of the source variance, then

\[
 \boxed{\quad
 r^3\ge\frac{\log_2(\theta\chi_L)}{1600}
       \quad\text{whenever }L\ge32r^2.
 \quad}
 \tag{MC5}
\]

For fixed positive theta and critical `chi_L -> infinity`, every
fixed r fails at large L. More generally,

\[
 r_L=o((\log\chi_L)^{1/3})
 \quad\Longrightarrow\quad
 \sup_{\Lambda\supset B_L,\,\alpha}
       \frac{\mathcal C_\Lambda(\alpha)}{s_L}\longrightarrow0.
 \tag{MC6}
\]

Indeed `chi_L<=N=L^3`, so the geometric condition in MC4 holds
eventually for the degrees in MC6. The estimate then gives
`2^(1600 r_L^3)/chi_L -> 0`.

This extends LR's obstruction beyond linear single-site residuals:
the trial `A^j S_L` is nonlinear for `j>=1`, and its spin-polynomial
degree can reach `4j+1`. It also strengthens NF's fixed-time
restriction for the specifically optimized **Krylov polynomial
family**. It is not a theorem about every local nonlinear residual
basis, every cubic U in `F=A U`, or growing block-update generators.
Nor is it an upper bound on the true conditional variance `s_L-q`.
The finite cubic-prism gain in NF is unaffected.

## 2. Two elementary local inputs

All estimates below use only bounded original couplings, exact DLR
updates, and elementary finite-polynomial calculations. They do not
use the fixed-pair cumulant PSD theorem from the gluing route.

### Uniform finite energy

For either spin sign, conditioning on every other spin gives probability
at least

\[
 p_* =\frac1{1+\exp(12\operatorname{atanh}(1/4))}
      =\frac{729}{16354}>\frac1{25}=:p.
 \tag{MC7}
\]

Partial conditioning preserves this bound. Therefore every prescribed
pattern on m spins has probability at least `p^m`, also when the
other spins of a finite conditional kernel are fixed.

### The highest heat-bath coefficient is strictly positive

The six-neighbor conditional mean has the exact odd Walsh expansion

\[
 g_i=\tanh\left(\beta\sum_{x\sim i}\sigma_x\right)
    =a_1\sum_{|E|=1}\sigma_E
       +a_3\sum_{|E|=3}\sigma_E
       +a_5\sum_{|E|=5}\sigma_E,
 \tag{MC8}
\]

where every subset is drawn from the six neighbors of i. The coefficient
of each five-spin monomial is

\[
 \begin{split}
 a_5(t)
 &=\frac{\tanh(6\beta)-4\tanh(4\beta)+5\tanh(2\beta)}{32}\\
 &=\frac{16t^5}
         {(1+6t^2+t^4)(1+15t^2+15t^4+t^6)},
       \qquad t=\tanh\beta.
 \end{split}
 \tag{MC9}
\]

In particular, on `[1/5,1/4]`,

\[
 a_5(t)\ge\frac{16777216}{9020253125}>\frac1{1000}.
 \tag{MC10}
\]

The lower bound substitutes the lower endpoint in the numerator and
the upper endpoint in the two positive denominator factors. It does
not require monotonicity of their ratio. The exact rational identity
and these constants are recorded by the new checker.

## 3. Finite propagation and the growing top-degree channel

For a finite monomial `sigma_E=prod_(x in E) sigma_x`,

\[
 A_\Lambda\sigma_E
  =\sum_{i\in E\cap\Lambda}
       \{\sigma_E-\sigma_{E\setminus\{i\}}g_i\}.
 \tag{MC11}
\]

Consequently `A_Lambda^k sigma_x` is supported in the graph-distance
k ball about x and has spin-polynomial degree at most `4k+1`.
Every term of degree exactly `4k+1` must at every step use the
five-neighbor part of MC8 and add five sites disjoint from the
remaining monomial. All such terms have the common sign and factor
`(-a_5)^k`, multiplied by nonnegative integer update counts. There
is no cancellation among the terms of maximal degree.

The following explicit comb realizes this maximal degree. For j>=1,
put

\[
 C_j=\{je_1\}\ \cup\
   \{me_1\pm e_2,\ me_1\pm e_3:0\le m<j\},
 \qquad |C_j|=4j+1.
 \tag{MC12}
\]

Starting with `sigma_0`, update the centers
`0,e_1,...,(j-1)e_1` in that order. At center `me_1`, choose
the five-neighbor term omitting `(m-1)e_1`. The new neighbors are
disjoint from the other current factors. The resulting monomial is
exactly `sigma_(C_j)` with coefficient `(-a_5)^j`. Contributions
from any other admissible update order or starting source site have
the same sign. In a source cube containing the required neighborhood,
the coefficient of this translated comb in `A^j S_L` therefore has
absolute value at least `a_5^j`.

The new checker constructs all maximal-degree monomials from one
starting spin for j=1,2,3. Their distinct counts are 6, 180 and 2280;
the coefficient of the translated comb class is exactly one in each
of these new finite calculations. The proof of existence and common
sign above applies to every j; the finite computation is not used
as an induction assumption for uncomputed degrees.

## 4. A triangular local coefficient matrix

Fix r. For each `1<=j<=r`, surround C_j by its graph-distance-2r
buffer. This whole set lies in a rectangular box of size at most

\[
 |C_j^{(2r)}|
 \le(j+4r+1)(4r+3)^2\le294r^3.
 \tag{MC13}
\]

Suppose a translate of this buffer lies inside B_L. Freeze every
buffer spin outside the translated C_j to plus, and extract the
Walsh coefficient of the full `C_j` monomial in `A_Lambda^k S_L`.
Call the resulting number `T_{jk}(t)`.

This coefficient is independent of L, the chosen translate, and the
external update domain Lambda. Only starting sites within distance
k of C_j can contribute. Every corresponding generator term lies
within distance 2k of C_j, which is inside the chosen source buffer.
All required update sites therefore belong to B_L and hence to
Lambda. Terms starting elsewhere do not depend on the selected spins.
This bulk-buffer argument is why **no extra collar-width hypothesis**
is needed beyond `Lambda superset B_L` in MC4.

Degree counting and the noncancelling top channel give

\[
 T_{jk}=0\quad(k<j),\qquad
 |T_{jj}|\ge a_5^j\ge1000^{-r}.
 \tag{MC14}
\]

Freezing outside spins can reduce a monomial's degree, but cannot
increase it. At k=j, a monomial of degree at most `4j+1` can contain
all of C_j only by being exactly C_j; no additional outside factors
can modify its coefficient. Thus T is upper triangular with an
explicitly nonzero diagonal. Higher k may contribute to a lower-j
row, and those terms are retained in T, not assumed to vanish.

Here are uniform bounds on those off-diagonal terms. Each application
of A to a function supported in a ball of radius m has sup norm at
most `2(2m+1)^3` times the old norm. Hence, for k<=r,

\[
 \|A_\Lambda^k\sigma_x\|_\infty
       \le B_r:=(16r^3)^r.
 \tag{MC15}
\]

There are at most
`(j+2r+1)(2r+3)^2<=100r^3` possible starting sites for a term
intersecting C_j. A Walsh coefficient is at most the function's
sup norm, so

\[
 |T_{jk}|\le U_r:=100r^3B_r.
 \tag{MC16}
\]

Write T=D+V with D diagonal and V strictly upper triangular. The
finite nilpotent inverse series gives

\[
 \begin{split}
 \|T^{-1}\|_{\rm op}&\le M_r,\\
 q_r&:=rU_r1000^r,\qquad
 M_r:=r1000^r q_r^{r-1},\\
 \|T\alpha\|_2^2&\ge M_r^{-2}\|\alpha\|_2^2.
 \end{split}
 \tag{MC17}
\]

Indeed `||D^{-1}||<=1000^r`, `||D^{-1}V||<=q_r`,
`(D^{-1}V)^r=0`, and q_r>=1. This explicitly pays for every
higher-degree contribution to the lower rows of T.

## 5. Finite energy converts the local coefficients into a bulk Gram bound

Take a grid of cells of side `ell=8r+8` inside B_L. In each cell
place one comb root at offset `(3r+2,3r+2,3r+2)`. Assign type
`j=1+(n_1 mod r)` to a cell with first grid index n_1, and use C_j
there. Its entire 2r buffer fits in the cell. Selected combs in
different cells are at graph distance strictly greater than 2r,
and in particular share no original bond.

If `L>=32r^2`, the number N_j of selected combs of each type obeys

\[
 N_j\ge\frac{N}{16r\ell^3}
       \ge\frac{N}{65536r^4}.
 \tag{MC18}
\]

For the count, let `n=floor(L/ell)`. Then `n>=L/(2ell)` and
`n>=r`. Every residue class in the first coordinate occurs at
least `floor(n/r)>=n/(2r)` times, giving MC18. Boundary cells not
completely inside the source cube are unused.

Condition on all spins outside the union of selected combs. The
original conditional Ising law factors over those combs, since
there are no bonds between them. Moreover, every monomial of
F_alpha lies in a radius-r ball. It cannot intersect two selected
combs. Thus F_alpha, after conditioning, is a sum of functions of
the separate comb spin sets, plus a constant. Its conditional
variance is the sum of their conditional variances.

For a function f of b spins under any conditional law with all
configuration probabilities at least `p^b`, its uniform Walsh
coefficient at the full nonempty set satisfies

\[
 \operatorname{Var}(f)
  =\min_a\sum_\sigma\pi(\sigma)(f(\sigma)-a)^2
  \ge p^b\min_a\sum_\sigma(f(\sigma)-a)^2
  \ge(2p)^b\widehat f([b])^2.
 \tag{MC19}
\]

For a selected type-j comb, let E_j be the event that all its
buffer spins outside the comb are plus. This event depends only
on the conditioning record. Its probability is at least
`p^(|C_j^(2r)\C_j|)` by MC7. On E_j the full comb coefficient
of F_alpha is exactly `(T alpha)_j`. There is no requirement that
the different E_j events be independent. Averaging MC19 gives
at least

\[
 p^{|C_j^{(2r)}\setminus C_j|}(2p)^{|C_j|}
                 |(T\alpha)_j|^2
       \ge25^{-294r^3}|(T\alpha)_j|^2
 \tag{MC20}
\]

from each selected comb.

Every `A^j S_L` has mean zero by stationarity of the original DLR
updates. Total variance, MC18, and MC17 now prove

\[
 \boxed{\quad
 E F_\alpha^2\ge Nh_r\|\alpha\|_2^2,
 \qquad
 h_r=\frac{25^{-294r^3}}{65536r^4M_r^2}>0.
 \quad}
 \tag{MC21}
\]

This is a bulk lower bound on the Gram matrix of nonlinear Krylov
directions. It is not a lower bound on a dynamical spectral gap.
Its constants remain uniform over every finite update domain
containing the source cube and over the entire coupling interval.

## 6. The source overlap remains proportional to volume

Let

\[
 c_j=E(S_L A_\Lambda^j S_L),\qquad
 H_{jk}=E(A_\Lambda^jS_L\,A_\Lambda^kS_L).
 \tag{MC22}
\]

Self-adjointness and exact one-spin conditional centering imply,
for x,y in B_L,

\[
 \langle\sigma_x,A_\Lambda^k\sigma_y\rangle
  =\langle A_\Lambda\sigma_x,A_\Lambda^{k-1}\sigma_y\rangle=0
       \quad\text{if }|x-y|_1>k-1.
 \tag{MC23}
\]

Indeed `A_Lambda sigma_x= sigma_x-g_x` has zero conditional mean
given all spins other than x, while the other factor does not
depend on sigma_x at this separation. Consequently, using MC15,

\[
 |c_j|\le NW_r,\qquad
 W_r:=27r^3B_r,
 \qquad\|c\|_2^2\le rN^2W_r^2.
 \tag{MC24}
\]

The finite-range identity MC23 concerns these generator moments;
the original spin covariance itself is not finite range.

The captured variance is exactly `2 alpha^T c-alpha^T H alpha`.
MC21 makes H positive definite for the stated source sizes, so
completion of the square gives

\[
 \boxed{\quad
 \sup_\alpha\mathcal C_\Lambda(\alpha)
    =c^TH^{-1}c
    \le K_r N,\qquad
 K_r:=65536r^5\,25^{294r^3}M_r^2W_r^2.
 \quad}
 \tag{MC25}
\]

In particular, the bound allows arbitrary size-dependent optimal
coefficients. It does not assume the coefficients from an earlier
finite witness continue to be useful or remain bounded.

For completeness the simple exponent in MC4 follows by elementary
integer bounds. For r>=1, `log_2 r<=r`, and the explicit constants
above give

\[
 \log_2 M_r\le39r^3,\qquad
 \log_2 W_r\le15r^3,\qquad
 \log_2(65536r^5)\le21r^3,
 \qquad25<2^5.
 \tag{MC26}
\]

Thus
`log_2 K_r <= (21+1470+78+30)r^3=1599r^3<1600r^3`.
This proves MC4. Critical susceptibility divergence, as inherited
in LR26, then proves MC5--MC6 without assuming a power law or a
value of any critical exponent.

## 7. Consequences for the capture hierarchy

The LR/NF variational identity says that every F_alpha is a valid
lower certificate for `s_L-q_Lambda`. MC4 bounds that **certificate
family**, uniformly in collar size. It neither bounds the true
conditional variance from above nor proves that exterior prediction
captures a large fraction of S_L.

The polynomial `p(A)` can have coefficients chosen using exact
moments or arbitrarily accurate optimization. Fixed degree still
has only a volume-sized overlap and a strictly positive local Gram
cost. Therefore improving the optimization at fixed r, enlarging
only the external collar, or removing a global spectral-stability
restriction cannot close this particular growing-source gap.

For this hierarchy a useful next trial must increase r with the
source susceptibility, at least at the weak rate MC5. The constants
are too coarse to be a practical numerical cutoff, but the result
distinguishes a genuine scale requirement from a solver limitation.
Growing update blocks or a non-Krylov nonlinear basis remain other
possibilities; the present triangular-comb proof does not cover them.
It supplies no sufficient depth and no growing-scale capture theorem.

The missing BP premise is still an original-state bound
`q_Lambda/s_L<=rho<1` compatible with the free merge gate. NF's
finite cubic-prism certificate remains a positive witness that
nonlinear directions help, while MC4 shows why a fixed number of
Krylov powers cannot by itself turn such a witness into an
all-scale result.

## 8. New finite record and sources

The new [checker](multiscale-capture-certificate.py) and
[report](multiscale-capture-certificate.json) passed. They record
the exact heat-bath coefficient identity, rational uniform constants,
the explicit comb update paths and complete maximal-degree channels
for j=1,2,3, and the displayed elementary constants at small r.
The analytic proof above supplies the assertions for arbitrary r
and for the original Gibbs law. The finite computation is not an
independent validation of the entire argument.

From the unit directory:

```bash
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/multiscale-capture-certificate.py
```

The script uses only the standard library. It performs new polynomial
and geometry calculations; it does not repeat NF's 4096-state prism
sum, LR's earlier checker, or any previous partition-function sum.

* [BP](boundary-predictability-transfer.md), BP4--BP10: the original
  exterior prediction and its physical conditional law.
* [LR](local-residual-capture.md), LR4--LR9 and LR26: conditional
  centering, variational capture and the inherited critical
  susceptibility divergence. MC21--MC25 replace LR's special
  linear residual Gram calculation by a new nonlinear one.
* [NF](nonlinear-capture-flow.md), NF11--NF18: the local Krylov
  moment interface; NF19--NF23: the previously proved necessary
  evolution-time bounds. The new conclusion allows arbitrary
  optimized polynomial coefficients at fixed or slowly growing
  degree, without a spectral sup-norm assumption.

The original conformal-limit proposition and all-scale Binder floor
remain open.
