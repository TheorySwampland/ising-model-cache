# Radial fragmentation of an original native path across the deletion history

Date: 2026-10-31 (Asia/Shanghai; 2026-10-30 UTC). Continuation from
`main@7e25f32cca0c7ca3ae544f35f52f77f0015fc45a`.
Before publication, the recovered eleventh batch was read at
`main@db9dcafcd6ce3cf0d8706d7be27ffbb01abd5879`; its prior results
are distinguished below.
The root guide and the unit `ENTRY.md` were read in full.
This is an author derivation. It is not an independent certification
or a claim of bibliographic priority.

## 1. Outcome and the kind of geometric selection controlled

The [terminal response note][TN] left the middle residual-variance
window uncontrolled for a geometry-based choice making an unweighted
native contact. The recovered [eleventh-batch geometry note][NI]
already proves the whole-history source-mass bound
\(E\sum_jM_j^2=O_f(\eta_R)\), weighted native-overlap bounds that
allow retrospective selection, and dispersion of the two native
source marks into different components with probability tending to
one. Those are prior results, not new claims of this manuscript.

The present increment concerns an unweighted, radially separated
trace of the original path. The same-batch [first-contact comparison][HM]
provides a different, pointwise whole-history input: for every two vertices,

\[
 P\{x,y\text{ lie in one deleted complete component}\}
 \le G_H(x,y).
 \tag{NM1}
\]

This yields an actual spatial fragmentation theorem. Take an
independent original native source path crossing a ball of lattice
radius \(L\) contained in the positive-source core. Mark one path
vertex at every radial shell. If \(N_L\) counts the distinct
historical complete components containing these marks, then

\[
 \boxed{\quad
 E(N_L\mid\text{probe})\ge {cL\over\log(2+L)},\qquad
 P(N_L\le k\mid\text{probe})
 \le {Ck\log(2+L)\over L}.
 \quad}
 \tag{NM2}
\]

The bounds are uniform in the realized probe, its original source
marks, the outer free box, and all residual-variance stages of the
actual deletion history. No assumption about the Binder ratio is
used. The probe is independent when the deletion chain is sampled.

A list of at most \(k\) historical components may subsequently be
selected after reading **both the complete history and the entire
probe**. Its expected fraction of the marked shells is at most

\[
 \boxed{\quad
 C\sqrt{{k\log(2+L)\over L}}.
 \quad}
 \tag{NM3}
\]

Thus a bounded list cannot cover a positive fraction of this radial
trace, even with arbitrary retrospective geometric information.
This does not exclude selecting one component that makes a single
contact with the probe. The latter is precisely why NM3 does not
close the original positive-intersection or Binder problem.

For the prescribed smooth critical source, a macro-length path
event of this kind has fixed positive original probability on an
explicit set of dyadic scales of positive lower density. Its source
law is the original two-point-weighted law; no uniform or guessed
power-law endpoint prior is substituted. The scale selection is
proved in Section 5.
At every sufficiently large scale, a corresponding fixed-positive-
probability event is available with radius of order
\(\sqrt{\chi_R}\). This radius need not be macroscopic; its
component-count bound is nevertheless at least order
\(R^{2/3}/\log R\).

## 2. Finite experiment and a deterministic trace inequality

Let \(H\) be a finite free box of the nearest-neighbor critical
three-dimensional Ising model. Use a fixed nonnegative source \(w\)
and exactly the complete-component deletion chain [CO1--CO2][CO].
In each current free remainder \(D\), sample its ordered source pair
with law \(w_aw_bG_D(a,b)/V_D(w)\), then sample the sourced current
and an independent sourceless current. Retain their complete marked
union component, remove it, and sample again in the actual remainder.
Write its disjoint noncemetery components as \(C_1,\ldots,C_m\).

Every positive-source vertex is eventually deleted. Therefore, for
any fixed distinct vertices \(x_1,\ldots,x_n\) with \(w_{x_r}>0\),
the numbers

\[
 n_j=\#\{r:x_r\in C_j\},\qquad
 T=\sum_j n_j^2,\qquad N=\#\{j:n_j>0\}
 \tag{NM4}
\]

satisfy \(\sum_jn_j=n\) on every history. Disjointness gives the
exact identity and NM1 gives its expected bound:

\[
 \begin{split}
 T&=\sum_{r,s=1}^n
       \mathbf1_{\{x_r,x_s\text{ in one }C_j\}},\\
 ET&\le \mathcal E_H(x_1,\ldots,x_n)
      :=\sum_{r,s=1}^n G_H(x_r,x_s).
 \end{split}
 \tag{NM5}
\]

No source-mass or variance-loss weighting remains in this bound.
It uses the first-contact proof of HM1/HM11, not a sum of one-step
occupation probabilities over an uncontrolled number of draws.

Cauchy on the nonzero \(n_j\), followed by Jensen or Markov, gives

\[
 \boxed{\quad
 N\ge n^2/T,\qquad
 EN\ge n^2/{\cal E}_H,\qquad
 P(N\le k)\le k{\cal E}_H/n^2.
 \quad}
 \tag{NM6}
\]

Now let \({\cal L}\) be any history-dependent list of at most
\(k\) distinct component indices. Set
\(Z_{\cal L}=n^{-1}\sum_{j\in{\cal L}}n_j\). Pathwise,
\((nZ_{\cal L})^2\le kT\). Hence

\[
 \boxed{\quad
 E Z_{\cal L}\le {\sqrt{k{\cal E}_H}\over n},\qquad
 P(Z_{\cal L}\ge\alpha)
 \le {k{\cal E}_H\over\alpha^2n^2},\quad\alpha>0.
 \quad}
 \tag{NM7}
\]

The list can use all internal currents, all source marks, all
domains, and any extra information independent of the original
deletion chain. In the application below it can use the entire
independent native probe as well. No predictability, stopping-time
condition, or bounded information cost is imposed on this list.
Only its size is bounded. For a random size, the deterministic
inequality is still valid with \(|{\cal L}|T\), but its expectation
is not replaced by \(E|{\cal L}|\,ET\).

## 3. Radial shell selection inside a native component

Independently of the whole deletion chain, draw a source pair and
one original sourced-current odd-edge component \(S\), retaining
the source marks \(a,b\). Its source prior may be the original
\(w_aw_bG_H(a,b)/V_H(w)\), or that prior conditioned on any event
depending only on the probe. Assume

\[
 \|a-b\|_\infty\ge L,\qquad
 B_\infty(a,L)\subset\{x:w_x>0\}.
 \tag{NM8}
\]

The two distinct source marks belong to the same odd-edge component,
so select a deterministic simple nearest-neighbor path from \(a\)
to \(b\) in \(S\). For example, use a shortest path with a fixed
lexicographic tie rule. Let \(x_r\) be its first vertex at
\(\ell^\infty\)-distance \(r\) from \(a\), for
\(r=0,\ldots,L\). Nearest-neighbor steps change this distance by
at most one, so all these marks exist. They are distinct,
positive-source vertices, and

\[
 \|x_r-x_s\|_\infty\ge |r-s|.
 \tag{NM9}
\]

Condition on the entire probe, including the selected path. The
deletion chain retains its original law, so NM5--NM7 apply to these
now fixed marks. The original critical pointwise infrared/MMS bound,
in the exact range already used in [NE22--NE24][NE], is

\[
 G_H(x,y)\le G_{\beta_c}(x-y)
           \le {C\over1+\|x-y\|_\infty}.
 \tag{NM10}
\]

This uses the full translation-invariant model as an upper bound;
it does not assert reflection positivity of an arbitrary random
remainder. Combining NM1, NM9, and NM10, for \(n=L+1\),

\[
 \begin{split}
 \mathcal E_H(x_0,\ldots,x_L)
 &\le n+2C\sum_{d=1}^{n-1}{n-d\over1+d}\\
 &\le C_1 n\log(2n).
 \end{split}
 \tag{NM11}
\]

NM2 and NM3 follow. The same estimate holds after conditioning the
probe on any event for which NM8 holds, without dividing by that
event's probability: the proof is uniform for each realized probe.
An unconditional probability later includes the actual mass of that
event, as it should.

In particular, for any deterministic \(k_L=o(L/\log L)\),

\[
 P(N_L\le k_L\mid\text{probe})\longrightarrow0,
 \qquad
 \sup_{|{\cal L}|\le k_L}E Z_{\cal L}\longrightarrow0.
 \tag{NM12}
\]

The supremum allows a different, fully probe-visible selection
rule at every scale. It concerns the selected radial trace. It
does not bound the Euclidean diameter of any historical component:
one component can contain two distant marked vertices and few of
the other marks.

## 4. Actual smooth source and the macro event

Use the unit's prescribed source

\[
 w_R(x)={f(x/R)\over\sqrt{V_R}},\qquad
 V_R=\mu\left(\sum_x f(x/R)\sigma_x\right)^2,
 \quad f\ge0,\quad f\in C_c^\infty,\quad f\not\equiv0.
 \tag{NM13}
\]

Choose a fixed closed cube \(Q_0\) and \(\rho>0\) such that
\(Q_0+[-2\rho,2\rho]^3\subset\{f>0\}\). Let
\(Q_R=RQ_0\cap\mathbb Z^3\) and
\(g_R=w_R\mathbf1_{Q_R}\). Fixed-scale block comparison
[SS9--SS13][SS] gives constants \(c_0>0\) and \(C_0\ge1\),
depending only on this choice and \(f\), such that for all large R,

\[
 \begin{split}
 v_R(g_R):=\mu(X_{g_R}^2)&\ge c_0,\\
 \nu_{g_R}\{\|a-b\|_\infty\le\ell\}
 &\le C_0{\chi_\ell\over\chi_R},\qquad
 \chi_r=\sum_{\|z\|_\infty\le r}G_{\beta_c}(z).
 \end{split}
 \tag{NM14}
\]

For clarity, the second inequality follows directly by bounding its
numerator by \(\|w_R\|_\infty^2|Q_R|\chi_\ell\), while the
first follows from the variance of a fixed positive cube and
\(V_R\asymp_f R^3\chi_R\). These are actual covariance weights.
The subsource law \(\nu_{g_R}\) is exactly the original pair law
conditioned on \(a,b\in Q_R\), whose probability is
\(v_R(g_R)\), since \(V(w_R)=1\).

Fix an integer m with \(2^{-m}<\rho\). At a dyadic scale
\(R=2^n\), \(n\ge m\), put \(L=2^{n-m}\). On any scale with

\[
 {\chi_R\over\chi_L}\ge 2C_0,
 \tag{NM15}
\]

the **original**, unconditioned source event

\[
 E_R=\{a,b\in Q_R,\ \|a-b\|_\infty>L\}
 \tag{NM16}
\]

has probability at least \(c_0/2\). Every probe on this event
satisfies NM8 for all sufficiently large R. Thus the conditional
fragmentation conclusions have fixed positive mass in the original
experiment. This is not a statement that every predetermined
pair of separated macroscopic source boxes has constant probability.

At fixed R all expressions in NM14--NM16 are limits of the same
finite-free-box expressions with the original \(w_R\). For each
fixed R in NM15, sufficiently large outer boxes therefore give
\(P_H(E_R)\ge c_0/4\). The finite-history estimates NM2--NM12
are uniform over these boxes. No complete infinite-domain deletion
chain or infinite-volume path selection is needed for this ordered
limit statement.

### An all-scale mesoscopic event

There is also a useful all-scale alternative. NM10 implies
\(\chi_r\le C_{\rm IR}(r+1)^2\). Choose a sufficiently small
constant \(a_f>0\), and set

\[
 L_R=\lfloor a_f\sqrt{\chi_R}\rfloor.
 \tag{NM16a}
\]

The constant can be chosen so that \(L_R<\rho R\) and
\(C_0\chi_{L_R}/\chi_R\le1/2\) at every sufficiently large R.
Indeed, \(\chi_R\le C R^2\) pays the core inclusion, while
\(\chi_{L_R}\le C_{\rm IR}(L_R+1)^2\) pays the second claim
after reducing \(a_f\). The lower bound in NM17 guarantees
\(\chi_R\to\infty\), so rounding changes neither conclusion.

Therefore the original event
\(\{a,b\in Q_R,\ \|a-b\|_\infty>L_R\}\) has probability at
least \(c_0/2\) in the outer-volume limit for every large R.
Conditioned on this event, NM2 and NM12 apply with this \(L_R\),
and in particular

\[
 E N_{L_R}\ge
 c_f{\sqrt{\chi_R}\over\log(2+\chi_R)}
 \ge c_f'{R^{2/3}\over\log(2+R)}.
 \tag{NM16b}
\]

The lower-tail and retrospective coverage bounds retain the same
\(L_R\) as in NM2--NM3. This strengthens the source-window
availability to all scales at a potentially mesoscopic radius. It
does not identify \(\sqrt{\chi_R}\) with a fixed fraction of R;
the genuinely macroscopic statement remains the one below.

## 5. A positive-density set of suitable actual scales

The two inherited bounds used here are precisely

\[
 \chi_r\ge c r^{4/3},\qquad
 \chi_s\le K_0(s/r)^2\chi_r\quad(s\ge r\ge1),
 \tag{NM17}
\]

from [NE25][NE] and [NW16][NW], respectively. The first is the
already derived consequence of the Duminil-Copin--Panis lower
two-point estimate and the three-dimensional infrared bound; the
second is the sliding infrared comparison from Aizenman--Duminil-
Copin, Theorem 5.6. Neither assumes existence of a critical exponent.

Let \(u_n=\log\chi_{2^n}\), \(\lambda=\log(2C_0)\), and
\(M_m=\log K_0+2m\log2\). Increase the fixed integer m, if
necessary, so that \(2^{-m}<\rho\) and
\((4m/3)\log2>\lambda\). Define the explicit set

\[
 \mathcal N=\{n\ge m:u_n-u_{n-m}\ge\lambda\}.
 \tag{NM18}
\]

The increments lie in \([0,M_m]\). Also,

\[
 \sum_{n=m}^N(u_n-u_{n-m})
 =\sum_{n=N-m+1}^N u_n-\sum_{n=0}^{m-1}u_n,
 \tag{NM19}
\]

so NM17 gives a limiting lower average of
\((4m/3)\log2\). The increments outside \({\cal N}\) are
less than \(\lambda\), and those in \({\cal N}\) are at most
\(M_m\). Consequently

\[
 \boxed{\quad
 \liminf_{N\to\infty}
 {\#({\cal N}\cap[m,N])\over N-m+1}
 \ge { (4m/3)\log2-\lambda\over M_m-\lambda}>0.
 \quad}
 \tag{NM20}
\]

Thus \({\cal R}=\{2^n:n\in{\cal N}\}\) is an unbounded,
positive-lower-dyadic-density scale family on which NM16 has fixed
positive original probability. For this same family, \(L=2^{-m}R\)
and the radial component count is at least order \(R/\log R\)
in expectation; every \(o(R/\log R)\)-component list covers a
vanishing expected fraction of the marked shells, conditional on
the macro event. The conditional lower-tail formulation NM12 is
often stronger and avoids calling an expectation a typical bound.

## 6. Consequence for the remaining selection problem

The recovered NI8--NI12 already pay source mass through the entire
middle-variance stage, and NI14--NI17 already pay weighted native
overlap and at least two contacts. NM2--NM12 add a growing number of
contacts for a macro native path and an unweighted radial-coverage
obstruction for arbitrary retrospective selection. Their proof uses
spatially resolved co-membership, rather than a source-mass threshold.
The estimates run through the entire actual deletion history.
It resolves neither the time location of these many components nor
the probability that one unbiased original component intersects the
probe. The whole-history count may be distributed over many stages.

The useful restriction is exact: a proposed bounded-component
compression cannot preserve a fixed fraction of these radial
contacts on the original macro probe event. It would need either
many retained components or a weaker geometric objective. Preserving
at least one contact is a weaker objective, and NM7 places no
nontrivial restriction on its success: an informed selector can
always choose one component containing a marked vertex.

The proof also does not convert a historical component into an
independent original current sample. [CO] still provides that
original marginal only under its exact variance-loss selection.
No small density relative to that selection, positive original
native--native collision probability, uniform Binder floor, fixed
pure-power normalization, full scaling limit, or conformal covariance
has been established here.

## 7. Source and adopted range

- [NI][NI], recovered at
  `db9dcafcd6ce3cf0d8706d7be27ffbb01abd5879`: the full finite
  proof was read before publication. NI8--NI12 already contain the
  \(O_f(\eta_R)\) whole-history mass payment; NI14--NI15 contain
  arbitrary retrospective weighted native-overlap control; NI16--NI18
  disperse the original two source marks and explicitly retain the
  unpaid macro-source-window mass. The present radial-trace estimate
  and positive-density macro-source event are additional consequences,
  not a reattribution of those results. The recovered
  [source-incidence note][SI] was also read; its fine-label information
  and ordinary-pin collision conclusions are not claimed here.
- [HM1/HM11][HM], same batch: the entire first-removal proof was
  read before use. The pair visit bound is summed against the
  first union hazard, retaining the exact kernel-square identity
  adopted in recovered NI20, yielding whole-history co-membership
  control.
  Its arbitrary-vertex range and positive-source extinction property
  are retained. NM5--NM20 are the new radial and scale consequences.
- [CO1--CO2][CO]: exact finite deletion experiment, original source
  weighting, complete internal current record, and termination.
- [NE22--NE25][NE], baseline `7e25f32c`, originally published in
  the fifth batch: the full three-dimensional pointwise upper bound
  and the \(\chi_r\ge cr^{4/3}\) derivation were read in their
  precise range. NM10 is inherited, not a new pointwise estimate.
- [NW16][NW], same baseline: the sliding susceptibility upper
  comparison was read with its \(d>2,\beta\le\beta_c\) range.
  The primary source is Aizenman--Duminil-Copin,
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
  Theorem 5.6. The primary lower-bound input used by NE25 is
  Duminil-Copin--Panis,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
  Theorem 1.3. No additional conclusion from either paper is used.
- [SS9--SS13][SS]: fixed-shape block variance and source comparison,
  read at the same baseline. They are sufficient for NM14.

No finite-box numerical example or extra independent audit was
performed. The new assertions are finite analytic consequences with
the ordered free-volume and lattice-scale limit explicitly retained.

[HM]: history-component-mass.md
[CO]: current-occupation-law.md
[TN]: terminal-native-response.md
[NE]: native-entrance.md
[NW]: native-window.md
[SS]: source-separation.md
[NI]: https://github.com/TheorySwampland/ising-model-cache/blob/db9dcafcd6ce3cf0d8706d7be27ffbb01abd5879/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/native-intermediate-geometry.md
[SI]: https://github.com/TheorySwampland/ising-model-cache/blob/db9dcafcd6ce3cf0d8706d7be27ffbb01abd5879/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/history-source-incidence.md
