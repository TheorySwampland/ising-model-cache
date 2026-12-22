# Formation curvature and an exact stopping law for ordinary iid pins

Date: 2026-10-28 (America/Los_Angeles).
Continuation baseline: main at 03379889. The complete ENTRY was reread.
These are exploratory author derivations, not independent verification
or a literature-priority claim.

## 1. Outcome and scope

For the ordinary source-weighted iid pin list, the expected logarithmic
formation probability has nonnegative, decreasing discrete curvature.
Its curvature drops define a positive measure on the **complete iid
history, selected visit index, and two observed source sites**. The newly
arriving third site is retained as the corresponding entry of the history.
After normalization, the full history and the observed pair are exactly
independent, with explicit marginals. The selected index remains
dependent on the history and the pair; it is realized by a genuine
quantile stopping time.

In the original variance-one critical source family, this measure is
within a proved error tending to zero, in full total variation, of the
actual compensated nonlinear response along the independent pin path.
The comparison is over the entire time and count range. It uses the
already paid critical growing horizon to bound the error, not to assert
bounded-time capture.

Two exact identities connect the stopping index to the source weight
and the probability that every source spin is plus. They show that a
vanishing late tail carries its order-\(W_R^2\) first moment, although
almost all of its probability is already captured by the previously
proved \(o(W_R^2)\) prefix. This gives a concrete limitation of moment
arguments for the remaining \(O(W_R)\)-visit problem.

The independent generator, whole-time regression bound, iid-history
response and longer capturing prefix are adopted from session 3's
[independent-pin-flow at c2dee357][IP], read in full. The ordinary
formation weights also occur in its [response-count][CT]. The additional
statements here are the formation-curvature stopping law, its paid
full marked comparison, and its exact formation-energy moments. No
positive response fraction within \(O(W_R)\) visits is proved.

### Continuation — 2026-10-29 (UTC)

[Response covariance levels](response-covariance-level.md), CL21--CL28,
identifies this note's independent uniform threshold with the actual
preterminal relative pair covariance, in an L1 coupling retaining the
complete iid history, pair and selected index. CL10--CL20 also proves
uniform source-variance and pair-covariance levels under the actual
magnetic response. The latter is not a complete actual-history
comparison, and atomic covariance levels are not claimed close in
total variation to a continuous uniform variable.

[Current survival clock](current-survival-clock.md), CS26--CS40,
constructs a distinct original-current lift of the total covariance
drop. Rare components with very small source mass carry its count
mean. Its fractional count moments below order one vanish at scale
\(W_R^2\); CS40 transfers those bounds here through FC's exact tail
domination, rather than total variation of unbounded observables.
The missing \(O(W_R)\) capture remains open.

[Screened cluster susceptibility](screened-cluster-susceptibility.md),
SC28--SC35, uses the same free set-formation functional to pay
multi-site FK avoidance and its conditional fluctuation cost through
a fixed-horizon posterior supermartingale. The count functional here
retains its repeated-visit contribution \((n-|A_n|)\log2\).

### Continuation — 2026-10-28 (America/Los_Angeles), baseline 532eb5b8

[Initial response clocks](initial-response-clocks.md), IC7--IC20,
computes the exact first-visit formation decrement. For every critical
microscopic window \(W_Rt_R\to0\), its early probability is asymptotic
to three times the total covariance-drop probability; pure nonlinear
and magnetic response are smaller at that order. The nonlinear initial
curvature is nevertheless asymptotic to \(B_R\), and IC12a--IC12b
recovers the complete original four-mark fourth-deficit tensor at the
second visit. The newly adopted UP upper now gives IC23--IC25's
relative remainder throughout every microscopic window with
\(W_Rt_R\to0\). The full four-mark/time law tends in TV to the
fourth-deficit tensor times \(2u\,du\); pure nonlinear mass is
asymptotic to \(B_Rt_R^2/2\). Repeated positions are retained. This
payment uses the exact one-prior-arrival contribution and the new
upper rate, not division of the whole-time TV error by a small mass.

[Early marked current](early-marked-current.md) gives the distinct
relative comparison for pure nonlinear response on fixed and
nearest-zero time windows. It adopts the concurrent Binder-proportional
lower bound, so FC36 also retains a \(cB_R\) early formation probability.
The independently shared direct-hit current lift retains the full
original current and input record; it does not identify the FC and
covariance-drop clocks at microscopic times. A uniform positive
Binder amplitude remains open.

Session 6's [formation-clock entropy][FE] proves an exact reverse-entropy
bridge from this formation clock to the magnetic clock. IC21 uses that
identity to identify its initial derivatives. The subsequently adopted
RC lower-rate theorem gives IC22's one-sided domination of magnetic
response by pure nonlinear and formation response on every fixed
bounded window. The subsequent UP theorem gives the matching upper
for ordinary pure nonlinear response; FC itself retains its extra
initial linear contribution, so an analogous magnetic-density upper
for FC near zero would be false. No growing-window equivalence follows.
The magnetic source-record law and the ordinary FK terminal-avoidance
posterior remain distinct experiments.

[FE]: https://github.com/TheorySwampland/ising-model-cache/blob/150eea200aa9a1db5d78485121f9ad0b0a77b930/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/formation-clock-entropy.md

## 2. Fixed source and the ordinary iid experiment

Initially let \(\mu\) be a zero-field free ferromagnetic Ising law on
a finite graph, and take a finite nonempty source support \(S\):

\[
 X=\sum_{i\in S}w_i\sigma_i,\quad w_i>0,\quad
 v=\mu X^2,\quad W=\sum_iw_i,\quad
 G_{ij}=\mu(\sigma_i\sigma_j),\quad
 c_i=\mu(X\sigma_i),\quad M=\max_{i\in S}c_i,
 \quad \mathfrak b=\sum_{i,j\in S}w_iw_jG_{ij}^2.
 \tag{FC1}
\]

No separate normalization of a pinned or restricted source is made.
Write

\[
 a(A)=\mu(\sigma_A=+),\qquad
 \mu_A=\mu(\,\cdot\mid\sigma_A=+),\qquad
 m_i^A=\mu_A\sigma_i,\quad
 C_{ij}^A=\operatorname{Cov}_{\mu_A}(\sigma_i,\sigma_j),
 \quad m_A=\mu_AX,\quad v_A=\operatorname{Var}_{\mu_A}X.
 \tag{FC2}
\]

An already pinned site has mean one and zero covariance. Thus the
formulas below include repeated visits and repeated source marks.
FKG and GHS give \(m_i^A\ge0\), \(C_{ij}^A\ge0\), and, under adding
plus pins, increasing means and decreasing covariances. In particular
\(C_{ij}^A\le G_{ij}\).

Let \(I_1,I_2,\ldots\) be ordinary iid locations of law
\(\varrho(i)=w_i/W\). Put \(A_n=\{I_1,\ldots,I_n\}\), \(A_0=\varnothing\),
and denote the complete product history law by \(Q\). Define

\[
 L_n=\log[2^n a(A_n)],\qquad \Phi_n=E_Q L_n,\qquad
 \Delta\Phi_n=\Phi_{n+1}-\Phi_n.
 \tag{FC3}
\]

The factor is \(2^n\), including multiplicities. A repeated visit
increases \(L_n\) by \(\log2\), even though it changes neither the pins
nor the conditional spin law.

## 3. Exact count curvature

Introduce the nonnegative pair potential

\[
 \psi_{ij}(A)=
 \log\left(1+
 \frac{C_{ij}^A}{(1+m_i^A)(1+m_j^A)}\right),
 \qquad
 \kappa(A)=\sum_{i,j}w_iw_j\psi_{ij}(A).
 \tag{FC4}
\]

Here \(\kappa(A)\) is a formation potential, not a spin cumulant.
It decreases under adding any plus pin. Both a decreasing numerator
and increasing positive denominators are used in this assertion.
Also

\[
 0\le\kappa(A)\le v_A,\qquad
 \kappa_*:=\kappa(\varnothing)
       =\sum_{i,j}w_iw_j\log(1+G_{ij}),
 \qquad
 (\log2)v\le\kappa_*\le v,\qquad
 0\le v-\kappa_*\le\tfrac12\mathfrak b.
 \tag{FC5}
\]

The last two estimates follow, for \(0\le x\le1\), from
\((\log2)x\le\log(1+x)\le x\) and
\(\log(1+x)\ge x-x^2/2\).

Binary conditioning gives, including \(i=j\) and pinned coordinates,

\[
 m_i^{A+j}-m_i^A=\frac{C_{ij}^A}{1+m_j^A},\qquad
 \log\frac{1+m_i^{A+j}}{1+m_i^A}=\psi_{ij}(A).
 \tag{FC6}
\]

On the other hand
\(L_{n+1}-L_n=\log(1+m_{I_{n+1}}^{A_n})\).
Average this identity and then use FC6 for the next iid visit:

\[
 \boxed{
 \Delta\Phi_n=\frac1W E_Q\sum_iw_i\log(1+m_i^{A_n}),
 \qquad
 W^2\Delta^2\Phi_n=E_Q\kappa(A_n).}
 \tag{FC7}
\]

Consequently

\[
 \Phi_0=\Phi_1=0,\qquad
 \Delta^2\Phi_n\ge0,\qquad
 \Delta^3\Phi_n\le0.
 \tag{FC8}
\]

Only these signs are established. No sign is assigned to higher
discrete derivatives. In particular, the curvature-drop sequence
below is not asserted to be decreasing or log-concave.

There is also an exact annealed identity:

\[
 Z_n:=E_Q e^{L_n}
   =\mu\left(1+\frac XW\right)^n.
 \tag{FC9}
\]

Indeed, conditional on the spin configuration, the iid probability
of seeing only plus spins at the \(n\) listed locations is
\(((W+X)/(2W))^n\). This calculation retains repeated locations.
If \(P_n\) is the formation-reweighted law of the length-\(n\) list,
with density \(e^{L_n}/Z_n\) relative to \(Q\), then

\[
\boxed{\log Z_n-\Phi_n=D(Q_n\Vert P_n).}
 \tag{FC10}
\]

In FC10, \(Q_n=\varrho^{\otimes n}\) is the ordinary length-\(n\)
product law, equivalently the prefix marginal of \(Q\). The joint list-spin
experiment defining \(P_n\) has conditional spin law \(\mu_{A_n}\)
and spin marginal proportional to
\((1+X/W)^n\mu\). That last finite-count tilt is kept explicitly;
it is not identified with \(e^{tX}\mu\) at growing \(n\).

## 4. A positive law retaining the entire history and response marks

On the space of the complete iid history \(\omega\), a visit
\(n\ge1\), and an ordered observed pair \(i,j\in S\), define

\[
 \mathsf C(d\omega,n,i,j)=Q(d\omega)w_iw_j
       [\psi_{ij}(A_{n-1})-\psi_{ij}(A_n)].
 \tag{FC11}
\]

The new pin is \(I_n(\omega)\), so this definition also retains all
three microscopic sites. Positivity follows from FC4. Every source
site is eventually visited almost surely. Hence, on every such
complete history,

\[
 \sum_{n\ge1}
 [\psi_{ij}(A_{n-1})-\psi_{ij}(A_n)]
       =\log(1+G_{ij}).
 \tag{FC12}
\]

Thus \(\mathsf C(1)=\kappa_*\), and its normalized history-pair marginal
is exactly

\[
 \boxed{
 \widehat{\mathsf C}(d\omega,i,j)
   =Q(d\omega)\nu_{\log}(i,j),\qquad
 \nu_{\log}(i,j)=
    \frac{w_iw_j\log(1+G_{ij})}{\kappa_*}.}
 \tag{FC13}
\]

This is joint independence of the complete ordinary iid history and
the observed pair. It does not make the selected visit independent.
The third site \(I_n\) has not been replaced by a fresh independent
source sample.

### A genuine stopping construction

Draw the complete iid list under \(Q\), an independent pair under
\(\nu_{\log}\), and an independent \(U\) uniform on \((0,1)\).
For a pair with positive \(\log(1+G_{ij})\), set

\[
 J=\inf\{n\ge1:
       \psi_{ij}(A_n)\le U\log(1+G_{ij})\}.
 \tag{FC14}
\]

Pairs of zero weight need not be defined. The index is a stopping
time for the filtration generated by the successive iid visits,
with \(i,j,U\) revealed at time zero. Conditional on the whole list
and the pair, its probability of taking the value \(n\) is exactly
the drop in FC11 divided by \(\log(1+G_{ij})\). This proves that
FC14 realizes \(\widehat{\mathsf C}\), with its actual selection rule
unchanged.

As in the already proved independent Gamma clock, one may append
independent exponential waiting times of rate \(W\). Conditional on
the list, the pair and \(J\), the selected arrival time is exactly
\(\operatorname{Gamma}(J,W)\). These waiting times remain independent
of the selection weights; this is not the calibrated clock of the
actual magnetic record in CT.

## 5. Full marked comparison to actual conditional nonlinear response

For a visit of \(k=I_n\) after the set \(A=A_{n-1}\), put

\[
 \delta_i(A,k)=\frac{C_{ik}^A}{1+m_k^A}.
 \tag{FC15}
\]

The exact one-spin covariance identity is

\[
 C_{ij}^A-C_{ij}^{A+k}
 =\frac{-\kappa_{3,\mu_A}(\sigma_i,\sigma_j,\sigma_k)}
         {1+m_k^A}
       +\delta_i(A,k)\delta_j(A,k).
 \tag{FC16}
\]

All terms are nonnegative. Define the total covariance-drop measure
\(\mathsf D\) by replacing the bracket in FC11 by
\(C_{ij}^{A_{n-1}}-C_{ij}^{A_n}\), and define \(\mathsf N\) by replacing
it by the first term on the right of FC16. These are the actual
conditional Ising kernels on the same ordinary iid history.

\[
 \mathsf D(1)=v,\qquad
 \mathsf D-\mathsf N\ge0,\qquad
 (\mathsf D-\mathsf N)(1)
 =E_Q\sum_{n\ge1}(m_{A_n}-m_{A_{n-1}})^2=:a^0.
 \tag{FC17}
\]

Here \(\mathsf N\) is precisely the compensated independent nonlinear
response of IP30--IP35, with two observed sites and the arriving pin.
It is not the uncompensated third cumulant under the actual magnetic
record. The latter is a separate response law.

### The local comparison and its sign

Write \(C=C_{ij}^A\), \(C'=C_{ij}^{A+k}\),
\(a=1+m_i^A\), \(b=1+m_j^A\), and similarly \(a',b'\).
Split the pair-potential drop into a covariance decrease at frozen
means and a subsequent denominator increase:

\[
\begin{split}
 \log(1+C/(ab))-\log(1+C'/(a'b'))
 ={}&[\log(1+C/(ab))-\log(1+C'/(ab))]\\
 &+[\log(1+C'/(ab))-\log(1+C'/(a'b'))].
\end{split}
 \tag{FC18}
\]

The first bracket lies between zero and \(C-C'\).
For the second bracket, the absolute derivative with respect to
either \(a\) or \(b\), while both are at least one, is at most \(C'\).
Therefore the positive excess of the potential drop over the
covariance drop is at most

\[
 C'\,[m_i^{A+k}-m_i^A+m_j^{A+k}-m_j^A].
 \tag{FC19}
\]

After multiplication by \(w_iw_j\) and summation, use \(C'\le G_{ij}\)
and \(c_i\le M\) to bound this by
\(2M(m_{A+k}-m_A)\). This is a bound on the positive part on the
full marked space, before forgetting either observed site.

Append the independent rate-\(W\) waiting times and cut the path at
an arbitrary deterministic time \(T\). Its visited set has the
ordinary birth law
\(\nu_T=\bigotimes_i\operatorname{Bernoulli}(1-e^{-Tw_i})\).
Before \(T\), FC19 telescopes to at most \(2Mm_{A_T}\).
After \(T\), the remaining positive excess is at most all remaining
curvature mass, namely \(\kappa(A_T)\). Since the total mass difference
is \(\mathsf D(1)-\mathsf C(1)=v-\kappa_*\ge0\), this proves

\[
 \boxed{
 \|\mathsf C-\mathsf D\|_1
 \le4M E_{\nu_T}m_A+2E_{\nu_T}\kappa(A)
       +(v-\kappa_*)
 \le4MF'(T)+2V_0(T)+\tfrac12\mathfrak b.}
 \tag{FC20}
\]

Here \(F(t)=\log\mu e^{tX}\), \(V_0(t)=E_{\nu_t}v_A\), and the last
step uses the already proved stochastic sandwich
\(E_{\nu_T}m_A\le F'(T)\).
The norm is the integral of absolute density difference, without a
factor \(1/2\). FC20 holds for the full history, selected index, both
observed marks and the new pin, and also if all independent waiting
times are retained.

Finally,

\[
 \boxed{
 \|\mathsf C-\mathsf N\|_1
 \le4MF'(T)+2V_0(T)+\tfrac12\mathfrak b+a^0.}
 \tag{FC21}
\]

No ordinary-record TV estimate was multiplied by an unbounded
response observable. The response is already included in FC11 and
FC16, and its entire positive mass is paid.

## 6. Original critical specialization and exact error

Use the prescribed infinite-volume critical free state on
\(\mathbb Z^3\), a fixed nonzero nonnegative compact smooth profile,
and its original variance-one source \(X_R\). Adopt the original-state
quantities and estimates from IP3--IP4 and PP:

\[
\begin{gathered}
 v_R=1,\quad M_RW_R\le A_f,\quad
 H_R=W_R\max_iw_{R,i}\asymp_f\chi_R^{-1},\quad
 \eta_R=m_c(H_R)\longrightarrow0,\quad
 \mathfrak b_R\le C_f\chi_R^{-1/2}\longrightarrow0,\\
 F_R'(2W_R)\le2W_R\eta_R,\qquad
 V_0(2W_R)\le\eta_R,\qquad
 a_R^0\le(2A_f+1)\eta_R.
\end{gathered}
 \tag{FC22}
\]

The factor two in the first derivative estimate is GHS concavity
of the homogeneous magnetization. The last estimate is the sharper
whole-time regression bound IP15, adopted with its existing proof.

Taking \(T=2W_R\) in FC21 gives the whole-history, whole-count theorem

\[
 \boxed{
 \|\mathsf C_R-\mathsf N_R\|_1
 \le \tfrac12\mathfrak b_R+(10A_f+3)\eta_R
       =:\varepsilon_R\longrightarrow0.}
 \tag{FC23}
\]

For sufficiently large \(R\), both measures have positive mass.
Since \(\kappa_{*,R}\ge\log2\), normalization is explicitly paid:

\[
 d_{\rm TV}
 \left(\frac{\mathsf C_R}{\kappa_{*,R}},
       \frac{\mathsf N_R}{1-a_R^0}\right)
 \le\frac{\varepsilon_R}{\kappa_{*,R}}.
 \tag{FC24}
\]

All bounded joint tests of the full iid history, selected index and
three sites transfer by this bound. Unbounded count moments do not
transfer automatically; Section 8 shows why that qualification matters.
In particular, no full-record comparison to the actual magnetic
\(\pi_t\) response is claimed here.

The companion [response-site-isolation.md](response-site-isolation.md),
RI19--RI25, separately removes the independent birth compensator over
the entire time axis. Combining that estimate with FC23 extends this
full marked comparison to the uncompensated independent third response.
It also transfers bounded local-background tests, while the moment
qualification above remains essential.

The total covariance-drop measure itself telescopes pair by pair to
\(w_iw_jG_{ij}\), independently of the complete history. Combining
this fact with FC17 already gives approximate independence of the
history and observed pair under the nonlinear measure, with error
at most \(a_R^0\). This is a direct combination of the previously
proved IP31 and IP33, not an additional priority claim. The added
content in FC23 is the full selected-index comparison to the
formation-curvature stopping rule.

## 7. Exact stopping moments and a positive formation deficit

Let \(J\) have the law in FC14 and retain the finite-source notation.
Its tail and point probabilities are

\[
 \Pr_{\widehat{\mathsf C}}(J>n)
     =\frac{E_Q\kappa(A_n)}{\kappa_*},\qquad
 \Pr_{\widehat{\mathsf C}}(J=n)
     =-\frac{W^2}{\kappa_*}\Delta^3\Phi_{n-1}
       \quad(n\ge1).
 \tag{FC25}
\]

Because \(S\) is finite and every \(\varrho(i)>0\), the complete-cover
time has an exponential tail. Hence all sums used below converge.
As \(n\) grows, the exact endpoint values in FC3 and FC7 are

\[
 \Delta\Phi_n\longrightarrow\log2,\qquad
 \Phi_n-n\log2\longrightarrow\log a(S).
 \tag{FC26}
\]

Summing FC7 first once and then with the integer weights \(n+1\)
therefore yields

\[
 \sum_{n\ge0}E_Q\kappa(A_n)=W^2\log2,\qquad
 \sum_{n\ge0}(n+1)E_Q\kappa(A_n)=-W^2\log a(S).
 \tag{FC27}
\]

Together with FC25, these are the exact identities

\[
 \boxed{
 E_{\widehat{\mathsf C}}J=\frac{W^2\log2}{\kappa_*},\qquad
 E_{\widehat{\mathsf C}}[J(J+1)]
     =\frac{-2W^2\log\mu(\sigma_S=+)}{\kappa_*}.}
 \tag{FC28}
\]

They concern the actual formation probabilities and the actual
conditional covariance kernels. There is no independent-spin
replacement in either identity.

The finite-prefix identity can also be kept exactly. For a
nonnegative integer \(r\), put \(\binom r2=r(r-1)/2\).
Two discrete integrations of FC25 give

\[
 \boxed{
 \frac{\kappa_*}{W^2}\binom n2-\Phi_n
 =\frac{\kappa_*}{W^2}
       E_{\widehat{\mathsf C}}
          \binom{(n-J)_+}{2}\ge0.}
 \tag{FC29}
\]

Thus the deficit of the quenched formation pressure below its initial
quadratic curvature is an explicit truncated quadratic moment of the
same selected index. FC29 does not provide a positive lower bound
for that deficit.

## 8. The rare late tail carries the first moment

Session 3's paid prefix is

\[
 L_R=\left\lceil4W_R^2\sqrt{\eta_R}\right\rceil,\qquad
 E_Qv_{A_{L_R}}
 \le\sqrt{\eta_R}
       +e^{-cW_R^2\sqrt{\eta_R}}.
 \tag{FC30}
\]

Since \(\kappa(A)\le v_A\), its consequence for the exact stopping
law is

\[
 \Pr_{\widehat{\mathsf C}_R}(J>L_R)
 \le\frac{\sqrt{\eta_R}
       +e^{-cW_R^2\sqrt{\eta_R}}}{\kappa_{*,R}}
 \longrightarrow0,\qquad L_R=o(W_R^2).
 \tag{FC31}
\]

Nevertheless FC28 and \(\kappa_{*,R}\to1\) imply

\[
 \liminf_{R\to\infty}
 \frac{E_{\widehat{\mathsf C}_R}
          [J\,\mathbf1_{\{J>L_R\}}]}{W_R^2}
 \ge\log2.
 \tag{FC32}
\]

Indeed the contribution from \(J\le L_R\) is at most \(L_R=o(W_R^2)\),
while the complete first moment divided by \(W_R^2\) tends to
\(\log2\). These stopping indices are not uniformly integrable at
the \(W_R^2\) scale, despite convergence to zero in probability at
that scale. This directly prevents using their first moment to
upgrade the longer-prefix theorem to \(O(W_R)\) visits.

There is also a quantitative original-model tail constraint. On the
cubic nearest-neighbor model, the single-site DLR conditional plus
probability is at most
\(p_\beta=(1+e^{-12\beta_c})^{-1}<1\). Conditioning on only part of
the spins preserves that upper bound. Sequential conditioning and
zero-field FKG therefore give

\[
 2^{-|S_R|}\le\mu(\sigma_{S_R}=+)\le p_\beta^{|S_R|}.
 \tag{FC33}
\]

For the fixed smooth profile, \(|S_R|\asymp_f R^3\) and
\(W_R^2\asymp_f R^3/\chi_R\). FC28 consequently gives
\(EJ^2\asymp_f W_R^2|S_R|\). Applying Cauchy--Schwarz to the
tail contribution in FC32 yields, for large \(R\),

\[
 \boxed{
 \Pr_{\widehat{\mathsf C}_R}(J>L_R)
       \ge c_f\frac{W_R^2}{|S_R|}
       \ge \frac{c_f}{\chi_R}.}
 \tag{FC34}
\]

This is a vanishing late-tail lower bound for the exact curvature
law, consistent with FC31. Its scale need not exceed the error in
FC24; no such lower bound is transferred to the nonlinear law
without paying that difference.

## 9. Infinite volume, remaining estimate, and sources

All algebraic statements first hold for a fixed finite source in a
finite free graph. To pass to the prescribed critical state, fix \(R\)
and its infinite-state coefficients, then exhaust by free outer
graphs. Their source variances and rows are at most the original
ones, so FC20--FC21 apply with those finite variances without changing
the source normalization. At each fixed \(R\) there are finitely many
pin masks, every all-plus conditioning event has positive probability,
and all conditional moments converge. The iid cover-time bound
depends only on the fixed weights. It dominates the complete count
sums, uniformly in the outer graph, including the moment calculations.
Only after this exhaustion is \(R\) sent to infinity.

The resulting law concerns ordinary iid locations and genuine
all-plus conditional laws of the original model. Its complete history
has no formation-probability bias, but the response index retains
the actual covariance-dependent stopping rule FC14. The comparison
to nonlinear response retains that index and all its correlations.
The annealed law in FC9--FC10 is explicitly different and is used
only for the displayed exact entropy identity.

The missing estimate remains a fixed positive mass uniformly in R for \(J\le C W_R\), for
some fixed \(C\), or a positive lower bound for the corresponding
formation deficit FC29. Neither count concavity nor the exact global
formation-energy moments supplies it. No higher discrete derivative
sign is being assumed to prevent delayed response. The exact late
tail in FC32 is a limitation of a moment-based argument, not a
negative solution of the critical Ising problem.

Concurrent session 3's
[pin-synergy-scale at d544628b](https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-synergy-scale.md)
was read in full. Its actual conditional-variance synergy takes both
signs along the known sparse iid prefix. This concerns second set
differences of conditional variance and is consistent with the decreasing
logarithmic formation curvature here. FC8 assigns no sign to higher
discrete derivatives or to changes in the curvature-drop density.

Sources and adopted scopes:

- [Session 3 independent-pin-flow at c2dee357][IP], read in full:
  IP8--IP17 for the stochastic sandwich, compensated response and
  vanishing whole-time regression; IP30--IP39 for its genuine marks,
  complete ordinary iid history, Gamma clock and finite prefix.
  These results are inputs to FC22 and FC30, not re-claimed here.
- [Session 3 response-count at c2dee357][CT]: its actual formation
  weights retain \(2^n\), and its calibrated clock retains the actual
  magnetic record. FC9 is the elementary corresponding annealed
  identity; the stopping law here belongs instead to the ordinary
  independent history and is not that calibrated record law.
- [Session 3 pin-poissonization][PP], previously read in full:
  the original-state square-correlation estimate
  \(\mathfrak b_R\le C_f\chi_R^{-1/2}\). Its record entropy theorem
  is not needed to prove FC20--FC24.
- [Own independent-birth-response](independent-birth-response.md):
  the conventions for compensated versus uncompensated response and
  their exact one-pin decomposition. The finite graphical GHS/FKG
  statements are used only with nonnegative fields and hard-plus
  limits; no signed covariance ordering is inferred.

No other research unit or status file was changed. The full
non-Gaussian conformal-limit proposition remains open.

[IP]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/independent-pin-flow.md
[CT]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/response-count.md
[PP]: https://github.com/TheorySwampland/ising-model-cache/blob/97a289a29b8558ba4271c1944680026f6a962950/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-poissonization.md

## 10. Direct early-response transfer — 2026-10-29 (UTC)

There is a useful pointwise comparison that preserves even a small
early signal without subtracting the absolute error in FC24.
Write \(a=(1+m_x^A)(1+m_y^A)\), \(C=C_{xy}^A\), and let
\(C'=C_{xy}^{A+k}\le C\). The new denominator
\(a'=(1+m_x^{A+k})(1+m_y^{A+k})\) is at least \(a\).
Consequently

\[
 \begin{aligned}
 \psi_{xy}(A)-\psi_{xy}(A+k)
 &\ge \log(1+C/a)-\log(1+C'/a)\\
 &=\int_{C'}^C\frac{ds}{a+s}
 \ge\frac{C-C'}{a+C}
 \ge\frac14(C-C').
 \end{aligned}
 \tag{FC35}
\]

The last denominator is exactly
\(a+C=1+m_x^A+m_y^A+\mu_A(\sigma_x\sigma_y)
=4\mu_A(\sigma_x=\sigma_y=+)\le4\). This also holds for repeated
observed marks. Pinned or repeated arriving sites cause no exception.

Thus the raw curvature-drop measure dominates one quarter of the
raw total covariance-drop measure on the same complete iid history,
selected index and pair space. The latter in turn dominates the
compensated nonlinear response by the exact one-pin decomposition.
If \(\mathscr I(n)\) is the expected sum of the pure compensated
nonlinear variance drops in the first \(n\) ordinary iid visits, then

\[
 \boxed{\quad
 \Pr_{\widehat{\mathcal C}}(J\le n)
 \ge\frac{\mathscr I(n)}{4\kappa_*}.
 \quad}
 \tag{FC36}
\]

This is an exact finite-graph inequality, with the original raw source
weights and finite \(\kappa_*\). It survives the usual free exhaustion.
There is no total-variation or regression error subtraction in FC36.

Session 3's new
[pin-driver-onset, PO24--PO29](https://github.com/TheorySwampland/ising-model-cache/blob/f76b3397dc11a6b3e66f22441d6054db5b4dd5e0/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-driver-onset.md)
was read in full, including its hypotheses and proof. For the original
variance-one smooth source, put
\(B_R=-\kappa_4(X_R)\) and \(M_R=\max_i\mu(X_R\sigma_i)\).
PO29 proves, with the actual single-pin denominators retained,

\[
 \mathscr I_R(\lceil W_R\rceil)
 \ge c_f\min\left\{B_R^{5/4},
                    \frac{B_R^{5/2}}{M_R^2}\right\}.
\]

Combined with FC36 and \(\kappa_*\le1\), this is the same-order
positive finite-scale lower bound for the FC stopping probability
within \(\lceil W_R\rceil\) visits. In particular the inherited
\(W_R^3\mathscr I_R(\lceil W_R\rceil)\to\infty\) transfers here.
The original-current total-drop lift in CS inherits PO29 directly
by positive thinning. These consequences preserve the small early
signal even if it is below an absolute whole-time comparison error.

The PO lower bound may vanish with \(R\). A fixed positive response
fraction uniformly in \(R\) at bounded normalized time remains open.
The whole-time uniform covariance levels in CL cannot be conditioned
on this early event without paying their errors relative to its mass.
FC35--FC36 are an additional elementary consequence of the formation
potential; PO's forcing estimate and original-model inputs remain
credited to the concurrent source above.
