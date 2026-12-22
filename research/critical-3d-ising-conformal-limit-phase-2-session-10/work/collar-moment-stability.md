# Linear source-moment stability for the full replica collar

Fourth exploration batch, starting from
`TheorySwampland/ising-model-cache@15b515e7baef229dc48c925aa722bb5cb84227ca`.
This is an author derivation. The original conformal-limit problem
remains open. The result strengthens the previous
[collar bound](replica-collar-width.md) without adding a critical
one-arm rate or an independence assumption on the boundary records.

## 1. Result and scope

Let `Lambda` be a finite induced interior with all its actual boundary
edges, and let `X=sum_x w_x sigma_x`, `w>=0`, be nonzero and supported
inside `Lambda`. Write

\[
 v_0=\langle X^2\rangle_{\Lambda}^{\mathrm f},\qquad
 m=\langle X\rangle_{\Lambda}^{+},\qquad
 Y=X/\sqrt{v_0},\qquad u=m/\sqrt{v_0},\qquad
 s=\sqrt{1+u^2}.
 \tag{CM1}
\]

The free reference removes the actual external edges; the plus law
fixes their exterior endpoints to plus. A replica law is admissible
here if it is nonnegative and satisfies the complete mixed heat-bath
equations at every interior site in every copy. As proved in RL9 and
CW3, its conditional interior law given all boundary records is

\[
 \pi(d\sigma^{(1)},\ldots,d\sigma^{(k)}\mid b_1,\ldots,b_k)
   =\bigotimes_{r=1}^k\gamma_{\Lambda}^{b_r}(d\sigma^{(r)}).
 \tag{CM2}
\]

The joint law of the boundary tuple is arbitrary. The independent
finite-free product is an additional comparison reference; it need
not be a feasible boundary table. One-copy DLR equations alone do
not supply CM2.

For every fixed source-moment degree `p`, the diameter of the
normalized polynomial moments in this augmented family is now

\[
 \boxed{\operatorname{diam}(\text{degree-}p\text{ source moments})
       \le C_{p,k}u(1+u^2)^{(p-1)/2}.}
 \tag{CM3}
\]

Thus the logarithm in CW2 is unnecessary for these Ising source
polynomials. The additional ingredient is a ferromagnetic
**odd-moment bound in the plus law**, not stronger generic
sub-Gaussian continuity. No numerical critical-temperature estimate
is needed for this finite statement.

In particular, for any two admissible laws, including comparison
with the finite-free product,

\[
 \begin{split}
 |E_\pi Y_1^2-E_{\pi'}Y_1^2|&\le4us,\\
 |E_\pi Y_1^4-E_{\pi'}Y_1^4|&\le8\sqrt3\,us^3,\\
 |E_\pi Y_1^2Y_2^2-E_{\pi'}Y_1^2Y_2^2|&\le8us^3.
 \end{split}
 \tag{CM4}
\]

These bounds concern the entire mixed-DLR feasible set. They are
distinct from the sharper actual-free-state current comparison of
session 3 and from the quadratic **self-factorization** error proved
in this batch's [replica-factorization.md](replica-factorization.md).

## 2. The inherited inequalities and the extra odd-moment estimate

The arbitrary-field Ding--Song--Sun bound [P1, Corollary 1.3] implies
on the fixed interior graph

\[
 \operatorname{Var}_{h}(X)\le v_0
 \quad\text{for every real site field }h.
 \tag{CM5}
\]

This is an entrywise covariance comparison summed against
nonnegative weights. Ferromagnetic order also gives
`|E_b X|<=m` for every actual boundary record and for zero field.
Consequently

\[
 E_bY^2\le1+u^2=s^2.
 \tag{CM6}
\]

We use the classical Gaussian pairing inequality for a finite
zero-field ferromagnetic pair graph:

\[
 0\le\left\langle\prod_{j=1}^{2q}\sigma_{x_j}\right\rangle
 \le\sum_{\mathcal P}\prod_{\{i,j\}\in\mathcal P}G(x_i,x_j).
 \tag{CM7}
\]

Occurrences may repeat. The ordinary pairing inequality is not a
new result: see [P2, Lemma 3.3 and (6.44)] and [P3, Section 6,
Gaussian inequality]. Its finite-graph argument is short enough to
record the exact version used here. For a set of distinct even
sources `A` and a distinguished `a in A`, the component of `a` in a
current with sources `A` contains another source. A union bound over
that source in the sourced-plus-sourceless pair, followed by switching,
gives

\[
 \langle\sigma_A\rangle
 \le\sum_{b\in A\setminus\{a\}}
       G(a,b)\langle\sigma_{A\setminus\{a,b\}}\rangle.
 \tag{CM8}
\]

Iterating proves CM7. If two occurrences coincide, the pair using
those two occurrences contributes the reduced correlation because
`G(x,x)=1`; the remaining terms are nonnegative. Induction therefore
extends the same bound to all occurrence lists, without imposing
distinctness on the smeared sums.

Represent the plus field on `Lambda` by one additional ghost spin
`g`, with its ferromagnetic coupling to `x` equal to the total
boundary field at `x`. The augmented graph has zero field. Conditional
on `sigma_g=+1`, its interior law is exactly the plus law in CM1.
Spin-flip symmetry identifies even interior moments with the
unconditioned augmented moments, and odd plus moments with moments
having one insertion of `sigma_g`. Pair that insertion first in CM8
and then use CM7 on the remaining variables. After contraction with
the nonnegative source,

\[
 \boxed{
 \begin{split}
 0\le\langle Y^{2q}\rangle_+
   &\le(2q-1)!!\,\langle Y^2\rangle_+^q
    \le(2q-1)!!s^{2q},\\
 0\le\langle Y^{2q+1}\rangle_+
   &\le(2q+1)!!\,u\,\langle Y^2\rangle_+^q
    \le(2q+1)!!\,u s^{2q}.
 \end{split}}
 \tag{CM9}
\]

Here the even estimate is for `q>=1`, and the odd estimate includes
`q=0`. The key factor `u` in every odd moment would be lost by using
only an absolute sub-Gaussian moment bound. It comes from the
distinguished ghost pairing.

## 3. Monotone odd envelopes replace tail clipping

Use the monotone grand coupling on the fixed interior graph. Every
two boundary fields in the allowed range, including zero, can be
coupled with the same extreme laws so that

\[
 Y^-\le Y_b,Y_c\le Y^+,
 \qquad Y^-\stackrel{\rm law}=-Y^+.
 \tag{CM10}
\]

The intermediate fields need not be ordered with respect to one
another. For odd `p`, the map `y -> y^p` is increasing, so

\[
 E|Y_b^p-Y_c^p|
 \le E[(Y^+)^p-(Y^-)^p]
 \le2p!!\,u s^{p-1}.
 \tag{CM11}
\]

For even `p>=2` and `a>0`, introduce the odd increasing polynomial

\[
 F_{p,a}(y)=\frac p2\left[
       \frac{a}{p-1}y^{p-1}+\frac{1}{a(p+1)}y^{p+1}\right].
 \tag{CM12}
\]

Its derivative satisfies the pointwise inequality

\[
 F'_{p,a}(y)-p|y|^{p-1}
  =\frac{p}{2a}|y|^{p-2}(a-|y|)^2\ge0.
 \tag{CM13}
\]

Hence `|x^p-y^p|` is at most the increment of `F_{p,a}` between
`min(x,y)` and `max(x,y)`, and therefore at most
`F_{p,a}(Y^+)-F_{p,a}(Y^-)` in CM10. Using CM9,

\[
 E|Y_b^p-Y_c^p|
 \le p(p-3)!!\,u s^{p-2}
          \left[a+\frac{(p-1)s^2}{a}\right].
 \tag{CM14}
\]

Take `a=s sqrt(p-1)` and use the convention `(-1)!!=1`. Define

\[
 d_p(u)=c_pus^{p-1},\qquad
 c_p=\begin{cases}
 2p!!,&p\text{ odd},\\
 2p(p-3)!!\sqrt{p-1},&p\text{ even}.
 \end{cases}
 \tag{CM15}
\]

Then `E|Y_b^p-Y_c^p|<=d_p(u)` in a coupling which is uniform over
all the boundary records. In particular `d_1=2u`, `d_2=4us`,
`d_3=6us^2`, and `d_4=8 sqrt(3) us^3`. If `u=0`, the original
monotone source coupling already makes all source values equal,
so every displayed difference vanishes.

This proof controls the change of a polynomial directly. There is
no tail truncation, cutoff chosen as a function of `u`, or
coefficient proportional to the number of source sites.

## 4. Replica products with arbitrary correlated boundary records

For a uniform absolute-moment bound, CM10 gives

\[
 E_b|Y|^{2q}\le
 E|Y^+|^{2q}+E|Y^-|^{2q}
 \le2(2q-1)!!s^{2q}.
 \tag{CM16}
\]

We retain the sharper CM6 at degree two. Convenient constants are

\[
 M_0=1,\quad M_1=s,\quad M_2=s^2,\quad
 M_p=\sqrt{2(2p-1)!!}\,s^p\quad(p\ge3),
 \tag{CM17}
\]

so that `E_b|Y|^p<=M_p`. The final formula for `p>=3` follows by
Cauchy--Schwarz and CM16 at degree `2p`.

Couple two arbitrary boundary tuples in any way. Conditional on
these tuples, use independent grand-coupling random streams for the
different copies. Both outputs have the conditional products CM2.
A telescoping product and the conditional independence of those
streams give, for nonnegative integer `alpha_r` of total degree `p`,

\[
 \boxed{
 \left|E_\pi\prod_rY_r^{\alpha_r}
           -E_{\pi'}\prod_rY_r^{\alpha_r}\right|
 \le\sum_{r:\alpha_r>0}d_{\alpha_r}(u)
                     \prod_{j\ne r}M_{\alpha_j}.}
 \tag{CM18}
\]

For example the `alpha=(2,2)` bound is `2d_2M_2=8us^3`.
All constants are uniform before the boundary tuple is averaged;
its components can therefore have arbitrary dependence. Summing
CM18 against the absolute coefficients of a fixed polynomial proves
CM3. Independent copy flips and permutation symmetry may be imposed
but are not required for this comparison.

## 5. A substantially wider exact Binder acceptance rule

Use the same two-copy objective as CW15:

\[
 A_\pi=E_\pi Y_1^2Y_2^2,\qquad
 B_\pi=E_\pi Y_1^4,\qquad
 \mathcal B_\pi=3-B_\pi/A_\pi.
 \tag{CM19}
\]

The symbols `A_pi,B_pi` here denote raw moment coordinates. For
the actual independent free-state replicas the last expression is
the usual normalized negative fourth cumulant. It is an LP objective
on the larger feasible set even if extra spin-flip constraints were
not imposed there.

For the finite-free reference, `A_0=1` and `1<=B_0<=3`. Put

\[
 \epsilon_A=8us^3,\qquad \epsilon_B=8\sqrt3\,us^3.
 \tag{CM20}
\]

Whenever `epsilon_A<1`, CM4 gives a positive denominator and

\[
 \begin{split}
 A_\pi&\ge1-\epsilon_A,\\
 |\mathcal B_\pi-\mathcal B_0|
 &\le\frac{3\epsilon_A+\epsilon_B}{1-\epsilon_A},\\
 \operatorname{diam}_\pi\mathcal B_\pi
 &\le\frac{3\epsilon_A+\epsilon_B}{(1-\epsilon_A)^2}.
 \end{split}
 \tag{CM21}
\]

For the second line expand `B_0(A_pi-1)-(B_pi-B_0)` and use
`B_0<=3`. For the diameter, join any two moment pairs by their line
segment. Along it, `A>=1-epsilon_A`, `0<=B<=3+epsilon_B`; bounding
the derivatives of `B/A` gives
`epsilon_B/(1-epsilon_A)+(3+epsilon_B)epsilon_A/(1-epsilon_A)^2`,
which simplifies to the stated expression. The moment-difference
bounds between two feasible laws are CM4 themselves, not twice the
reference errors.

To avoid irrational arithmetic, use

\[
 z=u(1+u^2)^2\ge us^3,\qquad
 \epsilon_A\le8z,\qquad\epsilon_B\le14z,
 \tag{CM22}
\]

because `sqrt(3)<7/4`. Thus a sufficient rational finite rule is

\[
 \boxed{
 m^2\le\frac{v_0}{1600^2},\qquad
 \mathcal B_0\ge\frac18
 \quad\Longrightarrow\quad
 \mathcal B_\pi>\frac1{10}\quad\hbox{for every feasible }\pi.}
 \tag{CM23}
\]

Indeed, at `u_*=1/1600`,

\[
 z_* =\frac{6553605120001}{10485760000000000},\qquad
 1-1528z_*=
 \frac{58981422079809}{1310720000000000}>0.
 \tag{CM24}
\]

The latter is exactly the condition
`38z_*/(1-8z_*)<1/40`. Consequently every ratio is at least

\[
 \frac18-\frac{38z_*}{1-8z_*}
 =\frac{1055129400319961}{10433331159039992}
 >\frac1{10}.
 \tag{CM25}
\]

The new [integer/rational checker](collar-moment-certificate.py)
records these acceptance margins in
[collar-moment-certificate.json](collar-moment-certificate.json).
It certifies the finite arithmetic, not the actual critical collar
premise or a positive finite-free Binder interval. The older CW13
rule remains correct; CM23 permits `u<=1/1600` in place of
`u<=2^(-20)`.

The finite normalization enclosure CW7 remains
`v_0<=v_infty<=v_0+m^2`. The floor CM21 can be used directly in the
positive-denominator linear-fractional LP conversion RL15--RL17.
As before, `m(t_+)^2/v_0(t_-)` bounds `u(t)^2` over a certified
coupling interval; no Binder monotonicity is asserted.

## 6. Fixed signed and mixed probes, with the envelope retained

The monotone argument above acts on positive sources. It does not
permit replacing `Y` by a signed probe and retaining CM15 with the
same small constants. There is nonetheless a finite-degree extension.

Let `Z=sum a_x sigma_x/sqrt(v_0(w))`, where `|a_x|<=w_x`, and write
`Z=U-V` using its nonnegative coefficient parts with the same
normalization. For integer `p>=1`, interpolation of
`q(t)=(U+tV)^p` at `t=0,...,p` gives the exact identity

\[
 (U-V)^p=\sum_{j=0}^{p}(-1)^j
       {p+1\choose j+1}(U+jV)^p.
 \tag{CM26}
\]

Each source on the right is nonnegative and is bounded coefficientwise
by `p w` (with `p=1` included). The proof of CM9--CM15, using the
common normalization `v_0(w)`, therefore gives

\[
 E|Z_b^p-Z_c^p|
 \le (2^{p+1}-1)p^p c_p\,u s^{p-1}.
 \tag{CM27}
\]

This is a deliberately loose degree-dependent constant. The reason
is that its plus mean is at most `p u` and its plus second moment
is at most `p^2 s^2`; both follow from the nonnegative covariance
and source domination before applying the same odd envelopes.

For finitely many probes within one copy, use the polarization identity

\[
 Z_1\cdots Z_p=\frac1{p!}
   \sum_{S\subseteq\{1,\ldots,p\}}(-1)^{p-|S|}
                  \left(\sum_{j\in S}Z_j\right)^p.
 \tag{CM28}
\]

If their absolute coefficient envelopes are bounded by fixed
multiples of `w`, every nonempty subset sum has such an envelope as
well. Apply CM27 with that multiple. Uniform absolute moments for
the signed probes follow from the inherited DSS concentration with
the same envelope, as in CW Section 6.1, or from expanding their
two nonnegative parts. Across copies, use the conditional-product
argument of CM18. This proves `O(u)` stability for each fixed mixed
polynomial, with its degree and envelope constants explicit.

Neither this polarization nor CM23 supplies a signed probe's own
variance floor, its own Binder sign, or a bound uniform over an
increasing number of uncontrolled face directions. For the weighted
spectral cycle SP18, expanding a fixed cycle into its signed linear
probes is legitimate, but the sum of their envelope costs still has
to be bounded. Applying CM27 to each of a growing set of modes and
then omitting that cost would not prove SP34.

## 7. What this does and does not pay

The improvement from CW2 to CM3 is uniform over the entire correlated
boundary relaxation. For fixed sources at exact criticality, the
already adopted uniqueness and plus-magnetization continuity make
`u` tend to zero as the collar grows. CM3 quantifies the resulting
source-moment convergence with no logarithmic loss. For growing
sources the small standardized plus response is still a physical
estimate to prove or certify; CM23 has not been verified uniformly
in that regime.

The present theorem compares different one-copy marginals as well
as different couplings between copies. The companion
[factorization note](replica-factorization.md) instead keeps the
law's own common marginal. It uses the diameter `4us` of the
conditional second moment and obtains an `O(u^2)` dependence error.
These statements address different parts of the hierarchy error.
Neither one is an independent-copy assumption in disguise.

All source sites must be genuine interior sites with their full
mixed equations. A central-only seven-site relaxation is still not
eligible for a leaf-supported source. The native-current result of
session 3 remains a separate, more directly usable estimate when
only the actual finite-free Binder is being computed. No all-scale
positive amplitude or conformal covariance follows from the collar
acceptance rule alone.

## Sources and calculation scope

- **P1:** Ding--Song--Sun, *A New Correlation Inequality for Ising
  Models with External Fields*,
  [arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3), Corollary
  1.3, equation (1.4). The arbitrary-field covariance comparison is
  the same published input as CW4; its source and hypotheses were
  reopened, without rerunning any inherited certificate.
- **P2:** Aizenman--Duminil-Copin, *Marginal triviality of the scaling
  limits of critical 4D Ising and phi4 models*,
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Section
  3.1, Lemma 3.3, and the nonnegative Gaussian difference in (6.44).
  Only the finite-graph switching and pairing inequalities are used;
  no four-dimensional critical estimate is imported into dimension
  three. CM8 records the finite-graph proof needed here.
- **P3:** Marcin Lis, *On boundary correlations in planar
  Ashkin--Teller models*,
  [arXiv:2009.12131v2](https://arxiv.org/html/2009.12131v2), Section
  6, Gaussian inequality and its distinguished-source switching
  proof. That section works on general graphs and credits Newman's
  1975 *Gaussian correlation inequalities for ferromagnets* for
  the Ising inequality. Only the independent-Ising case is used.
- **Prior unit work:** [replica-collar-width.md](replica-collar-width.md),
  CW3--CW8, CW15--CW20; [replica-bootstrap-lift.md](replica-bootstrap-lift.md),
  RL9 and RL15--RL17. Their hypotheses and normalization are retained.

The new arithmetic check concerns CM24--CM25 and the elementary
envelope/interpolation coefficient identities only. The analytic
proof is the author derivation above, not a formal or independent
verification. No older exact checker was rerun.
