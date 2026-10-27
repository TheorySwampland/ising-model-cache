# A uniform source class for every separator fiber

Date: 2026-10-27. Forward exploration from main
f307c1393ebfc9eb2462b236aa8788f599befbc0. The full root guide and
unit ENTRY.md were reread. This note imports a specifically stated
public correlation theorem and derives its consequences for the actual
separator construction. No independent review, formal verification or
priority claim is made.

## 1. The new input and its scope

The signed boundary fields of the ordinary separator fibers can be
controlled uniformly. The applicable external result is Ding--Song--Sun,
*A New Correlation Inequality for Ising Models with External Fields*,
[arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
Corollary 1.3, equation (1.4). On any finite ferromagnetic pair graph,
for every real, arbitrarily signed external field g,
\[
 0\le \operatorname{Cov}_{g}(\sigma_x,\sigma_y)
       \le\langle\sigma_x\sigma_y\rangle_0.
 \tag{UF1}
\]
The lower bound is FKG. The upper bound is the cited theorem, with
exactly the same edges and couplings on the right and with zero field.
Its field convention is the field directly in the Gibbs exponential.
The authors absorb inverse temperature into the couplings, as may be
done here. Their statement also allows infinite pinning fields; only
finite boundary-induced fields on the open interiors are needed below.

Theorem 1.1 in that paper bounds the difference of a spin mean between
fields g+h and g-h by its counterpart at h and -h for h>=0. Taking
h=epsilon delta_y, dividing by 2 epsilon and sending epsilon to zero
gives (UF1), as written in its Section 3. The finite graph, sign scope,
free-boundary interpretation and this corollary proof were read. The
paper's subcritical exponential-mixing corollary is not invoked at
criticality.

This is an entrywise covariance theorem. It is not an operator
monotonicity statement for arbitrary signed test vectors, nor a claim
that arbitrary signed fields can be ordered monotonically. Absolute
source coefficients are kept explicitly in every application below.
Hard block-moment constraints are outside the theorem's hypotheses.

The earlier [retained-entropy-flow.md](retained-entropy-flow.md)
used an original-state averaged bound, proved from FKG without (UF1).
The present stronger conclusion uses the additional public input:
ordinary separator fibers have a uniform conditional source norm,
independent of the boundary record and of the background field.

## 2. Deterministic fiber susceptibility norm

Keep the original nearest-neighbor critical free state mu. For an
integer m>=1 let
\[
 \Sigma_m=\{x\in\mathbb Z^3:x_i\in m\mathbb Z
                         \text{ for some }i\},\qquad
 I_z=mz+\{1,\ldots,m-1\}^3.
 \tag{UF2}
\]
Write S_m for the sigma-algebra of separator spins. Conditional on a
record s, the interiors are independent finite Ising models. A signed
interior source u produces on I_z the fields
\[
 g_x=u_x+\beta_c\sum_{y\in\Sigma_m:y\sim x}s_y.
 \tag{UF3}
\]
Thus (UF1), followed by restoration of edges in a zero-field free
exhaustion, gives for every s and every u
\[
 0\le C_{I_z}^{s,u}(x,y)
      \le G_{I_z}^{\mathrm f,0}(x,y)
      \le G_{\mathbb Z^3}(x-y)
      \le\frac{C}{1+|x-y|}.
 \tag{UF4}
\]
The first comparison is DSS on the finite open graph I_z. The second
is ordinary zero-field GKS. Only the last is the original homogeneous
infrared estimate. There is no assumption of a homogeneous Fourier
symbol for a conditional graph.

For absolutely summable real coefficients w define
\[
 \mathcal D_m(w)=\sum_z\sum_{x,y\in I_z}
       |w_x|\,G_{I_z}^{\mathrm f,0}(x,y)\,|w_y|.
 \tag{UF5}
\]
Boundary coefficients do not appear because those spins are fixed in
the fiber. For Y_w=sum_x w_x sigma_x, (UF4) proves
\[
 \boxed{\quad
 \operatorname{Var}_{K_u^m(s)}Y_w\le\mathcal D_m(w)
       \le C m^2\sum_x w_x^2.
 \quad}
 \tag{UF6}
\]
Here K_u^m(s) is the product of the actual finite conditional laws at
interior source u. The last inequality uses
2|w_xw_y|<=w_x^2+w_y^2 and the lattice sum
sum_(|y-x|<=Cm)(1+|x-y|)^(-1)<=Cm^2. Infinite sums follow by truncation;
at fixed mesh all sources used below are absolutely summable.

The bound is uniform in s and in arbitrary signed u. It concerns
ordinary finite Ising fibers. It does not apply to the hard moment
fibers of separator-flow.md or to the stronger dimer couplings in
conditional-fluctuation.md.

## 3. A uniform all-strength source channel

For fixed s,u,w, twice differentiating the finite conditional log
partition function along u+t w gives its variance of Y_w. Equation
(UF6) holds at every t, including negative t. Integration therefore
gives
\[
 \boxed{\quad
 \log E_{K_u^m(s)}
     e^{t(Y_w-E_{K_u^m(s)}Y_w)}
       \le\frac{t^2}{2}\mathcal D_m(w),
       \qquad t\in\mathbb R.
 \quad}
 \tag{UF7}
\]
This conditional sub-Gaussian bound is independent of the magnitude
of the background source u and holds for every retained record.

Let u and v be two interior sources. The two Bregman formulas for
their product conditional laws give
\[
 \begin{aligned}
 D(K_u^m(s)\Vert K_v^m(s))
       &\le\tfrac12\mathcal D_m(u-v),\\
 D(K_v^m(s)\Vert K_u^m(s))
       &\le\tfrac12\mathcal D_m(u-v).
 \end{aligned}
 \tag{UF8}
\]
More precisely their sum is bounded by D_m(u-v), because the
interpolation weights t and 1-t add to one. No replacement of an
endpoint separator marginal by an intermediate one is involved:
(UF8) holds before any such marginal is averaged.

For any probability law eta on the separator records, the two full
laws eta K_u and eta K_v have the same retained marginal. The entropy
chain rule consequently gives
\[
 D(\eta K_u\Vert\eta K_v)+D(\eta K_v\Vert\eta K_u)
       \le\mathcal D_m(u-v).
 \tag{UF9}
\]
Thus the conditional-channel statement is uniform even under a
retained reweighting for which no entropy or density bound is known.

For fields X_a(f)=b_a sum_x f(ax) sigma_x and ell=am<=1, use the
weighted source Hilbert space H from separator-response.md. Its
sampled L2 bound and (UF6) imply
\[
 \mathcal D_m(b_af(a\cdot))
 \le C\|f\|_{\mathcal H}^2 v_a,\qquad
 v_a=b_a^2a^{-5}\ell^2.
 \tag{UF10}
\]
The constant has no dependence on the source radius. In particular
the conditional Fisher-loss form for directions g is bounded by
C v_a ||g||_H^2 at every signed source background. This is positivity
of a conditional covariance form together with an absolute-coefficient
upper bound; it does not assert a signed Loewner comparison with G.

## 4. An arbitrary terminal weight survives the whole entropy flow

Fix a terminal grid M. Let F be any nonnegative S_M-measurable weight
with 0<mu(F)<infinity, and put
\[
 d\mu^F=\frac{F}{\mu(F)}\,d\mu,
 \qquad
 d\mu_f^F=\frac{e^{X_a(f)}}{E_{\mu^F}e^{X_a(f)}}\,d\mu^F.
 \tag{UF11}
\]
At a fixed mesh X_a(f) is bounded because its coefficients are in
ell^1, so the second measure is defined for every such F.

If m divides M, then S_M is contained in S_m. The factor F is
constant on each S_m fiber. Therefore its zero-source conditional
kernel remains K_0^m, and the same explicit local heat-bath kernel
H_m from retained-entropy-flow.md satisfies
\[
 \mu^F\mathsf H_m=\mu^F.
 \tag{UF12}
\]
The nested kernels still compose exactly, since their cylinder
identity does not depend on the initial law.

The source law mu_f^F and its heat-bath image have the same separator
marginal. Average (UF8) with u=b_af and v=0 under that exact marginal:
\[
 \boxed{\quad
 D(\mu_f^F\Vert\mu_f^F\mathsf H_m)
 +D(\mu_f^F\mathsf H_m\Vert\mu_f^F)
       \le C v_a\|f\|_{\mathcal H}^2.
 \quad}
 \tag{UF13}
\]
This removes both the subpolynomial Holder loss and the single-cell
source-amplitude term of EF25--EF30. No pressure exponential envelope,
finite entropy of F, or bounded source strength is needed for (UF13).

Choose m_0=1 dividing m_1 dividing ... dividing m_J=M and set
nu_j=mu_f^F H_(m_j). Relative to mu^F their densities are nested
conditional expectations. Exactly as for EF34,
\[
 \boxed{\quad
 \sum_{j=1}^J D(\nu_{j-1}\Vert\nu_j)
 =D(\mu_f^F\Vert\nu_J)
 =D(\mu_f^F\Vert\mu^F)-D(\nu_J\Vert\mu^F)
 \le C v_{a,M}\|f\|_{\mathcal H}^2.
 \quad}
 \tag{UF14}
\]
At each fixed a these source entropies are finite, so the subtraction
is justified. The sum is forward only. The terminal reverse entropy
has the separate bound (UF13).

For a prior on any source family, the same uniform conditional
comparison also gives
\[
 I(f;\sigma\mid S_M)
       \le C v_{a,M}E\|f\|_{\mathcal H}^2.
 \tag{UF15}
\]
The weight F must be the same for the members of this source
experiment. It may depend on a and may encode large terminal
interactions. These statements deliberately leave its retained
distribution unspecified. They do not compare different choices
of F with each other.

## 5. Predictor-source reconstruction without a density assumption

At a fixed m let
\[
 M_m(f)=E_\mu[X_a(f)\mid S_m],\qquad
 W_m(f)=\log E_\mu[e^{X_a(f)-M_m(f)}\mid S_m],
 \quad D_f=\mathcal D_m(b_af(a\cdot)).
 \tag{UF16}
\]
The conditional source bound gives, for every separator record,
\[
 0\le W_m(f)\le D_f/2.
 \tag{UF17}
\]
For any weight F measurable in S_m, the exact retained source density
relative to mu^F on that record is proportional to exp(M_m(f)+W_m(f)).
Replace it by exp(M_m(f)), while using the exact source-dependent
conditional kernel K_(b_af)^m in reconstruction. Call the full law
tilde_mu_f^F. It has the exact expression
\[
 d\widetilde\mu_f^F
   =\frac{e^{X_a(f)-W_m(f)}}{E_{\mu^F}e^{M_m(f)}}\,d\mu^F.
 \tag{UF18}
\]
The partition functions already satisfy the uniform real-source bound
\[
 0\le\log E_{\mu^F}e^{X_a(f)}
       -\log E_{\mu^F}e^{M_m(f)}\le D_f/2.
 \tag{UF19}
\]
There is no uniform bound on either log partition function separately
being assumed here.

To compare the two retained marginals, interpolate their log density
by M_m(f)+tW_m(f). Its log normalizer has second derivative Var_t W.
The range bound (UF17) gives Var_t W<=D_f^2/16. Thus
\[
 \boxed{\quad
 D(\mu_f^F\Vert\widetilde\mu_f^F)
 +D(\widetilde\mu_f^F\Vert\mu_f^F)\le D_f^2/16,
 \qquad
 \|\mu_f^F-\widetilde\mu_f^F\|_{\rm TV}\le D_f/8.
 \quad}
 \tag{UF20}
\]
For the TV constant, each individual entropy is at most D_f^2/32,
and the convention is TV=(1/2) integral |dP-dQ|. The comparison holds
for every integrable F. The source-dependent kernel in (UF18) differs
from the zero-source kernel in (UF13); their error orders should not
be conflated.

The conditional mean-square estimate is similarly uniform. For a
probe g, let R_g=X_a(g)-M_m(g), D_g=D_m(b_ag). Along a source f the
change of its conditional mean is at most sqrt(D_f D_g). This follows
by integrating its covariance with X_a(f), using Cauchy--Schwarz and
(UF6) at every intermediate field. Its conditional variance is at
most D_g. Consequently
\[
 E_{\mu_f^F}R_g^2\le D_g(1+D_f).
 \tag{UF21}
\]
Again F incurs no additional cost because it is constant inside the
conditioned fiber.

## 6. Removing the direct separator source in the original law

For this section F=1. Put
\[
 W_\Sigma(f)=b_a\sum_{x\in\Sigma_m}f(ax)\sigma_x,
 \qquad Y_a(f)=X_a(f)-W_\Sigma(f),
 \qquad \rho_a=b_aa^{-3/2}/\ell.
 \tag{UF22}
\]
The sparse-plane counting of SO3--SO4 bounds the original zero-field
quadratic form on absolute separator coefficients by
C rho_a^2 ||f||_H^2. DSS also bounds that same variance under every
signed linear spin source on a finite free box. Passing a fixed
summable source through the free exhaustion preserves its tilted
finite moments. Thus the global source interpolation from Y to X has
the uniform curvature bound
\[
 \operatorname{Var}_{\mu_{Y+tW_\Sigma}} W_\Sigma
       \le C\rho_a^2\|f\|_{\mathcal H}^2,
       \qquad 0\le t\le1.
 \tag{UF23}
\]
One may first truncate the sources at fixed a; bounded spins and
absolute summability justify removing that cutoff. This proves
\[
 D(\mu_X\Vert\mu_Y)+D(\mu_Y\Vert\mu_X)
       \le C\rho_a^2\|f\|_{\mathcal H}^2.
 \tag{UF24}
\]
Unlike the earlier Holder argument, the bound has no exponential
growth factor in the source radius.

The conditional laws of mu_X and mu_Y given S_m coincide exactly.
Use the entropy chain rule with the actual retained marginal of
mu_Y, then apply (UF8), (UF24) and data processing to obtain
\[
 \boxed{\quad
 D(\mu_X\Vert\mu_Y\mathsf H_m)
 +D(\mu_Y\mathsf H_m\Vert\mu_X)
 \le C\|f\|_{\mathcal H}^2(v_a+\rho_a^2).
 \quad}
 \tag{UF25}
\]
This does not use a triangle inequality for KL. The retained source
in mu_Y H_m remains the product of the local partition ratios of
EF17, with its direct separator term omitted.

Equation (UF25) is not asserted uniformly over arbitrary F from
Section 4. An arbitrary retained weight can align distant separator
spins and enlarge the direct separator-source variance. The
all-record fiber estimate and the original-law sparse-source
estimate have different scopes.

### Pressure normalization and the original fixed-power candidate

At b_a=P^(-1)(a^3), the sufficient scale window remains
1/4<theta<3/4 for ell comparable to a^theta. At ell comparable to
sqrt(a), however, the logarithmic loss disappears:
\[
 v_a+\rho_a^2\le C a^{1/2},\qquad
 \mathrm{KL}\le C R^2a^{1/2},\qquad
 \mathrm{TV}\le C R a^{1/4}
 \quad(\|f\|_{\mathcal H}\le R).
 \tag{UF26}
\]
Thus source balls with R_a=o(a^(-1/4)) are allowed. For the
source-dependent reconstruction (UF20), the corresponding bounds
are KL<=C R^4 a and TV<=C R^2 a^(1/2), also uniformly over terminal
retained weights.

The derivation did not require pressure normalization. If instead
b_a=c a^(3-Delta), at the same balanced scale one has
\[
 v_a+\rho_a^2\le C_c a^{2-2\Delta}.
 \tag{UF27}
\]
Hence (UF25) tends to zero for every candidate Delta in (1/2,1),
without first assuming a bounded variance of X_a(f). The uniform
source ball may grow as R_a=o(a^(-(1-Delta))). This is a statement
about normalized source-tilted spin laws and the real partition
comparison (UF19). It does not supply tightness, moment convergence
or a nonzero limit at the fixed-power normalization. Those missing
assertions must not be inferred from a small conditional source error.

## 7. General entropy transfer and the surviving cut obstruction

The unconditional residual R_g is sub-Gaussian with variance proxy
D_g by (UF7). For every nu absolutely continuous with respect to mu,
the exponential-square estimate and the entropy variational inequality
give
\[
 E_\nu R_g^2
       \le C D_g[1+D(\nu\Vert\mu)].
 \tag{UF28}
\]
For example, integrate the conditional Gaussian bound against a
standard normal to obtain E exp(R_g^2/(4D_g))<=sqrt(2), then use the
variational entropy inequality. The zero D_g case is immediate.

The kernel H_m preserves mu and contracts relative entropy to it.
Under the natural coupling sigma~nu, sigma'~H_m(sigma,.), the
separator record is the same, so the predictors cancel. Therefore
\[
 E|X_a(g)(\sigma)-X_a(g)(\sigma')|^2
       \le C v_a\|g\|_{\mathcal H}^2[1+D(\nu\Vert\mu)].
 \tag{UF29}
\]
Nested kernels again make this a terminal-scale bound for any number
of updates. This improves EF44--EF47 by replacing q_a=m v_a with
v_a in the generic entropy payment.

It still cannot pay an actual complete grid cut in a fixed physical
box. The previous finite-energy theorem EF53 gives
H_cut asymptotic to a^(-2)/ell, with both an upper and a strictly
positive lower constant. Since P(h)<=h implies b_a>=a^3,
\[
 v_aH_{\rm cut}\ge c b_a^2a^{-7}\ell
                   \ge c\ell/a=c m\longrightarrow\infty.
 \tag{UF30}
\]
This supersedes the older m^2 obstruction for the weaker q_a budget:
the improved sufficient criterion still fails, now by at least m.
Weights depending only on the terminal record are covered without
entropy by Section 4, but a full grid cut also changes the interior
boundary couplings and is not such a weight.

## 8. Why the entrywise comparison is not a signed matrix comparison

A two-spin example records this scope directly. Give two spins a
coupling J>0, set r=tanh J, and let Y=sigma_1-sigma_2. At zero field,
\[
 EY^2=2(1-r),\qquad
 \kappa_4(Y)=4(1-r)(3r-1).
 \tag{UF31}
\]
Tilting by tY means the mixed-sign external field (t,-t). If r>1/3,
the second derivative at zero of Var_t(Y) is positive. Thus its
variance increases for small nonzero t, although each individual
spin-spin covariance is bounded above by its zero-field value as in
(UF1). For example J=log 2 gives r=3/5 and kappa_4(Y)=32/25>0.

The example concerns arbitrary mixed-sign backgrounds. It neither
proves nor disproves the separately adopted nonnegative-field signed
comparison used in magnetic-scale.md and interface-allocation.md.
No such nonpublic comparison is needed in the present note.

## 9. Constructive consequence and remaining obligation

The new public input upgrades the separator-only construction to an
all-record, all-strength conditional source class. It is stable under
the actual nested local kernels and even under an arbitrary integrable
weight on the terminal record. Real source partition functions and
source-tilted full-spin laws are controlled with explicit power errors,
including at an arbitrary candidate pure-power normalizer.

The retained zero-source action remains the actual interacting
separator marginal. Its macroscopic nonlinear response is not
estimated from below by these upper bounds. The complementary
[retained-interaction-response.md](retained-interaction-response.md)
studies that action and its critical influence mode; the hierarchical
gluing route in [interface-allocation.md](interface-allocation.md)
targets the pressure deficit directly. No source approximation in
this note is substituted for noncollapse, fixed-power tightness,
full-mesh uniqueness or special conformal covariance.
