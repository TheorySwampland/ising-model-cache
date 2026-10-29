# Pressure-record occupation and averaged boundary screening

Date: 2026-10-28 (America/Los_Angeles). Baseline: main
`9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`.
Scope: the prescribed critical nearest-neighbor Ising model on
\(\mathbb Z^3\), in its infinite-volume free state. This note gives an
unconditional pressure-record counting lemma and conditional noncollapse
theorems. The new averaged boundary hypotheses are not proved here.

## 1. Outcome

The pressure record sequence and a geometrically obtained good sequence
cannot be intersected without an argument. Session 2's
[magnetic-scale.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/magnetic-scale.md),
MS7--MS19, already gives continuous logarithmic record occupation and a
lower-density noncollapse intersection criterion. The present note supplies
discrete-grid finite-prefix certificates, uses upper density of the actual
boundary-good indices, optimizes the limiting envelope exponent, and gives
an averaged boundary-cost sufficient condition. Continuous density by itself
does not imply a count on a prescribed discrete grid.

The underlying occupation mechanism follows from the actual lower
pressure estimate
\[
P(h)\ge c h^{4/3}\qquad(0<h\le h_0)
\tag{PS1}
\]
and convexity, without an exact magnetic exponent.

There are two useful formulations.

* On the magnetic grid \(h_j=h_0 2^{-j}\), bounded standardized boundary
  mean on a set of **upper density greater than \(1/3\)** suffices for a
  selected nonzero non-Gaussian pressure tangent.
* On prescribed spatial dyadic meshes \(a_j=a_0 2^{-j}\), bounded
  standardized boundary mean on a set of **upper density greater than
  \(1/2\)** also suffices.

The density refers to indices \(j\), not to Euclidean volume, ordinary
integer radius density, a random event on one scale, or a separate
subsequence selected after taking a field limit. All quantities stay in
the original model.

A particularly weak sufficient premise on either grid is
\[
\liminf_{N\to\infty}\frac1N
       \sum_{j=1}^N \log(1+u_{r_j})<\infty.
\tag{PS2}
\]
Here \(u_r\) is the actual plus-box mean divided by the standard deviation
in the infinite free state, and the exact radius \(r_j\) is defined below.
This is an averaged boundary cost, not a pointwise bound. PS2 itself is
unpaid.

The conclusions include convergence of all mixed Schwartz moments along
the selected subsequence, a global subquadratic Laplace envelope, and a
strictly negative fourth cumulant of one fixed smooth nonnegative smear.
Elimination of a covariance contact term follows if the precise frozen
covariance decomposition used by the earlier pressure-tangent work is
adopted. The complete fixed-power, full-sequence conformal problem remains
open.

## 2. Input and convention

Write \(\mu\) for the specified critical infinite-volume free state,
\[
B_R=[-R,R]^3\cap\mathbb Z^3,\quad
S_R=\sum_{x\in B_R}\sigma_x,\quad
V_R=\operatorname{Var}_{\mu}(S_R),\quad
\chi_R=\sum_{x\in B_R}\mu(\sigma_0\sigma_x).
\]
Let \(\nu_R\) be the plus-boundary law on \(B_{2R}\), and set
\[
u_R=\frac{\nu_R(S_R)}{\sqrt{V_R}}.
\tag{PS3}
\]
No variance in the denominator is taken in \(\nu_R\).

The homogeneous pressure increment \(P\) uses the dimensionless field
multiplying the spin sum in the Gibbs exponent. It is continuous,
strictly increasing on nonnegative fields, convex, and \(P(0)=0\).
PS1 follows by integrating the critical magnetic lower bound of
Duminil-Copin--Tassion, Proposition 2.3 and Section 2.6. Only the
small-field version is used.

The imported source and compactness input is
[session-2/source-growth.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md),
especially SG1 and its pressure-inverse compactness theorem:
\[
X_a(f)=P^{-1}(a^3)\sum_x\sigma_xf(ax),\qquad
\log\mathbb E e^{tX_a(f)}
 \le\sum_xP(P^{-1}(a^3)|t f(ax)|).
\tag{PS4}
\]
The full pressure family is tight in \(\mathcal S'\). Every convergent
subsequence has convergence of all mixed Schwartz moments and uniform
exponential integrability at each fixed real source. These are properties
of arbitrary pressure meshes, not only the records in
[pressure-record-selection.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-record-selection.md).

The other imported input is the scalar pressure bridge SB4 from
[scalar-boundary-entropy.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/scalar-boundary-entropy.md):
\[
L^3P(h)\le C_{\rm SB}u_{\lfloor L/3\rfloor}
       \sqrt{L^3h^2\chi_L}+\frac12 L^3h^2\chi_L.
\tag{PS5}
\]
A convenient explicit choice is \(C_{\rm SB}=2\sqrt2\) for integer
\(L\ge6\). Indeed \(r=\lfloor L/3\rfloor\ge L/4\), \(2r\le L\), and
the plus-domain comparison used in SB3 gives
\[
m_L^+\le m_{3r}^+\le
u_r\sqrt{\frac{\chi_{2r}}{|B_r|}}
\le2\sqrt2\,u_r\sqrt{\frac{\chi_L}{L^3}}.
\]
Insert this into \(P(h)\le h m_L^++h^2\chi_L/2\).
This numerical choice is optional; any fixed valid \(C_{\rm SB}\)
gives the same result.

All following finite counting proofs are included here. The finite-model
inputs just listed are adopted with their stated source and boundary
conventions; no additional frozen symmetry, rotation or OS theorem is
needed for the counting or non-Gaussian marginal.

## 3. Finite record-count lemma on a magnetic grid

It is useful to state the deterministic lemma with a general exponent
\(1<\alpha<2\):
\[
P(h)\ge c h^\alpha\quad(0<h\le h_0).
\]
The actual application is \(\alpha=4/3\). Set
\[
h_j=h_0\,2^{-j},\qquad
F_j^{(p)}=\frac{P(h_j)}{h_j^p},\qquad
D=\log_2\frac{P(h_0)}{c h_0^\alpha}\ge0,
\quad \alpha<p<2.
\tag{PS6}
\]
Call \(j\ge1\) a strict \(p\)-record when
\(F_j^{(p)}>\max_{0\le i<j}F_i^{(p)}\). Let
\(\mathcal R_p(N)\) be the set of such indices through \(N\).

Then
\[
\boxed{
|\mathcal R_p(N)|
 \ge\frac{(p-\alpha)N-D}{p-1},
\qquad
N-|\mathcal R_p(N)|
 \le\frac{(\alpha-1)N+D}{p-1}.
}
\tag{PS7}
\]
A negative lower bound is understood as a valid, uninformative inequality.

### Proof

Put \(s_j=\log_2 F_j^{(p)}\) and
\(m_j=\max_{0\le i\le j}s_i\). Convexity and \(P(0)=0\) imply
\(P(h_{j-1})\ge2P(h_j)\), so
\[
s_j-s_{j-1}
=p-\log_2\frac{P(h_{j-1})}{P(h_j)}
\le p-1.
\]
If \(m_j>m_{j-1}\), then \(j\) is a strict record and
\(0<m_j-m_{j-1}\le s_j-s_{j-1}\le p-1\).
Otherwise the maximum does not increase. Hence
\[
m_N-s_0\le(p-1)|\mathcal R_p(N)|.
\]
The pressure lower bound separately gives
\[
s_N-s_0\ge(p-\alpha)N-D.
\]
Since \(m_N\ge s_N\), combining the last two inequalities proves PS7.
No statistical independence of scales is used. The GHS upper dilation
bound is not needed for this counting lemma. \(\square\)

Let \(\mathcal A\) be any deterministic set of good scale indices and
\(A(N)=|\mathcal A\cap[1,N]|\). The exact finite-prefix consequence is
\[
\boxed{
|\mathcal A\cap\mathcal R_p(N)|
 \ge A(N)-\frac{(\alpha-1)N+D}{p-1}.
}
\tag{PS8}
\]
This is the requested matching mechanism. A count of good scales can
therefore be compared against an explicit pressure budget.

### Discrete record interpolation

At a strict record \(j\), for each \(0\le k\le j\),
\[
\frac{P(2^k h_j)}{P(h_j)}\le2^{kp}.
\]
For \(1\le s\le h_0/h_j\), let \(k=\lceil\log_2s\rceil\). Monotonicity
and the preceding inequality give
\[
\boxed{
\frac{P(s h_j)}{P(h_j)}\le2^p s^p.
}
\tag{PS9}
\]
For \(0\le s\le1\), convexity gives the separate bound
\(P(s h_j)/P(h_j)\le s\). The constant \(2^p\) records the discrete grid;
it is independent of \(j,s\) within the displayed range.

## 4. Magnetic-grid density criterion

For the grid in PS6 define the pressure mesh and the exact boundary radius
\[
a_j=P(h_j)^{1/3},\qquad
L_j=\lfloor a_j^{-1}\rfloor,\qquad
r_j=\lfloor L_j/3\rfloor.
\tag{PS10}
\]
Discard finitely many initial indices if needed so \(a_j\le1/2\) and
\(L_j\ge6\). This does not change a density.

For a fixed finite \(U\), let
\[
\mathcal A_U=\{j:u_{r_j}\le U\},\qquad
\theta_U=\limsup_{N\to\infty}
             \frac{|\mathcal A_U\cap[1,N]|}{N}.
\tag{PS11}
\]

**Theorem PS-A.** If \(\theta_U>\alpha-1\) for some \(U<\infty\), then
there is a subsequence of these same pressure meshes converging to a
nonzero non-Gaussian random tempered distribution, with all mixed
Schwartz moments converging. Define
\[
p_* = 1+\frac{\alpha-1}{\theta_U}<2.
\tag{PS12}
\]
The subsequence can be selected so its limiting field obeys
\[
\boxed{
\log\mathbb E e^{tX(f)}
\le |t|\|f\|_1+2^{p_*}|t|^{p_*}\|f\|_{p_*}^{p_*}
\qquad(t\in\mathbb R,\ f\in\mathcal S_{\mathbb R}).
}
\tag{PS13}
\]
For the actual \(\alpha=4/3\), the threshold is \(\theta_U>1/3\),
and \(p_*=1+1/(3\theta_U)\).

### Same-scale selection

For any \(p\in(p_*,2)\),
\[
\frac{\alpha-1}{p-1}<\theta_U.
\]
By the definition of limsup, infinitely many prefixes have more good
indices than the nonrecord bound PS7, by a positive linear margin.
PS8 then gives arbitrarily large indices in
\(\mathcal A_U\cap\mathcal R_p\). Only upper density is required.

Choose \(p_n\downarrow p_*\), \(p_n<2\), and choose increasing such
shared record indices \(j_n\). The mesh \(a_{j_n}\) is simultaneously
good for PS5 and a record for the pressure ratio with exponent \(p_n\).
No independent good-scale and pressure-record subsequences are
intersected after the fact.

### Noncollapse on one fixed smooth smear

Fix once and for all a real
\(\psi\in C_c^\infty(\mathbb R^3)\) with
\(0\le\psi\le1\), \(\psi=1\) on \([-2,2]^3\), and support in
\([-3,3]^3\). At a shared record set
\(Q_j=L_j^3h_j^2\chi_{L_j}\).
Because \(P(h_j)=a_j^3\) and \(a_jL_j\ge1/2\),
\[
\frac18\le
C_{\rm SB}U\sqrt{Q_j}+\frac12Q_j.
\]
Consequently
\[
Q_j\ge q_*(U):=
\left(\sqrt{C_{\rm SB}^2U^2+\frac14}
            -C_{\rm SB}U\right)^2>0.
\tag{PS14}
\]
By positivity of zero-field two-point correlations,
\[
\begin{aligned}
\operatorname{Var}X_{a_j}(\psi)
&\ge h_j^2\operatorname{Var}_{\mu}(S_{2L_j})\\
&\ge h_j^2|B_{L_j}|\chi_{L_j}
\ge 8Q_j.
\end{aligned}
\tag{PS15}
\]
The middle inequality keeps pairs
\(x\in B_{L_j}\), \(y-x\in B_{L_j}\), which lie in \(B_{2L_j}\).
Thus \(v_*(U):=8q_*(U)>0\) is an explicit lower variance on this fixed
smooth test, with no test chosen after seeing the scale.

### Limit passage

Apply pressure compactness to \(a_{j_n}\). For a fixed \(f,t\),
eventually \(h_{j_n}|t|\|f\|_\infty\le h_0\). PS9 and convexity give
\[
\begin{aligned}
\log\mathbb E e^{tX_{a_{j_n}}(f)}
&\le a_{j_n}^3\sum_x
 \left(|t f(a_{j_n}x)|
       +2^{p_n}|t f(a_{j_n}x)|^{p_n}\right).
\end{aligned}
\tag{PS16}
\]
The Riemann sums converge to the right side of PS13. The varying
exponents stay in a compact subinterval of \((1,2)\), the source is
bounded, and Schwartz tails give an integrable envelope. Uniform
exponential integrability from PS4 allows the left side to pass to the
limiting Laplace transform. The same subsequence works for the entire
random field and all fixed tests.

Mixed-moment convergence and PS15 give
\(\operatorname{Var}X(\psi)\ge v_*(U)>0\). Since \(p_*<2\), PS13
cannot be the Laplace transform of a centered Gaussian of this positive
variance. This proves Theorem PS-A.

The endpoint \(p_*\) is attained only after the diagonal selection.
The theorem does not assert that infinitely many strict
\(p_*\)-records themselves satisfy the boundary bound.

## 5. Spatial dyadic criterion

This formulation was developed jointly with the root research thread.
It puts the good-scale count on a prescribed geometric sequence of
radii rather than on a pressure-dependent magnetic grid.

Fix \(a_0>0\) small enough that
\(h_0=P^{-1}(a_0^3)\) lies in PS1's small-field interval, and set
\[
a_j=a_0\,2^{-j},\qquad
h_j=P^{-1}(a_j^3),\qquad
L_j=\lfloor a_j^{-1}\rfloor,\qquad
r_j=\lfloor L_j/3\rfloor.
\tag{PS17}
\]
One can take \(a_0=2^{-j_0}\), in which case \(L_j=2^{j+j_0}\)
exactly. The starting index is harmless.

Define \(F_j^{(p)}\), strict records and \(D\) exactly as in PS6, now
on this grid. The exact pressure identity
\(P(h_{j-1})=8P(h_j)\) and convexity imply
\(h_{j-1}/h_j\le8\). Therefore
\[
s_j-s_{j-1}
=-3+p\log_2(h_{j-1}/h_j)\le3(p-1).
\]
Also PS1 in its general-\(\alpha\) form gives
\[
s_N-s_0
\ge3(p/\alpha-1)N-\frac p\alpha D.
\]
Repeating the running-maximum proof yields
\[
\boxed{
N-|\mathcal R_p(N)|
 \le\frac{p(\alpha-1)}{\alpha(p-1)}\,N
       +\frac{pD}{3\alpha(p-1)}.
}
\tag{PS18}
\]
At \(\alpha=4/3\) this is
\[
\boxed{
|\mathcal A_U\cap\mathcal R_p(N)|
 \ge A_U(N)-\frac{p(N+D)}{4(p-1)}.
}
\tag{PS19}
\]

The interpolation constant can be kept at \(8\), rather than \(8^p\).
At a record \(j\), for
\(1\le s\le h_0/h_j\), either \(s h_j\) is a grid point or it lies
between consecutive points \(h_i\le s h_j<h_{i-1}\), \(1\le i\le j\).
In the latter case
\[
P(s h_j)\le P(h_{i-1})=8P(h_i)
\le8\left(\frac{h_i}{h_j}\right)^pP(h_j)
\le8s^pP(h_j).
\tag{PS20}
\]
The grid-point case is bounded without the factor \(8\).

**Theorem PS-B.** On the grid PS17, suppose
\[
\theta_U:=\limsup_{N\to\infty} A_U(N)/N>\frac12
\tag{PS21}
\]
for a fixed finite \(U\). Then there is a subsequence with all the
noncollapse and mixed-moment conclusions of Theorem PS-A, and
\[
\boxed{
\log\mathbb E e^{tX(f)}
\le |t|\|f\|_1+8|t|^{p_*}\|f\|_{p_*}^{p_*},
\qquad
p_*=\frac{4\theta_U}{4\theta_U-1}<2.
}
\tag{PS22}
\]
The proof is the same diagonal shared-record selection, using PS19
for \(p>p_*\), followed by PS14--PS16 with PS20.

For the general exponent \(\alpha\), the spatial threshold and endpoint
are
\[
\theta_U>\frac{2(\alpha-1)}{\alpha},\qquad
p_*=\frac{\alpha\theta_U}{\alpha\theta_U-\alpha+1}.
\]
The density threshold is strict. No conclusion at density exactly
\(1/2\) on the spatial grid, or exactly \(1/3\) on the magnetic grid,
is claimed.

The two density hypotheses are distinct. The pressure mesh can distort
the logarithmic magnetic grid, so a statement about density on one grid
must not be silently transferred to the other.

## 6. Averaged boundary budget and FK formulation

Let \(\phi:[0,\infty)\to[0,\infty)\) be increasing and unbounded.
Either density theorem applies if, on its own grid,
\[
\liminf_{N\to\infty}\frac1N
               \sum_{j=1}^N \phi(u_{r_j})<\infty.
\tag{PS23}
\]
Indeed, along some infinite sequence of prefixes the average is at most
a fixed \(C\). For any fixed \(U\) with \(\phi(U)>0\),
\[
\frac{A_U(N)}N
\ge1-\frac{C}{\phi(U)}
\]
on those prefixes. Taking \(U\) large enough gives an upper density
strictly exceeding \(1/2\), and therefore also \(1/3\).
The function can be \(\log(1+u)\), any positive power \(u^\varepsilon\),
or a slower increasing unbounded cost. No bound at every radius is used.
An average proved only along an unrelated subsequence of indices does
not suffice unless it yields the displayed prefix liminf.

A geometric version keeps the ordinary outer-plus FK measure.
Let \(W_R\) be the actual physical-edge boundary-connected mass in
\(B_R\) for the plus box \(B_{2R}\). SB14 gives
\[
\mathbb E W_R=\nu_R(S_R),\qquad
\operatorname{Var}(W_R)\le V_R.
\]
For fixed \(K<\infty,\ \varepsilon>0\), define a good index by
\[
\mathbb P_{\rm FK}
       \{W_{r_j}\le K\sqrt{V_{r_j}}\}\ge\varepsilon.
\tag{PS24}
\]
Cantelli gives at every such index
\[
u_{r_j}\le K+\sqrt{(1-\varepsilon)/\varepsilon}.
\tag{PS25}
\]
Thus upper density greater than \(1/3\) of PS24 on the magnetic grid,
or greater than \(1/2\) on the spatial grid, suffices. The event is
a lower quantile of the boundary mass. It need not be the no-entry
event \(W_{r_j}=0\), and it is not evaluated with an added inner
fixed-plus shell.

The projected Fisher length in SB23 can likewise be used to pay PS23:
if \(\mathcal L_R=\int_0^\infty\sqrt{I_R(t)}\,dt\), then
\(u_R\le\sqrt2\,\mathcal L_R\). An averaged bound on
\(\log(1+\mathcal L_{r_j})\) therefore suffices, without a pointwise
Fisher-length bound. This is a sufficient interface only; no such
averaged length estimate is proved here.

## 7. Strict fourth cumulant and contact scope

Both theorems have an envelope of the form
\[
K_f(t):=\log\mathbb E e^{tX(f)}
\le A_f|t|+B_f|t|^{p_*},\qquad p_*<2.
\tag{PS26}
\]
For the fixed \(\psi\) from PS15, set \(v=\operatorname{Var}X(\psi)\).
The finite-mesh nonnegative-source Lee--Yang inequality used in RS16
of pressure-record-selection passes by the already adopted exponential
and moment convergence:
\[
K_\psi(t)\ge\frac12 vt^2+\frac1{24}\kappa_4(X(\psi))t^4.
\tag{PS27}
\]
Choose
\[
T\ge
\max\left\{1,\frac{8A_\psi}{v_*},
                  \left(\frac{8B_\psi}{v_*}\right)^{1/(2-p_*)}
    \right\}.
\]
Then PS26 is at most \(v_*T^2/4\). Combining with PS27 gives
\[
\boxed{
-\kappa_4(X(\psi))\ge\frac{6v}{T^2}
                         \ge\frac{6v_*}{T^2}>0.
}
\tag{PS28}
\]
This quantitative conclusion needs the Lee--Yang inequality in addition
to the non-Gaussianity proof. No continuum zero product is assumed.

The same subquadratic envelope supplies the small-support diagnostic
used in the earlier record note. For a nonzero compact smooth \(f\), put
\(f_\delta(x)=\delta^{-3/2}f(x/\delta)\). Then
\[
\|f_\delta\|_1=\delta^{3/2}\|f\|_1,\qquad
\|f_\delta\|_{p_*}^{p_*}
 =\delta^{3-3p_*/2}\|f\|_{p_*}^{p_*}.
\]
Since \(p_*<2\), symmetry and \(\cosh z\ge1+z^2/2\) give
\[
\operatorname{Var}X(f_\delta)
\le2\left[
 \exp\{A_f\delta^{3/2}
        +B_f\delta^{3-3p_*/2}\}-1\right]\longrightarrow0.
\tag{PS29}
\]
If one adopts the earlier covariance decomposition
\(C=c_{\rm ct}\delta_0+C_0(x)\,dx\), with \(C_0\) locally integrable,
the left side tends to \(c_{\rm ct}\|f\|_2^2\); hence
\(c_{\rm ct}=0\). The decomposition is an explicitly separate input.
Claims about removal of every higher contact term, smooth separated
correlators, rotations, clustering or OS reconstruction retain all
additional hypotheses of the source documents and are not supplied
by PS29 alone.

## 8. Obstruction and next estimate

The unconditional contribution is the discrete finite-prefix form
PS7--PS9 and PS18--PS20 of the existing continuous record-occupation
mechanism MS7--MS18. The conditional contribution is that sufficiently
many good boundary scales in upper density,
or an averaged unbounded boundary cost, can be matched to those
records without an extra alignment assumption.

A useful contrapositive is now available. If there exists no nonzero
non-Gaussian subsequential law of the pressure-normalized field, then
for every fixed \(U\),
\[
\limsup_N A_U(N)/N\le1/3
\]
on the magnetic grid, and at most \(1/2\) on the spatial grid.
Thus the boundary-dominated alternative has to occupy a definite
fraction of logarithmic scales at every finite threshold \(U\).
This does not prove that the alternative is impossible.

The next concrete target can be taken as a finite constant \(C\) with
\[
\liminf_{N\to\infty}\frac1N
 \sum_{j=1}^N
 \log\!\left(1+
 \frac{\nu_{r_j}(S_{r_j})}
      {\sqrt{\operatorname{Var}_{\mu}(S_{r_j})}}\right)\le C,
\quad r_j=\lfloor 2^{j+j_0}/3\rfloor.
\tag{PS30}
\]
PS30 concerns deterministic original-model means and variances.
It may be attacked by an actual annulus decomposition, but its proof
cannot assume independent annuli or uniformity over induced boundary
partitions without paying those statements. A pointwise polynomially
growing bound on \(u_R\) does not pay PS30: on dyadic radii its logarithm
can have a growing Cesàro mean. Similarly, mere existence of infinitely
many good radii does not supply the density premise.

The thermodynamic sharpness of the source envelope does not bypass
this estimate. It takes box size to infinity at a fixed field; it
does not localize the pressure into a box of size \(P(h)^{-1/3}\)
while \(h\downarrow0\). Exchanging those limits would assume the
finite-size information sought here.

No value of \(\Delta_\sigma\), pure-power normalization, whole-sequence
uniqueness or special conformal covariance is inferred from a source
growth exponent \(p_*\). The latter is an envelope for a selected
tangent. The target in input/problem.md is not solved.

## Source ledger

* Duminil-Copin--Tassion,
  [A new proof of the sharpness of the phase transition for Bernoulli
  percolation and the Ising model](https://arxiv.org/html/1502.03050v3),
  Proposition 2.3 and Section 2.6: the small-field lower bound
  \(M(h)\ge c_0h^{1/3}\). Integration gives PS1. The source convention
  is the direct dimensionless magnetic field; its current convention
  is \(J_{x,g}=h/\beta\).
* [source-growth.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md),
  at baseline 9ff7506: SG1 and pressure-inverse tightness, mixed moments
  and fixed-source exponential integrability.
* [scalar-boundary-entropy.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/scalar-boundary-entropy.md),
  at baseline 9ff7506: SB3--SB6 for the exact pressure bridge,
  SB14--SB16 for the actual FK quantile conversion, SB23 for the
  projected Fisher-length comparison.
* [pressure-record-selection.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-record-selection.md),
  at baseline 9ff7506: the earlier unrestricted record construction;
  RS16 for the finite-mesh Lee--Yang lower Taylor inequality and
  Section 6 for the separate frozen covariance-decomposition scope.
* [magnetic-scale.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/magnetic-scale.md),
  at baseline 9ff7506: MS7--MS18 already establish the continuous
  magnetic and spatial running-record occupation formulas; MS19 gives
  their conditional intersection with a lower-density noncollapse set.
  That prior mechanism is explicitly credited. The discrete counts,
  upper-density boundary matching, optimized endpoint selection and
  averaged boundary-cost condition are derived here.
* PS7--PS9 and the discrete density selection are derived in this note.
  The spatial-grid extension PS18--PS22 was developed jointly with
  the root research thread in this session. No external originality
  or independent-verification claim is made.

