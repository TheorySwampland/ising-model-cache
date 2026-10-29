# A local Poisson correction and boundary-uniform update paths

Date: 2026-10-28 (America/Los_Angeles). Forward continuation of
BRM after 3d11196, at main
acebc241cb3cc1fc21336081b420549786dfc6c3.
The unit ENTRY and repository guide were read in full. This is
an author derivation using the inherited arbitrary-field
separator estimate, not an independent audit of that estimate.

## 1. Result

The autonomous reference in BRM supplies a complete finite
record measure without an initial sample from the true law.
Its exact correction acts on the whole chosen finite volume.
Here the same pressure extraction becomes a **local update
mechanism**. Each original-spin update block uses its actual
raw exterior as boundary data. A local erasure counterterm
makes the exact/reference record ratio a product of factors
at hidden sites. A sparse Poisson process tests those factors
using finite patches with a geometrically decaying refinement
radius. An analogous refinement samples the exact normalized
hidden decoder.

The resulting corrected block kernel is exactly the original
Ising conditional kernel for every raw boundary and every
finite real linear source. Thus overlapping blocks give the
coherent original DLR specification, although the separately
constructed reference measures need not form a consistent
specification of their own.

The deterministic error also proves a stronger trajectory
comparison than BRP: both directions of relative entropy add
along arbitrary common predictable window policies, starting
from any common initial law. This statement needs neither
stationarity nor rare-domain estimates at the current boundary.

The cost of an exact strong-reference record remains explicit
and may be exponential. The new bounds count the extra local
ratio evaluations required for exact correction, not the
arithmetic work of evaluating those ratios. A rare refinement
may reach an entire hidden component or update block.

## 2. Finite local input and conventions

Fix \(n\ge2\), \(m=n+1\), a certificate radius \(r\), and a
finite coarse ownership box \(B\). Use the BRM finite original
volume, separator and boundary convention:
\[
 V_B=\bigcup_{z\in B}\bigl(mz+\{0,\ldots,n\}^3\bigr),
 \qquad
 \Sigma_B=\Sigma_m\cap V_B,\qquad
 N_\Sigma=w_n|B|,\quad w_n=m^3-(m-1)^3.
 \tag{BLC1}
\]
The original law on \(V_B\) is \(\mu_B^{\xi,h}\), with an
arbitrary fixed exterior spin configuration \(\xi\), optional
deleted crossing bonds, and any finite real linear source
\(h=(h_x)_{x\in V_B}\). Its energy \(E_h^\xi\) includes all
internal original bonds, the retained original crossing-bond
fields, and the full linear source, exactly as in BRM2.

The deterministic finite record map \(\mathcal T_B\) retains
all open-cell interiors and uses the finite color-round
protocol with certificate centers
\[
 C_B=\{z\in B:N_{r+1}^{\infty}(z)\subset B\}.
\]
Flags and local stopping risks remain the zero-source ones.
All source and actual boundary fields enter the conditional
spin probabilities below. No source-dependent change of the
record map is made.

For an admissible timed record \(\mathcal R\), write
\(H=H(\mathcal R)\subset\Sigma_B\) for its hidden spins and
\(\sigma^+(\mathcal R)\) for its all-plus completion. The exact
fiber is unrestricted:
\[
 \{\sigma:\mathcal T_B\sigma=\mathcal R\}
   =\{\hbox{all assignments on }H
                   \hbox{ with visible spins fixed}\}.
 \tag{BLC2}
\]
The admissibility conditions are the locally checkable finite
timed constraints of BRM/BSC. A raw-spin proposal followed by
\(\mathcal T_B\) enforces them directly. Every admissible
record and every completion in its fiber have positive weight.

Restrict one fixed microscopic lexicographic order to the
finite set \(H\). Let \(p_x\) be the exact plus probability
at site \(x\) under its ordinary hidden-spin conditional law,
given a specified raw prefix. Let \(q_{x,L}\) be the BLD
radius-\(L\) finite-patch plus probability at the same prefix:
all visible and earlier-hidden neighboring pins are retained,
including pins just outside the patch, and only bonds to
future hidden spins outside the patch are omitted.

For every such prefix, boundary, source and hidden induced
graph, the inherited estimate is
\[
 \left|\operatorname{logit}p_x-
                  \operatorname{logit}q_{x,L}\right|\le e_L,
 \qquad
 e_L=2\Delta^2\beta_c^2\chi\rho^{L-1},
 \quad
 \Delta=6,\quad\chi=105,\quad\rho=2895/2956.
 \tag{BLC3}
\]
In particular
\[
 |\log p_x-\log q_{x,L}|\le e_L,
 \qquad e_{R+k}=e_R\rho^k.
 \tag{BLC4}
\]
The log probability of either Bernoulli outcome is
one-Lipschitz in its log odds. The normalized sequential
patch decoder \(Q_{\mathcal R,R}^{\xi,h}\) and exact decoder
\(K_{\mathcal R}^{\xi,h}\) therefore satisfy
\[
 \begin{split}
 \left|\log\frac{K_{\mathcal R}^{\xi,h}(\sigma_H)}
                       {Q_{\mathcal R,R}^{\xi,h}(\sigma_H)}
       \right|&\le |H|e_R,\\
 D(K_{\mathcal R}^{\xi,h}\Vert Q_{\mathcal R,R}^{\xi,h}),
 \quad
 D(Q_{\mathcal R,R}^{\xi,h}\Vert K_{\mathcal R}^{\xi,h})
       &\le |H|e_R^2/8.
 \end{split}
 \tag{BLC5}
\]
Every refinement below uses (BLC3) on an original pair
interaction with raw pins. No covariance estimate for a
nonlinear posterior or for the retained strong action is
being assumed.

## 3. A local dominating reference

In this section \(p_x^+\) and \(q_{x,L}^+\) mean the preceding
probabilities at the canonical prefix in which every earlier
hidden spin is plus. The exact and BRM reference weights are
\[
 w(\mathcal R)
   =\frac{\exp E_h^\xi(\sigma^+)}
                 {\prod_{x\in H}p_x^+},
 \qquad
 w_R(\mathcal R)
   =\frac{\exp E_h^\xi(\sigma^+)}
                 {\prod_{x\in H}q_{x,R}^+}.
 \tag{BLC6}
\]
These weights vanish off the admissible alphabet. The exact
identity is the finite fiber sum, since the denominator is
the exact probability of its canonical completion.

Fix \(R\ge1\), put \(e=e_R\) and \(d=eN_\Sigma\), and introduce
the shifted reference
\[
 w_R^\uparrow(\mathcal R)
       :=w_R(\mathcal R)\exp\{e|H(\mathcal R)|\},
 \qquad
 \pi_R^\uparrow=\frac{w_R^\uparrow}{Z_R^\uparrow},
 \qquad
 Z_R^\uparrow=\sum_{\mathcal R}w_R^\uparrow(\mathcal R).
 \tag{BLC7}
\]
The erasure count is a sum of local record functions. Thus
this modification preserves the finite interaction range of
the strong reference. The superscript denotes the pointwise
weight domination proved next.

Define, for every hidden site,
\[
 \lambda_x(\mathcal R)
       :=e-\log q_{x,R}^++\log p_x^+.
 \tag{BLC8}
\]
Equations (BLC4) and (BLC6) give the exact factorization
\[
 0\le\lambda_x\le2e,\qquad
 \boxed{\quad
 \frac{w(\mathcal R)}{w_R^\uparrow(\mathcal R)}
      =\exp\!\left\{-\sum_{x\in H}\lambda_x(\mathcal R)\right\}.
 \quad}
 \tag{BLC9}
\]
Consequently
\[
 e^{-2d}\le\frac{w}{w_R^\uparrow}\le1,
 \qquad
 e^{-2d}\le\frac{Z_B^\xi(h)}{Z_R^\uparrow}\le1.
 \tag{BLC10}
\]
The shift in (BLC7) is part of the proposal measure. Adding
the nonnegative factors to the unshifted reference instead
would introduce an unwanted record-dependent erasure tilt.

## 4. Sparse exact record correction

Draw a record from the exact autonomous law
\(\pi_R^\uparrow\). Independently generate a Poisson process
of candidate marks with intensity \(2e\) at each possible
separator site \(x\in\Sigma_B\). Equivalently, draw
\[
 M\sim\operatorname{Poisson}(2d)
 \tag{BLC11}
\]
and give its marks independent uniform locations in
\(\Sigma_B\). Each mark also carries an independent
\(U\sim\operatorname{Unif}[0,1]\). A mark at a visible site
is ignored. A mark at \(x\in H\) rejects the proposal when
\[
 2eU<\lambda_x(\mathcal R).
 \tag{BLC12}
\]
Stop at the first rejecting mark. If none reject, accept the
record. On rejection, generate an independent new reference
record and new marks. The empty-volume case is interpreted
without marks.

For a fixed record, independent thinning leaves rejecting
marks at hidden site \(x\) with rate \(\lambda_x\). Its
conditional acceptance probability is therefore exactly
\[
 a_{\rm rec}(\mathcal R)
      =\prod_{x\in H}e^{-\lambda_x(\mathcal R)}
      =\frac{w(\mathcal R)}{w_R^\uparrow(\mathcal R)}.
 \tag{BLC13}
\]
Hence
\[
 \pi_R^\uparrow(\mathcal R)a_{\rm rec}(\mathcal R)
      =\frac{w(\mathcal R)}{Z_R^\uparrow}.
 \tag{BLC14}
\]
The accepted record has the exact original record law
\(\nu_B^{\xi,h}=(\mathcal T_B)_*\mu_B^{\xi,h}\). Neither
normalizer is used to make any decision. The number of
reference records drawn has geometric mean
\[
 \frac{Z_R^\uparrow}{Z_B^\xi(h)}\le e^{2d}.
 \tag{BLC15}
\]
There are at most \(2d\) candidate tests in expectation per
proposal, and at most \(2d e^{2d}\) over all proposals until
acceptance. This bound counts even ignored visible marks.

### Exact decision from growing patches

The exact \(p_x^+\) in (BLC8) need not be evaluated at the
outset. For \(L\ge R\), form
\[
 J_{x,L}
 =\left[
 e-\log q_{x,R}^++\log q_{x,L}^+-e_L,\ 
 e-\log q_{x,R}^++\log q_{x,L}^++e_L
 \right]\cap[0,2e].
 \tag{BLC16}
\]
This interval contains \(\lambda_x\) and has length at most
\(2e_L\). Its intersection with all preceding intervals also
contains \(\lambda_x\). Compare \(2eU\) with that intersection.
If the threshold lies below it, reject; if above it, the
mark is harmless; otherwise increase \(L\).

For fixed record and site, \(2eU\) is uniform on \([0,2e]\).
Thus, after examining radius \(R+k\),
\[
 \mathbb P(\hbox{the mark still needs refinement}
                         \mid\mathcal R,x)
       \le \frac{2e_{R+k}}{2e}
       =\rho^k,\qquad k\ge0.
 \tag{BLC17}
\]
The event that the threshold equals the unknown
\(\lambda_x\) has probability zero. Since \(e_L\to0\), the
test terminates almost surely. On a finite block, a patch
containing the entire relevant future graph gives the exact
ratio directly; it is permissible to stop then.

All information queried by (BLC16) is the canonical-prefix
finite-patch information, with the original boundary and
source kept. A coarse record radius
\[
 \ell_L=\left\lceil\frac{L+1}{m}\right\rceil+2
 \tag{BLC18}
\]
suffices, as in BRM. Evaluating a sufficiently large patch
can amount to evaluating an entire finite hidden component.
Equation (BLC17) is a random-radius bound, not a deterministic
exclusion of that possibility.

## 5. An exact normalized decoder with sparse refinements

Once the record is accepted, sample its hidden spins in the
fixed finite order. At a current raw prefix, use a fresh
uniform \(U_x\). The exact plus probability lies in
\[
 I_{x,L}
 =\left[
 \operatorname{logistic}(\operatorname{logit}q_{x,L}-e_L),
 \operatorname{logistic}(\operatorname{logit}q_{x,L}+e_L)
 \right].
 \tag{BLC19}
\]
Because the derivative of the logistic function is at most
\(1/4\),
\[
 |I_{x,L}|\le e_L/2.
 \tag{BLC20}
\]
If \(U_x\) lies below the interval, set \(\sigma_x=+1\);
if above it, set \(\sigma_x=-1\); if inside, increase \(L\),
intersect the probability intervals, and continue. The
interval contains \(p_x\), so this produces the exact
Bernoulli decision \({\bf1}\{U_x<p_x\}\) almost surely.
The finite sequential product is exactly
\(K_{\mathcal R}^{\xi,h}\).

Conditionally on every record and realized raw prefix,
\[
 \mathbb P(\hbox{site }x\hbox{ needs a query beyond }R+k)
       \le \frac{e}{2}\rho^k.
 \tag{BLC21}
\]
At the base radius, \(q_{x,R}\) lies inside \(I_{x,R}\).
Whenever no refinement is needed, the exact bit agrees with
the ordinary patch-decoder bit generated using the same
uniform. The estimate remains valid after any preceding
exactly generated prefix, because (BLC3) is uniform in
arbitrary original raw pins.

There is no assumption of independence between different
decoded sites. Conditional bounds and summation give at most
\[
 \frac{|H|e}{2(1-\rho)}
       \le\frac{d}{2(1-\rho)}
 \tag{BLC22}
\]
additional patch evaluations in expectation beyond the
base-radius decoder evaluations.

## 6. Exact local algorithm and quantitative overhead

The complete block algorithm is:

1. Generate an exact independent record from
   \(\pi_R^\uparrow\).
2. Apply the Poisson tests, resolving marked factors by
   (BLC16). If rejected, return to step 1.
3. Decode the accepted record by (BLC19).

The output law is exactly \(\mu_B^{\xi,h}\), by (BLC14)
and the exact normalized decoder. In particular the
procedure is valid for every boundary supplied by a previous
update, including highly atypical boundaries.

Let \(Q_{\rm extra}\) count finite-patch evaluations at
radii strictly larger than \(R\), both in all record
correction attempts and in the final decoder. Let
\(L_{\max}\) be their largest radius, taking \(L_{\max}=R\)
if there are no such evaluations. Then
\[
 \boxed{
 \begin{split}
 \mathbb E[\hbox{reference records drawn}]&\le e^{2d},\\
 \mathbb E Q_{\rm extra}
     &\le \frac{2d e^{2d}+d/2}{1-\rho},\\
 \mathbb P(L_{\max}>R+k)
     &\le \min\{1,(2d e^{2d}+d/2)\rho^k\},
                 \qquad k\ge0.
 \end{split}}
 \tag{BLC23}
\]
To justify stopping at the first rejecting mark, upper-bound
the cost of an attempted record by testing all its candidate
marks. For each potential attempt, the event that the
attempt is reached depends only on earlier independent
attempts. The fresh record and all its marks have their
unconditioned proposal distribution. Summing the per-attempt
bound \(2d\rho^k\) over reached attempts gives at most
\(2d e^{2d}\rho^k\) tests needing a radius beyond \(R+k\).
The final decoder contributes at most \((d/2)\rho^k\) by
conditioning on its accepted record and successive prefixes.
The radius bound follows by a union bound; summing over
\(k\ge0\) gives the expectation in (BLC23).

The bounds concern the correction layer. The reference
sampler and ordinary radius-\(R\) decoder may already perform
many finite-patch calculations. A finite-patch partition
ratio can itself require exponentially many arithmetic
operations. A geometric tail for its radius alone does not
bound that arithmetic cost uniformly.

Exactness here is an assertion about probability laws, with
the finite model probabilities available as exact values or
successively certified evaluations. No bit-complexity
assertion for arbitrary real \(\beta_c,h\) is being made.
Numerical implementation must retain certified bounds in
the threshold comparisons.

### An explicit exact reference sampler and its cost

The shifted fair-hidden lift is
\[
 \widetilde\pi_R^\uparrow(\sigma)
 =\frac{1}{Z_R^\uparrow}
   \exp\!\left\{
     E_{R,h}^\xi(\mathcal T_B\sigma)
       +(e-\log2)|H(\mathcal T_B\sigma)|
   \right\},
 \tag{BLC24}
\]
where \(E_{R,h}^\xi=\log w_R\). By (BLC2), its pushforward
is \(\pi_R^\uparrow\). Its weight is positive on every raw
configuration and local after composition with the BSC map.
The latter has deterministic coarse input radius
\(R_{\rm dep}=2r((2r+3)^3+1)+1\), so the lifted interaction
has coarse range at most \(R_{\rm dep}+\ell_R+O(1)\).

For the known finite constants from BRM24, write
\[
 \begin{split}
 B_h&=\beta_c|\mathcal E_B|+\sum_{x\in V_B}|h_x|,\\
 C_h^{\rm patch}
   &=\sum_{x\in\Sigma_B}\log(1+e^{2|h_x|+12\beta_c}),\\
 C_h&=B_h+C_h^{\rm patch},\\
 D_h&=2B_h+C_h^{\rm patch}+N_\Sigma\log2.
 \end{split}
 \tag{BLC25}
\]
Generate all spins in \(V_B\) independently and fairly,
compute their finite transcript, and accept that record with
probability
\[
 \exp\left\{
 E_{R,h}^\xi(\mathcal R)+(e-\log2)|H|
                         -C_h-d
 \right\}.
 \tag{BLC26}
\]
The lifted log weight is between
\(-B_h-N_\Sigma\log2\) and \(C_h+d\). Thus (BLC26) is in
\([e^{-(D_h+d)},1]\). The fair-spin fiber multiplicity
\(2^{|H|-|V_B|}\) cancels its \(-|H|\log2\) term, leaving
the desired record weight \(w_R^\uparrow\).

This construction requires at most \(e^{D_h+d}\) independent
raw proposals in expectation per exact reference record.
Together with (BLC15), the complete corrected block sampler
uses at most
\[
 e^{D_h+3d}
 \tag{BLC27}
\]
such proposals in expectation, before charging partition
ratio calculations. Any other exact sampler for the same
finite reference may replace this explicit construction.
Running its local Gibbs dynamics for an unproved amount of
time does not supply an exact reference record.

When a fixed coarse block has bounded sources,
\(D_h=O(n^3|B|)\). This can still be a severe cost. Neither
the retained interiors nor the strong reference are
asserted to mix rapidly.

## 7. Coherent local updates without ambient-volume rejection

Embed \(V_B\) in an arbitrary finite original-spin volume,
or in the infinite original lattice. Freeze its actual raw
exterior spins and run the preceding block algorithm using
that boundary. Let \(P_B\) denote the resulting kernel on
the entire spin configuration, leaving the exterior fixed.
For every input configuration,
\[
 P_B(\sigma,d\sigma')
   =\mu_B^{\sigma_{V_B^c},h}(d\sigma'_{V_B})
       \,\delta_{\sigma_{V_B^c}}(d\sigma'_{V_B^c}).
 \tag{BLC28}
\]
This is an identity of kernels, not a comparison averaged
over a true starting measure.

For any original Gibbs state \(\mu\) with the specified
couplings and fields, the DLR identity gives
\(\mu P_B=\mu\). For nested blocks the usual conditional
consistency follows from the tower property. The individual
reference measures and their stopping maps may depend on
the chosen block; their compatibility is not needed,
because after correction they give exactly the same
original conditional specification.

A finite or countable prescribed sequence of such updates
is therefore an exact original Gibbs-update process from
any initial law. No rejection of a surrounding ambient
configuration is performed: a failed record proposal
restarts only the selected block.

For stationarity, deterministic or exogenous random block
schedules preserve every such \(\mu\). The same is true for
state-dependent selection probabilities
\(\alpha_B(\sigma)\ge0\) that are measurable outside
\(V_B\), with \(\sum_B\alpha_B\le1\) and the residual
probability assigned to the identity kernel. Indeed,
\[
 \mu\!\left[\alpha_B(P_Bf-f)\right]=0
 \tag{BLC29}
\]
by conditioning on \(V_B^c\). Arbitrary adaptive choices
need not preserve \(\mu\), though the chosen block
conditional itself remains exact.

In a finite ambient volume, a fixed random schedule with
positive probabilities for a finite collection of blocks
covering every spin is irreducible: a selected block has
positive probability to change one selected spin while
retaining all its other spins. It is also aperiodic because
it can leave the configuration unchanged. Its unique
stationary law is the prescribed original finite-volume
Ising law. This gives no convergence-rate bound.

## 8. Uniform entropy for the once-reference update

There is a useful approximate update obtained by drawing
one \(\pi_R^\uparrow\) record and applying the normalized
base-radius decoder \(Q_{\mathcal R,R}^{\xi,h}\), with no
Poisson correction and no refinements. Denote its complete
block law by
\[
 \widehat\mu_{B,R}^{\uparrow,\xi,h}
        =\pi_R^\uparrow Q_{\mathcal R,R}^{\xi,h}.
 \tag{BLC30}
\]
This is an autonomous normalized probability with full raw
support, under exactly the same boundary/source convention.

For the true record law relative to \(\pi_R^\uparrow\),
the unnormalized log tilt from (BLC9) lies in \([-2d,0]\).
For any random variable in an interval of length \(2d\),
all its tilted variances are at most \(d^2\). If
\(f(t)=\log\pi_R^\uparrow(e^{tU})\), integrating
\(f''(t)\) against \(t\) or \(1-t\) shows that both directed
record entropies are at most \(d^2/2\).

The exact and approximate decoders stay on their same
record fiber, so the entropy chain rule and (BLC5) give,
uniformly in every actual raw boundary and finite real
source,
\[
 \boxed{
 \begin{split}
 D(\mu_B^{\xi,h}\Vert
                \widehat\mu_{B,R}^{\uparrow,\xi,h}),
 \quad
 D(\widehat\mu_{B,R}^{\uparrow,\xi,h}\Vert
                \mu_B^{\xi,h})
       &\le c_{B,R},\\
 c_{B,R}&:=\frac{d_{B,R}^2}{2}
                    +\frac{N_\Sigma(B)e_R^2}{8},
 \qquad d_{B,R}=e_RN_\Sigma(B).
 \end{split}}
 \tag{BLC31}
\]
Recording the transcript jointly changes neither bound,
since it is a deterministic function of the completed
raw spin configuration.

There is also a direct coupling with total variation at
most
\[
 \|\mu_B^{\xi,h}
       -\widehat\mu_{B,R}^{\uparrow,\xi,h}\|_{\rm TV}
       \le\min\{1,(5/2)d\}.
 \tag{BLC32}
\]
Use the first reference record of the exact algorithm for
the approximate update, and the same decoder uniforms.
If that proposal has no candidate marks, it is accepted.
If additionally none of its decoder thresholds require
refinement, the outputs coincide. The probability of the
first failure is \(1-e^{-2d}\le2d\); the decoder union
bound is at most \(|H|e/2\le d/2\). Later exact redraws
only occur inside the declared failure event.

The entropy estimate is quadratic and gives the stronger
trajectory accumulation below. The coupling describes
explicitly why the correction is rarely invoked when \(d\)
is small.

## 9. Two-sided path entropy from arbitrary initialization

Let \(\mathfrak h_{i-1}\) be the recorded physical history
up to time \(i-1\), including previous spin states and the
block/source choices that both processes record. A common
predictable policy kernel
\[
 S_i(dB\,dR\,dh\mid\mathfrak h_{i-1})
 \tag{BLC33}
\]
chooses the next block, reference radius and linear source.
The fixed-source case simply omits \(dh\). The policy may
depend arbitrarily on this common history. Its conditional
kernel must be the same in the two processes at every
identical history. Private rejected proposals and private
refinement marks are not included in this history unless
an explicit common policy channel for them has also been
specified.

Start both processes with any common initial law \(\eta\).
After selecting the block, the exact process uses (BLC28);
the approximate process uses (BLC30) at its current raw
exterior. Denote their decorated path laws through step
\(N\) by \(\mathbf P_N^\eta\) and
\(\widehat{\mathbf P}_N^\eta\).

The initial relative entropy is zero. At identical
histories, the selection factors in (BLC33) cancel in the
conditional likelihood ratio. The conditional update
entropies are bounded by (BLC31) at that actual boundary,
regardless of its distribution. The chain rule therefore
gives
\[
 \boxed{
 \begin{split}
 D(\mathbf P_N^\eta\Vert\widehat{\mathbf P}_N^\eta)
       &\le\sum_{i=1}^N
                  \mathbb E_{\mathbf P_N^\eta}c_{B_i,R_i},\\
 D(\widehat{\mathbf P}_N^\eta\Vert\mathbf P_N^\eta)
       &\le\sum_{i=1}^N
                  \mathbb E_{\widehat{\mathbf P}_N^\eta}
                              c_{B_i,R_i}.
 \end{split}}
 \tag{BLC34}
\]
If \(c_{B_i,R_i}\le\bar c_i\) for every possible history
and selected mark, each direction is at most
\(\sum_i\bar c_i\). Endpoint laws and any common normalized
observation of the full history obey the same upper
bounds by data processing.

No stationary true marginal occurs in this proof. In the
reverse direction, (BLC31) is simply integrated under the
approximate history, where it is still valid pointwise.
This removes the BRP true-initialization restriction for
the present construction on original-spin blocks.

The theorem compares the chosen adaptive processes.
Stationarity of an adaptive exact process remains subject
to the separate conditions in section 7. The approximate
block kernels need not be the conditional laws of one
common approximate equilibrium measure. Neither an
infinite-time stationary comparison nor an iteration limit
is inferred from a finite sum that grows with \(N\).

If \(\sum_i\bar c_i<\infty\), the relative entropies of the
two countable decorated path laws are bounded by that sum
in each direction. This follows from the finite-prefix
bounds and the fact that relative entropy on the sigma
field generated by increasing prefixes is the supremum
of the prefix entropies. This statement concerns path
measures on countably many finite updates and does not
assert convergence of the spin configurations as time
tends to infinity.

## 10. Polynomially many shrinking local updates

For a concrete physical schedule, let the certificate radius
\(r\) be fixed, let every selected coarse box satisfy
\(|B_i|\le B_0<\infty\), and suppose
\(N_a\le C a^{-p}\) for some \(p\ge0\). Blocks with active
certificates can be chosen large enough, at fixed \(B_0\),
to have nonempty \(C_{B_i}\); the estimates also cover a
block whose finite protocol erases nothing.

Choose
\[
 \begin{split}
 n(a)&=2^{\lceil\log_2(c\log(1/a))\rceil},\\
 R_a&=1+\left\lceil
       \frac{2\log n+(p+\epsilon)\log(1/a)}
                    {|\log\rho|}
                  \right\rceil,\qquad\epsilon>0.
 \end{split}
 \tag{BLC35}
\]
Uniformly over the selected blocks, boundaries and finite
real sources,
\[
 N_\Sigma=O(n^2),\qquad
 e_{R_a}=O(n^{-2}a^{p+\epsilon}),\qquad
 d_{B_i,R_a}=O(a^{p+\epsilon}).
 \tag{BLC36}
\]
Condition on the history at each update and sum the
uniform cost bounds. The expected number of extra exact
reference records beyond one per update, and the expected
number of patch evaluations beyond the base radius, obey
\[
 \begin{split}
 \mathbb E[\hbox{extra reference records}]
       &\le\sum_{i\le N_a}(e^{2d_i}-1)
                    =O(a^\epsilon),\\
 \mathbb E[\hbox{extra patch evaluations}]
       &\le\frac1{1-\rho}
            \sum_{i\le N_a}(2d_i e^{2d_i}+d_i/2)
                    =O(a^\epsilon).
 \end{split}
 \tag{BLC37}
\]
Here a deterministic upper bound on \(d_i\) may replace
the history-dependent value. The probability that any
extra patch reaches beyond \(R_a+k\) is
\[
 O(a^\epsilon\rho^k),\qquad k\ge0.
 \tag{BLC38}
\]
In particular, with probability tending to one, all
these exact updates use only their base-radius calculations
and their first exact reference records. This does not
make those reference records inexpensive.

For the corresponding once-reference path, (BLC34) gives
\[
 D(\mathbf P_{N_a}^\eta\Vert
                  \widehat{\mathbf P}_{N_a}^\eta),
 \quad
 D(\widehat{\mathbf P}_{N_a}^\eta\Vert
                  \mathbf P_{N_a}^\eta)
       =O(a^{p+2\epsilon}),
 \tag{BLC39}
\]
uniformly in the common initial law and every common
predictable policy obeying the displayed block-count
and block-size restrictions. The decoder contribution
has an additional factor \(n^{-2}\).

The base record interaction range and microscopic physical
range satisfy
\[
 \ell_{R_a}=O(1),\qquad
 aR_a=O(a\log(1/a))\longrightarrow0.
 \tag{BLC40}
\]
The BSC map also has bounded coarse dependency radius
at fixed \(r\). All raw exterior dependence of a block
update is the ordinary nearest-neighbor boundary of that
finite block. Exact correction does not introduce an
ambient physical-window normalizer.

For bounded sources the explicit reference proposal count
may still grow like \(\exp\{O(n^3B_0)\}\). Equations
(BLC37)--(BLC40) quantify the sparse correction layer
and path approximation; they do not yield a polynomial-time
critical sampler.

## 11. What has been advanced and what remains

The finite pressure reference now supplies an exact local
mechanism: a shifted positive weight, a factorized Poisson
correction, an exact random-radius normalized decoder,
and original conditional kernels coherent across overlapping
blocks. Their uniform raw-boundary control gives additive
two-sided path entropy from arbitrary initialization and
under common predictable policies.

The computational difficulty of the strong reference and
the original critical dynamics remains. No mixing theorem,
boundary-screening rate, equilibrium comparison for an
uncorrected infinite reference dynamics, further compressed
RG closure, non-Gaussian amplitude, or full conformal
scaling limit is proved here. The finite conditional
construction also does not assert a boundary-uniform
rare-domain estimate for an arbitrary fixed timed-record
exterior; it operates with the original raw-spin boundary.

## Derivation sources

* [balaban-reference-measure.md](balaban-reference-measure.md),
  BRM1--BRM10: the finite record convention, unrestricted
  raw fiber, canonical pressure reference and deterministic
  per-hidden-spin residual; BRM12--BRM15: bounded-range
  entropy and normalized decoder composition;
  BRM23--BRM28: the explicit autonomous reference sampler
  and its exposed cost.
* [balaban-local-decoder.md](balaban-local-decoder.md),
  BLD4--BLD12: arbitrary-field original-prefix finite-patch
  log-odds control and both directions of decoder entropy.
* [balaban-stationary-cover.md](balaban-stationary-cover.md):
  the finite timed record map, local admissibility and
  deterministic input radius.
* [balaban-resampling-path.md](balaban-resampling-path.md):
  the previous true-initialized resampling trajectories
  and the exterior-measurable selection criterion.

The shifted dominating weight, Poisson factor correction,
local threshold refinements, coherent exact local update
construction and arbitrary-initialization path comparison
are derived above from those finite raw-boundary inputs.
