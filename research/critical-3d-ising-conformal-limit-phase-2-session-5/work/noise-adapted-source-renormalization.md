# Noise-adapted source renormalization and nearly linear record budgets

Date: 2026-10-28 (America/Los_Angeles). Session-5 forward exploration
from `main@1f531937af2adc23b6327716f3c21a77b242da7f`.
The complete unit entry and root guide were reread. This note uses
the new companion analytic conditional-emission theorem as an input;
it does not reprove that theorem or independently review the earlier
GT, SC, CA, and FE notes. No other unit is modified.

## 1. The new interface

The analytic compression theorem changes the accuracy/record tradeoff:
arbitrarily high fixed polynomial accuracy now costs only a squared
logarithm of the physical block side. This allows a nearly linear
total record budget while preserving complete growing-window physical
source laws, all fixed nonlinear responses, and a diagonal random
tempered-distribution field.

The argument below uses complete finite-window source KL and Laplace
budgets. It does not infer unbounded moments from total variation and
does not assume that moment quadrature is close in latent Wasserstein
distance. Its field comparison uses the already proved original-to-
Gaussian field bridge, together with a new uniform moment argument
for the decoded law.

A second extension allows the Gaussian observation noise to decrease
under exact block summation. The physical noise coefficient is then
conserved. Thus the terminal block mesh need only satisfy `L_final/R
-> 0`; the sufficient `L_final << R^(2/3)` restriction applies to a
fixed positive reset noise, not to the minimum-noise composition.
Every complete source error still has one initial budget and no factor
depending on the number of RG steps.

The integer physical sequence throughout this note is normalized by
the actual standard deviation `s_R=sqrt(V(R))`. References to the
entire mesh mean all sufficiently large integer `R` in that
normalization. They do not establish the original prescribed
pure-power normalization or a unique limit as arbitrary continuum
lattice spacings tend to zero.

The exact correlated code prior remains retained. Neither record
entropy nor this source-law result supplies a uniformly local
interaction for that prior or a uniformly regular action as the noise
decreases to zero.

## 2. Analytic compression input and finite-window records

Use the original block variables and actual variances

\[
 X_i=M_{B_{L,i}}/s_L,\qquad s_L^2=V(L),\qquad
 Y_i=X_i+\tau Z_i,\qquad \tau>0.
 \tag{NR1}
\]

The raw inner-boundary records are denoted by `xi_i`. Given the complete
raw records, the latent block variables are independent with their
actual conditional laws `p_(xi_i)`. The joint prior of the records is
always the actual original Ising prior.

Here is the precise input from Theorem AE-A (AE1--AE5) in
[analytic-emission-compression.md](analytic-emission-compression.md).
Fix `c,tau,H>0`. If

`E[exp(c X_i^2)|xi_i] <= K`,

there is a positive finite-atom decoder determined by a source-
independent code, with

\[
 \log |\mathcal C_{\rm good}|
       \le C_{c,\tau,H}\log^2(eK/\epsilon),
 \tag{NR2}
\]

whose natural Gaussian observation kernels have both conditional
relative entropies at most `epsilon`, uniformly for `|h_i|<=H`.
Their conditional physical source normalizers satisfy

\[
 \left|\log\frac{\widehat m_{\xi_i}(h_i)}
                              {m_{\xi_i}(h_i)}\right|
       \le\epsilon.
 \tag{NR3}
\]

Exceptional records are retained exactly. The decoder has a positive
latent law and uses the same independent Gaussian noise as the actual
observation. These properties, including positivity, are essential
to the physical-source statements below.

Let `I` contain `N` observed blocks, put `delta=N epsilon`, and let
`P_h, Q_h` be the actual and decoded joint laws of records and outputs
under the natural latent source `sum_i h_i X_i`. The same conditional
composition as SC41--SC44, recorded for the analytic decoder in AE31,
gives

\[
 \begin{split}
 &e^{-\delta}\le\widehat Z_h/Z_h\le e^\delta,\\
 &D(P_h\Vert Q_h)\le3\delta,\qquad
   D(Q_h\Vert P_h)\le3\delta,\\
 &\left|\log\frac{d\widehat\nu_h}{d\nu_h}\right|
       \le2\delta,\qquad |h_i|\le H.
 \end{split}
 \tag{NR4}
\]

The last comparison is for the sourced raw-record marginals. It pays
for their conditional normalizer reweighting; the records do not
retain their zero-source marginal after a magnetic tilt. Projection
preserves the two KL bounds.

Take

\[
 K=\max(2,L^4),\qquad \epsilon=L^{-\alpha},\qquad \alpha>0
 \text{ fixed}.
 \tag{NR5}
\]

Original DSS control gives `E exp(cX_i^2)<=C_c` for a fixed sufficiently
small `c`. At zero source the bad-record probability is at most
`C_c/K`. Under any physical source family with a bounded normalized
second Laplace budget it is at most `C/sqrt(K)`, by Cauchy--Schwarz.
A bad record has at most `6L^2` raw spins. Hence, under the actual
zero-source law and each such actual sourced law,

\[
 H(C_i)\le\log2+C\log^2(eK/\epsilon)
                  +6L^2\log2\,\frac C{\sqrt K}
          \le C_\alpha\log^2(eL).
 \tag{NR6}
\]

When `delta` stays bounded, NR4 gives the same estimate under the
decoded natural source law. Entropy subadditivity, without any
independence of the records, therefore gives

\[
 H(C_I)\le C_\alpha N\log^2(eL).
 \tag{NR7}
\]

This is expected stored record entropy. It does not count fresh decoder
randomness and is not a worst-case alphabet or interaction-norm bound.
The records encode the boundary-conditioned emission experiment before
a fresh interior draw. An already sampled block magnetization has
only `L^3+1` possible values and can itself be stored in `O(log L)`
bits with its unknown correlated prior; that is a different encoding
target. The bounds here make no information-optimality comparison
with such direct collective-value records.

## 3. Complete Laplace budgets, including the decoded field

The normalizer estimate is more useful here than a bare TV bound.
For every allowed vector `w`,

\[
 \begin{split}
 E_Qe^{w\cdot\widehat Y}
 &=e^{\tau^2|w|^2/2}\widehat Z_w,\\
 E_Qe^{w\cdot\widehat Y}
 &\le e^\delta e^{\tau^2|w|^2/2}Z_w.
 \end{split}
 \tag{NR8}
\]

Under a natural physical source `h`, independence and centering of
the observation noise give the exact formula

\[
 E_{Q_h}e^{w\cdot\widehat Y}
 =e^{\tau^2|w|^2/2}\frac{\widehat Z_{h+w}}{\widehat Z_h}
 \le e^{2\delta}e^{\tau^2|w|^2/2}\frac{Z_{h+w}}{Z_h}.
 \tag{NR9}
\]

The condition is that both `h` and `h+w` lie in the constructed
coordinate source interval. The corresponding exact formula for
`P_h` has no error factor. Original DSS bounds the numerator, and
`Z_h>=1` because the zero-source signed linear spin source is centered.
Thus NR9 supplies complete finite-window exponential budgets for
decoded observables under their actual natural source laws. No
ferromagnetism of the decoded law or conditioned Gaussian posterior
is asserted.

For example, put `a_R=s_L/s_R`, let `c_i` be the physical block center,
and define a finite-window field

\[
 U_{R,L}(f)=a_R\sum_{i\in I}Y_i f(c_i/R).
 \tag{NR10}
\]

For windows inside a physical cutoff and the test functions used
below, the FE tiling estimate gives a fixed Schwartz seminorm `p_M`
such that the absolute-covariance proxy of the latent source in
NR10 is at most `C p_M(f)^2`. The noise proxy is at most
`C kappa_(R,L,tau) p_M(f)^2`, where

\[
 \kappa_{R,L,\tau}
 =\tau^2(R/L)^3\frac{V(L)}{V(R)}
 \le C\tau^2\frac{L^2}{R^{4/3}}.
 \tag{NR11}
\]

The last bound uses only the already established original-model
variance bounds `cR^(13/3)<=V(R)` and `V(L)<=CL^5`.

Fix finitely many physical source profiles and a compact parameter
set at the start of the construction, choosing H with a strict margin
around their coordinate source interval inside `[-H,H]`.
Choose `lambda` of size `1/p_M(f)` so that `h +/- lambda a_R f`
remains in that interval. This is possible uniformly in the mesh:
`a_R<=1` when `L<=R`, and `p_M` dominates the sup norm. Applying
NR9 at both signs and original DSS proves, whenever `delta` and
`kappa` are bounded,

\[
 \sup_R E_{Q_h}
       \exp\!\left(\frac{|\widehat U_{R,L}(f)|}{C p_M(f)}\right)
       \le C_\Theta,
 \qquad
 \|\widehat U_{R,L}(f)\|_{L^p(Q_h)}
       \le C_{p,\Theta}p_M(f).
 \tag{NR12}
\]

The same bounds hold for the actual observation. The constants depend
on the fixed physical source family, not on the number of observed
blocks or the physical cutoff. A larger fixed source interval may be
chosen at the beginning for any specified finite source family.

This is the promised missing uniform-integrability argument. It uses
complete source normalizers on the whole relevant source ball, rather
than assuming latent transport closeness from quadrature.

### Nonlinear moments and responses from complete source KL

If `F` is any fixed polynomial of finitely many normalized output
probes, NR12 bounds its second moment under both sourced laws.
Hellinger is at most the square root of the KL bound in NR4, and
weighted Cauchy--Schwarz gives

\[
 \left|E_{Q_h}F-E_{P_h}F\right|
 \le\left[\int(\sqrt q_h-\sqrt p_h)^2\right]^{1/2}
       \left[2(E_{Q_h}F^2+E_{P_h}F^2)\right]^{1/2}
 \le C_{F,\Theta}\sqrt\delta.
 \tag{NR13}
\]

This controls arbitrary fixed mixed orders. It also controls smooth
functions whose value has fixed polynomial growth. A bounded Gaussian
noise covariance can be removed from moments by the explicit Hermite
polynomials, or from cumulants by subtracting its quadratic term.
The coefficients of these fixed polynomials stay bounded when
`kappa` does. Consequently every fixed derivative of the latent
source generating functional and its logarithm has the same
`O(sqrt(delta))` error on compact source parameter sets with the
stated margin. The source is the latent magnetic source throughout.

## 4. A diagonal full-space field, without a latent quadrature coupling

Let `chi` be a fixed smooth compact cutoff equal to one on the unit
cube, and put `chi_A(x)=chi(x/A)` for `A>=1`. Choose `A_R->infinity`.
The observation window `I_R` contains all blocks meeting the support
of `chi_(A_R)(x/R)`, with a one-block buffer. Its cardinality satisfies

\[
 N_R\le C\left(1+\frac{A_RR}{L_R}\right)^3,
 \qquad \delta_R=N_R\epsilon_R.
 \tag{NR14}
\]

Construct the finite decoded law on this window and embed it into a
random tempered distribution by

\[
 \widehat\Psi_R(f)
 =\frac{s_{L_R}}{s_R}
      \sum_{i\in I_R}\widehat Y_i
       \chi_{A_R}(c_i/R)f(c_i/R).
 \tag{NR15}
\]

The comparison field is the actual full original field
`Xi_R(f)=s_R^(-1) sum_x sigma_x f(x/R)`. No projective consistency
between different physical scales is required for convergence in
law of these random distributions. The finite decoded laws can
also be obtained by restricting the global actual record prior and
the local decoder, so consistency at each fixed block side is
available if desired.

Fix any desired cutoff power `q>0`. The original FE seminorm bounds,
the same bounds in NR12, and polynomial Schwartz-seminorm bounds for
Hermite functions give a sufficiently weak, fixed negative Hermite
Sobolev space `H^(-s)` with the following properties:

* Both the actual and decoded cut-off fields have every fixed
  `L^p(H^(-s))` moment bounded uniformly in `R`, including on the
  compact natural source family.
* The actual cutoff error has `L^p(H^(-s))` norm at most `C A_R^(-q)`.
* On the true spin/Gaussian coupling, the actual observation field
  differs from the actual cut-off spin field by at most
  `C[L_R/R+sqrt(kappa_R)]` in each such `L^p` norm.

For clarity, the cutoff estimate follows from
`p_M((1-chi_A)f)<=C A^(-q) p_(M+q)(f)`. Apply it to each Hermite
function, whose latter seminorm is polynomial in its index, and
choose `s_0` so the resulting weighted square sum converges. For
`p>=2`, Minkowski bounds the random Hilbert norm by the square sum
of the coordinate `L^p` bounds. This also proves the first two
assertions without an unproved passage from cylinder moments to
distribution tightness. Apply the same sum to FE's seminorm bridge
for the third assertion. Now choose `s>s_0`. The Hermite embedding
`H^(-s_0) -> H^(-s)` is compact, since its diagonal singular values
tend to zero. Uniform second moments in the stronger space therefore
give tightness in `H^(-s)` by Markov's inequality. All subsequent
Hilbert-law statements use this weaker exponent s; bounded Hilbert
moments alone in one exponent are not being used as compactness.

Projection of NR4 to the finite output vector and then to NR15 gives
TV at most `sqrt(3 delta_R/2)` between the decoded and actual
observation-field laws, uniformly under the corresponding natural
step source. Combining this with the true coupling and cutoff gives
the bounded-Lipschitz estimate in `H^(-s)`

\[
 \boxed{\quad
 d_{\rm BL}\big(\mathcal L(\widehat\Psi_R),
                         \mathcal L(\Xi_R)\big)
 \le C\left[\sqrt{\delta_R}+\frac{L_R}{R}
                   +\sqrt{\kappa_R}+A_R^{-q}\right].
 \quad}
 \tag{NR16}
\]

Here and below the same statement holds for any fixed compact family
of natural physical sources. On the decoded side the source is the
block-step latent source. Replacing the corresponding true step
source by the smooth original source costs `O(L_R/R+A_R^(-q))`:
FE bounds the source difference in every fixed `L^p`, and the DSS
exponential budgets bound the difference of its normalized likelihoods.
Thus the source correction is paid in NR16. The source profiles may
be finitely many Schwartz functions; compact support is a simpler
special case.

For fixed mixed probe moments, apply NR13 first, then the true FE
coupling and Hölder for the finite polynomial. The result is the
same quantitative error as in NR16. Therefore

\[
 \delta_R\to0,\quad L_R/R\to0,\quad\kappa_R\to0,
 \quad A_R\to\infty
 \tag{NR17}
\]

give equivalence of all subsequential full-field laws and every
fixed mixed moment, including the stated physical source families.
If either sequence has a law and moment limit along the entire
integer-R sequence with the actual-variance normalization, the other
has the same limit. No existence or uniqueness of that original
limit, or pure-power normalization, is inferred.

## 5. Polynomial and nearly linear total record windows

For fixed exponents `0<ell<2/3`, `b>=0`, take

\[
 L_R\asymp R^\ell,\qquad A_R\asymp R^b,\qquad
 \epsilon_R=L_R^{-\alpha}.
 \tag{NR18}
\]

The case `b=0` is a fixed physical observation window; for a full-space
diagonal use `b>0` or a slower divergent cutoff. Equations NR7, NR11,
and NR14 give

\[
 \begin{split}
 \delta_R&=O\!\left(R^{3+3b-\ell(3+\alpha)}\right),\\
 H(C_{I_R})&=O\!\left(R^{3+3b-3\ell}\log^2 R\right),\\
 \sqrt{\kappa_R}&=O(R^{\ell-2/3}).
 \end{split}
 \tag{NR19}
\]

Thus any
`alpha>(3+3b)/ell-3` gives total source error tending to zero.
For every fixed `eta>0`, choose `ell` below and sufficiently close
to `2/3`, then a small positive `b`; the strict power margin absorbs
the logarithm and gives total record entropy `O(R^(1+eta))`, even
for a cutoff tending to all of physical space.

There is a sharper subpolynomial statement. Let `g_R,A_R` be arbitrary
divergent subpolynomial functions and choose

\[
 L_R=\left\lfloor\frac{R^{2/3}}{g_R}\right\rfloor,\qquad
 \alpha>3/2,\qquad K_R=L_R^4,\qquad\epsilon_R=L_R^{-\alpha}.
 \tag{NR20}
\]

Then

\[
 \begin{split}
 N_R&=O(A_R^3R g_R^3),\\
 \delta_R&=O\!\left(A_R^3R^{1-2\alpha/3}g_R^{3+\alpha}\right)
                    \longrightarrow0,\\
 H(C_{I_R})&=O(A_R^3R g_R^3\log^2 R),\\
 L_R/R&=O(R^{-1/3}/g_R),\qquad
 \sqrt{\kappa_R}=O(1/g_R).
 \end{split}
 \tag{NR21}
\]

In particular, `g_R=log R`, `alpha=2` yields the following explicit
choices:

| Physical window | Total expected record entropy | Total source KL scale `delta_R` | Field error from NR16 |
| --- | --- | --- | --- |
| Fixed cutoff | `O(R log^5 R)` | `O(R^(-1/3) log^5 R)` | `O(1/log R)` on the fixed window |
| `A_R=log R` | `O(R log^8 R)` | `O(R^(-1/3) log^8 R)` | `O(1/log R)` in a fixed sufficiently weak `H^(-s)`, taking `q>=1` |

For the fixed cutoff, the field comparison concerns tests supported
where the cutoff equals one; a fixed cutoff is not asserted to
approximate the full-space field.

More generally, for any divergent subpolynomial function `h_R`, set
`A_R=g_R=h_R^(1/6)` and `alpha=2`. Then

\[
 \boxed{\quad
 H(C_{I_R})=O(R\log^2 R\,h_R),\qquad
 \delta_R=O(R^{-1/3}h_R^{4/3}),\qquad
 \sqrt{\kappa_R}=O(h_R^{-1/6}).
 \quad}
 \tag{NR22}
\]

Both the physical cutoff and block separation diverge, however slowly.
For example `h_R=log log R` gives a full-space diagonal with
`O(R log^2 R log log R)` expected record entropy. There is no claim
that these upper bounds are optimal or that a linear lower bound is
known.

### The entire integer-R sequence and integer blocks

There is no requirement that `L_R` divide `R`. The original lattice
is tiled by integer `L_R`-cubes; `R` is the physical normalization
parameter, not the number of blocks. Ceiling estimates give NR14,
and rounding `L_R` in NR20 changes the displayed estimates only by
bounded factors. Consequently these choices work along all sufficiently
large integer `R`, not merely a preselected divisible subsequence.

## 6. Exact Gaussian RG with changing observation noise

Let one exact block step group `b^3` fine blocks. Put

\[
 a=\frac{s_L}{s_{bL}},\qquad
 A=a\,\mathrm{blocksum},\qquad
 AA^{\mathsf T}=\nu I,\qquad
 \nu=b^3\frac{V(L)}{V(bL)}\le1.
 \tag{NR23}
\]

Let the fine and coarse noise variances be `t` and `t'`. Every choice

\[
 t'\ge\nu t,\qquad
 Y'=AY+\zeta,\qquad
 \zeta\sim N\!\left(0,(t'-\nu t)I\right)
 \tag{NR24}
\]

maps the actual law at `(L,t)` exactly to the actual law at `(bL,t')`.
It does the same to any decoded positive latent convolution, replacing
its latent variable by `A Xhat`. Noise increments are independent.

There is also a complete-action formula. If the fine density is
`exp(H(y))` relative to the product Gaussian of variance `t`, its
coarse density relative to the product Gaussian of variance `t'` is
`exp(H'(y'))`, with

\[
 H'(y')=\log E\exp H\!\left(
       \frac{t}{t'}A^{\mathsf T}y'
       +\left[tI-\frac{t^2}{t'}A^{\mathsf T}A\right]^{1/2}Z
                                  \right).
 \tag{NR25}
\]

This is Gaussian conditioning under the two reference measures, with
no discarded action terms. The conditional covariance is positive
semidefinite by NR24. At the minimum noise `t'=nu t`, it is the
singular covariance on the fine block-sum orthogonal complement;
the formula is interpreted on that Gaussian support.

For a law with observation noise variance `t`, define

`G_(P,t)(h)=exp(-t|h|^2/2) E_P exp(h dot Y)`

and its natural physical source law
`C_h^(t)P = T_(-th)(P^h)`. Completing the Gaussian square in NR24
gives, with `u=A^T h`,

\[
 \begin{split}
 G_{\mathcal RP,t'}(h)&=G_{P,t}(A^{\mathsf T}h),\\
 \mathcal R\big(\mathcal C_{A^{\mathsf T}h}^{(t)}P\big)
       &=\mathcal C_h^{(t')}\big(\mathcal RP\big),\\
 \mathcal H_{\sqrt{t'},h}(\mathcal RP,\mathcal RQ)
       &\le\mathcal H_{\sqrt t,A^{\mathsf T}h}(P,Q).
 \end{split}
 \tag{NR26}
\]

For the last line, multiply the transition density by
`exp(h dot y'-t'|h|^2/2)`. It becomes the input weight
`exp(u dot y-t|u|^2/2)` times a normalized Gaussian kernel whose mean
is shifted by `(t'I-t AA^T)h`. The unnormalized Hellinger contraction
proved in GT applies. The same calculation proves the middle line,
including its required noise translation. Since both laws here are
positive latent convolutions, these are actual physical source laws,
not merely output source surrogates.

## 7. One error budget through a growing number of steps

For the initial decoded window, NR4 and the unnormalized Hellinger
identity from SC75 give, whenever `delta_R<=1` and the true physical
source mass is at most `M`,

\[
 \mathcal H_{\tau,h}(P,Q)^2\le6M\delta_R.
 \tag{NR27}
\]

Every finite composition of NR24 preserves this bound after pulling
the final source back through the total linear map. The depth may
depend on `R`. Normalized natural-source KL also contracts, by the
middle identity in NR26 and ordinary data processing, so it remains
at most `3 delta_R`. No entropy or source cost is added per step.

The initial window must contain the full fine preimage of the final
outputs. For a final block side `L_J=b^J L_0<=A_RR`, including one
coarse-block buffer still uses at most
`C(1+A_R R/L_0)^3` fine blocks. A final normalized source pulls back as

\[
 \frac{s_{L_J}}{s_R}f(c_{J,z}/R)
 \longmapsto
 \frac{s_{L_0}}{s_R}f(c_{J,z}/R)
 \quad\text{on each fine child block}.
 \tag{NR28}
\]

Thus its input coordinate bound and original DSS budget are uniform
for fixed smooth physical profiles whenever `L_J<=R`. The profile
is constant on final cubes; its error relative to the desired smooth
source is `O(L_J/R)`, not `O(L_0/R)`. That final mesh error must be paid.

Define the physical noise coefficient at step j by

\[
 \kappa_j=t_j(R/L_j)^3\frac{V(L_j)}{V(R)}.
 \tag{NR29}
\]

If `eta_j=t_(j+1)-nu_j t_j>=0`, then exact cancellation gives

\[
 \kappa_{j+1}-\kappa_j
 =\eta_j(R/L_{j+1})^3\frac{V(L_{j+1})}{V(R)}.
 \tag{NR30}
\]

In particular the minimum-noise choice has

\[
 \boxed{\quad
 t_J=t_0\left(\frac{L_J}{L_0}\right)^3
                      \frac{V(L_0)}{V(L_J)},\qquad
 \kappa_J=\kappa_0.
 \quad}
 \tag{NR31}
\]

The conservation is for the macroscopic noise coefficient. Actual
test-function noise covariances also include their sampled profiles;
the same coefficient bounds them uniformly and the corresponding
fine pulled-back profile gives the exact covariance identity.

Consequently the full-field/source bound after J steps is

\[
 \boxed{\quad
 C\left[\sqrt{\delta_R}+\frac{L_J}{R}
                  +\sqrt{\kappa_J}+A_R^{-q}\right].
 \quad}
 \tag{NR32}
\]

All the moment and source arguments from Sections 3--4 survive:
NR26 preserves corrected source masses, NR27 controls the complete
source laws, and the noise term in NR9 is now the final one. There
is no need to reapply the analytic coding theorem at the smaller
terminal noise.

### Two distinct iteration windows

With a fixed positive reset noise, the available variance bounds
guarantee `kappa_J->0` when `L_J=o(R^(2/3))`. Starting at `L_0=R^ell`,
this permits a number of fixed-b steps of order
`(2/3-ell) log_b R`, with a diverging separation from the endpoint.

With minimum noise, an initial `L_0=o(R^(2/3))` already makes
`kappa_0->0`; subsequent steps need only satisfy `L_J=o(R)`.
The available depth therefore extends to order
`(1-ell) log_b R`, again with a terminal mesh tending to zero.

For a concrete choice valid at every sufficiently large integer R, take

`L_0=floor(R^(2/3)/log R)`, `A_R=log R`, `alpha=2`,

and let `L_J=b^J L_0` be the largest such integer multiple below
`R/log R`. Then `J=(1/3) log_b R+O(1)`, `L_J/R=O(1/log R)`,
and minimum noise gives `sqrt(kappa_J)=O(1/log R)`.
The total initial record entropy is `O(R log^8 R)` and the complete
full-field/source error in NR32 is `O(1/log R)`. This constructs a
growing-depth source-preserving coarse law on a physical mesh of
order `1/log R`, using the same initial record budget. The same
variance bounds also give
`t_J <= C t_0 L_0^2/L_J^(4/3) = O((log R)^(-2/3))` in this
example. Thus its terminal observation noise does tend to zero;
uniform positive-noise score or action bounds cannot be imported
unchanged.

Rounding the terminal scale to a power of b changes only bounded
constants. It does not restrict R to a divisible subsequence.

## 8. Matrix covariance interface

The source transport is not restricted to one observation coordinate
or equal noise variances. Let the fine and coarse Gaussian noise
covariances be positive definite matrices T and T', and let A be any
linear map for which

\[
 \Sigma=T'-ATA^{\mathsf T}\succeq0,\qquad
 Y'=AY+\zeta,\qquad\zeta\sim N(0,\Sigma).
 \tag{NR33}
\]

The complete-action Gaussian-conditioning formula becomes

\[
 H'(y')=\log E\exp H\!\left(
    TA^{\mathsf T}(T')^{-1}y'
    +[T-TA^{\mathsf T}(T')^{-1}AT]^{1/2}Z\right).
 \tag{NR34}
\]

Define `G_(P,T)(h)=exp(-h^T T h/2) E_P exp(h dot Y)`,
`C_h^T P=T_(-Th)(P^h)`, and the squared corrected Hellinger metric by
`H_(T,h)^2=exp(-h^T T h/2) integral exp(h dot y)(sqrt p-sqrt q)^2`.
The same square completion as in NR26 gives

\[
 \begin{split}
 G_{\mathcal RP,T'}(h)&=G_{P,T}(A^{\mathsf T}h),\\
 \mathcal R(\mathcal C_{A^{\mathsf T}h}^{T}P)
       &=\mathcal C_h^{T'}(\mathcal RP),\\
 \mathcal H_{T',h}(\mathcal RP,\mathcal RQ)
       &\le\mathcal H_{T,A^{\mathsf T}h}(P,Q).
 \end{split}
 \tag{NR35}
\]

Indeed the Gaussian transition mean is shifted by Sigma h after
weighting; its scalar mass is exactly the ratio of the two displayed
Gaussian corrections. This proves all three statements, including
singular added noise. The minimum-noise choice is `T'=ATA^T` when
that matrix is positive definite, and a composition has the analogous
total covariance formula. This is an algebraic interface for joint
magnetic/thermal observation coordinates with different additive
normalizations. It does not import an unproved physical Laplace or
field-normalization budget for an added energy coordinate.

## 9. Scope of the advance

The analytic decoder makes the growing-window total error cheap in
expected information. The source metric controls the complete
normalized experiment and its normalizer, and the explicit Laplace
budgets separately control all fixed nonlinear moments. The diagonal
cutoff and Hermite argument upgrade this to a full distribution-field
comparison on the entire integer physical mesh.

Minimum-noise block summation is a useful additional RG choice:
it avoids increasing the macroscopic observation noise and widens
the terminal mesh window. It keeps the complete action and its
physical source identity exact at every finite depth.

These statements do not localize the exact correlated compressed-code
prior. The final positive Gaussian convolution can have a smaller
noise variance, and constants in score, action regularity, or a newly
run analytic coding step can then deteriorate. No uniform lower bound
on that noise, uniform regularity norm, repeated recoding theorem,
critical fixed point, non-Gaussianity, conformal covariance, or
full-mesh uniqueness is claimed.

## Sources and derivation record

* [analytic-emission-compression.md](analytic-emission-compression.md),
  AE-A/AE1--AE5 and AE29--AE32: the companion positive analytic
  decoder theorem, code bound, physical source-normalizer bound,
  complete source KL, and initial source Hellinger bound.
* [conditional-emission-compression.md](conditional-emission-compression.md),
  SC38--SC47 and SC74--SC76: actual sourced record reweighting,
  complete conditional composition, and the initial source metric.
* [gaussian-source-transport.md](gaussian-source-transport.md),
  GT3--GT16: the physical observation shift and unnormalized
  Hellinger contraction. NR26 derives their variable-noise form.
* [gaussian-field-equivalence.md](gaussian-field-equivalence.md),
  FE8--FE14 and its Hermite-space construction: original DSS source
  control, actual-variance tiling, and the original/observed bridge.
* [gaussian-block-renormalization.md](gaussian-block-renormalization.md):
  exact block coefficients, positive-correlation variance inequality,
  the fixed-noise complete action, and the original variance bounds.

The quantitative whole-field Laplace interface, nearly linear total
record tradeoffs, changing-noise complete-action formula, conserved
physical noise coefficient, and growing-depth/full-mesh conclusions
are derived above. They do not use the former SC latent-Wasserstein
coupling for the new quadrature decoder.
