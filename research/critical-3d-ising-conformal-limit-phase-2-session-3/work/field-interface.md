# A variance-normalized field interface for a separated current witness

Date: 2026-10-28 (America/Los_Angeles). Research baseline:
`ising-model-cache/main@9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`.
Status: author derivation, without independent review or a novelty claim.

## 1. Outcome and normalization

Throughout, the measure is exactly the zero-field, nearest-neighbor,
unit-coupling critical free state on `Z^3` from `input/problem.md`.
Fix a nonzero `f >= 0` in `C_c^infinity(R^3)`. Write

\[
 M_R(g)=\sum_x g(x/R)\sigma_x,\qquad
 V_R=E M_R(f)^2,\qquad
 b_R=V_R^{-1/2},\qquad \Psi_R(g)=b_R M_R(g).
 \tag{FI1}
\]

The same `b_R` is used for every test function at scale `R`.
This is an adaptive variance normalization; it is not the fixed power
normalization demanded by the full problem.

The following statements require no non-Gaussian lower bound.

1. The laws of `Psi_R`, for all sufficiently large real `R`, are tight
   in `S'(R^3)`. Every sequence tending to infinity has a field tangent.
2. Along every convergent field subsequence, every mixed real Schwartz
   moment converges. Every tangent has `E Psi(f)^2 = 1` and is nonzero.
3. The fourth-deficit measure weighted by `f` has a uniquely identified
   weak limit along each such field subsequence. Every two-coordinate
   marginal has bounded density. In particular, the measure gives no
   mass to any partial pair diagonal.
4. If `liminf B_R > 0` on a chosen unbounded scale set, where
   `B_R = -kappa_4(Psi_R(f))`, every tangent along that set is
   non-Gaussian. One fixed quartet of nonnegative smooth tests with
   pairwise separated supports can witness the deficit in every such
   tangent. These supports may be finite disconnected unions.

The fourth statement retains the only unproved premise in this local
interface: a positive Binder floor. It does not impose an additional
tightness or moment-convergence hypothesis. The compactness argument is
standard; its role here is to keep the new source-separation estimate
and the current experiment at exactly one normalization.

## 2. One positive bump controls every Schwartz test

Choose a cube on which `f >= a > 0`. For all sufficiently large `R`,
that cube, dilated by `R`, contains an integer translate of
`Q_m = {0,...,m-1}^3`, with `c R <= m <= C R`. Set

\[
 A_m=E\left(\sum_{x\in Q_m}\sigma_x\right)^2.
\]

Nonnegative correlations give `a^2 A_m <= V_R`. Tile the whole lattice
by translates `Q_{m,k}` of `Q_m`. Translation invariance gives the same
`L^2` norm `sqrt(A_m)` for the spin sum on every tile. For any real
summable lattice test `g_R`, nonnegative correlations, followed by the
`L^2` triangle inequality, give

\[
 \begin{split}
 \|M_R(g)\|_2
 &\le \|M_R(|g|)\|_2\\
 &\le \sqrt{A_m}\sum_k\sup_{x\in Q_{m,k}}|g(x/R)|.
 \end{split}
 \tag{FI2}
\]

The physical side lengths `m/R` are uniformly bounded above and below.
For any fixed integer `N > 3`, therefore,

\[
 \sum_k\sup_{x\in Q_{m,k}}|g(x/R)|
 \le C_{f,N}q_N(g),\qquad
 q_N(g)=\sup_{u\in\mathbb R^3}(1+|u|)^N|g(u)|.
 \tag{FI3}
\]

One may prove this by bounding each tile supremum by a constant times
`q_N(g)(1+|k|)^{-N}`. The constants absorb the fixed physical tile
size and its offset. Truncation proves (FI2) for all Schwartz tests.
Consequently

\[
 \boxed{ E\Psi_R(g)^2\le C_{f,N}q_N(g)^2. }
 \tag{FI4}
\]

Neither an infrared estimate nor a conjectured two-point power is
needed here. The diagonal terms alone give `V_R >= c_f R^3`, hence
`b_R -> 0`.

## 3. Uniform exponential control and field compactness

For a finite nonnegative source `h`, ordinary GHS and spin flip imply

\[
 \log E e^{t\sum_xh_x\sigma_x}
 \le \frac{t^2}{2}E\left(\sum_xh_x\sigma_x\right)^2,
 \qquad t\in\mathbb R.
 \tag{FI5}
\]

Indeed the third derivative of the log moment-generating function is
nonpositive for `t >= 0`; integrate from its zero first derivative at
zero and use evenness. First take the free-volume limit, then truncate
an absolutely summable source. Each fixed-scale variable is bounded
by the sum of its absolute coefficients, so these passages are direct.

For signed `h`, expand the exponential. Odd spin expectations vanish,
and every even spin product has nonnegative expectation by GKS.
Replacing each coefficient by its absolute value can only increase
the resulting even terms. Thus (FI4)--(FI5) imply

\[
 \boxed{E e^{t\Psi_R(g)}\le
 \exp\{C_{f,N}t^2q_N(g)^2/2\}.}
 \tag{FI6}
\]

The argument uses the lattice values of `|g|`; it does not require
`|g|` to be smooth. In particular

\[
 E e^{t|\Psi_R(g)|}\le
 2e^{C_{f,N}t^2q_N(g)^2/2}\quad(t\ge0),\qquad
 \|\Psi_R(g)\|_p\le C_{p,f,N}q_N(g).
 \tag{FI7}
\]

For completeness, the field tightness can be obtained directly from
the usual Hermite realization of Schwartz space. Let `h_k` be the
Hermite basis and `lambda_k = 2|k|+4` the eigenvalues of
`1-Delta+|u|^2` in dimension three. Some fixed integer `m` satisfies
`q_N(h_k) <= C lambda_k^m`. For `s > m+3/2`, (FI4) and Tonelli give

\[
 \sup_R E\sum_{k\in\mathbb N_0^3}
 \lambda_k^{-2s}|\Psi_R(h_k)|^2
 \le C\sum_k\lambda_k^{-2(s-m)}<\infty.
 \tag{FI8}
\]

These are norms in a negative Hermite Hilbert space. Its bounded
balls are relatively compact in the corresponding weaker space with
exponent `t > s`, because the embedding is diagonal with eigenvalues
tending to zero. Markov's inequality gives uniform tightness in that
weaker separable Hilbert space, and its inclusion into `S'` is
continuous. This proves the asserted subsequential field compactness.
Equivalently one may apply the equicontinuity criterion in
Bierme--Durieu--Wang, Lemma 5.2, to
`1-Re E exp(i Psi_R(g)) <= E Psi_R(g)^2/2` [P2].

If `Psi_R` converges in law along a subsequence, each finite collection
of its evaluations converges in law. For a product of `n` evaluations,
Holder and (FI7) at order `2n` give a uniform second-moment bound for
that product. It is uniformly integrable, so its expectation converges.
This proves convergence of all mixed Schwartz moments. In particular,

\[
 E\Psi(f)^2=1,\qquad
 B_R=3-E\Psi_R(f)^4\longrightarrow
 3-E\Psi(f)^4=:B_f(\Psi).
 \tag{FI9}
\]

The same exponential bounds pass to each finite-dimensional tangent.
Their moment-generating functions exist near zero; hence their moments
determine their laws. This statement does not imply that different
scale subsequences have the same moments or law.

## 4. The continuum deficit measure and its two-coordinate density

Let `K_4(x_1,...,x_4) = -U_4(x_1,...,x_4)` in the original state,
including repeated formal marks. Its nonnegativity and bounds

\[
 0\le K_4\le 2G(x_i,x_j)G(x_k,x_l)
 \tag{FI10}
\]

for each pairing are the switching input of
[source-separation.md](source-separation.md); coincidences also follow
directly from `sigma_x^2=1` and GKS. Define a finite positive measure
on `(R^3)^4` by

\[
 \Gamma_R=b_R^4\sum_{x_1,\ldots,x_4}
 \left(\prod_{j=1}^4f(x_j/R)\right)K_4(x_1,\ldots,x_4)
 \delta_{(x_1/R,\ldots,x_4/R)}.
 \tag{FI11}
\]

Its support is contained in the fixed compact set `supp(f)^4`, and
its mass is `B_R <= 2`. The upper bound uses
`E Psi_R(f)^4 >= (E Psi_R(f)^2)^2 = 1` and the pairing inequality.

Also set

\[
 p_R(x)=b_R^2f(x/R)\sum_y f(y/R)G(x,y),\qquad
 \rho_R=\sum_xp_R(x)\delta_{x/R}.
 \tag{FI12}
\]

This is a probability measure. The cube comparison and row estimate
proved in source-separation give

\[
 p_R(x)\le C_f R^{-3}.
 \tag{FI13}
\]

Consider any two coordinate labels `i != j`. In (FI10), choose the
pairing that puts those labels in different pairs and sum the other
two coordinates. For every nonnegative function `H` of two points,

\[
 \int H(u_i,u_j)\,d\Gamma_R
 \le 2\sum_{x,y}p_R(x)p_R(y)H(x/R,y/R).
 \tag{FI14}
\]

This inequality, rather than a decay assumption on the correlation
inside one source pair, removes all partial diagonals.

Along a fixed field tangent, the measures `rho_R` and `Gamma_R` have
unique weak limits `rho` and `Gamma`. To identify them, for smooth
functions `h,h_1,...,h_4` on a neighborhood of `supp(f)` use

\[
 \int h\,d\rho_R=E[\Psi_R(fh)\Psi_R(f)],
 \tag{FI15}
\]

\[
 \int\prod_{j=1}^4h_j(u_j)\,d\Gamma_R
 =-\kappa\bigl(\Psi_R(fh_1),\ldots,\Psi_R(fh_4)\bigr).
 \tag{FI16}
\]

All the right sides converge by the preceding moment theorem.
Finite sums of smooth product functions are uniformly dense in the
continuous functions on the fixed compact product; bounded total
mass therefore identifies the entire weak limits without a further
choice of subsequence.

The lattice counting estimate (FI13), tested against nonnegative
continuous functions and passed through Riemann sums, gives
`rho <= C_f du`. Passing (FI14) to the limit gives

\[
 \boxed{\Gamma^{ij}\le 2\rho\otimes\rho
                  \le 2C_f^2\,du\,dv.}
 \tag{FI17}
\]

Every pair projection is absolutely continuous with bounded density.
In particular

\[
 \Gamma\{u_i=u_j\}=0,\qquad
 \Gamma\{\min_{i<j}|u_i-u_j|_\infty\le\varepsilon\}
 \le C_f'\varepsilon^3.
 \tag{FI18}
\]

The second bound follows either from the source-separation theorem
or by integrating (FI17) over the fixed compact support and applying
a union bound. It does not assert a bounded density for `Gamma` in
all twelve coordinates, nor smooth pointwise Schwinger functions.

## 5. A positive floor yields a separated smooth witness

Suppose an unbounded scale set `Rcal` satisfies

\[
 \liminf_{R\to\infty,\ R\in\mathcal R}B_R\ge\delta>0.
 \tag{FI19}
\]

Take any convergent field subsequence in that set. By (FI9) and
(FI11), the limit deficit measure has total mass at least `delta`.
By (FI18) it is supported, up to a null set, on tuples of distinct
points. That open configuration space has a countable cover by
products `U_1 x ... x U_4` of open balls whose closures are pairwise
disjoint. One such product has positive `Gamma` mass. Exhaust its
factors by compact subsets and choose nonnegative smooth cutoff
functions `h_j` supported in `U_j` and positive on the selected compact
subsets. Formula (FI16) then yields

\[
 -\kappa\bigl(\Psi(fh_1),\Psi(fh_2),
              \Psi(fh_3),\Psi(fh_4)\bigr)>0.
 \tag{FI20}
\]

The four tests `g_j=fh_j` are nonnegative, smooth, compactly supported,
and have pairwise disjoint supports. The limit field is already
non-Gaussian from `kappa_4(Psi(f)) <= -delta`; (FI20) additionally
shows that its interaction cannot be a pure contact term.

This direct measure argument permits the quartet to depend on the
tangent. The finite translated-copy construction below strengthens
that quantifier, without equating distinct field subsequences.

The source-separation result supplies the exact finite-scale interface
with the task's native-current quantity. If

\[
 A_R(\varepsilon)=\sum_{D_R(\varepsilon)}
       \nu_R(x,y)\nu_R(z,t)q(x,y,z,t),
 \tag{FI21}
\]

then, with the unchanged original current laws and `V_R`,

\[
 0\le B_R-2A_R(\varepsilon)
       \le C_f(\varepsilon+R^{-1})^3.
 \tag{FI22}
\]

Thus (FI19) implies a fixed small `epsilon > 0` for which
`liminf A_R(epsilon) >= delta/4`. Conversely a positive `A_R` floor
implies a positive `B_R` floor by (FI22). At this variance normalization
the floor, once proved, transfers to actual nonzero field tangents
with every mixed Schwartz moment. No additional pressure noncollapse
input is required for this interface.

There is also a single fixed quartet valid across the whole scale set.
Section 7.2 of source-separation, SS32--SS41, first partitions the
source into finitely many small smooth cells, then keeps every ordered
quartet of cells whose supports are pairwise separated. Their summed
mixed deficit loses at most the error in (FI22). Translate each entire
quartet to its own disjoint physical region, and sum the first legs,
second legs, and so on, to obtain four fixed tests `g_1,...,g_4`.
Pointwise nonnegativity of `K_4` allows every cross-group term in the
expanded deficit to be discarded. Exact integer translation invariance,
and the moving-test bound (FI7), replace each rounded lattice
translation by the fixed physical translation with error `O(R^{-1})`.
Thus these four fixed tests obey

\[
 -\kappa\bigl(\Psi_R(g_1),\ldots,\Psi_R(g_4)\bigr)
 \ge B_R-C_f(\varepsilon+R^{-1})^3-C_{f,\varepsilon}R^{-1}.
 \tag{FI23}
\]

Their supports are pairwise separated finite unions; they need not
be single balls or lie inside the original source support. For fixed
small `epsilon`, (FI19) gives a uniform positive bound on the right
for all sufficiently large scales in the set. The same quartet then
witnesses every field tangent by mixed-moment convergence. The use
of (FI7) in this construction is not circular: Sections 2--3, through
(FI7), use only the elementary cube comparison, GKS and GHS, not the
source-separation theorem.

## 6. Inherited symmetry and the remaining full problem

Lattice translations, spin flip and signed coordinate permutations
leave the original state invariant. For a real translation `t`, choose
integer `z_R` with `z_R/R -> t`. The difference between the translated
Schwartz test at `t` and at `z_R/R` tends to zero in `q_N`; (FI7) then
transfers exact lattice invariance to the tangent. Consequently all
the tangents above are stationary, spin-flip symmetric and invariant
under the cubic group.

Coordinate reflection positivity also passes to polynomial observables
of smooth half-space tests using the mixed-moment convergence. On a
symmetric finite free box, condition on spins in a coordinate plane:
the two sides are conditionally independent reflected copies, so the
reflection form is a conditional square. Exhaust to the prescribed
free state, truncate the test functions, and then take the field limit.
Stationarity supplies the corresponding affine coordinate mirrors.

These properties are a partial OS interface. Full rotational symmetry,
clustering, smooth separated-point correlations, scale-law uniqueness,
the exponent and finite constant in a fixed pure-power normalization,
and special conformal covariance are not proved here. Most immediately,
neither (FI19) nor the equivalent positive original-current floor has
been established in dimension three.

## Source and proof boundary

- [P1] Aizenman--Duminil-Copin, *Marginal triviality of the scaling
  limits of critical 4D Ising and phi_4^4 models*,
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Section 3.2,
  equations (3.11)--(3.14). The exact current formula is used; its
  augmented-current comparison is an upper bound and supplies no
  lower bound in this note.
- [P2] Bierme--Durieu--Wang, *Generalized random fields and Levy's
  continuity theorem on the space of tempered distributions*,
  [arXiv:1706.09326v1](https://arxiv.org/pdf/1706.09326), Lemma 5.2 and
  the Hermite description of Schwartz space. Used only for the
  standard probability compactness interface, with the explicit
  Hilbert-space argument also recorded above.
- [P3] Griffiths--Hurst--Sherman, *Concavity of magnetization of an
  Ising ferromagnet in a positive external field*, J. Math. Phys.
  11 (1970), 790--795,
  [DOI](https://doi.org/10.1063/1.1665211). Only ordinary nonnegative
  field GHS is used in (FI5). The same integration is recorded in
  session-2's [conditional-nonlinearity.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-nonlinearity.md),
  CN12--CN14, at the baseline commit.
- [R1] This unit's [source-separation.md](source-separation.md):
  fixed-dilation cube comparison, endpoint marginal bound, and
  uniform cubic collision removal. These are the model-specific
  bookkeeping inputs for (FI13), (FI18), and (FI22).
- (FI2)--(FI4), the mixed-moment passage, the measure construction,
  and the separated witness are the direct arguments in this note.
  No separately unproved signed covariance comparison is used.

