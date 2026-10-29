# Controlled trajectories of local-reference resampling

Date: 2026-10-28 (America/Los_Angeles). Forward derivation from main
63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d; this unit is unchanged
after 1ea8efde0e28fa41e1b2ce3ea51363e964b1cf6c. The complete
ENTRY and root guide were read. This is an author derivation, not an
independent audit of the inherited stopping construction.

## 1. Result and the change of comparison

BSM compares one true conditional update with the local strong
reference while keeping the actual exterior marginal. Repeating that
estimate directly under the law after an approximate update would
require information that BSM does not supply.

The useful comparison is instead between **complete trajectories**.
The reference trajectory uses the exact conditional heat bath, so
every prescribed update preserves the true record law. Relative
entropy in the forward direction samples the transition error under
this exact trajectory. Its costs therefore add without any assertion
that the approximate intermediate laws satisfy the original rarity
estimate.

The resulting theorem controls arbitrary finite update sequences and
their complete history. A second, explicitly stronger exponential
moment condition also controls reverse trajectory entropy. It can
be paid for a polynomial number of updates on a logarithmic physical
cell scale. Summable schedules give countable path laws, and common
exact decoding/re-encoding bridges allow the same bookkeeping between
prescribed record scales.

The initialization is still the true strong record law. This does not
construct that law from independent input, prove that one fixed
reference dynamics reaches equilibrium, or close a critical RG map.

## 2. The exact update and the local replacement

Fix the BSC timed record, its true zero-source law \(\nu\), and the
finite-component full-measure support. The common cell size and cover
parameters remain fixed throughout each trajectory unless an explicit
bridge is inserted. Retain the BSM constants
\[
 \begin{gathered}
 m=n+1,\quad w_n=m^3-(m-1)^3,\quad s=r+1,\quad
 v=(2s+1)^3,\quad a_s=(2s+5)^3,\quad c_0=124^2,\\
 \zeta=e^{-\vartheta},\qquad \vartheta>\log c_0,\qquad
 b_R=w_n\,2\Delta^2\beta_c^2\chi\rho^{R-1},
 \quad \Delta=6,\ \chi=105,\ \rho=2895/2956.
 \end{gathered}
 \tag{BRP1}
\]

For a finite coarse record window \(W\), write \(x=\mathcal R_W\)
and \(y=\mathcal R_{W^c}\), keeping the public phase in \(y\).
Let \(K_y(dx)\) be the exact conditional law. BSM35--BSM36 give
the complete residual meeting \(W\) and the local reference kernel:
\[
 \begin{split}
 \mathscr E_{W,R}(x,y)
   &=\sum_{D:D^+\cap W\ne\varnothing}\mathcal E_{D,R}(x,y),\\
 P_W((x,y),dx'dy')&=K_y(dx')\delta_y(dy'),\\
 Q_{W,R}((x,y),dx'dy')
   &=\mathcal L_{R,W}(dx'\mid y)\delta_y(dy'),\\
 \mathcal L_{R,W}(dx'\mid y)
   &=\frac{e^{-\mathscr E_{W,R}(x',y)}K_y(dx')}
           {K_y(e^{-\mathscr E_{W,R}(\cdot,y)})}.
 \end{split}
 \tag{BRP2}
\]

The kernel \(Q_{W,R}\) can be calculated directly from the finite
local action \(E_R\) and the original transcript constraints. The
residual formula identifies it; evaluating the complete exceptional
domains is not needed to implement that finite partition calculation.
The locality statement concerns its interaction and exterior collar;
if \(W\) itself is large, the conditional partition problem can still
be large and strongly interacting.

Every supported finite filling has positive probability for both
kernels. On almost every exterior all admissible fillings still have
finite certificate components. Define the kernels arbitrarily on the
remaining null exterior set. Since \(\nu P_W=\nu\) and
\(Q_{W,R}(\mathcal R,\cdot)\) has the same support as
\(P_W(\mathcal R,\cdot)\), a law absolutely continuous with respect to
\(\nu\) remains so after a \(Q_{W,R}\) update. Thus every finite
approximate trajectory from \(\nu\) stays in the domain on which these
kernels and the exact BSC decoder are defined. This is a support
argument, not preservation of quantitative rarity.

Let
\[
 \begin{split}
 T_{W,R}&=\sum_{D:D^+\cap W\ne\varnothing}|\mathcal E_{D,R}|,\\
 M_{W,R}&=b_Ra_s|W|G_v(\zeta),\\
 L_{W,R}(t)&=a_s|W|
       [F_v(\zeta e^{tb_R})-F_v(\zeta)],\\
 F_v(z)&=\frac{z(c_0z)^{v-1}}{1-c_0z},\qquad G_v(z)=zF_v'(z).
 \end{split}
 \tag{BRP3}
\]
BSM17--BSM20 give \(\nu T_{W,R}\le M_{W,R}\) and
\(\log\nu(e^{tT_{W,R}})\le L_{W,R}(t)\), provided
\(tb_R<\vartheta-\log c_0\). These estimates refer to the actual
unconditioned record law; no uniform bound on an exterior fiber is
assumed.

## 3. A sharper forward cost for one transition

The exact transition entropy does not depend on the old filling:
\[
 \begin{split}
 d_{W,R}(y)
  &:=D(K_y\Vert\mathcal L_{R,W}(\cdot\mid y))\\
  &=K_y(\mathscr E_{W,R})
         +\log K_y(e^{-\mathscr E_{W,R}}),\\
 \overline d_{W,R}
  &:=\nu(d_{W,R})
       \le M_{W,R}+L_{W,R}(1)=:c_{W,R}.
 \end{split}
 \tag{BRP4}
\]

For the last step, bound the conditional mean by \(K_yT_{W,R}\),
the conditional log moment by \(\log K_y e^{T_{W,R}}\), and average
over the actual exterior marginal. Concavity of the logarithm gives
\(\nu_{\rm out}\log K_y e^{T_{W,R}}
\le\log\nu e^{T_{W,R}}\). Only the moment at \(t=1\) is needed.
This is smaller than using the whole symmetric bound for a forward
trajectory calculation.

More generally a conditional replacement proportional to
\(e^{V_W}K_y\), with \(|V_W|\le\lambda T_{W,R}\), has cost
\[
 \nu D(K_y\Vert K_y^{V_W})
 \le \lambda M_{W,R}+L_{W,R}(\lambda).
 \tag{BRP5}
\]
The entropy statement holds for any such complete real \(V_W\).
Its kernel is a finite-range reference calculation specifically when
the chosen perturbation has the corresponding local-action
interpretation. The main application remains \(V_W=-\mathscr E_{W,R}\)
and \(\lambda=1\).

## 4. Finite trajectory theorem

Fix finite windows \(W_1,\ldots,W_N\) and patch radii \(R_1,\ldots,R_N\)
in advance. They may overlap, revisit the same window, and have
arbitrary shapes. Define the exact and approximate path laws, with
the same initial record, by
\[
 \begin{split}
 {\bf P}_N(d\mathcal R_0\cdots d\mathcal R_N)
   &=\nu(d\mathcal R_0)\prod_{i=1}^N
                  P_{W_i}(\mathcal R_{i-1},d\mathcal R_i),\\
 {\bf Q}_N(d\mathcal R_0\cdots d\mathcal R_N)
   &=\nu(d\mathcal R_0)\prod_{i=1}^N
                  Q_{W_i,R_i}(\mathcal R_{i-1},d\mathcal R_i).
 \end{split}
 \tag{BRP6}
\]

Every exact time marginal is \(\nu\), by induction from
\(\nu P_{W_i}=\nu\). The finite relative-entropy chain rule therefore
gives the exact identity and bound
\[
 \boxed{
 D({\bf P}_N\Vert{\bf Q}_N)
   =\sum_{i=1}^N\overline d_{W_i,R_i}
   \le S_N:=\sum_{i=1}^N
         [M_{W_i,R_i}+L_{W_i,R_i}(1)].
 }
 \tag{BRP7}
\]

For a direct verification, on each common supported transition the
likelihood ratio is the ratio of the two finite conditional
probabilities in (BRP2). The logarithm of the path likelihood ratio
is their sum. Conditioning each term on the previous record gives
its transition entropy; taking expectation under the exact path
then gives \(\overline d_{W_i,R_i}\). The same finite calculation,
or the usual truncated variational definition of entropy, applies
when the record space is the infinite countable product.

Writing \(\eta_N=\nu Q_{W_1,R_1}\cdots Q_{W_N,R_N}\), data processing
and Pinsker imply
\[
 D(\nu\Vert\eta_N)\le S_N,\qquad
 \|{\bf P}_N-{\bf Q}_N\|_{\rm TV}\le\sqrt{S_N/2},\qquad
 \|\nu-\eta_N\|_{\rm TV}\le\sqrt{S_N/2}.
 \tag{BRP8}
\]
The bounds may be capped by one. A complete bounded history
observable \(F\) has expectation error at most
\(2\|F\|_\infty\sqrt{S_N/2}\).

No error is multiplied by an unproved mixing time or a contraction
constant of the strong record law. The accumulation is additive
in transition entropy, followed by one final square root for TV.
The argument does not reapply actual-law rarity to \(\eta_i\).

## 5. Reverse trajectory entropy with its additional moment cost

A one-step symmetric estimate at \(\nu\) does not automatically
give reverse path entropy: the reverse chain rule would average
transition costs under the approximate intermediate law. There is,
however, a direct paid alternative.

Allow the \(i\)-th conditional replacement to have
\(|V_i|\le\lambda_iT_i\), and abbreviate its BSM functions by
\(L_i,M_i,b_i\). Let
\(\ell_i=\log(dQ_i/dP_i)\) on a supported transition. For every
\(p\ge1\) satisfying the indicated moment condition,
\[
 \boxed{
 {\mathbb E}_{{\bf P}_N}e^{p|\ell_i|}
       \le e^{L_i(2p\lambda_i)}.
 }
 \tag{BRP9}
\]

Indeed the conditional log normalizer \(Z_y=K_y e^{V_i}\) obeys
\[
 |\log Z_y|\le\log K_y e^{\lambda_iT_i}.
 \tag{BRP10}
\]
Its lower bound follows from Jensen,
\(\log Z_y\ge-\lambda_iK_yT_i\), and
\(\log K_y e^{\lambda_iT_i}\ge\lambda_iK_yT_i\).
Thus, under the exact transition conditional on \(y\),
\[
 K_y e^{p|\ell_i|}
 \le (K_y e^{p\lambda_iT_i})(K_y e^{\lambda_iT_i})^p
 \le (K_y e^{p\lambda_iT_i})^2
 \le K_y e^{2p\lambda_iT_i}.
\]
The middle inequality is Jensen for \(p\ge1\), and the last is
Cauchy--Schwarz. Averaging uses the exact time marginal \(\nu\).

Put \(\mathscr L_N=\sum_i\ell_i
=\log(d{\bf Q}_N/d{\bf P}_N)\). Hölder, without any independence
between times, now gives for \(q>1\)
\[
 \log{\mathbb E}_{{\bf P}_N}e^{q|\mathscr L_N|}
 \le H_N(q):=\frac1N\sum_{i=1}^N L_i(2qN\lambda_i),
 \quad
 2qN\lambda_i b_i<\vartheta-\log c_0\quad(1\le i\le N).
 \tag{BRP11}
\]
The normalized likelihood satisfies
\({\mathbb E}_{{\bf P}_N}e^{\mathscr L_N}=1\).
For \(g(t)=\log{\mathbb E}_{{\bf P}_N}e^{t\mathscr L_N}\),
convexity between \(1\) and \(q\) consequently yields
\[
 \boxed{
 D({\bf Q}_N\Vert{\bf P}_N)=g'(1)
       \le\frac{H_N(q)}{q-1}.
 }
 \tag{BRP12}
\]
The moment beyond one justifies this derivative and its integrability.
This explicitly pays the time-dependent moment order missing from a
formal iteration of the old symmetric estimate.

For the local-reference update itself, \(\lambda_i=1\). Choosing
\(q=2\), using \(L_i(t)\le tb_i a_s|W_i|G_v(\zeta e^{tb_i})\),
and combining forward and reverse bounds gives the convenient
complete-path estimate
\[
 \boxed{
 D_{\rm sym}({\bf P}_N,{\bf Q}_N)
 \le6a_s\sum_{i=1}^N b_i|W_i|G_v(\zeta e^{4Nb_i}),
 \qquad 4N\max_i b_i<\vartheta-\log c_0.
 }
 \tag{BRP13}
\]
It is intentionally stronger in assumptions than (BRP7).
Its TV consequence is one half the square root of the displayed
symmetric-entropy budget.

## 6. Exogenous and exterior-dependent update choice

An exogenous random schedule is permitted. Sample an entire schedule
\(\mathsf S\) independently of the initial record and transition
randomness, and use the same schedule law in both experiments.
Conditional on \(\mathsf S\), each exact update still preserves
\(\nu\). Including \(\mathsf S\) in the output gives
\[
 D({\bf P}_{N,\mathsf S}\Vert{\bf Q}_{N,\mathsf S})
 \le{\mathbb E}_{\mathsf S}\sum_{i=1}^N c_{W_i(\mathsf S),R_i(\mathsf S)}.
 \tag{BRP14}
\]
Conditional reverse bounds can likewise be averaged whenever their
own moment conditions hold. The schedule may have correlations
between its times; independence from the evolving record is the
relevant assumption.

There is also a concrete state-dependent class. At time \(i\), use
nonnegative rates \(\alpha_{i,W}(\mathcal R)\) satisfying
\[
 \alpha_{i,W}\ \hbox{is measurable outside }W,\qquad
 \sum_W\alpha_{i,W}(\mathcal R)\le1,\qquad
 0\le\alpha_{i,W}\le\overline\alpha_{i,W}.
 \tag{BRP15}
\]
The remaining probability is a lazy step. Rates are specified
functions of the current record and time; arbitrary extra dependence
on the observed past is not included. The window family may be
finite, or countable with finite displayed cost.

Use the exact conditional at a selected window in the reference
chain, and the local reference conditional at that same selected
window in the approximate chain. The exact chain is stationary.
For each window, its exterior-measurable rate is unchanged by the
update, and the detailed-balance identity is
\[
 \nu(d\mathcal R)\alpha_{i,W}(\mathcal R)
             P_W(\mathcal R,d\mathcal R')
 =
 \nu(d\mathcal R')\alpha_{i,W}(\mathcal R')
             P_W(\mathcal R',d\mathcal R).
 \tag{BRP16}
\]
It follows by disintegrating into the common exterior and two
independent fillings from \(K_y\). The lazy part is itself reversible,
so the sum preserves \(\nu\).

Keep the chosen window or lazy label in the trajectory. Its identical
selection probability cancels from the transition likelihood ratio.
The forward chain-rule cost at time \(i\) is therefore
\[
 \sum_W\nu[\alpha_{i,W}d_{W,R_{i,W}}]
 \le\sum_W\overline\alpha_{i,W}
             [M_{W,R_{i,W}}+L_{W,R_{i,W}}(1)].
 \tag{BRP17}
\]
Summing these bounds gives the analogue of (BRP7). Forgetting the
labels only decreases entropy. No reverse-path bound is inferred
here merely from stationarity; the higher-moment calculation would
have to be paid for this selected mixture as well.

An arbitrary choice of the next window based on the current record
or past observations need not preserve \(\nu\). For such a rule the
general path chain rule remains true, but the costs are averaged
under its actual reference time marginals, which have not been
identified by the present rarity input. Equation (BRP15) is an
explicit permitted adaptive class, not a license for every scheduler.

## 7. Countably many updates

For a prescribed countable schedule of finite windows, the exact and
approximate finite path distributions are consistent and define
countable path laws. If
\[
 S_\infty:=\sum_{i\ge1}c_{W_i,R_i}<\infty,
 \tag{BRP18}
\]
then
\[
 D({\bf P}_\infty\Vert{\bf Q}_\infty)\le S_\infty,\qquad
 \|{\bf P}_\infty-{\bf Q}_\infty\|_{\rm TV}\le\sqrt{S_\infty/2}.
 \tag{BRP19}
\]
One finite-measure proof is to consider the prefix likelihood
martingale \(d{\bf P}_N/d{\bf Q}_N\) under \({\bf Q}_\infty\).
The uniformly bounded entropy gives uniform integrability, since
\(z\log z\) grows faster than \(z\). Its limit has mean one and
reproduces every prefix of \({\bf P}_\infty\). Lower semicontinuity
of the entropy integral gives the bound. In particular no inference
from finite-dimensional absolute continuity alone is being made.

A reverse statement is also available with its own budget. Choose
weights \(\omega_i>0\), \(\sum_i\omega_i=1\), and \(q>1\). If
\[
 H_\infty(q):=
 \sum_{i\ge1}\omega_i L_i(2q\lambda_i/\omega_i)<\infty,\qquad
 2q\lambda_i b_i/\omega_i<\vartheta-\log c_0,
 \tag{BRP20}
\]
generalized Hölder bounds every prefix \(q\)-moment of
\(d{\bf Q}_N/d{\bf P}_N\) by \(\exp H_\infty(q)\). For a finite
prefix the unused Hölder weight multiplies the constant function
one. This bounded \(q\)-moment makes that likelihood martingale
uniformly integrable, so the full reverse likelihood exists. The
same convexity argument gives
\[
 D({\bf Q}_\infty\Vert{\bf P}_\infty)
       \le H_\infty(q)/(q-1).
 \tag{BRP21}
\]

Both criteria can be paid by explicit finite radii. Write
\(g=\vartheta-\log c_0>0\),
\(t_*=\zeta e^{g/2}<1/c_0\),
\(C_*=a_sG_v(t_*)\), and
\(B_n=w_n2\Delta^2\beta_c^2\chi\).
Given any summable positive sequence \(\varepsilon_i\), choose
\[
 \begin{split}
 \eta_i&=\min\left\{\frac{g\omega_i}{4q},
             \frac{\varepsilon_i}{2C_*\max\{1,|W_i|\}}\right\},\\
 R_i&=1+\left\lceil
             \frac{[\log(B_n/\eta_i)]_+}{|\log\rho|}
                         \right\rceil .
 \end{split}
 \tag{BRP22}
\]
For local-reference updates \(\lambda_i=1\), this ensures
\(b_i\le\eta_i\), \(2qb_i/\omega_i\le g/2\), and
\[
 S_\infty\le\sum_i\varepsilon_i,\qquad
 H_\infty(q)\le q\sum_i\varepsilon_i.
 \tag{BRP23}
\]
Indeed the forward cost is at most \(2C_*b_i|W_i|\), while
\(\omega_iL_i(2q/\omega_i)\le2qC_*b_i|W_i|\).
The case \(W_i=\varnothing\) can instead be omitted.

With geometrically decreasing \(\omega_i,\varepsilon_i\) and bounded
window sizes, the required radius grows at most linearly in the
update index at fixed mesh. These are increasingly accurate local
references, not an infinite-time theorem for one fixed \(E_R\).
The construction defines the entire path; it need not have a
record limit as the time index tends to infinity.

## 8. Complete observation and exact bridge

Any common normalized channel \(\mathcal C\) of the whole record
trajectory may be appended. Retaining both the trajectory and its
channel output leaves relative entropy unchanged, and forgetting
the trajectory decreases it:
\[
 D({\bf P}\mathcal C\Vert{\bf Q}\mathcal C)
       \le D({\bf P}\Vert{\bf Q}).
 \tag{BRP24}
\]
For example, apply the exact BSC decoder at every time, with the
same chosen dependence of its randomization on the record history
in the two experiments. Conditional on the whole record path this
is one common channel. It compares complete original-spin outputs
and complete bounded response records, not only a finite Taylor
jet. Independently decoding at each time gives exact original-spin
marginal \(\mu\) at each reference time, but does not identify this
constructed history with an independently prescribed physical spin
dynamics.

A common channel used only for observation does not feed its output
back into the update scheduler. If feedback is desired, stationarity
or the correct reference time marginals must be proved for that
enlarged process. Nor does (BRP24) permit replacing an actual
source-dependent decoder by an unsourced one.

There is a related exact interscale bridge. Let \(\nu^{(j)}\) be
the true BSC record law at a prescribed admissible scale, with its
exact decoder \(\mathcal K^{(j)}\). Decode original spins, then form
the next record from those spins and a fresh independent public
phase. The resulting channel is
\[
 \mathcal C_{j\to j+1}
 =\mathcal K^{(j)}\circ\mathcal T^{(j+1)},\qquad
 \nu^{(j)}\mathcal C_{j\to j+1}=\nu^{(j+1)}.
 \tag{BRP25}
\]
The equality is the exact BSC disintegration, followed by the
definition of the next true record. It does not require the two
record maps to be nested.

Insert the same bridge in the exact and approximate trajectories.
It has zero conditional transition entropy because the two kernels
are identical. At the next reference scale the exact marginal is
again the correct true record law. Hence the extended path obeys
\[
 D({\bf P}_{\rm bridge}\Vert{\bf Q}_{\rm bridge})
       \le\sum_{\text{local replacement }i}c_i.
 \tag{BRP26}
\]
The same statement follows abstractly whenever the common exact
transitions map known reference marginals to the next ones and
the replacement cost is established under those actual marginals.
Absolute continuity propagates through a common bridge, so the
next conditional kernels are still defined almost surely under
the approximate law.

This is a transport statement with the full exact decoder retained
inside the bridge. It does not prove that the local strong action
alone closes under a new scale, that the bridge is a finite-range
map of a compressed record, or that critical error contracts.
Those are separate construction tasks.

## 9. A polynomial number of updates on a physical mesh

Fix a cover radius \(r\), \(c>0\), a nonnegative time exponent \(p\),
and \(\epsilon>0\). Let \(a\downarrow0\) through all sufficiently
small real lattice spacings, and take
\[
 n(a)=2^{\lceil\log_2(c\log(1/a))\rceil},\qquad
 K_n=\kappa\log n+O(1),\qquad
 N_a\le C_Na^{-p}.
 \tag{BRP27}
\]
All updates at this mesh use its same true record law. Suppose the
windows obey the total-work bound
\[
 \mathcal V_a:=\sum_{i=1}^{N_a}|W_{a,i}|
       \le C_Va^{-3-p}n^{-3}.
 \tag{BRP28}
\]
For example, this holds if every updated window lies in a coarse
cover of one fixed bounded physical box. It is conservative if the
updates touch only a few coarse sites at each step.

Use the one fixed patch radius for all these updates,
\[
 R_a=1+\left\lceil
   \frac{2\log n+(3+p+\epsilon)\log(1/a)}
        {|\log\rho|}\right\rceil,\qquad
 b_{R_a}=O(a^{3+p+\epsilon}).
 \tag{BRP29}
\]
At fixed \(r\), BSA's explicit domain exponent grows as
\(\vartheta_n=\kappa\log n/(8192v)+O(1)\).
Also \(N_ab_{R_a}=O(a^{3+\epsilon})\).
Thus the higher moment gap in (BRP13), as well as the simpler
forward gap, holds eventually. The argument
\(\zeta_n e^{4N_ab_{R_a}}\) lies in one fixed compact interval
below \(1/c_0\); consequently the required \(G_v\) is uniformly
bounded. Equations (BRP13) and (BRP28) give
\[
 \boxed{
 D_{\rm sym}({\bf P}_{N_a},{\bf Q}_{N_a})
       =O(a^\epsilon n^{-3}),\qquad
 \|{\bf P}_{N_a}-{\bf Q}_{N_a}\|_{\rm TV}
       =O(a^{\epsilon/2}n^{-3/2}).
 }
 \tag{BRP30}
\]
This is a bound for the entire polynomial-length record trajectory,
not a union bound over its time marginals. It remains valid after
any common complete observation channel.

The added pressure interaction has coarse range
\[
 \ell_{R_a}=\left\lceil\frac{R_a+1}{n+1}\right\rceil+2=O(1),
 \qquad aR_a=O(a\log(1/a))\longrightarrow0.
 \tag{BRP31}
\]
The protocol constraint range is fixed with \(r\). Thus the
interaction and collar remain physically short while the number
of updates grows. This does not bound the computational cost of
normalizing the possibly strong finite-window partition functions.
For bounded coarse update windows, the updated physical regions
themselves also shrink; for macroscopic update windows, only
the interaction/collar locality is asserted.

Finally let \(\mathfrak S\) be any common measurable rule extracting
a history, a terminal observable, or a stopped path from these
already defined trajectories. Then
\[
 \|({\bf P}_{N_a})_{\mathfrak S}
       -({\bf Q}_{N_a})_{\mathfrak S}\|_{\rm TV}
       \le O(a^{\epsilon/2}n^{-3/2}).
 \tag{BRP32}
\]
The rule can inspect the realized path, so bounded stopping-time
observations are included. Its exact stopped endpoint need not
have law \(\nu\); stopping can bias a stationary trajectory.
This postprocessing result is distinct from adaptively changing
the update windows during the construction.

## 10. Remaining scope

The previous one-step estimate now controls finite and appropriately
summable countable sequences, including their full joint outputs.
The comparison does not need a new rarity theorem at every
approximate intermediate marginal. Reverse trajectory entropy
has been supplied only after paying its additional moment order.
The physical schedule pays that order for any fixed polynomial
number of prescribed updates.

The true initial marginal and any exact interscale decoder are
still present. For a fixed approximation radius and an unbounded
number of updates the displayed accumulated budget need not stay
small. No mixing-time theorem for the strong reference, no
infinite reference-state uniqueness, no compressed critical RG
closure, and no non-Gaussian conformal scaling limit are claimed.

## Derivation source

* [balaban-stopping-moment.md](balaban-stopping-moment.md),
  BSM14--BSM22: exact strong-reference/residual decomposition and
  its actual-law exponential moment; BSM35--BSM41: the finite
  local conditional replacement with actual exterior preserved;
  BSM34: the preceding single-window physical schedule.
* [balaban-stationary-cover.md](balaban-stationary-cover.md),
  BSC20--BSC24: finite-component conditional kernels and the one
  exact global original-spin decoder.
* [balaban-stopping-action.md](balaban-stopping-action.md),
  BSA4: the fixed-radius domain exponent used in the physical
  schedule, and BSA14: the finite-modification support statement.

The trajectory entropy identity, the conditional-normalizer moment
bound, its higher-order reverse estimate, exterior-dependent
scheduling criterion, countable path budget, and exact-bridge
composition are derived here from finite conditional probabilities.
No correlation theorem for an approximately tilted record law is
imported.
