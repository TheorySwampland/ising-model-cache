# Different zero-source laws with the same macroscopic source experiment

Date: 2026-10-28 (America/Los_Angeles). Continuation from main
b5775d1ec486153a2fba37a7ec23cbb7b6e922b5.
The root guide and this unit's complete ENTRY.md were read. This is an
exploratory derivation, not an independent review or a solution of the
full scaling-limit problem.

## 1. Result, and the input that is already available

One can change an extensive number of microscopic conditional
interactions, at relative-entropy cost proportional to the number of
changed spins, while keeping the entire smooth-source experiment
asymptotically equivalent. The construction keeps the **actual
separator marginal and its exact conditional means**. Those means
still contain the unresolved critical law.

The reference is the prescribed nearest-neighbor critical free Ising
state. Given its ordinary raw separator record, replace the joint
interior law by independent spins with the same conditional one-point
means. This is a different, source-independent, zero-source full law.
For mesoscopic blocks:

* Its smooth-field generating functionals approach those of the
  original law.
* There is a common coupling with a vanishing weighted negative
  Sobolev norm of the field difference.
* Source-independent Markov kernels reconstruct the two sourced
  statistical experiments from each other, with explicit error.
* Both directions of microscopic KL on a growing finite collection
  of replaced interiors are at least a fixed constant times its
  volume. The symmetric KL has an exact bond-covariance formula.

Thus requiring small global relative entropy between the two
zero-source microscopic laws would exclude this explicitly valid
comparison. This does not weaken the need to control changes of the
retained critical law.

The all-record fiber bound used below is **inherited**, not new:
[uniform-fiber-source.md][UF], UF4--UF7, already proves it from
Ding--Song--Sun's arbitrary-real-field entrywise comparison and the
original critical infrared upper bound. UF16--UF20 already gives
same-law predictor-source reconstruction. The new statements here
are the pair of distinct zero-source laws, the extensive information
separation, the common field coupling, and the two source-independent
reconstruction channels. No claim of literature novelty is made.

## 2. Exact zero-source construction

For an integer period \(m\ge3\), let
\[
 \Sigma_m=\{x\in\mathbb Z^3:x_i\in m\mathbb Z
                    \text{ for at least one }i\},\qquad
 I_z=mz+\{1,\ldots,m-1\}^3.
 \tag{LI1}
\]
Write \(S=(\sigma_x)_{x\in\Sigma_m}\), let \(\eta\) be its actual
zero-source marginal, and write
\[
 \mu(d\sigma)=\eta(ds)\prod_z K_z^s(d\sigma_{I_z}).
 \tag{LI2}
\]
Every \(K_z^s\) is the original finite Ising model in \(I_z\), with
coupling \(\beta_c\) and the boundary fields induced by \(s\).
The conditional product in LI2 is the ordinary DLR factorization;
there is no independent assumption on \(\eta\).

Set
\[
 p_x(s)=K_z^s(\sigma_x=1),\qquad
 m_x(s)=2p_x(s)-1,\qquad x\in I_z.
\]
Define the replacement conditional law
\[
 Q_z^s=\bigotimes_{x\in I_z}
     \operatorname{Bernoulli}_{\{-1,1\}}(p_x(s)),
 \qquad
 \widetilde\mu_m(d\tau)=\eta(ds)\prod_z Q_z^s(d\tau_{I_z}),
 \quad \tau_{\Sigma_m}=s.
 \tag{LI3}
\]
The probabilities satisfy
\[
 \epsilon_\beta\le p_x(s)\le1-\epsilon_\beta,\qquad
 \epsilon_\beta=(1+e^{12\beta_c})^{-1},
 \tag{LI4}
\]
because the original one-site full conditional field has absolute
value at most \(6\beta_c\), and averaging preserves this interval.

The map \(s\mapsto m_x(s)\) is the exact original conditional mean.
No linear approximation, frozen exterior, or replacement Gibbs
potential is introduced. In particular, \(\widetilde\mu_m\) need not
be a short-range Gibbs law when expressed in its spins alone.

For finite modifications, replace only a finite cell set
\(\mathcal C\), and leave the remaining conditional kernels
unchanged. All identities below first hold for this finite
modification. The full construction LI3 is the corresponding
countable product kernel.

## 3. Full smooth-source comparison

For an absolutely summable source \(u=(u_x)\), write
\[
 X_u(\sigma)=\sum_xu_x\sigma_x,\qquad
 M_u(s)=\sum_{x\in\Sigma_m}u_xs_x+\sum_{x\notin\Sigma_m}u_xm_x(s).
 \tag{LI5}
\]
The source is the same linear spin observable in both full laws.

Define the deterministic budgets
\[
 \begin{aligned}
 D_P(u)&=\sum_z\sum_{x,y\in I_z}
       |u_x|\,G^{\mathrm f,0}_{I_z}(x,y)\,|u_y|
       \le C m^2\sum_{x\notin\Sigma_m}u_x^2,\\
 D_Q(u)&=\sum_{x\notin\Sigma_m}u_x^2.
 \end{aligned}
 \tag{LI6}
\]
For a finite modification, retain only changed cells in these sums.
The unchanged cells have exactly the same conditional source
function and can be absorbed into the common retained weight.

By UF7 and the elementary bounded-spin Hoeffding inequality,
\[
 \begin{aligned}
 \log E_{K^s}e^{t(X_u-M_u(s))}&\le t^2D_P(u)/2,\\
 \log E_{Q^s}e^{t(X_u-M_u(s))}&\le t^2D_Q(u)/2.
 \end{aligned}
 \tag{LI7}
\]
The first inequality is uniform over every ordinary separator record
and every signed source. The second is a product calculation.
Both conditional means equal \(M_u(s)\).

Let
\[
 W_P(s,u)=\log E_{K^s}e^{X_u-M_u(s)},\qquad
 W_Q(s,u)=\log E_{Q^s}e^{X_u-M_u(s)}.
\]
Conditional Jensen and LI7 give
\[
 0\le W_P(s,u)\le D_P(u)/2,\qquad
 0\le W_Q(s,u)\le D_Q(u)/2.
 \tag{LI8}
\]
Consequently
\[
 -D_Q(u)/2
 \le \log\mu(e^{X_u})-\log\widetilde\mu_m(e^{X_u})
 \le D_P(u)/2.
 \tag{LI9}
\]
Indeed, both partition functions are the integral of \(e^{M_u(s)}\)
times their respective \(e^W\) against exactly the same \(\eta\).
No bound on the value of that common integral is needed.

The same estimate holds after multiplying \(\eta\) by any common
nonnegative integrable separator weight. That observation does not
compare two different separator weights.

### A larger class of admissible replacement kernels

Conditional independence of individual replacement spins is a
convenient explicit choice, not necessary for LI9. Any replacement
kernel \(Q^s\) with the same conditional linear means and a
deterministic centered-source bound
\[
 \log E_{Q^s}e^{t(X_u-M_u(s))}\le t^2D_Q(u)/2
 \tag{LI10}
\]
obeys the same comparison. Convex mixtures of such kernels with a
common budget and common means preserve LI10, even when the mixture
weights depend on \(s\). Conditional products on disjoint cells add
the budgets. This gives a nonlinear class of alternative laws while
leaving its retained marginal and mean field explicit.

The source-tilted reconstruction in Section 4 additionally requires
the corresponding covariance bound at every source background.
That stronger property holds for the actual \(K^s\) by UF6, and for
the product \(Q^s\) in LI3. It is not inferred from LI10 alone.

## 4. Source-independent channels between the two experiments

For each \(u\), let
\[
 d\mu_u=\frac{e^{X_u}}{\mu(e^{X_u})}d\mu,\qquad
 d\widetilde\mu_u=
 \frac{e^{X_u}}{\widetilde\mu_m(e^{X_u})}d\widetilde\mu_m.
 \tag{LI11}
\]
Their separator marginals have log potentials \(M_u+W_P\) and
\(M_u+W_Q\), respectively, relative to \(\eta\).

The difference \(W_P-W_Q\) lies in an interval of length at most
\((D_P+D_Q)/2\). Interpolating these log potentials and using the
variance bound by one quarter of squared range proves
\[
 \begin{aligned}
 D(\mu_{u,S}\|\widetilde\mu_{u,S})
 +D(\widetilde\mu_{u,S}\|\mu_{u,S})
 &\le \frac{[D_P(u)+D_Q(u)]^2}{16},\\
 D(\mu_{u,S}\|\widetilde\mu_{u,S}),
 \ D(\widetilde\mu_{u,S}\|\mu_{u,S})
 &\le \frac{[D_P(u)+D_Q(u)]^2}{32}.
 \end{aligned}
 \tag{LI12}
\]
For the individual bounds, integrate the same curvature with weights
\(t\) or \(1-t\).

Define two Markov kernels independent of \(u\):

* \(T_Q\) keeps the full separator record and redraws the changed
  interiors from \(Q^s\).
* \(T_P\) keeps the full separator record and redraws the changed
  interiors from \(K^s\).

For the all-cell construction, every interior is changed. For a
finite modification, both channels also keep the unmodified spins.
One may include those spins in the retained record; conditional on
the separator, their sourced law is common to the two experiments.
Thus their addition changes neither LI12 nor the budgets in LI13.

At zero source, \(\mu T_Q=\widetilde\mu_m\) and
\(\widetilde\mu_mT_P=\mu\) exactly. At a nonzero source, the output of
\(T_Q\) from \(\mu_u\) has marginal \(\mu_{u,S}\) and conditional
kernel \(Q^s\), while the target \(\widetilde\mu_u\) has marginal
\(\widetilde\mu_{u,S}\) and the tilted kernel \(Q_u^s\).
The entropy chain rule gives
\[
 \begin{aligned}
 D(\mu_uT_Q\|\widetilde\mu_u)
 +D(\widetilde\mu_u\|\mu_uT_Q)
 &\le D_Q(u)+\frac{[D_P(u)+D_Q(u)]^2}{16},\\
 D(\widetilde\mu_uT_P\|\mu_u)
 +D(\mu_u\|\widetilde\mu_uT_P)
 &\le D_P(u)+\frac{[D_P(u)+D_Q(u)]^2}{16}.
 \end{aligned}
 \tag{LI13}
\]
To justify the conditional terms, each direction of
\(D(Q^s\|Q_u^s)\) is at most \(D_Q(u)/2\), by the uniform product
source Hessian. Each direction for \(K^s,K_u^s\) is at most
\(D_P(u)/2\), by UF8. The two averages use their correct, possibly
different, sourced separator marginals. No triangle inequality for
relative entropy is used.

Thus the two **different zero-source models** give asymptotically
equivalent bounded smooth-source statistical experiments whenever
the budgets vanish. Both comparison channels are fixed before the
source is chosen. This is stronger than merely comparing one pair of
source partition functions, and does not require the original and
replacement zero-source full laws to have small relative entropy.

For an infinite collection of cells, prove LI12--LI13 first with
finitely many source coefficients and finite conditional products.
Absolute summability makes \(X_u\) uniformly approximable at fixed
mesh; the deterministic square budgets and lower semicontinuity of
entropy pass the inequalities to the countable product kernels.
The conditional source comparison is also directly covered by the
infinite-sum extension in UF8--UF9.

## 5. The microscopic information cost is genuinely extensive

The replacement has a uniform positive information cost per
interior spin. This is an actual Ising calculation, not an abstract
large-KL example.

Fix one interior cube and a separator record \(s\), and abbreviate
its original and product laws to \(P,Q\). Since their one-point means
agree, \(\log Q\), which is a sum of one-site affine functions, has
the same expectation under both. The boundary-field terms in
\(\log P\) also have the same expectation. It follows exactly that
\[
 \boxed{
 D(P\|Q)+D(Q\|P)
 =\beta_c\sum_{\{x,y\}\subset I_z,\ x\sim y}
       \operatorname{Cov}_{P}(\sigma_x,\sigma_y).
 }
 \tag{LI14}
\]
Every internal bond is counted once. In particular the right side
is at most \(3\beta_c|I_z|\).

There is a lower covariance floor, uniform over the finite graph,
the separator record, and arbitrary additional pins away from a
chosen remaining edge. For an adjacent pair, condition on every
other spin. Its two-spin partition function is
\[
 Z=2\{e^{\beta_c}\cosh(h_x+h_y)
             +e^{-\beta_c}\cosh(h_x-h_y)\},
 \qquad |h_x|,|h_y|\le5\beta_c.
\]
The conditional covariance equals
\[
 \frac{8\sinh(2\beta_c)}{Z^2}
 \ge \kappa_\beta,\qquad
 \kappa_\beta=\tfrac12 e^{-22\beta_c}\sinh(2\beta_c)>0.
 \tag{LI15}
\]
Indeed \(Z\le4e^{11\beta_c}\). The conditional means of each member
of the pair are increasing functions of the other spins. Their
covariance under the remaining ferromagnetic marginal is
nonnegative by FKG. Total covariance therefore proves the same
floor \(\kappa_\beta\) before conditioning on those remaining spins.
The argument still holds after any subset of other spins is pinned.

Choose disjoint nearest-neighbor pairs in a coordinate direction.
For an interior side \(n=m-1\ge2\), there are
\(\lfloor n/2\rfloor n^2\ge |I_z|/3\) such pairs.

For the forward entropy, \(D(P\|Q)\) is the total correlation of
\(P\). Entropy subadditivity over these pairs gives
\[
 D(P\|Q)\ge\sum_{\{x,y\}\text{ in the matching}}
    I_P(\sigma_x;\sigma_y)
 \ge\frac{\kappa_\beta^2}{6}|I_z|.
 \tag{LI16}
\]
For a binary pair with its own product marginals, total variation
distance is exactly one half of its covariance. Pinsker thus gives
\(I_P(\sigma_x;\sigma_y)\ge\kappa_\beta^2/2\), proving the second
inequality.

The reverse direction is extensive as well. Reveal those pairs
successively. The conditional pair law under \(P\), given any
earlier revealed values, still has covariance at least
\(\kappa_\beta\), by LI15. Under the product \(Q\), the pair law is
independent. For any two laws on a binary pair,
\[
 |\operatorname{Cov}_{P'}(X,Y)-\operatorname{Cov}_{Q'}(X,Y)|
 \le 6\|P'-Q'\|_{\rm TV}.
\]
This follows by bounding the \(XY\) expectation difference by twice
TV and the product of means difference by four times TV.
Pinsker and the conditional entropy chain rule consequently give
\[
 D(Q\|P)\ge\frac{\kappa_\beta^2}{54}|I_z|.
 \tag{LI17}
\]
Remaining unpaired spins contribute nonnegative terms.

For any finite changed cell family, average these identities and
bounds under the common actual separator marginal. If \(V\) is its
number of interior spins, then
\[
 \begin{aligned}
 D(\mu\|\widetilde\mu_m)&\ge c_\beta V,\\
 D(\widetilde\mu_m\|\mu)&\ge c_\beta V,\\
 D(\mu\|\widetilde\mu_m)+D(\widetilde\mu_m\|\mu)
 &\le 3\beta_c V,
 \qquad c_\beta=\kappa_\beta^2/54.
 \end{aligned}
 \tag{LI18}
\]
Here the full laws differ on just those interiors. Equivalently,
observe the changed interiors and their adjacent raw separator
record; this finite joint experiment has exactly the same entropy
calculation. Therefore, for the all-cell construction LI3, both
full infinite-volume relative entropies are infinite, as follows by
increasing these finite observed families.

If the changed cells fill a fixed positive physical volume and
\(am\to0\), then \(V\asymp a^{-3}\). Thus the entropy divergence is
present on the same growing windows used by macroscopic fields.

## 6. A common coupling in a negative Sobolev norm

Draw \(S\) from its exact marginal \(\eta\). Conditional on \(S\),
draw \(\sigma\) from the original product of cell kernels and
\(\tau\) independently from the replacement product kernel.
Use the same separator spins for both configurations.

Since their conditional linear means agree, LI7 gives
\[
 E\!\left[
 e^{t\sum_xu_x(\sigma_x-\tau_x)}\mid S\right]
 \le \exp\!\left\{\frac{t^2}{2}[D_P(u)+D_Q(u)]\right\}.
 \tag{LI19}
\]
There is no conditional mean difference in this formula.

For \(0<a\le1\), let
\[
 \Phi_a^\sigma(f)=b_a\sum_xf(ax)\sigma_x,\qquad
 \Phi_a^\tau(f)=b_a\sum_xf(ax)\tau_x,
 \qquad
 v_{a,m}=b_a^2a^{-3}m^2.
 \tag{LI20}
\]
Choose the fixed source Hilbert space
\[
 \mathcal H=\{f:\langle x\rangle^4f\in H^2(\mathbb R^3)\},\qquad
 \|f\|_{\mathcal H}=\|\langle x\rangle^4f\|_{H^2}.
\]
Sobolev evaluation and the lattice sum imply
\(\sum_x|f(ax)|^2\le Ca^{-3}\|f\|_{\mathcal H}^2\).
Equations LI6 and LI19 imply all fixed scalar moment bounds
\[
 \|\Phi_a^\sigma(f)-\Phi_a^\tau(f)\|_{L^p}
 \le C_p\sqrt{v_{a,m}}\|f\|_{\mathcal H},
 \qquad 1\le p<\infty.
 \tag{LI21}
\]

There is also a full Hilbert-valued bound. If \((e_j)\) is an
orthonormal basis of \(\mathcal H\), the squared norm of point
evaluation gives
\[
 \sum_j|e_j(x)|^2\le C\langle x\rangle^{-8}.
\]
Tonelli, LI19 at the variance level, and lattice summation prove
\[
 E\|\Phi_a^\sigma-\Phi_a^\tau\|_{\mathcal H^*}^2
 \le Cb_a^2m^2\sum_x\langle ax\rangle^{-8}
 \le C v_{a,m}.
 \tag{LI22}
\]
The same argument with Minkowski applied to
\(\sum_j|\Phi_a^\sigma(e_j)-\Phi_a^\tau(e_j)|^2\), followed by the
scalar sub-Gaussian moments, gives
\[
 \left\|\|\Phi_a^\sigma-\Phi_a^\tau\|_{\mathcal H^*}\right\|_{L^p}
 \le C_p\sqrt{v_{a,m}},
 \qquad 1\le p<\infty.
 \tag{LI23}
\]
The source weight exponent four also makes every fixed-mesh bounded
spin configuration a continuous functional on \(\mathcal H\).
Thus the displayed dual norms are well-defined, not merely formal
basis sums.

If \(v_{a,m}\to0\), this is a vanishing coupled field difference in a
fixed Hilbert space continuously embedded in \(\mathcal S'\).
Tightness and subsequential distributional limits therefore transfer
between the two field families. Transfer of all mixed moments
additionally requires uniform higher moments of the original fields;
LI23 alone does not provide those moments when their conditional
mean field is unbounded at the chosen normalization.

## 7. Mesoscopic windows and source-experiment error

For a source ball \(u_x=b_af(ax)\), \(\|f\|_{\mathcal H}\le R\),
LI9 gives
\[
 \sup_{\|f\|_{\mathcal H}\le R}
 \left|\log\mu(e^{\Phi_a(f)})
       -\log\widetilde\mu_m(e^{\Phi_a(f)})\right|
 \le C R^2v_{a,m}.
 \tag{LI24}
\]
Pinsker applied to the individual versions of LI13 bounds the
deficiency in each direction between the source experiments by
\[
 C R\sqrt{v_{a,m}}+C R^2v_{a,m}.
 \tag{LI25}
\]
Here deficiency means the supremum, over this same source family,
of total variation error after the stated source-independent
Markov reconstruction. No optimality of the particular channels
is asserted. The explicit channels prove the bound.

For the candidate pure-power normalization
\(b_a=c\,a^{3-\Delta}\),
\[
 v_{a,m}=c^2a^{3-2\Delta}m^2.
 \tag{LI26}
\]
Every growing choice \(m\asymp a^{-\gamma}\) with
\(0<\gamma<(3-2\Delta)/2\) is allowed, with integer rounding harmless.
In particular \(m\asymp a^{-1/2}\) works for every candidate
\(\Delta\in(1/2,1)\), giving \(v_{a,m}\lesssim a^{2-2\Delta}\).
This does not construct \(\Delta\) or establish fixed-power
tightness.

For pressure normalization \(b_a=P^{-1}(a^3)\), the previously
established bound \(b_a\le Ca^{9/4}\), used in UF26, gives
\[
 v_{a,m}\le C a^{3/2}m^2.
 \tag{LI27}
\]
Hence any \(0<\gamma<3/4\) is allowed. At \(m\asymp a^{-1/2}\),
the log-source error is \(O(R^2a^{1/2})\), the coupled field error
is \(O(a^{1/4})\), and the source-experiment deficiency is
\(O(Ra^{1/4}+R^2a^{1/2})\).
Growing source balls are allowed whenever \(R_a^2v_{a,m}\to0\).
For dyadic meshes and any strict power window above, these error
bounds are summable. They compare the two families at each mesh;
they do not compare either family to itself at successive meshes.

## 8. What has and has not been removed

The construction replaces every interior conditional joint shape,
including its nearest-neighbor pair correlations, while retaining
the original separator law and the exact conditional mean function.
It therefore supplies a nonlinear actual-model class in which
global microscopic information budgets are unnecessarily restrictive.
The positive covariance calculation LI14--LI18 makes that distinction
quantitative.

The remaining object is the joint law of
\[
 f\longmapsto
 b_a\left[
 \sum_{x\in\Sigma_m}f(ax)S_x+
 \sum_{x\notin\Sigma_m}f(ax)m_x(S)\right].
 \tag{LI28}
\]
It can retain all the critical long-distance information. No
finite-dimensional magnetic/thermal closure is inferred from the
replacement of interior shapes.

In particular:

* The two models use the same retained zero-source marginal; this
  is not a contraction between different such marginals.
* The source-independent channels are asymptotic equivalences of
  statistical experiments, not a strict O1 contraction.
* Keeping exact conditional means is substantive. Replacing them
  by local averages, a linear predictor, sparse sampled spins, or
  finitely quantized coordinates needs its own error estimate.
* The mean-matched replacement does not remove the raw separator
  collar or establish locality of a compressed response-record law.
* The extensive physical interaction scores in the original
  thermal or soft-spin interpolation do not automatically preserve
  these conditional means.

The useful next task is to estimate the evolution of LI28 under
genuine spatial/field rescaling, or to prove a small change in that
mean-field law for a specified physical perturbation. The current
comparison removes an explicitly paid conditional-noise sector and
shows why small global KL should not be imposed on that sector.
It does not supply a nonzero non-Gaussian limit, full-sequence
uniqueness, a pure-power amplitude, or conformal covariance.

## Inputs and derivation record

1. [Uniform fiber source bounds][UF], UF4--UF9 and UF16--UF21:
   the all-record covariance/MGF budgets and the preexisting
   same-law predictor reconstruction. Its DSS and infrared
   provenance is retained at that ordinary-fiber scope.
2. [Earlier conditional fluctuations][CF], especially CF13--CF25:
   original-law smooth-observable reductions. Those estimates
   concern a different blocking or predictor reduction; this note
   does not claim those reductions as new.
3. [Observable quotient and elimination][OQ]: exact
   source-preserving isometry and the requirement to distinguish
   preserved source information from contraction of retained laws.

LI2--LI3 use finite DLR factorization. LI9--LI13 follow from the
displayed conditional budgets, potential interpolation, and the
entropy chain rule. LI14--LI18 are the finite Ising covariance and
information calculation given in full above. LI19--LI27 follow from
the explicit coupling and source-space trace estimate. No numerical
certificate or independent audit is used.

[UF]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/uniform-fiber-source.md
[CF]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-fluctuation.md
[OQ]: observable-quotient.md

