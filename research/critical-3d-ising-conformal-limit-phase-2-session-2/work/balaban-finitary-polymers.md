# Finite-radius seed polymers for the old hard chart

Date: 2026-10-31 (Asia/Shanghai). Forward continuation from
d1e25d579a822913b0a8e4f9221e7c42dd119034. The complete ENTRY and
root guide were read. This is an author derivation from the
ordinary-separator and finitary-decoder inputs, not an independent
audit or a solution of the original scaling-limit proposition.

## 1. Result and distinction from an exact infinite-radius claim

The original interior-good chart admits a complete signed polymer
action, including hard suppression, after replacing its ordinary
separator sampler by a finite-radius version. This new model is
an exact finite-range interaction on independent seed blocks at
each fixed interior record. Its connected logarithm contains all
orders and has an exponentially summable complete action on the
interior spins, without retaining the extra face-chart edges.

The approximation to the actual old signed/hard law is quantitative
on finite insertion windows. The probability of a decoder failure
is paid with the original rare-event positive moments and the
actual hard normalizer. The cost is exponential in N times the
rare-event parameter, rather than in the full amplitude times N.
This permits polynomially growing windows, arbitrary polynomial
accuracy, and vanishing physical interaction range.

There is also a schedule paying all fixed Schwartz source cubes
and every fixed mixed moment in the same normalized experiment.
It keeps the true strong interior marginal. No inverse critical
magnetization modulus enters this fixed-conditional approximation.

The argument does not yet produce an exact connected action for
the old hard law at fixed n in arbitrary infinite volume. An
explicit obstruction to the tempting infinite-radius polymer
majorant is retained below: exponential coding-radius tails do
not pay the cubic overlap volume of arbitrarily large seed balls.

## 2. Original good records and one common ordinary sampler

Fix m=n+1, dyadic n>=2, all original open-cell interior spins tau, and
their ordinary separator kernel K^tau on Sigma_m. The following
construction uses the BRL block sampler with hidden mask Sigma_m
and visible pins tau. The proof of BRL3--BRL15 requires only this
ordinary induced pair geometry and its uniform covariance row;
it does not require a nontrivial stopping transcript.

Let P_U be the product law of Poisson clock centers and their
independent uniform tapes. Its distribution is independent of
tau. Write S(tau,U) for the exact complete separator sample and
\(S^{[k]}(\tau,U)\) for its radius-truncated version. The latter uses
the same global seeds at every site and outputs plus on a failed
hidden spin. The inherited bounds are

\[
\begin{gathered}
 S(\tau,\cdot)_*P_U=K^\tau,\qquad
 r_k=(k+1)\ell,\qquad
 \epsilon_k=e^{-\gamma k/(4eb)}+4^{-k},\\
 \ell=323,\quad b=6\ell^2,\quad
 \gamma=1-6\beta_c\chi/\ell>1/2,\quad\chi=105,\\
 \mathbf1_{\{S_i^{[k]}\ne S_i\}}\le E_i^{[k]},\qquad
 \sup_\tau P_U(E_i^{[k]}=1)\le\epsilon_k.
\end{gathered}
\tag{BFP1}
\]

Each truncated spin and each failure certificate reads seeds,
visible fields and mask data only in its microscopic r_k collar.
The exact and truncated configurations are coherent on the whole
lattice. All assertions below use this one common coupling.

Keep the original zero-source Boolean face flag b_x, its six-face
support Gamma_x of size 6n^2, and the old BPC local chart
G(tau)={x:ell_x(tau)<=delta_0}. Define

\[
\begin{gathered}
 b_x=b_x(S(\tau,U)),\qquad
 \widetilde b_x=b_x(S^{[k]}(\tau,U)),\qquad
 E_x=\max_{i\in\Gamma_x}E_i^{[k]},\\
 p_E=\min(1,6n^2\epsilon_k),\qquad
 |\widetilde b_x-b_x|\le E_x,\qquad
 P_U(E_x=1)\le p_E .
\end{gathered}
\tag{BFP2}
\]

The original score and chart are not recomputed under the new
sampler or after an insertion. BPC's deterministic conditional
bounds on every good record give

\[
\begin{gathered}
 p_b=e^{\eta_{n,r}}\delta_0,\qquad
 Q=(\delta_0e^{s_{n,r}})^{1/8},\qquad
 s_{n,r}=\epsilon_n+\eta_{n,r},\\
 K^\tau(b_x)\le p_b\quad(x\in G(\tau)),\qquad
 K^\tau(b_I=1)\le Q^{|I|}
       \quad(I\subset G(\tau)).
\end{gathered}
\tag{BFP3}
\]

Here epsilon_n, eta_(n,r) are the previous exponentially small
ordinary-separator factorization and patch errors. Assume Q<1.
For every t>=0, positive expansion consequently gives

\[
 P_Ue^{t\sum_{x\in I}b_x}
 \le[1+Q(e^t-1)]^{|I|},\qquad I\subset G(\tau).
 \tag{BFP4}
\]

## 3. An exact finite-range dependence graph on independent seeds

Group the independent clock-center tapes by their ownership
cells. A safe coarse seed radius for both tilde b_x and E_x is

\[
 a_k=3+\lceil r_k/m\rceil,\qquad
 c_k=(2a_k+1)^3,\qquad
 D_k=(4a_k+1)^3-1.
 \tag{BFP5}
\]

At fixed tau each tilde b_x is a measurable function of seed
blocks in N_(a_k)^infinity(x). Its retained dependence also
lies in a finite collar; enlarge that collar to include the
coefficient rule and the old local chart when necessary.

Join two distinct coarse centers when their sup-norm distance
is at most 2a_k. This graph has degree D_k. Two families with
no edge between them use disjoint seed sets, so their complete
joint functions are independent under P_U. This is exact seed
independence, not independence of the original retained law.

The residue colors modulo 2a_k+1 have c_k classes. On each class
the truncated flags are independent at fixed tau. Set

\[
 p_{\rm loc}=\min(1,p_b+p_E),\qquad
 q_{\rm loc}=p_{\rm loc}^{1/c_k},\qquad
 q_E=p_E^{1/c_k}.
 \tag{BFP6}
\]

Choosing a largest color proves both complete joint bounds

\[
 P_U(\widetilde b_I=1)\le q_{\rm loc}^{|I|}
       \quad(I\subset G(\tau)),\qquad
 P_U(E_I=1)\le q_E^{|I|}
       \quad(I\ {\rm arbitrary}).
 \tag{BFP7}
\]

The one-cell estimate for tilde b follows from BFP2--BFP3.
Although each event can use many microscopic seeds, their
alphabet cardinalities do not enter BFP7. The second estimate
is uniform in every retained record and survives any law of it.

## 4. Complete complex and hard polymer action

Let Lambda be a finite deterministic candidate window. The
coefficients a_x(tau) are in [-infinity,U], with U>=0, vanish outside
G(tau), and have a fixed local retained dependence collar.
For the complex statement use z_x(tau), with
|z_x|<=Z_*=max(1,e^U-1), still zero outside G(tau).
Define the exact truncated-sampler partition polynomial

\[
 \widetilde Z_\Lambda^\tau(z)
 =P_U\prod_{x\in\Lambda}(1+z_x\widetilde b_x).
 \tag{BFP8}
\]

At physical coefficients z_x=e^(a_x)-1, a hard exponent gives
z_x=-1. For a nonempty connected set D in the range-2a_k graph,
put

\[
 w_D^\tau(z)=
    \left(\prod_{x\in D}z_x\right)
       P_U\left(\prod_{x\in D}\widetilde b_x\right),\qquad
 |w_D^\tau|\le t^{|D|},\quad t=Z_*q_{\rm loc}.
 \tag{BFP9}
\]

If a selected center set is split into its graph components,
the corresponding complete seed expectations factor exactly.
The polynomial BFP8 is therefore the genuine hard-core polymer
gas with polymers D and incompatibility given by overlap or an
edge between their centers. No long-range cumulant approximation
is used in this identity.

There are at most D_k^(2(j-1)) connected j-cell shapes through
a root. For alpha>0 set

\[
\begin{gathered}
 v=t e^{1+2a_k\alpha},\qquad
 B_\alpha=\frac{v}{1-D_k^2v},\\
 \boxed{\quad
 v<\frac1{D_k^2+D_k+1}.
 \quad}
\end{gathered}
\tag{BFP10}
\]

For each polymer C, at most (D_k+1)|C| roots can anchor an
incompatible polymer. Thus

\[
 \sum_{D:D\not\sim C}
 |w_D|e^{(1+2a_k\alpha)|D|}
 \le(D_k+1)|C|B_\alpha<|C|.
 \tag{BFP11}
\]

Apply the same complex Kotecky--Preiss criterion and pinned
series normalization stated in BFC18--BFC21. This proves
nonvanishing of every finite BFP8 throughout the polydisc,
absolute convergence of the complete connected logarithm,
and a strictly larger zero-free neighborhood when BFP10 is
strict. In particular every physical hard normalizer is
strictly positive.

Let Phi_X^[k] be the sum of all connected cluster terms with
cell union X, including repeated polymers in the Ursell
series. If ell_0 contains the retained dependence of the
truncated decoder and the local coefficients, then

\[
\begin{gathered}
 \log\widetilde Z_\Lambda^\tau
       =\sum_{X\subset\Lambda}\Phi_X^{[k]}(\tau),\qquad
 \operatorname{supp}_\tau\Phi_X^{[k]}
       \subset N_{\ell_0}^\infty(X),\\
 \boxed{
 \sup_y\sum_{X:y\in N_{\ell_0}(X)}
 e^{\alpha\operatorname{diam}N_{\ell_0}(X)}
       \|\Phi_X^{[k]}\|_\infty
 \le(2\ell_0+1)^3e^{2\alpha\ell_0}B_\alpha.
 }
\end{gathered}
\tag{BFP12}
\]

Indeed a graph-connected cluster union has coarse diameter
at most 2a_k times its total cell multiplicity. This is why
BFP10 spends the factor exp(2a_k alpha) per cell. The pinned
root sum is bounded by B_alpha before taking the retained
supremum, and the fixed collar gives the remaining factor.
Every generated many-body term is retained.

## 5. Canonical complete seed outputs

The action theorem has a complete-output counterpart for the
truncated-sampler model. Let A be a finite set of seed ownership
cells, and let f of those seeds satisfy 0<=f<=1. The candidate
centers whose flags can meet those seeds lie in
M_A=N_(a_k)(A). Add a source vertex for 1+w f.

A component containing this vertex consists of it and a cell
set I, every range-2a_k component of I meeting M_A. Its exact
coefficient is z^I P_U(f tilde b_I), bounded by t^|I|.
All components disconnected from it have disjoint seeds and
factor exactly. The external-root form of the BFP11 tree
majorant is at most

\[
 \exp\{B_\alpha[|M_A|+(D_k+1)|I|]\}.
 \tag{BFP13}
\]

Since (D_k+1)B_alpha<1, summing the possible source components
as compatible connected sets meeting M_A bounds the full
weighted source series by exp(2B_alpha|M_A|), just as in
BFC23--BFC25 with the new dependence graph.

For real physical coefficients, removing factors outside
N_R(M_A) therefore gives

\[
 \|\widetilde P_{\Lambda,z}^\tau|_A
       -\widetilde P_{\Lambda\cap N_R(M_A),z}^\tau|_A\|_{\rm TV}
 \le\min\{1,e^{2B_\alpha|M_A|}e^{-\alpha(R+1)}\}.
 \tag{BFP14}
\]

The weighted multiplicity pays the length of every source
cluster reaching outside that neighborhood. The bound is
uniform over all bounded f and hence concerns complete seed
marginals, with no seed alphabet factor. Finite-dimensional
TV limits on the standard Borel seed coordinates are consistent
and define a canonical factor-exhaustion seed law.

The coherent truncated raw output S^[k], and every deterministic
response code computed from it, are finite-range functions of
these seeds and tau. They consequently inherit canonical complete
local output laws. Each designated hard original flag is zero
on that output, because
tilde b_x=b_x(S^[k]) by definition.

This is not arbitrary-boundary uniqueness of the hard seed
specification. Nor does the theorem assert that the exact
untruncated finitary map terminates under every infinite tilted
seed law. Its prior almost-sure termination is used below only
for finite insertion weights, which are absolutely continuous
with respect to that prior.

## 6. Pay the transport using rare positive moments

For the finite profile, put

\[
 W=\prod_{x\in\Lambda}(1+z_x b_x),\qquad
 \widetilde W=\prod_{x\in\Lambda}(1+z_x\widetilde b_x),
 \qquad N=|\Lambda|.
 \tag{BFP15}
\]

Both weights use the same original coefficients and good-chart
mask. Write B_q(s)=1+q(e^s-1). Only active positive centers
need enter the following bad counts; enlarging their number
to N preserves all bounds. From tilde b_x<=b_x+E_x, BFP4,
BFP7, and Cauchy--Schwarz,

\[
\begin{gathered}
 0\le W\le e^{U N_b},\qquad
 0\le\widetilde W\le e^{U(N_b+N_E)},\\
 (P_U W^2)^{1/2}\le B_Q(2U)^{N/2},\\
 (P_U\widetilde W^2)^{1/2}
 \le[B_Q(4U)B_{q_E}(4U)]^{N/4},\\
 M_N=\max\{B_Q(2U)^{N/2},
                 [B_Q(4U)B_{q_E}(4U)]^{N/4}\}.
\end{gathered}
\tag{BFP16}
\]

No independence between the true bad flags and decoder failures
is used. In particular the slow color exponent in q_loc is
needed for the polynomial cluster expansion, but does not
replace the stronger original Q in this transport budget.

The BSI avoidance theorem gives a uniform real lower bound.
Let

\[
\begin{gathered}
 p_0=\delta_0 e^{\eta_{n,r}+2\epsilon_n+27U},\qquad
 p_0\le p(1-p)^{26},\quad 0<p<1,\\
 Z^\tau=P_UW\ge(1-p)^N .
\end{gathered}
\tag{BFP17}
\]

For example p=2p_0 works when p_0<=1/104. The positive
reference has partition function at least one; the full
negative cost is the finite avoidance product. Arbitrary
negative magnitudes, including infinity, are covered.

Let A_fail be the union of E_x over Lambda. Off this event,
W and tilde W are identical. Its prior probability is at most
min(1,Np_E). Each weighted failure mass is at most
sqrt(P_U(A_fail)) M_N. Define

\[
 {\cal R}_N=(1-p)^{-N}M_N,\qquad
 d_N={\cal R}_N\sqrt{\min(1,Np_E)}.
 \tag{BFP18}
\]

The two normalized seed laws have an identical unnormalized
submeasure on A_fail^c. If its mass is c and the two failure
masses are e and f, their normalizers are c+e and c+f. Their
common normalized submeasure has mass at least c/max(c+e,c+f).
It follows that

\[
 \boxed{
 \left\|\frac{WP_U}{Z^\tau}
       -\frac{\widetilde W P_U}{\widetilde Z^\tau}
                         \right\|_{\rm TV}
       \le\min(1,d_N),\qquad
 \left|\frac{\widetilde Z^\tau}{Z^\tau}-1\right|\le d_N.
 }
 \tag{BFP19}
\]

For the second bound, |e-f|<=max(e,f). If d_N<1,

\[
 |\log\widetilde Z^\tau-\log Z^\tau|
          \le-\log(1-d_N).
 \tag{BFP20}
\]

The full insertion volume has entered only through the paid
quantity

\[
 \log{\cal R}_N
 \le N\left[
 -\log(1-p)+
 \max\left\{\tfrac12Q(e^{2U}-1),
             \tfrac14(Q+q_E)(e^{4U}-1)\right\}\right].
 \tag{BFP21}
\]

At fixed U, this is O(N(p+Q+q_E)). It is not the crude
O(UN) exponent. This distinction makes growing-window
transport possible with a bounded coarse seed radius.

## 7. Complete physical outputs and the true retained law

In BFP19, pushing both laws through the same exact map
(tau,U) -> (tau,S(tau,U)) compares their complete raw-spin
laws, even outside the insertion window. The approximate
seed weight in that comparison has a finitary exact decoder.

For the fully local output use S^[k] on the approximate
side instead. For a finite raw target F, the enlarged failure
event is A_fail union {some E_i^[k]=1, i in F cap Sigma_m}.
On its complement both weights and both target outputs agree.
The identical-submeasure argument therefore gives

\[
 \boxed{
 \|P_{\Lambda,z}^\tau|_F
       -\widetilde P_{\Lambda,z}^{\tau,[k]}|_F\|_{\rm TV}
 \le
 \min\left\{1,\,
 {\cal R}_N
 \sqrt{\min(1,Np_E+|F\cap\Sigma_m|\epsilon_k)}
 \right\}.
 }
 \tag{BFP22}
\]

Visible interior spins are identical under the conditional
coupling and incur no decoder-failure term. Complete response
labels or other common local output kernels may be appended
without enlarging this TV bound.

Keep any common probability reference lambda(d tau), including
the actual original critical interior marginal and a common
interior reweighting. The profile may depend locally on tau
but is zero outside its good region. All bounds used above
are uniform in tau, with the deterministic candidate count N.
Integrating the common unnormalized seed submeasure before
normalizing proves BFP19--BFP22 for the two full laws

\[
\begin{gathered}
 P_{\Lambda,z}(d\tau,dS)
  =\frac{\lambda(d\tau)K^\tau(dS)W(\tau,S)}
          {\int Z^\tau\,\lambda(d\tau)},\\
 \widetilde P_{\Lambda,z}^{[k]}
  =(\tau,S^{[k]})_*
       \frac{\lambda(d\tau)P_U(dU)\widetilde W(\tau,U)}
            {\int\widetilde Z^\tau\,\lambda(d\tau)}.
\end{gathered}
\tag{BFP23}
\]

The second retained weight is exactly the complete action
BFP12, relative to the same lambda. It is not the product
of separately averaged activities. Its raw output satisfies
all original designated hard b_x constraints exactly.
Both full retained normalizers are present in BFP23.

Hard constraints and the finite-radius fallback can alter
supports. No two-sided relative entropy between the complete
laws in BFP23 is inferred from their total variation.

## 8. Polynomial windows with bounded coarse range

Fix r, U and a desired alpha. Take the original balanced
delta_0=sqrt(q_0), K=kappa_0 log n+O(1). Then

\[
 p_b=n^{-\kappa_0/1024+o(1)},\qquad
 Q=n^{-\kappa_0/8192+o(1)},\qquad
 p=n^{-\kappa_0/1024+o(1)}.
 \tag{BFP24}
\]

Let N<=C n^s for a fixed s>=0, and choose k so that
p_E<=n^(-L), with

\[
 \kappa_0>8192s,\qquad
 L>\max\{\kappa_0/1024,\;729s\}.
 \tag{BFP25}
\]

For example, writing c_dyn=gamma/(4eb), the choice

\[
 k=\left\lceil c_{\rm dyn}^{-1}
             [(L+2)\log n+\log12]\right\rceil
 \tag{BFP26}
\]

suffices. Since r_k=O(log n)=o(n), for large n one has
a_k=4, c_k=729 and D_k=4912. Thus the dependence graph
and the retained collar ell_0 are fixed in coarse units.

The exact complex criterion BFP10 is eventually satisfied,
with

\[
 B_\alpha=O(n^{-\kappa_0/(1024\cdot729)+o(1)}).
 \tag{BFP27}
\]

Meanwhile N(p+Q+q_E) tends to zero, so R_N tends to one
and d_N=O(n^(-(L-s)/2)). Enlarging the fixed L pays
arbitrarily high polynomial accuracy. The constants and
onset scale are conservative; no useful numerical onset
is claimed.

For a bounded physical window at lattice spacing a,
take n_a dyadic and comparable to a^(-zeta), 0<zeta<1.
The number of intersected coarse cells is

\[
 N_a=O((a m_a)^{-3})=O(n_a^s),\qquad
 s=\frac{3(1-\zeta)}{\zeta}.
 \tag{BFP28}
\]

Its separator target count is O(N_a n_a^2), including a
fixed boundary enlargement. Hence BFP22 has the same
polynomial error scale. The added seed interaction and
local decoder have physical range O(a m_a), which tends
to zero. The integrated tau action is exponentially local
with that shrinking characteristic scale. This does not
remove the exact strong interior reference.

A finite-radius truncation of the integrated action has
the separate uniform pressure error

\[
 \left|\log\widetilde Z_\Lambda^\tau
       -\sum_{\substack{X\subset\Lambda\\
                        \operatorname{diam}X\le R}}
                     \Phi_X^{[k]}(\tau)\right|
       \le N B_\alpha e^{-\alpha R}.
 \tag{BFP29}
\]

The rooted absolute sum BFP12 before the retained collar
proves this by charging each omitted union to one of its
centers. Taking R of order log(1/a) pays any fixed
polynomial pressure accuracy while a m_a R tends to zero.
If this truncated retained weight is coupled to the same
exact conditional seed decoder, every common nonnegative
source weight preserves its bounded log-density error.
That comparison does not simultaneously make the exact
conditional decoder a new finite-range kernel.

## 9. Full fixed source cubes without a critical response modulus

There is a stronger sampling schedule for complete physical
source experiments. Fix any candidate exponent Delta in
(1/2,1), and choose

\[
 \Delta<d<\zeta<1,\qquad
 n_a\asymp a^{-\zeta},\qquad
 k_a=\lceil a^{-d}\rceil,\qquad
 \kappa_0>8192\,\frac{3(1-\zeta)}{\zeta}.
 \tag{BFP30}
\]

Then r_(k_a)=o(n_a), so the same coarse graph, zero-free
criterion and action norm apply. Decoder failures are
bounded by a polynomial prefactor times exp(-c a^(-d)).
The window moment multiplier R_(N_a) tends to one.

The full normalized seed laws have a coupling which agrees
on their entire input record except with probability d_N.
On the common part, at any separator site the probability
of an output discrepancy is at most its exact weighted
failure probability, bounded by R_N sqrt(epsilon_k).
Thus the two raw laws in BFP23 have a global coupling with

\[
 \sup_i\Pr(\sigma_i\ne\widetilde\sigma_i)
       \le d_N+{\cal R}_N\sqrt{\epsilon_k}
       \le {\rm poly}(a^{-1})e^{-c'a^{-d}}.
 \tag{BFP31}
\]

At an interior site only the first term is needed. A
coupling of the entire seed laws exists because their
identical submeasure is on one common probability space;
no per-window coupling is chosen independently.

For a real Schwartz function f, define the same physical
observable in both models,
Phi_a(f)=c a^(3-Delta) sum_i sigma_i f(ai).
The elementary summability
a^3 sum_i|f(ai)|<=C_f and BFP31 give

\[
 E|\Phi_a(f)-\widetilde\Phi_a(f)|
       \le C_f a^{-\Delta}
                    {\rm poly}(a^{-1})e^{-c'a^{-d}}.
 \tag{BFP32}
\]

Every fixed mixed moment difference tends to zero by
telescoping products and using the deterministic bound
|Phi_a(f)|<=C_f a^(-Delta). This is an absolute comparison
of the two prelimit experiments, not a claim that either
moment sequence itself converges.

For a fixed finite test family and a fixed bounded real
source cube, tilt the two respective raw laws by the same
physical source formula X_a=sum_j t_j Phi_a(f_j).
Both source magnitudes are at most C a^(-Delta).
For a bounded Lipschitz test of the observable vector,
coupled numerator differences are bounded by
exp(C a^(-Delta)) times its coupled first-moment error;
each normalizer is at least exp(-C a^(-Delta)).
Normalization therefore gives a bound of the form

\[
 {\rm poly}(a^{-1})
       \exp(Ca^{-\Delta}-c'a^{-d})\longrightarrow0
       \qquad(d>\Delta).
 \tag{BFP33}
\]

The same argument pays every fixed sourced mixed moment,
with another polynomial prefactor. Exact normalizers are
compared; no source-dependent product approximation is
made. The source may be a Schwartz field on the entire
lattice: its absolute sum, rather than compact support,
is what the displayed deterministic bound uses.

All these claims keep the exact common interior reference
lambda. Truncating or changing that critical strong law
is a separate operation and can reintroduce the original
response-modulus problem from BTT. The present theorem
does not bypass that retained-flow problem.

The companion [BSU](balaban-source-uniformity.md) gives a
spatially graded strong reference that avoids that modulus
with a nonuniform global range. Its source comparison is
a separate bounded-tilt argument; no arbitrary hard
seed-posterior locality is inferred from it here.

## 10. Why the radius telescope does not yet close the exact action

It is tempting to write the exact flag as its first local
approximation plus a sum of successive radius corrections.
Every correction is local on a ball of increasing seed
radius, and BRL gives an exponentially small L1 norm
for that radius correction. This produces formal exact
decorated activities, but not the required absolute
cluster criterion.

For a correction using a coarse ball of radius R,
the available probability estimate is of the form
poly(n,R) exp(-c nR). Its incompatibility neighborhood
contains O(R^3) ordinary small-radius activities. If
their positive rooted majorant has nonzero density q,
a volume-based KP root allowance is of order qR^3.
The corresponding necessary budget in that majorant is

\[
 {\rm poly}(n,R)e^{-cnR}e^{c_1qR^3}.
 \tag{BFP34}
\]

It grows at arbitrarily large R for every fixed n and
q>0. Replacing an exponential radius tail by an
exponential volume tail would erase precisely this
obstruction and is not justified by BRL.

BFP34 is a failure of this proposed sufficient
majorant, not a theorem that the old Ising hard action
is nonlocal. An exact all-volume construction would
need additional control of the explored support
volume, a sparse causal-support representation with
a paid overlap cost, or another mechanism canceling
the large-radius interaction with local backgrounds.
None is supplied here.

The completed output is therefore a complete exact
complex/hard action for the local seed approximation,
with explicit transport of the actual old physical
law on growing windows and full fixed source cubes.
The exact infinite-volume old-chart connected
logarithm and critical conformal limit remain open.

## Sources and derivation record

- [BPC](balaban-posterior-chart.md), BPC6--BPC16:
  the original local interior chart, its conditional
  joint rarity and positive moment bound.
- [BSI](balaban-signed-insertion.md), BSI6--BSI15:
  the true hard avoidance normalizer on that chart.
- [BRL](balaban-response-lift.md), BRL3--BRL18:
  the ordinary block sampler, its coherent finite-radius
  approximation and local failure certificates.
- [BFC](balaban-suppression-continuation.md),
  BFC18--BFC26: the adopted complex KP normalization
  and the complete external-root output argument,
  with its Fernandez--Procacci primary-source citation.
- [BCT](balaban-chart-transfer.md), Section 7:
  the preceding old-chart residual interface that
  motivates the present direct seed approximation.

The exact finite-range seed factorization, complete
approximate action, rare-moment transport rather than
an amplitude-volume loss, physical source schedule
and radius/volume obstruction are derived above.
No claim of a newly proved public Ising theorem or
an independent audit of the inherited inputs is made.
