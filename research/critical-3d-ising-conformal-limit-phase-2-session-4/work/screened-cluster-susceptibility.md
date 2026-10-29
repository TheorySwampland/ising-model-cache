# Calibrated screening, conditional covariance, and marked avoidance

Date: 2026-10-29 (UTC). Continuation baseline: main 9d328408.
The complete ENTRY.md was reread. These are exploratory author
derivations, not an independent verification or a claim of priority.

**Continuation, 2026-10-28 (America/Los_Angeles), baseline 532eb5b8.**
[screening-concentration-and-cancellation.md](screening-concentration-and-cancellation.md),
CC11--CC24, strengthens the physical comparison to centered convex
order and transfers fluctuations with the logarithmic formation cost.
The resulting conditional and stopped-posterior costs are polynomial
in the normalized horizon. CC4--CC9 also pay a positive adjacent
complementary-energy fraction, including after screening and hard
avoidance. Scale-improving cancellation and an ordinary wired-mean
bound remain open.

## 1. Outcome and original-law scope

The origin displacement bound in
[thermal-source-comparison.md](thermal-source-comparison.md), TU2,
extends in two useful ways. First, the screening law at a nonzero
source has an explicit variance bound. Its cost is a free Ising
formation polynomial, bounded by the pair correlations between
distinct screening sites. Second, the same estimate holds after
conditioning the physical wired cluster to avoid a prescribed set.
For independent source marks, the conditional cost is paid under the
actual avoidance posterior, without division by a small screening
probability. A nonnegative supermartingale pays that cost along the
entire revealed-mark path on any fixed normalized horizon.

All graphs below are finite. The observed model is the ordinary-plus
Ising/FK model on a finite induced graph \(D\subset\mathbb Z^3\).
The plus exterior is represented by a vertex \(g_+\), retaining all
physical edges and their multiplicities. Internal couplings \(J_e\)
are nonnegative and the physical exterior couplings stay fixed.
Let \(\phi\) be this original \(q=2\) FK law and
\(C=C_{g_+}\cap D\). For nonnegative vertex weights \(f\), write

\[
 I_x={\bf1}_{\{x\in C\}},\qquad W_f=\sum_xf_xI_x,\qquad
 F=\sum_xf_x\sigma_x,\qquad
 C_D(f,k)=\sum_{x,y\in D}f_xk_yG_D^{\rm free}(x,y).
 \tag{SC1}
\]

The free correlations in this note have the same internal couplings
and no exterior field. Weights on a deleted set are simply omitted;
they are never renormalized. Every covariance assertion about wired
masses below assumes nonnegative weights.

For a nonnegative screening vector \(h\), define

\[
 d\psi_h(C)\propto e^{-\sum_xh_xI_x}\,d\psi_0(C),\qquad
 p_x=1-e^{-h_x},\qquad u_x=\operatorname{arctanh}p_x.
 \tag{SC2}
\]

Here \(\psi_0\) is the wired vertex-set marginal of \(\phi\).
The free formation polynomial and its pair charge are

\[
 \mathcal R_D(p)
 =\mu_D^{\rm free}\prod_{x\in D}(1+p_x\sigma_x),\qquad
 \mathcal P_D(p)=\sum_{\{x,y\}\subset D,\ x\ne y}
                         p_xp_yG_D^{\rm free}(x,y).
 \tag{SC3}
\]

Each unordered pair is counted once. The main screening estimate is

\[
 \boxed{
 1\le\mathcal R_D(p)\le e^{\mathcal P_D(p)},\qquad
 \operatorname{Var}_{\psi_h}W_f
       \le\mathcal R_D(p)\,C_D(f,f).
 }
 \tag{SC4}
\]

The diagonal terms are absent from \(\mathcal P_D\). In particular a
source supported at one site has \(\mathcal R_D=1\), regardless of
its strength.

There is a conditional version. Let \(A\subset D\), condition the
original FK law on \(C\cap A=\varnothing\), and then apply the soft
screen \(h\), with \(h=0\) on \(A\). Denote its wired-set law by
\(\psi_{A,h}\), and put

\[
 p_x^{A,h}=
 \begin{cases}
 1,&x\in A,\\
 1-e^{-h_x},&x\notin A.
 \end{cases}
\]

Then

\[
 \boxed{
 \operatorname{Var}_{\psi_{A,h}}W_f
       \le\mathcal R_D(p^{A,h})\,C_{D\setminus A}(f,f).
 }
 \tag{SC5}
\]

This is an actual avoidance conditioning, not a substitution of a
regular domain for the random complement. At \(h=0\), for nonempty
\(A\), the cost satisfies the sharper identities and bounds

\[
 \mathcal R_D({\bf1}_A)
   =2^{|A|}\mu_D^{\rm free}(\sigma_A=+)
   \le\min\left\{2^{|A|-1},
              \exp\!\sum_{\{a,b\}\subset A}G_D^{\rm free}(a,b)\right\}.
 \tag{SC6}
\]

Sections 5 and 6 derive nonzero-base displacement and relative-entropy
bounds, and a whole-window conditional version for Poisson marks.
These are bounds on susceptibility and conditional fluctuations.
They do not upper-bound the original wired mean or pay a positive
fraction of the complementary-energy saving in TU27.

## 2. Physical plus/minus clusters and covariance domination

Keep all original positive exterior interactions fixed and add
nonnegative negative-field strengths \(b_x\). The spin law is the
ordinary Ising model with the extra field \(-b_x\). Represent this
using one additional vertex \(g_-\), fixed minus, with its physical
field edges. The bond law is the \(q=2\) FK law on the augmented graph
conditioned on \(g_+\not\leftrightarrow g_-\). Let
\(W_f^+\) and \(W_f^-\) be the masses in its two distinguished clusters.

The conditional-cluster theorem of van den Berg--Häggström--Kahn,
at exactly the scope already adopted in TU6, gives

\[
 \operatorname{Cov}(W_f^+,W_k^+)\ge0,\qquad
 \operatorname{Cov}(W_f^-,W_k^-)\ge0,\qquad
 \operatorname{Cov}(W_f^+,W_k^-)\le0.
 \tag{SC7}
\]

For example, apply that theorem to \(W_f^+\) and \(-W_k^-\).
Conditional cluster coloring gives
\(E(F\mid\omega)=W_f^+-W_f^-\). Its remaining conditional covariance
is the sum of the products of the two source masses in each free
cluster, hence is nonnegative. Expanding the total covariance and
using SC7 proves

\[
 \boxed{
 0\le\operatorname{Cov}(W_f^+,W_k^+)
 \le\operatorname{Cov}(W_f^+,K)
 \le\operatorname{Cov}_{\rm spin}(F,K)
 \le C_D(f,k),
 \qquad K=\sum_xk_x\sigma_x.
 }
 \tag{SC8}
\]

The middle covariance is in the joint spin/bond law. The last
inequality is the arbitrary-real-field, entrywise covariance
comparison of Ding--Song--Sun. No signed matrix order is used.
If a set \(A\) is fixed minus, the same argument uses
\(C_{D\setminus A}\): after deleting the fixed spins, their original
bonds are negative fields on the remaining vertices.

This also controls actual negative-field response of the plus cluster.
Use the partial Edwards--Sokal coupling containing only internal
edges and the fixed positive exterior edges. Their conditional law
given the spins does not depend on \(b\), and the plus cluster never
uses a negative-ghost edge. Therefore differentiation really gives

\[
 -\frac{d}{ds}E_{b+sk}W_f^+
    =\operatorname{Cov}_{b+sk}(W_f^+,K)
    \le C_D(f,k),\qquad s\ge0.
 \tag{SC9}
\]

There is no derivative of an unaccounted observable in SC9.
The additional negative-ghost representation is used to prove the
covariance signs, while the fixed partial coupling justifies the
field derivative.

## 3. Exact calibration and the free formation correction

First take \(b=0\), so the starting law is the original ordinary-plus
model. Conditional on its wired set \(C\), the spins on
\(S=D\setminus C\) have the actual zero-field free Ising law. Reweight
the original joint coupling by the physical spin source
\(\exp(-\sum_xu_x\sigma_x)\). Its marginal on \(C\) has factor

\[
 e^{-\sum_{x\in C}u_x}\,
 \mu_S^{\rm free}e^{-\sum_{x\in S}u_x\sigma_x}.
 \tag{SC10}
\]

Spin-flip symmetry and elementary factorization give

\[
 \mu_S^{\rm free}e^{-\sum_{x\in S}u_x\sigma_x}
  =\prod_{x\in S}\cosh u_x\,
       \mu_S^{\rm free}\prod_{x\in S}(1+p_x\sigma_x)
  =\prod_{x\in S}\cosh u_x\,\mathcal R_S(p).
 \tag{SC11}
\]

The calibration in SC2 satisfies

\[
 u_x+\log\cosh u_x
  =-\log(1-\tanh u_x)=h_x.
\]

Consequently the physical negative-field plus-cluster marginal
\(\widehat\psi_u\) is exactly

\[
 \boxed{
 d\widehat\psi_u(C)
   =\frac{\mathcal R_{D\setminus C}(p)}
          {E_{\psi_h}\mathcal R_{D\setminus C}(p)}
       \,d\psi_h(C).
 }
 \tag{SC12}
\]

This is the free-complement interaction correction after cancelling
all one-site factors. For several screening sites it is not generally
constant.

Expand the product in SC3. Odd correlations vanish, even correlations
are nonnegative, and free volume comparison increases each surviving
coefficient. Thus, uniformly over every possible complement,

\[
 1\le\mathcal R_{D\setminus C}(p)\le\mathcal R_D(p).
 \tag{SC13}
\]

It follows from SC12 that
\(d\psi_h/d\widehat\psi_u\le\mathcal R_D(p)\). For any real random
variable \(Y\), a density bound \(dP/dQ\le L\) gives
\(\operatorname{Var}_P Y\le L\operatorname{Var}_QY\): use
\(\operatorname{Var}_P Y=\inf_a E_P(Y-a)^2\) and take \(a=E_QY\).
Apply this with \(Y=W_f\), then use SC8. This proves the variance
part of SC4.

### The pair charge is a proved spatial bound

The classical zero-field Wick bound on a finite ferromagnetic Ising
graph states, for an even set \(B\) of distinct vertices,

\[
 0\le\mu_D^{\rm free}\sigma_B
 \le\sum_{\pi\in{\rm Pair}(B)}
                 \prod_{\{x,y\}\in\pi}G_D^{\rm free}(x,y).
 \tag{SC14}
\]

The finite-graph scope is the one in Lis, Section 6, Proposition 20;
no planar assumption is used. Inserting SC14 in the product expansion
of \(\mathcal R_D\) gives a weighted matching sum. If
\(a_{xy}=p_xp_yG_D^{\rm free}(x,y)\ge0\), every matching is one of
the edge subsets in the product below, so

\[
 \mathcal R_D(p)
 \le\sum_{\mathcal M\ {\rm matching}}\prod_{e\in\mathcal M}a_e
 \le\prod_{\{x,y\}\subset D}(1+a_{xy})
 \le\exp\!\sum_{\{x,y\}\subset D}a_{xy}.
 \tag{SC15}
\]

This proves the remaining part of SC4. Repeated marks do not enter
this pairing step: the product contains each site once. The source
may have arbitrary nonnegative coefficients, but the calibrated
coefficients satisfy \(0\le p_x\le1\).

For comparison with the preceding uncalibrated density estimate,

\[
 \mathcal P_D(p)
 =\tfrac12\left[C_D(p,p)-\sum_xp_x^2\right]
 \le\tfrac12 C_D(h,h).
 \tag{SC16}
\]

The explicit \(\mathcal R_D\) retains more information than the last
bound, in particular for isolated or separated screening marks.

## 4. Hard avoidance and its cluster-count correction

For \(A\subset D\), let \(k_A(\omega)\) be the number of original
free FK clusters meeting \(A\), on the event \(C\cap A=\varnothing\).
In the original Edwards--Sokal coupling,

\[
 P(\sigma_A=-\mid\omega)
   ={\bf1}_{\{C\cap A=\varnothing\}}\,2^{-k_A(\omega)}.
 \tag{SC17}
\]

Therefore conditioning the spins in \(A\) to be minus reweights the
FK avoidance law by \(2^{-k_A}\). For a single site this factor is
constant; for several sites it is generally not. Wiring the avoided
sites together would silently remove exactly this correction.

Take the hard-field limit of SC12 on \(A\), retaining finite soft
fields outside \(A\). The screening law tends to \(\psi_{A,h}\),
the physical spin law fixes \(A\) minus, and the free formation
correction is still \(\mathcal R_{D\setminus C}(p^{A,h})\).
Its lower bound is still one and its upper bound is
\(\mathcal R_D(p^{A,h})\). Now SC8 applies on the remaining physical
graph \(D\setminus A\). The same density/variance argument proves SC5.

At zero soft source, the product \(\prod_{a\in A}(1+\sigma_a)\)
equals \(2^{|A|}{\bf1}_{\{\sigma_A=+\}}\), proving the identity in
SC6. For nonempty \(A\), free spin-flip symmetry gives
\(\mu_D^{\rm free}(\sigma_A=+)\le1/2\); SC15 gives its alternative
pair-geometry upper bound. Both bounds apply to the unchanged
original avoidance experiment.

For example, with a normalized nonnegative source \(w\), write
\(c_a=\sum_xw_xG_D^{\rm free}(a,x)\) and \(C_D(w,w)\le1\).
After hard avoidance of \(A\) and a soft screen \(s w\), SC15 implies

\[
 \mathcal R_D(p^{A,sw})
 \le\exp\left\{
    \sum_{\{a,b\}\subset A}G_D^{\rm free}(a,b)
       +s\sum_{a\in A}c_a+\tfrac12s^2
       \right\}.
 \tag{SC18}
\]

This cost depends on the marked geometry and source rows, not only
on the number of marked sites. It is not asserted uniformly small
for arbitrary large or densely clustered \(A\).

## 5. Nonzero-base displacement and the exact one-site case

The wired-set laws \(\psi_{A,h}\) are associated. Indeed BHK gives
association after each further avoidance conditioning, and TU7--TU9
prove that this downward association is preserved by negative vertex
tilts. This concerns the wired vertex set, not all tilted bonds.
Thus the variance estimates imply, for \(f,k\ge0\),

\[
 0\le\operatorname{Cov}_{\psi_{A,h}}(W_f,W_k)
 \le\mathcal R_D(p^{A,h})
       \sqrt{C_{D\setminus A}(f,f)C_{D\setminus A}(k,k)}.
 \tag{SC19}
\]

Only the diagonal variance bound is transferred through SC12.
The mixed upper bound in SC19 uses Cauchy--Schwarz. A density bound
does not by itself transfer the sharper spatial kernel \(C_D(f,k)\).

Let \(m_f(A,h)=E_{\psi_{A,h}}W_f\). For \(h,k\ge0\), both zero on
\(A\), differentiation along the actual exponential family gives

\[
 \boxed{
 \begin{aligned}
 0&\le m_f(A,h)-m_f(A,h+k)\\
 &=\int_0^1\operatorname{Cov}_{\psi_{A,h+sk}}(W_f,W_k)\,ds\\
 &\le\sqrt{C_{D\setminus A}(f,f)C_{D\setminus A}(k,k)}
       \int_0^1\mathcal R_D(p^{A,h+sk})\,ds.
 \end{aligned}
 }
 \tag{SC20}
\]

The last integral is at most \(\mathcal R_D(p^{A,h+k})\), because
the polynomial has nonnegative coefficients.
Both orientations of relative entropy satisfy

\[
 \boxed{
 \max\{D(\psi_{A,h+k}\Vert\psi_{A,h}),
        D(\psi_{A,h}\Vert\psi_{A,h+k})\}
 \le\tfrac12\mathcal R_D(p^{A,h+k})\,C_{D\setminus A}(k,k).
 }
 \tag{SC21}
\]

To check SC21, set
\(L(s)=\log E_{\psi_{A,h}}e^{-sW_k}\).
Its second derivative is the variance at \(\psi_{A,h+sk}\).
The two entropy expressions are respectively
\(\int_0^1sL''(s)\,ds\) and
\(\int_0^1(1-s)L''(s)\,ds\). SC5 bounds both. The same entropy
statements hold for the complete original bond laws, because their
conditional law given \(C\) is unchanged by the screening vector.

In particular, if \(A=\varnothing\), \(h=s w\), and
\(C_D(w,w)\le1\), then

\[
 \operatorname{Var}_{\psi_{sw}}W_w\le e^{s^2/2},\qquad
 0\le m_w(sw)-m_w((s+t)w)
       \le\int_s^{s+t}e^{r^2/2}\,dr.
 \tag{SC22}
\]

This is a uniform susceptibility bound on every fixed normalized
source window. The displayed exponential cost is not a uniform
whole-time bound.

### Physical mixed-field bases retain a spatial displacement bound

There is a sharper assertion at a physical base. Let \(P_b^+\) be
the plus-cluster law in the physical mixed-field model of Section 2,
and screen this law by \(e^{-W_k}\). Conditional on its plus cluster,
the remaining spins have only negative fields \(-b\). Their extra
negative-source partition ratio is

\[
 Z_S(b;k)=\mu_{S,+b}^{\rm free}e^{\sum_{x\in S}k_x\sigma_x}.
 \tag{SC23}
\]

This ratio increases with \(S\). Add independent new vertices,
whose ratios are \(\cosh(b_x+k_x)/\cosh b_x\ge1\), then turn on the
missing ferromagnetic bonds. GKS makes each logarithmic derivative
the nonnegative difference of two-point functions in fields \(b+k\)
and \(b\). Thus \(Z_{D\setminus C}(b;k)\) decreases in \(C\).

BHK and the negative-tilt preservation lemma apply to \(P_b^+\) too:
an additional avoidance is the event that \(g_+\) avoids the union of
the minus ghost and the further marked sites. Hence the screened
wired-set law is associated. Reweighting it by the decreasing
factor SC23 gives the physical plus-cluster law at \(b+k\), and
therefore lowers every nonnegative wired mean. Integrating SC9 yields

\[
 \boxed{
 0\le E_{P_b^+}W_f-
       \frac{E_{P_b^+}[W_fe^{-W_k}]}{E_{P_b^+}e^{-W_k}}
 \le E_{P_b^+}W_f-E_{P_{b+k}^+}W_f
 \le C_D(f,k).
 }
 \tag{SC24}
\]

With fixed minus spins, use the free graph after deleting those
fixed spins. SC24 is kept separate from SC15: the complement in a
nonzero physical background is not a zero-field model.

For one-site screening \(h=\alpha{\bf1}_{\{a\}}\), every free
formation correction in SC12 is identically one. Consequently
\(\psi_{\alpha{\bf1}_{\{a\}}}\) is exactly the physical plus-cluster
law with the one negative field

\[
 u_a=\operatorname{arctanh}(1-e^{-\alpha})
     =\tfrac12\log(2e^\alpha-1).
 \tag{SC25}
\]

It follows from SC8 and SC24 that this nonzero screening base retains
the spatial mixed-covariance bound and the spatial displacement bound
for a further arbitrary nonnegative screen. In the hard limit,
SC17 is constant and the precise conditional result is

\[
 \boxed{
 \begin{gathered}
 \phi(\,\cdot\mid a\notin C)
   =\text{the original bond marginal conditioned on }\sigma_a=-,\\
 0\le\operatorname{Cov}_{\psi_{\{a\},0}}(W_f,W_k)
       \le C_{D\setminus\{a\}}(f,k),\\
 0\le m_f(\{a\},0)-m_f(\{a\},k)
       \le C_{D\setminus\{a\}}(f,k).
 \end{gathered}
 }
 \tag{SC26}
\]

The equality fixes the physical spin at \(a\); it does not wire an
unpaid collection of avoided sites together.

## 6. Poisson marks and a paid whole-window conditional bound

Let \(w_x\ge0\) have finite support and \(v=C_D(w,w)\le1\).
Independently of the original FK configuration, run Poisson visits
at rates \(w_x\), and let \(A_t\) be the visited set. Its ordinary
law at time \(t\) is the product law with probabilities
\(p_x(t)=1-e^{-tw_x}\). For a fixed terminal \(T\), condition the
joint experiment on

\[
 \mathcal E_T=\{C\cap A_T=\varnothing\}.
 \tag{SC27}
\]

Its FK marginal is exactly the original screening law \(\psi_{Tw}\).
The conditional probability of \(\mathcal E_T\) given \(C\) is
\(e^{-TW_w}\). This is merely a representation of that law; the
screening probability is not assumed to have a positive floor.

### Exact posterior averaging of the hard-avoidance cost

Put \(Q_A=\phi(C\cap A=\varnothing)\) and
\(R_A=\mathcal R_D({\bf1}_A)\). The posterior mark-set law is the
ordinary product law reweighted by \(Q_A\). The function \(Q_A\)
decreases with \(A\), whereas \(R_A\) increases with \(A\), as is
also immediate from the nonnegative polynomial coefficients.
Product association therefore gives

\[
 \boxed{
 E[R_{A_T}\mid\mathcal E_T]
 \le E_{\rm product}R_{A_T}
 =\mathcal R_D(p(T))
 \le e^{T^2v/2}.
 }
 \tag{SC28}
\]

The equality is exact: expand the multi-affine polynomial and replace
each independent indicator by its mean. Thus the hard-avoidance
factor is paid in expectation under the actual avoidance posterior,
even when the number of visited sites grows. No inverse power of
\(\phi(\mathcal E_T)\) appears.

The logarithm
\(\log R_A=|A|\log2+\log\mu_D^{\rm free}(\sigma_A=+)\) is the same
set formation functional studied in
[iid-formation-curvature.md](iid-formation-curvature.md), evaluated
here in the actual free graph \(D\). Its count convention adds
\((n-|A_n|)\log2\) along an iid prefix of length \(n\). SC28 pays
the avoidance cost through that existing formation quantity; it does
not give a positive stopping fraction in a bounded normalized window.

The simpler pair-charge statement also holds:

\[
 E\!\left[\sum_{\{a,b\}\subset A_T}G_D^{\rm free}(a,b)
                 \,\middle|\,\mathcal E_T\right]
 \le\mathcal P_D(p(T))\le\tfrac12T^2v.
 \tag{SC29}
\]

It follows by the same monotonicity argument. SC28 is stronger for
averaging the actual variance cost; no exponential moment of the
quadratic random-mask charge is being inferred from SC29.

### Revealing the marks while retaining the future avoidance

Let \(\mathcal F_t\) record all visit counts and timestamps through
time \(t\), under the joint experiment conditioned on \(\mathcal E_T\).
Given this history, the original FK posterior is exactly

\[
 \phi\!\left(d\omega\mid\mathcal F_t,\mathcal E_T\right)
 \propto{\bf1}_{\{C\cap A_t=\varnothing\}}
       e^{-(T-t)W_w}\,\phi(d\omega).
 \tag{SC30}
\]

The prefix counts and timestamps contribute factors independent of
the FK configuration. Future avoidance supplies the displayed
remaining screen. Hence the wired-set posterior is
\(\psi_{A_t,(T-t)w}\).

Define the nonnegative process

\[
 H_t=\mathcal R_D(q(t,A_t)),\qquad
 q_x(t,A)=
 \begin{cases}
 1,&x\in A,\\
 1-e^{-(T-t)w_x},&x\notin A.
 \end{cases}
 \tag{SC31}
\]

Under the ordinary unconditioned mark process, this is the backward
martingale
\(E_{\rm product}[R_{A_T}\mid\mathcal F_t]\).
In particular its deterministic time derivative plus the ordinary
birth generator is zero. The process increases at each new visit,
because its polynomial coefficients are nonnegative.

Under the actual avoidance posterior, conditional on \(C\), marks
arrive at rate \(w_x\) outside \(C\) and at rate zero inside \(C\).
Their conditional intensity given \(\mathcal F_t\) is therefore

\[
 w_x\left[1-E_{\psi_{A_t,(T-t)w}}I_x\right]\le w_x.
 \tag{SC32}
\]

An already visited site has \(I_x=0\) in this posterior, and repeats
do not change \(H_t\). On unvisited sites the actual generator thus
reduces each nonnegative jump term of the ordinary generator.
Together with its unchanged deterministic time derivative, this
proves that \(H_t\) is a nonnegative supermartingale under
the avoidance posterior.

Since \(H_0=\mathcal R_D(p(T))\), the maximal inequality and bounded
optional stopping give

\[
 \boxed{
 P\!\left(\sup_{0\le t\le T}H_t\ge L
                   \,\middle|\,\mathcal E_T\right)
       \le\frac{\mathcal R_D(p(T))}{L}
       \le\frac{e^{T^2v/2}}{L},\qquad
 E[H_\tau\mid\mathcal E_T]\le\mathcal R_D(p(T))
 }
 \tag{SC33}
\]

for every bounded stopping time \(\tau\le T\) of the revealed-mark
filtration. Independent initial randomization is allowed. A rule
using the hidden FK configuration or unrevealed future visits is
not covered by this stopping-time assertion.

Apply SC5 to the exact posterior SC30. Pathwise, at each such time,

\[
 \operatorname{Var}(W_f\mid\mathcal F_t,\mathcal E_T)
 \le H_t\,C_{D\setminus A_t}(f,f)
 \le H_t\,C_D(f,f).
 \tag{SC34}
\]

The same statement holds at \(\tau\). Consequently

\[
 \boxed{
 E[\operatorname{Var}(W_f\mid\mathcal F_\tau,\mathcal E_T)
                       \mid\mathcal E_T]
 \le\mathcal R_D(p(T))\,C_D(f,f)
 \le e^{T^2v/2}C_D(f,f).
 }
 \tag{SC35}
\]

Moreover, except for a posterior event of probability at most
\(e^{T^2v/2}/L\), the conditional variance bound with multiplier
\(L\) holds simultaneously throughout the revealed path and for
every nonnegative source \(f\). The deterministic bound SC5 is valid
for all such sources at each realized \(A_t,t\).

This pays the conditional cost over a fixed normalized horizon,
including adapted revelation times. It does not locate the original
wired mean, make an unbounded response clock tight, or compare a
response-selected mark law with this avoidance posterior.

## 7. Relation to thermal screening and retained limitations

For the original critical boxes, every free correlation used above
is bounded by the prescribed infinite-volume critical free
correlation. Thus the estimates apply with the original normalization
and, for \(w=f/\sqrt{V_R(f)}\), with \(v\le1\). The graph and its
physical exterior stay unchanged throughout the screening
experiment. The deterministic graphs \(D\setminus A\) in the
covariance bounds arise from genuinely fixed minus spins in the
comparison law; the random complement \(D\setminus C\) retains its
actual free law in SC10--SC13.

The new covariance control is a bound around nonzero screening
bases, which TU's origin displacement alone did not provide.
The exact one-site physical identity also gives a spatial
two-parameter displacement at those bases. The formation correction
explains precisely why several hard avoided vertices cannot simply
be replaced by one wired minus boundary without paying their
cluster-count dependence.

No sign is assigned here to a conditional-energy increment between
two arbitrary screened bond laws. In particular, the nonnegative
free-complement term in TU27 has not acquired a positive fractional
lower bound. TU's physical thermal upper remains valid, but neither
SC4 nor SC35 supplies that finer adjacent cancellation or the
ordinary boundary-load criterion.

## Sources and adoption

- van den Berg--Häggström--Kahn,
  [arXiv:math/0408176v1](https://arxiv.org/pdf/math/0408176v1),
  Theorem 2.1: finite inhomogeneous FK conditional-cluster association.
  Its scope and the preservation of downward association under
  negative vertex tilts were already fully read and proved in TU6--TU9.
- Ding--Song--Sun,
  [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
  Corollary 1.3/(1.4): the arbitrary-real-field entrywise covariance
  comparison. Its hard-pin version is applied on the actual remaining
  graph. No signed Loewner comparison is adopted.
- Lis, [arXiv:2009.12131v2](https://arxiv.org/pdf/2009.12131v2),
  Section 6, Proposition 20, printed page 24: the finite-graph
  zero-field Wick bound, with \(U=0\) giving the Ising specialization.
  The unit had already read the statement and proof at this scope.
  The matching-polynomial step needed here is derived in SC15.
- [Thermal source comparison](thermal-source-comparison.md):
  the original physical boundary convention, downward-association
  lemma and distinction between screened wired sets and tilted bonds.
  SC7--SC35 are the additional derivations of this continuation.

The full fixed-model non-Gaussian conformal-limit problem remains open.
This note provides original-law screening and conditional-fluctuation
estimates, without claiming a positive fixed-time response floor or
a bound on the coherent ordinary boundary mean.
