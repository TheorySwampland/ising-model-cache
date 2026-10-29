# Surface information required by a complete boundary decoder

Date: 2026-10-29 (UTC). Research continuation for session 5 from repository main
`56d8b6748f6528c962bb6f63b45124b61c485f04`. The complete root
`AGENTS.md` and unit `ENTRY.md` were read. This note records forward
finite-model derivations, not an independent review or a solution of
the original conformal-limit problem.

## 1. What this establishes

There is an exact surface information cost when a coarse cell is
required to preserve **all microscopic boundary experiments**. For an
original cubic Ising block of side n, the matrix of all conditional
block laws has rank `2^(6n^2-12n+8)`. Its minimal sufficient statistic
inside the block is the complete inner boundary spin vector. The
actual entropy of any such sufficient record is bounded below by a
positive constant times n squared.

The obstruction has two quantitative approximate forms. An all-record
approximation of the complete crossing action with total error
`o(n^2)` still requires surface-order record entropy. Separately, under
the **actual original Gibbs law**, the mutual information across the
block boundary is bounded below by a positive constant times n
squared. Consequently a subarea boundary code cannot supply a
boundary-independent decoder of the full conditional block law with
small average relative entropy, or even with vanishing average total
variation error on the inner boundary.

The latter statements concern typical-law information, not just rare
adversarial records. They distinguish the source-response entropy
bound in session 2's [response-code construction](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-response-code.md)
from compression of an entire conditional Gibbs kernel. Its source
code remains valid at its stated restricted-source scope.

All estimates below hold at every fixed finite beta>0; set
`beta=beta_c` for the prescribed model. The information being detected
includes ordinary microscopic bonds crossing the interface. It is
not a critical exponent or an obstruction to irreversible observable
renormalization. Exact surface-state retention, as in
[surface-fiber-renormalization.md](surface-fiber-renormalization.md),
has the optimal order of alphabet size for the complete experiment.
The tail contraction in [local-core-absorption.md](local-core-absorption.md)
does not by itself remove this information from the strong reference.

All logarithms and entropies are in nats; divide by log 2 for bits.

## 2. The actual finite block and its boundary

Let n>=2 and put

\[
 Q=\{1,\ldots,n\}^3,\qquad
 S=\partial_{\rm in}Q,\qquad
 \Gamma=\partial_{\rm ext}Q.
 \tag{BI1}
\]

Here S consists of vertices of Q with a nearest neighbor outside Q,
and Gamma consists of their neighbors outside Q. Write

\[
 s=|S|=6n^2-12n+8,\qquad |\Gamma|=6n^2.
 \tag{BI2}
\]

Every u in Gamma has precisely one neighbor i(u) in Q. A vertex i
of S has k_i in {1,2,3} exterior neighbors. With X=sigma_Q and
Y=sigma_Gamma, the complete conditional block kernel is

\[
 p_y(x)=\frac{1}{Z_y}
 \exp\left\{
 H_Q(x)+\beta\sum_{u\in\Gamma}x_{i(u)}y_u
 \right\},\qquad
 H_Q(x)=\beta\sum_{\substack{\langle i,j\rangle\\i,j\in Q}}x_ix_j.
 \tag{BI3}
\]

This is the original pair Ising kernel. It is not an assumed pair
representation of an already compressed action. Every x,y has
positive probability in finite volumes containing Q union Gamma,
and every such finite cylinder has positive probability in the
prescribed infinite-volume Gibbs law.

Set

\[
 p_\beta=\frac{1}{1+e^{12\beta}},\qquad
 v_\beta=\operatorname{sech}^2(6\beta),\qquad
 h_2(p)=-p\log p-(1-p)\log(1-p).
 \tag{BI4}
\]

At an unpinned original spin the conditional probability of either
sign, given all other spins, lies in [p_beta,1-p_beta]. The same
interval holds after conditioning on any subset of the other spins,
by conditional expectation. Consequently, for any finite set A of
unpinned spins and any disjoint conditioned spin set C,

\[
 H(\sigma_A\mid\sigma_C)\ge |A|h_2(p_\beta).
 \tag{BI5}
\]

This follows by exposing A one spin at a time. Neither uniqueness nor
decay of correlations is used. The finite-volume statements below
permit ordinary fixed or free boundary conditions, provided all spins
of Q union Gamma remain unpinned. They pass to the prescribed free
infinite-volume limit through finite-dimensional marginals.

## 3. Exact rank and the minimal sufficient statistic

### 3.1 Arbitrary decoder factorizations have exponentially large rank

Form the matrix P with rows y in {-1,1}^Gamma and columns x in
{-1,1}^Q, with entry P(y,x)=p_y(x). Then

\[
 \boxed{\operatorname{rank}P=2^s.}
 \tag{BI6}
\]

For the upper bound, all columns with the same boundary vector x_S
are proportional: their y dependence in BI3 is identical, while
their H_Q factors are independent of y.

For the lower bound, choose one exterior neighbor u(i) of every
i in S. These exterior vertices are distinct. Fix the other exterior
spins to plus and vary y_{u(i)} independently. For every boundary
pattern z in {-1,1}^S choose one full extension x(z) to Q. The
corresponding square submatrix of P is a positive invertible row
diagonal matrix, followed by

\[
 \bigotimes_{i\in S}
 \begin{pmatrix}e^\beta&e^{-\beta}\\e^{-\beta}&e^\beta\end{pmatrix},
 \tag{BI7}
\]

followed by a positive invertible column diagonal matrix. Each
two-by-two factor has determinant e^(2 beta)-e^(-2 beta)>0. This
proves BI6.

In particular, consider any exact representation through q labels,

\[
 p_y(x)=\sum_{t=1}^q a(t\mid y)K_t(x),
 \tag{BI8}
\]

where a is any stochastic channel and each K_t is a probability law
independent of y. Ordinary matrix rank, without assumptions about
the encoder or decoder fibers, gives

\[
 \boxed{q\ge2^s.}
 \tag{BI9}
\]

This bound is attained by retaining z=x_S: take a(z|y)=p_y(X_S=z)
and let K_z be the original interior law conditioned on X_S=z,
including the deterministic boundary z. The latter law is independent
of y by nearest-neighbor locality. Thus complete kernel preservation
permits volume-to-surface compression, and its exact minimum latent
alphabet is known in this geometry.

### 3.2 A genuine sufficient statistic must identify the boundary

Let T=f(X) be a deterministic statistic of the block. Assume that the
conditional law of X given T under p_y is the same K_T for every y.
For x,x' in one fiber, the likelihood ratio p_y(x)/p_y(x') must then
be independent of y. Flipping one exterior spin u changes its
logarithm by

\[
 2\beta\bigl(x_{i(u)}-x'_{i(u)}\bigr).
 \tag{BI10}
\]

It follows that x_S=x'_S. Conversely x_S itself is sufficient, as
already shown. In particular S-spin information is measurable from
T, and under the actual Gibbs law

\[
 \boxed{H(T)\ge H(X_S)\ge s h_2(p_\beta).}
 \tag{BI11}
\]

The same conclusion holds for a randomized encoder E(t|x), if
sufficiency is required for the actual marked experiment
`X conditional on (T,Y)`. For any t which can be emitted by both
x and x', their likelihood ratio after multiplying by E(t|x) and
E(t|x') still has BI10 as its y variation. Thus one t cannot have
positive encoder probability on two different inner boundary
patterns. This marked-statistic conclusion is stronger than an
arbitrary mixture factorization BI8, for which BI9 is the stated
alphabet assertion.

### 3.3 Exact coding of the exterior kernel parameter

If the proposed code is instead T=f(Y), and one requires
`p_y=K_(f(y))` for each y, its minimal deterministic kernel parameter
is the vector

\[
 b_i(y)=\sum_{u:i(u)=i}y_u,\qquad i\in S.
 \tag{BI12}
\]

Indeed two kernels in BI3 are equal exactly when all their b_i
agree: the logarithmic ratio is a constant plus
`beta sum_i (b_i-b'_i)x_i`, and every x_S occurs. The number of
distinct kernels is therefore

\[
 \prod_{i\in S}(k_i+1)
 =2^{6(n-2)^2}\,3^{12(n-2)}\,4^8.
 \tag{BI13}
\]

Its leading logarithmic order is again the surface area. Moreover
H(T)>=s h_2(p_beta). To see this entropy bound, use the selected
exterior neighbors J={u(i):i in S}, and put R=Y_(Gamma minus J).
Given R, the map Y_J -> (b_i(Y)) is injective. Hence

\[
 H(T)\ge H(b(Y))\ge H(b(Y)\mid R)
 =H(Y_J\mid R)\ge s h_2(p_\beta).
 \tag{BI14}
\]

BI13 is a deterministic kernel-label count; BI9 concerns the more
general possibility of a stochastic mixture of fixed decoder laws.
These are different requirements and should not be conflated.

## 4. Uniform approximation of the complete crossing action

Let T=f(x) be any finite statistic of a full block configuration, and
let A(t,y) and B(x) be arbitrary real functions. Suppose

\[
 \sup_{x,y}\left|
 H_Q(x)+\beta\sum_{u\in\Gamma}x_{i(u)}y_u
       -A(T(x),y)-B(x)\right|\le\epsilon.
 \tag{BI15}
\]

Thus B may absorb every purely internal term and A may contain
arbitrary strong dependence on the coarse record and exterior.
No pair form or smallness of A is assumed. Row normalizations of a
conditional log density can also be included in A.

For x,x' with T(x)=T(x'), the oscillation over y of the difference
of their crossing actions is

\[
 4\beta\sum_{i\in S}k_i\mathbf1_{\{x_i\ne x'_i\}}.
 \tag{BI16}
\]

BI15 bounds this same oscillation by 4 epsilon, because A cancels
and the two remaining error terms each lie in [-epsilon,epsilon].
Consequently every T fiber has weighted boundary Hamming diameter
at most epsilon/beta. In particular, with

\[
 r=\lfloor\epsilon/\beta\rfloor,\qquad
 V_s(r)=\sum_{j=0}^{\min(s,r)}\binom{s}{j},
 \tag{BI17}
\]

the boundary patterns in one fiber lie in a Hamming ball of at most
V_s(r) elements. Choose one representative pattern per nonempty
fiber; no assumption that T depends only on the boundary is needed.
Counting all 2^s boundary patterns and using conditional entropy
give, respectively,

\[
 \boxed{\begin{aligned}
 \log|\operatorname{range}T|&\ge s\log2-\log V_s(r),\\
 H(T)&\ge s h_2(p_\beta)-\log V_s(r).
 \end{aligned}}
 \tag{BI18}
\]

For r/s<=1/2, the usual binomial bound
`log V_s(r)<=s h_2(r/s)` follows by comparing the binomial expansion
of `(p+(1-p))^s` at p=r/s with its first r terms. In particular,

\[
 \epsilon=o(s)\quad\Longrightarrow\quad
 H(T)\ge s h_2(p_\beta)-o(s),\qquad
 \log|\operatorname{range}T|\ge s\log2-o(s).
 \tag{BI19}
\]

If epsilon<beta, every fiber already has a single boundary pattern.
This is an all-record approximation statement about the complete
action. It is stronger than an error on a fixed smooth-source ball.

There is a parallel exterior-code version. Suppose T=f(Y) and

\[
 \sup_{y,x}|\log p_y(x)-\log K_{T(y)}(x)|\le\epsilon,
 \tag{BI20}
\]

where K_t is independent of y. For y,y' with the same T, the
oscillation over x of their log likelihood ratio equals
`2 beta sum_i |b_i(y)-b_i(y')|` and is at most 4 epsilon. After
conditioning on R from BI14, the remaining s exterior bits therefore
have fiber Hamming diameter at most r. The same entropy bound in
BI18 follows from

\[
 H(T)\ge H(T\mid R)
 =H(Y_J\mid R)-H(Y_J\mid T,R).
 \tag{BI21}
\]

The equality uses the deterministic nature of T given (Y_J,R).
Restricting R to any one fixed record also gives the alphabet bound
in BI18. Thus the approximation statement directly covers a code of
the conditional kernel parameter as well as a code of the block.

## 5. A positive surface lower bound on actual mutual information

Let mu be the actual original zero-field Gibbs law, and retain the
notation X=sigma_Q, Y=sigma_Gamma, Z=sigma_S. Define

\[
 m=\lfloor n^2/2\rfloor,\qquad
 c_\beta=
 \frac{\operatorname{sech}^4(6\beta)}{8}
 [\tanh(6\beta)-\tanh(4\beta)]^2>0.
 \tag{BI22}
\]

Then

\[
 \boxed{
 c_\beta m\le I(X;\sigma_{Q^c})
       =I(X;Y)=I(Z;Y)\le s\log2.
 }
 \tag{BI23}
\]

The boundary reduction and upper bound are the familiar classical
Markov-field area bound; see Wolf--Verstraete--Hastings--Cirac,
Equation (2), cited below. The positive lower bound here follows
directly from a set of actual original crossing bonds.

### 5.1 Independent dimers after conditioning

On the face with first coordinate 1, choose m sites (1,j,k) of a
single checkerboard parity in the (j,k) plane, discarding one if
needed. Pair each with (0,j,k) outside Q. Write U for the inner
endpoints and V for their outer partners. The only bonds among
these 2m selected endpoints are the m selected crossing edges.

In a finite original-spin volume containing Q union Gamma, condition
on every other spin. The joint conditional law of U,V factors into
m independent dimer laws of the form

\[
 \rho_{h,k}(u,v)=\frac{e^{\beta uv+hu+kv}}
 {\sum_{a,b=\pm1}e^{\beta ab+ha+kb}},\qquad
 |h|,|k|\le5\beta.
 \tag{BI24}
\]

The bound 5 beta counts the other five nearest neighbors of each
endpoint. It remains valid at ordinary volume boundaries.

For one dimer,

\[
 E[U\mid V=v]=\tanh(h+\beta v),
 \quad
 \operatorname{Cov}(U,V)
 =\frac{\tanh(h+\beta)-\tanh(h-\beta)}2
       \operatorname{Var}(V).
 \tag{BI25}
\]

The marginal mean of V is an average of
`tanh(k+beta U)`, so `Var(V)>=sech^2(6 beta)`.
The difference of hyperbolic tangents in BI25 is even in h and
decreases with |h|. Its minimum over |h|<=5 beta is
`tanh(6 beta)-tanh(4 beta)`. Therefore

\[
 \operatorname{Cov}(U,V)\ge
 \frac{v_\beta}{2}
 [\tanh(6\beta)-\tanh(4\beta)].
 \tag{BI26}
\]

For any pair of bounded sign variables,
`I(U;V)=D(rho||rho_U rho_V)>=Cov(U,V)^2/2`.
Indeed the expectation difference of the bounded observable uv is
at most twice the total variation distance, and classical Pinsker
gives `D>=2 TV^2`. This also appears as the covariance bound in
Equation (5) of the cited paper. Thus every conditional dimer has
mutual information at least c_beta, uniformly in the remaining
microscopic record.

### 5.2 The needed chain identity

It is not valid to assert that arbitrary conditioning decreases
mutual information. The applicable inequality here uses the fact
that the conditioned spins are divided between the two sides of
the interface. Write all inner spins as (U,A), and all outer spins
of the finite volume as (V,C). The chain rule is exactly

\[
 \begin{aligned}
 I((U,A);(V,C))
  &=I(A;C)+I(U;C\mid A)\\
  &\quad+I(A;V\mid C)+I(U;V\mid A,C)\\
  &\ge I(U;V\mid A,C).
 \end{aligned}
 \tag{BI27}
\]

All four terms are nonnegative. Conditional on A,C, BI24 is a
product of m dimers, so its mutual information is the sum of the
m dimer informations and is at least c_beta m. This proves the
lower bound in finite volume.

The nearest-neighbor Markov property gives
`I(sigma_Q;sigma_outside)=I(X;Y)=I(Z;Y)` there: the rest of the
exterior adds no information once Gamma is fixed, and the interior
of Q adds none once S is fixed. Both Z and Y have fixed finite
alphabets for each n. Their mutual information is continuous under
convergence of the finite joint distribution, so BI23 passes to
the prescribed free infinite-volume Gibbs law. This argument never
subtracts infinite entropies. The upper bound follows from
`I(Z;Y)<=H(Z)<=s log 2`.

## 6. Quantitative losses of a compressed boundary decoder

### 6.1 Actual-law average relative entropy for an exterior code

Let T=f(Y) be any finite deterministic code of the actual exterior
boundary, and let K_t be an arbitrary probability law on the full
block, depending only on t. Then the average complete-kernel loss
has the exact decomposition

\[
 \begin{aligned}
 \mathcal D(T,K)
 &:=E_Y D(p_Y\Vert K_{T(Y)})\\
 &=I(X;Y\mid T)
   +E_T D(P_{X\mid T}\Vert K_T).
 \end{aligned}
 \tag{BI28}
\]

This is the ordinary relative entropy between the true joint law
P_(X,Y) and `P_Y(dy) K_(T(y))(dx)`. It needs no extra marked-fiber
condition, because T is already a deterministic function of Y.
The equality follows by inserting P_(X|T) into the logarithmic
density ratio. If a decoder vanishes on positive-probability data,
the loss is infinite and the lower bound is still valid.

Since T is a function of Y, the information chain rule gives

\[
 \boxed{
 \inf_K\mathcal D(T,K)
 =I(X;Y)-I(X;T)
 \ge c_\beta m-H(T).
 }
 \tag{BI29}
\]

The infimum is attained by the actual conditional decoder
`K_t=P_(X|T=t)`. Hence `H(T)=o(n^2)` forces an average full-kernel
KL loss of at least `c_beta n^2/2-o(n^2)`. In particular a uniform
all-boundary KL error epsilon implies the necessary condition
`H(T)>=c_beta m-epsilon`.

This conclusion does not say that the unconditioned block marginal
is reconstructed inaccurately. The minimizing decoder satisfies
`sum_t P_T(t) P_(X|T=t)=P_X` exactly. The information loss concerns
its joint law with the exterior, equivalently its boundary-conditioned
kernels. Exact reconstruction of one marginal is compatible with
the strictly positive loss in BI29.

### 6.2 Interior codes and the marked-law requirement

For a deterministic or randomized local encoder X -> T, form the
true marked law `P_(X,Y) E(T|X)` and reconstruct it by
`P_(Y,T) K_T(X)`. Directly,

\[
 \begin{aligned}
 D(P_{X,Y,T}\Vert P_{Y,T}K_T)
 &=I(X;Y\mid T)+E_TD(P_{X\mid T}\Vert K_T)\\
 &\ge I(X;Y)-I(T;Y)\ge c_\beta m-H(T).
 \end{aligned}
 \tag{BI30}
\]

The second line uses the encoder Markov condition T-X-Y.
For a deterministic statistic with decoder supported on its fibers,
the mark T is recoverable from reconstructed X, so BI30 is also
the ordinary joint (X,Y) divergence. Without retaining the mark or
the fiber condition, one must not transfer this KL lower bound to
the projected (X,Y) law: dropping T can reduce KL. The following
TV result supplies a bound without that requirement.

### 6.3 Arbitrary decoder kernels: a surface-dimension TV bound

Take any actual finite code T, with its actual joint law P_(Y,T),
and any decoder K_t of the inner boundary Z. The code may be a
deterministic or randomized function of X or Y. Define

\[
 \widehat P_{Z,Y}(z,y)=\sum_tP_{Y,T}(y,t)K_t(z),\qquad
 \delta=\|P_{Z,Y}-\widehat P_{Z,Y}\|_{\rm TV}.
 \tag{BI31}
\]

Both laws have the same actual Y marginal, and delta is exactly
the actual-Y average conditional TV distance. The reconstructed
law has the Markov factorization Y-T-Z, and therefore
`I_hat(Z;Y)<=H_P(T)`. Moreover

\[
 |I_P(Z;Y)-I_{\widehat P}(Z;Y)|
 \le2h_2(\delta)+2\delta\log(2^s-1)
 \le2h_2(\delta)+2\delta s\log2.
 \tag{BI32}
\]

Here the relevant alphabet is the surface Z, not the whole volume
X. For completeness, at each fixed Y use a maximal coupling of the
two conditional Z distributions, and average it with the common
Y marginal. The resulting pair Z,Z' disagrees with probability
delta. With E the disagreement bit, the elementary conditional
entropy bound
`H(Z|Z')<=h_2(delta)+delta log(2^s-1)` holds, as does its reversed
version. The same argument conditional on Y gives the identical
bound for the difference of `H(Z|Y)` and `H(Z'|Y)`; concavity of
h_2 averages the conditional disagreement probabilities. Subtract
the two entropy expressions for mutual information to obtain BI32.

Combining BI23 and BI32 proves

\[
 \boxed{
 H(T)\ge c_\beta m-2h_2(\delta)-2\delta s\log2.
 }
 \tag{BI33}
\]

This allows arbitrary decoder laws, including ones that do not
respect the encoder fibers. Equivalently,

\[
 \delta\ge
 \frac{c_\beta m-H(T)-2\log2}{2s\log2}
 \quad\hbox{whenever the numerator is positive}.
 \tag{BI34}
\]

For a sequence of codes with H(T)=o(n squared),

\[
 \boxed{\liminf_{n\to\infty}\delta_n
       \ge\frac{c_\beta}{24\log2}>0.}
 \tag{BI35}
\]

The numerical constant is deliberately conservative; its positivity
is the point. Thus a low-entropy record cannot recover even the
microscopic inner boundary jointly with its actual exterior with
vanishing TV error. A uniform small error for all exterior kernels
would imply the corresponding average error and is covered as well.

## 7. Consequences for the present RG work

1. **The exact surface fiber is an efficient complete state.**
   BI9 and its attaining construction show that keeping the physical
   inner boundary achieves the minimum exact latent alphabet for
   this full-kernel experiment. Removing the volume of cell interiors
   is a real compression; keeping only a scale-independent number of
   labels cannot preserve the same experiment.
2. **The session-2 source code does not compress this entire kernel.**
   Its n-to-the-o(1) entropy, including its exceptional raw-boundary
   branch, is compatible with vanishing error on its specified smooth
   boundary-source ball. If that same low-entropy record alone were
   asked to decode BI3, BI29 would force surface-order average KL
   loss. BI35 also prevents vanishing average boundary TV loss.
3. **A retained reference or decoder can still carry the information.**
   Allowing the decoder to see the raw exterior record, or keeping a
   joint hidden collar with its true law, falls outside the assertion
   that K depends only on T. If an additional retained variable R
   mediates the interface, the information bounds apply to the joint
   record (T,R). It is not legitimate to count only the response code
   while assigning all remaining interface dependence to an uncounted
   decoder.
4. **This does not exclude irreversible finite-dimensional RG.**
   One may integrate microscopic interface noise, compare only the
   relevant observable algebra, or use a nonlocal exact decoder.
   An exact pushforward of the selected observables exists regardless
   of these bounds. What remains to prove is a useful local,
   scale-stable strong reference for that pushforward and its
   interactions. The present inequalities do not settle it.
5. **The bound is microscopic and surface normalized.**
   It persists away from criticality, uses no critical asymptotic,
   and does not itself identify the information carried by long
   wavelength critical modes. Dividing the KL loss by the cell
   volume makes this lower bound tend to zero. An RG criterion based
   only on volume-normalized KL is therefore not excluded. Nor do
   these finite-energy constants automatically apply to arbitrary
   strongly interacting coarse alphabets from ST.

The constructive opening is to treat the exact surface state as the
reference fiber, then prove a quotient estimate for the chosen
macroscopic source algebra after integrating microscopic boundary
fluctuations. The bound identifies what must be changed in the
compression target: full microscopic kernel reconstruction cannot be
the norm in which a subarea response code becomes asymptotically
exact. It does not identify the required quotient norm or prove its
stability. The original non-Gaussian full-sequence conformal-limit
claim remains open.

## Sources and derivation record

* Michael M. Wolf, Frank Verstraete, Matthew B. Hastings and
  J. Ignacio Cirac, *Area laws in quantum systems: mutual information
  and correlations*, Physical Review Letters 100, 070502 (2008),
  [arXiv:0704.3906v2](https://arxiv.org/pdf/0704.3906),
  [publisher DOI](https://doi.org/10.1103/PhysRevLett.100.070502).
  The primary paper was consulted. Its Equation (2) is the classical
  Markov boundary-information identity and upper bound; its Equation
  (5) bounds mutual information below by squared bounded-observable
  covariance. The crossing-dimer lower bound and the compression
  consequences are derived explicitly here, without invoking an
  unproved critical information asymptotic.
* Session 2, [balaban-local-fiber.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-local-fiber.md),
  blob `9cfc8cdde816256175abd4847d1067f63479c7e9`, at the baseline
  commit above: actual response hard support, finite energy and the
  surface oscillation of a single cell partition factor. Those are
  prior results and are not being renamed as the new conclusions.
* Session 2, [balaban-response-code.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-response-code.md),
  blob `3c0c2b94371a22168f2f725ae6c1efb1be2f097b`: the quantized
  finite code, subarea actual entropy, restricted-source error, and
  the retained true zero-source decoder. Its scope is retained here.
* Session 5, [strong-core-decimation.md](strong-core-decimation.md):
  exact integration with arbitrary strong coarse alphabets. The
  present note addresses one possible compression requirement, not
  the validity of that integration theorem.

The rank factorization, sufficient-statistic identification, Hamming
fiber bounds, induced-dimer estimate, decoder KL decompositions and
surface-alphabet TV bound have complete finite derivations above.
They are recorded as progress in this research unit, with no claim
of literature priority for the underlying information-theoretic
principles.

