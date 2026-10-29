# A logarithmic cell scale with a growing insertion cutoff

Date: 2026-10-28 (America/Los_Angeles). Continuation from main
`ab8d2bbfa87bde96c8da181ec60da16875abf0a5`, after this unit's
`0576d407b26890734014f58d8faff8e5e15fffc7` batch. The complete
ENTRY was reread. This is a forward author derivation, without
an independent proof audit or a solution of the original problem.

## 1. Result and reason for the schedule

BER obtains an exact complete local action for the correlated
insertion gas with core size at most M. Its first physical-window
corollary keeps M fixed and takes the cell size to be a power of
the inverse microscopic spacing. Here the cell size can instead
grow only logarithmically. The insertion cutoff grows as
log(1/a)/log log(1/a), while the influence decay rate is allowed
to decrease explicitly. The resulting interaction remains local
on a vanishing physical range.

The conclusion concerns the actual uncut positive insertion gas
through a uniform finite-window approximation. It does not give
a cutoff-independent interaction norm at a fixed cell size.
No intercomponent factor, complete core partition function, or
strong retained-spin weight is silently discarded.

There are three separate controls:

* the probability and pressure cost of the positive size cutoff;
* the exact local action of the resulting cutoff gas;
* a finite-range retained-action approximation, with a uniform
  error for the whole growing physical window.

The last two use the full BER formulas with their varying
parameters, rather than applying its fixed-parameter asymptotic
corollary outside its scope.

## 2. Conditional object and inherited estimate

Keep all original open-cell interiors tau with their exact
critical marginal nu_int. The ordinary separator pair kernel is
K^tau. The zero-source flags b_z, retained-good chart G(tau),
and buffer radius r>=1 are those of BPC and BER; r is fixed here.
For a finite candidate cell set Lambda and nonnegative fugacities,
the complete uncut partition function is

\[
 Z_\Lambda^\tau
 =\mathcal K^\tau\prod_{z\in\Lambda}
       (1+z_z\mathbf1_{\{z\in G(\tau)\}}b_z)
 =\sum_{\mathcal F\ {\rm compatible}}W_\tau(\mathcal F).
 \tag{BLW1}
\]

The second equality decomposes each selected subset into its
maximal 26-connected insertion components. These are auxiliary
insertion components, not the full bad components of the spin
configuration. For every compatible family,

\[
 W_\tau(\mathcal F)
 =\mathbf1_{\{I(\mathcal F)\subset G(\tau)\}}
       z^{I(\mathcal F)}\mathcal K^\tau(b_{I(\mathcal F)}).
 \tag{BLW2}
\]

Let Z_{Lambda,M} be the same positive sum restricted to cores of
size at most M. The exact candidate insertion ratio is bounded
by t^{|C|}, uniformly in all compatible other insertions, where

\[
 t=Z_*Qe^{2\epsilon},\qquad
 \epsilon=432\beta_c^2\chi n^2\rho^{n-1},\qquad
 \chi=105,\quad\rho=2895/2956,\quad\lambda=-\log\rho>0.
 \tag{BLW3}
\]

This bound was derived in the original ordinary pair kernel,
before normalizing any hard marks. We use BER40--BER42 in their
full quantitative form:

\[
 \begin{split}
 T_M&=\frac{t}{1-676t}(676t)^M,\\
 P_\Lambda^\tau\{\exists C:|C|>M\}&\le|\Lambda|T_M,\\
 0\le\log Z_\Lambda^\tau-\log Z_{\Lambda,M}^\tau
       &\le|\Lambda|T_M.
 \end{split}
 \tag{BLW4}
\]

The family-law TV bound is the probability of the discarded
event, because the cutoff law is the full law conditioned on
its complement. The pressure bound does not require the
right-hand side to be small.

## 3. Parameter choice

Write a for the microscopic lattice spacing and L=log(1/a).
Choose constants c>0 and A>0, and set

\[
 n(a)=2^{\lceil\log_2(cL)\rceil},\qquad
 M(a)=\left\lceil\frac{AL}{\log n(a)}\right\rceil.
 \tag{BLW5}
\]

All claims concern sufficiently small a, so n>=2 and M>=1.
In particular cL<=n<2cL, M=Theta(n/log n), and the cell mesh
a(n+1) tends to zero. For cells meeting a fixed bounded
macroscopic region,

\[
 |\Lambda_a|\le C_\Lambda a^{-3}n^{-3}.
 \tag{BLW6}
\]

Take the balanced original chart with K_n=kappa log n+O(1).
If the accumulated positive log amplitude of same-flag rounds
is at most u_0 log n+O(1), the same BER43--BER44 estimate gives

\[
 t_n\le n^{-b_*+o(1)},\qquad b_*=\kappa/8192-u_0.
 \tag{BLW7}
\]

Fixed positive fugacities are included by a bounded accumulated
amplitude. Rounds are aggregated on the same fixed flags; no
new-scale induction is asserted. Require b_*>3. Choose constants

\[
 3<b<b_*,\qquad Ab>3,\qquad
 0<\xi<(b-3)/2.
 \tag{BLW8}
\]

For all sufficiently large n, t_n<=n^{-b}. In the BER marked
row choose the fixed auxiliary rate alpha=1. In its anchor
coupling and interaction norm choose, respectively,

\[
 s_n=\frac{\xi\log n}{M},\qquad
 \mathfrak b_n=\frac{s_n}{8}.
 \tag{BLW9}
\]

Thus s_n tends to zero and is eventually below 1/2. The symbol
mathfrak b_n is a diameter-decay rate, distinct from the rarity
power b. Keeping that distinction is essential: a fixed positive
anchor decay rate would not pay the growing near-core region.

If BIS chart stability under all accumulated positive factors
is additionally wanted, retain its independent requirement
u_0<kappa/27648. BLW8 alone is sufficient for the insertion
construction below.

## 4. The bounded-core conditions still close

Let B=B_M(t)=sum_{j=1}^M676^{j-1}t^j. Then

\[
 B\le\frac{t}{1-676t}=O(n^{-b}).
 \tag{BLW10}
\]

BER11, with alpha=1 and m=n+1, reads

\[
 S_1=24\beta_c^2\Delta^2\chi n^2M e^{2M+2/m}
          \frac{(\rho e^{1/m})^{m-2}}
               {1-\rho e^{1/m}},\qquad\Delta=6.
 \tag{BLW11}
\]

Its denominator stays bounded away from zero. Since M=o(n),

\[
 S_1=\exp\{-\lambda n+o(n)\},\qquad
 L_1:=\frac{e^{S_1}S_1}{1-S_1/4}
       =\exp\{-\lambda n+o(n)\}.
 \tag{BLW12}
\]

In particular S_1<4 eventually. The actual BER contraction
constant is

\[
 \kappa_{s_n}
 =2B\sum_{j=1}^{2M}(24j^2+2)e^{s_nj}
  +4BL_1\sum_{j>2M}(24j^2+2)e^{-(1-s_n)j}.
 \tag{BLW13}
\]

The first sum is bounded by (4M+1)^3 e^{2s_nM}. The second is
bounded by sum_{j>=1}(24j^2+2)e^{-j/2}, independently of M.
Consequently

\[
 \kappa_{s_n}
 \le C n^{-b+2\xi}M^3
       +O(n^{-b}L_1)
 =O\left(\frac{n^{3+2\xi-b}}{(\log n)^3}\right)+o(1)
 \longrightarrow0.
 \tag{BLW14}
\]

This is why the sufficient rarity power is larger than three.
It pays the volume of the growing near-anchor region as well
as its spatial weight. This is a sufficient budget from the
present comparison, not a proposed sharp threshold.

BER's reference-cluster condition also holds for any fixed h>0:
e^{h+1}Z_*Qe^{eta_r} tends to zero. The local free-core activities
have not changed, and restricting their sizes only removes
polymers from that convergent reference expansion.

## 5. An exact interaction with a varying decay rate

The exact pressure remainder of the cutoff gas is the BER
telescoping action

\[
 \log Z_{\Lambda,M}^\tau-\log\Xi_{\Lambda,M}^\tau
       =\sum_{x\in\Lambda}\sum_{k\ge0}\Psi_{x,k}^\tau,
 \qquad
 \operatorname{supp}\Psi_{x,k}
       \subset N_{R_k}^\infty(x),\quad R_k=2k+M+r+2.
 \tag{BLW15}
\]

Its exact per-anchor amplitude and localization error are

\[
 \begin{split}
 d_*&=\frac{(1+B)(2\epsilon+\eta_r)MB}{1-\kappa_0},\\
 A_s&=\frac{(1+B)B\kappa_s}{1-\kappa_s},\\
 E_k&=2A_s e^{-s(k+1)}
        +2M(2k+1)^3\eta_{r+1}\rho^{mk}.
 \end{split}
 \tag{BLW16}
\]

Here eta_j=432 beta_c^2 chi n^2 rho^{mj-2}, and s=s_n.
In particular eta_r<=epsilon and lambda m>=s eventually.
There is no fixed-parameter substitution in these formulas.

For clarity, the complete BER norm specializes to

\[
 \begin{split}
 \mathfrak N_{\mathfrak b_n}
 &\le (2R_0+1)^3e^{2\mathfrak b_nR_0}d_*\\
 &\quad+\sum_{k\ge1}(2R_k+1)^3e^{2\mathfrak b_nR_k}
               \min\{2d_*,E_k+E_{k-1}\}.
 \end{split}
 \tag{BLW17}
\]

This is uniform over the retained record, finite window, and
specified nonnegative fugacity box. It sums all many-body terms
of the exact real remainder, weighted by support diameter.

An elementary estimate makes its varying-parameter behavior
explicit. For 0<s<=1/2 and 4 mathfrak b=s/2,
min(u,v)<=u^{1/3}v^{2/3}, together with
eta_{r+1}rho^{mk}<=eta_{r+1}e^{-sk}, gives

\[
 \boxed{
 \mathfrak N_{s/8}
 \le C_r(M+1)^3e^{s(M+r+2)/4}
 \left[d_*+s^{-6}d_*^{1/3}
                 (A_s+M\eta_{r+1})^{2/3}\right].
 }
 \tag{BLW18}
\]

The constant depends on the fixed r and numerical lattice
constants, not on a, M, s, the record, or the window. Indeed,
(2R_k+1)^3<=C_r(M+1)^3(k+1)^3; after interpolation the sum is
bounded by a constant times sum_{k>=1}(k+1)^5 e^{-sk/6},
which is at most C s^{-6}. The factors from k-1 are uniformly
bounded for s<=1/2. The k=0 term is treated separately.

Under BLW5--BLW14, M and 1/s grow at most polynomially in n,
e^{s(M+r+2)/4}=n^{xi/4+o(1)}, and
d_*<=exp(-lambda n+O(log n)). Also A_s+M eta_{r+1} is at most
polynomial in n. Therefore

\[
 \boxed{
 \mathfrak N_{\mathfrak b_n}
       \le\exp\{-\lambda n/3+o(n)\}
       \le a^{c\lambda/3-o(1)}.
 }
 \tag{BLW19}
\]

The zero-fugacity case is immediate with d_*=0. The interaction
decay rate decreases, but the interaction norm itself tends to
zero. If c>9/lambda, even the conservative whole-window bound
|Lambda| mathfrak N_{mathfrak b_n} tends to zero. Using only
the exact anchor amplitudes gives the stronger separate bound
|log Z_{Lambda,M}-log Xi_{Lambda,M}|<=|Lambda|d_*, which needs
only c>3/lambda to vanish in the same windows. Neither estimate
removes the original strong action in nu_int.

## 6. The uncut window error

Taking logarithms in BLW4 and using t<=n^{-b},

\[
 \begin{split}
 \log(|\Lambda_a|T_M)
 &\le 3L+O(\log n)
             +M(\log676-b\log n)\\
 &\le (3-Ab)L+o(L).
 \end{split}
 \tag{BLW20}
\]

Thus both the full-window family TV error and the uniform
log-partition error satisfy

\[
 |\Lambda_a|T_M\le a^{Ab-3-o(1)}\longrightarrow0.
 \tag{BLW21}
\]

This bound survives an arbitrary common integrable nonnegative
retained weight H(tau). To see the TV assertion, form the exact
joint retained/family law proportional to
H(tau) nu_int(d tau) W_tau(F). Condition it on having no core
larger than M. This is precisely the corresponding normalized
cutoff joint law. The conditional discarded probability at
every tau is bounded by BLW21, hence so is its average under
the actual full retained marginal. Any common exact output
kernel preserves the TV bound. In particular one may attach
the original raw-spin law conditioned on the chosen positive
insertion events; summing all uncut insertions gives BLW1.

The same argument is not permission to add an arbitrary hidden
source and continue to use t unchanged. Such a source needs
its own conditional rare-event or source-envelope budget.

## 7. A finite-range action for the entire window

The exact action BLW15 has an infinite convergent local series.
There is also a finite-range approximation with an explicit
whole-window error. Choose constants D>3, D'>3 and fixed h>0,
and define

\[
 k_a=\left\lceil\frac{DL}{s_n}\right\rceil,\qquad
 P_a=\left\lceil\frac{D'L}{h}\right\rceil.
 \tag{BLW22}
\]

Keep reference clusters of total mass at most P_a, still with
every individual polymer size at most M. At each anchor keep
the clipped local BER approximation c_{x,k_a}; its telescope
is exactly sum_{k=0}^{k_a}Psi_{x,k}. Put

\[
 \mathcal A_a^\tau
 =\sum_{\substack{\mathcal X\ {\rm reference\ cluster}\\
             |C|\le M\ (C\in\mathcal X),\ M(\mathcal X)\le P_a}}
       \Phi_{\mathcal X}^\tau
       +\sum_{x\in\Lambda_a}c_{x,k_a}^\tau.
 \tag{BLW23}
\]

The complete finite core weights are used in both terms. The
cluster cutoff truncates a convergent logarithm; the earlier
size cutoff truncates a positive family law. These are distinct
operations with distinct errors.

Let u_n=e^{h+1}Z_*Qe^{eta_r}. For sufficiently small a it is
below 1/730. BCP28 and BER29--BER32 give the uniform estimate

\[
 \begin{split}
 \sup_\tau|\log Z_{\Lambda_a}^\tau-\mathcal A_a^\tau|
 &\le\mathcal E_a,\\
 \mathcal E_a
 &:=|\Lambda_a|\left[
       T_M+E_{k_a}
       +\frac{2u_n}{1-676u_n}e^{-hP_a}\right]
       \longrightarrow0.
 \end{split}
 \tag{BLW24}
\]

For the second term, e^{-s_n k_a}<=a^D, A_s is polynomially
bounded, and |Lambda_a|=a^{-3} times a logarithmic factor.
The factor M(2k_a+1)^3 eta_{r+1}rho^{m k_a} is smaller still.
The third term is at most a^{D'-3} times a logarithmic factor.
The first tends to zero by Ab>3. These conclusions do not
require c>9/lambda; that optional stronger choice pays the
whole norm of the exact remainder in Section 5 as well.

A reference cluster's support diameter is at most
P_a+2(r+1). A retained support in the second term has radius
2k_a+M+r+2. Since n=Theta(L),

\[
 k_a=O\left(\frac{L^2}{(\log L)^2}\right),\qquad
 a(n+1)\max\{P_a+2r+2,\,4k_a+2M+2r+4\}
 =O\left(\frac{aL^3}{(\log L)^2}\right)\longrightarrow0.
 \tag{BLW25}
\]

Thus the true uncut pressure in a growing physical window is
uniformly approximated by a complete finite-range retained
action whose physical range vanishes. This conclusion retains
the positive error and the varying cell size explicitly.

For any common H>=0 with a finite nonzero normalizer, compare
the true retained measure proportional to H Z_Lambda nu_int
with the measure proportional to H exp(A_a) nu_int. If h_a is
their unnormalized log-weight difference, |h_a|<=E_a, and

\[
 D(\nu_{\rm true}\Vert\nu_{\rm loc})+
 D(\nu_{\rm loc}\Vert\nu_{\rm true})
 =\nu_{\rm true}(h_a)-\nu_{\rm loc}(h_a)
 \le2\mathcal E_a.
 \tag{BLW26}
\]

Their TV distance tends to zero by Pinsker, as does the distance
after any common reconstruction kernel. The strong marginal
nu_int and every chosen common retained factor H remain exact.
No independent-site reference for this law has been introduced.

## 8. Scope of the advance

The preceding polynomial-cell corollary is not needed to pay
the full-window insertion cutoff. A logarithmic cell size, a
slowly growing cutoff, and a decreasing but explicitly paid
spatial rate suffice. An example of admissible constants is
b_*>8, b=8, xi=1, A=1/2; then Ab-3=1. Taking c>9/lambda also
pays the whole-window norm of the exact remainder. All
constants are conservative sufficient conditions.

At each a the same original zero-source flags and common
retained chart are used throughout the calculation. There is
no claim of a local action uniform as M tends to infinity at
fixed n, no assertion of exact-gas complex analyticity, and no
contraction for a new critical coarse-graining step. The
non-Gaussian full-mesh conformal-limit proposition remains open.

## Source and derivation record

* [balaban-exact-remainder.md](balaban-exact-remainder.md),
  BER6--BER18: exact insertion ratios and the finite compatible
  coupling; BER22--BER36: local pressure increments and their
  explicit complete norm; BER40--BER48: the positive cutoff,
  cumulative-amplitude budget, and earlier polynomial schedule.
* [balaban-conditional-polymers.md](balaban-conditional-polymers.md),
  BCP20--BCP28: complete local reference expansion and its
  cluster-mass tail, including the uniform termwise majorant.
* [balaban-insertion-stability.md](balaban-insertion-stability.md),
  BIS20--BIS22: the optional stronger chart-stability condition
  for repeated positive rounds on unchanged flags.

The varying-parameter contraction, norm estimate BLW18,
logarithmic schedule, and finite-range whole-window comparison
are derived here. No new external theorem is imported.
