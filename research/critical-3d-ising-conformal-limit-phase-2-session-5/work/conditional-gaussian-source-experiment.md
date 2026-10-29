# A conditional Gaussian replacement of the complete source experiment

Date: 2026-10-28 (America/Los_Angeles). Session-5 batch 8, starting
from `main@acebc241cb3cc1fc21336081b420549786dfc6c3`.
The complete unit ENTRY and root guide were reread. This is a forward
derivation from the original conditional product law and the preceding
thermal reconstruction note, without an unchanged-proof review.

**Ninth-batch continuation.** [Second Gaussian elimination](second-gaussian-elimination.md) performs a genuine second step on this strong retained action, pays the earlier unbounded marks under both physical source laws, and exhibits a third literal-substitution source-integrability obstruction. [The independent Gaussian source experiment](independent-gaussian-source-experiment.md), using [weak-source concentration](weak-source-local-concentration.md), instead separates a deterministic-covariance local energy-mark sector without a normalized energy Laplace premise. Neither result claims uniform repeated RG control.

## 1. Result

The thermal residual that TR shows cannot always be erased can instead
be retained as a conditional Gaussian coordinate. The replacement
preserves the complete physical source experiment in a precise
statistical sense: there are source-independent randomization kernels
in both directions, with a uniform error tending to zero on each
fixed finite-dimensional source box.

The retained spins keep their exact original marginal. The Gaussian
variance depends on those spins, and its complete quadratic source
term is retained. No uniform Laplace bound for the actual-normalized
energy field is needed. In particular, no supervolume energy-variance
premise is needed for this replacement.

For regular three-dimensional thermal profiles at actual energy
variance normalization, combined with finitely many magnetic
variance-normalized profiles, the elementary estimates below give

\[
 \Delta(\mathcal E_R^{\rm Ising},\mathcal E_R^{\rm Gauss})
       \le C R^{-3/22}.
 \tag{CG1}
\]

Here Delta denotes the maximum of the two statistical deficiencies,
using total variation; the two explicit comparison kernels are given
in Section 6. The Gaussian experiment is a full model on the retained
checkerboard spins and independent Gaussian coordinates on the
eliminated parity. Its zero-source retained-spin interaction is the
exact finite-range action from TR6. The physical source couples to
local functions of both kinds of variables.

This is one constructive replacement step. It does not make the
retained critical marginal Gaussian, identify its scaling limit,
or give uniform control of repeated coarse action transforms. The
reconstruction kernels use macroscopic source statistics and are
not asserted to be spatially local.

## 2. A finite conditional-product setting

Let tau be an arbitrary retained record with law nu. Given tau, let
`sigma_x` for x in a finite set D be independent two-state variables,
with means `m_x(tau)` and variances
`q_x(tau)=1-m_x(tau)^2`. The retained law can be strongly correlated.
Fix a p-dimensional statistic

\[
 T=M(\tau)+Z,\qquad
 Z=\sum_{x\in D}a_x(\tau)(\sigma_x-m_x(\tau)),
 \qquad a_x(\tau)\in\mathbb R^p.
 \tag{CG2}
\]

Assume the deterministic bounds

\[
 b=\sup_{\tau,x}\|a_x(\tau)\|\le1,\qquad
 S=\sup_\tau\sum_x\|a_x(\tau)\|^2\le S_*<\infty.
 \tag{CG3}
\]

The dimension p and S_* are fixed. The interesting asymptotic is
`b->0`; S need not tend to zero. The retained mean M can be large
and need not have a uniform exponential envelope. Each normalizer
on the stated real source set is assumed finite. This is automatic
for the finite-support original spin statistics used below.

The conditional covariance and Gaussian replacement are

\[
 V(\tau)=\sum_x q_x(\tau)a_x(\tau)a_x(\tau)^{\mathsf T},
 \qquad
 Z^G=\sum_x a_x(\tau)\sqrt{q_x(\tau)}\,g_x,
 \qquad T^G=M(\tau)+Z^G,
 \tag{CG4}
\]

where the g_x are independent standard Gaussians, independent of
tau at zero source. Thus `Z^G|tau` has law `N(0,V(tau))`.
Degenerate V is allowed; `Tr V<=S_*` is the only covariance bound
needed for the comparison.

Write P_0 and Q_0 for the complete original and Gaussian-augmented
laws, and tilt them physically before any observation:

\[
 dP_\theta=\frac{e^{\theta\cdot T}}{Z_P(\theta)}dP_0,
 \qquad
 dQ_\theta=\frac{e^{\theta\cdot T^G}}{Z_Q(\theta)}dQ_0,
 \qquad \|\theta\|\le H.
 \tag{CG5}
\]

The construction of Q_0 and both statistics is independent of theta.
Constants below can depend on p, H, and S_*, but not on the number
of eliminated variables, M, or the retained prior.

## 3. The exact source prior and its quadratic replacement

Let `k_tau(theta)=log E[exp(theta dot Z)|tau]`. For a two-state
variable, the third derivative of its log moment generating
function is its centered third moment under a further tilt; its
absolute value is at most eight because its range has length two.
Independence and Taylor's integral remainder therefore give

\[
 \left|k_\tau(\theta)
            -\tfrac12\theta^{\mathsf T}V(\tau)\theta\right|
       \le C H^3 bS=:\epsilon,
 \qquad \|\theta\|\le H.
 \tag{CG6}
\]

Indeed `sum_x |theta dot a_x|^3<=H^3 bS`. The zero-source
linear term is zero. Differentiating the same finite cumulant sums
also gives, with `u_tau(theta)=E_theta[Z|tau]` and
`W_tau(theta)=Cov_theta(Z|tau)`,

\[
 \|u_\tau(\theta)-V(\tau)\theta\|\le C_H bS,
 \qquad
 \|W_\tau(\theta)-V(\tau)\|_*\le C_H bS,
 \tag{CG7}
\]

where the star denotes matrix nuclear norm. For the second bound,
each covariance term is rank one; its scalar variance changes by
at most `C H ||a_x||`, so the sum of the nuclear norms is at most
`C H sum_x ||a_x||^3`. These are recordwise bounds, including on
atypical retained configurations.

The true retained source prior is proportional to
`exp(theta dot M+k_tau(theta)) nu`. The Gaussian retained source
prior is proportional to
`exp(theta dot M+theta^T V theta/2) nu`. Denote them by
`nu_theta^P` and `nu_theta^G`. Equation CG6 implies

\[
 \begin{split}
 \left|\log\frac{Z_P(\theta)}{Z_Q(\theta)}\right|&\le\epsilon,\\
 D(\nu_\theta^P\Vert\nu_\theta^G),\quad
 D(\nu_\theta^G\Vert\nu_\theta^P)&\le\epsilon^2/2,\\
 \|\nu_\theta^P-\nu_\theta^G\|_{\rm TV}&\le\epsilon/2.
 \end{split}
 \tag{CG8}
\]

For the entropy bound, the difference of the unnormalized log
weights takes values in an interval of length `2 epsilon`.
Interpolating this bounded potential gives the tilted variance
bound `epsilon^2`; integrating with weight s or `1-s` gives
`epsilon^2/2`, as in MS9. The possibly large factor
`exp(theta dot M)` remains in both priors and is never bounded
by an unproved uniform energy-source estimate.

Under its natural source the Gaussian residual is exactly

\[
 Z^G\mid\tau\ \sim\ N(V(\tau)\theta,V(\tau)).
 \tag{CG9}
\]

Neither the shift `V theta` nor the quadratic term in its retained
source prior may be dropped. Replacing V by a deterministic mean
under a real source requires another argument; the zero-source
self-averaging theorem in [TG] alone does not do this.

## 4. Complete conditional densities after a vanishing observation noise

Append an independent Gaussian observation noise of variance t in
each of the p coordinates, with `0<t<=1`, after applying the
physical source. Compare the joint observations

`(tau, Y=T+sqrt(t) G)` and `(tau, Y^G=T^G+sqrt(t) G)`.

Their laws are denoted `P_(theta,t)` and `Q_(theta,t)`. They have
positive conditional densities even if V is singular. The common
retained shift M can be subtracted in all conditional comparisons.

### 4.1. A sourced Lindeberg bound at half the noise

Condition on tau and on the true source theta. The centered tilted
increments

`A_x=a_x(sigma_x-E_theta[sigma_x|tau])`

are independent, have norm at most `2||a_x||`, and have total
covariance W. Replace them successively by independent Gaussian
increments with the same means and covariances. Taylor expansion
to degree two of a Gaussian density with variance `s=t/2` cancels
the first two moments at every replacement. Its third directional
derivative has integrated absolute value at most
`C s^(-3/2)||v||^3`. This follows by rotating v to the first
coordinate and integrating the third Gaussian Hermite polynomial.
Therefore

\[
 \left\|\mathcal L_\theta(Z+\sqrt{s}G\mid\tau)
                 -N(u_\tau(\theta),W_\tau(\theta)+sI)\right\|_1
       \le C bS s^{-3/2}.
 \tag{CG10}
\]

The third absolute moment of the rank-one Gaussian increment is
also at most `C||a_x||^3`; summing all replacements costs at most
`C bS`. Gaussian convolution with the other increments cannot
increase the L1 norm. This proof uses the actual tilted Bernoulli
law, not its zero-source covariance as a substitute.

The two parameter changes in CG7 cost

\[
 \begin{split}
 \|N(u,W+sI)-N(V\theta,W+sI)\|_1
       &\le C\|u-V\theta\|s^{-1/2},\\
 \|N(V\theta,W+sI)-N(V\theta,V+sI)\|_1
       &\le C\|W-V\|_*s^{-1}.
 \end{split}
 \tag{CG11}
\]

The first bound integrates a translated Gaussian derivative. For
the second, interpolate the covariance between W and V. Every
interpolating covariance is at least sI, and the derivative of its
Gaussian density has L1 norm bounded by `C||W-V||_*/s`.
It follows that the two half-noise conditional source laws have
total variation distance at most

\[
 \eta\le\min\{1,C_{p,H,S_*}b t^{-3/2}\}.
 \tag{CG12}
\]

All constants are uniform in tau. There is no appeal to a limiting
conditional central limit theorem to infer this density estimate.

### 4.2. Coupling and the remaining half noise give both KL directions

The centered tilted increments obey Hoeffding's bound in every
direction with variance proxy at most S_*. Their conditional mean
sum has norm at most `H S_*`, since the derivative of each
Bernoulli mean with respect to its field is at most one. The
Gaussian target has the same bounded mean and covariance budgets.
Consequently both half-noise variables, after subtracting M, have
uniform fourth moments:

\[
 E\|Y_{t/2}-M\|^4+
 E\|Y^G_{t/2}-M\|^4\le C_{p,H,S_*}.
 \tag{CG13}
\]

Take a maximal coupling of those two conditional variables. They
agree except on an event of probability eta. On its complement
the squared distance is zero, and Cauchy--Schwarz on that event
gives

\[
 W_2^2(P^{\tau}_{\theta,t/2},Q^{\tau}_{\theta,t/2})
       \le C_{p,H,S_*}\sqrt\eta.
 \tag{CG14}
\]

In detail use `||x-y||^2<=2||x-M||^2+2||y-M||^2` and CG13.
Thus the unbounded retained shift has no cost. No latent
Wasserstein central limit theorem is assumed.

For any two laws A,B with a finite squared Wasserstein distance,
Gaussian convolution of variance s satisfies

\[
 D(A*\gamma_s\Vert B*\gamma_s),\quad
 D(B*\gamma_s\Vert A*\gamma_s)
       \le\frac{W_2^2(A,B)}{2s}.
 \tag{CG15}
\]

To prove this, take a coupling of A and B, retain both coupled
points as auxiliary variables, and give the output a Gaussian
mean equal to the first or the second point. Their joint entropy
is the expected squared distance divided by `2s`. Projecting onto
the output proves each direction, and taking the infimum over
couplings proves CG15.

Apply CG15 with `s=t/2` to CG14. Both full-noise conditional KL
errors are at most `C b^(1/2)t^(-7/4)`. Adding the retained-prior
term CG8 by the exact entropy chain rule proves

\[
 \boxed{\begin{split}
 D(P_{\theta,t}\Vert Q_{\theta,t}),\quad
 D(Q_{\theta,t}\Vert P_{\theta,t})
 &\le C_{p,H,S_*}\left[b^2+b^{1/2}t^{-7/4}\right],\\
 \|P_{\theta,t}-Q_{\theta,t}\|_{\rm TV}
 &\le C_{p,H,S_*}\left[b+b^{1/4}t^{-7/8}\right].
 \end{split}}
 \tag{CG16}
\]

The same retained variable is observed on both sides. No entropy
triangle is used. Source normalizers still have the stronger
relative logarithmic estimate `O_H(bS)` from CG8.

For example the balanced noise choice

\[
 t=b^{2/11}
 \quad\Longrightarrow\quad
 D(P_{\theta,t}\Vert Q_{\theta,t})+
 D(Q_{\theta,t}\Vert P_{\theta,t})=O(b^{2/11}),
 \quad \|P_{\theta,t}-Q_{\theta,t}\|_{\rm TV}=O(b^{1/11})
 \tag{CG17}
\]

is sufficient. If b is zero the two models agree for these
observations. The exponents are sufficient estimates from this
elementary two-noise proof, not optimal Gaussian approximation rates.

## 5. A universal source-independent inverse for a small Gaussian observation

The observation noise in CG16 can be removed at the level of
source experiments without a uniform source-moment premise. The
following lemma is independent of the Ising model.

Let `mu_theta=exp(theta dot T) mu/Z(theta)` be any finite-dimensional
exponential family with finite normalizers. Let C be any additional
retained statistic, and observe `O=(C,T+sqrt(t)G)`. Denote its
physical-source law by Gamma_theta, and let

\[
 K_0(O,d\omega)=\mu(d\omega\mid O),\qquad
 R_\theta=K_0\Gamma_\theta.
 \tag{CG18}
\]

The posterior K_0 is taken under the original zero-source joint
law. It is independent of theta. Then

\[
 \boxed{\quad
 D(\mu_\theta\Vert R_\theta)+D(R_\theta\Vert\mu_\theta)
       \le\frac t2\|\theta\|^2,
 \qquad
 \|\mu_\theta-R_\theta\|_{\rm TV}
       \le\frac{\sqrt t}{2}\|\theta\|.
 \quad}
 \tag{CG19}
\]

**Proof.** Write P_theta for the true joint law of omega and O.
Define another joint law by tilting the observed Y instead:

\[
 d\widetilde P_\theta
   =\frac{e^{\theta\cdot Y}}{Z(\theta)e^{t\|\theta\|^2/2}}dP_0.
 \tag{CG20}
\]

Integrating its Gaussian factor shows that its omega marginal is
exactly mu_theta. Conditional on omega, its observation noise has
mean `t theta` instead of zero. Its posterior given O is K_0,
since the additional weight is O-measurable. Hence

\[
 D(P_\theta\Vert\widetilde P_\theta)
       =\frac t2\|\theta\|^2.
 \tag{CG21}
\]

Let `widetilde Gamma_theta` be the O marginal of this tilted law,
and set `d_out=D(Gamma_theta||widetilde Gamma_theta)`. The entropy
chain rule at O gives

\[
 E_{\Gamma_\theta}
     D(P_\theta(d\omega\mid O)\Vert K_0(O,d\omega))
       =\frac t2\|\theta\|^2-d_{\rm out}.
 \tag{CG22}
\]

Projection of the two joint laws with common O marginal
Gamma_theta bounds `D(mu_theta||R_theta)` by this expression.
In the reverse direction, the joint laws `Gamma_theta K_0` and
`widetilde Gamma_theta K_0` have divergence d_out and omega
marginals R_theta and mu_theta. Data processing bounds
`D(R_theta||mu_theta)` by d_out. Add the two bounds and use
Pinsker to obtain CG19. The argument requires no bounded T and
no uniform bound on Z(theta). It keeps the Gaussian normalization
and its translated mean exactly. This proves the lemma.

## 6. Kernels comparing the two full configuration experiments

Apply CG18 separately to P_0 and Q_0, retaining tau in the common
observation. Let `O_P,O_Q` be their Gaussian observation kernels,
and `K_P^0,K_Q^0` their zero-source posterior kernels. The two
source-independent comparison kernels are

\[
 \mathscr K_{P\to Q}=O_P\text{ followed by }K_Q^0,
 \qquad
 \mathscr K_{Q\to P}=O_Q\text{ followed by }K_P^0.
 \tag{CG23}
\]

For example, data processing first compares `K_Q^0 P_(theta,t)`
with `K_Q^0 Q_(theta,t)` using CG16; CG19 then compares the
latter with Q_theta. Total variation has a valid triangle
inequality. The reverse construction is identical. Therefore

\[
 \boxed{\quad
 \Delta(\{P_\theta\},\{Q_\theta\})
 \le C_{p,H,S_*}\left[b+b^{1/4}t^{-7/8}\right]
                   +\frac H2\sqrt t.
 \quad}
 \tag{CG24}
\]

Taking `t=b^(2/11)` gives an error `O(b^(1/11))` for the complete
experiments. The kernels may use the fixed list of p profiles and
the chosen scale, but never their source parameter theta.

The Gaussian posterior K_Q^0 is explicit. Given tau, let A have
columns `sqrt(q_x) a_x`. Conditional on `Y-M=A g+sqrt(t)G`,
the vector g has mean `A^T(V+tI)^(-1)(Y-M)` and covariance
`I-A^T(V+tI)^(-1)A`. The original posterior K_P^0 is equally
well-defined by its positive finite conditional density, but it
contains the complete factor

\[
 \exp\!\left[-\frac1{2t}
   \left\|Y-M-\sum_xa_x(\sigma_x-m_x)\right\|^2\right].
 \tag{CG25}
\]

This is a generally nonlocal quadratic constraint on the eliminated
spins. No ferromagnetic comparison inequality is applied to this
posterior, and no local or efficient sampler for it is asserted.
The direct conditional source comparison in Sections 3--4 instead
used the original product kernels under their correct linear tilts.

The result does not compare an unsmoothed discrete law to a
continuous Gaussian density in total variation; those can be
mutually singular. The small observation noise gives common
densities, and the explicit inverse kernels CG18 remove its
statistical cost. These are different and separately paid steps.

## 7. The original Ising magnetic and thermal application

Use the original checkerboard split of TR. Retain
`tau=sigma_E`; the actual marginal nu has the complete star
interaction

\[
 \Phi_x(\tau_{N(x)})
   =-\log\left[2\cosh\left(\beta_c\sum_{y\sim x}\tau_y\right)\right],
 \qquad x\in O.
 \tag{CG26}
\]

Conditional on tau, the odd spins are independent with
`m_x=tanh H_x`, `q_x=sech^2 H_x`, and
`H_x=beta_c sum_(y~x) tau_y`. All q_x lie between
`zeta_0=sech^2(6 beta_c)>0` and one.

Let the p physical statistics have finite signed coefficients

\[
 T_j=\sum_x h_x^j\sigma_x+
       \sum_e a_e^j(\sigma_{e_-}\sigma_{e_+}-\gamma_e),
 \qquad
 \gamma_e=E_\mu\sigma_{e_-}\sigma_{e_+}.
 \tag{CG27}
\]

Their conditional mean is exactly TR3 applied componentwise, and
their coefficient vector at an odd site is

\[
 (a_x(\tau))_j=h_x^j+\sum_{y\sim x}a_{\{x,y\}}^j\tau_y.
 \tag{CG28}
\]

The distinction between the vector a_x in CG2 and the original
edge coefficients a_e^j is explicit in CG28. It gives

\[
 \begin{split}
 S&\le2\sum_{j,x}|h_x^j|^2+12\sum_{j,e}|a_e^j|^2,\\
 b&\le\left[\sum_j
       (\|h^j\|_\infty+6\|a^j\|_\infty)^2\right]^{1/2}.
 \end{split}
 \tag{CG29}
\]

For magnetic statistics take
`h_x^j=V(R)^(-1/2) f_j(x/R)` with fixed bounded compact profiles.
The established original bound `V(R)>=c R^(13/3)` gives a squared
coefficient sum `O(R^(-4/3))` and maximum `O(R^(-13/6))`.

For thermal statistics use actual energy-variance normalization:
`a_e^j=c_e^{j,R}/sigma_(j,R)`, where the unnormalized profiles
are uniformly bounded, supported on `O(R^3)` edges, and have
`||c^(j,R)||_2^2` comparable to `R^3`. TR23 proves directly from
finite energy and neighbor conditioning, also for signed profiles,

\[
 \sigma_{j,R}^2=\operatorname{Var}_\mu(E_{c^{j,R}})
       \ge\zeta_0^2\|c^{j,R}\|_2^2.
 \tag{CG30}
\]

Consequently all these combined profiles satisfy

\[
 S\le C_p,\qquad b\le C_p R^{-3/2}.
 \tag{CG31}
\]

The same conclusion holds for finitely many uniformly bounded
profiles normalized by a common regular reference energy variance,
provided their squared coefficient sums have the stated `O(R^3)`
bound. More generally, CG24 needs only the exact conditions CG3
with b tending to zero, rather than regular cubes or an energy
exponent. Concentrated profiles need not have this small b.

Take `t_R=R^(-3/11)`. Equations CG8, CG16 and CG24 give, uniformly
on every fixed real source ball,

\[
 \boxed{\begin{split}
 \left|\log[Z_P(\theta)/Z_Q(\theta)]\right|&=O(R^{-3/2}),\\
 D(P_{\theta,t_R}\Vert Q_{\theta,t_R})+
 D(Q_{\theta,t_R}\Vert P_{\theta,t_R})&=O(R^{-3/11}),\\
 \Delta(\mathcal E_R^{\rm Ising},\mathcal E_R^{\rm Gauss})
        &=O(R^{-3/22}).
 \end{split}}
 \tag{CG32}
\]

No uniform actual-energy Laplace neighborhood is assumed. Each
finite-R normalizer exists, and its relative comparison is paid
recordwise. Uniform unbounded moments under these source laws
remain a separate question if their original source envelope is
not known. The experiment comparison itself is in total variation
after explicit randomization, not a moment assertion.

## 8. Complete local action and the thermal information that is kept

The zero-source Gaussian model has law

\[
 Q_0(d\tau,dg)=\nu(d\tau)\prod_{x\in O}\gamma_1(dg_x).
 \tag{CG33}
\]

It is a complete finite-range mixed spin/Gaussian model: nu has
the exact interaction CG26, and the new coordinates have their
quadratic one-site Gaussian action. The local Gaussian readout of
an odd spin is `m_x(tau)+sqrt(q_x(tau)) g_x`. Substitute this
readout in every original magnetic term and in each edge incident
to an odd site. Since no original edge has two odd endpoints,
the resulting physical statistic is exactly T^G from CG4.
All its source terms are local. There is no dropped zero-source
interaction or unrecorded edge energy.

Integrating the Gaussian coordinates under the physical source
gives the full retained source correction

\[
 \theta\cdot M(\tau)
       +\frac12\sum_{x\in O}q_x(\tau)
                        [\theta\cdot a_x(\tau)]^2.
 \tag{CG34}
\]

For a thermal source this includes the random local conditional
variance. At actual variance normalization its total size can be
order one. The exact higher conditional cumulants are bounded by
CG6, which is why the quadratic replacement is justified here.
Replacing CG34 by its linear part would return to the loss in TR.

TR28 requires supervolume energy variance if a record outside the
erased spins is followed by their original zero-source conditional
decoder and the thermal residual is discarded. The present
augmentation retains that residual through the Gaussian readout;
the intermediate observation Y reads the physical source statistic.
It is outside TR's erased-information premise. Its reconstruction
kernel is conditioned on that additional observation, not only on
the retained parity.

The baseline retained marginal remains the actual critical one,
with all of its strong many-spin interactions. Repeating this
replacement after further decimation would require the next
conditional source coefficients, product geometry, complete
quadratic terms and b,S budgets to be controlled anew. Neither
CG32 nor the local formula CG34 proves such uniform iterative
control or a critical fixed point.

## 9. Source and derivation record

- [TR], TR1--TR8 and TR22--TR23: exact original checkerboard
  disintegration, complete star interaction, physical source
  coefficients, and the signed energy-variance lower bound.
- [RC], RC18--RC21: the earlier two-noise proof architecture.
  Here the half-noise density error is a direct conditional
  Lindeberg estimate and the conditional variance is retained;
  no latent Wasserstein approximation is assumed as an input.
- [MS], MS9: the elementary bounded-log-weight entropy estimate.
  CG19 is a different universal observation/posterior identity,
  proved directly here with the exact Gaussian source shift.
- [TG]: the companion conditional characteristic-function and
  stable Gaussian-component theorem. Its zero-source variance
  self-averaging is not needed for CG6--CG34 and is not inserted
  under a real-source prior without a separate payment.
- [GF] and [FE]: the already adopted original magnetic variance
  growth and actual-normalization convention. The estimates in
  this note do not assume a pure-power limit.

All new comparisons are finite conditional calculations, Gaussian
integration, entropy chain rules and data processing. Finite source
support suffices on the original infinite-volume state; no new
infinite-volume variational principle or numerical input is used.
The original non-Gaussian conformal-limit problem remains open.

[TR]: thermal-conditional-reconstruction.md
[RC]: iterated-analytic-recoding.md
[MS]: mean-coordinate-sufficiency.md
[TG]: thermal-gaussian-component.md
[GF]: gaussian-block-renormalization.md
[FE]: gaussian-field-equivalence.md
