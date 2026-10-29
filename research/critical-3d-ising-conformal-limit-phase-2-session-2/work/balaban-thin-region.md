# Thin-region boundary information and a score-specific locality target

Date: 2026-10-29 (UTC). Forward derivation from the cda7b232 batch.
The complete ENTRY was reread. Only the inputs needed for this
extension were used; no independent old-proof audit is claimed.

## 1. Result and the distinction that matters

A uniform raw cut cannot pay straight thin strings by improving
BRL's boundary-comparison constant alone. This note proves an
information lower bound: **every boundary-independent complete
reference law** for a finite Ising region must pay an exponential
cost proportional to its exterior boundary. A reference indexed
by a boundary label can reduce that cost only by the information
retained in the label.

For a region containing the actual adjacent face records of k
collinear cells, a projection argument forces this boundary to
contain at least 2 n^2 k sites. The resulting cost is of order
exp(c n^2 k), regardless of how the region is widened or filled.
The inherited old-cell tails pay only exp(-c' K k), and every
nontrivial original raw-score threshold is at most order n 2^{-J}.

The latter order is sharp: an explicit separator stripe assignment
produces score at least c_(p,s,beta) n 2^{-J}. Compatible assignments
make arbitrarily long straight strings bad whenever
K/(n 2^{-J}) tends to zero. They also show why declaring all records
good by raising K destroys the existing low-mode source chart at
J=O(log log n).

These are obstructions to a **uniform complete-reference strategy**,
not a counterexample to actual-law thin-path rarity under bounded
far reweighting. A score-specific conditional estimate could evade
the information cost. Section 7 states one precise sufficient input
and its actual-law consequence without claiming that input proved.

## 2. Boundary information in a finite original Ising region

Let Omega be any nonempty finite subset of Z^3. Its exterior vertex
boundary is B={j outside Omega: j has a neighbor in Omega}. Let
gamma_Omega^xi be the original nearest-neighbor Ising conditional
law at inverse temperature beta>0, with no extra interaction. Set
\[
 v_\beta=\operatorname{sech}^2(6\beta),\qquad
 \delta_\beta=2\beta v_\beta,\qquad
 a_\beta=\delta_\beta^2/8=\beta^2v_\beta^2/2.
 \tag{BTR1}
\]
All constants below apply at beta=beta_c. For each j in B choose
one neighbor i(j) in Omega. Fix the other exterior spins and change
xi_j from -1 to +1. This increases the local field at i(j) by
2 beta and increases, rather than decreases, every other affected
field. Ferromagnetic monotonicity therefore gives
\[
 \gamma_\Omega^{\xi_j=+1}(\sigma_{i(j)})
 -\gamma_\Omega^{\xi_j=-1}(\sigma_{i(j)})
 \ge\delta_\beta.
 \tag{BTR2}
\]
Here is a direct bound for the nonzero constant. Increase only the
field at i(j) first. The derivative of its mean with respect to that
field is Var(sigma_i), which is at least its expected single-site
conditional variance, hence at least v_beta. The local field in
this interpolation is bounded by 6 beta. The remaining field
increases cannot decrease the mean. Monotonicity follows from the
increasing single-site heat-bath probabilities of the finite
ferromagnetic model; it holds for signed external fields as well.

Now choose the spins X_j, j in B, independently and uniformly from
{-1,+1}, and sample Y=sigma_Omega from gamma_Omega^X. This is an
auxiliary boundary experiment, not the original Gibbs boundary law.
After averaging the other inputs, BTR2 still gives a mean gap of
at least delta_beta between Y_(i(j)) conditioned on X_j=+1 and -1.
For Bernoulli variables, D(P||Q)>=2|P(+)-Q(+)|^2. Comparing those
two conditional laws with their average yields
I(X_j;Y_(i(j)))>=delta_beta^2/8. Independence of the input bits and
conditional entropy subadditivity now imply
\[
 \boxed{
 I(X;Y)\ge\sum_{j\in B}I(X_j;Y)
          \ge\sum_{j\in B}I(X_j;Y_{i(j)})
          \ge a_\beta |B|.
 }
 \tag{BTR3}
\]
Different input bits may use the same adjacent output spin. The
argument requires independent input bits, not independent outputs.

## 3. Every common complete reference pays this information

Let nu_Omega be any probability law independent of xi. The exact
relative-entropy decomposition for the preceding experiment gives
\[
 \mathbb E_X D(\gamma_\Omega^X\Vert\nu_\Omega)
 =I(X;Y)+D(\mathcal L(Y)\Vert\nu_\Omega)
 \ge a_\beta|B|.
 \tag{BTR4}
\]
The statement remains valid with infinite entropy if the reference
has insufficient support. In particular, if a complete-measure
comparison holds uniformly in the boundary,
\[
 \gamma_\Omega^\xi\le e^C\nu_\Omega
 \quad\hbox{for every }\xi,\qquad
 \boxed{C\ge a_\beta|B|.}
 \tag{BTR5}
\]
Indeed pointwise domination bounds each relative entropy by C.
This rules out a better common reference, not only a better
estimate of BRL's particular oscillation comparison.

There is a useful boundary-label version. For a finite or countable
deterministic label T=T(X) of finite Shannon entropy, allow the
reference nu_T to depend on that label. Then
\[
 \begin{split}
 \mathbb E_XD(\gamma_\Omega^X\Vert\nu_{T(X)})
 &=I(X;Y\mid T)+
       \mathbb E_TD(\mathcal L(Y\mid T)\Vert\nu_T)\\
 &\ge a_\beta|B|-H(T).
 \end{split}
 \tag{BTR6}
\]
Thus uniform domination with cost C requires
C+H(T)>=a_beta|B|, and in particular
C+log|alphabet(T)|>=a_beta|B| for a finite alphabet.
The entropy here is under the independent-boundary experiment.
BRQ's small entropy under the actual original law is a different
assertion; its exceptional branch retains the complete raw record.
Nor does BTR6 obstruct a code that controls only a prescribed source
class instead of a complete raw probability law.

## 4. Slicing the actual six-face support of a straight string

Use the original cell interiors
Q_x=mx+{1,...,n}^3, m=n+1, and their adjacent separator faces
Gamma_x. Consider the k collinear cells x_j=(j,0,0), 0<=j<k.
One of the six actual faces for each such cell is
\[
 F_j=\{(mj+u,0,v):1\le u,v\le n\}\subset\Gamma_{x_j}.
 \tag{BTR7}
\]
Their projections onto the first and third coordinate plane are
disjoint and have total cardinality k n^2.

Let Omega be any finite raw region containing these faces. For
every point of its projection, the corresponding second-coordinate
fiber is a nonempty finite set. The sites immediately below its
minimum and above its maximum lie in the exterior vertex boundary.
They are distinct within a fiber and distinct across fibers.
Consequently
\[
 |\partial^{\rm out}\Omega|
 \ge2|\operatorname{proj}_{1,3}\Omega|
 \ge2kn^2.
 \tag{BTR8}
\]
No regularity, connectedness or prescribed width of Omega is used.
Adding a wide buffer, filling holes, or enclosing the string in a
larger box cannot undo its projection. This applies, in particular,
to the canonical complete raw realization of the retained chart
and to BRL/BDA's ownership-region cuts, which include these faces.
It is not a claim about every possible reduced sufficient statistic
for the Boolean flag alone.

Combining BTR5--BTR8 gives the thin-region obstruction
\[
 \boxed{
 C\ge\beta_c^2\operatorname{sech}^4(6\beta_c)n^2k,
 }
 \tag{BTR9}
\]
or the same inequality with C+H(T) on the left for a labeled
reference. It already holds for the original model with every
extra factor set to zero, which belongs to all the allowed positive
factor classes. It does not assert that an adversarial raw boundary
can be produced by bounded far factors under their actual law.

For comparison, all-plus and all-minus boundaries have equal
partition functions by spin flip. At the all-plus internal
configuration their density ratio is exp(2 beta_c |partial_e Omega|).
This simpler observation explains the area scale for pairwise
boundary comparisons. BTR9 is stronger: a mixture reference or
another boundary-independent reference cannot eliminate that scale.

## 5. A rough separator record reaches the score-cap order

Keep the original degree p>=0, regularity s>1/2, dyadic n=2^N and
0<=J<=N-p-1. The raw score on one cell is
\[
 \widetilde V_Q(S)=\tau_J^{-1}
   \mathbb E_\mu\!\left[
       \sum_{j\ge J,k}2^{-2sj}Z_{j,k}^2\mid S\right],\qquad
 Z_{j,k}=n^{-1/2}q_{j,k}\cdot B,\qquad B_u=\beta_c\sigma_{x(u)},
 \quad \tau_J=C_\tau2^{-(2s-1)J}.
 \tag{BTR10}
\]
Here C_tau is the positive constant in BE18 and the face detail
spaces are those in BM/BRQ. The existing deterministic cap BSM32 is
\[
 \widetilde V_Q(S)\le C_{\rm up}n2^{-J},\qquad
 C_{\rm up}=6\beta_c^2/C_\tau.
 \tag{BTR11}
\]

To obtain a matching lower order, subdivide each level-J parent
face patch into 2^(p+1) equal stripes along one tangential coordinate.
On stripe l assign a_l=(-1)^(number of binary ones of l). The identity
\[
 \sum_{l=0}^{2^{p+1}-1}a_l e^{lt}
     =\prod_{j=0}^{p}(1-e^{2^jt})
 \tag{BTR12}
\]
has a zero of order p+1 at t=0. Hence every moment of l of degree
at most p vanishes. The sum of any discrete coordinate monomial
over one equal-width stripe is a polynomial in l of that degree.
This also annihilates every two-dimensional monomial of total
degree at most p on the parent patch.

Assign this pattern on all six faces, identically on opposite
faces after translation. Its face vector a has entries +/-1 and
\[
 a\in V_{J+p+1}\cap V_J^\perp,\qquad
 \|a\|_2^2=6n^2.
 \tag{BTR13}
\]
The dyadic assumption ensures integral stripe widths. The pattern
is constant on each finer square patch, so the asserted membership
holds also for the piecewise degree-p spaces.

Pin the adjacent separator to this a. For a proof of its effect,
interpolate the cell-interior law by
\[
 \pi_t(\sigma_Q)\ \propto\
 \exp\left\{\beta_c\sum_{\langle i,j\rangle\subset Q}\sigma_i\sigma_j
                 +tY\right\},\qquad
 Y=\sum_{u\in\Gamma_Q}a_u\sigma_{x(u)},\qquad 0\le t\le\beta_c.
 \tag{BTR14}
\]
The endpoint pi_beta_c is exactly the original interior conditional
law for that separator record. Write Y=sum_i A_i sigma_i, combining
the repeated edge/corner face entries. There are 6(n-2)^2 sites
adjacent to exactly one face, where A_i^2=1.

Condition on one parity class of interior spins. The other class
is independent, with every conditional variance at least v_beta_c:
the internal fields plus t A_i have absolute value at most 6 beta_c.
Choose the parity carrying at least half of sum_i A_i^2. The law of
total variance gives
\[
 \operatorname{Var}_{\pi_t}(Y)
 \ge\tfrac12v_{\beta_c}\sum_iA_i^2
 \ge3v_{\beta_c}(n-2)^2.
 \tag{BTR15}
\]
Since pi_0 is spin-flip symmetric, integration in t yields
E_(pi_beta_c)Y>=3 beta_c v_beta_c(n-2)^2.
For the mean face vector m_B=E_(pi_beta_c)B this implies
a dot m_B>=3 beta_c^2 v_beta_c(n-2)^2. Projection onto the band
J,...,J+p, followed by conditional Jensen, therefore gives for n>=4
\[
 \boxed{
 \widetilde V_Q(S=a)\ge C_{\rm low}n2^{-J},\qquad
 C_{\rm low}=
 \frac{3\beta_c^4v_{\beta_c}^2}{32C_\tau}\,2^{-2sp}>0.
 }
 \tag{BTR16}
\]
Explicitly the unweighted squared mean coefficients in that band
are at least (a dot m_B)^2/(6n^3), which is at least
(3/32) beta_c^4 v_beta_c^2 n. Multiplying by
2^(-2s(J+p)) and dividing by tau_J proves BTR16.

Opposite faces were assigned identically, so the construction is
compatible on the shared faces of any finite straight string.
Thus if K<C_low n2^(-J), all its b_x flags equal one on one finite
raw separator cylinder. With
epsilon_beta=(1+e^(12beta_c))^(-1), finite energy gives
\[
 \mu\{b_x=1\ \forall x\in I_k\}
 \ge\epsilon_\beta^{|\Gamma_{I_k}|}
 \ge\epsilon_\beta^{6n^2k}>0.
 \tag{BTR17}
\]
The inequality also gives a nonempty composite d-path event. It
does not assert that the retained c-path event occurs on that same
record. In particular the original logarithmic schedule, with
J=O(log log n), satisfies K/(n2^(-J)) tending to zero. If J is
changed, that relation must be checked again.

## 6. Why raising the threshold does not repair the cut

The inherited b-event exponent is K/512 up to an additive constant;
the balanced retained/composite exponents have the same order K
with further fixed coloring losses. A complete comparison followed
only by these tails must therefore pay
exp[c_beta n^2 k-O(K)k]. By BTR11, a nontrivial score threshold is
at most C_up n2^(-J). Thus this comparison cannot certify a small
thin-string probability at large n. The conclusion concerns this
method and these tail inputs, not the unknown optimal event rate.

A threshold of order n^2 exceeds the deterministic score cap and
makes every b_x zero. Every conditional risk ell_x and every c_x is
then zero as well. This is an identically good chart, not a paid
integration of the original exceptional paths.

The source cost of doing so is concrete. The stripe record has
\[
 \left(\sum_{j\ge J,k}2^{-2sj}
               |\mathbb E[Z_{j,k}\mid S=a]|^2\right)^{1/2}
 \ge c_{p,s,\beta_c}\sqrt n\,2^{-sJ}.
 \tag{BTR18}
\]
Choose a high-detail source in the prescribed weighted ball of
radius R aligned with this mean. Its low projection is zero and
its conditional log-MGF is at least
c R sqrt(n) 2^(-sJ), by Jensen. BRQ's response approximation depends
only on the low source coordinates and has g_T(0)=0. Consequently
an all-good version of that chart has a worst-record source error
at least this amount. At J=O(log log n)
it does not even stay bounded. For this obstruction to vanish one
needs
\[
 sJ-\tfrac12\log_2 n\longrightarrow+\infty.
 \tag{BTR19}
\]
Retuning J this way leaves the polylogarithmic-dimensional regime
of BRQ: the low dimension is then at least order n^(1/s). Its
existing subarea information proof no longer applies. This does
not exclude a different response code; it prevents transferring
the existing source and information budgets without new work.

By contrast, the physical real source is not the thin-cut obstacle.
On a tube with fixed coarse width around k cells, its raw volume is
O(m^3k). For |h_i|<=H a^(3-Delta_phi) and n comparable to a^(-zeta),
the source oscillation per target cell is at most
\[
 C H a^{3-\Delta_\phi}m^3
 =O(a^{3-\Delta_\phi-3\zeta}).
 \tag{BTR20}
\]
This tends to zero in the BRL/BDA physical window. Crossing bounded
local factor energies likewise cost only O(Uk) on such a tube.
Neither eliminates its unavoidable complete raw-boundary cost.

## 7. One precise score-specific escape, still unproved

Here is an additional input that would pay actual thin paths without
contradicting BTR9. Fix a coarse buffer radius R large enough to
contain the flag patches and the original flow supports. For a
finite one-flow-color set I, put Omega_I=C_(N_R(I)). Suppose that
there were constants lambda>1/1024 and M<infinity, independent of
n, I and the raw boundary, with
\[
 \sup_\xi\gamma_{\Omega_I}^{\xi}
     \exp\!\left(\lambda\sum_{x\in I}\widetilde V_x\right)
 \le M^{|I|}.
 \tag{BTR21}
\]
The flows use the 64-color convention of BE. BTR21 is an event- and
score-specific assertion about the original critical model. BE's
unconditional Gaussian domination does not prove it under arbitrary
raw boundary conditions. No such conditional domination is adopted
in this note.

For clarity, its payoff can be quantified. Markov gives a one-color
original conditional b-tail with parameter q_b=M exp(-lambda K).
The ordinary separator calibration used in BPC, with the target
patches buffered from the raw cut, gives for a one-color set J
\[
 \gamma_{\Omega_I}^{\xi}(c_J=1)
 \le(\delta^{-1}e^{\epsilon+\eta})^{|J|}
             \gamma_{\Omega_I}^{\xi}(b_J=1).
 \tag{BTR22}
\]
This step is a lower one-color factorization in the ordinary
separator kernel and the free-patch relative comparison, followed
by averaging the actual interior record. The domain must contain
those patches and their fixed buffer. Applying BTR21 to J inside
Omega_J and conditioning inside Omega_I gives the requisite b_J
bound. Thus q_c=delta^(-1)e^(epsilon+eta)q_b is a conditional
retained-tail parameter. Since
-log(delta)=K/1024-(log 2)/256, the strict inequality on lambda
makes q_c tend to zero on the logarithmic threshold schedule.

On records good at the remaining sites the ordinary one-color
hidden bound is r=delta exp(epsilon+eta). The BPC positive-polynomial
argument consequently gives a composite one-color parameter
q_d=r+(1-r)q_c, once q_c<1. There is no independent retained law
in this calculation.

Under actual signed local energies |F_x|<=U b_x of range R0 and a
real field bounded by h_*, conditioning on Omega_I removes all
far factors exactly. The remaining energy oscillation per target
is at most
\[
 A_{R,n}=2U[2(R+R_0)+1]^3
             +2h_*m^3(2R+1)^3.
 \tag{BTR23}
\]
Hence the conditional actual-law composite tail on a one-color
set would be at most [exp(A_(R,n))q_d]^|I|. Choosing a largest
flow color gives the corresponding arbitrary-set parameter raised
to power 1/64. For K=kappa log n and the physical source regime
in BTR20 it tends to zero and pays the rooted 26-neighbor animal
count. The resulting assertion would include the actual reweighted
retained marginal and would have no total far-volume factor.

This is a conditional implication, not a proof of BTR21. It locates
the missing estimate at high-detail score propagation through a
fixed-width coarse buffer. A theorem preserving that restricted
score may coexist with order-area boundary information in the full
raw kernel. Dense-block rarity, entropy density, and a complete
raw reference comparison alone do not supply it.

## Source and derivation record

* [balaban-retained-locality.md](balaban-retained-locality.md) and
  [balaban-dense-activity.md](balaban-dense-activity.md): the raw-cut
  strategy, actual local weights and physical source convention.
* [balaban-exceptional-response.md](balaban-exceptional-response.md),
  BE17--BE22: face details, exact score normalization, 64 flow
  colors and the response source ball.
* [balaban-stopping-moment.md](balaban-stopping-moment.md), BSM32:
  the already established deterministic upper score cap.
* [balaban-response-code.md](balaban-response-code.md), BRQ2--BRQ13
  and Section 5: the source reconstruction and its existing
  polylogarithmic-dimensional information regime.
* [balaban-posterior-chart.md](balaban-posterior-chart.md),
  BPC6--BPC12 and BPC20--BPC21: ordinary-pair calibration and the
  composite positive-polynomial step in the conditional implication.

The boundary-information lower bound, compressed-reference variant,
actual-face projection obstruction, rough-record lower score bound
and source-error witness are derived here. The original-law
thin-path theorem remains open; BTR21 is explicitly an unpaid input.
