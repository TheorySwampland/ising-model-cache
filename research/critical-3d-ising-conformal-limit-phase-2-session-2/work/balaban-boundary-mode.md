# A deterministic boundary chart on typical actual records

Date: 2026-10-28 (America/Los_Angeles). Continuation from published
main c394e0d3. The root AGENTS.md and the complete unit ENTRY.md were
reread. This note advances the record-dependent spectral construction
in balaban-retained-action.md. The new input to its mode selection is
the original state's Gaussian edge-flow bound, applied to explicit
three-dimensional flows for neutral charges on two-dimensional faces.
No independent re-review or critical fixed-point construction is claimed.

## 1. Actual-model result

There is a deterministic geometric boundary subspace that controls
the actual conditional response after averaging over the actual outer
record. For a cube of side n and a partition of each face into squares
of side L, the subspace consists of vectors constant on each square.
Its dimension is at most 6(n/L)^2. If P_L is its orthogonal projection
and H_n is the conditional boundary Hessian, then

\[
\boxed{
\left\|(I-P_L)E_\mu[H_n](I-P_L)\right\|_{\mathrm{op}}
\le\frac{5\beta_c}{4}L.
}
\tag{BM1}
\]

Here the expectation uses the prescribed original infinite critical
free state mu and its actual boundary record. This is a deterministic
rank O(epsilon^(-2)) chart with error O(epsilon n), with L=epsilon n.
The same projection controls the sum of all nested integration-stage
responses at this outer scale. It need not control every record
separately, and the average is not replaced by a worst-record bound.

A stronger nonlinear statement holds on a smooth macroscopic source
class. Fix a dyadic piecewise-polynomial chart on the faces. For every
delta>0 and source radius R, outside an actual-record event of
probability at most delta, the full conditional boundary-source log
partition function and every fixed order of its connected responses
are uniformly approximated by a deterministic finite-dimensional chart.
The chart dimension is independent of n.

For example, use quadratic polynomials on dyadic patches of relative
side epsilon. For boundary profiles in a fixed C^3 ball, the chart has
dimension at most 36 epsilon^(-2), and its conditional log partition
function and each fixed connected response have error

\[
O_{R,\delta}(\epsilon^{3/2})
\tag{BM2}
\]

at the surface normalization n^(-3/2). The exceptional event and the
constant are uniform in n. The chart is geometric, rather than an
eigenspace recomputed for each record.

This is a theorem about macroscopic conditional source response on
typical actual records. The retained binary boundary configuration
has not been replaced by a finite alphabet. The normalization
n^(-3/2) is the infrared-bound surface normalization; nonzero limits
at that normalization, or the target Ising exponent, are not asserted.

## 2. Model and source convention

Take n=2^N and

\[
I_n=\{1,\ldots,n\}^3.
\]

Its external nearest-neighbor boundary consists of six n by n faces.
Use a separate index for each face site u, and let x(u) be its unique
neighbor in I_n. An interior edge or corner site can occur in two or
three different face indices. Put

\[
B_u=\beta_c\sigma_{x(u)}.
\tag{BM3}
\]

For the actual boundary-spin record S, the conditional finite Ising
log partition function F_n(t) has

\[
D_tF_n=E[B\mid S=t],\qquad
H_n(t)=D_t^2F_n(t)=\operatorname{Cov}(B\mid S=t).
\tag{BM4}
\]

As in the preceding note, exterior-exterior bonds are not included in
F_n. Each t is an ordinary real boundary field amplitude, and the
actual record has values plus or minus one. The distribution used to
average H_n is the true marginal of S under mu.

Most of the estimates below hold for any retained sigma-algebra R:
replace H_n by Cov(B|R). Only the identification with the finite cube
action requires the specific outer-spin record. Thus this use of
conditional expectation also permits records with hard constraints;
no uniform inequality for an individual constrained fiber is used.

The inherited original-state Gaussian domination is

\[
E_\mu\exp\left\{\sum_e j_e
 (\sigma_{e^-}-\sigma_{e^+})\right\}
\le\exp\left\{\frac1{2\beta_c}\sum_ej_e^2\right\}
\tag{BM5}
\]

for every finitely supported flow. Its precise original-state scope
and source are recorded in conditional-fluctuation.md, CF13. No
Gaussian domination under a fixed boundary record is assumed.

## 3. A face flow with energy proportional to L

Fix one L by L square patch A on an interior-adjacent face layer.
Let q be real coefficients on that patch with sum_A q=0. The
following finite flow has divergence q on the face and zero elsewhere.

First run each q_x normally outward from the cube, distributing it
equally onto the L layers at outward depths d=1,...,L. The normal
edge current between depths d-1 and d is

\[
q_x\frac{L-d+1}{L}.
\tag{BM6}
\]

Its divergence is q on depth zero and -q/L on each subsequent layer.
Its energy is

\[
\sum_{d=1}^L\sum_{x\in A}
q_x^2\left(\frac{L-d+1}{L}\right)^2
=\frac{(L+1)(2L+1)}{6L}\|q\|_2^2
\le L\|q\|_2^2.
\tag{BM7}
\]

At each of the L strictly outward layers, solve the two-dimensional
Neumann divergence equation with source q/L on the same square. The
lowest nonzero eigenvalue of its graph Laplacian is
4 sin^2(pi/(2L))>=4/L^2. The minimum flow energy per layer is therefore
at most

\[
\frac{L^2}{4}\|q/L\|_2^2=\tfrac14\|q\|_2^2.
\tag{BM8}
\]

For L=1 the only zero-sum q is zero, and the statement is immediate.
Adding these tangential flows cancels the deposited charges. The
combined flow j(q) has

\[
\operatorname{div}j(q)=q,\qquad
\sum_ej(q)_e^2\le\tfrac54 L\|q\|_2^2.
\tag{BM9}
\]

The construction is linear in q, by choosing the zero-mean Neumann
solution on each layer.

### Disjoint support

Different patches of the same face use disjoint edges. The flows of
different faces also use disjoint edges with the outward convention
above: tangential flow starts at depth one, strictly outside the cube.
The prisms may meet at the original cube's edge or corner vertices,
but no edge is shared. The duplicated original spin indices in BM3
therefore cause no energy cross term.

For different cubes, adjacent enlarged prisms can overlap. If cubes
belong to a fixed residue class modulo four of the coarse cubic grid,
their boxes enlarged by n in every direction are disjoint. Thus a
fixed 64-color partition gives disjoint finite flow supports across
cubes whenever L<=n. This support statement is available for joint
exceptional-region estimates; the single-cube result below does not
require a coloring.

Applying BM5 to beta_c times this flow gives the exact source bound

\[
\boxed{
E_\mu e^{t\sum_{u\in A}q_u B_u}
\le\exp\left\{\tfrac12t^2d(q)^2\right\},
\qquad
d(q)^2=\frac{5\beta_c}{4}L\|q\|_2^2.
}
\tag{BM10}
\]

The same quadratic bound holds for a sum of zero-mean patch sources
with the sum of their squared norms, because their edge supports are
disjoint. Within a patch, linearity of the flow gives the corresponding
joint bound for any orthonormal family of coefficient vectors.

## 4. Deterministic averaged mode reduction

Let P_L project onto patch-constant vectors on all six faces. Any
q in its orthogonal complement has zero sum on every patch. BM10
and total variance give, for any retained record R,

\[
\begin{aligned}
E_\mu\operatorname{Var}(q\cdot B\mid R)
&\le\operatorname{Var}_\mu(q\cdot B)\\
&\le\frac{5\beta_c}{4}L\|q\|_2^2.
\end{aligned}
\tag{BM11}
\]

This proves BM1. The positive-matrix comparison used here is the exact
total-covariance identity under the actual record law, not an
arbitrary-field signed covariance inequality.

If Q_l(t) are the positive response matrices from a nested interior
integration at fixed outer record t, BA11--BA12 of
balaban-retained-action.md give sum_l Q_l(t)=H_n(t). Consequently

\[
\left\|
\sum_l (I-P_L)E_\mu[Q_l(S)](I-P_L)
\right\|_{\mathrm{op}}
\le\frac{5\beta_c}{4}L.
\tag{BM12}
\]

The projection is common to every stage and every value of n, at its
stated geometric resolution. No factor counting the integration
stages appears.

The earlier worst-record estimate gave a record-dependent rank-k
approximation with error Cn k^(-1/3). The present estimate gives a
deterministic rank-k approximation to the averaged compressed
response with error Cn k^(-1/2), on the dyadic sequence of ranks. The
change of quantifier is essential: BM11 does not bound
E|| (I-P_L)H_n(S)(I-P_L) || by the displayed operator norm.

## 5. A deterministic multiresolution frame

Fix an integer p>=0 and put r_p=(p+1)(p+2)/2. On each face let V_j be
the space of coefficient vectors that are restrictions of polynomials
of total degree at most p on each dyadic patch of side n 2^(-j), for
0<=j<=N. Use the actual spaces of evaluations when a patch is too
small for all polynomial coefficients to be independent. These spaces
are nested, V_N is the full face space, and

\[
\dim V_j\le r_p4^j
\tag{BM13}
\]

on a single face. Choose a deterministic orthonormal basis of V_0,
and of each detail space W_j=V_(j+1) minus V_j. The basis of W_j may
be chosen separately on every parent patch; call its vectors q_(j,k).
Each has zero sum on its parent patch, since the constant vector
belongs to V_j. There are at most 3r_p4^j detail vectors per face.
For the small-patch endpoint this bound also holds by the total
number of sites; no fixed polynomial rank is presumed there.

For any frame vector q_alpha, define its normalized boundary source

\[
Z_\alpha=n^{-1/2}q_\alpha\cdot B.
\tag{BM14}
\]

For a detail at level j, BM10 gives the original-state sub-Gaussian
bound with proxy

\[
d_\alpha^2=c_\beta 2^{-j},\qquad
c_\beta=5\beta_c/4.
\tag{BM15}
\]

The finitely many V_0 modes have a uniform O(1) proxy as well. To see
this without a nonneutral finite-flow claim, first use zero-field
GKS to replace arbitrary source coefficients by their absolute values
in the spin-product expansion of the MGF. For nonnegative coefficients,
ordinary GHS bounds source curvature by its zero-source value. The
original bound G(x)<=C/(1+|x|) then gives
sum_(u,v)|q_u q_v|G(x(u)-x(v))<=Cn||q||_2^2 on the faces.
After the n^(-1/2) normalization this is an O(1) sub-Gaussian proxy.
This argument is used only for finitely many explicitly retained
coarse modes. It is not used to assert disjoint support for their
nonneutral sources.

### The source norm

For a coefficient vector a in this frame, set

\[
\|a\|_{p,s}^2
=\sum_{\alpha\in V_0}|a_\alpha|^2
 +\sum_{j,k}2^{2sj}|a_{j,k}|^2,
\qquad s>\tfrac12.
\tag{BM16}
\]

This is a dyadic source norm, not an identification with the ordinary
Sobolev H^s norm. In particular a Haar basis must not be assigned its
usual H^s characterization outside its regularity range.

Let P^(J) denote coefficient projection onto V_J on all faces, retaining
V_0 and details j<J. Its dimension is at most 6r_p4^J. Define the
weighted random source norm and its high-mode part by

\[
\begin{aligned}
W^2&=\sum_{\alpha\in V_0}Z_\alpha^2
      +\sum_{j,k}2^{-2sj}Z_{j,k}^2,\\
W_J^2&=\sum_{j\ge J,k}2^{-2sj}Z_{j,k}^2.
\end{aligned}
\tag{BM17}
\]

For X(a)=sum_alpha a_alpha Z_alpha, duality gives the pointwise bounds

\[
|X(a)|\le\|a\|_{p,s}W,\qquad
|X(a)-X(P^{(J)}a)|\le\|a\|_{p,s}W_J.
\tag{BM18}
\]

These bounds hold for the entire source ball simultaneously; a net
over source directions is unnecessary.

## 6. Exponential control of the whole high-mode frame

If a centered scalar variable Z has MGF at most exp(d^2 t^2/2), then
Gaussian integration gives

\[
E\exp\{Z^2/(4d^2)\}\le\sqrt2.
\tag{BM19}
\]

All the original-state Z_alpha are centered by spin flip. Set

\[
D_J=\tau_{p,s}2^{-(2s-1)J},\qquad
\tau_{p,s}=\frac{18r_p c_\beta}{1-2^{1-2s}}.
\tag{BM20}
\]

Counting the detail modes in BM15 shows
sum_(j>=J,k)2^(-2sj)d_(j,k)^2<=D_J. There is also a constant
D=D_(p,s)<infinity bounding the same weighted sum including the
coarse V_0 modes, uniformly in n. Jensen's inequality, with weights
proportional to 2^(-2sj)d_(j,k)^2 and a zero dummy term if needed,
then gives

\[
\boxed{
E_\mu e^{W^2/(4D)}\le\sqrt2,\qquad
E_\mu e^{W_J^2/(4D_J)}\le\sqrt2.
}
\tag{BM21}
\]

No independence between the frame coordinates is used. For a fixed
finite n all sums are finite. The uniform estimate justifies taking
an increasing sequence of lattice resolutions if desired.

This supplies the trace-class weighted frame missing from an
unsmoothed operator-norm statement. Its summability threshold is
s>1/2 because the number of face details grows as 4^j while each
detail has Gaussian proxy O(2^(-j)).

For any retained record R and 0<delta<1, define the good-record event
by the two inequalities

\[
E[e^{W^2/(4D)}\mid R]\le A_\delta,
\qquad
E[e^{W_J^2/(4D_J)}\mid R]\le A_\delta,
\qquad A_\delta=2\sqrt2/\delta.
\tag{BM22}
\]

Its complement has probability at most delta. On this event,

\[
\begin{aligned}
E[W^2\mid R]&\le4D\log A_\delta,\\
E[W_J^2\mid R]&\le4D_J\log A_\delta,\\
E[e^{tW}\mid R]&\le A_\delta e^{Dt^2}
\quad(t\ge0).
\end{aligned}
\tag{BM23}
\]

The first two inequalities use conditional Jensen; the third uses
tW<=W^2/(4D)+Dt^2. Thus all conditional moments of the complete
macroscopic boundary field and its high-mode remainder are controlled
on the same actual good record.

For example, the conditional high-mode covariance trace obeys

\[
\sum_{j\ge J,k}2^{-2sj}
\operatorname{Var}(Z_{j,k}\mid R)
\le4D_J\log A_\delta.
\tag{BM24}
\]

This is a whole-frame, record-controlled statement. It is stronger
than obtaining a separate exceptional set for each prescribed scalar
direction. The good-record set can depend on J,delta and R; uniformity
over these parameters is not being silently imposed.

## 7. A nonlinear chart for the conditional source law

For the actual conditional measure given R, define

\[
\Gamma_R(a)=\log E[e^{X(a)}\mid R],\qquad
\Gamma_R^{(J)}(a)=\Gamma_R(P^{(J)}a).
\tag{BM25}
\]

On every good record from BM22 and every source ||a||_(p,s)<=R_0,
Jensen and BM23 give a uniform positive lower bound on the partition
function:

\[
E[e^{X(a)}\mid R]
\ge\exp\{-2R_0\sqrt{D\log A_\delta}\}.
\tag{BM26}
\]

For the difference of the two partition functions use

\[
|e^{X(a)}-e^{X(P^{(J)}a)}|
\le2R_0 W_J e^{R_0 W}.
\tag{BM27}
\]

Conditional Cauchy--Schwarz and BM23 bound its expectation by
4 R_0 sqrt(D_J log A_delta) sqrt(A_delta) exp(2D R_0^2).
Dividing by the lower bound BM26 proves

\[
\boxed{
\sup_{\|a\|_{p,s}\le R_0}
|\Gamma_R(a)-\Gamma_R^{(J)}(a)|
\le C_{p,s,R_0,\delta}\sqrt{D_J}.
}
\tag{BM28}
\]

The same event controls every fixed connected response order. More
precisely, for every fixed integer r>=1,

\[
\boxed{
\sup_{\substack{\|a\|_{p,s}\le R_0\\
                 \|g_i\|_{p,s}\le1}}
\left|
D^r\Gamma_R(a)[g_1,\ldots,g_r]
-D^r\Gamma_R(P^{(J)}a)
       [P^{(J)}g_1,\ldots,P^{(J)}g_r]
\right|
\le C_{p,s,r,R_0,\delta}\sqrt{D_J}.
}
\tag{BM29}
\]

For completeness, each derivative is the conditional source-tilted
joint cumulant of X(g_i). To compare tilted mixed moments, telescope
their products; every error term contains at least one X(g_i)-X(Pg_i)
and is bounded by C_r W_J W^(r-1). The change of the exponential source
is bounded by BM27. Conditional Cauchy--Schwarz then extracts
sqrt(E[W_J^2|R]), while every remaining polynomial times exp(R_0 W)
is integrable with a uniform bound from the first condition in BM22.
The partition denominator is bounded below by BM26. Finally, a fixed
cumulant is a finite polynomial in the tilted mixed moments. This
proves BM29 uniformly over the whole source and direction balls.

The linear mean is included in BM29; it is not left as an uncompressed
function of every high source coefficient. The chart still depends
on the actual retained record through its finite-dimensional function
Gamma_R restricted to V_J. No approximation of that record's own
probability weight is made here.

## 8. Smooth macroscopic profiles and an explicit rate

Let f be a real function on the six unit faces, with uniformly bounded
derivatives through order p+1 on each face. Give it the sampled
coefficient vector q_f(u)=n^(-1)f(u/n), with the harmless face-coordinate
translations understood. Its expansion coefficients in the fixed
orthonormal face frame define a(f), and

\[
X(a(f))=n^{-3/2}\sum_u f(u/n)B_u.
\tag{BM30}
\]

A Taylor polynomial on each dyadic patch gives

\[
\|q_f-P_{V_j}q_f\|_2^2
\le C_p\|f\|_{C^{p+1}}^2 2^{-2(p+1)j}.
\tag{BM31}
\]

Orthogonality bounds the total squared detail coefficients at level j
by this error. Hence, whenever 1/2<s<p+1,

\[
\|a(f)\|_{p,s}\le C_{p,s}\|f\|_{C^{p+1}},
\tag{BM32}
\]

uniformly in the lattice resolution. No equivalence of norms with a
continuum Sobolev space is needed for this deduction.

Take p=2,s=2, and epsilon=2^(-J). Equations BM20 and BM28--BM32 give
D_J=O(epsilon^3) and the rate BM2, for the whole C^3 profile ball and
each fixed mixed response order. The dimension is at most
6 r_2 4^J=36 epsilon^(-2). For n<2^J use the full face space, whose
dimension is smaller than that bound and whose truncation error is
zero.

More generally p=k,s=k, with integer k>=1, gives an error
O_(R,delta)(epsilon^(k-1/2)) on C^(k+1) profile balls, with dimension
O_k(epsilon^(-2)). Constants depend on k and the fixed source radius;
no uniform claim as k tends to infinity is made.

## 9. Bounded original smooth-source tilts

The actual-record qualifier survives bounded original smooth-source
experiments. Let mu_F=e^F mu/Ee^F, with an original source satisfying
Ee^F>=1 and Ee^(2F)<=C_A. The pressure-normalized source ball already
used in this unit has these bounds with a constant depending on A.
Holder and BM21 give

\[
E_{\mu_F}e^{W^2/(8D)}\le C_A^{1/2}2^{1/4},\qquad
E_{\mu_F}e^{W_J^2/(8D_J)}\le C_A^{1/2}2^{1/4}.
\tag{BM33}
\]

Conditional Markov and the proof of BM23--BM29 therefore give the same
finite chart under the actual record law of mu_F, with constants
depending additionally on A. Its conditional log partition function
is now defined under mu_F, including the actual interior background
generated by F. No signed magnetic covariance comparison is used.

This is uniform in the constants over the chosen source ball, but its
exceptional event may depend on F. It is not a simultaneous good
event for an uncountable family of different ambient source laws.

## 10. A finite response alphabet on the preceding good event

The function Gamma_R restricted to V_J can itself be encoded to fixed
accuracy by finitely many conditional moments. This is a record of
source response, not a claim that the original boundary probability
weight is a function of those moments.

Write the retained low source as c dot Y, where c has Euclidean norm
at most R_0 and Y consists of the weighted coordinates Z_alpha on V_0
and 2^(-sj)Z_(j,k) on details j<J. Then ||Y||_2<=W. Let d=dim V_J.
On a good record from BM22, Taylor expansion through degree M gives

\[
\mathcal P_{R,M}(c)
=\sum_{|\alpha|\le M}
       \frac{E[Y^\alpha\mid R]}{\alpha!}c^\alpha.
\tag{BM34}
\]

With r=M+1, its uniform error from the conditional MGF is at most

\[
\tau_M
=A_\delta e^{2DR_0^2}
 \left(\frac{2R_0\sqrt{eD}}{\sqrt r}\right)^r.
\tag{BM35}
\]

Indeed the exponential Taylor remainder is bounded by
R_0^r E[W^r e^(R_0 W)|R]/r!. The inequality
R_0 W<=W^2/(8D)+2DR_0^2 and the maximum of
w^r exp(-w^2/(8D)), attained at w^2=4Dr, give BM35 using
r!>=(r/e)^r. Thus the remainder tends to zero faster than a fixed
geometric sequence as M grows.

There are binomial(d+M,M) moment coefficients. Each is uniformly
bounded on the good record by BM22, with a bound depending on its
degree, p,s,delta but not n. Quantize them on a sufficiently fine
fixed finite grid, keeping the constant coefficient one exactly.
If the maximum coefficient error is eta, the additional polynomial
error on ||c||_2<=R_0 is at most
eta binomial(d+M,M) max(1,R_0)^M. Choosing M and eta in this order
makes the combined error smaller than any prescribed fraction of the
positive lower bound BM26. The quantized polynomial is then positive
throughout the source ball, and its logarithm approximates the low
conditional log partition function uniformly.

Define a response record T(R) to be this finite moment label on good
records, and the full original R on the exceptional records. Its good
alphabet has a size independent of n. Combining the quantization
error with BM28 gives a source function g_T(a) satisfying

\[
\sup_{\|a\|_{p,s}\le R_0}
|\Gamma_R(a)-g_{T(R)}(a)|\le\eta_{\rm src}
\quad\text{on every record},
\tag{BM36}
\]

because g uses the exact conditional source function on the exceptional
branch. The parameter eta_src can be made arbitrarily small by choosing
J, M and the grid. Its good-set probability is the one from BM22.

For the actual global separator-spin record, each cube's conditional
moments in BM34, and its good/bad decision in BM22, depend only on
that cube's adjacent separator spins by the nearest-neighbor DLR
factorization. The response record is consequently a local function
of the original boundary data. This locality is not claimed for a
global moment-only conditioning record.

The next section replaces this exponential-moment good event by a
quadratic high-mode score. It keeps the finitely many relevant mean
coordinates continuous, which is useful when low coarse fields remain
critical and should not be charged an independent rare-event cost.

## 11. A quadratic-score chart with explicit relevant mean coordinates

For the actual separator-spin record, there is an all-record centered
source estimate that is stronger than the typical-record estimate for
this purpose. The DSS boundary Hessian bound RI28 in
retained-interaction-response.md gives

\[
0\preceq H_n(t;h)/n\preceq C I
\tag{BM37}
\]

at every real boundary and interior background. The upper statement
is its proved Schur operator-norm bound; it is not a signed comparison
with the zero-field covariance matrix.

Let z be the complete orthonormal vector Z_alpha from BM14, let
m(R)=E[z|R], and put

\[
K_R(a)=\log E[e^{a\cdot(z-m(R))}\mid R].
\]

Ordinary boundary source tilting preserves the scope of BM37. Hence

\[
0\preceq D^2K_R(a)\preceq C I,
\qquad
K_R(0)=0,\quad DK_R(0)=0,
\quad
K_R(a)\le\tfrac C2\|a\|_2^2,
\tag{BM38}
\]

for every record and every real a. These statements apply also to
fixed real interior fields, including the actual smooth-source tilted
interiors. They are specific to the ordinary separator-spin record;
the arbitrary-record theorem of Section 7 does not require or assert
BM37--BM38 for hard-constrained fibers.

If ||a||_(p,s)<=R_0 and a_L=P^(J)a, then
||a-a_L||_2<=R_0 2^(-sJ). Integrating the Hessian bound in BM38 gives

\[
|K_R(a)-K_R(a_L)|\le C R_0^2 2^{-sJ}
\tag{BM39}
\]

uniformly over every record. For each fixed r>=2, the same order holds
for the difference of the rth connected responses with the projected
source and projected directions. One proof applies the elementary
zero-free-disk consequence of the sub-Gaussian bound BM38 at every real
background, polarizes its fixed-order cumulant bounds, and integrates
the (r+1)st derivative along a_L to a. The resulting constants depend
on r and R_0, not on n or the record.

Only the high-mode conditional mean still requires an actual-record
estimate. Define the local raw quadratic score

\[
\mathcal V_J(R)
=E\left[\sum_{j\ge J,k}2^{-2sj}Z_{j,k}^2\middle|R\right].
\tag{BM40}
\]

This dominates the squared weighted high-mode mean. On the quadratic
good event V_J(R)<=K D_J,

\[
\left|
\Gamma_R(a)
-a_L\cdot m_L(R)-K_R(a_L)
\right|
\le R_0\sqrt{K D_J}+C R_0^2 2^{-sJ}.
\tag{BM41}
\]

Unlike the event BM22, this event uses only a conditional quadratic
score. Conditional Jensen and BM21 already give the one-block tail

\[
\mathbb P_\mu(\mathcal V_J>K D_J)
\le\sqrt2 e^{-K/4}.
\tag{BM42}
\]

For a joint many-block bound one must use the disjoint Gaussian flow
matrix of Section 3; marginal tails are not multiplied. The raw score
is compatible with that argument because it is the conditional
expectation of a squared flow-frame norm. No subtraction of a
conditional mean is needed for Jensen.

The centered low-mode MGF in BM41 admits a finite moment approximation
uniformly over every record, without requiring the low mean to be
small. For ||a_L||_2<=R_0, the scalar centered source has Gaussian proxy
C R_0^2 by BM38. Its exponential Taylor remainder through degree M
is therefore bounded by

\[
\tau_M^{\rm cen}
\le C e^{C R_0^2}
       \left(\frac{C R_0}{\sqrt{M+1}}\right)^{M+1},
\tag{BM43}
\]

uniformly in n and the record. Every coefficient is a centered
conditional low-mode moment, and every fixed-degree coefficient is
uniformly bounded by the same Gaussian estimate and Holder. Quantize
these finitely many coefficients as in Section 10. Since a centered
MGF is at least one for real sources, a sufficiently accurate
quantized polynomial P_label stays positive and satisfies

\[
\sup_{\|a_L\|_2\le R_0}
|K_R(a_L)-\log P_{\mathrm{label}(R)}(a_L)|\le\eta.
\tag{BM44}
\]

The good response record is now

\[
\mathcal T(R)
=\bigl(m_L(R),\mathrm{label}(R)\bigr),
\qquad \mathcal V_J(R)\le K D_J.
\tag{BM45}
\]

It has d<=6r_p4^J exact continuous mean coordinates and one finite
centered-shape label, all local functions of the adjacent separator
spins. There is no asserted uniform bound on m_L; these are precisely
the retained relevant coordinates. On the exceptional branch retain
the full original R. Use

\[
g_{\mathcal T(R)}(a)
=a_L\cdot m_L(R)
 +\log P_{\mathrm{label}(R)}(a_L)
\tag{BM46}
\]

on the good branch and the exact Gamma_R(a) on the exceptional branch.
Then, on every record and every source in the stated ball,

\[
\boxed{
|\Gamma_R(a)-g_{\mathcal T(R)}(a)|
\le\eta_{\rm src}
:=R_0\sqrt{K D_J}+C R_0^2 2^{-sJ}+\eta.
}
\tag{BM47}
\]

Thus a quadratic-score exceptional-region estimate can be combined
with a genuinely finite-dimensional good response record. A fully
finite alphabet additionally requires bounding and quantizing the
low mean coordinates, as in Section 10; that extra restriction is not
assigned a joint polymer cost here.

### Exact reconstruction scope

Let nu be the true zero-source law of the original retained record,
and let a be fixed. Its actual source tilt and its response-record
approximation are

\[
d\nu_a=\frac{e^{\Gamma_R(a)}}{\nu(e^{\Gamma_R(a)})}\,d\nu,
\qquad
d\widehat\nu_a=
\frac{e^{g_{\mathcal T(R)}(a)}}{\nu(e^{g_{\mathcal T(R)}(a)})}\,d\nu.
\tag{BM48}
\]

The same statement permits an arbitrary common integrable positive
weight measurable with respect to T. The bound BM47 makes their log
potential difference lie in an interval of length at most 2 eta_src.
The second derivative of the interpolating log normalizer is the
variance of this difference, at most eta_src squared. Therefore

\[
D(\nu_a\|\widehat\nu_a)
+D(\widehat\nu_a\|\nu_a)
\le\eta_{\rm src}^2,
\qquad
\|\nu_a-\widehat\nu_a\|_{\mathrm{TV}}
\le\eta_{\rm src}/2.
\tag{BM49}
\]

Sampling the approximate response-record marginal, then sampling the
old record from its original zero-source conditional law given T,
implements exactly the second measure in BM48. If the same exact
source-dependent interior kernel is subsequently used in both
constructions, the full-spin relative entropies equal those of the
retained laws and obey BM49. This does not authorize replacing that
interior kernel by the zero-source one.

The true zero-source marginal of T and the reconstruction kernel
nu(dR|T) remain part of the effective object. Their inter-block
interaction or locality is not inferred from the finite response
alphabet. For finitely many conditionally independent cell source
terms, the log errors add; a uniform infinite- or growing-volume
source conclusion requires a summable allocation of these cell
errors. No depth- or volume-free error is asserted without that
allocation.

## 12. What has changed in the constructive problem

The abstract Walsh-matrix obstruction in the preceding spectral note
still rules out drawing a fixed worst-record subspace from entrywise
covariance domination alone. The present argument uses additional
actual-model information: neutral boundary charge can be transported
through the ambient three-dimensional lattice with energy O(L), and
the original state has a Gaussian flow bound. This gives a fixed
geometric chart, a precise record law, an exceptional-record cost,
and a nonlinear source approximation on a complete smooth source ball.

The finite disjoint-flow support and the trace budget BM20 also make
this chart suitable for a many-block exceptional-region argument.
Single-block Markov estimates alone do not prove such a joint cost;
the joint Gaussian flow matrix must be kept when making that step.

The remaining zero-source RG obligation is still substantive. The
finite function Gamma_R restricted to V_J can depend on the full
binary outer record. This note does not show that its dependence is
determined by finitely many coarse boundary values, nor that those
finite response functions contract toward a unique non-Gaussian
critical law. It does establish that high geometric source modes can
be removed with a quantified error on typical actual records, even
for nonlinear conditional responses. Pure-power normalization,
noncollapse, uniqueness and special conformal covariance remain open.

## Source and derivation record

* [conditional-fluctuation.md](conditional-fluctuation.md), CF13:
  original-state Gaussian edge-flow domination, inherited with its
  stated Froehlich--Simon--Spencer and critical-state identification.
* [balaban-retained-action.md](balaban-retained-action.md), BA11--BA16:
  actual nested boundary response allocation. Its unchanged proof is
  used only for the common-stage identity BM12.
* [retained-interaction-response.md](retained-interaction-response.md),
  RI4 and RI22--RI27: original inverse-distance covariance control and
  the exact finite boundary action.

The surface-to-volume flow, deterministic averaged chart, weighted
frame exponential estimate, typical-record nonlinear approximation,
smooth-profile rate and source-tilt extension are derived here. The
proof uses ordinary original-state GKS/GHS only for its finitely many
coarse nonneutral modes. No conditional Gaussian or FKG inequality is
assumed for an arbitrary individual retained record.
