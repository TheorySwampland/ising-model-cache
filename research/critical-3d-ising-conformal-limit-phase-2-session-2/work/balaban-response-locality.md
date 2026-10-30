# Source-stable local response reconstruction on the same latent law

Date: 2026-10-31 (Asia/Shanghai). Forward continuation from
d1e25d579a822913b0a8e4f9221e7c42dd119034. The complete ENTRY and
repository guide were read. The ordinary mass and BRL sampler
inputs are adopted at their stated scope; they are not audited
again here. The original conformal-limit proposition remains open.

## 1. The new source interface

BRL constructed a coherent local approximation to the complete
hidden decoder, but its failure bounds used independent seed
priors. A physical source tilts those seeds and their strong
record jointly. Keeping the unweighted failure estimate after
that tilt would not be justified.

This note pays that change of measure. Conditional on the
strong record, a local source applied to the finite-range
decoder affects a failure event only through nearby source
oscillations. All far factors cancel by independence of the
underlying seed families. The resulting joint error bound is
uniform in the retained law and in the total far-source volume.

The exact and local source likelihoods differ only on the
decoder's failure cells, apart from any prescribed code
quantization error. Their complete exponential moments give
normalizer and two-sided relative-entropy comparisons on the
same latent probability space. Thus one obtains a consistent
source experiment from one fixed approximate zero-source law,
rather than a separately chosen decoder at each source.

For all bounded cubes of finitely many Schwartz sources,
the actual full sourced field laws and every fixed mixed
moment are approximated with superpolynomially small errors
by a channel of vanishing physical range. This statement keeps
the exact strong stopping-record law. Truncating that strong
law remains a separate BTT comparison.

## 2. Fixed latent space, local errors and source functions

Let lambda be any probability law on admissible BSG stopping
records R. Conditional on R, use the independent product
randomness U of BRL and the same zero-source maps

\[
 \sigma=\sigma(R,U),\qquad
 \widehat\sigma=\sigma^{[k]}(R,U),\qquad
 {\cal P}_0(dR,dU)=\lambda(dR)P_U(dU).
 \tag{BRY1}
\]

The exact conditional output is K_R^0. Both maps preserve the
whole rectangular stopping fiber. All fields used as sources
below are likelihoods of these fixed maps; they do not change
the sampling map or its prior.

For a raw support associated with cell x, choose a local
failure flag E_x. It is one if any queried spin's BRL
calculation fails. We require

\[
\begin{gathered}
 f_x(\sigma)=f_x(\widehat\sigma)\quad\hbox{when }E_x=0,\\
 \sup_R P_U(E_x=1\mid R)\le p_k,\qquad
 E_x,\ \widehat f_x(R,U)\text{ use seeds only in }N_{a_k}(x),\\
 c_k=(2a_k+1)^3 .
\end{gathered}
\tag{BRY2}
\]

The source function f_x is a complete bounded real function
of its specified raw output. The local version hat f_x may
be f_x(hat sigma) itself or a finite response-code
approximation to it. Suppose, uniformly on all raw records,

\[
 {\rm osc}\, f_x\le A_x,\qquad
 |f_x(\omega)-g_x(\omega)|\le\varepsilon_x,\qquad
 \widehat f_x=g_x(\widehat\sigma).
 \tag{BRY3}
\]

Consequently osc_U hat f_x at fixed R is at most
B_x=A_x+2 epsilon_x. It also follows pointwise that

\[
 |f_x(\sigma)-\widehat f_x|
       \le\varepsilon_x+A_xE_x .
 \tag{BRY4}
\]

The support neighborhood in BRY2 includes the deterministic
code evaluation, which is local in its raw faces. For one
ownership separator block S_x, use

\[
\begin{gathered}
 w_n=3n^2+3n+1,\qquad p_k=\min(1,w_n\epsilon_k),\\
 r_k=(k+1)\ell,\quad
 \epsilon_k=e^{-\gamma k/(4eb)}+4^{-k},\quad
 a_k=3+\lceil r_k/m\rceil,\quad m=n+1,
\end{gathered}
\tag{BRY5}
\]

with the BRL constants ell=323, b=6ell^2 and gamma>1/2.
For a six-face response support replace w_n by 6n^2.
No output-alphabet cardinality enters p_k.

Initially take a finite source family. An arbitrary common
record-only source V(R) can be present in both experiments.
Define their actual normalized latent laws by

\[
\begin{gathered}
 X=V(R)+\sum_x f_x(\sigma),\qquad
 \widehat X=V(R)+\sum_x\widehat f_x(R,U),\\
 {\cal P}=\frac{e^X{\cal P}_0}{Z},\qquad
 {\cal Q}_k=\frac{e^{\widehat X}{\cal P}_0}{\widehat Z_k},
 \qquad Z={\cal P}_0(e^X),\quad
 \widehat Z_k={\cal P}_0(e^{\widehat X}).
\end{gathered}
\tag{BRY6}
\]

All normalizers are exact. Assume they are finite and positive.
The same results extend to countable families whose source
sums converge absolutely in supremum norm, with
sum A_x and sum epsilon_x finite, by finite-family limits.
A common integrable record tilt may equivalently be absorbed
into lambda before applying the argument.

## 3. Actual source-tilted failure probabilities

Let

\[
 {\cal B}_k=\sup_x\sum_{y:\|y-x\|_\infty\le2a_k}B_y,
 \qquad r=p_ke^{{\cal B}_k}<1,\qquad
 q=r^{1/c_k}.
 \tag{BRY7}
\]

The letter r here is a failure parameter, not the BSG
stopping-patch radius or the microscopic radius r_k.
For a uniform source oscillation B_*,
cal B_k<=(4a_k+1)^3 B_*.

For a finite target I contained in one seed color, its error
events use disjoint noise families after R is fixed. Split
the approximate source factors into centers within distance
2a_k of I and all other centers. The latter depend on seeds
disjoint from every E_x, x in I. The total near log-weight
oscillation is at most sum_(x in I) sum_(y near x) B_y.
Bounding that near weight in numerator and denominator gives

\[
 {\cal Q}_k(E_I=1\mid R)
 \le e^{|I|{\cal B}_k}
           P_U(E_I=1\mid R)
 \le r^{|I|}\quad(I\hbox{ in one color}).
 \tag{BRY8}
\]

The conditional record law in the first term is already the
actual one under cal Q_k. The bound is pointwise in R, so
averaging preserves it irrespective of that strong marginal.
The record-only source V cancels in this conditional ratio.

For a general I take a largest residue class modulo 2a_k+1.
It contains at least |I|/c_k requested cells. Thus

\[
 \boxed{\quad
 {\cal Q}_k(E_I=1)\le q^{|I|},\qquad
 {\cal Q}_k(E_x=1)\le r.
 \quad}
 \tag{BRY9}
\]

The sharper singleton bound r is retained separately. Only
the joint estimate loses the color exponent. No independence
is asserted under cal Q_k itself. In particular the argument
does not reuse BRL's original product seed prior after a tilt.

This theorem allows arbitrary finite remote source volume.
It pays only its local oscillation cal B_k. For general hard
source factors the finite oscillation hypothesis is absent;
BRY9 is not an arbitrary hard response-posterior theorem.

## 4. Complete likelihood and normalizer bounds

Put

\[
 \varepsilon=\sum_x\varepsilon_x,\qquad
 D_E=\sum_x A_xE_x,\qquad
 d=X-\widehat X,\qquad |d|\le\varepsilon+D_E .
 \tag{BRY10}
\]

Expanding the positive generating polynomial and applying
BRY9 to each joint error event gives

\[
\begin{gathered}
 {\cal Q}_k e^{tD_E}\le M(t),\qquad
 M(t)=\prod_x[1+q(e^{tA_x}-1)],\qquad
 L(t)=\log M(t),\quad t\ge0,\\
 {\cal Q}_kD_E\le r\sum_xA_x=:B_0 .
\end{gathered}
\tag{BRY11}
\]

The second line uses the sharper singleton estimate. At
fixed t>=0, the expansion also bounds its first two
derivatives term by term:

\[
 {\cal Q}_k(D_Ee^{tD_E})\le M'(t),\qquad
 {\cal Q}_k(D_E^2e^{tD_E})\le M''(t).
 \tag{BRY12}
\]

This does not differentiate an arbitrary inequality. In the
finite expansion, every coefficient and its first two
derivatives in t are nonnegative: the factors are
e^(t A_x)-1 with A_x>=0. Monotone limits prove the summable
case as well.

Jensen supplies the lower bound and BRY11 the upper bound:

\[
 -\varepsilon-B_0
 \le\log\frac{Z}{\widehat Z_k}
 \le\varepsilon+L(1),\qquad
 \left|\log\frac{Z}{\widehat Z_k}\right|
       \le\varepsilon+L(1).
 \tag{BRY13}
\]

For the last inequality, note r<=q and
log[1+q(e^A-1)]>=qA, so B_0<=L(1).
This compares the complete source normalizers, with the
same actual retained marginal integrated on both sides.

## 5. Two-sided latent entropy without the total-source penalty

Set

\[
\begin{gathered}
 S_1=L'(1)
   =\sum_x A_x
       \frac{q e^{A_x}}{1+q(e^{A_x}-1)},\\
 S_2=L''(1)
   =\sum_x A_x^2\pi_x(1-\pi_x),\qquad
 \pi_x=\frac{q e^{A_x}}{1+q(e^{A_x}-1)},\\
 {\cal V}
   =e^{2\varepsilon+B_0+L(1)}
          [(\varepsilon+S_1)^2+S_2].
\end{gathered}
\tag{BRY14}
\]

The pi_x here are numerical Bernoulli parameters, unrelated
to the BFC face risks. Then

\[
 \boxed{\quad
 D({\cal P}\Vert{\cal Q}_k),\
 D({\cal Q}_k\Vert{\cal P})\le\tfrac12{\cal V}.
 \quad}
 \tag{BRY15}
\]

To prove this, let f(t)=log cal Q_k(e^(td)), 0<=t<=1.
Jensen gives f(t)>=-t(epsilon+B_0). On the other hand,
BRY10--BRY12 give

\[
\begin{split}
 f''(t)
 &={\rm Var}_t(d)
 \le
 \frac{{\cal Q}_k[e^{td}d^2]}{{\cal Q}_k(e^{td})}\\
 &\le e^{2\varepsilon+B_0}
       {\cal Q}_k[e^{D_E}(\varepsilon+D_E)^2]
 \le {\cal V}.
\end{split}
\tag{BRY16}
\]

The two directed entropies are respectively
integral_0^1 t f''(t)dt and
integral_0^1 (1-t)f''(t)dt. This proves BRY15, including
the full joint record/noise law and its changed record marginal.

For a simpler explicit budget, if A_*=sup A_x, then

\[
\begin{gathered}
 L(1)\le q e^{A_*}\sum_xA_x,\quad
 S_1\le q e^{A_*}\sum_xA_x,\quad
 S_2\le q e^{A_*}\sum_xA_x^2,\\
 {\cal V}\le
 e^{2\varepsilon+(r+qe^{A_*})\sum A_x}
 \left[
   \left(\varepsilon+qe^{A_*}\sum A_x\right)^2
              +qe^{A_*}\sum A_x^2
 \right].
\end{gathered}
\tag{BRY17}
\]

The exponential contains the spent decoder-error budget
q sum A_x, rather than the unweighted total source amplitude.
The regime q sum A_x tending to zero will be used below.
A small local failure probability alone does not make the
global error small in an unrestricted growing volume.

The exact sourced law also has paid error activities.
Expanding e^(D_E) with the indicators E_I already present
and using BRY9 proves

\[
 {\cal P}(E_I=1)
 \le e^{2\varepsilon+B_0+L(1)}
          \prod_{x\in I}
          \frac{qe^{A_x}}{1+q(e^{A_x}-1)}.
 \tag{BRY18}
\]

Indeed repeated error indicators collapse using E_x^2=E_x.
The factor for x in I becomes q e^(A_x), while the other
factors give M(1). Division by the normalizer uses
BRY13's lower bound. The single displayed global prefactor
is not charged once per cell or component.

## 6. Complete outputs and connected failure weights

BRY15 compares measures on a common latent space. Exact
and approximate raw outputs use different maps on that
space, so a separate coupling step is necessary.

Let F be a finite raw target, and let J(F) be any set of
error cells covering all its possibly hidden sites.
At visible sites the two outputs agree identically.
Pinsker, followed by BRY9's singleton bound, gives

\[
 \boxed{\quad
 \|{\cal L}_{\cal P}(\sigma_F)
       -{\cal L}_{{\cal Q}_k}(\widehat\sigma_F)\|_{\rm TV}
 \le\min\{1,\tfrac12\sqrt{\cal V}+r|J(F)|\}.
 \quad}
 \tag{BRY19}
\]

The same reasoning applies to any complete finite response
output determined by these raw targets. It also compares
joint outputs with the entire retained record. The latent
KL bound is not silently asserted for the two different
raw pushforwards, whose supports may differ.

If an observable A satisfies
|A(sigma)-A(hat sigma)|<=sum_x a_x E_x, then its expected
map error under cal Q_k is at most r sum a_x. For bounded
test functions of several such observables the probability
measure error is at most sqrt(cal V), plus this map-error
budget when the test is one-Lipschitz.

For a connected error set C, append any common positive
subprobability kernel M_C with its complete raw or code
outputs and any selection bounded by one. Under cal Q_k
its error submeasure has mass at most q^|C|. Under cal P
it has mass at most A_err q_1^|C|, where

\[
 A_{\rm err}=e^{2\varepsilon+B_0+L(1)},\qquad
 q_1=\sup_x\frac{qe^{A_x}}{1+q(e^{A_x}-1)}.
 \tag{BRY20}
\]

The 26-neighbor connected count consequently gives

\[
 \sum_{C\ni0,\ C\ {\rm connected}}
       e^{\alpha|C|}\|{\mathsf E}_C\|_{\rm TV}
 \le A_{\rm err}\frac{t}{1-676t},
 \qquad t=e^\alpha q_1,\quad676t<1
 \tag{BRY21}
\]

under cal P, with the obvious A_err=1,q_1=q version under
cal Q_k. These are full joint submeasures, not products of
separately conditioned component laws.

## 7. Complete Schwartz-source experiments at vanishing range

Now take lambda=nu_stop, the exact zero-source stopping
record law. BRL reconstructs the precise original critical
state mu from BRY1. Fix any candidate
Delta in (1/2,1), c>0, real Schwartz functions
f_1,...,f_j, and a compact coefficient cube |t_l|<=T.
At lattice spacing a define the actual absolutely summable
source

\[
 h_i^{(a,t)}
 =c\,a^{3-\Delta}\sum_{l=1}^j t_l f_l(ai),
 \quad
 X_{a,t}(\sigma)=\sum_i h_i^{(a,t)}\sigma_i .
 \tag{BRY22}
\]

Use the fixed approximate zero-source spin law
hat mu_(a,k)=law_(nu_stop tensor P_U)(hat sigma).
Its sourced experiment is its full tilt by the same
function X_(a,t). It is not defined by choosing a new
decoder or a different stopping law at each t.

All interior spins are visible. Put their source in V(R),
and group separator sources by ownership blocks S_x:

\[
 f_x(\sigma)=\sum_{i\in S_x}h_i^{(a,t)}\sigma_i,
 \qquad
 \widehat f_x=f_x(\widehat\sigma),\qquad
 A_x=2\sum_{i\in S_x}|h_i^{(a,t)}|,\quad
 \varepsilon_x=0 .
 \tag{BRY23}
\]

This includes revealed separator spins harmlessly; only
the actual hidden spins can fail. The countable source
family is absolutely summable for each a, so BRY6--BRY21
apply by finite-family limits.

If am<=1, elementary ownership-cube counting for Schwartz
functions gives, uniformly in the coefficient cube,

\[
 A_*\le C a^{3-\Delta}n^2,\qquad
 \sum_xA_x\le C a^{-\Delta}n^{-1},\qquad
 \sum_xA_x^2\le C a^{3-2\Delta}n .
 \tag{BRY24}
\]

For example, each ownership block has w_n separator sites.
Bound the local Schwartz supremum by
C(1+am|x|)^(-s) with s>3. Summing this envelope costs
C(am)^(-3), giving the first-moment bound. Squaring the
block supremum and summing with the same estimate gives
the displayed second-moment bound. This is a geometric
count, not a critical correlation estimate.

Choose n_a dyadic and comparable to a^(-zeta), with any
fixed 0<zeta<1. Set L=log(1/a) and

\[
 k_a=\lceil C_0 L^2\rceil,\qquad C_0>0\text{ fixed}.
 \tag{BRY25}
\]

The large fixed BRL constants remain in the estimates;
no efficiency claim is intended. One has r_(k_a)=O(L^2)
and r_(k_a)/n_a to zero. Thus a_(k_a)=4 and c_(k_a)=729
for sufficiently small a. Moreover

\[
\begin{gathered}
 \log p_{k_a}
 \le-\frac{\gamma C_0}{4eb}L^2+O(L),\\
 {\cal B}_{k_a}\le17^3A_*
       =O(a^{3-\Delta-2\zeta})\longrightarrow0,\\
 q_a,\ r_a=o(a^M)\quad\hbox{for every fixed }M>0.
\end{gathered}
\tag{BRY26}
\]

The positivity of 3-Delta-2zeta follows from Delta<1 and
zeta<1. Both the cell size am and the decoder's physical
radius a r_(k_a) tend to zero. The source experiment's
additional channel range is bounded in coarse cells.

Equations BRY17 and BRY24 then imply, uniformly for
|t_l|<=T and for every fixed M,

\[
 {\cal V}_a=o(a^M),\qquad
 \left|\log\frac{\mu(e^{X_{a,t}})}
                        {\widehat\mu_{a,k_a}(e^{X_{a,t}})}
 \right|=o(a^M).
 \tag{BRY27}
\]

This does not assume the source normalizers themselves
are bounded uniformly in a. Their complete ratio is
controlled by the spent error energy.

On a bounded physical box, |J(F)|=O((am)^(-3)+1).
Thus BRY19 compares the full sourced raw-spin marginal
there with superpolynomially small total variation.
It includes all microscopic outputs in that box, not
only the source observables.

For a Schwartz test f define the usual normalized field
Phi_a(f)=c a^(3-Delta) sum_i sigma_i f(ai), and its
approximate counterpart from hat sigma. The map error
is confined to separator blocks. The same count as in
BRY24 gives

\[
 E_{{\cal Q}_{k_a}}
       |\Phi_a(f;\sigma)-\Phi_a(f;\widehat\sigma)|
       \le C_f r_a a^{-\Delta}n_a^{-1}.
 \tag{BRY28}
\]

Combining this with the complete latent comparison
shows convergence of the bounded-Lipschitz distance
between every finite vector of sourced Schwartz fields.

For moments, the deterministic bound
|Phi_a(f)|<=C_f a^(-Delta) and the product telescope give
for every fixed degree d and tests g_1,...,g_d,

\[
\begin{split}
 \bigg|
 E_{\mu_{a,t}}\prod_{l=1}^d\Phi_a(g_l)
 -E_{\widehat\mu_{a,k_a,t}}
                   \prod_{l=1}^d\widehat\Phi_a(g_l)
 \bigg|
 &\le C a^{-d\Delta}
          [\sqrt{{\cal V}_a}+r_a/n_a]
 \longrightarrow0 .
\end{split}
\tag{BRY29}
\]

The two states are the full source tilts of their
respective fixed zero-source laws. This compares every
fixed moment without assuming that either sequence has
already been proved to converge. It supplies neither
the Ising exponent nor the original non-Gaussian limit.

## 8. Finite response codes and sourced interior reconstruction

For a cell interior source X_Q, let
Gamma_Q(S)=log K_(Q,0)^S(e^(X_Q)) and let
g_(C_Q(S)) be its BRS finite code approximation. Then

\[
 {\rm osc}\,\Gamma_Q\le2\|X_Q\|_\infty,\qquad
 |\Gamma_Q(S)-g_{C_Q(S)}|\le\varepsilon_Q .
 \tag{BRY30}
\]

Apply BRY2 with the six-face failure event,
f_Q=Gamma_Q, and hat f_Q=g_(C_Q(hat S)).
The near oscillation is paid with
B_Q=2||X_Q||_infinity+2 epsilon_Q.
All source normalization, latent entropy and complete
error-activity bounds above remain valid with the
explicit epsilon=sum epsilon_Q.

To obtain physical sourced spins, project each latent
law to its relevant separator output and append the
same actual source-dependent interior kernels
K_(Q,X_Q)^S. A common kernel contracts total variation.
In the coupling for the two separator maps, interiors
can be coupled identically wherever their adjacent
separator faces agree. Thus BRY19 applies to complete
physical outputs after enlarging J(F) to include the
required face cells.

For an infinite family, require the corresponding
source and approximation sums to be summable; for a
growing family their summed epsilon remains explicit.
The previous fixed-radius code accuracy does not
automatically make this growing total error vanish.
The direct raw-source schedule in Section 7 has
epsilon=0 and makes no unproved code-alphabet claim.

The original auxiliary tau record need not equal the
stopping record of the newly sampled sourced interiors.
It serves to construct the separator measure; appending
the exact sourced conditional interior law is a separate
physical reconstruction operation.

## 9. Strong-action truncation and what remains open

The failure and entropy theorems hold for every record
law lambda, including an arbitrary chosen Gibbs state
of a truncated BSG action. In that case they compare
its exact reconstructed spin law with its local-decoder
approximation and compare their complete source tilts.
They do not compare that exact reconstruction with mu.

For that latter step BTT still supplies the original
critical response modulus or, in common-boundary
finite volumes, its deterministic tail-action budget.
This note removes an additional source-amplification
loss from the decoder approximation. It does not remove
the remaining strong-record truncation hypothesis.

The companion [source uniformity](balaban-source-uniformity.md)
gives two further options for that separate step: its balanced
ghost comparison removes exponential source amplification at
the original response modulus, while BSU25's spatially graded
truncation is one globally bounded tilt and pays complete
source comparisons without that modulus. Its Section 10
composes the graded strong law with the present decoder.
The resulting latent approximation is locally finite, with
vanishing physical range on each compact. The graded strong
range is unbounded across the whole lattice and is not
translation invariant; it is not a uniform finite-range
critical approximation.

Nor does it integrate the strong record out of the
response representation. All of its critical
correlations and its exact source normalizer remain
present. A code-only local Gibbs action, arbitrary hard
response-posterior locality, critical retained-flow
closure and the original conformal-limit proposition
remain open.

## Derivation inputs

- [BRL](balaban-response-lift.md), BRL1--BRL22 and BRL31--BRL34:
  exact coherent hidden sampling, compatible finite-range
  truncation, local seed supports and source-scope warning.
- [BRS](balaban-resolution-stopping.md), BRS20--BRS22:
  all-record finite response approximation and the exact
  source-dependent interior reconstruction.
- [BSG](balaban-stopping-gibbs.md): the actual strong
  stopping law, rectangular fibers and original-model
  physical reconstruction.
- [BTT](balaban-truncation-transport.md): the separate
  strong-action truncation comparison retained in Section 9.

The new steps are the local near/far source cancellation
on the actual tilted seed law, positive failure-energy
moments, full latent entropy and exact-normalizer budgets,
complete sourced outputs, and the uniform Schwartz-source
schedule. They use finite conditional probability,
positive series and the entropy chain/interpolation
identities proved above; no new external coding theorem
or literature novelty assertion is invoked.
