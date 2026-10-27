# Bond response, gradient defects, and the pressure boundary cost

Date: 2026-10-27. Forward continuation from main
9935bd98d1aa26489af94be5e428729115ac0a9b. The complete ENTRY.md was
read. This note records new derivations, not an independent audit or
a literature-priority claim.

The explicit magnetic resolvent contribution to a nearest-neighbor
bond response is O(P(h)), although its single-site contribution can
be O(sqrt(P(h))). The bond response therefore separates a small
explicit gradient term from a positive short-distance collective
term. There is also a paid logarithmically divergent collective
budget along the actual temperature path approaching criticality.

Neither statement supplies an upper bound for the collective term
in the weakened-edge systems occurring when a box is cut out. The
exact finite-volume cutting identity below keeps those systems
explicit and identifies a sufficient interface estimate at the
pressure length. No pressure noncollapse or conformal limit is
claimed.

## 1. Inputs and conventions

The Hamiltonian has exponent
beta sum_(undirected nearest-neighbor bonds) sigma_x sigma_y
plus h sum_x sigma_x. Write P_beta(h)=p_beta(h)-p_beta(0), and use
P, M, G, C_h for beta=beta_c. All zero-field states at beta<=beta_c
are the original free-state limits; critical uniqueness and
continuity are the inputs already used in this unit.

Ordinary GKS/GHS are sufficient for the bond pressure identities
and their signs. Whenever this note splits a covariance loss into
positive explicit and collective operators, it adopts the same
Phase 1 signed covariance comparison as
[magnetic-scale.md](magnetic-scale.md), MS20--MS29, and
[collective-response.md](collective-response.md). That stronger
input is kept distinct from public entrywise GHS.

The homogeneous zero-field infrared bound is used uniformly on a
fixed interval beta in [beta_0,beta_c], beta_0>0. A primary source
is Froehlich--Simon--Spencer,
[Infrared Bounds, Phase Transitions and Continuous Symmetry Breaking](https://math.caltech.edu/SimonPapers/65.pdf),
Theorems 2.1--2.3 and Corollary 2.5. Their coupling-dependent
constant is proportional to beta^(-1). The stated theorem and
infinite periodic-state passage were read for this extension of
the already used critical infrared input. No infrared theorem
for spatially weakened couplings is imported.

The actual lower bound P(h)>=c h^(4/3) and the unboundedness of
P(h)/h^(4/3) along the endpoint records are the existing results
of [source-growth.md](source-growth.md) and
[current-pressure.md](current-pressure.md), respectively. The
second is used only in the microscopic lower-bound corollary
after (BR8).

## 2. A homogeneous bond sees an O(P) explicit contribution

For a coordinate nearest-neighbor vector e put q_e=delta_0-delta_e
and define the actual energy response

\[
E_e(h)=\langle\sigma_0\sigma_e\rangle_h-G(e).
\]

Since C_h(0)=1-M(h)^2 and the homogeneous means at the two sites
agree, the exact identity is

\[
\boxed{
E_e(h)=\frac12\langle q_e,(G-C_h)q_e\rangle.
}
\tag{BR1}
\]

GKS and GHS also give 0<=E_e(h)<=M(h)^2. Write, exactly as in
MS28--MS29,

\[
D_h=G-(G^{-1}+d(h)I)^{-1},\qquad
B_h=(G^{-1}+d(h)I)^{-1}-C_h,\qquad D_h,B_h\succeq0,
\]
\[
A_e(h)=\frac12\langle q_e,D_hq_e\rangle,\qquad
K_e(h)=\frac12\langle q_e,B_hq_e\rangle.
\tag{BR2}
\]

Thus E_e=A_e+K_e, with both terms nonnegative under the stated
signed-comparison adoption. In normalized Brillouin-zone measure,

\[
A_e(h)=\int(1-\cos k_e)
\frac{d(h)g(k)^2}{1+d(h)g(k)}\,\frac{dk}{(2\pi)^3}.
\]

The actual infrared bound g(k)<=A_IR/epsilon(k), where
epsilon(k)=2 sum_j(1-cos k_j), implies
(1-cos k_e)g(k)<=A_IR/2. Since integral g=1,

\[
\boxed{
0\le A_e(h)\le\frac{A_{\rm IR}}2\,d(h)
\le\frac{A_{\rm IR}P(h)}{1-M(h)^2}
=O(P(h)).
}
\tag{BR3}
\]

This is a microscopic gradient estimate in the actual homogeneous
model. In particular A_e(b(a))=O(a^3). It does not yet bound the
gradient resolvent terms in the spatially weakened graphs used
by a cutting interpolation.

### A microscopic lower bound for the collective term

Let r_h=B_h(0). By MS29 and the infrared integral estimate,

\[
r_h=M(h)^2-D_h(0),\qquad
0\le D_h(0)\le C\sqrt{P(h)}.
\tag{BR4}
\]

The positive convolution operator B_h has a nonnegative spectral
density b_h(k) with 0<=b_h(k)<=g(k)<=C/|k|^2. Hence for 0<rho<=1,

\[
\int_{|k|\le\rho} b_h(k)\,\frac{dk}{(2\pi)^3}\le C\rho.
\tag{BR5}
\]

Choose rho to be a sufficiently small fixed multiple of r_h.
At least r_h/2 of the spectral mass then lies outside this ball.
Since epsilon(k)>=c|k|^2 on the Brillouin zone and cubic symmetry
makes the three coordinate bond forms equal,

\[
3K_e(h)=\frac12\int\varepsilon(k)b_h(k)\,\frac{dk}{(2\pi)^3}
\ge c r_h^3.
\]

Consequently

\[
\boxed{
K_e(h)\ge c\,[M(h)^2-C\sqrt{P(h)}]_+^3.
}
\tag{BR6}
\]

Set A(h)=P(h)/h^(4/3), retaining the pressure notation of the
earlier record notes. Convexity gives M(h)>=P(h)/h, so

\[
\frac{M(h)^2}{\sqrt{P(h)}}
\ge\frac{P(h)^{3/2}}{h^2}=A(h)^{3/2}.
\tag{BR7}
\]

At every actual field with A(h) above a fixed sufficiently large
constant, (BR4)--(BR7) therefore imply

\[
r_h\ge\tfrac12M(h)^2,\qquad K_e(h)\ge cM(h)^6.
\tag{BR8}
\]

The previously established endpoint records supply arbitrarily
small such fields. This is a lower bound on a microscopic bond
observable, with its vanishing scale explicitly retained. It is
not a lower bound on B_h tested at a fixed continuum support.

## 3. A thermal collective budget that cannot stay O(P)

For beta in [beta_0,beta_c], repeat (BR1)--(BR3) with that
homogeneous model. Denote the resulting bond quantities by
E_(beta,e), A_(beta,e), K_(beta,e). The finite-graph inverse
identity applies at each beta, and the thermodynamic
parallel-sum passage in MS22--MS25 applies with the same
parameter held fixed. Therefore

\[
E_{\beta,e}(h)=A_{\beta,e}(h)+K_{\beta,e}(h),\qquad
0\le A_{\beta,e}(h)\le C_{\beta_0}P_\beta(h)
\tag{BR9}
\]

for all small h, uniformly over beta in this fixed interval.
Indeed M_beta(h)<=M_(beta_c)(h)->0, and the homogeneous infrared
constant is uniform for beta>=beta_0.

Holding the dimensionless field h fixed, the actual pressure has
thermal derivative

\[
\partial_\beta P_\beta(h)=3E_{\beta,e}(h).
\tag{BR10}
\]

There are three unoriented nearest-neighbor bonds per site.
One may obtain (BR10) from finite periodic pressures and
uniqueness, or use it at almost every beta and then integrate.
The pressures are Lipschitz in beta on finite intervals. Also
P_beta(h)>=log cosh(h)>0 for h>0 by GKS, so log P_beta(h) is
absolutely continuous at each fixed positive h. Thus

\[
\boxed{
3\int_{\beta_0}^{\beta_c}
\frac{E_{\beta,e}(h)}{P_\beta(h)}\,d\beta
=\log\frac{P_{\beta_c}(h)}{P_{\beta_0}(h)}.
}
\tag{BR11}
\]

Choose beta_0>0 so small that 6 tanh(beta_0)<1. The elementary
high-temperature path expansion bounds the zero-field
susceptibility by sum_(n>=0)(6 tanh beta_0)^n. GHS then gives
P_(beta_0)(h)<=C h^2. Combining this with the already paid
P_(beta_c)(h)>=c h^(4/3) yields the entirely scalar conclusion

\[
3\int_{\beta_0}^{\beta_c}
\frac{E_{\beta,e}(h)}{P_\beta(h)}\,d\beta
\ge \frac23\log\frac1h-C.
\tag{BR12}
\]

The normalized explicit contribution in (BR9) has bounded
integral. Subtracting it proves

\[
\boxed{
\int_{\beta_0}^{\beta_c}
\frac{K_{\beta,e}(h)}{P_\beta(h)}\,d\beta
\ge \frac29\log\frac1h-C_{\beta_0}.
}
\tag{BR13}
\]

The scalar identity (BR11)--(BR12) needs no signed covariance
adoption. The nonnegative collective decomposition and the
subtraction leading to (BR13) retain that adoption.

Thus an O(P_beta(h)) bound for the short-distance collective
bond term with an integrable, h-independent coefficient
throughout this temperature interval is impossible. Its
normalized thermal integral must grow at least logarithmically.
This proves a need for a nontrivial collective contribution in
the actual near-critical family; it is stronger than simply
leaving that term unnamed.

There is no inference here of a uniform lower bound at the
single endpoint beta=beta_c. The large contribution can occur
in a shrinking temperature region below beta_c. Nor does
(BR13) transfer the contribution to the periodic weakened-plane
graphs in the next section.

## 4. What the exact cutting interpolation actually requires

Use a periodic torus with side NL, N>=3, tiled into N^3 cubes
of side L. Let C_(N,L) be its 3N^3L^2 bonds crossing between
tiles. Keep the other couplings at beta_c and give all these
crossing bonds coupling s beta_c, 0<=s<=1. Put a uniform field
h on every spin.

Let G_(N,L,s), C_(N,L,s,h), and m_i(s,h) be its zero-field
covariance, positive-field covariance, and site means. For a
crossing bond e={x,y}, reflection in its crossing plane
preserves this graph and exchanges x,y. Thus m_x=m_y, and

\[
E_{N,L,s,e}(h)
:=\langle\sigma_x\sigma_y\rangle_{s,h}
-\langle\sigma_x\sigma_y\rangle_{s,0}
=\frac12\langle q_e,(G_{N,L,s}-C_{N,L,s,h})q_e\rangle.
\tag{BR14}
\]

For a general edge without that symmetry the right side equals
E_e+(m_x-m_y)^2/2. The mean-difference term is not silently
discarded when the geometry is changed.

The finite-graph magnetic inverse identity gives

\[
C_{N,L,s,h}^{-1}
=G_{N,L,s}^{-1}+\mathcal D_{N,L,s,h}
{}+\mathcal R_{N,L,s,h},\qquad
\mathcal R_{N,L,s,h}\succeq0,
\]
\[
(\mathcal D_{N,L,s,h})_{ii}
=\int_0^h\frac{2m_i(s,u)}{1-m_i(s,u)^2}\,du.
\tag{BR15}
\]

Define its two actual positive covariance losses

\[
\begin{aligned}
D_{N,L,s,h}
&=G_{N,L,s}
-(G_{N,L,s}^{-1}+\mathcal D_{N,L,s,h})^{-1},\\
B_{N,L,s,h}
&=(G_{N,L,s}^{-1}+\mathcal D_{N,L,s,h})^{-1}
-C_{N,L,s,h},
\end{aligned}
\]
\[
A_{N,L,s,e}(h)=\tfrac12\langle q_e,D_{N,L,s,h}q_e\rangle,
\qquad
K_{N,L,s,e}(h)=\tfrac12\langle q_e,B_{N,L,s,h}q_e\rangle.
\tag{BR16}
\]

For each N,L define the averaged explicit and collective
interface responses

\[
\mathscr A_{N,L}(h)=
\frac{1}{3N^3L^2}\int_0^1
\sum_{e\in C_{N,L}}A_{N,L,s,e}(h)\,ds,
\]
\[
\mathscr K_{N,L}(h)=
\frac{1}{3N^3L^2}\int_0^1
\sum_{e\in C_{N,L}}K_{N,L,s,e}(h)\,ds.
\tag{BR17}
\]

These are positive quantities on the actual finite
interpolation graphs, not the homogeneous endpoint quantities
in (BR2). If P_N^per(h) is the full torus pressure increment
per site and F_(B_L)^free(h) the isolated free-box log partition
ratio, differentiation in s gives the exact identity

\[
\boxed{
P_N^{\rm per}(h)-\frac{F_{B_L}^{\rm free}(h)}{L^3}
=\frac{3\beta_c}{L}
\big[\mathscr A_{N,L}(h)+\mathscr K_{N,L}(h)\big].
}
\tag{BR18}
\]

The sum on the right has a thermodynamic limit, since the
left side does. No separate convergence of its two terms is
needed below. Let overlines denote their individual limsups
as N tends to infinity. Adding exterior bonds increases a
positive-source partition ratio, so the actual-state box
pressure satisfies

\[
\boxed{
0\le P(h)-\frac{F_{B_L}(h)}{L^3}
\le \frac{3\beta_c}{L}
\big[\overline{\mathscr A}_L(h)
{}+\overline{\mathscr K}_L(h)\big].
}
\tag{BR19}
\]

LP3 corresponds to bounding each sum in (BR18) together by
M(h)^2 after the thermodynamic passage. Equation (BR19)
retains the particular gradient response discarded in that
estimate.

### A separate zero-field gradient condition for the explicit part

GKS gives m_i(s,u)<=M_N^per(u), hence
mathcal D_(N,L,s,h)<=d_N^per(h) I. The elementary resolvent
identity then gives

\[
D_{N,L,s,h}
\preceq G_{N,L,s}\mathcal D_{N,L,s,h}G_{N,L,s}
\preceq d_N^{\rm per}(h)G_{N,L,s}^2.
\]

Define the zero-field, weakened-graph gradient budget

\[
\mathscr V_{N,L}
=\frac{1}{3N^3L^2}\int_0^1
\sum_{e\in C_{N,L}}
\|G_{N,L,s}q_e\|_2^2\,ds,\qquad
\overline{\mathscr V}_L=\limsup_{N\to\infty}\mathscr V_{N,L}.
\tag{BR20}
\]

Then, for each fixed h,L,

\[
\mathscr A_{N,L}(h)
\le\frac{d_N^{\rm per}(h)}2\mathscr V_{N,L},
\qquad
\overline{\mathscr A}_L(h)
\le\frac{d(h)}2\overline{\mathscr V}_L.
\tag{BR21}
\]

The thermodynamic limit of d_N^per is the one already paid
in MS20. All inverses and norms before that passage are on
finite graphs.

A sufficient condition for this explicit contribution to be
negligible relative to the bulk pressure in large boxes is

\[
\overline{\mathscr V}_L=o(L)\qquad(L\to\infty).
\tag{BR22}
\]

This condition concerns only zero-field gradient correlations
along the weakened interfaces. Uniform boundedness would be
stronger than necessary. The homogeneous endpoint bound
(BR3) does not prove (BR22); no full-lattice Fourier multiplier
has been assigned to the weakened covariance.

### A short-distance interface estimate that would pay noncollapse

Here is a precise sufficient target, with its useful scale.
Suppose (BR22) holds and there is a constant C_* such that,
for all small h and every L>=P(h)^(-1/3),

\[
\boxed{
\overline{\mathscr K}_L(h)\le C_*P(h)^{2/3}.
}
\tag{BR23}
\]

Take L=ceil(r P(h)^(-1/3)) with a fixed sufficiently large r.
Using d(h)=O(P(h)), (BR19)--(BR23) give

\[
0\le
1-\frac{F_{B_L}(h)}{L^3P(h)}
\le O\!\left(\frac{\overline{\mathscr V}_L}{L}\right)
{}+\frac{3\beta_c C_*}{L P(h)^{1/3}}
\le o(1)+\frac{3\beta_c C_*}{r}.
\tag{BR24}
\]

Choose r first so that the last fixed term is below 1/4.
Eventually F_(B_L)(h)>=L^3P(h)/2. Directional GHS therefore
implies the actual variance lower bound

\[
h^2\operatorname{Var}_\mu S_{B_L}
\ge 2F_{B_L}(h)\ge L^3P(h).
\tag{BR25}
\]

At h=b(a), this is a positive lower bound at a fixed physical
box of side r. A fixed nonnegative smooth bump dominating
that box inherits it by nonnegative zero-field covariances.
Thus (BR22)--(BR23) would pay pressure-family noncollapse on
all small meshes, without presupposing a variance amplitude.

Both conditions remain unproved here. They are spatial
interface estimates involving zero-field gradient rows and
positive magnetic collective bond responses in specified
weakened graphs. They are not asserted to follow from the
homogeneous O(P) estimate or from the thermal lower budget.

## 5. Why one cannot simply substitute the homogeneous bond energy

There is an exact, elementary warning already on the actual
finite graphs. Keep every coupling except one bond J fixed,
and let r_h(J)=<sigma_x sigma_y>_(J,h), r_0(J) its zero-field
value, and E(J)=r_h(J)-r_0(J). Since the bond variable squares
to one,

\[
r_h'(J)=1-r_h(J)^2,\qquad
E'(J)=-[r_h(J)+r_0(J)]E(J).
\tag{BR26}
\]

Thus decreasing that bond increases its own field energy
response. For 0<=J<=beta_c,

\[
E(\beta_c)\le E(J)\le e^{2\beta_c}E(\beta_c),
\qquad
\beta_c E(\beta_c)\le\int_0^{\beta_c}E(J)\,dJ
\le\beta_c e^{2\beta_c}E(\beta_c).
\tag{BR27}
\]

The bounded comparison is useful when just that one bond is
changed and all the others are held fixed. It supplies no
uniform comparison of E for graphs in which all the other
interface bonds have also been weakened. GKS increases the
two pair expectations separately; it does not order their
difference in (BR14), nor the corresponding collective
operators.

The completed conclusions are therefore:

* The actual homogeneous bond response splits into an O(P)
  explicit gradient part and a positive collective part.
* The collective microscopic gradient has the lower bounds
  (BR6)--(BR8), and its normalized temperature integral has
  the unavoidable logarithmic growth (BR13).
* The exact finite-volume cutting identity is (BR18).
  The sufficient pressure-scale interface estimates are
  (BR22)--(BR23), with the implication (BR24)--(BR25).

The remaining upper-bound problem is genuinely on the weakened
interfaces. A critical homogeneous gradient estimate alone
does not pay it. The original full-mesh conformal-limit problem
remains open.
