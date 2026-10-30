# Source-uniform physical transport and a spatially graded reference

Date: 2026-10-31 (Asia/Shanghai). Forward continuation from
d1e25d579a822913b0a8e4f9221e7c42dd119034. The complete ENTRY and
root guide were reread. These are author derivations from the
already adopted finite-graph DSS inequality and exact BSG
record representation. No new critical exponent is assumed.

## 1. Two improvements, with different locality conditions

First, BTT's original magnetization modulus controls its physical
truncation error uniformly in every signed real background field.
A balanced auxiliary ghost spin proves the necessary finite
magnetization comparison. This removes the exponential total-source
penalty from the consistent source experiment of one fixed
zero-source approximation. Complete sourced field laws, moments
and log-Laplace jets retain the same original modulus.

Second, if the truncation radius is allowed to grow logarithmically
with distance from one fixed origin, the entire deleted pressure
has a summable global sup norm. The resulting autonomous strong
reference then has an exact bounded density ratio to the original
law, uniformly after every common integrable positive reweighting.
This removes the unknown critical response modulus for this
spatially graded construction.

The tradeoff is explicit. The graded interaction has finitely
many incident terms at each site and vanishing physical range
on every fixed physical compact, but has no uniform finite range
over the whole infinite lattice. A translation-invariant uniform
radius truncation still has the original response-modulus issue.
Neither construction removes the strong critical retained law
or proves the conformal-limit proposition.

## 2. A balanced ghost proves the finite comparison

The public input is the same one recorded in BM Section 2:
on every finite ferromagnetic pair graph with arbitrary signed
real one-spin fields H,

\[
 0\le\operatorname{Cov}_{J,H}(\sigma_i,\sigma_j)
 \le\langle\sigma_i\sigma_j\rangle_{J,0}.
 \tag{BSU1}
\]

This is Ding--Song--Sun, Corollary 1.3, equation (1.4).
Here the graph may include an auxiliary vertex of large degree;
the public theorem is not restricted to separator graphs.

Let G be any finite graph with nonnegative pair couplings J,
let h be any finite real field vector, and let u_i>=0.
Write Z(h) for its counting-measure partition function and
m_x(h) for its magnetization. Add a spin g with ferromagnetic
coupling u_i to each original spin i, and choose its field

\[
 b=\frac12\log\frac{Z(h-u)}{Z(h+u)}.
 \tag{BSU2}
\]

The two unnormalized ghost sector weights are e^b Z(h+u)
and e^(-b) Z(h-u), so both ghost signs have probability one half.
Consequently its covariance with an original spin is

\[
 \operatorname{Cov}_{h,b}(\sigma_x,g)
       =\frac12[m_x(h+u)-m_x(h-u)].
 \tag{BSU3}
\]

On the same enlarged graph at zero external field, global spin
flip gives a balanced ghost and
Cov_0(sigma_x,g)=m_x(u). Apply BSU1 on this enlarged ordinary
pair graph. The result is

\[
 \boxed{
 0\le\frac12[m_x(h+u)-m_x(h-u)]\le m_x(u).
 }
 \tag{BSU4}
\]

All partition functions in BSU2 are finite and strictly positive.
The balancing field is permitted to depend on h and u; it is
an ordinary finite external field. No covariance comparison is
applied to a nonlinear perturbation or a hard-label posterior.
BSU4 is a consequence of the adopted public inequality, not a
claim of a newly discovered general Ising inequality.

## 3. Boundary influence at the original critical coupling

For a finite original raw domain D, let
t_i=beta_c times the number of neighbors of i outside D.
Then plus and minus raw boundaries contribute the fields +t
and -t, respectively. Apply BSU4 to the internal graph with
u_i=t_i+delta, delta>=0. For every signed background h on D,

\[
 \boxed{
 \frac{
 \mu_D^{+,h+\delta}(\sigma_x)
       -\mu_D^{-,h-\delta}(\sigma_x)}2
 \le\mu_D^{+,\delta}(\sigma_x).
 }
 \tag{BSU5}
\]

The right side has homogeneous field delta and plus boundary.
For boxes B_L(x), let

\[
 M_L=\mu_{B_L(x)}^{+,0}(\sigma_x),\qquad
 m_+(\delta)=\mu_{\beta_c,\delta}^{+}(\sigma_0).
 \tag{BSU6}
\]

Their definitions agree with BTT24 and BTT21. The inherited
critical uniqueness gives M_L down to zero and m_+(delta)
down to zero as delta down to zero.

Taking delta=0 in BSU5 shows that the plus/minus boundary
gap at every deterministic sitewise finite real field h is
at most 2M_L. The extremal finite-volume kernels exist by
ordinary attractiveness, even if h is inhomogeneous and
unbounded as a function of the site. Their one-site
differences vanish as the boxes increase. A monotone coupling
then makes their finite joint marginals identical. Thus the
original critical pair model has a unique Gibbs state mu_h
for every such fixed h. Only this model and this consequence
of BSU1 and zero-field critical uniqueness are asserted.

For delta>0, the same box limit yields

\[
 \boxed{
 \frac{
 \mu_{h+\delta}^{+}(\sigma_x)
       -\mu_{h-\delta}^{-}(\sigma_x)}2
       \le m_+(\delta)
       \quad\hbox{uniformly in }h,x .
 }
 \tag{BSU7}
\]

This compares a genuine inhomogeneous-field boundary gap
with the homogeneous modulus by a proved inequality.
It does not identify the two magnetizations.

## 4. Soft nonlinear perturbations at every source

Let U be a soft uniformly summable raw interaction, or any
of BTT's pulled-back record tails, whose one-site log-odds
correction has absolute value at most 2delta:

\[
 \left|\log
  \frac{\widetilde\gamma_i(+\mid\omega)}
       {\widetilde\gamma_i(-\mid\omega)}
       -2h_i-2\beta_c\sum_{j\sim i}\omega_j
 \right|\le2\delta .
 \tag{BSU8}
\]

Fix any Gibbs state tilde mu_h for E_h+U. BTT's finite
common-uniform heat-bath construction places it and the
ordinary mu_h between the same lower and upper Ising
endpoint systems. Attractiveness is used only for those
ordinary endpoints. BSU7 therefore gives a coupling with

\[
 \boxed{
 \Pr(\widetilde\sigma_x\ne\sigma_x)\le m_+(\delta),\qquad
 \|\widetilde\mu_h|_F-\mu_h|_F\|_{\rm TV}
 \le\min\{1,|F|m_+(\delta)\}.
 }
 \tag{BSU9}
\]

This holds for every h and every chosen perturbed Gibbs state.
In particular, it is uniform in source magnitude and sign.
Hard local constraints generally violate BSU8 and are not
included merely because their unconditional events are rare.

For any absolutely summable scalar weights f_x, the same
coupling gives

\[
 E\left|\sum_x f_x(\widetilde\sigma_x-\sigma_x)\right|
       \le2m_+(\delta)\sum_x|f_x|.
 \tag{BSU10}
\]

For k such weights, telescoping the product and bounding the
other factors deterministically gives

\[
 \left|
 \widetilde\mu_h\prod_{j=1}^k\sum_x f_{j,x}\sigma_x
 -\mu_h\prod_{j=1}^k\sum_x f_{j,x}\sigma_x
 \right|
 \le2k\,m_+(\delta)\prod_{j=1}^k\|f_j\|_1.
 \tag{BSU11}
\]

This comparison assumes no uniform scaling moments for either
law. The coupling can depend on h; no simultaneous coupling
over an uncountable source class is needed.

## 5. One fixed zero-source approximation and all its source tilts

Take a fixed reconstructed zero-source law
tilde mu=nu_R^0 K^0 from BTT. Its raw perturbation is the
fixed pullback U=V_R^0 composed with the fixed zero-source
stopping map. Its odds budget is

\[
 \delta_R=C_Tt_R,\qquad
 t_R=Cw_n(1+R/m)^3\rho^{R/2}.
 \tag{BSU12}
\]

For absolutely summable v define the actual normalized tilts

\[
 \mu^v=\frac{e^{\sum_xv_x\sigma_x}\mu}
                  {\mu(e^{\sum_xv_x\sigma_x})},\qquad
 \widetilde\mu^v=
   \frac{e^{\sum_xv_x\sigma_x}\widetilde\mu}
                  {\widetilde\mu(e^{\sum_xv_x\sigma_x})}.
 \tag{BSU13}
\]

The first is the unique ordinary state mu_v. The second is
Gibbs for E_v+U with exactly the same U and delta_R as at
zero source. The source tilt changes the ordinary hidden
decoder to its actual sourced kernel. It is not replaced
by K^0, nor is U silently changed to the separately sourced
truncation error V_R^v.

Define L(v)=log mu(exp(sum v sigma)), with tilde L analogous.
Differentiate along sv, 0<=s<=1. BSU9 bounds the difference
of their sourced spin means by 2m_+(delta_R). Integrating
that derivative proves

\[
 \boxed{
 |\widetilde L(v)-L(v)|
       \le2\|v\|_1m_+(\delta_R).
 }
 \tag{BSU14}
\]

The differentiation and infinite sum are justified by
absolute summability; the source is bounded on every raw
configuration at each fixed choice of v.

For the normalized fields at any candidate Delta in (1/2,1),
put

\[
 X_a(f)=c a^{3-\Delta}\sum_x f(ax)\sigma_x,\qquad
 A_a(f)=c a^{3-\Delta}\sum_x|f(ax)|=O_f(a^{-\Delta}).
 \tag{BSU15}
\]

Take v_a(t)_x=c a^(3-Delta) sum_i t_i f_i(ax), with |t_i|<=S.
Uniformly on this entire real source cube,

\[
\begin{gathered}
 |\widetilde L(v_a(t))-L(v_a(t))|
       \le2S m_+(\delta_R)\sum_i A_a(f_i),\\
 W_1\!\left(
 {\cal L}_{\widetilde\mu^{v_a(t)}}(X_a(g_1),\ldots,X_a(g_k)),
 {\cal L}_{\mu^{v_a(t)}}(X_a(g_1),\ldots,X_a(g_k))\right)
       \le2m_+(\delta_R)\sum_j A_a(g_j),\\
 \left|
 \widetilde\mu^{v_a(t)}\prod_jX_a(g_j)
       -\mu^{v_a(t)}\prod_jX_a(g_j)\right|
       \le2k m_+(\delta_R)\prod_j A_a(g_j).
\end{gathered}
\tag{BSU16}
\]

The Wasserstein metric uses the sum distance on the displayed
finite vector. All Schwartz sums are kept; no spatial cutoff
is needed. These estimates improve the exponential
exp(C a^(-Delta)) source amplification in BTT's earlier
transfer of its zero-source coupling.

For completeness, kth log-Laplace derivatives are cumulants
under these actual sourced laws. The moment-to-cumulant
partition formula and BSU11 give

\[
 |\widetilde\kappa_t(X_1,\ldots,X_k)
                 -\kappa_t(X_1,\ldots,X_k)|
 \le C_km_+(\delta_R)\prod_j A_a(g_j),\qquad
 C_k=2k\sum_{\pi\in{\cal P}([k])}(|\pi|-1)! .
 \tag{BSU17}
\]

This pays every fixed real source jet. It does not supply
a complex zero-free neighborhood or a positive macroscopic
non-Gaussian amplitude.

## 6. What the uniform-radius construction still needs

For all fixed source moments it suffices, for example, to
choose the radius so that

\[
 m_+(\delta_{R_a})
       \le \exp[-(\log(1/a))^2].
 \tag{BSU18}
\]

This is weaker than the exp(-a^(-q)) targets used to absorb
the old source amplification. Qualitative critical uniqueness
alone still does not guarantee it with aR_a tending to zero.

The inherited finite-box certificate is
m_+(u)<=M_L+u|B_L|. If L_a can be chosen with
M_(L_a)<=epsilon_a/2, epsilon_a=exp[-log^2(1/a)], and
a log L_a tending to zero, set
u_a=epsilon_a/(2|B_(L_a)|). Then
a log(1/u_a) tends to zero. BTT's explicit logarithmic
choice of R_a, including its coding factors, gives BSU18
and aR_a tending to zero whenever those geometric factors
also have subexponential logarithms in 1/a.

No quantitative assertion about the required L_a is made.
The next construction instead changes the global range
requirement and uses a direct bounded density ratio.

## 7. Grade the pressure cutoff by spatial location

Use the exact zero-source BSG labelled pressure functions
g_x and their finite-patch approximants g_(x,L). Its local
canonical bonds, base terms and timed admissibility space
Omega are kept exactly. For every separator anchor x,

\[
 \|g_x-g_{x,L}\|_\infty
 \le e_L=C_0\rho^{L-1},\qquad
 C_0=2\cdot6^2\beta_c^2\chi,\quad L\ge1.
 \tag{BSU19}
\]

Let o(x) be the coarse ownership cell. Choose p>3, fix
lambda=-log rho, and set

\[
 R_x=R_z:=R_0+
      \left\lceil\frac p\lambda\log(2+\|z\|_\infty)\right\rceil,
 \quad z=o(x),\quad R_0\ge1,\qquad
 S_p=\sum_{z\in\mathbb Z^3}(2+\|z\|_\infty)^{-p}<\infty.
 \tag{BSU20}
\]

There are w_n=3n^2+3n+1 possible separator anchors per
ownership cell. Keep at x precisely the BSG pressure
shells through R_x. Their sum is g_(x,R_x). The global
error is the uniformly convergent continuous function

\[
 V(\mathcal R)=\sum_{x\in\Sigma_m}
        [g_{x,R_x}(\mathcal R)-g_x(\mathcal R)],\qquad
 \boxed{\ \|V\|_\infty\le
 \varepsilon_{\rm gr}:=C_0w_n\rho^{R_0-1}S_p.\ }
 \tag{BSU21}
\]

Uniform convergence follows by BSU19 and the summable
majorant. Thus this is a global error bound, not just a
supremum interaction norm through one root. The deleted
labelled shells are absolutely summable over all anchors:
their total sup norm is at most
((1+rho)/(1-rho)) epsilon_gr, using BSG9.
This justifies matching finite conditional action
differences with the global function V.

Let Phi_gr be the resulting spatially graded interaction.
Every remaining potential is an original finite BSG
pressure shell, so its per-site summability is bounded
by the old norm. Moreover each fixed coarse site belongs
to only finitely many remaining supports. Indeed an
anchor z whose retained support meets a fixed bounded
set must satisfy a bound of the form

\[
 {\rm dist}_\infty(z,W)
       \le 3+\frac{R_0+2}{m}
          +\frac p{\lambda m}\log(2+\|z\|_\infty).
 \tag{BSU22}
\]

The left side grows linearly in the distance of z,
whereas the right grows logarithmically. Only finitely
many anchors and finitely many shells at each anchor
can meet W. Thus the new reference has a finite
dependence neighborhood at every location. Its
maximal dependence range over all locations is
unbounded, and it is not translation invariant.

## 8. Autonomous Gibbs law and complete common reweightings

Let nu_stop be the unique exact zero-source BSG record
law. The graded specification is defined by the finite
local functions just described, with all crossing
terms and the same hard timed constraints. Its unique
Gibbs state is

\[
 \boxed{
 \nu_{\rm gr}(d\mathcal R)
   =\frac{e^{V(\mathcal R)}}{\nu_{\rm stop}(e^V)}
                 \nu_{\rm stop}(d\mathcal R).
 }
 \tag{BSU23}
\]

To verify this identity, the finite conditional
variation of V is precisely the variation of
Phi_gr-Phi, by the absolute shell sum. A bounded
global tilt therefore takes every Gibbs state of
Phi to one of Phi_gr. Conversely multiplication
by e^(-V) takes any Gibbs state of Phi_gr back to
one of Phi. The latter state is nu_stop by BSG's
critical correspondence. This proves existence,
uniqueness and the exact displayed law of the
autonomous graded specification. Its definition
does not require an initial sample from nu_stop.

The hidden decoder is unchanged within a record
fiber. Reconstructing with its exact K^0 gives

\[
 \mu_{\rm gr}(d\sigma)
       =\frac{e^{V(T\sigma)}}{\mu(e^{V\circ T})}\mu(d\sigma),
 \tag{BSU24}
\]

where T is the fixed zero-source stopping map.
This is an identity on the full infinite spin
configuration space.

Let F>=0 be any common complete measurable weight
with 0<mu(F)<infinity. Its graded normalizer is
also finite and positive. The two normalized F
tilts still differ only by the bounded function
V composed with T. The bounded-oscillation
log-normalizer argument proves

\[
 \boxed{
 \begin{gathered}
 D(\mu_{\rm gr}^F\Vert\mu^F),\
 D(\mu^F\Vert\mu_{\rm gr}^F)
       \le\varepsilon_{\rm gr}^2/2,\\
 \|\mu_{\rm gr}^F-\mu^F\|_{\rm TV}
       \le\min\{1,\varepsilon_{\rm gr}/2\},\\
 \left|\log\frac{\mu_{\rm gr}(F)}{\mu(F)}\right|
       \le2\varepsilon_{\rm gr}.
 \end{gathered}}
 \tag{BSU25}
\]

The KL constant follows because the logarithmic
unnormalized tilt has oscillation at most
2 epsilon_gr: its interpolating variance is at
most epsilon_gr^2, and integrating t or 1-t
over [0,1] gives one half. These are full-law
bounds, including every output projection.

This step allows real Schwartz magnetic sources,
complete nonlinear weights and rare positive-
probability event conditioning. It does not
create a conditional mixing theorem for those
posteriors. In a magnetic experiment the actual
source-dependent hidden kernel must still be
used. No zero-source decoder is substituted
after the tilt.

## 9. Shrinking physical range without a response rate

Fix p>3. For any chosen error epsilon_a>0 it
is enough to take

\[
 R_0(a)\ge1+
 \lambda^{-1}\log\frac{C_0w_{n_a}S_p}{\epsilon_a}.
 \tag{BSU26}
\]

For example, n_a comparable to a^(-zeta),
0<zeta<1, fixed stopping parameters, and
epsilon_a=exp[-log^2(1/a)] give
R_0(a)=O(log^2(1/a)).

Consider all supports meeting a fixed physical
compact in [-A,A]^3. Their coarse anchor sizes
are O(A/(a m)+R_0/m+log(1/a)/m+1), by BSU22.
The largest raw extent of such a remaining
pressure term, including the original local
canonical range, is at most

\[
 C_{p,\lambda,A}\,[m+R_0+\log(1/a)].
 \tag{BSU27}
\]

After raw pullback also include the stopping
coding radius m d_T. Hence the physical
dependence range on each compact tends to
zero provided

\[
 am d_T\longrightarrow0,\qquad aR_0\longrightarrow0.
 \tag{BSU28}
\]

These conditions hold in the displayed power-cell
schedule at fixed stopping parameters. There is
no inverse magnetization or boundary-decay
condition in this graded construction.

For every bounded finite Schwartz source cube,
BSU25 gives whole-law TV at most epsilon_a/2
and log-normalizer error at most 2epsilon_a.
For any fixed collection of k Schwartz
observables, their deterministic absolute bound
is the product of the A_a's from BSU15, so

\[
 \sup_t\left|
 \mu_{\rm gr}^{v_a(t)}\prod_{j=1}^kX_a(g_j)
 -\mu^{v_a(t)}\prod_{j=1}^kX_a(g_j)\right|
 \le\epsilon_a\prod_{j=1}^k A_a(g_j)
 =O(a^{-k\Delta}\epsilon_a).
 \tag{BSU29}
\]

In particular the superpolynomial schedule
pays every fixed mixed moment and every fixed
real source jet. Pushing the zero-source TV
bound through the full distribution-valued
field also preserves any proposed S' law
limit. Existence, non-Gaussianity and conformal
covariance of that limit remain unproved.

## 10. Combine the reference with the local response decoder

The companion [BRY](balaban-response-locality.md)
compares the exact and finite-range decoders
under their actual physical source tilts,
uniformly over the strong input record law.
Use it with nu_gr. The exact decoded law is
BSU24, and its comparison with the original
physical source law is BSU25. The triangle
inequality and BRY's separately paid map
mismatch therefore give an autonomous local
latent approximation with:

- superpolynomial source-normalizer error;
- superpolynomial complete raw-marginal
  error on every fixed physical window;
- vanishing errors for every fixed sourced
  Schwartz mixed moment;
- bounded coarse decoder range and vanishing
  physical dependence range on each compact.

The graded record interaction, its hard
compatibility equations, independent seed
priors and the local output equations specify
the zero-source latent law. All source tilts
are applied to that same law. The record
range varies with location as BSU20; this
combined construction is not a translation-
invariant uniform finite-range model.

Alternatively, keeping the uniform-radius
BSG reference and applying BRY leaves only
BSU16's polynomially weighted m_+(delta_R)
term in addition to its decoder error.
No exponential total-source penalty is
needed for either error in that construction.

The complete code-only action, fixed-scale
old hard residual connected logarithm,
critical retained-flow closure and the
original conformal-limit theorem remain
separate open problems.

## Derivation sources

- Ding, Song and Sun,
  [A New Correlation Inequality for Ising Models
  with External Fields](https://arxiv.org/abs/2107.09243v3),
  Corollary 1.3, equation (1.4). The finite
  arbitrary-pair-graph statement is the same
  adopted input recorded in
  [BM Section 2](balaban-separator-mass.md).
- [BSG](balaban-stopping-gibbs.md), BSG6--BSG17
  and its critical Gibbs correspondence:
  uniform prefix-pressure localization,
  exact labelled shells, timed fibers and
  uniqueness of the actual record law.
- [BTT](balaban-truncation-transport.md),
  BTT6--BTT27: soft perturbation pullback,
  simultaneous endpoint coupling and the
  original critical response modulus.
- [BRY](balaban-response-locality.md):
  the actual source-tilted local decoder
  and its complete output error estimates.

The balanced-ghost argument, uniform-source
application and spatially summable pressure
cutoff are derived above. The source statement
of the public covariance input is inherited;
no new independent proof audit or public
theorem novelty claim is made.
