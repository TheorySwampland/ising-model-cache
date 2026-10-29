# Infinite-volume spatial hardening and fixed-profile infrared comparison

Date: 2026-10-28 (America/Los_Angeles). Status: author exploration with
complete derivations and identified published inputs; not independently
reviewed. The model in this note has site-dependent quartic strengths.
It is not the homogeneous critical soft-spin model, and the original
conformal-limit problem is not solved.

**Fifth-batch continuation.** [fixed-profile-field-limit.md](fixed-profile-field-limit.md) extends the broad-source comparison here to full Schwartz fields and all moments, proves uniqueness for the explicit profile within a stated polynomial-growth Gibbs class, and identifies inherited translation symmetry, reflection positivity and clustering of common subsequential limits. The profile is still spatially inhomogeneous; these results do not identify a homogeneous fixed-strength Wilson–Fisher field.

The new conclusions are:

1. A canonical free infinite-volume Gibbs law exists, with all local
   moments, for the inhomogeneous quartic family considered here. Its
   construction does not assume uniqueness of other Gibbs states.
2. The exact FK comparison admits the spatial edge errors
   $O(g_x^{-1}+g_y^{-1})$, rather than a uniform worst-site error.
3. A small weighted potential of these errors transfers normalized
   nonnegative observables uniformly over their support and scale.
4. If that potential has vanishing tails, one fixed inhomogeneous
   soft-spin law has the same asymptotic normalized broad-observable
   moments and subsequential distributions as critical Ising. The
   hardening profile need not change with the observation scale.

A concrete example is
$g_x=L(1+|x|_\infty)^\alpha$, with $\alpha>2$ and fixed sufficiently
large $L$. Every site can remain soft. The stiffness increasing at spatial
infinity is essential to the argument.

## 1. Model and statement of the interfaces

Write $\beta_I=\beta_c^{\rm Ising}$ and let $\mu_I$ be the specified
infinite-volume free critical nearest-neighbor Ising state on
$\mathbb Z^3$. Its covariance is denoted

\[
 G_I(x,y)=E_{\mu_I}s_xs_y,\qquad
 V_I(w)=\sum_{x,y}w_xw_yG_I(x,y).
 \tag{IH1}
\]

Choose $g_x\in[g_{\min},\infty]$, with $g_{\min}>0$. A finite value means
the even one-site law

\[
 \rho_x(d\phi)=Z_x^{-1}
              e^{-g_x(\phi^2-1)^2}\,d\phi.
 \tag{IH2}
\]

The value $g_x=\infty$ means the symmetric law on $\{-1,1\}$. Put

\[
 \tau_x=g_x^{-1},\quad \infty^{-1}=0,\qquad
 a_x=\tau_x+\sum_{y\sim x}\tau_y.
 \tag{IH3}
\]

For a finite set $\Lambda$, take free boundaries and density proportional
to

\[
 \exp\!\left\{\beta_I
       \sum_{\{x,y\}\subset\Lambda:\,x\sim y}\phi_x\phi_y\right\}
 \prod_{x\in\Lambda}\rho_x(d\phi_x).
 \tag{IH4}
\]

Every edge is counted once. The infinite-volume free law constructed in
Section 2 will be written $\mu_\tau^{\rm f}$. The interaction strength is
$\beta_I$ throughout; we do not identify a critical parameter for this
inhomogeneous family.

The spatial control quantities are

\[
 \mathcal K(\tau)
 =\sup_z\sum_xG_I(z,x)a_x,\qquad
 \mathcal K_{>L}(\tau)
 =\sup_z\sum_{|x|_\infty>L}G_I(z,x)a_x.
 \tag{IH5}
\]

They may be infinite. There are fixed constants $C_0,g_0$ such that the
main comparisons below apply if

\[
 g_{\min}\ge g_0,\qquad C_0\mathcal K(\tau)\le\frac14.
 \tag{IH6}
\]

Increasing the constants to include the degree-two radial estimates is
understood. The fixed-profile infrared statement additionally assumes

\[
 \mathcal K_{>L}(\tau)\longrightarrow0\quad(L\to\infty).
 \tag{IH7}
\]

The diagonal $G_I(x,x)=1$ shows that IH7 implies
$\sup_{|x|>L}\tau_x\to0$. The conclusions and proofs below distinguish
smallness IH6 from the tail property IH7.

## 2. Construction of the inhomogeneous free state

This section works more generally on a locally finite graph of bounded
degree $D$, with $0\le J_{xy}\le B$, arbitrary site parameters
$g_x\ge g_{\min}>0$, and any mixture of hard sites. No smallness of
$\mathcal K$ is required for existence.

### 2.1 Uniform local moments

For every integer $p\ge1$, finite free volumes satisfy

\[
 \sup_{\Lambda,x\in\Lambda}
 E_\Lambda|\phi_x|^{2p}
 \le
 \left(1+\frac{2p-1+DB}{4g_{\min}}\right)^p.
 \tag{IH8}
\]

Here is a derivation retaining the site-dependent stiffness. Let
$M=\max_xE_\Lambda|\phi_x|^{2p}$. If a maximizing site is hard, $M=1$
and the assertion follows. Otherwise choose a soft maximizing site $x$.
Integration by parts, quartic tail domination, and Hölder give

\[
 4g_x E\phi_x^{2p+2}
 =4g_xE\phi_x^{2p}
 +(2p-1)E\phi_x^{2p-2}
 +\sum_{y\sim x}J_{xy}E\phi_x^{2p-1}\phi_y
 \le (4g_x+DB)M+(2p-1)M^{1-1/p}.
 \tag{IH9}
\]

Jensen gives $E\phi_x^{2p+2}\ge M^{1+1/p}$. With $t=M^{1/p}$,
IH9 becomes
$4g_xt(t-1)\le DB\,t+2p-1$.
For $t\ge1$, divide by $t$ and use $g_x\ge g_{\min}$ to obtain IH8.
The case $t<1$ is immediate.

The growth in IH8 implies a uniform bound
$E_\Lambda e^{c\phi_x^2}\le C$ for some $c>0$ depending only on
$g_{\min},D,B$. Indeed, expand the exponential and use
$[1+C'p]^p/p!\le C''(C'''e)^p$. Hölder then gives a uniform exponential
quadratic bound on every fixed finite set of coordinates.

### 2.2 Monotonicity and uniqueness of the free-volume limit

GKS applies with different even one-site laws at different vertices.
For clarity, its part needed here can be seen directly. In two replicas
$\phi,\psi$, set
$u=(\phi+\psi)/2$ and $v=(\phi-\psi)/2$ site by site. The product of the
two copies of each even one-site law is separately invariant under
$u\mapsto-u$ and $v\mapsto-v$. Its mixed monomial integrals are therefore
zero if an exponent is odd and nonnegative otherwise. The replicated
interaction is
$2\sum J_{xy}(u_xu_y+v_xv_y)$.
Expanding its exponential and the two monomial differences in the
standard covariance identity gives only nonnegative coefficients and
these nonnegative one-site integrals. Quartic domination justifies the
finite-volume integrations. This proves nonnegative covariances of spin
monomials; the first GKS inequality follows from the single-replica
expansion.

Embed a smaller free graph into a larger one with zero new couplings,
then turn on the additional nonnegative edges. Every local monomial
expectation is nondecreasing, because its edge derivative is a
nonnegative monomial covariance. It is bounded by IH8 and Hölder.
Consequently all local monomial expectations have a common directed
limit as the finite volume exhausts the graph.

IH8 gives local tightness and uniform integrability of every polynomial.
Any subsequential probability limit has these limiting moments. The
local exponential quadratic bound makes the local moment-generating
function analytic near zero, so its moments determine its distribution.
Thus all finite-dimensional distributions have one limit, independent
of the exhaustion. Their compatible family defines $\mu_\tau^{\rm f}$.
This argument selects the free state; it does not assert uniqueness
among all infinite-volume Gibbs states.

### 2.3 Gibbs property and tempered fields

For a finite set $A$, the finite-volume conditional kernel on $A$ depends
only on the finitely many neighboring coordinates. Applied to a bounded
continuous local function, the kernel is a bounded continuous function
of those coordinates: on compact sets of boundary values this follows
from quartic dominated convergence. Passing the finite-volume
conditional identity to the just constructed limit proves the DLR
identity first for bounded continuous local tests and then for all
bounded measurable tests by the usual determining-class argument.
This proves that $\mu_\tau^{\rm f}$ is a Gibbs law for IH4.

The uniform second-moment estimate also gives

\[
 E_{\mu_\tau^{\rm f}}
       \sum_x(1+|x|_\infty)^{-4}\phi_x^2<\infty.
 \tag{IH10}
\]

Hence the sum inside IH10 is finite almost surely. Cauchy–Schwarz then
makes $\sum_x\phi_x f(ax)$ a well-defined tempered random distribution
for every $a>0$ and real Schwartz $f$. For any $w\in\ell^1$ the same sum
converges in every fixed $L^p$, by IH8 and Minkowski. These observations
will justify extending the comparisons from finite to Schwartz sources.

### 2.4 GHS with unequal quartic laws

The requisite published input has exactly the needed inhomogeneous
scope. Simon–Griffiths [SG], Theorem 1, proves that
$e^{-as^4-bs^2}$, with $a>0$ and arbitrary real $b$, is a ferromagnetic
limit distribution. Their Theorem 2 applies to a finite collection of
possibly different such distributions $F_1,\ldots,F_n$, nonnegative
pair couplings, and nonnegative external fields. It gives GHS.
Taking $a=g_x$, $b=-2g_x$ applies it to IH2. Hard sites can be included
directly as Ising blocks in the approximation, or by their finite-graph
hardening limit.

Therefore every nonnegative finite source $w$ satisfies

\[
 \log E_\Lambda e^{t\sum_xw_x\phi_x}
 \le \frac{t^2}{2}
             \operatorname{Var}_\Lambda\!\left(\sum_xw_x\phi_x\right),
 \qquad t\in\mathbb R.
 \tag{IH11}
\]

For $t\ge0$ integrate the nonpositive third derivative from zero; negative
$t$ follows by spin-flip symmetry. The local moment bound and IH11 at a
slightly larger $|t|$ give uniform integrability, so IH11 passes to the
free state. In particular all fixed moments of a nonnegative observable
are bounded by constants times the corresponding power of its standard
deviation.

## 3. Weighted radial estimates

The exact FK construction from
[critical-boundary-comparison.md](critical-boundary-comparison.md)
conditions radii into measures of the form

\[
 d\mathcal R_{\mathbf g,k,j}(r)\propto
 \prod_{x:\,g_x<\infty}
       r_x^{k_x}e^{-g_x(r_x^2-1)^2}\,dr_x\,
 \exp\!\left\{\sum_{\{x,y\}}j_{xy}r_xr_y\right\},
 \quad 0\le k_x\le K,\quad |j_{xy}|\le B,
 \tag{IH12}
\]

with $r_x=1$ at hard sites. Both signs of $j$ are permitted.
The next argument extends BC-R by retaining the particular $g_x$ at
each marked vertex. It does not recheck the previous uniform lemma.

**Lemma 1.** Fix $D,B,K$ and a total insertion degree $p$. For sufficiently
large $g_{\min}$, with threshold depending on these quantities,

\[
 \boxed{
 \left|\log E_{\mathcal R_{\mathbf g,k,j}}
                         \prod_xr_x^{m_x}\right|
 \le C_p\sum_xm_x\tau_x,\qquad \sum_xm_x\le p.}
 \tag{IH13}
\]

The estimate is independent of volume, the locations of the marked sites,
and the ratios $g_x/g_y$. A hard marked site has zero cost.

### 3.1 One-site and rooted polymer bounds

Set $u_x=r_x-1$. The one-site factor is
$z_{g_x,k_x}(b_x)$ from BC10, with
$b_x=\sum_{y\sim x}j_{xy}$ and $|b_x|\le DB$.
The already derived one-site estimates, now evaluated separately at
$g_x$, give

\[
 E|u_x|^n e^{A u_x^2}\le C_n g_x^{-n/2},
 \qquad |Eu_x|\le Cg_x^{-1}.
 \tag{IH14}
\]

The constants are uniform for the finitely many prefactors
$0\le k_x\le K+p$. The local normalizer ratio has logarithm
$O_p(m_x/g_x)$.

Here it is important to preserve the signed first moment at a leaf.
For each radial Mayer edge write

\[
 e^{j_{xy}u_xu_y}-1
 =j_{xy}u_xu_y+Q_{xy},\qquad
 |Q_{xy}|\le\frac{B^2}{2}u_x^2u_y^2
                         e^{B|u_xu_y|}.
 \tag{IH15}
\]

In a connected $m$-edge set, expand the product by choosing the linear
term or $Q$ at each edge. A vertex of degree one whose sole edge uses
the linear term can be integrated exactly before taking absolute
values. It contributes $|Eu_x|\le C/g_x$. Every other vertex has at
least two powers of $u_x$ and can be bounded by IH14 after the usual
quadratic exponential domination.

Thus every vertex receives at least one power of $g_x^{-1}$; the total
exponent in powers of inverse stiffness is at least $m$. For a specified
vertex $x$ in the connected set, the bound is

\[
 \begin{cases}
 C/(g_xg_{\min}),&m=1,\\
 C^m g_x^{-1}g_{\min}^{-(m-1)},&m\ge2.
 \end{cases}
 \tag{IH16}
\]

The $2^m$ choices in IH15 are absorbed in $C^m$. This is a bound on the
signed activity after the leaf integrations; replacing those integrations
by $E|u_x|$ would lose the spatial $g_x^{-1}$ factor.

The same connected-edge counting and weighted cluster criterion as
BC14–BC16 now yield

\[
 \sum_{\mathcal C:\,x\in\operatorname{supp}\mathcal C}
     |c(\mathcal C)|\prod_{Q\in\mathcal C}|\zeta_Q|
 \le \frac{C}{g_xg_{\min}}.
 \tag{IH17}
\]

Indeed, count at most $D^{2m}$ connected edge sets through $x$, include
the fixed exponential support weight, and sum the geometric series from
IH16. Its supremum is $O(g_{\min}^{-2})$, so the previous abstract
cluster criterion applies. The rooted bound retains the factor
$1/g_x$ when the cluster is marked at $x$.

Multiplying by $\prod r_x^{m_x}$ changes $k_x$ only at the marked
vertices. Clusters avoiding those vertices cancel in the difference of
the two logarithmic partition functions. IH17 bounds the remaining
difference by
$C g_{\min}^{-1}\sum_{m_x>0}g_x^{-1}$.
Adding the one-site normalizer changes proves IH13.

## 4. Spatial FK sandwich and physical monomials

Use the exact amplitude/Edwards–Sokal representation BC18–BC23, with
the site-dependent priors. An open edge still has the positive
representation
$2\sinh(J_{xy}r_xr_y)
 =J_{xy}r_xr_y\int_{-1}^1e^{J_{xy}t r_xr_y}\,dt$.
Consequently, after any complete FK record and the auxiliary variables
are fixed, the radial law is IH12 with $k_x\le D$. No translation
invariance or equal stiffness is used.

For a given edge $e=xy$, the partition-ratio interpolation in BC24–BC27
has derivative $E(r_xr_y)$. Lemma 1 with degree two bounds it between
$e^{-C(\tau_x+\tau_y)}$ and $e^{C(\tau_x+\tau_y)}$, uniformly in the
outside FK record. Thus the ordinary Ising comparison couplings are

\[
 J_{xy}^\pm
 =J_{xy}\exp\{\pm C(\tau_x+\tau_y)\}.
 \tag{IH18}
\]

In particular hard-hard edges are unchanged. The conditional-edge
comparison argument already proved in BC28–BC29 gives

\[
 \mathsf P_{I,J^-}\preceq
       \mathsf P_{\mathbf g,J}\preceq
       \mathsf P_{I,J^+}.
 \tag{IH19}
\]

This uses an all-record estimate and does not assume attractiveness of
the middle edge marginal.

The conditional radial moment estimate IH13 and the increasing parity
event for the odd-multiplicity sites give, for fixed degree
$p=\sum_xm_x$,

\[
 \boxed{
 e^{-C_p\sum_xm_x\tau_x}
       E_{I,J^-}\prod_xs_x^{m_x}
 \le E_{\mathbf g,J}\prod_x\phi_x^{m_x}
 \le
 e^{C_p\sum_xm_x\tau_x}
       E_{I,J^+}\prod_xs_x^{m_x}.}
 \tag{IH20}
\]

The threshold for IH20 may depend on $p$; the two edge constants in IH18
do not. Sign monomials obey IH20 without the exponential factors,
at the fixed edge-comparison threshold, for every degree.

All these statements pass to the corresponding infinite-volume free
states. For the physical observables use the free-state construction and
uniform local moments of Section 2. Sign moments also pass: at each soft
site the Gibbs conditional density has no atom at zero, so the sign
discontinuity has zero limiting probability. The Ising comparison states
are their free limits. It is unnecessary to pass a global FK connectivity
event directly through a weak limit.

At $J_{xy}=\beta_I\mathbf1_{x\sim y}$, write
$D_{xy}=J_{xy}^+-J_{xy}$. For sufficiently small $\tau_{\max}$,

\[
 d_x:=\sum_yD_{xy}\le C a_x,\qquad
 \kappa:=\sup_z\sum_xG_I(z,x)d_x
          \le C\mathcal K(\tau).
 \tag{IH21}
\]

The same $D$ dominates $J-J^-$. IH6 ensures that all spatial resolvent
estimates of SP14–SP20 apply, with a fixed denominator bounded away
from zero.

## 5. Uniform comparison for arbitrary summable positive sources

For nonzero $w\ge0$ in $\ell^1(\mathbb Z^3)$, put

\[
 X_w=\frac{\sum_xw_xs_x}{\sqrt{V_I(w)}},
 \qquad
 Y_w=\frac{\sum_xw_x\phi_x}{\sqrt{V_I(w)}}.
 \tag{IH22}
\]

The second variable is evaluated under $\mu_\tau^{\rm f}$ and the first
under $\mu_I$. Their common denominator is finite and nonzero because
$V_I(w)\le\|w\|_1^2$ and $V_I(w)\ge\|w\|_2^2$.

**Theorem 2.** For every fixed integer $p\ge1$, when $g_{\min}$ exceeds
the degree-$p$ threshold and IH6 holds,

\[
 \boxed{
 |E Y_w^p-E X_w^p|
 \le C_p\bigl(\mathcal K(\tau)+\tau_{\max}\bigr).}
 \tag{IH23}
\]

The estimate is uniform over all such $w$, including weights whose
support or sampling scale varies with the hardening profile.
Odd moments vanish identically.

To prove it for finite $w$, expand its positive block powers in IH20.
The prefactor is between $e^{-C_pp\tau_{\max}}$ and
$e^{C_pp\tau_{\max}}$. The spatial pair theorem and the coefficient
positivity argument SP45–SP47 compare the two Ising envelopes with the
baseline with error $C_p\kappa$. Their normalized moments are uniformly
bounded by GHS and the spatial covariance envelope. This proves IH23.
For $\ell^1$ weights, truncate the source and use IH8 and Minkowski to
pass every fixed moment. The comparison constant does not grow with the
truncation.

Therefore any family of profiles with
$\mathcal K(\tau^{(n)})\to0$ transfers all fixed moments of arbitrarily
chosen normalized nonnegative observables. The diagonal in IH5 implies
$\tau_{\max}^{(n)}\to0$, so each fixed moment threshold is eventually
met. Tightness and matching subsequential laws follow from the moment
bounds and the baseline Gaussian generating-function estimate.

For finitely many real coefficient fields, use a common nonnegative
$\ell^1$ envelope and its Ising variance as the normalization.
Nonnegative linear combinations of the positive and negative parts
then transfer all mixed moments by polynomial interpolation. This is
the appropriate statement when cancellation makes the variance of a
signed source much smaller than that of its absolute envelope.

## 6. A fixed profile: infrared equivalence of broad Schwartz observables

Here the inhomogeneous Gibbs law is fixed once and for all. Assume IH6
at a threshold covering the degree-two radial lemma and assume IH7.
Let $f\ge0$ be a nonzero real Schwartz function, let $R\ge1$ be real, and
set

\[
 w_R(x)=f(x/R),\quad v_R=V_I(w_R),\quad
 X_R=\frac{\sum_xw_R(x)s_x}{\sqrt{v_R}},\quad
 Y_R=\frac{\sum_xw_R(x)\phi_x}{\sqrt{v_R}}.
 \tag{IH24}
\]

**Theorem 3.** For this one fixed profile,

\[
 E_{\mu_\tau^{\rm f}}Y_R^p-E_{\mu_I}X_R^p
       \longrightarrow0
 \quad\hbox{for every fixed integer }p\ge0,\qquad R\to\infty.
 \tag{IH25}
\]

The two scalar laws approach each other in bounded-Lipschitz distance
and have the same possible subsequential limits. Their variance-normalized
fourth defects differ by $o(1)$. The theorem does not prove convergence
along the full family $R\to\infty$ or non-Gaussianity of a limit.

The key point is that Theorem 3 does not require
$g_{\min}\ge g_p$ for all $p$. Only the degree-two radial threshold and
the fixed FK edge threshold are used. GHS supplies the higher-moment
uniform integrability.

### 6.1 Delocalization in the critical covariance norm

Write
$\chi_R=\sum_{|x|_\infty\le R}G_I(0,x)$.
The known MMS comparisons and the infrared bound [DP, (1.6)] imply

\[
 \sup_z(G_Iw_R)(z)\le C_f\chi_R,\qquad
 v_R\ge c_fR^3\chi_R,\qquad
 \chi_R\le CR^2.
 \tag{IH26}
\]

Here are details for the bounds involving an arbitrary Schwartz bump.
Let $\gamma(n)=G_I(0,n\mathbf e_1)$. The MMS statements recorded before
(1.6) in [DP] say that $\gamma$ decreases and

\[
 \gamma(|x|_1)\le G_I(0,x)\le\gamma(|x|_\infty).
 \tag{IH27}
\]

They imply $\chi_{\lambda R}\le C\lambda^3\chi_R$ for $\lambda\ge1$:
the outer part is bounded by $C(\lambda R)^3\gamma(R)$, while the
inner cube of radius $R/3$ contributes at least $cR^3\gamma(R)$ to
$\chi_R$. They also imply that the sum of $G_I$ over any translated
cube of radius $R$ is at most $C\chi_R$. Cubes near the origin are
contained in a fixed enlargement; distant cubes have at most $CR^3$
points, each bounded by $\gamma(R)$.

Decompose the Schwartz bound
$f(x/R)\le C_N(1+|x|_\infty/R)^{-N}$ into dyadic cubes and take $N>3$.
The preceding translated-cube and doubling bounds prove the first part
of IH26. Since $f$ is positive on some fixed physical cube, pairs of
sites within a smaller translated cube give
$v_R\ge c_fR^3\chi_{c_f'R}$.
The same doubling bound compares this with $R^3\chi_R$. Finally,
summing the infrared kernel $C/(1+|x|)$ proves the last bound.
Integer rounding only changes constants, so all real $R$ are covered.

For $h_R=w_R/\sqrt{v_R}$, IH26 yields the uniform influence bound

\[
 \sup_z|(G_Ih_R)(z)|\le C_fR^{-1/2}.
 \tag{IH28}
\]

### 6.2 The spatial pair response tends to zero

Using the discrepancy $d_x$ from IH21, define

\[
 \mathcal E_R=\sum_xd_x(G_Ih_R)(x)^2.
 \tag{IH29}
\]

For each fixed $L$, the contribution from $|x|\le L$ is at most
$C_fR^{-1}\sum_{|x|\le L}d_x$ by IH28.
For the tail, the weighted spectral estimate in the proof of SP14 gives

\[
 \sum_{|x|>L}d_x(G_Ih_R)(x)^2
 \le \left(\sup_z\sum_{|x|>L}G_I(z,x)d_x\right)V_I(h_R)
 \le C\mathcal K_{>L}(\tau).
 \tag{IH30}
\]

Thus $\mathcal E_R\to0$, first sending $R\to\infty$ and then $L\to\infty$.
The spatial response theorem gives

\[
 |W_\pm(t h_R)-W_I(t h_R)|
 \le \frac{t^2\mathcal E_R}{1-2\kappa}.
 \tag{IH31}
\]

The sign monomial comparison in IH19 has no radial prefactor and is
valid for every degree at the same threshold. Coefficient positivity,
as in SP45–SP47, therefore yields

\[
 |E S_R^p-E X_R^p|\le C_p\mathcal E_R,\qquad
 S_R=\frac{\sum_xw_R(x)\operatorname{sign}\phi_x}{\sqrt{v_R}}.
 \tag{IH32}
\]

The signs have uniformly bounded normalized exponential moments:
their even moments are bounded by those of the upper pair model, whose
variance is at most a fixed multiple of $v_R$ and which satisfies GHS.

### 6.3 The physical field differs negligibly from its own signs

This step requires only degree two in Lemma 1. At a fixed FK record,
the radial moment bounds give, also when $x=y$,

\[
 \left|E[(r_x-1)(r_y-1)\mid\omega]\right|
 \le C(\tau_x+\tau_y).
 \tag{IH33}
\]

For distinct sites expand the product into three radial moments and
one; each deviation from one has the indicated bound. For a repeated
site use the first and second radial moments. These are uniform
all-record estimates.

Given the amplitudes and FK record, cluster signs are independent
symmetric signs, independently of the amplitudes. Hence their pair
expectation is the connectivity indicator. Averaging IH33 and expanding
the square, for $w\ge0$,

\[
 E\left[\sum_xw_x(\phi_x-\operatorname{sign}\phi_x)\right]^2
 \le 2C\,(\tau w)^TG_{\rm sign}w
 \le 2C\,(\tau w)^TG_+w.
 \tag{IH34}
\]

The last inequality is the FK comparison. The positive spatial
covariance envelope from SP6–SP12 bounds the last bilinear form by

\[
 C\sqrt{V_I(\tau w)}\,\sqrt{V_I(w)}.
 \tag{IH35}
\]

For infinite sums, first use finite weights, pass the finite-volume
inequality, and then use the $L^2$ convergence of the source sums.
Define

\[
 \zeta_R=
       \sqrt{\frac{V_I(\tau w_R)}{V_I(w_R)}}.
 \tag{IH36}
\]

Equations IH34–IH35 show that
$\|Y_R-S_R\|_2^2\le C\zeta_R$.
The quantity $\zeta_R$ tends to zero. Indeed, split $\tau$ into a finite
core and a tail. On the tail $\tau\le\varepsilon$ for a sufficiently
large fixed core, so positivity of $G_I$ bounds its covariance norm by
$\varepsilon\sqrt{v_R}$. The finite-core covariance norm stays bounded
because $f$ is bounded. Its ratio to $\sqrt{v_R}$ tends to zero, since
$v_R\ge c_fR^3$. Finally send $\varepsilon\downarrow0$.

### 6.4 All moments and distributions

The degree-two physical comparison gives
$\operatorname{Var}(Y_R)\le C$, uniformly in $R$.
Apply the unequal-site GHS estimate IH11. It supplies uniform
exponential moments and every fixed $L^p$ bound for $Y_R$.
The same bounds for $S_R$ were noted after IH32.
Interpolation between the vanishing $L^2$ difference and a uniformly
bounded higher moment gives $\|Y_R-S_R\|_p\to0$ for every fixed $p$.
For example, for $p>2$,

\[
 \|Y_R-S_R\|_p
 \le C_p\,\zeta_R^{1/[2(p-1)]}.
 \tag{IH37}
\]

For $1\le p\le2$ use $C\zeta_R^{1/2}$.
Hölder and the difference-of-powers identity, combined with IH32, prove
IH25. This also explains why increasing radial thresholds at high
insertion degree do not restrict the theorem.

Uniform exponential moments make all subsequential limits
moment-determinate. Tightness, IH25, and a subsequence contradiction
therefore show convergence of the distance between the two laws to
zero; they do not require either law itself to converge.
The fourth-defect conclusion follows from the second and fourth
moments, because the baseline variance is exactly one.

## 7. Real Schwartz families and a common normalization

The theorem extends to finite families of real Schwartz functions
$f_1,\ldots,f_m$ using any fixed nonnegative Schwartz envelope
$F\ge\sum_i|f_i|$, $F\not\equiv0$, and the common normalization

\[
 b_R^2=V_I(F(\cdot/R)).
 \tag{IH38}
\]

Such an envelope can be constructed with a smooth annular partition and
rapidly decreasing bounds on the given finite family. The positive and
negative parts of the individual profiles need not be smooth: all
estimates are for their sampled coefficient fields and are dominated by
the smooth envelope.

For nonnegative combinations of these parts, their source-response
energy is at most a constant times the envelope energy in IH29, and
their covariance norms are bounded by that of the envelope.
Polynomial interpolation of block moments gives every joint mixed
moment for the sign fields. The physical-sign $L^2$ bound uses the
absolute envelope in IH34, so it tends to zero for each component.

For completeness, signed linear sources also have the needed uniform
moment bounds. In a finite ferromagnet, expand their exponential in
monomials and use the first GKS inequality to bound it by the exponential
with the absolute source. The latter satisfies IH11. This passes to
the free state and to summable sources. Thus Hölder and interpolation
transfer every mixed moment of the real profiles. Joint tightness and
moment determinacy then give

\[
 d_{\rm BL}\!\left(
 {\cal L}_{\mu_\tau^{\rm f}}\!
   \left(\frac{\sum_x\phi_x f_i(x/R)}{b_R}\right)_{i=1}^m,
 {\cal L}_{\mu_I}\!
   \left(\frac{\sum_xs_x f_i(x/R)}{b_R}\right)_{i=1}^m
             \right)\longrightarrow0.
 \tag{IH39}
\]

The choice of a common envelope avoids an unsupported comparison with
the potentially much smaller variance of a signed, canceling source.
For nonnegative nonzero Schwartz profiles, IH26 makes their individual
variance scales comparable to the envelope scale, so individual positive
variance normalizations can also be used.

These are growing-source statements in infinite volume, valid along
all real $R\to\infty$. They do not establish tightness or convergence of
the original fields at a fixed anomalous pure-power normalization.

## 8. Explicit stiffness profiles and rates

Take

\[
 g_x=L(1+|x|_\infty)^\alpha,\qquad \alpha>2,
 \tag{IH40}
\]

with all sites soft. The lattice infrared kernel implies

\[
 \mathcal K(\tau)\le C_\alpha/L,\qquad
 \mathcal K_{>A}(\tau)\le
        \frac{C_\alpha}{L}(A+1)^{2-\alpha}.
 \tag{IH41}
\]

Neighbor averaging in $a_x$ changes only constants. For the first bound
split the convolution of $(1+|x|)^{-\alpha}$ with $(1+|x-z|)^{-1}$
into regions near zero, near $z$, and far from both, as in Section 3.1
of the spatial note. For the tail bound, if $|z|\le A/2$ sum
$r^{1-\alpha}$ for $r>A$; if $|z|>A/2$, split at distances comparable
to $|z|$. The result is $C(A+1)^{2-\alpha}$ uniformly in $z$.

For fixed sufficiently large $L$, Theorem 3 therefore applies to one
fixed infinite-volume inhomogeneous soft law. Alternatively, as
$L\to\infty$, Theorem 2 transfers normalized positive observables
uniformly over arbitrary observation scales, with error $O_p(L^{-1})$.
There is no relation required between $L$ and the source radius in
this latter statement.

The fixed-profile pair-response part has an explicit rate. Let

\[
 \eta_\alpha(R)=
 \begin{cases}
 (R+1)^{2-\alpha},&2<\alpha<3,\\
 \log(R+2)/(R+1),&\alpha=3,\\
 (R+1)^{-1},&\alpha>3.
 \end{cases}
 \tag{IH42}
\]

Split IH29 at radius $R$. The core uses IH28 and the mass of
$(1+|x|)^{-\alpha}$ up to $R$; the tail uses IH41. This gives

\[
 \mathcal E_R\le \frac{C_{\alpha,f}}{L}\eta_\alpha(R).
 \tag{IH43}
\]

For the radial difference, the elementary bound $V_I(u)\le\|u\|_1^2$
and $v_R\ge c_fR^3$ give

\[
 \zeta_R\le\frac{C_{\alpha,f}}L
 \begin{cases}
 (R+1)^{3/2-\alpha},&2<\alpha<3,\\
 \log(R+2)/(R+1)^{3/2},&\alpha=3,\\
 (R+1)^{-3/2},&\alpha>3.
 \end{cases}
 \tag{IH44}
\]

The Schwartz tails are included by dyadic summation.
Equations IH32 and IH37 thus provide explicit, though unoptimized,
fixed-profile moment convergence rates.

There is a sharper fixed-order statement when $L$ also exceeds that
order's radial threshold. In IH20 absorb its local prefactors into
weights $w_x^\pm=w_xe^{\pm C_p\tau_x}$. The covariance norm of
$w^\pm-w$ is at most $C_p\sqrt{V_I(\tau w)}$.
GHS for the two Ising envelopes and Hölder then show

\[
 |E Y_R^p-E X_R^p|
 \le C_p(\mathcal E_R+\zeta_R)
 \le\frac{C_{p,\alpha,f}}L\eta_\alpha(R).
 \tag{IH45}
\]

The last implication uses IH43–IH44. IH45 is a fixed-order improvement;
the all-moment qualitative theorem for fixed $L$ used only the
degree-two threshold and remains valid without requiring all the
higher thresholds simultaneously.

## 9. Boundaries of the result

The inhomogeneous coupling is fixed at the original $\beta_I$; no
critical temperature, phase diagram, or uniqueness theorem is claimed
for the new inhomogeneous law. The canonical free limit and its Gibbs
property were proved directly.

A constant finite stiffness $g_x\equiv g$ has
$\mathcal K(\tau)=\infty$ because the critical Ising susceptibility
diverges. Its source-energy obstruction is even stronger: for a
nonzero positive local source, the corresponding uniform perturbation
energy contains the divergent critical bubble. These facts were
established and scoped in SP41–SP42. Thus neither IH23 nor Theorem 3
applies to the homogeneous critical quartic family at a fixed finite
$g$.

The profile in IH40 has infinitely many soft sites and a genuine
infinite-volume Gibbs law, but its increasing stiffness at infinity
drives it toward the hard-spin background spatially. This is a
controlled inhomogeneous comparison, not construction of the
Wilson–Fisher fixed point of a translation-invariant continuum theory.

Finally, the observable normalization in IH24 or IH38 uses the original
Ising covariance. It does not identify a fixed exponent, prove a
nonzero pure-power amplitude, establish a non-Gaussian limiting law, or
give conformal covariance. Convergence to a common limiting law remains
conditional on establishing the corresponding original Ising infrared
limit.

## Sources and internal dependencies

- Barry Simon and Robert B. Griffiths, *The $(\phi^4)_2$ field theory as a
  classical Ising model*, Communications in Mathematical Physics
  **33** (1973), 145–164,
  [author-hosted primary paper](https://math.caltech.edu/SimonPapers/47.pdf),
  [DOI](https://doi.org/10.1007/BF01645626). Theorem 1 and Theorem 2
  explicitly cover different one-site quartic limit distributions and
  supply the unequal-site GHS input. The finite-volume construction,
  moment bounds, and free-limit argument in Section 2 are derived here.
- Hugo Duminil-Copin and Romain Panis, *New lower bounds for the (near)
  critical Ising and $\varphi^4$ models' two-point functions*,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2):
  equation (1.6) and its preceding MMS discussion supply IH26–IH27's
  published input; Theorem 1.8 underlies the homogeneous obstruction
  already recorded in the companion spatial note.
- [critical-boundary-comparison.md](critical-boundary-comparison.md),
  BC10–BC17 and BC18–BC29: the previous one-site/cluster proof and
  exact FK algebra. Section 3 above supplies the new marked-site
  weights; equal stiffness is not assumed in the new comparison.
- [spatial-response.md](spatial-response.md), SP14–SP20 and SP45–SP47:
  the spatial covariance envelope, infinite-volume pair response, and
  positive-coefficient moment estimate.
- [quartic-transfer.md](quartic-transfer.md), QT16–QT17: the earlier
  integration of GHS into Gaussian moment bounds. Here its published
  input is supplied directly for unequal one-site parameters by [SG].

No novelty claim or independent certification is made.
