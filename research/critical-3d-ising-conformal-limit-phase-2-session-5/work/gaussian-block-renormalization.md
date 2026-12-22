# An exact Gaussian block flow and its normalization cocycle

Date: 2026-10-28 (America/Los_Angeles). Session-5 exploration from
`TheorySwampland/ising-model-cache@53cf77c3a579a643986171e287003d2462717fa8`.
The complete unit entry and root guide were read. This is an author
derivation, not an independent review, a priority claim, or a solution
of the original conformal-limit problem.

**Ninth-batch spatial continuation.** [Gaussian observation spatial obstruction](gaussian-observation-spatial-obstruction.md), GO1--GO33, proves that the actual raw block-magnetization Gaussian family in this note has no exact finite-range scalar action at any fixed block side L>=2 and noise t>0. Every prescribed range has a positive entropy-density approximation floor, uniformly over action strength. This is compatible with the exact stochastic block map and the existing range-growing approximations; no bound uniform along a changing-scale RG sequence is inferred.

## 1. Result

The one-real-coordinate Gaussian block variables in
[collective-channel-curvature.md](collective-channel-curvature.md)
form an exact, indefinitely composable stochastic renormalization
orbit. Grouping normalized block magnetizations reduces the old
independent observation noise. Adding precisely the missing noise
returns the same fixed Gaussian channel at the larger physical scale.
The construction uses the actual block variance at every scale; it
does not assume a critical exponent or a pure-power normalization.

For a fixed integer blocking factor `b>=2`, write

\[
V(L)=\operatorname{Var}_\mu M_{L,0},\qquad s_L=\sqrt{V(L)},
\quad a_{L,b}=s_L/s_{bL},\qquad
\nu_{L,b}=b^3V(L)/V(bL).
\tag{GF1}
\]

The exact map is

\[
Y'_{z}=a_{L,b}\sum_{i\in bz+\{0,\ldots,b-1\}^3}Y_{L,i}
       +\tau\sqrt{1-\nu_{L,b}}\,Z'_z.
\tag{GF2}
\]

It produces the actual `Y_(bL)` law, including every joint dependence.
The normalization factors multiply exactly under composition. The
complete finite-window action has an explicit Gaussian-bridge formula.
Relative entropy and relative Fisher information against the product
Gaussian reference contract by `nu` in finite total dimension.

There is a necessary qualification: the number of fine sites per
coarse site is `b^3`, so the corresponding per-coarse-site estimates
carry the factor `b^3 nu>=1`. The result is not a contraction of the
critical law in an interaction norm. It supplies the exact composition
which was absent from PC, while spatial locality and a critical fixed
point remain open.

The already established original-model variance lower bound
`V(L)>=c L^(13/3)` makes the product of old-noise fractions decay at
least as `b^(-4n/3)`. It also gives a positive lower density of steps
whose old-noise fraction is bounded strictly below one. Those facts
concern observation noise, not disappearance of the physical signal.
Indeed the Fisher information of the normalized magnetic source in
the final observation stays at least `1/(1+tau^2)` at every scale.

## 2. Definitions and actual variance bounds

Let `mu` be the specified infinite-volume, zero-field critical free
nearest-neighbor Ising state. For integer `L>=1`, define disjoint cubes

\[
B_{L,z}=Lz+\{0,\ldots,L-1\}^3,
\qquad M_{L,z}=\sum_{x\in B_{L,z}}\sigma_x,
\]

\[
X_{L,z}=M_{L,z}/s_L,
\qquad Y_{L,z}=X_{L,z}+\tau Z_z,
\qquad \tau>0,
\tag{GF3}
\]

where the `Z_z` are independent standard Gaussians, independent of
the original spins. In particular `E X_(L,z)=0` and `E X_(L,z)^2=1`.
Write `P_(L,tau)` for the entire output law.

Tiling one `bL`-cube by `b^3` translates of an `L`-cube, nonnegative
original two-point correlations and Cauchy--Schwarz give

\[
b^3V(L)\le V(bL)\le b^6V(L).
\tag{GF4}
\]

The lower bound retains the diagonal block variances in their exact
covariance sum. For the upper bound, every pair of block sums has
covariance at most `V(L)`. Thus

\[
b^{-3}\le\nu_{L,b}\le1.
\tag{GF5}
\]

At the actual positive critical coupling, correlations between
distinct finite blocks are positive, so the upper inequality is
strict for `b>=2`. No uniform strict gap is being inferred here.

The scale estimates used below are

\[
cL^{13/3}\le V(L)\le CL^5,
\qquad L\ge1.
\tag{GF6}
\]

The upper bound follows by summing the original pointwise infrared
bound over one label in the cube and its displacement. The lower
bound is the already derived BL5--BL11 of session 2's
[boundary-load.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/boundary-load.md),
also used in session 4's AV3. Those derivations and their stated
assumptions were read at the baseline above. The published input is
Duminil-Copin--Panis, Theorem 1.3 / equation (1.13), together with its
infrared estimate (1.6) and MMS comparisons. The primary text was
consulted: [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2).

For clarity, the existing lower-bound mechanism is as follows. Write
`g(n)=G(n e_1)`, `chi_R=sum_(|x|<=R)G(x)` and
`H_R=sum_(k<=R)(k+2)g(k)`. The published critical three-dimensional
inequality is `g(n)>=c/(chi_(4n)+n H_(4n))`. MMS implies
`sum_(k<=4n)(k+1)^2g(k)<=C chi_(4n)`. Splitting `H_(4n)` at
`sqrt(chi_(4n))` and using the infrared upper bound gives
`H_(4n)<=C sqrt(chi_(4n))`. Hence
`g(n) sqrt(chi_(4n))>=c/n`; the lower MMS comparison on an `l1`
ball gives `chi_(4n)>=c n^3g(n)`, so `chi_R>=cR^(4/3)`.
Restricting both spin labels to an interior subcube proves the
variance bound. Centered cubes in BL and the half-open cubes here
contain translates of one another at comparable side lengths;
positivity absorbs this change of convention into `c,C`.

Equation (GF6) is an input with its original provenance, not a new
variance theorem of this note. The exact map GF2 and the entropy
identities below need only GF4. A weaker lower bound on variance
would give the corresponding weaker noise-decay exponent.

## 3. Exact one-step law and full action

For a finite coarse window `Lambda`, let `Lambda^fine` contain the
`b^3` fine sites in each of its blocks. Put `d=|Lambda|` and
`D=b^3d`. Let `P_b:R^D -> R^d` be normalized block summation:

\[
(P_b y)_z=b^{-3/2}\sum_{i\in bz+\{0,\ldots,b-1\}^3}y_i,
\qquad P_bP_b^{\mathsf T}=I_d.
\tag{GF7}
\]

Set `A=sqrt(nu) P_b`; equivalently its nonzero entries are
`a_(L,b)`. Then `AA^T=nu I_d`, and GF2 reads

\[
Y'=AY+\tau\sqrt{1-\nu}\,Z'.
\tag{GF8}
\]

The spin part of `AY` is exactly

\[
a_{L,b}\sum_{i\in bz+\{0,\ldots,b-1\}^3}X_{L,i}
 =M_{bL,z}/s_{bL}=X_{bL,z}.
\tag{GF9}
\]

Its old Gaussian noise is independent between different coarse
blocks and has variance `tau^2 nu`. Adding the fresh independent
noise in GF8 yields variance `tau^2`. It remains independent of all
original spins. This proves equality of every joint output marginal,
and hence

\[
\boxed{\mathcal R_{L,b,\tau}P_{L,\tau}=P_{bL,\tau}.}
\tag{GF10}
\]

The rule defines an actual local Markov kernel on arbitrary input
laws, not just an identity requiring access to the hidden spins.
The coefficients are chosen using the actual zero-source variances;
once chosen, they are fixed numbers in the kernel.

### Complete finite-window action

Let `gamma_tau^D` be the product centered Gaussian law of variance
`tau^2`, and let `f=exp(H)` be a normalized density relative to it.
The map GF8 preserves the product Gaussian reference:

\[
\mathcal R_{L,b,\tau}\gamma_\tau^D=\gamma_\tau^d.
\tag{GF11}
\]

Under this Gaussian reference, the reverse conditional law of the
fine vector given the coarse vector `y` is

\[
Y\mid Y'=y\ \sim\
N\!\left(A^{\mathsf T}y,
         \tau^2(I_D-A^{\mathsf T}A)\right).
\tag{GF12}
\]

Therefore the complete output density and action are

\[
\boxed{\begin{aligned}
f'(y)&=E\,f\!\left(A^{\mathsf T}y+
          \tau(I_D-A^{\mathsf T}A)^{1/2}Z\right),\\
H'(y)&=\log E\exp H\!\left(A^{\mathsf T}y+
          \tau(I_D-A^{\mathsf T}A)^{1/2}Z\right).
\end{aligned}}
\tag{GF13}
\]

Here `Z` is standard Gaussian in `R^D`. This follows by changing
measure by `f(Y)` in the reference joint Gaussian law and then
conditioning on `Y'`. It retains every dependence in `H`; neither
the complete action nor its nonlinear terms are truncated.

For the actual Ising-derived input, `H` is precisely the complete
finite-window action PC13 on `Lambda^fine`; GF13 equals PC13 at
scale `bL` on `Lambda`. The old variables outside `Lambda^fine`
have already been marginalized in that finite-window action.
Consequently this formula does not assume spatial locality or a
summable interaction representation for `H`.

## 4. Exact composition and the noise cocycle

Take two successive factors `b_1,b_2`. The deterministic matrices
multiply to direct summation over `(b_1b_2)^3` fine blocks, because

\[
a_{L,b_1}a_{b_1L,b_2}=a_{L,b_1b_2}.
\tag{GF14}
\]

The old-noise fractions obey

\[
\nu_{L,b_1}\nu_{b_1L,b_2}=\nu_{L,b_1b_2}.
\tag{GF15}
\]

If the two stages use independent fresh noises, their total new
noise covariance is

\[
\tau^2[(1-\nu_1)\nu_2+(1-\nu_2)]I
 =\tau^2(1-\nu_1\nu_2)I.
\tag{GF16}
\]

Thus the composed kernel agrees in law with the direct kernel GF2
for factor `b_1b_2`, even on arbitrary input laws. The same holds
for every finite number of stages and every sequence of integer
blocking factors with the aligned partitions used above.

For `L_j=b^jL_0`, define the susceptibility per block volume

\[
\overline\chi(L)=V(L)/L^3.
\]

Then the exact surviving fraction of initial observation noise is

\[
\prod_{j=0}^{n-1}\nu_{L_j,b}
 =\frac{\overline\chi(L_0)}{\overline\chi(L_n)}.
\tag{GF17}
\]

All omitted noise has been replaced with fresh noise to maintain
the prescribed final `tau`; GF17 does not say that total noise
variance decreases in the output law.

## 5. Source and cumulant identities under the real map

For any finite real coarse source vector `t`, let `K_L(t)` denote
the log moment generating function of the appropriate finite
`Y_L` vector. The exact Markov kernel gives

\[
K_{bL}(t)=K_L(A^{\mathsf T}t)
       +\frac{\tau^2(1-\nu)}2\|t\|_2^2.
\tag{GF18}
\]

The source is rescaled and spread to the true constituent blocks;
it is not held fixed when two physical scales are compared.
For every order `k>=3`,

\[
\operatorname{cum}(Y'_{z_1},\ldots,Y'_{z_k})
 =a_{L,b}^k\!
 \sum_{i_1\in B_b(z_1)}\cdots\sum_{i_k\in B_b(z_k)}
 \operatorname{cum}(Y_{i_1},\ldots,Y_{i_k}).
\tag{GF19}
\]

Repeated labels are allowed; Gaussian addition contributes only
to the second cumulant. The covariance gains the exact diagonal
term `tau^2(1-nu)I`. Thus a nonzero higher cumulant is not replaced
by a Gaussian surrogate, although its properly normalized
large-scale survival remains unproved.

For homogeneous fields, with the pressure increment per current
coarse site,

\[
p_{bL,\tau}(t)
 =b^3p_{L,\tau}(a_{L,b}t)
    +\frac{\tau^2(1-\nu_{L,b})t^2}{2}
 =(bL)^3P(t/s_{bL})+\frac{\tau^2t^2}{2}.
\tag{GF20}
\]

The usual vanishing physical boundary/volume correction identifies
the finite-window pressure with the original pressure increment
`P`. The last equality also follows directly from PC39. In
particular no singular pressure term has been dropped by the map.

## 6. Product-Gaussian entropy and Fisher estimates

For a smooth normalized density `f` relative to `gamma_tau^D`, set

\[
\mathcal E_D(f)=\int f\log f\,d\gamma_\tau^D,
\qquad
\mathcal I_D(f)=\int |\nabla\log f|^2f\,d\gamma_\tau^D.
\tag{GF21}
\]

These are relative entropy and relative Fisher information against
the product observation-noise reference. They are not entropies
relative to the actual critical output law.

### Exact score transfer

Differentiating GF13 gives

\[
\nabla H'(Y')
 =A\,E_{f}\!\left[\nabla H(Y)\mid Y'\right],
\tag{GF22}
\]

where the conditional expectation is in the reference Gaussian
joint law tilted by `f(Y)`. Conditional Jensen and `AA^T=nu I`
give

\[
\boxed{\mathcal I_d(f')\le\nu\mathcal I_D(f).}
\tag{GF23}
\]

More generally the Euclidean norm of the full score vector obeys
`||grad H'(Y')||_p <= sqrt(nu)||grad H(Y)||_p` whenever the latter
is finite. At a specific coarse site, the sharper intermediate
bound retains the squared sum of its constituent score coordinates;
replacing it by a sum of coordinate squares incurs the `b^3`
count below. No spatial decay of the scores is implied.

### Relative entropy contraction and its proof

Let `Q` be the pushforward of the input by `P_b`. Orthogonal
projection preserves the Gaussian reference, so data processing
gives `D(Q||gamma_tau^d)<=mathcal E_D(f)`. After that projection,
GF8 is the Ornstein--Uhlenbeck channel

\[
x\longmapsto\sqrt\nu\,x+\tau\sqrt{1-\nu}\,Z.
\tag{GF24}
\]

For completeness, its entropy contraction follows from elementary
semigroup identities. Write `T_t` for its density operator with
coefficient `e^(-t)` and generator `tau^2 Delta-x dot grad`.
Gaussian integration by parts and the gradient commutation give

\[
-\frac d{dt}\mathcal E(T_tg)=\tau^2\mathcal I(T_tg),
\qquad
\mathcal I(T_tg)\le e^{-2t}\mathcal I(g).
\tag{GF25}
\]

For smooth positive bounded densities, the first formula integrates
to `mathcal E(g)=tau^2 int_0^infinity mathcal I(T_tg)dt`, since the
Gaussian semigroup tends to its constant mean. The second follows
from `grad T_tg=e^(-t)T_t grad g` and conditional Cauchy--Schwarz.
Apply it to `T_ug` and integrate in `u` to obtain
`mathcal E(T_tg)<=e^(-2t)mathcal E(g)`.
Approximation by bounded positive smooth densities extends the
inequality to finite relative entropy; the Fisher inequality is
understood whenever its right side is finite. The actual finite
Gaussian mixtures in GF3 have the required finite quantities.
Consequently

\[
\boxed{\mathcal E_d(f')\le\nu\mathcal E_D(f).}
\tag{GF26}
\]

The standard Gaussian entropy contraction is included with its
derivation to identify exactly the reference and the factor being
used; it is not claimed as a new abstract inequality.

### The volume factor cannot be omitted

Define per-site finite-window budgets by
`e_D=mathcal E_D/D` and `i_D=mathcal I_D/D`. Since `D=b^3d`,

\[
e_d(f')\le b^3\nu\,e_D(f),\qquad
i_d(f')\le b^3\nu\,i_D(f).
\tag{GF27}
\]

The kinematic lower bound GF5 gives `b^3 nu>=1`. Thus even this
displayed universal coefficient is never a strict per-site
contraction. For the actual law, the separate PC bounds give

\[
\mathcal E_d(f_{L,\tau})\le d/(2\tau^2),\qquad
\mathcal I_d(f_{L,\tau})\le d/\tau^4
\tag{GF28}
\]

directly at every scale. Those bounds close a finite-window weak
class but do not supply a vanishing entropy density, a locality
radius, or convergence to a Gaussian critical state.

Nor does GF26 assert
`D(RP||RQ)<=nu D(P||Q)` for arbitrary reference laws `Q`.
Its strengthened coefficient uses the product Gaussian reference.
For general pairs the unconditional claim supplied by the Markov
kernel is ordinary data processing with coefficient one.

## 7. Actual critical variance forces frequent noise renewal

Let `L_j=b^jL_0` and `r_j=-log_b nu_(L_j,b)`. By GF5,

\[
0\le r_j\le3,
\qquad
\sum_{j=0}^{n-1}r_j
 =\log_b\frac{\overline\chi(L_n)}{\overline\chi(L_0)}.
\tag{GF29}
\]

From GF6 there are positive constants depending on `L_0` such that

\[
c_{L_0}b^{-2n}
\le\prod_{j=0}^{n-1}\nu_{L_j,b}
\le C_{L_0}b^{-4n/3}.
\tag{GF30}
\]

This polynomial range does not identify a limiting one-step ratio.
It is a telescope controlled by already proved original-model
variance bounds.

For a finite-prefix statement, choose `C_0>=0` such that
`sum_(j<n)r_j >= (4/3)n-C_0` for every `n`. For `0<alpha<4/3`,
let

\[
N_\alpha(n)=\#\{0\le j<n:\nu_{L_j,b}\le b^{-\alpha}\}.
\]

Bounding a good increment by three and every other one by alpha
proves

\[
\boxed{
N_\alpha(n)\ge
\frac{(4/3-\alpha)n-C_0}{3-\alpha},\qquad
\liminf_{n\to\infty}\frac{N_\alpha(n)}n
 \ge\frac{4/3-\alpha}{3-\alpha}>0.
}
\tag{GF31}
\]

On these steps the new independent-noise variance is at least
`tau^2(1-b^(-alpha))`. This is an actual-scale result on the
prescribed block grid. The elementary growth-counting mechanism
is the same type used for regular scales elsewhere in the
repository; the new application is to the exact Gaussian
normalization/noise cocycle, not a new general counting principle.

The finite total entropy/Fisher factor after `n` stages is the
product in GF30. But the corresponding input window contains
`b^(3n)` times as many sites. The coefficient in per-output-site
estimates is therefore `b^(3n) prod nu`, bounded between positive
constants times `b^n` and `b^(5n/3)`. This explicitly prevents
turning the noise renewal estimate into a full-law Gaussianization
claim by suppressing the growing input volume.

## 8. The normalized physical magnetic tangent survives

Fix a final physical block of side `L`, and consider the original
source family

\[
d\mu_h=\frac{e^{hX_{L,0}}}{E_\mu e^{hX_{L,0}}}\,d\mu.
\tag{GF32}
\]

Observe it with the same Gaussian kernel, without changing that
kernel or its zero-source normalization. At `h=0`, the score of
the observed law of `Y_(L,0)` is

\[
\left.\partial_h\log p_h(Y_{L,0})\right|_{h=0}
 =E[X_{L,0}\mid Y_{L,0}].
\tag{GF33}
\]

Its Fisher information satisfies

\[
\boxed{
\frac1{1+\tau^2}
\le\operatorname{Var}(E[X_{L,0}\mid Y_{L,0}])\le1.
}
\tag{GF34}
\]

For the lower bound, `Cov(X,Y)=1` and `Var(Y)=1+tau^2`;
projecting the conditional mean onto the linear statistic Y and
applying Cauchy--Schwarz gives the result. The upper bound is total
variance. Adding other output observations cannot reduce this
information. Therefore GF34 applies to every finite scale on
the exact orbit, regardless of how small the fraction of initial
observation noise in GF30 has become.

This concerns the natural observation of the physically tilted
spin law. It differs from directly tilting the zero-source output
law by `exp(hY)`. For the latter experiment,

\[
E_Z e^{hY-\tau^2h^2/2}=e^{hX}
\tag{GF35}
\]

does preserve the spin marginal after using the full zero-source
decoder, but the conditional output noise is shifted by
`tau^2 h`. The two joint experiments have different source scores.
This distinction matches the source-generator/observation distinction
in session 2's randomized-record work. Neither GF34 nor GF35 is a
lower bound on a normalized fourth cumulant or a non-Gaussian limit.

## 9. Optional scale-dependent observation noise

The exact law composition extends to a chosen positive sequence
`tau_L` whenever

\[
\tau_{bL}^2\ge\nu_{L,b}\tau_L^2.
\tag{GF36}
\]

Replace the added noise in GF2 by variance
`tau_(bL)^2-nu_(L,b)tau_L^2`. The resulting output is
`X_(bL)+tau_(bL)Z`, and telescoping gives the same direct kernel
over many stages. After dividing input and output by their noise
standard deviations, the product standard Gaussian reference is
preserved and the entropy contraction coefficient becomes

\[
\widetilde\nu_{L,b}
 =\nu_{L,b}\tau_L^2/\tau_{bL}^2\le1.
\tag{GF37}
\]

Relative Fisher information in these noise-normalized coordinates
has the same coefficient. In physical Y coordinates its units must
also be rescaled; no unchanged Fisher factor is asserted there.
This optional extension records the exact admissibility condition
for changing observational smoothing along a mesh-dependent flow.

## 10. Remaining interface

The family has now both an exact complete finite-window action and
an exact local Markov composition across arbitrary finite numbers
of aligned block steps. Actual-scale noise renewal and weak
Gaussian-reference control are quantified. These statements use
the original critical spin law throughout and preserve its bulk
source information.

They still do not supply a scale-uniform spatial decomposition of
the complete actions. PC's extreme-record area lower bound remains
applicable at each finite scale. The action topology needed for a
critical fixed point must handle that strong or rare-record part,
and must compare physically rescaled source coordinates rather
than only total entropy relative to independent observation noise.
The cocycle `s_L/s_(bL)` is specified by actual variances; proving
its convergence to a pure power with a fixed nonzero amplitude is
another unpaid input. Full-mesh uniqueness, a nonzero nonlinear
critical response and the OS/Möbius conclusions remain open.

The companion [gaussian-field-equivalence.md](gaussian-field-equivalence.md)
provides quantitative two-scale comparisons with the original distribution
field, including all Schwartz mixed moments when its stated bounds apply.
[spatial-information-localization.md](spatial-information-localization.md)
constructs a weaker finite-range action approximation with its physical
block-length cost explicit; neither comparison is an unproved uniform
interaction contraction.

## Sources and derivation record

* [collective-channel-curvature.md](collective-channel-curvature.md),
  PC12--PC26 and PC38--PC41: actual Gaussian coordinate, exact full
  action, finite-window compactness and initial source identities.
* Session 2, [boundary-load.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/boundary-load.md),
  BL5--BL11, read at the snapshot above; session 4,
  [annular-variance.md](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/annular-variance.md),
  AV3, credits the same all-radius variance input. Their lower bound
  is reused rather than claimed as new.
* Hugo Duminil-Copin and Romain Panis, *New lower bounds for the
  (near) critical Ising and phi4 models' two-point functions*,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Theorem
  1.3 / (1.13), (1.6), and the MMS comparison in footnote 1. The
  exact original-model scope of the imported lower bound is
  retained in Section 2.
* The Gaussian entropy contraction in GF25--GF26 is a standard
  semigroup fact, with the required derivation given here. The
  block action formula, cocycle application, dimension accounting
  and magnetic observation bound are also derived explicitly.

No numerical computation or independent revalidation of unchanged
previous results was used. This note does not claim literature
priority for standard Gaussian channel or information identities.

