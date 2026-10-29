# An autonomous finite-volume strong-reference measure

Date: 2026-10-28 (America/Los_Angeles). Forward continuation after
bf302bbe, at main 9d328408537c028a3687382f527a8eb20de97dbd.
The unit ENTRY and repository guide were read; this is an author
derivation, not an independent audit of the inherited separator mass.

## 1. Result and finite-volume scope

BSM identifies a local strong reference and compares one conditional
replacement while retaining the true exterior marginal. BRP propagates
such replacements along trajectories, but starts with the true record
law. In a finite original-spin volume that initialization can be
removed.

The key extra estimate is deterministic. The all-plus pressure
extraction has error at most \(e_R\) per hidden spin. The hidden fibers
partition a finite separator, so the **entire** residual is bounded
by \(e_R\) times its possible hidden volume. This does not use rare
domain tails, an actual-law expectation, or a conditional rarity
estimate at an arbitrary boundary.

The resulting normalized local reference is an explicitly defined
finite Gibbs measure. It has a sampler using only independent finite
raw-spin proposals and computable finite-patch weights; its possibly
exponentially small acceptance is displayed. Appending the normalized
local decoder gives a complete approximate spin law. A further
computable rejection step recovers the exact finite Ising law with
acceptance tending to one as the deterministic residual tends to zero.
That correction does not require the original normalizer or an exact
hidden-component partition function.

The construction is uniform in an ordinary fixed/free boundary and
every finite real linear source, with the record map kept fixed at
zero source. No fast sampler for the strong reference, uniform
critical mixing theorem, or infinite-volume RG closure is inferred.

## 2. A finite record with a fully specified boundary convention

Fix \(n\ge2\), \(m=n+1\), and a finite coarse box \(B\). Its original
spin volume is the union of disjoint ownership cubes
\[
 V_B=\bigcup_{z\in B}\bigl(mz+\{0,\ldots,n\}^3\bigr),\qquad
 \Sigma_B=\Sigma_m\cap V_B,\qquad
 N_\Sigma=|\Sigma_B|=w_n|B|,\quad
 w_n=m^3-(m-1)^3.
 \tag{BRM1}
\]
An arbitrary fixed exterior spin configuration is denoted by \(\xi\).
The free-boundary case means deleting crossing bonds instead. The
same proof permits either choice on different portions of the
boundary. All original bonds that remain have coupling \(\beta_c\);
deleted bonds have coupling zero.

For any real source vector \(h=(h_x)_{x\in V_B}\), write the relevant
finite energy and partition function as
\[
 E_h^\xi(\sigma)
 =\beta_c\sum_{\substack{\{x,y\}\subset V_B\\x\sim y}}\sigma_x\sigma_y
  +\beta_c\sum_{\substack{x\in V_B,\ y\notin V_B\\
                    x\sim y,\ {\rm bond\ kept}}}\sigma_x\xi_y
  +\sum_{x\in V_B}h_x\sigma_x,\qquad
 Z_B^\xi(h)=\sum_{\sigma_{V_B}}e^{E_h^\xi(\sigma)}.
 \tag{BRM2}
\]
No term entirely in the fixed exterior is included. The normalized
original law is \(\mu_B^{\xi,h}\).

Use the finite color-round version of BSC with a fixed public phase.
All open-cell interiors are retained from the start. Query every
separator ownership block in \(B\), but allow certificate centers only
in
\[
 C_B=\{z\in B:N_{r+1}^{\infty}(z)\subset B\},\qquad r\ge1.
\]
Apply the same local risk, freeze, color-round and final-scan rules
as BSC. In particular every local risk omits all separator bonds
crossing its cut buffer, even if their other endpoint has already
been revealed. Outside \(B\) the raw exterior is the fixed boundary,
and cells outside \(C_B\) are not candidate centers. These deterministic
membership conditions are part of the finite boundary convention.
Buffers and their one-cell covers remain inside \(B\).

The map \(\mathcal T_B\) uses the original zero-source flags and
zero-source local risk throughout, even when \(h\ne0\). Its output
retains interiors, reveal/certificate times, and precisely the
revealed raw separator blocks. No source is inserted into the
algorithm that defines the record.

The finite replay argument from BAR/BSC proves
\[
 \{\sigma:\mathcal T_B(\sigma)=\mathcal R\}
   =\{\hbox{all assignments of }H(\mathcal R)
                  \hbox{ with the visible values fixed}\},
 \qquad H(\mathcal R)\subset\Sigma_B.
 \tag{BRM3}
\]
The transcript image has the same local timed admissibility
constraints, with the finite membership and boundary conditions
above. Those constraints never inspect an erased spin. They can
be checked by replaying the finite rounds from the record itself.
Every source and boundary in (BRM2) has full raw-spin support, so
every admissible record has positive weight.

No selected-domain smallness condition is required here. There are
only finitely many hidden spins, even when the finite exceptional
cover is large. The arbitrary-field separator estimate applies on
their ordinary induced pair graph, including raw pins and deleted
boundary bonds.

## 3. Canonical completion and a normalized local decoder

For an admissible record, let \(\sigma^+(\mathcal R)\) be its
completion with every hidden spin set to plus. Order \(H(\mathcal R)\)
by the restriction of one global microscopic lexicographic order.
Let \(K_{\mathcal R}^{\xi,h}\) be its exact ordinary pair conditional
law. Along any raw prefix define the BLD finite-patch conditional
probability \(q_{x,R}^{\xi,h}\): keep all actual visible and
earlier-hidden neighbor fields, including pins just outside the
patch; omit only bonds to future hidden spins outside microscopic
radius \(R\).

The product of these one-site probabilities is a normalized kernel
\(Q_{\mathcal R,R}^{\xi,h}\) on the entire finite hidden fiber.
Every sampled completion has the same record by (BRM3). BLD's
arbitrary-field log-odds estimate supplies
\[
 e_R=2\Delta^2\beta_c^2\chi\rho^{R-1},\qquad
 \Delta=6,\quad\chi=105,\quad\rho=2895/2956,
 \tag{BRM4}
\]
and, uniformly over every prefix, boundary, source, and supported
completion,
\[
 \begin{split}
 \left|\log\frac{K_{\mathcal R}^{\xi,h}(\sigma_H)}
                         {Q_{\mathcal R,R}^{\xi,h}(\sigma_H)}\right|
       &\le |H(\mathcal R)|e_R,\\
 D(K_{\mathcal R}^{\xi,h}\Vert Q_{\mathcal R,R}^{\xi,h}),
 \quad D(Q_{\mathcal R,R}^{\xi,h}\Vert K_{\mathcal R}^{\xi,h})
       &\le |H(\mathcal R)|e_R^2/8.
 \end{split}
 \tag{BRM5}
\]
For the first inequality, the log probability of either Bernoulli
outcome is one-Lipschitz in its log odds, and the log joint ratio
is the sum over raw prefixes. The two directed entropy estimates
are BLD's finite normalized decoder bound. The source field is
retained in both the exact and local probabilities; it is not
replaced by a zero-source decoder.

All-plus prefix probabilities are local functions of the hidden
mask and visible raw values. As in BSM, disconnected hidden
components in the patch cancel from its one-site ratio. A safe
coarse record radius for such a term is
\[
 \ell_R=\left\lceil\frac{R+1}{m}\right\rceil+2.
 \tag{BRM6}
\]
The finite boundary and the prescribed source values in that patch
are parameters of the local function.

## 4. The complete global reference weight

Count each admissible record once. Its exact unnormalized weight
is the original energy summed over its raw fiber. Evaluating the
conditional probability at the canonical completion gives
\[
 \begin{split}
 w_h^\xi(\mathcal R)
   &=\sum_{\sigma:\mathcal T_B(\sigma)=\mathcal R}
                         e^{E_h^\xi(\sigma)}
     =\frac{e^{E_h^\xi(\sigma^+(\mathcal R))}}
                 {K_{\mathcal R}^{\xi,h}(\sigma_H\equiv+1)},\\
 w_{R,h}^\xi(\mathcal R)
   &:=\frac{e^{E_h^\xi(\sigma^+(\mathcal R))}}
                 {Q_{\mathcal R,R}^{\xi,h}(\sigma_H\equiv+1)}
     =e^{E_{R,h}^\xi(\mathcal R)}.
 \end{split}
 \tag{BRM7}
\]
Both expressions are set to zero off the admissible alphabet.
The second is exactly the BSM strong pressure reference, now
defined on the entire finite original volume. The visible energy,
all-plus hidden energy and every finite-patch log probability
are retained. Summing those local terms shows that
\(E_{R,h}^\xi\) has finite record range, together with the original
local admissibility constraints.

The complete residual is
\[
 \mathscr E_{B,R}^{\xi,h}(\mathcal R)
 :=\log w_h^\xi(\mathcal R)-\log w_{R,h}^\xi(\mathcal R)
 =\log Q_{\mathcal R,R}^{\xi,h}(+)
        -\log K_{\mathcal R}^{\xi,h}(+).
 \tag{BRM8}
\]
It is also the sum of the BSM component residuals when those
components are used. Crucially, (BRM5) gives the deterministic
global bound
\[
 |\mathscr E_{B,R}^{\xi,h}(\mathcal R)|
       \le e_R|H(\mathcal R)|
       \le d_{B,R}:=e_RN_\Sigma.
 \tag{BRM9}
\]
This is where finite-volume control replaces the actual-law
selected-domain moment. There is no factor from conditioning a
rare event, no tail assumption on the boundary, and no factor
depending on the strength of \(h\).

Define the autonomous reference normalizer and probability by
\[
 Z_{B,R}^\xi(h)=\sum_{\mathcal R\ {\rm admissible}}
                              w_{R,h}^\xi(\mathcal R),\qquad
 \pi_{B,R}^{\xi,h}(\mathcal R)
       =\frac{w_{R,h}^\xi(\mathcal R)}{Z_{B,R}^\xi(h)}.
 \tag{BRM10}
\]
These are finite positive sums of specified finite-patch functions.
Let \(\nu_B^{\xi,h}=(\mathcal T_B)_*\mu_B^{\xi,h}\). Then
\[
 e^{-d_{B,R}}\le\frac{Z_B^\xi(h)}{Z_{B,R}^\xi(h)}
                         \le e^{d_{B,R}},\qquad
 \nu_B^{\xi,h}
 =\frac{e^{\mathscr E_{B,R}^{\xi,h}}\pi_{B,R}^{\xi,h}}
        {\pi_{B,R}^{\xi,h}(e^{\mathscr E_{B,R}^{\xi,h}})}.
 \tag{BRM11}
\]
There is no remaining unspecified original marginal in this
definition of the reference. Evaluating or sampling this potentially
strong finite measure is a separate computational task addressed
explicitly below, not assumed to be free.

## 5. Quadratic entropy and a complete spin law

A bounded-range tilt pays a quadratic entropy cost. If a probability
\(P\) is tilted by \(e^U\), with \(U\in[-d,d]\), set
\(f(t)=\log P(e^{tU})\). Then \(f''(t)=\operatorname{Var}_{P_t}(U)
\le d^2\), since variance is at most the squared half-range.
The identities
\[
 D(P_1\Vert P)=\int_0^1t f''(t)\,dt,\qquad
 D(P\Vert P_1)=\int_0^1(1-t) f''(t)\,dt
 \tag{BRM12}
\]
prove that each directed entropy is at most \(d^2/2\) and their
sum is at most \(d^2\). The symmetric entropy is also at most
the full range \(2d\). Applying this with (BRM9) gives
\[
 \begin{split}
 D(\nu_B^{\xi,h}\Vert\pi_{B,R}^{\xi,h}),
 \quad D(\pi_{B,R}^{\xi,h}\Vert\nu_B^{\xi,h})
       &\le d_{B,R}^2/2,\\
 D_{\rm sym}(\nu_B^{\xi,h},\pi_{B,R}^{\xi,h})
       &\le\min\{d_{B,R}^2,\,2d_{B,R}\}.
 \end{split}
 \tag{BRM13}
\]

The explicit approximate original-spin law is
\[
 \widehat\mu_{B,R}^{\xi,h}(d\sigma)
   =\sum_{\mathcal R}\pi_{B,R}^{\xi,h}(\mathcal R)
           Q_{\mathcal R,R}^{\xi,h}(d\sigma),
 \tag{BRM14}
\]
including the visible spins fixed by the record. Both kernels
stay on its exact raw fiber, so the transcript can also be
retained jointly without changing the original-spin entropy.
The entropy chain rule and (BRM5), in the two respective
directions, now yield
\[
 \boxed{
 \begin{split}
 D(\mu_B^{\xi,h}\Vert\widehat\mu_{B,R}^{\xi,h}),
 \quad D(\widehat\mu_{B,R}^{\xi,h}\Vert\mu_B^{\xi,h})
    &\le\frac{d_{B,R}^2}{2}+\frac{N_\Sigma e_R^2}{8},\\
 D_{\rm sym}(\mu_B^{\xi,h},\widehat\mu_{B,R}^{\xi,h})
    &\le d_{B,R}^2+\frac{N_\Sigma e_R^2}{4}.
 \end{split}
 }
 \tag{BRM15}
\]
No decoder expectation under the unknown true retained law remains:
its conditional bound is uniform and the hidden volume was paid
deterministically. Any common normalized observation channel
decreases these entropies.

There is a separate useful pointwise statement. Put
\[
 A_{B,R}^{\xi,h}(\sigma)
 :=E_h^\xi(\sigma)-E_{R,h}^\xi(\mathcal T_B\sigma)
       -\log Q_{\mathcal T_B\sigma,R}^{\xi,h}(\sigma_H).
 \tag{BRM16}
\]
It equals the record residual plus the exact/local decoder log
ratio, so \(|A_{B,R}^{\xi,h}|\le2d_{B,R}\). Equivalently it can
be computed without either exact conditional normalizer:
\[
 A_{B,R}^{\xi,h}(\sigma)
 =E_h^\xi(\sigma)-E_h^\xi(\sigma^+)
       +\log Q_{\mathcal R,R}^{\xi,h}(+)
       -\log Q_{\mathcal R,R}^{\xi,h}(\sigma_H),
 \qquad \mathcal R=\mathcal T_B\sigma.
 \tag{BRM17}
\]
Consequently
\[
 \frac{d\mu_B^{\xi,h}}{d\widehat\mu_{B,R}^{\xi,h}}(\sigma)
   =e^{A_{B,R}^{\xi,h}(\sigma)}
          \frac{Z_{B,R}^\xi(h)}{Z_B^\xi(h)},\qquad
 \left|\log\frac{d\mu_B^{\xi,h}}
                  {d\widehat\mu_{B,R}^{\xi,h}}\right|
       \le3d_{B,R}.
 \tag{BRM18}
\]
The oscillation of that log density is at most \(4d_{B,R}\).
The pointwise estimate is less sharp than (BRM15) for ordinary
entropy, but survives complete positive reweighting.

## 6. Source and complete observable

The preceding construction is uniform in every real \(h\), while
the record map itself remains the same zero-source map. In
particular the full source-dependent normalizers satisfy
\[
 |\log Z_B^\xi(h)-\log Z_{B,R}^\xi(h)|\le d_{B,R},\qquad
 \left|\log\frac{Z_B^\xi(h)}{Z_B^\xi(0)}
       -\log\frac{Z_{B,R}^\xi(h)}{Z_{B,R}^\xi(0)}\right|
       \le2d_{B,R}.
 \tag{BRM19}
\]
The source is kept inside every relevant patch probability and
canonical energy. This estimate does not apply a zero-source
decoder to a newly sourced record law.

The source-indexed reference pressures in (BRM19) need not be
the logarithmic Laplace transform of one fixed approximate spin
measure: the decoder and extracted pressure both change with \(h\).
For one consistent spin law, use (BRM14) at \(h=0\) and tilt that
entire law by the same complete positive weight as the true law.

More precisely let \(F(\sigma)\ge0\) have a nonzero finite
normalizer. Equation (BRM18) gives
\[
 \left|\log
   \frac{\mu_B^{\xi,0}(F)}
        {\widehat\mu_{B,R}^{\xi,0}(F)}\right|
       \le3d_{B,R}.
 \tag{BRM20}
\]
This includes arbitrary real linear Laplace weights and rare
event indicators. For the two normalized complete tilts
\(\mu^F\) and \(\widehat\mu^F\), the unnormalized log-density
oscillation is still at most \(4d_{B,R}\). Applying the same
bounded-range argument with half-range \(2d_{B,R}\) proves
\[
 D(\mu^F\Vert\widehat\mu^F),\
 D(\widehat\mu^F\Vert\mu^F)\le2d_{B,R}^2,\qquad
 D_{\rm sym}(\mu^F,\widehat\mu^F)\le4d_{B,R}^2.
 \tag{BRM21}
\]
Here the approximate conditional decoder under \(F\) is the
actual reweighted conditional decoder of the full approximate
law. It is not left unchanged by an implicit normalization.
No mixing theorem for an arbitrary nonlinear source is used;
this consequence follows solely from the finite pointwise
density comparison.

For any real observable \(G\), the same bound gives
\[
 |\mu_B^{\xi,h}(G)-\widehat\mu_{B,R}^{\xi,h}(G)|
 \le(e^{3d_{B,R}}-1)\,
                   \widehat\mu_{B,R}^{\xi,h}(|G|).
 \tag{BRM22}
\]
The full positive weights and all finite mixed spin moments
are thus covered. A continuum assertion still requires the
original model's volume, boundary and normalization limits.

## 7. One autonomous sampler, with its cost exposed

The finite record measure in (BRM10) can be realized without
access to a sample from \(\nu_B^{\xi,h}\) or to either global
normalizer. A useful lift to all raw spin configurations is
\[
 \widetilde\pi_{B,R}^{\xi,h}(\sigma)
  =\frac1{Z_{B,R}^\xi(h)}
       \exp\left\{E_{R,h}^\xi(\mathcal T_B\sigma)
                  -|H(\mathcal T_B\sigma)|\log2\right\}.
 \tag{BRM23}
\]
The fiber cardinality in (BRM3) shows that its pushforward is
exactly \(\pi_{B,R}^{\xi,h}\). It is strictly positive on every
raw-spin configuration. Its hidden spins are fair conditional
on the record; this lift is used to sample the record, not as
the approximate Ising reconstruction.

It is also a finite-range raw-spin Gibbs measure. The timed
record map has the BSC deterministic input radius
\(R_{\rm dep}=2r((2r+3)^3+1)+1\). Composing each finite-range
record term with that map gives a raw-spin interaction of
coarse range at most \(R_{\rm dep}+\ell_R+O(1)\); the erasure
count is local as well. No hard transcript constraint needs
to be enforced in raw-spin proposals, because every raw
configuration maps to an admissible transcript.

Here is an explicit independent rejection realization. Let
\(\mathcal E_B\) be the set of original bonds appearing in
(BRM2), and define finite known constants
\[
 \begin{split}
 B_h&=\beta_c|\mathcal E_B|+\sum_{x\in V_B}|h_x|,\\
 C_h^{\rm patch}
   &=\sum_{x\in\Sigma_B}
           \log(1+e^{2|h_x|+12\beta_c}),\\
 C_h&=B_h+C_h^{\rm patch},\qquad
 D_h=2B_h+C_h^{\rm patch}+N_\Sigma\log2.
 \end{split}
 \tag{BRM24}
\]
The total original one-site field is at least
\(-|h_x|-6\beta_c\) for every configuration of its original
neighbors. Thus each finite-patch plus probability is at least
\((1+e^{2|h_x|+12\beta_c})^{-1}\). It follows that the lifted
log weight in (BRM23) lies between
\(-B_h-N_\Sigma\log2\) and \(C_h\).

Draw all spins in \(V_B\) independently and fairly, compute
\(\mathcal R=\mathcal T_B\sigma\), and accept that record with
probability
\[
 \exp\{E_{R,h}^\xi(\mathcal R)
             -|H(\mathcal R)|\log2-C_h\}.
 \tag{BRM25}
\]
This probability lies in \([e^{-D_h},1]\). A proposed record
has fair-spin probability \(2^{|H(\mathcal R)|-|V_B|}\).
Multiplying by (BRM25) cancels the fiber cardinality, leaving
weight proportional to \(e^{E_{R,h}^\xi(\mathcal R)}\).
Consequently the accepted record is exactly distributed as
\(\pi_{B,R}^{\xi,h}\). The expected number of independent
raw-spin trials is at most \(e^{D_h}\).

Every acceptance factor is calculable from the finite
transcript, the specified fields, and finite patch partition
ratios. The local admissibility rules are computable; drawing
the raw proposal and applying the map enforces them directly.
The acceptance lower bound can be exponentially poor in the
original volume and source norm. No rapid mixing, inexpensive
normalization, or computational speedup is claimed.

The positive lift also admits ordinary local raw-spin heat
baths, which are irreducible in finite volume because every
raw configuration has positive probability. Their invariant
law is (BRM23), hence their record marginal at stationarity
is the autonomous reference. This observation supplies no
uniform mixing rate. The explicit rejection construction is
what makes an exact reference sample available here without
assuming such a rate.

## 8. Exact correction with no hidden-component normalizer

After obtaining a reference record, discard the fair hidden
completion used by the proposal and sample its hidden spins
from the normalized local decoder \(Q_{\mathcal R,R}^{\xi,h}\).
This produces \(\widehat\mu_{B,R}^{\xi,h}\). Compute
\(A_{B,R}^{\xi,h}(\sigma)\) using (BRM17), and accept the
completed spin field with probability
\[
 a_{\rm corr}(\sigma)=
       \exp\{A_{B,R}^{\xi,h}(\sigma)-2d_{B,R}\}.
 \tag{BRM26}
\]
The probability lies in \([e^{-4d_{B,R}},1]\), uniformly
in the boundary and source.

Multiplication of the proposal probability by this factor
gives
\[
 \widehat\mu_{B,R}^{\xi,h}(\sigma)a_{\rm corr}(\sigma)
   =\frac{e^{-2d_{B,R}}}{Z_{B,R}^\xi(h)}
                              e^{E_h^\xi(\sigma)}.
 \tag{BRM27}
\]
Thus the accepted field has the **exact** original
finite-volume Ising law \(\mu_B^{\xi,h}\). Neither
\(Z_B^\xi(h)\), \(Z_{B,R}^\xi(h)\), nor an exact hidden
component partition function is used to make the decision.
Its average acceptance is
\[
 \widehat\mu_{B,R}^{\xi,h}(a_{\rm corr})
 =e^{-2d_{B,R}}\frac{Z_B^\xi(h)}{Z_{B,R}^\xi(h)}
 \in[e^{-3d_{B,R}},e^{-d_{B,R}}],
 \tag{BRM28}
\]
where the sharper interval uses (BRM11); the pointwise
lower bound in (BRM26) remains valid. In particular the
expected number of exact reference proposals is at most
\(e^{3d_{B,R}}\), and tends to one as \(d_{B,R}\to0\).

The inexpensive correction relative to an exact reference
proposal does not remove the exposed cost of generating
that proposal. Combining the explicit bounds above gives
at most \(e^{D_h+3d_{B,R}}\) expected fair raw-spin trials,
before charging the finite patch calculations themselves.
Using a finite-time approximate sampler for the reference
would in general give an approximate, not exact, corrected
law; exactness in (BRM27) uses the exact reference law.

The same calculation supplies an exact normalizer-ratio
identity
\[
 \widehat\mu_{B,R}^{\xi,h}
           (e^{A_{B,R}^{\xi,h}})
       =Z_B^\xi(h)/Z_{B,R}^\xi(h).
 \tag{BRM29}
\]
The random integrand lies between \(e^{-2d_{B,R}}\) and
\(e^{2d_{B,R}}\). This is a bounded correction observable
under the explicit reference proposal, not a claim that
its global proposal measure can be sampled cheaply.

## 9. Physical window and an infinite-volume approximation sequence

For a fixed bounded physical box, take a finite ownership-box
cover with \(|B_a|=O(a^{-3}n^{-3})\), and choose
\[
 \begin{split}
 n(a)&=2^{\lceil\log_2(c\log(1/a))\rceil},\\
 R_a&=1+\left\lceil
       \frac{2\log n+(3+\epsilon)\log(1/a)}
            {|\log\rho|}\right\rceil,\qquad \epsilon>0.
 \end{split}
 \tag{BRM30}
\]
Then \(N_\Sigma=O(a^{-3}n^{-1})\),
\(e_{R_a}=O(n^{-2}a^{3+\epsilon})\), and hence
\[
 \begin{split}
 d_{B_a,R_a}&=O(a^\epsilon n^{-3}),\\
 D_{\rm sym}(\nu_{B_a}^{\xi,h},\pi_{B_a,R_a}^{\xi,h}),
 \quad
 D_{\rm sym}(\mu_{B_a}^{\xi,h},
                         \widehat\mu_{B_a,R_a}^{\xi,h})
       &=O(a^{2\epsilon}n^{-6}),\\
 1-\widehat\mu_{B_a,R_a}^{\xi,h}(a_{\rm corr})
       &=O(a^\epsilon n^{-3}),\\
 \ell_{R_a}&=O(1),\qquad
 aR_a=O(a\log(1/a))\longrightarrow0.
 \end{split}
 \tag{BRM31}
\]
The decoder term \(N_\Sigma e_{R_a}^2\) is smaller than the
displayed squared global error. These estimates are uniform
in every finite real source vector and ordinary boundary
at the chosen finite volume. No critical boundary-screening
rate was needed for this comparison.

If all fixed polynomially normalized observables in that
bounded physical box are to be compared with one schedule,
replace \((3+\epsilon)\log(1/a)\) in (BRM30) by
\(3\log(1/a)+\log(1/a)^2\). Then
\[
 d_{B_a,R_a}=O(n^{-3}e^{-\log(1/a)^2}),\qquad
 aR_a=O(a\log(1/a)^2)\longrightarrow0.
 \tag{BRM32}
\]
Equation (BRM22) now pays every fixed polynomial growth
bound. The coarse pressure range grows logarithmically
on this stronger schedule; its physical range still vanishes.
This observation concerns bounded-window observables, not
unpaid Schwartz tails or the original all-scale limit.

There is also an autonomous approximation to the prescribed
infinite-volume state at a fixed microscopic lattice. Let
\(V_{B_L}\) exhaust boxes with free boundary. Choose \(R_L\)
so that \(e_{R_L}N_\Sigma(B_L)\to0\), and construct the
reference spin laws above from their own finite weights.
For every fixed finite spin set \(F\),
\[
 \|\widehat\mu_{B_L,R_L}^{\,{\rm f},0}|_F
                -\mu_{B_L}^{\,{\rm f},0}|_F\|_{\rm TV}\to0,
 \qquad
 \widehat\mu_{B_L,R_L}^{\,{\rm f},0}|_F
       \longrightarrow\mu_{\beta_c}^{\rm f}|_F.
 \tag{BRM33}
\]
The second assertion uses exactly the original free-boundary
definition of the state. The reference sequence needs no
initial sample from that state. At fixed \(n\), a patch
radius of order \(\log L\) suffices; allowing \(n\) to grow
like \(\log L\) can instead keep the coarse pressure range
bounded. These are varying finite references, not a
uniqueness theorem for one fixed infinite strong-reference
interaction.

To use such finite volumes for a growing continuum
observation window, their discrepancy from the actual
infinite critical state must still be controlled on that
window. The finite-volume approximation error proved here
does not provide a critical boundary-screening rate or
justify exchanging the volume and continuum limits.

## 10. Remaining scope

The true-initialization requirement has been removed for the
finite-volume strong reference: its complete positive weight,
normalizer, direct sampling construction and local decoder
are all specified without an unknown retained marginal.
The approximation has a deterministic global error, quadratic
entropy, uniform real-source control, and an exact correction
whose acceptance approaches one when that error vanishes.

The strong original interiors are still retained, and the
reference may be computationally difficult. The exposed
sampling bound is allowed to be exponentially poor. No
high-temperature assertion about that reference, fixed-scale
infinite reference-state uniqueness, compressed RG closure,
nonzero non-Gaussian amplitude, or full conformal scaling
limit follows.

## Derivation source

* [balaban-adaptive-reveal.md](balaban-adaptive-reveal.md),
  BAR6--BAR7: the finite reveal protocol, cut-buffer convention
  and exact unrestricted raw fiber.
* [balaban-stationary-cover.md](balaban-stationary-cover.md),
  the finite color-round construction, local transcript
  constraints and deterministic dependency radius.
* [balaban-stopping-action.md](balaban-stopping-action.md),
  BSA7--BSA10: the complete finite pushforward counting
  convention and actual original-spin boundary energy.
* [balaban-stopping-moment.md](balaban-stopping-moment.md),
  BSM5--BSM15: the all-plus pressure identity and local
  strong-reference extraction.
* [balaban-local-decoder.md](balaban-local-decoder.md),
  BLD4--BLD12: arbitrary-field raw-prefix locality and
  the normalized decoder's two directed entropy bounds.
* [balaban-resampling-path.md](balaban-resampling-path.md),
  BRP2--BRP8: the preceding trajectory construction and
  its explicit true-initialization limitation.

The deterministic full-volume residual, autonomous
normalization, bounded-range entropy, fair-spin lift,
normalizer-free exact correction and source/volume
consequences are derived in this note. No boundary-uniform
rare-domain theorem or rapid-mixing input is imported.
