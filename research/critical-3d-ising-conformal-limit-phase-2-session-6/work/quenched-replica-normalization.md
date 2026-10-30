# Quenched higher-replica limits and summable random normalization drift

Date: 2026-10-29, America/Los_Angeles. Fourteenth exploration batch.
Starting main: 72fac8dfd3ce22046613bbb7708529c565556f4f.
The root guide and complete unit entry were read. Other units remain
read-only. These are exploratory author derivations from the stated
inputs, without independent certification or a literature-priority claim.

## 1. The stronger statement concerns the revealed environment

Take finitely many independent copies of the original critical free
nearest-neighbor Ising state. For a replica label set \(A\), let
\[
 \tau_x^A=\prod_{a\in A}\sigma_x^a,\qquad
 k(A)=|A|,\qquad
 B_{k,R}=\sum_{|z|_\infty\le R}G(z)^k,\qquad
 \mathcal T_R^A(f)=\frac{\sum_xf(x/R)\tau_x^A}
                            {\sqrt{R^3B_{k(A),R}}}.
 \tag{QR1}
\]
The higher-replica theorem HR3--HR4 already gives joint independent
white-noise limits for every finite collection \(\mathcal A\) of
distinct labels with \(k(A)\ge3\). It also supplies quantitative
errors for every fixed Schwartz mixed moment. We adopt those
results, not a Gaussian replacement of the spin configurations.

Choose a deterministic set \(B\) of replica labels to reveal, and
reveal their entire infinite configurations:
\[
 \mathcal E_B=\sigma(\sigma_x^b:x\in\mathbb Z^3,\ b\in B).
 \tag{QR2}
\]
Assume that every observed higher product still has an unrevealed
constituent:
\[
                       A\setminus B\ne\varnothing
                          \qquad(A\in\mathcal A).
 \tag{QR3}
\]
The remaining replicas retain their original independent Ising
laws after this conditioning. The conditional distribution of the
array in (QR1) is denoted by \(\Pi_R^B\), and \(\nu\) is the
law of the corresponding independent unit white noises.

The results proved here are:

* For every rank at least three, fixed conditional Schwartz moments
  approach their white-noise values in \(L^2\) of the revealed
  environment. The errors are \(O((\log R)^{-1/8})\), improved
  to \(O(R^{-1/4})\) if all ranks are at least four. The conditional
  whole-field law converges in probability, including every fixed
  Wasserstein order in the Hilbert space specified below.
* For ranks at least four, use the already available fixed amplitudes
  \(b_k=\sum_zG(z)^k<\infty\) and normalize instead by
  \(b_k^{-1/2}R^{-3/2}\). Then the conditional field law and all
  Schwartz moments converge for almost every revealed environment
  along **all real radii**. Every fixed conditional mixed moment
  has absolutely integrable logarithmic-radius derivative, with an
  expected tail bounded by \(CR^{-1/4}\).
* The corresponding conditional Gaussian-source variance has the
  same deterministic pure-power amplitude, almost surely. Its
  inverse normalizer has absolutely integrable drift relative to
  that pure power. The revealed configurations can be all but one
  of the constituents of each product.
* Assuming \(b_3<\infty\), the stronger all-real almost-sure and
  summable-drift conclusions also hold for every all-cubic finite
  array. A two-contraction improvement and actual-covariance centering
  avoid any extra logarithmic summability assumption on its tail.

Qualitative factorization against proper revealed subsets is
already implicit in HR42--HR45. The new steps are the quantitative
two-copy bound and the dilation derivative, which yield almost-sure
all-real-scale convergence and summable random normalization drift.
Conditioning on a complete constituent set is excluded for an exact
reason in Section 7; the full higher product is then already known.

These are results about higher-replica composites, or equivalently
about a remaining Ising field with specified random sign multipliers.
They do not identify the original one-replica magnetic law or amplitude.

## 2. The inherited quantitative input and two conditional copies

Use the fixed seminorm
\[
 b_4(f)=\max_{|\gamma|\le2}
             \sup_u(1+|u|_2^2)^4|\partial^\gamma f(u)|.
 \tag{QR4}
\]
HR4 and HR36--HR37 allow this choice \(M=4\), independently of
the fixed moment order. For any finite occurrence list, allowing
repeated labels and repeated probes, their moment comparison is
\[
 \left|E\prod_{j=1}^m\mathcal T_R^{A_j}(f_j)
                  -E\prod_{j=1}^mW^{A_j}(f_j)\right|
        \le C_{m,\mathbf A}\Delta_R\prod_jb_4(f_j),
 \tag{QR5}
\]
where we may take
\[
 \Delta_R=
 \begin{cases}
 [\log(2+R)]^{-1/4},&\min_A k(A)\ge3,\\
 R^{-1/2},&\min_A k(A)\ge4.
 \end{cases}
 \tag{QR6}
\]
Every fixed moment has a corresponding uniform bound by the same
product of seminorms. Constants depend on the finite label system
and moment order, not on the locations in the original configurations.

For each unrevealed label \(a\notin B\), introduce two independent
original replicas \(a^{(1)},a^{(2)}\), independent of the common
revealed replicas. The label set in copy \(j\) is
\[
 A^{(j)}=(A\cap B)\cup
                    \{a^{(j)}:a\in A\setminus B\}.
 \tag{QR7}
\]
By (QR3), no label in the first copied array equals a label in
the second. Within each array, distinct original labels remain
distinct. All cardinalities are preserved. Conditional on
\(\mathcal E_B\), the two arrays are independent copies of
the exact conditional field, not merely arrays with the same
two-point functions.

For a real mixed monomial
\[
 P_R=\prod_{j=1}^m\mathcal T_R^{A_j}(f_j),\qquad
 c_P=E\prod_{j=1}^mW^{A_j}(f_j),\qquad
 M_R^B=E(P_R\mid\mathcal E_B),
 \tag{QR8}
\]
this copying gives the exact identity
\[
 E|M_R^B-c_P|^2
       =E(P_R^{(1)}P_R^{(2)})-2c_P EP_R+c_P^2.
 \tag{QR9}
\]
The white-noise leading term in the first expectation is \(c_P^2\),
since the two copied label arrays are disjoint as label sets.
Apply (QR5) at orders \(m\) and \(2m\). The leading terms cancel,
and the Gaussian bound for \(c_P\) pays its coefficient. We obtain
\[
 \boxed{\quad
 \|E(P_R\mid\mathcal E_B)-c_P\|_2
       \le C_{m,\mathbf A}\sqrt{\Delta_R}\prod_jb_4(f_j).
 \quad}
 \tag{QR10}
\]
Real and imaginary parts give the analogous complex-probe statement.
Linear combinations give it for any fixed polynomial in finitely
many probes. There is no growing-degree or entire real-source
bound in this statement.

The same copying gives a qualitative bounded-test version directly.
For bounded continuous \(H\) of the array of distribution fields,
HR3 applied to the two copied arrays yields
\[
 \|E[H(\mathcal T_R)\mid\mathcal E_B]-\nu H\|_2\longrightarrow0.
 \tag{QR11}
\]
Boundedness permits the product expectation to pass to the joint
limit. In particular this is uniform factorization against every
\(\mathcal E_B\)-measurable test of sup norm at most one, even
when that test is a joint nonseparable function of the revealed
configurations and varies with \(R\).

## 3. Whole-field conditional laws and integrable likelihoods

For precision, use the Hermite spaces
\[
 \|T\|_{-q}^2=\sum_{\alpha\in\mathbb N^3}
                  (1+|\alpha|)^{-2q}|T(h_\alpha)|^2,
 \qquad q=10,11.
 \tag{QR12}
\]
For an array, sum these squares over its finitely many labels.
These spaces are separable Hilbert spaces; bounded subsets of
\(H_{-10}\) are relatively compact in \(H_{-11}\), by truncating
the Hermite expansion. The embedding into \(\mathcal S'\) is
continuous. Lattice fields at each fixed \(R\) belong to these
spaces, using the already paid weighted evaluation estimate ND5.

The usual Hermite ladder operators and weighted \(H^2\) evaluation
give the explicit sufficient bounds
\[
 b_4(h_\alpha)\le C(1+|\alpha|)^6,\qquad
 b_4(\mathscr D h_\alpha)\le C(1+|\alpha|)^7,
 \quad \mathscr D f=-\tfrac32f-u\cdot\nabla f.
 \tag{QR13}
\]
For the first estimate, the weight has polynomial degree eight,
the source derivatives have order at most two, and Sobolev
evaluation costs at most two more derivatives, for total ladder
degree twelve. The second adds at most two. There are
\(O((1+n)^2)\) indices at level \(n\).
Thus all sums below converge with the fixed exponent \(q=10\).

The moment bound accompanying (QR5), Minkowski, and (QR13) give
\[
 \sup_R E\|\mathcal T_R\|_{-10}^{p}<\infty
                         \qquad(0<p<\infty).
 \tag{QR14}
\]
More explicitly, expand \(\|\mathcal T_R\|_{-10}^{2m}\) as a
sum of products of squared Hermite coefficients, apply (QR10)
to each term, and then sum by Minkowski. The coefficient for
each Hermite index is bounded by
\((1+n)^{-20}(1+n)^{12}\), whose level sum is finite.
If \(N_{m,R}^B=E(\|\mathcal T_R\|_{-10}^{2m}\mid\mathcal E_B)\)
and \(n_m=E\|W\|_{-10}^{2m}\), the result is
\[
                       \|N_{m,R}^B-n_m\|_2
                              \le C_m\sqrt{\Delta_R}.
 \tag{QR15}
\]
One first uses finite Hermite sums, then their uniform bounds
and monotone convergence. The white-noise moments are finite
by the same summability of Hermite weights.

Here is a direct conditional compactness argument. From any
sequence \(R_n\to\infty\), choose a further subsequence on
which \(\sum_n\Delta_{R_n}<\infty\). Chebyshev and (QR10),
(QR15) give almost-sure convergence of all finite Hermite
polynomial moments and of the displayed norm moments, on one
common event. The norm bound gives conditional tightness in
\(H_{-11}\); the finite Hermite moments identify the unique
limit as independent white noise. Higher norm moments pay
uniform integrability. Therefore, for every \(1\le p<\infty\),
\[
 \boxed{\quad
 W_p^{H_{-11}}(\Pi_R^B,\nu)\longrightarrow0
                  \quad\hbox{in probability},\qquad
 E W_p^{H_{-11}}(\Pi_R^B,\nu)^p\longrightarrow0.
 \quad}
 \tag{QR16}
\]
The subsequence criterion proves convergence in probability
along all real scales. For the expectation, the elementary
independent coupling upper bound for \(W_p^p\), Jensen, and
the unconditional higher norm moments in (QR14) give uniform
integrability. The result also gives convergence of conditional
probability measures on \(\mathcal S'\).

The quantitative moment estimate allows changing weights on
the revealed environment. If \(L_R\ge0\) is
\(\mathcal E_B\)-measurable, \(EL_R=1\), then
\[
 |E(L_RP_R)-c_P|
    \le C\|L_R\|_2\sqrt{\Delta_R}\prod_jb_4(f_j).
 \tag{QR17}
\]
In particular \(\|L_R\|_2\sqrt{\Delta_R}\to0\) preserves
the higher white array and all its fixed Schwartz moments.
For whole-field tightness under these changing laws, use the
same inequality for the positive finite Hermite norm sums and
then (QR15); their expectations remain uniformly bounded.
For a revealed event \(E_R\) of probability \(p_R>0\),
the error is at most
\[
                  C\sqrt{\Delta_R/p_R}\prod_jb_4(f_j).
 \tag{QR18}
\]
Thus \(p_R/\Delta_R\to\infty\) is a sufficient quantitative
rare-event condition. These statements concern likelihoods on
the revealed replicas. They do not license a likelihood using
an unrevealed complete product, or a real exponential source
for the higher composite without a separate envelope.

## 4. Fixed amplitudes make the dilation derivative summable

Assume now every \(k(A)\ge4\), and write
\[
 b_k=\sum_zG(z)^k<\infty,\qquad
 S_R^A(f)=b_{k(A)}^{-1/2}R^{-3/2}\sum_xf(x/R)\tau_x^A.
 \tag{QR19}
\]
The infrared bound gives
\(0\le b_k-B_{k,R}\le CR^{3-k}\).
Multiplying (QR5) by the factors \((B_{k,R}/b_k)^{1/2}\)
therefore preserves its \(O(R^{-1/2})\) error, and preserves
(QR10), (QR14), (QR15) for the fixed-normalizer array \(S_R\).
This step is only deterministic amplitude conversion; no
derivative of the step function \(B_{k,R}\) is taken.

Let \(D=R\partial_R\). The exact source derivative is
\[
                         D S_R^A(f)=S_R^A(\mathscr D f).
 \tag{QR20}
\]
Schwartz summability justifies it configuration by configuration,
uniformly on compact intervals of \(R>0\). Define conditional
moments by integration over the unrevealed replica configurations;
this gives versions jointly continuous and differentiable in \(R\),
without choosing a separate conditional-expectation version at
each uncountable radius.

The crucial cancellation is exactly white-noise dilation
invariance. Integration by parts gives
\[
 \langle\mathscr D f,h\rangle_{L^2}
                      +\langle f,\mathscr D h\rangle_{L^2}=0.
 \tag{QR21}
\]
Differentiate any Gaussian Wick polynomial by replacing one
source at a time by \(\mathscr D f\). For every paired edge,
its two resulting contributions cancel by (QR21). Consequently
the sum of all such differentiated Gaussian moments is zero.

For \(P_R=\prod_jS_R^{A_j}(f_j)\), let
\(M_R^B=E(P_R\mid\mathcal E_B)\), with the same Gaussian
target \(c_P\). The product rule, (QR10), and this exact
cancellation show
\[
 \boxed{\quad
 \|D M_R^B\|_2
 \le C R^{-1/4}
      \sum_j b_4(\mathscr D f_j)\prod_{i\ne j}b_4(f_i).
 \quad}
 \tag{QR22}
\]
This is the new summable bound. It estimates the entire
dilation derivative, not individual Wick terms with their
nonzero leading constants left uncanceled.

Integrating its \(L^1\) consequence and using Tonelli gives
\[
 \boxed{\quad
 E\int_{R_0}^\infty|D M_R^B|\frac{dR}{R}
                  \le C_{P}R_0^{-1/4}<\infty.
 \quad}
 \tag{QR23}
\]
Hence almost every revealed environment has a finite limit
of \(M_R^B\) along all real radii. Its \(L^2\) convergence
from (QR10) identifies that limit as \(c_P\). In fact,
\[
 \boxed{\quad
 E\sup_{s\ge R}|M_s^B-c_P|\le C_P R^{-1/4}.
 \quad}
 \tag{QR24}
\]
To see the last assertion, write the difference from its
now identified limit as the signed integral of \(D M_s^B\)
and bound it by the absolute tail in (QR23).
No mesh interpolation, almost-sure assertion at isolated
radii, or random subsequence is being substituted for this
all-real-scale conclusion.

## 5. Almost-sure conditional field convergence

The same argument applies to conditional Hilbert norm
moments. Start with a finite Hermite sum for
\(\|S_R\|_{-10}^{2m}\). Its white-noise moment is constant
in \(R\); the differentiated terms cancel as in (QR21).
After (QR22), the additional derivative costs at most one
factor \((1+n)\) in the summation in Section 3. The level
sum is then bounded by \(\sum_n(1+n)^{2+13-20}<\infty\).
Passing to the full sum proves
\[
 E\int_{R_0}^\infty
   \left|D E(\|S_R\|_{-10}^{2m}\mid\mathcal E_B)\right|
                         \frac{dR}{R}
                         \le C_mR_0^{-1/4}.
 \tag{QR25}
\]
Finite sums also give local absolute continuity of the full
conditional norm moment; their derivatives converge in the
corresponding local \(L^2\) space by the same summable envelope.
Its limit is the constant white-noise norm moment, by (QR15).

Take a common probability-one event for all finite Hermite
polynomial moments and all positive integer norm orders.
Equations (QR23), (QR25) hold there along all real radii.
The conditional \(H_{-10}\) second-moment bound gives
tightness in \(H_{-11}\). Every subsequential law has all
finite Hermite moments of \(\nu\), and Gaussian moment
determinacy identifies it. Higher norm moments make all
Schwartz polynomials uniformly integrable and pay every
finite Wasserstein order. We have proved
\[
 \boxed{\quad
 \Pi_{R,\mathrm{fixed}}^B\longrightarrow\nu
       \text{ in }W_p(H_{-11})\text{ for every }1\le p<\infty,
 \quad R\longrightarrow\infty\text{ through all real values},
 \quad\text{for almost every revealed environment}.
 \quad}
 \tag{QR26}
\]
On this one event, all Schwartz mixed moments converge as
well. This follows from whole-field weak convergence and
the uniform conditional norm moments, so it is not restricted
to the initial countable collection of probes. The fixed
and canonical normalizers differ by deterministic factors
tending to one, so the conditional field convergence also
holds for the original array in (QR1) when all ranks exceed
three. The summable derivative statement uses (QR19).

For rank three, the established rate still gives a useful
but weaker assertion. Whenever
\[
                  \sum_n[\log(2+R_n)]^{-1/4}<\infty,
 \tag{QR27}
\]
the Section 3 argument gives almost-sure quenched field and
moment convergence along this specified sequence. For example
\(R_n=\exp(n^{4+\epsilon})\), \(\epsilon>0\), suffices.
The logarithmic bound does not pay (QR23), and no almost-sure
all-real-scale cubic statement is inferred from it. Section 8 obtains
that stronger conclusion under the additional premise \(b_3<\infty\)
by a two-contraction improvement centered at actual covariance.
The unconditional cubic normalizer remains \(B_{3,R}\),
whose finiteness limit is not decided here.

## 6. The quenched Gaussian-source normalizer

Fix a single label set \(A\), \(k=|A|\ge4\), satisfying
(QR3), and use \(g(u)=e^{-|u|^2/2}\). Define
\[
 v_g=\int g^2=\pi^{3/2},\qquad
 V_R^B=E\left[\left(\sum_xg(x/R)\tau_x^A\right)^2
                                      \middle|\mathcal E_B\right],
 \qquad v_R^B=\frac{V_R^B}{b_kR^3},\qquad
 a_R^B=(V_R^B)^{-1/2}.
 \tag{QR28}
\]
The conditional mean of the source is zero: at least one
unrevealed replica has spin-flip symmetry. Thus \(V_R^B\)
is the actual conditional variance. It is strictly positive.
Indeed condition further on all unobserved spins except one
unrevealed constituent at the origin. Its source coefficient
has magnitude \(g(0)=1\), and the nearest-neighbor Ising
finite-energy bound gives
\[
                   V_R^B\ge\operatorname{sech}^2(6\beta_I)>0.
 \tag{QR29}
\]
This also justifies the logarithm on every bounded radius
interval; no nonnegative-field inequality is applied to the
random signed source after revealing the other replicas.

The monomial result gives
\[
 v_R^B\longrightarrow v_g\quad\hbox{almost surely},\qquad
 E\sup_{s\ge R}|v_s^B-v_g|\le CR^{-1/4},\qquad
 E\int_R^\infty|D v_s^B|\frac{ds}{s}\le CR^{-1/4}.
 \tag{QR30}
\]
Consequently
\[
 \boxed{\quad
 R^{3/2}a_R^B\longrightarrow(b_k\pi^{3/2})^{-1/2},
 \qquad
 \int_{R_0}^\infty
       \left|D\log a_R^B+\tfrac32\right|\frac{dR}{R}<\infty
                \quad\hbox{almost surely}.
 \quad}
 \tag{QR31}
\]
The value of \(R_0>0\) does not affect finiteness. Eventually
\(v_R^B\ge v_g/2\), so the logarithmic tail is bounded by
\(v_g^{-1}\int|D v_R^B|dR/R\); its initial compact part
is finite by (QR29) and source differentiability.

One must distinguish this almost-sure assertion from an
unrestricted expectation of an inverse random variance.
For a precise quantitative version put
\[
 \Omega_R=\{\inf_{s\ge R}v_s^B\ge v_g/2\}.
\]
Equation (QR30) gives
\[
 P(\Omega_R^c)\le CR^{-1/4},\qquad
 E\left[\mathbf1_{\Omega_R}
   \int_R^\infty|D\log a_s^B+\tfrac32|\frac{ds}{s}\right]
                    \le CR^{-1/4}.
 \tag{QR32}
\]
No expected reciprocal-variance bound on the complementary
event is asserted. The same conclusions compare \(a_R^B\)
to the actual deterministic inverse variance normalizer:
the latter has the same amplitude and summable drift by
the empty-environment instance of (QR23)--(QR31).

As a concrete example, reveal three complete independent
critical Ising configurations and form
\(\eta_x=\sigma_x^1\sigma_x^2\sigma_x^3\). For almost
every such environment, the remaining original critical
Ising field with coefficients \(\eta_x f(x/R)\) has a
quenched unit-white limit under \(b_4^{-1/2}R^{-3/2}\),
and its Gaussian-source inverse variance satisfies (QR31).
The random multiplier is retained exactly; this is not
the ordinary magnetic normalization without it.

## 7. Sharp reveal scope and adaptive observations

Condition (QR3) is exact for this deterministic white target.
If \(A\subset B\), then \(\mathcal T_R^A(f)\) is already
measurable from the environment. For a nonzero real probe
and \(t\ne0\),
\[
 \left|E[e^{it\mathcal T_R^A(f)}\mid\mathcal E_B]
                          -e^{-t^2\|f\|_2^2/2}\right|
             \ge1-e^{-t^2\|f\|_2^2/2}>0.
 \tag{QR33}
\]
Its conditional law cannot approach the nondegenerate white
target. This does not contradict unconditional HR convergence.

There is a useful finite adaptive extension. An algorithm may
reveal full configurations one at a time, with each next choice
and stopping decision determined only by configurations already
revealed. Its terminal revealed set \(B_R\) may depend on \(R\),
but must satisfy (QR3). The pool of replica labels is fixed
and finite. On the event \(B_R=B\), every selection decision
is \(\mathcal E_B\)-measurable; the remaining configurations
still have their independent original laws. Therefore the
conditional moment given the complete transcript is
\[
 E(P_R\mid\text{transcript})
                  =\sum_B\mathbf1_{\{B_R=B\}}M_R^B.
 \tag{QR34}
\]
The finite sum of the bounds in (QR10) pays its quantitative
convergence. For ranks at least four, take the intersection
of the finitely many probability-one events in Sections 4--5.
The maximum over these \(B\)'s of the all-real-scale errors
tends to zero. Thus the same almost-sure quenched field and
moment convergence holds for these adaptive transcripts,
even if their decision rule varies with radius.

The absolute derivative statements (QR23), (QR31) concern
a fixed revealed set. Arbitrarily fast switching between
different \(B_R\)'s can add unpaid jumps or variation; its
absolute drift is not inferred from (QR34). This is the
same distinction between pointwise amplitude convergence
and an absolute variation budget retained in ND and GD.

## 8. Cubic summability is enough for the stronger quenched conclusion

There is a sharper conditional result at the marginal rank. Assume
\(b_3=\sum_zG(z)^3<\infty\), and take a fixed finite array of
distinct **cubic** label sets. The revealed set still obeys (QR3).
No additional summability of \(b_3-B_{3,R}\) is assumed. Normalize by
\[
 S_R^A(f)=\frac{\sum_xf(x/R)\tau_x^A}{\sqrt{b_3R^3}},
 \qquad |A|=3,\qquad
 \xi_R=\frac1{b_3}\left(\frac{B_{2,R}}R\right)^{3/2}.
 \tag{QR35}
\]
Here and below \(R\ge1\). The uniform weighted seminorm
\(a_4(f)=\sup_u(1+|u|^2)^4|f(u)|\) is bounded by (QR4).

### 8.1 Two disjoint contractions pay the square of the cubic error

The tensor estimate HR25--HR29, with the fixed \(b_3\) in place of
\(B_{3,R}\), gives uniformly bounded tensor norms and
\(\|F_{A,R}(f)\otimes_rF_{A,R}(f)\|^2
 \le C a_4(f)^4\xi_R^2\) for \(r=1,2\).
Thus a proper contraction between two cubic tensors costs
\(C a_4(f)a_4(h)\xi_R\).

Every connected nonleading cubic diagram is a loop-free 3-regular
multigraph with at least four vertices. It has two vertex-disjoint
edges. Indeed, choose an edge \(uv\). If the remaining vertices
had no edge among themselves, their at least six incident slots
would all have to attach to \(u,v\), which have at most four free
slots after their mutual edge. This is impossible. Each selected
pair has one or two mutual edges; three mutual edges would isolate
a leading two-vertex component. Contract all edges inside each
selected pair first. The pairs use disjoint tensors and pay
\(C\xi_R\) each. Merge the remaining tensor blocks as in HR27:
all edges internal to a merged block have already been contracted,
so no self-loop or unsupported trace bound is introduced.

Each nonleading diagram therefore costs \(C\xi_R^2\) times the
probe seminorms. Both hybrid diagrams in HR34--HR35 are nonleading
cubic diagrams, so their geometric mean has the same bound. The
unchanged original-spin GKS/Wick squeeze now gives
\[
 \left|E\prod_{j=1}^mS_R^{A_j}(f_j)
             -E\prod_{j=1}^m Z_R^{A_j}(f_j)\right|
       \le C_{m,\mathbf A}\xi_R^2\prod_j a_4(f_j),
 \quad
 C_R(f,h)=\frac1{b_3R^3}
     \sum_{x,y}f(x/R)h(y/R)G(x-y)^3.
 \tag{QR36}
\]
Distinct labels of \(Z_R\) are independent. Equal labels retain
the **actual** covariance \(C_R\). This comparison covers the
duplicated label arrays in the conditional-copy construction.
It is not a comparison to white covariance at this step.

### 8.2 Cubic summability pays the entire logarithmic error budget

Let \(c_\ell\) be the sum of \(G^3\) on the shell
\(2^{\ell-1}<|z|_\infty\le2^\ell\), with the bounded inner
shell included in \(c_0\). Hölder gives
\(\sum_{\text{shell }\ell}G^2\le C2^\ell c_\ell^{2/3}\).
Consequently
\[
 \frac{B_{2,2^j}}{2^j}
       \le C\sum_{\ell\le j}2^{-(j-\ell)}c_\ell^{2/3}.
\]
The elementary convolution bound on \(\ell^{3/2}\), obtained by
the triangle inequality followed by summing the geometric kernel,
gives
\(\sum_j(B_{2,2^j}/2^j)^{3/2}\le C\sum_\ell c_\ell=Cb_3\).
Monotonicity between dyadic radii therefore proves
\[
 J_3(R):=\int_R^\infty\xi_s\frac{ds}{s}<\infty,
 \qquad J_3(R)\longrightarrow0,
 \qquad J_3(1)\le C.
 \tag{QR37}
\]
No decay exponent or rate for \(J_3\) is presumed.

### 8.3 Centering at actual covariance avoids an unpaid tail integral

Write
\[
 p_R(z)=R^{-3}\sum_x f(x/R)h((x-z)/R),\qquad
 p(v)=\int f(u)h(u-v)\,du.
\]
The exact derivative of \(p_R\) is the Riemann sum of
\(\mathscr D f(u)h(u-v)+f(u)\mathscr D h(u-v)\), at \(v=z/R\).
Its continuum integral is \(-v\cdot\nabla p(v)\), by integration
by parts. A cellwise first-derivative estimate yields, uniformly
in \(z\),
\[
 \left|D p_R(z)+(z/R)\cdot\nabla p(z/R)\right|
  \le\frac C R\bigl[
     b_4(\mathscr Df)b_4(h)+b_4(f)b_4(\mathscr Dh)\bigr].
 \tag{QR38}
\]
For detail, the gradient of each product in the summand is bounded
by the displayed seminorm expression times
\((1+|u|^2)^{-4}\), uniformly in the translation of its second
factor. The supremum of this envelope over lattice cells has a
uniformly bounded Riemann sum; the cell diameter contributes
\(C/R\). Thus the estimate does not require a bound growing with
\(|z|\).

Splitting the convolution at \(|u|=|v|/2\) gives
\(|\nabla p(v)|\le Cb_4(f)b_4(h)(1+|v|^2)^{-4}\).
Its radial integral implies
\[
 \int_R^\infty|(z/s)\cdot\nabla p(z/s)|\frac{ds}{s}
       \le Cb_4(f)b_4(h)\min\{1,|z|/R\}.
\]
Since \(C_R=b_3^{-1}\sum_zG(z)^3p_R(z)\), (QR38) and Tonelli give
\[
 \int_R^\infty|D C_s(f,h)|\frac{ds}{s}
       \le C_{f,h}A_3(R),\qquad
 A_3(R)=R^{-1}+\frac1{b_3}\sum_zG(z)^3\min\{1,|z|/R\}
                  \longrightarrow0.
 \tag{QR39}
\]
The convergence follows by dominated convergence from \(G^3\in\ell^1\).
The constant uses only the fixed \(b_4\) seminorms of the probes and
their \(\mathscr D\) derivatives. This argument pays covariance
drift without asserting logarithmic integrability of
\(b_3-B_{3,R}\), which need not follow from cubic summability.

### 8.4 Compare the differentiated polynomial directly

For \(P_R=\prod_jS_R^{A_j}(f_j)\), put
\(M_R^B=E(P_R\mid\mathcal E_B)\) and
\(c_R=E\prod_jZ_R^{A_j}(f_j)\). Equation (QR9), centered now
at \(c_R\), and (QR36) imply
\[
                  \|M_R^B-c_R\|_2
                      \le C\xi_R\prod_j a_4(f_j).
 \tag{QR40}
\]
Define \(Q_R=DP_R\) by replacing one probe at a time by
\(\mathscr D f_j\), then summing. Its Gaussian comparison value
is exactly \(Dc_R\), because
\(DC_R(f,h)=C_R(\mathscr Df,h)+C_R(f,\mathscr Dh)\).
Apply the same exact two-copy identity to this polynomial:
\[
 E|E(Q_R\mid\mathcal E_B)-Dc_R|^2
   =E(Q_R^{(1)}Q_R^{(2)})-2(Dc_R)EQ_R+(Dc_R)^2.
\]
The actual-covariance Gaussian terms cancel. Expanding the finite
sums and applying (QR36) at orders \(m\) and \(2m\) gives
\[
 \|DM_R^B-Dc_R\|_2
   \le C\xi_R\sum_jb_4(\mathscr Df_j)
                            \prod_{i\ne j}b_4(f_i).
 \tag{QR41}
\]
This compares differentiated polynomials directly; no bound on
an error is differentiated. Every \(c_R\) is a fixed Wick
polynomial in bounded actual covariances, so (QR39) pays its
derivative. Hence
\[
 E\int_R^\infty|DM_s^B|\frac{ds}{s}
             \le C_{P}[J_3(R)+A_3(R)].
 \tag{QR42}
\]
Finite total variation gives almost-sure all-real-scale limits.
Their values are the white moments, identified by the already
paid HR convergence and (QR40). In particular,
\[
 E\sup_{s\ge R}|M_s^B-c_{\rm white}|
             \le C_{P}[J_3(R)+A_3(R)].
 \tag{QR43}
\]

### 8.5 The conditional cubic field and its normalizer

The same Hermite construction as Section 5 applies. A differentiated
squared coefficient costs at most
\(b_4(h_\alpha)b_4(\mathscr Dh_\alpha)
 \le C(1+|\alpha|)^{13}\). The level sum with the fixed
\(H_{-10}\) weights is still \(\sum_n(1+n)^{2+13-20}<\infty\).
Thus all conditional norm moments have integrable drift. On one
common event of probability one, the all-cubic conditional field
converges to independent white noises in \(W_p(H_{-11})\), for
every \(1\le p<\infty\), through all real radii; every Schwartz
mixed moment converges there as well.

For the Gaussian probe, let
\(v_R^B=E[S_R^A(g)^2\mid\mathcal E_B]\), \(|A|=3\).
The quantitative tail is
\[
 E\sup_{s\ge R}|v_s^B-\pi^{3/2}|
       +E\int_R^\infty|Dv_s^B|\frac{ds}{s}
                 \le C[J_3(R)+A_3(R)].
 \tag{QR44}
\]
The finite-energy argument (QR29) applies unchanged. The inverse
raw conditional-variance normalizer therefore satisfies (QR31)
with \(b_k=b_3\), almost surely. The event-restricted expected
logarithmic tail and the complementary probability in (QR32)
are bounded by \(C[J_3(R)+A_3(R)]\). No unrestricted expected
inverse-variance bound is inferred.

This extension is conditional on \(b_3<\infty\), which remains
unproved for the original state. It gives no universal power rate
for its tail. It is stated for an all-cubic array; a mixed
cubic/higher-rank array would require a separate mixed-diagram
argument. The unconditional results in Sections 2--7 keep their
stated broader label scope.

## 9. Sources and remaining original-model questions

The central adopted input is
[higher-replica-normalization.md](higher-replica-normalization.md),
blob `14b6febead047b874e90bf83ecf7589920b34584` at the starting
snapshot. HR3--HR4 and HR36--HR37 give all-real joint white
limits, quantitative fixed moments with \(M=4\), and uniform
moment seminorms. HR14 gives fixed \(b_k\) for \(k\ge4\).
HR42--HR45 already provide qualitative proper-subset
factorization and explain why observing all constituents
is different. Those proofs are adopted without a new audit.

The distribution-space construction uses the same Hermite
evaluation method as ND5 in
[local-normalization-drift.md](local-normalization-drift.md),
with the deliberately stronger negative indices 10 and 11
to sum the quantitative differentiated moment envelopes.
All conditional compactness and limit arguments needed for
the statements above are supplied in Sections 3--5.

The genuinely additional conclusions are the two-copy
quantitative estimate, the cancellation of the white Wick
dilation derivative, absolute conditional moment-drift tails,
almost-sure fixed-amplitude normalization after revealing
an incomplete constituent set, and the conditional cubic extension
from two disjoint contractions centered at actual covariance.
The original cubic summability,
pair-overlap collapse, intrinsic magnetic scaling limit,
magnetic fixed amplitude and full conformal proposition
remain unresolved. No quenched Gaussian theorem here is
substituted for that non-Gaussian one-replica goal.
