# Direction 8 status: complete multispin stability, latent actions and response density

Updated: 2026-10-29, America/Los_Angeles, nineteenth exploration batch.
The complete unit ENTRY.md and root guide were reread.
Starting research snapshot: main
be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1.

## Current verdict

**The complete original-Ising conformal-limit target, full real-mesh
convergence, fixed pure-power normalization and strict physical
transverse contraction O1 remain open.**

The nineteenth batch advances four concrete interfaces. CSA
extends signed-pair spatial control to a complete small multispin
interaction and preserves the useful conditional covariance
scale. CLA reconstructs the full retained action for non-Gaussian
strongly convex latent laws, with large trace allowed. LCI proves
that a subextensive number of linear conditioned features cannot
convexify the specified critical checkerboard auxiliary posterior.
DRA controls the actual endpoint-response density, resolves
every prescribed atomic clipping threshold above one for an
explicit sparse family, and enlarges the unanchored sparse
sharp-clipping field path.

Sparse-terminal CSA/CLA applications retain RT/HF's exploratory
all-field/further-pin covariance and locality premises.
Checkerboard product-base specializations are exact without
that premise. LCI and DRA do not use hidden mass. DRA keeps
the inherited endpoint, source-FK and Wick inputs and takes
the endpoint limit before enlarging the observation.
New derivations were read for integration, not independently
certified. No literature-priority claim is made.

| Nineteenth-batch note | Main result | Essential scope |
| --- | --- | --- |
| [CSA1--CSA35](../work/coupled-spatial-action-stability.md) | Simultaneous pair coupling, complete multispin perturbation, hidden uniqueness, pin/retained-response locality and all-field covariance with no block-volume loss | Complete weighted interaction norm, original cross fields and all retained/exterior terms; actual generated critical membership remains unpaid |
| [CLA1--CLA26](../work/convex-latent-action-reconstruction.md) | Fixed-center non-Gaussian coupling path, complete finite-sweep action, full-law directed entropy/TV and compact source comparison at large trace | Strongly convex latent representation and exact base; original retained law remains; no efficient implementation or arbitrary physical-quartic representation asserted |
| [LCI1--LCI23](../work/latent-conditioning-index.md) | Exact isotropic negative index and sharp linear-conditioning threshold; robust extensive anisotropic obstruction | Specified independent Gaussian-smoothed checkerboard stars and linear conditioning; no general representation or dynamics no-go theorem |
| [DRA1--DRA38](../work/diffuse-response-anti-concentration.md) | Endpoint-response density, sparse fixed atomic half jumps, unanchored sharp clipping at SOC radius and solid-cube FK criterion | Prescribed K and finite anchor fixed first; anchored and unanchored paths differ; solid-cube cluster geometry remains open |

## Nineteenth-batch results and their model boundaries

### A. A complete small multispin action preserves spatial control

For QSL's actual signed pair law, complete the microscopic
matrix as \(A=J+D\succeq0\), retain its exact Ising diagonal
constant, and write
\[
 Q=(I-G|A|)^{-1}G,\qquad
 \Pi=Q|W|,\qquad
 s=\|\Pi\|_{\kappa}^{\rm rc}.
 \tag{S19.1}
\]
G is the all-field, all-further-pin base covariance majorant;
W includes the original and added physical cross-pair fields.
The weighted absolute budget \(q=g_\kappa a_\kappa<1\)
is unchanged. A common-noise mobility-A posterior diffusion,
followed by a monotone sandwich coupling of the base laws,
gives one coupling with
\[
 {\mathbb P}(\sigma_i\ne\sigma_i')
       \le\tfrac12[Q|h-h'|]_i
 \quad\hbox{for every i simultaneously}.
 \tag{S19.2}
\]
This strengthens the previous covariance and sequential local
TV comparisons. Singular A follows by an exact diagonal
regularization and a finite coupling-simplex limit.

Let the complete multispin family, including all physical
retained and exterior dependence, satisfy
\[
 \epsilon=\sup_x\sum_{S\ni x}|S|
      e^{\lambda\operatorname{diam}_1S}\|\Phi_S\|_\infty .
 \tag{S19.3}
\]
Choose
\[
 \ell\ge\max\{2,\lceil16s/\kappa\rceil\},\qquad
 \alpha=\min\{\kappa/2,\lambda,1/(6\ell)\},\qquad
 \epsilon\ell^3(1+s)\le1/32.
 \tag{S19.4}
\]
Every translated full cube updates its intersection with the
free graph at rate \(\ell^{-3}\). Thus every free site has
coverage exactly one, even near a boundary or a further pin.
An exact common-part reweighting of the simultaneous pair
coupling pays every nonaffine pin term. The resulting weighted
row and column influence norm is less than \(1/2\), giving a
block gap \(\gamma>1/2\), hidden uniqueness, joint local
comparison and a full pin-response matrix P with
\[
 \|P\|_\alpha^{\rm rc}\le4(s+1).
 \tag{S19.5}
\]
The argument counts all labelled supports, with no bounded
arity or sign restriction.

The block Poincare inequality is applied to a linear spin
functional before comparing inside each block. Using the
pair covariance and coverage one yields
\[
 \operatorname{Cov}_{K_h^{\tau,J,\Phi}}(\sigma)
       \preceq H_{\rm full}I,\qquad
 H_{\rm full}\le3H_{\rm pair},\qquad
 H_{\rm pair}=\frac{g_\kappa}{1-q}.
 \tag{S19.6}
\]
There is no \(\ell^3\) loss in this covariance bound.
It is uniform in real fields, records and further pins and
can supply a new exact base to AGA/CLA. This does not by
itself prove microscopic entropy tensorization.

With \(E^\Phi_{xy}=\sum_{S\ni x,y}\|\Phi_S\|_\infty\) and
\(F=|W|+E^\Phi\), interpolation between the two actual retained
spin values gives the complete retained log-odds influence
\[
 C^{\rm ret}=F_{PP}+F_{P\Omega}P_{\Omega P},\qquad
 \|C^{\rm ret}\|_\alpha^{\rm rc}
       \le(b_\kappa+\epsilon)\,[1+4(s+1)].
 \tag{S19.7}
\]
This norm need not be below one. The exact retained law is
not declared unique or contracting.

For every \(0<\theta<1\), set \(r=R^\theta\) and choose
\(\eta=\min\{\theta/3,(1-\theta)/8\}>0\).
An admitted slowly growing base period with envelope
\(H_L,\alpha_L^{-1},L\le R^\eta\) allows
\(\ell=O(R^{\theta+\eta})=o(R)\) and
\(\epsilon\le cR^{-3\theta-4\eta}\).
This includes disjoint four-spin interactions whose total
oscillation diverges with volume. A halo of radius
\(O(H_Lr\log R)=o(R)\) gives conditional reconstruction
error \(O_p(R^{-2/3+\eta/2}+R^{-13/6})\), with the complete
fixed-source normalizers and the same changed retained
prior. No estimate shows that the actual generated
critical remainder satisfies S19.3--S19.4.

### B. Non-Gaussian latent actions admit full finite-sweep reconstruction

For an exact base disintegration \(\nu(d\tau)K^\tau\), use
\[
 V_\tau(X)=c_\tau+b_\tau\cdot X+\psi(LX),\quad
 \psi(u)=\log\rho_Ue^{y\cdot u},\quad D^2U\succeq D>0,
\]
with all-linear-tilt covariance of X at most S. Put
\[
 B=D^{-1/2}LSL^*D^{-1/2},\qquad
 q=\|B\|\le q_0<1,\qquad \delta=\operatorname{Tr}B.
 \tag{S19.8}
\]
Brascamp--Lieb gives \(D^2\psi\preceq D^{-1}\).
The fixed point in whitened latent coordinates gives one
reference \(Q_\tau=K^\tau_{b_\tau+L^*\bar y_\tau}\), with
\(m_\tau=Q_\tau X\) and
\(\bar y_\tau=\nabla\psi(Lm_\tau)\).
The complete tangent action is
\[
 T_\tau^{\rm act}
  =c_\tau+F_\tau(b_\tau+L^*\bar y_\tau)
       +\psi(Lm_\tau)-\bar y_\tau\cdot Lm_\tau .
 \tag{S19.9}
\]
All affine and microscopic diagonal constants are retained.

Let \(\bar\rho_\tau\) be the law of \(y-\bar y_\tau\)
under the latent tilt at \(Lm_\tau\), and let \(Y=X-m_\tau\).
The path scales the coupling:
\[
 R_s=\log\bar\rho_\tau e^{s z\cdot LY},\qquad
 H=\tfrac12Y^TL^*D^{-1}LY,\qquad
 0\le R_s\le s^2H,\qquad
 r(s)=\log Q_\tau e^{R_s}.
 \tag{S19.10}
\]
Its endpoint is the exact changed kernel and
\(\mathcal A_\tau=T_\tau^{\rm act}+r(1)\).
The center is fixed for all s. No fractional-power latent
representation is assumed.

The exact auxiliary sweep at s has AFI entropy contraction
factor \(s^2q\). Starting from \(Q_\tau\), k sweeps have
directed relative entropy at most
\[
 e_k=\frac{\delta q^k}{2(1-q_0)}
 \tag{S19.11}
\]
uniformly in s and \(\tau\). A convex-increment estimate
gives a uniform exponential moment of \(H/\delta\), even
when the trace grows. With \(W_s=\partial_sR_s\),
\(0\le W_s\le2sH\) and \(0\le\partial_sW_s\le2H\).
Consequently,
\[
 r(1)=\int_0^1\mu_sW_s\,ds,\qquad
 \frac d{ds}\mu_sW_s
   =\mu_s\partial_sW_s+\operatorname{Var}_{\mu_s}W_s
   \le C_{q_0}(\delta+\delta^2).
 \tag{S19.12}
\]
The first term is essential for a non-Gaussian coupling path.

Replacing each exact mean on an N-point integration grid
by its k-sweep mean gives
\[
 \begin{split}
 \|\widehat{\mathcal A}-\mathcal A\|_\infty
     &\le\alpha_{k,N}
       =C\delta(\sqrt{e_k}+e_k)+C(\delta+\delta^2)/N,\\
 |\log\widehat Z-\log Z|&\le\alpha_{k,N},\\
 D(\widehat\mu\Vert\mu^V)&\le\alpha_{k,N}^2/2+e_k,\\
 d_{\rm TV}(\widehat\mu,\mu^V)
       &\le\min\{1,\alpha_{k,N}/2+\sqrt{e_k/2}\}.
 \end{split}
 \tag{S19.13}
\]
The full surrogate uses the approximate complete action
to tilt the original retained prior, then the k-sweep
conditional law. No reverse full KL bound is inferred.
Trace need not be small. Exact expectations, conditional
draws and the original retained prior remain in the
construction.

Examples include bounded-degree block networks whose
latent coordinates have densities proportional to
\(\exp(-d y^2/2-\lambda y^4)\), \(d\ge d_*>0\),
\(\lambda\ge0\), together with the exact signed-pair
diagonal completion. These are specific physical
log-Laplace interactions, not arbitrary physical quartics.
Every polynomial block radius \(R^\theta\), \(0<\theta<1\),
admits any prescribed polynomial accuracy with finitely
many full sweeps and a polynomial grid. The costlier
choice \(k_R=\lceil R\rceil\), \(N_R=\lceil e^R\rceil\)
pays one fixed surrogate's compact real tilted laws,
complex moment generating functions and all fixed mixed
moments, using the deterministic physical-field envelope.
Stacking independent latent components must satisfy one
combined operator budget. Replacing an exact base by an
approximate one needs its own error argument.

### C. Convexifying the specified critical lift needs extensively many features

LCI keeps the exact normalizers of the bipartite Ising
law and its Gaussian-smoothed star representation.
With N retained and N hidden spins on a regular even
torus, the auxiliary space has dimension 6N and
\(L^*L=6I\). Its posterior negative log density is
\[
 W(y)=\sum_x U_x(y_x)-\sum_{i\in P}\log\cosh((L^*y)_i).
 \tag{S19.14}
\]
For isotropic star variances \(v_x>6\beta_c^2\),
the Hessian at zero is \(D-LL^*\), where D is the exact
prior Hessian minimum. The elementary bound
\(\beta_c\ge\operatorname{atanh}(1/6)>1/6\) implies
negative curvature on \({\rm range}(L)\); on
\(\ker L^*\) the Hessian is positive. Thus it has exactly
N negative and 5N positive directions.

For linear conditioning \(a=Ty\) of rank r, the exact
conditional density is the posterior restricted to
the affine fiber, with its coarea normalizer. If \(r<N\),
the zero fiber retains at least \(N-r\) negative
directions. Continuity gives nonconvex fibers for an
open, positive-probability set of nearby records.
This is not merely a statement at one null-probability
record. No dimension-uniform lower bound on that
probability is asserted.

Conditioning on all N effective fields \(L^*y\) is
sufficient: the spin factor is constant on each
fiber and the conditional prior is strongly convex.
The marginal law of these N fields still contains
the extensive critical action. The minimal linear
conditioning rank is therefore exactly N for this
isotropic representation.

For independent stars with arbitrary admissible diagonal
Gaussian smoothing, a compressed trace bound gives
\[
 {\rm index}_-(D-LL^*)\ge N/6,
 \qquad
 \#\{\hbox{negative directions of curvature at most }-1/2\}
       \ge\lfloor N/11\rfloor .
 \tag{S19.15}
\]
Rank-r conditioning removes at most r of these directions.
Free boxes retain the same extensive bounds up to a
boundary-order error. Non-diagonal smoothing does not
preserve the star factor without extra pair counterterms.
The result excludes subextensive linear convex repair
within the declared class; it says nothing against all
other auxiliary representations, nonlinear conditioning,
or dynamics outside the convex-posterior method.

### D. Actual endpoint-response density resolves sparse fixed-threshold clipping

Let \(D\) contain N distinct sampled sites,
\(B_D=N^{-1}\sum_{u\in D}\sigma_u\), and optionally
condition a fixed anchor on an aligned event I.
For the FK cluster \(C_y\) of the remote endpoint,
write \(m=|C_y\cap D|\) and
\(S=\sum_{u\in D\setminus C_y}\sigma_u\).
The exact response-biased bond law has density
\[
 \frac{m}{N\,\mu^I(B_D\sigma_y)}
 \tag{S19.16}
\]
relative to the actual aligned-anchor FK law. Under it,
the unstandardized response variable is
\((S+mU)/N\), with U independent uniform on \([-1,1]\).
Conditioning on the entire root vertex set leaves an
ordinary Ising complement. Conditional checkerboard
finite energy bounds its sampled atom probabilities
by \(C/\sqrt N\); convolving with the root interval gives
\[
 \left\|\frac{d\eta_D^I}{dt}\right\|_\infty
       \le C\sqrt N,\qquad
 \left\|\frac{d\rho_D^I}{ds}\right\|_\infty
       \le C\sqrt{Nw_D^I}.
 \tag{S19.17}
\]
These bounds hold before the endpoint limit and pass
to the limiting response measure. They apply to the
actual size-biased response, not just the ordinary
spin distribution.

The explicit sparse cubes
\[
 D_k=3k^3e_1+k^2\{1,\ldots,k\}^3,\qquad N=k^3
 \tag{S19.18}
\]
have variance \(w_k\asymp1/N\), fixed-anchor covariance
\(O(1/N)\), and support radius \(O(k^3)\), by the
inherited infrared bound. Their variance-induced
physical clipping shift is \(O(1/N)\), so S19.17
makes its response mass \(O(N^{-1/2})\).

For every prescribed \(K>1\), ERR supplies a fixed
positive finite anchor \(A_r\) with variance \(K^{-2}\).
Let \(\pi_r=\mu(A_r=1)=\mu(A_r=-1)>0\).
Choose \(a<1\) close enough to one that only the outer
anchor levels meet the clipping boundary, and put
\(b=1-a\), \(M_k=aA_r+bB_{D_k}\), \(v_k=\mu M_k^2\).
A new bounded-odd-anchor/even-Lipschitz endpoint estimate
controls the remaining kink, yielding
\[
 \ell\!\left(\sqrt{v_k}\,
             C_K(M_k/\sqrt{v_k})\right)
       \longrightarrow 1-b\pi_r .
 \tag{S19.19}
\]
The limiting response has outer boundary atoms of total
mass \(2b\pi_r\); S19.19 assigns exactly half that jump.
K and the anchor are fixed before k grows. The anchored
whole-field, complete-source and own-variance conclusions
use the GOP path \(k_R^9=o(T_R)\). Their atomic response
still violates SOC19's no-atom premise.

Separately, an unanchored uniform sampled kernel with
\(Nw_D\le C_1\) has uniformly bounded standardized
response density. It therefore pays SOC19 and gives,
for every fixed K>1, the sharp-clipping projection
\[
 \|\Phi_R^{\sqrt{w_D}C_K(B_D/\sqrt{w_D})}
       -\gamma_{R,K}\Phi_R^\sigma\|_{L^p(H_{-6})}
          \longrightarrow0,\qquad
 1-K^{-2}\le\gamma_{R,K}\le1,
 \tag{S19.20}
\]
on the larger support-radius range \(L_R=o(T_R)\).
For S19.18 this requires only \(k_R^3=o(T_R)\).
The exact coefficient need not converge; complete
sources, fixed mixed moments and own-variance projection
use the existing SOC comparison. This larger path is
not transferred to the anchored atomic mixture.

For a solid cube of side order n, the physical response
window has unscaled width \(H_n\le C_0n^2\).
Conditional on bonds, a root-uniform bound and a Sperner
bound for the other cluster signs give
\[
 {\mathbb P}(|S+mU|<H_n\mid\omega)
 \le\min\{1,H_n/m,C/\sqrt{1+K_{H_n}}\},
 \tag{S19.21}
\]
where \(K_{H_n}\) counts other clusters with sampled
mass above \(H_n\). It suffices to rule out, in the
endpoint response-biased law, simultaneous root mass
at most \(Ln^2\) and at most \(L^2\) other clusters
above the \(C_0n^2\) scale, then let L grow.
That growing-source cluster-volume estimate is open.
Ordinary finite-energy anti-concentration alone does
not resolve it.

## Eighteenth-batch baseline and historical scope

The following verdict and results retain their eighteenth-batch
publication scope. CSA/CLA/LCI/DRA extend the stated interfaces;
the old proof notes are unchanged.

**The complete original-Ising conformal-limit target, full real-mesh
convergence, fixed pure-power normalization and strict physical
transverse contraction O1 remain open.**

The eighteenth batch turns the exact auxiliary action interface
into conditional entropy contraction, a complete finite-sweep
action reconstruction, and a spatial comparison for geometrically
local signed pair networks. It also resolves the centered clipping
half jump at the response atoms constructed in the previous batch.

AFI transfers variance and entropy factorizations from the auxiliary
posterior and derives an actual conditional spectral-gap bound.
FSA pays the full retained correction by thermodynamic integration,
giving full-law approximation even when the quadratic trace grows.
QSL proves an entrywise covariance resolvent, pays actual pin
responses and constructs mesoscopic halo predictors. CRB controls
the nonsmooth anchor kink and identifies the precise remaining
central-response term at a fixed standardized clipping threshold.

Sparse-terminal AFI/FSA/QSL applications retain RT/HF's exploratory
all-field/further-pin covariance and locality premises. Their exact
checkerboard product-base specializations need no hidden-mass
premise. CRB uses the inherited original-Ising endpoint, local
source-FK and Wick comparisons; no RT/HF input is needed.
New derivations were read for integration, not independently
certified. The original critical retained law and its calibrated
response remain explicit and unresolved.

| Eighteenth-batch note | Main result | Essential scope |
| --- | --- | --- |
| [AFI1--AFI30](../work/auxiliary-functional-inequalities.md) | Conditional variance/entropy factorization, exact auxiliary sweep entropy contraction, actual single-site Poincare transfer and checkerboard entropy tensorization | Contraction toward the changed conditional equilibrium; retained entropy persists; no sparse-period entropy tensorization inferred from a gap |
| [FSA1--FSA32](../work/finite-sweep-action-reconstruction.md) | Complete quadratic retained action from finite sweeps and thermodynamic integration; full-law TV/one-way entropy with large trace; exact generated-star representation and its failed critical budget | Actual linear reference and full retained prior remain; finite expectation construction need not be efficient; no two-sided full entropy or critical calibration |
| [QSL1--QSL29](../work/quadratic-spatial-locality.md) | Entrywise covariance resolvent, complete pin response, hidden uniqueness, retained log-odds locality and mesoscopic halo field/source reconstruction | Weighted absolute budget and geometric block edges; no retained contraction or spatial decay from operator smallness alone |
| [CRB1--CRB30](../work/clipping-response-boundary-layer.md) | Convex-kink endpoint estimate, exact centered half jump, fixed-threshold central-response formula and paid-path complete-source projection | Two-anchor centered theorem with \(1/2<a<1\); fixed standardized half jump needs the stated shrinking central mass to vanish; field path \(n_R^3=o(T_R)\) |

## Eighteenth-batch results and their model boundaries

### A. Exact auxiliary sweeps contract conditional entropy

Use AGA's exact joint law
\(K_h(d\sigma)e^{y\cdot LX(\sigma)}\rho_U(dy)\), with
\(D^2U\succeq D>0\), all-linear-tilt covariance at most S,
and \(q=\|D^{-1/2}LSL^*D^{-1/2}\|<1\).
Let \(\bar K\) be its changed spin marginal,
\(\pi\) its auxiliary posterior and \(K_y\) its exact
linearly tilted conditional spin law. AFI proves, for arbitrary
spin F and nonnegative f,
\[
 \operatorname{Var}_{\bar K}F
       \le(1-q)^{-1}\pi\operatorname{Var}_{K_y}F,\qquad
 \operatorname{Ent}_{\bar K}f
       \le(1-q)^{-1}\pi\operatorname{Ent}_{K_y}f .
 \tag{S18.1}
\]
The entropy proof uses the continuous posterior's constant
strong-convexity matrix and its Gross logarithmic Sobolev
inequality. The all-field subgaussian spin bound controls
the entropy-weighted derivative of \(K_yf\). It does not
assume a discrete spin Gross inequality.

For the exact spin-to-auxiliary-to-spin Gibbs kernel G,
\[
 D(PG^k\Vert\bar K)\le q^kD(P\Vert\bar K).
 \tag{S18.2}
\]
The direction is toward one fixed changed equilibrium reference.
The spin return step draws the whole linearly tilted base
kernel. This is not a claim that one microscopic heat-bath
update contracts by q, or that the whole-kernel draw is cheap.
If the retained record is not changed, its entropy relative
to the desired retained law survives unchanged in the full
entropy chain rule.

RT's overlapping-cube coupling also supplies a finite,
volume-uniform base Poincare constant \(C_L\) at each fixed
period, uniformly in fields and pins. AFI derives it by a
finite eigenfunction argument and a bounded-interaction
comparison inside each cube. Variance concavity under
mixing then transfers it to the actual changed one-site
conditionals:
\[
 \operatorname{Var}_{\bar K}F
   \le \frac{C_L}{1-q}\sum_i\bar K\operatorname{Var}_iF,
 \qquad \operatorname{gap}(\bar H)\ge(1-q)/C_L .
 \tag{S18.3}
\]
This gives nonlinear bounded-difference variance estimates,
complete-score costs and a conditional Poisson inverse bound.
The inverse need not have a local interaction representation,
and the full critical dynamics is not given a spectral gap.

Base entropy tensorization is a separate premise. It transfers
with the same factor when paid. The exact checkerboard hidden
kernel is a product, so its tensorization constant is one.
This gives actual modified log-Sobolev decay and nonlinear
Gaussian concentration in that specialization. No corresponding
sparse-period tensorization theorem is inferred from RT's
Hamming contraction or the Poincare bound. Uniform discrete
Gross log-Sobolev constants are impossible already for a
Bernoulli spin with an arbitrarily rare sign.

### B. Finite sweeps pay the complete retained action at large trace

For the actual positive quadratic representation, let
\[
 V_\tau=c_\tau+b_\tau\cdot X+\tfrac12X^TAX,\quad
 q=\|A^{1/2}SA^{1/2}\|\le q_0<1,\quad
 \delta=\operatorname{Tr}(AS).
\]
The microscopic signed-pair diagonal constant remains in
\(c_\tau\). Choose the self-consistent linear kernel
\(Q_\tau=K^\tau_{b_\tau+Am_\tau}\), \(m_\tau=Q_\tau X\).
With \(R_\tau=(X-m_\tau)^TA(X-m_\tau)/2\),
\[
 \mathcal A_\tau=T_\tau+r_\tau(1),\quad
 r_\tau(t)=\log Q_\tau e^{tR_\tau},\quad
 \mu_{\tau,t}=e^{tR_\tau-r_\tau(t)}Q_\tau .
 \tag{S18.4}
\]
The center is fixed throughout t. Gaussian integration gives
\(r_\tau(s)\le s\delta/[2(1-sq)]\) whenever \(sq<1\).
A convex-increment argument, valid for small and large trace,
improves this to the uniform remainder moment
\[
 \sup_{\tau,\,0\le t\le1}
 \mu_{\tau,t}\exp\!\left\{\frac{1-q_0}{2\delta}R_\tau\right\}
   \le \exp\!\left\{\frac{1+q_0}{2(1-q_0)}\right\}.
 \tag{S18.5}
\]
The case \(\delta=0\) is exact and treated separately.
Thus the remainder variance is at most \(C\delta^2\), and
entropy d relative to \(\mu_{\tau,t}\) controls its mean
error by \(C\delta(\sqrt d+d)\).

Run k exact AFI sweeps at each \(t_i=i/N\), starting from Q,
and call the result \(\rho_{\tau,t_i,k}\). Define
\[
 \begin{split}
 e_k&=\delta q^k/[2(1-q_0)],\\
 \widehat{\mathcal A}_\tau
   &=T_\tau+N^{-1}\sum_{i=0}^{N-1}\rho_{\tau,t_i,k}R_\tau,\\
 \sup_\tau|\widehat{\mathcal A}_\tau-\mathcal A_\tau|
   &\le\alpha_{k,N}
       =C\delta(\sqrt{e_k}+e_k)+C\delta^2/N .
 \end{split}
 \tag{S18.6}
\]
The finite expectation formula does not use the nonlinear
normalizer as an input. The first error pays the approximate
conditional law; the last pays thermodynamic quadrature.
The retained prior is then changed by the full approximate
action, not just the tangent term:
\[
 \begin{split}
 \widehat\mu(d\sigma)
   &=\nu^{\widehat{\mathcal A}}(d\tau)
                                 \rho_{\tau,1,k}(d\sigma),\\
 |\log\widehat Z-\log Z_V|&\le\alpha_{k,N},\\
 D(\widehat\mu\Vert\mu^V)&\le\alpha_{k,N}^2/2+e_k,\\
 d_{\rm TV}(\widehat\mu,\mu^V)
   &\le\min\{1,\alpha_{k,N}/2+\sqrt{e_k/2}\}.
 \end{split}
 \tag{S18.7}
\]
Both directions of retained entropy are controlled, but only
the displayed direction of full entropy is proved. The
original retained law \(\nu\) and its normalizer remain.
No efficient evaluation or sampling theorem is asserted.

For every \(r=R^\theta\), \(0<\theta<1\), MPA's period
schedule gives \(q_R\le CR^{-\beta}\), \(\beta=2\theta/3\).
The trace is at most \(CR^{d_0-\beta}\), with
\(d_0=3(1-\theta)\) for a positive block representation and
\(d_0=3\) for a signed microscopic completion. Any prescribed
action/TV accuracy \(R^{-p}\) is paid by fixed k and
polynomial N satisfying
\[
 \beta(k+1)>d_0+2p,\qquad
 \beta(k+3)>3d_0+2p,\qquad N_R\ge R^{2d_0+p}.
 \tag{S18.8}
\]
Thus full-law approximation is possible without a small trace,
using a richer surrogate than STA's one tangent kernel.

Rerunning the construction at a real source preserves the
action bounds, but does not automatically give the exponential
tilts of one surrogate. For that latter task FSA pays the
source explicitly:
\(D(P^S\Vert Q^S)\le e^{\operatorname{osc}S}D(P\Vert Q)\).
The deliberately costly choice \(k_R=\lceil R\rceil\),
\(N_R=\lceil e^R\rceil\) gives exponentially small baseline
error. The deterministic physical bound
\(|X_R(f)|\le C_fR^{5/6}\) then pays all compact real tilted
laws and log normalizers, compact complex generating functions,
and every fixed mixed moment for one surrogate. This compares
the same changed sequence; it does not prove that sequence
has a critical limit.

The first checkerboard-generated star is also located more
precisely. A pure scalar continuous log-Laplace representation
of \(\cosh(\beta\sum_{i=1}^6\tau_i)\) is impossible: matching
the attained fields \(2\beta,4\beta\) and both signs forces
the scalar latent variable to be exactly a fair \(\pm1\) sign.
An exact smooth vector lift does exist. For
\(Y=\beta B\mathbf1+\sqrt vG\), \(v>6\beta^2\),
\[
 \begin{split}
 \mathbb Ee^{\tau\cdot Y}
     &=e^{3v}\cosh(\beta\sum_i\tau_i),\\
 D_v&=v^{-1}I-\beta^2v^{-2}\mathbf1\mathbf1^T\succ0,\\
 q_v&=\|L^*D_v^{-1}L\|
       =6v^2/(v-6\beta^2),\qquad
 \inf_vq_v=144\beta^2 .
 \end{split}
 \tag{S18.9}
\]
Here L stacks all six-neighbor stars over a product retained
reference. The last equality is exact on the regular even
torus; free boxes have the same bulk lower limit. Since
\(\beta_c\ge1/6\) by the elementary high-temperature
disagreement bound, the optimized critical budget is at
least four. The representation exists, but this specified
lift fails the contraction criterion. This is not a no-go
theorem for all conditioned critical decompositions.

### C. Signed local pair actions preserve an entrywise spatial majorant

Let G be the symmetric nonnegative, all-field/further-pin
covariance majorant of the original terminal kernel, and
let \(A=J+D\succeq0\) be a microscopic diagonal completion.
For the weighted row-and-column norm using
\(e^{\kappa|i-j|_1}\), assume
\[
 q_\kappa=\|G\|_\kappa^{\rm rc}\||A|\|_\kappa^{\rm rc}<1.
\]
The auxiliary diffusion with mobility A has drift
\(-y+AM(h+y)\). Its derivative flow is dominated entrywise
by \(e^{-t}\exp(t|A|G)\). A direct reversible covariance
integral then proves
\[
 |\operatorname{Cov}_{K_h^{\tau,J}}(\sigma_i,\sigma_j)|
       \le Q_{ij},\quad
 Q=(I-G|A|)^{-1}G,\quad
 \|Q\|_\kappa^{\rm rc}
       \le\|G\|_\kappa^{\rm rc}/(1-q_\kappa).
 \tag{S18.10}
\]
No Loewner-order estimate is promoted to an entrywise one.
For singular A, adding \(\epsilon I\) and its exactly
canceling Ising constant leaves the physical law unchanged;
the finite resolvent then passes to \(\epsilon=0\).

Let W be the complete physical off-diagonal pair matrix,
including original and new interactions. A pin flip changes
the hidden field by \(2W_{\cdot y}\), so
\(\mathcal R=Q|W_{\Omega,\mathrm{pin}}|\) controls its mean
response. Sequential exposure pays joint local total
variation after every further pin. Exponential boundary
tails give uniqueness of the hidden kernel, with the
retained distribution still undetermined. Retained half
log-odds have influence majorant
\[
 \mathcal C^{\rm ret}
   =|W_{PP}|+|W_{P\Omega}|Q|W_{\Omega P}|.
 \tag{S18.11}
\]
The direct retained terms and the hidden-mediated response
are both present. Its row norm need not be below one.
A general multispin base or a record-dependent pair matrix
needs separate non-affine action-variation control.

For signed bounded-row block networks with edges of
microscopic length \(O(r)\), the period envelope additionally
pays the inverse original decay exponent
\(\alpha_L^{-1}\le R^{2\theta/3}\). With
\(\kappa_R=1/r\), every \(0<\theta<1\) has
\(q_R=O(R^{-2\theta/3})\) and response tails
\(CH_Le^{-s/r}\). A halo of radius
\[
 h_R=\left\lceil(2+2\theta/3)r\log R\right\rceil=o(R)
 \tag{S18.12}
\]
approximates each exact conditional spin mean uniformly
to \(O(R^{-2})\). In the inherited physical Hilbert space,
the resulting field under the exact changed prior obeys
\[
 \|X_R-X_R^{\rm halo}\|_{L^p(\mu^{U_R};\mathcal E)}
     \le C_p\{R^{-(2-\theta)/3}+R^{-7/6}\},
                      \qquad p<\infty .
 \tag{S18.13}
\]
The second term is a deterministic halo error; the first
is conditional noise. The corresponding full real-source
laws and their normalizers are compared using the exact
conditional mean and that deterministic error. This does
not supply unconditional moment bounds for arbitrary
changed priors. Bounded degree without the stated edge
geometry does not imply the spatial estimates.

### D. The clipping half jump and the remaining diffuse central response

Keep the original critical Ising law. For a fixed positive
anchor \(A=\sum r_x\sigma_x\) and the receding cube average
\(B_n\), let \(w_n=\mu B_n^2\) and
\(c_n=\max_{x\in\operatorname{supp}r}\mu(\sigma_xB_n)\).
For even convex g with \(g(0)=0\), CRB proves
\[
 0\le\ell(A g(B_n))
 \le\operatorname{Lip}(g)
       \{\sqrt{w_n+2c_n}+\alpha_m+C_mn^{-\eta}\},
       \quad 0<\eta<1/3 .
 \tag{S18.14}
\]
Here \(\alpha_m\) is the original FK probability that the
fixed anchor reaches the boundary of a growing box, and
\(\alpha_m\to0\). The endpoint limit comes first, then
n at fixed m, then m. Connected anchor/endpoint clusters
are bounded by Wick. Distinct clusters are handled by a
positive convex color difference and the actual positive
source-FK connection law. A signed physical pair insertion
is never treated as a probability measure.

Take \(A=(\sigma_0+\sigma_d)/2\), \(v_r=(1+G(0,d))/2\),
\(1/2<a<1\), \(b=1-a\), \(M_n=aA+bB_n\), and
\(v_n=\mu M_n^2\). The kink bound and an exact branch
identity give the centered half jump
\[
 \ell(C_a(M_n))\longrightarrow
 \lambda_{\rm mid}=1-\frac{b v_r}{2}
             =1-\frac{(1-a)(1+G(0,d))}{4}.
 \tag{S18.15}
\]
The standardized threshold realizing this precise center
is \(K_n=a/\sqrt{v_n}\to K_*=v_r^{-1/2}\).
At exactly fixed \(K_*\), the positive variance shift
\(\delta_n=K_*\sqrt{v_n}-a\) remains.

Let \(I=A^2\), \(\mu^I=\mu(I\,\cdot)/v_r\),
\(w_n^I=\mu^I B_n^2\), and
\(\beta_n=\ell(IB_n)\to v_r\), with \(\beta_n\ge1/2\).
The positive ferromagnetic aligned-anchor law has a diffuse
response probability \(\rho_n^I\), and CRB identifies
\[
 \begin{split}
 z_n^*&=\delta_n/(b\sqrt{w_n^I})
                                 =O(n^{-1/6})\to0,\\
 \ell\!\left(\sqrt{v_n}
                  C_{K_*}(M_n/\sqrt{v_n})\right)
   &=\lambda_{\rm mid}
       +\tfrac b2\beta_n\rho_n^I((-z_n^*,z_n^*))+o(1).
 \end{split}
 \tag{S18.16}
\]
Thus every subsequential fixed-threshold coefficient lies
in \([\lambda_{\rm mid},1]\). Its half allocation is
equivalent to the displayed shrinking central mass vanishing.
Finite-n response densities and Gaussian moment bounds do
not establish that condition.

For the existing paid paths \(n_R^3=o(T_R)\), GOP already
projects these bounded Lipschitz clipped fields with their
exact evolving coefficients. CRB records the complete
real/complex source, mixed-moment and own-variance conclusions.
Both centered and fixed-\(K_*\) coefficients stay positive,
so own-variance recovery does not need a limit of the latter
coefficient. No extension from this path range to all
\(n_R=o(T_R)\) is asserted, and SOC19's anchored no-atom
obstruction remains true.

## Seventeenth-batch baseline and historical scope

The preceding publication is
[14498d1](https://github.com/TheorySwampland/ising-model-cache/commit/14498d1dd732da587d4f1fb170b9e32a9ef8da6e).
The following retains its original scopes and derivations.
AFI/FSA add conditional contraction and complete-action
approximation; QSL adds spatial control under a stronger
budget; CRB resolves a centered boundary layer. None changes
TBS's remaining calibrated slow-response gate or identifies
the original conformal scaling limit.

**The complete original-Ising conformal-limit target, full real-mesh
convergence, fixed pure-power normalization and strict physical
transverse contraction O1 remain open.**

The seventeenth batch adds two exact conditional action classes
without a small total curvature trace, extends the paid thermal
quotient to growing block resampling over growing time, and
constructs actual endpoint response atoms in the original model.

AGA preserves all-field covariance for positive auxiliary-integral
actions under a dimension-independent operator budget. MPA uses
the exact Ising diagonal identity to admit signed microscopic
pairs, actual thermal perturbations and signed block quadratic
networks. TBS removes a growing block-dynamical sector of complete
normalized response. ERR proves that SOC19's fixed-threshold
regularity cannot hold uniformly over all positive kernels, even
at the original Ising endpoint.

AGA/MPA retain RT/HF's exploratory terminal covariance premise.
TBS adopts unit 7's BRB/MRL conditional-source and odd-projection
inputs. ERR retains the already established SBR/PR/LD endpoint
and even-packet comparisons and needs no RT/HF input. New
derivations were read for integration, not independently certified.
No theorem here supplies critical calibration, a bound on the
remaining slow response, or an autonomous spatial action map.

| Seventeenth-batch note | Main result | Essential scope |
| --- | --- | --- |
| [AGA1--AGA27](../work/auxiliary-gaussian-actions.md) | Sharp all-field covariance transfer for positive quadratic and uniformly convex latent-integral actions; full auxiliary/retained action and exact-mean source transport | Operator budget below one; no small trace; auxiliary integral cannot generally be replaced by one tangent kernel |
| [MPA1--MPA27](../work/microscopic-pair-action-closure.md) | Signed pair and thermal actions through exact microscopic diagonal completion; signed block quadratics at every positive polynomial radius | Original Ising spins; exact retained law; no exponential spatial mixing or critical-state identification from covariance alone |
| [TBS1--TBS31](../work/thermal-block-semigroup.md) | Complete growing-block/time corrector, variable-weight locality and normalized-response quotient | Translation-covariant bulk score and compatible finite boundaries; actual critical law; remaining block-dynamical response unpaid |
| [ERR1--ERR26](../work/endpoint-response-regularity.md) | Actual anchored/diffuse endpoint-measure limit; atoms at every prescribed threshold above one; failure of common density/no-atom bounds | Original critical Ising; a counterexample to uniform response regularity, not to fixed-clipping projection or the full target |

## Seventeenth-batch results and their model boundaries

### A. A covariance operator budget replaces the small trace for exact auxiliary actions

Let every real linear tilt of an actual terminal observation X
have covariance at most S. For a finite-dimensional latent
variable with probability density \(\rho_U\propto e^{-U}\), assume
\(D^2U\succeq D>0\), and set
\[
 V(X)=\log\int e^{\langle y,LX\rangle}\rho_U(dy),\qquad
 q=\|D^{-1/2}LSL^*D^{-1/2}\|<1 .
 \tag{S17.1}
\]
Under the exact augmented law, the conditional spin law at y
is the original kernel with added linear field \(L^*y\).
The auxiliary posterior Hessian is
\(D^2U-LCL^*\), where C is that actual conditional covariance.
Applying the inverse-Hessian Brascamp--Lieb variance inequality,
then total covariance, gives
\[
 \operatorname{Cov}_{K^{V+p}}X
 \preceq S_L=S+SL^*(D-LSL^*)^{-1}LS
 \preceq S/(1-q)
 \quad\text{for every further real source }p.
 \tag{S17.2}
\]
The matrix step is justified even for singular S and C by
\[
 \langle u,[C+CL^*(D-LCL^*)^{-1}LC]u\rangle
 =\sup_y\{\langle u+L^*y,C(u+L^*y)\rangle-\langle y,Dy\rangle\}.
\]
Increasing C increases this expression pointwise. The proof
keeps the variable covariance inside the auxiliary Hessian
before combining the two conditional variance terms.

At each record the complete action remains
\(\mathcal A_\tau(p)=\log\int e^{F_\tau(p+L^*y)}\rho_U(dy)\).
Both the posterior mixture and the retained marginal
\(\nu^{\mathcal A}\) are exact. The quadratic case has
\(L=A^{1/2}\), \(D=I\), \(V=\langle X,AX\rangle/2\).
Its self-consistent mode decomposition has a remainder
\[
 0\le\mathcal A-T
       \le-\tfrac12\log\det(I-A^{1/2}SA^{1/2}).
 \tag{S17.3}
\]
This remainder may be extensive. AGA's independent-spin-pair
example has \(q_n\to0\) but TV from the single tangent kernel
tending to one whenever \(n\kappa_n^2\to\infty\). The positive
operator theorem therefore complements STA's small-trace
approximation without removing its stronger hypothesis.

The admitted nonquadratic class includes sums of log-Laplace
functions of latent variables with density proportional to
\(\exp(-d_0y^2/2-\lambda y^4)\), \(d_0>0,\lambda\ge0\).
Bounded-norm vertex/edge maps can generate increasingly many
nonlinear block interactions. This is a specific positive
latent representation, not a theorem for every bounded-Hessian
physical potential. Stacked representations add within one
operator budget.

For the exact changed conditional mean \(n_\tau=K^{\tau,V}X\),
physical sources retain their exact normalizers:
\[
 0\le\log\mu^V e^{\langle f,X\rangle}
          -\log\nu^{\mathcal A}e^{\langle f,n_\tau\rangle}
       \le\tfrac12\langle f,S_Lf\rangle .
 \tag{S17.4}
\]
The same-base full source experiments have symmetric entropy
at most \(\langle f,S_Lf\rangle\) and TV at most its square
root divided by \(\sqrt2\), capped at one. Conditional Hilbert
noise moments have the corresponding trace bound. These
statements do not require a uniform unconditional moment
envelope for the changing prior. They do not supply one.

### B. Exact Ising diagonals admit signed microscopic and block pair actions

At a fixed retained record, a finite microscopic pair action
has the exact form
\(\sigma_B^{\mathsf T}J\sigma_B/2+b_\tau\cdot\sigma_B+c_\tau\).
For a diagonal D with \(A=J+D\succeq0\),
\[
 \tfrac12\sigma_B^{\mathsf T}J\sigma_B
       =\tfrac12\sigma_B^{\mathsf T}A\sigma_B
                                      -\tfrac12\operatorname{Tr}D,
 \qquad q=H_L\|A\|<1 .
 \tag{S17.5}
\]
The identity uses \(\sigma_x^2=1\); the constant and the
complete Gaussian auxiliary integral are retained. Conditional
covariance is at most \(H_L(I-H_LA)^{-1}\), embedded in the
full hidden coordinate space, and hence at most \(H_L/(1-q)\).
No spin count or curvature trace enters.

The choice \(D=\|J\|I\) gives \(q\le2H_L\|J\|\).
MPA also defines the finite semidefinite budget
\(d_*(J)=\min\{t:0\preceq J+D\preceq tI,\ D\text{ diagonal}\}\).
For a zero-diagonal bipartite pair matrix it proves
\(d_*(J)=2\|J\|\), using the bipartition involution.
Thus a finite-region actual thermal action
\(\epsilon\sum_{x\sim y}\sigma_x\sigma_y\) is admitted under
\[
                       12H_L|\epsilon|<1 .
 \tag{S17.6}
\]
Retained-hidden edges are exact record-dependent linear fields;
retained-only edges are exact retained potentials. The result
permits both signs of the pair perturbation. It controls
conditional covariance and does not prove spatial decay or
hidden uniqueness for arbitrary new infinite-range actions.

For disjoint r-cubes use \(Z=T\sigma\), with each block sum
normalized by its actual original critical variance \(W_r\).
Then \(\|T\|^2=r^3/W_r\), \(W_r\asymp r^3\chi(r)\).
For every signed symmetric block matrix B with \(\|B\|\le k\),
the exact microscopic matrix \(T^*BT\) satisfies
\[
 q\le2kH_Lr^3/W_r\le CkH_Lr^{-4/3}.
 \tag{S17.7}
\]
The diagonal shift is made in microscopic spin coordinates,
not in Z, since \(Z_b^2\) is not constant. Arbitrary dense
bounded-norm B and bounded-degree signed quadratic networks
are included. AGA covers positive quadratic and the stated
nonquadratic latent networks directly.

For every \(0<\theta<1\), take \(r=\lfloor R^\theta\rfloor\).
An increasing envelope of the finite constants \(L_j,H_{L_j}\)
selects a full-real-scale schedule with
\[
 \begin{split}
 L(R)&\to\infty,\quad L(R)/r(R)\to0,\quad H_{L(R)}\le R^{2\theta/3},\\
 q_R&\le CkR^{-2\theta/3},\quad m\asymp R^{3(1-\theta)}\to\infty,\\
 D_X^{\rm changed}&\le C R^{-4/3+2\theta/3}.
 \end{split}
 \tag{S17.8}
\]
The physical field is reconstructed from its exact changed
conditional mean with \(L^p\)/BL error
\(O(R^{-2/3+\theta/3})\); complete real-source log-normalizer
and symmetric-entropy errors are \(O(R^{-4/3+2\theta/3})\).
No prescribed polynomial rate for the retained period is claimed.

Microscopic pair and block actions combine within the same
operator budget. Additional arbitrary smooth nonlinear block
potentials can then use STA under their separate small active
trace, with \(H_L/(1-q)\) as the base constant. This puts the
actual thermal pair direction inside a conditional covariance
neighborhood, but does not tune a critical state or bound
its retained energy response. The exact changed record law
still contains the long-wavelength problem.

### C. Growing block resampling and growing time share a paid response budget

TBS adopts unit 7 BRB's exact conditional-source transfer and
MRL's quantitative odd projection. It uses the actual complete
critical sign law on finite free graphs, and a translation-covariant
bulk even score with compatible finite boundary corrections.
With \(B_{x,G}=B_L(x)\cap G\), \(n_L=|B_L|\),
\[
 \mathcal H_{L,G}=\frac1{n_L}\sum_{x\in G}(I-E_{B_{x,G}}),\qquad
 K_{t,L,G}=\int_0^t e^{-s\mathcal H_{L,G}}Q_G\,ds .
 \tag{S17.9}
\]
Every conditional expectation is for the complete same law.
Interior site coverage has rate one; missing exterior centers
at the finite graph boundary are not inserted. The exact
identity is \(\mathcal H_{L,G}K_{t,L,G}=Q_G-e^{-t\mathcal H_{L,G}}Q_G\).
It uses no conditional Poisson inverse.

Coupled whole-block updates have a propagation row norm
\(C_J(L+1)^3\) at weight \(\lambda_L\asymp(L+1)^{-1}\).
A support-assigned cylinder decomposition pays the complete
interaction of the time corrector:
\[
 \|\Theta_{t,L}\|_{\kappa_L}
       \le CMt(L+1)^{10}e^{C_J(L+1)^3t},
 \qquad \kappa_L\asymp(L+1)^{-1}.
 \tag{S17.10}
\]
Assigning to each block only interaction terms that meet it
expresses the generator image exactly as a sum
\((I-E_B)a_B\) in BRB's form. The associated odd conditional
drift has an explicit tail cost
\(C\|\Theta\|(L+1)^9 e^{-cD/(L+1)}\).
This pays the variable exponent instead of hiding it in a
fixed-exponent constant. Bulk translation covariance gives
one common scalar drift, which cancels in the complete
own-variance-normalized shape response. Arbitrary
inhomogeneous score families are outside that cancellation.

Keeping the quadratic conditional source contact and the
variance derivative gives the full response bound
\[
 \begin{split}
 &\left|\lim_G[\mathscr C_G(Q_G;z)
       -\mathscr C_G(e^{-t\mathcal H_{L,G}}Q_G;z)]\right|\\
 &\ \le CMt(L+1)^{19}e^{C_J(L+1)^3t}
 \left\{e^{-cD/(L+1)}+R^{-1/4}
             +e^{C(D+1)^3}(\log\log R)^{-1/16}\right\}.
 \end{split}
 \tag{S17.11}
\]
The difference has a thermodynamic limit even if its two
extensive responses do not separately have one. Take
\(D=\lfloor\eta T_R^{1/3}\rfloor\) with small fixed eta.
Every joint schedule \(L_R,t_R\to\infty\) with
\((L_R+1)^4t_R=o(T_R^{1/3})\) is then paid.
The concrete \(L_R=\lfloor T_R^{1/18}\rfloor\),
\(t_R=T_R^{1/18}\) gives \(O(Me^{-cT_R^{5/18}})\).
Complex generating functions and fixed source derivatives
are covered on compact sets; real log responses retain
their exact normalizer.

The actual complete hardening score, including its critical
tangent and the energy-corrected star/boundary representative,
can be replaced in its ordered path response by its block
semigroup evolution. The ambient limit remains after parameter
integration. The remaining block-dynamical cross spectral
response is still unpaid. Finite-volume ergodicity, the
conditional source identity and auxiliary log-concavity from
AGA do not estimate that slow spectral mass.

### D. Actual response atoms rule out a uniform fixed-threshold regularity shortcut

ERR stays in the original critical Ising prior. Fix a finite
positive anchor kernel r with \(A=M_r\), variance \(v_r>0\).
Let \(q_n\) be the uniform probability on a cube of diameter
order n at distance order n from the anchor, \(B_n=M_{q_n}\).
The infrared bound gives \(\mu B_n^2=O(n^{-1})\), while
the endpoint functional satisfies \(\ell(B_n)=1\) for every n.
For \(p_n=ar+(1-a)q_n\), \(0<a<1\), ERR proves
\[
 \boxed{\quad
 \nu_{p_n}\Longrightarrow
        a\nu_r+(1-a)\operatorname{Law}_\mu(A/\sqrt{v_r}).
 \quad}
 \tag{S17.12}
\]
The proof expands each fixed odd polynomial around \(aA\).
PR26/LD7's remote even-packet comparison pays the term with
one diffuse insertion. Wick pairings pay every higher term
by \(O(\mu B_n^2+\max_{x\in\operatorname{supp}r}\mu(\sigma_xB_n))\).
Each fixed even response moment converges at \(O(n^{-\eta})\),
\(\eta<1/3\). Common compact support then identifies the
full weak limit. The remote endpoint limit is taken first
at each fixed n; this is not a two-growing-block theorem.

For \(r=(\delta_0+\delta_d)/2\), let \(c=G(0,d)\) and
\(K_*=\sqrt{2/(1+c)}\). Then
\[
 \nu_{p_n}\Longrightarrow
 a\,\operatorname{Unif}[-K_*,K_*]+(1-a)
 \left\{\tfrac{1+c}{4}(\delta_{-K_*}+\delta_{K_*})
                   +\tfrac{1-c}{2}\delta_0\right\}.
 \tag{S17.13}
\]
Every finite-n response measure has a density, but this
limit has positive boundary atoms. More generally any
prescribed \(K>1\) admits a fixed finite positive r with
\(v_r=K^{-2}\) and all-plus/all-minus probability
\(\pi_r>0\). Mix it with the same diffuse component.
Choosing \(n(R)=\lfloor\sqrt{T_R}\rfloor\) gives an admitted
\(L_R=o(T_R)\) kernel path satisfying
\[
 \lim_{\epsilon\downarrow0}\limsup_{R\to\infty}
 \nu_{p_R}\{s:||s|-K|\le2\epsilon\}
                          =2(1-a)\pi_r>0 .
 \tag{S17.14}
\]
Thus no common absolute-continuity modulus or \(L^p\)
density bound with \(p>1\) can hold over the full positive
kernel class. Ordinary zero-bias densities are instead
bounded by \(1/2\); they average responses to spins inside
the block and cannot replace the remote endpoint measure.
Nearby threshold sequences approaching the same K can
retain a positive coefficient gap.

SOC's smooth, averaged-threshold and selected-threshold
results remain unchanged. Its conditional fixed-threshold
statement remains valid, but the hypothesis fails on these
paths. Fixed clipping itself is not disproved. The useful
next question is response regularity for a declared diffuse
kernel class, or a direct treatment of the kink boundary
layer. SBR29's polynomial-radius packet gate remains separate.

## Sixteenth-batch baseline and historical scope

The following retains the preceding publication's scope and
derivations. AGA/MPA add operator-budget covariance classes
while preserving full auxiliary actions; they do not erase
STA/MIA's trace requirement for a tangent-surrogate TV bound.
TBS adds growing block dynamics to the response quotient.
ERR makes SOC19's all-kernel obstruction concrete without
changing SOC's conditional fixed-threshold conclusion.

**The complete original-Ising conformal-limit target, full real-mesh
convergence, fixed pure-power normalization and strict physical
transverse contraction O1 remain open.**

The sixteenth batch advances four parts of the observable/action
interface. STA replaces an unshifted terminal mean by a
self-consistent linear reference, removing the bounded-gradient
restriction from conditional covariance closure. MIA applies this
to a growing number of mesoscopic nonlinear interactions. SOC
completes standardized block projection beyond analytic functions.
TQ removes a growing temporal sector of the complete normalized
thermal response and identifies the remaining filtered response.

The terminal results adopt RT/HF's all-record/all-field
fixed-period hidden-kernel premise, including its exploratory
dependencies. TQ adopts unit 7's new MRL response theorem.
Every new derivation was read for integration; none is an
independent certification or a literature-priority claim.
No theorem here identifies the generated microscopic critical
action with the new block class or proves the remaining slow
response small.

| Sixteenth-batch note | Main result | Essential scope |
| --- | --- | --- |
| [STA1--STA28](../work/self-consistent-terminal-actions.md) | Unique self-consistent reference; complete variational action; gradient-independent all-field covariance; tangent-surrogate TV/entropy and feature/source bounds | Small active conditional curvature trace; actual original-Ising kernels; no unconditional changed-law moment envelope assumed |
| [MIA1--MIA28](../work/mesoscopic-interaction-actions.md) | Increasingly many variance-normalized block/network interactions; polynomial block-radius schedule; complete action and physical source/field transport | \(9/13<\theta<1\); a specified mesoscopic action class; full retained law; critical microscopic action still outside the theorem |
| [SOC1--SOC27](../work/standardized-observable-completion.md) | All odd \(C^1\) globally Lipschitz standardized observations; response-weighted completion; sharp clipping with averaged or selected thresholds | \(L_R=o(\log\log\log R)\); own actual prior and variance; a fixed sharp threshold needs the explicit response regularity condition |
| [TQ1--TQ30](../work/thermal-response-quotient.md) | Complete interaction norm for growing-time correctors; actual normalized thermal-response quotient and hardening-path reduction | \(t_R=o((\log\log\log R)^{1/3})\); frozen actual heatbath; ordered ambient limit; filtered slow response remains unpaid |

## Sixteenth-batch results and their model boundaries

### A. Self-consistency removes the gradient-size restriction

Let \(F_\tau(p)=\log K^\tau e^{\langle p,X\rangle}\), where the
actual terminal kernel has
\(0\preceq D^2F_\tau(p)\preceq S\) for all real p.
For \(K=\operatorname{Lip}(DV)\), \(s=\|S\|\), and \(q=Ks<1\),
the map \(\nabla F_\tau\circ DV\) is a contraction. Its unique
fixed point m and reference \(Q_\tau\) satisfy
\[
 m=\nabla F_\tau(DV(m)),\qquad p_*=DV(m),\qquad
 Q_\tau=e^{\langle p_*,X\rangle-F_\tau(p_*)}K^\tau .
 \tag{S16.1}
\]
Under Q the noise \(Y=X-m\) is centered. The exact complete
action is
\[
 \begin{split}
 \log K^\tau e^{V(X)}&=T_\tau+r_\tau,\\
 T_\tau&=F_\tau(p_*)+V(m)-\langle p_*,m\rangle
        =\max_z\{V(z)-F_\tau^*(z)\},\\
 -\delta/2&\le r_\tau\le\delta/[2(1-q)],\qquad
 \delta=K\operatorname{Tr}S .
 \end{split}
 \tag{S16.2}
\]
The variational maximizer is unique, even though V need not
be convex or concave and the base measure may be discrete.
The exact residual potential obeys
\(|V(X)-V(m)-\langle p_*,X-m\rangle|\le K\|Y\|^2/2\).
NMT's Gaussian quadratic integral pays its density in L2.

When \(\delta\le1/64\), the actual changed kernel has
covariance at most \((1+C\delta)S\), uniformly in records
and additional real linear fields. The same all-field
Hessian gives its centered Gaussian bound. The actual
full law \(\mu^V\) and the concrete tangent surrogate
\(\widetilde\mu^V=\nu^{T_\tau}Q_\tau\) have
\[
 \|\mu^V-\widetilde\mu^V\|_{\rm TV}\le C\delta,\qquad
 D_{\rm sym}(\mu^V,\widetilde\mu^V)\le C\delta^2,\qquad
 |\log Z_V-\log Z_T|\le C\delta .
 \tag{S16.3}
\]
Record-only common tilts preserve these estimates. The
gradient can be large because its linear field and its
partition function have been retained exactly.

For \(V(X)=W(TX)+\langle\ell,X\rangle\), only
\(\delta_B=\operatorname{Lip}(DW)\operatorname{Tr}(TST^*)\)
is charged; put \(q_B=\operatorname{Lip}(DW)\|TST^*\|<1\).
Covariance in the full X space still obeys
\((1+C\delta_B)S\). For a full physical source f put
\(t_f=\langle f,Sf\rangle\) and let \(n_\tau\) be the
self-consistent full reference mean. Keeping the exact
retained marginal \(\nu^A\) gives
\[
 \left|\log\mu^V e^{\langle f,X\rangle}
      -\log\nu^A e^{\langle f,n_\tau\rangle}\right|
 \le C\delta_B\sqrt{t_f}+\frac{t_f}{2(1-q_B)} .
 \tag{S16.4}
\]
Replacing \(\nu^A\) by \(\nu^T\) adds \(O(\delta_B)\).
Complete full-configuration source comparison costs
\(O(\sqrt{t_f})\) in TV and \(O(t_f)\) in symmetric entropy
under the same base \(\mu^V\), for \(t_f\le1\).
The further tangent-surrogate
replacement adds \(O(\delta_B)\) in TV; there is no entropy
triangle claim.

An arbitrary nonlinear response direction W still has the
explicit weighted gradient term
\(C\delta\sqrt{\langle DW(m),S DW(m)\rangle}\), in addition
to its curvature-trace term. Likewise, global moment or
uniform complex-source envelopes under a growing changed
prior do not follow from this conditional theorem.
Exact terminal composition uses the final budget.

### B. The action class permits a diverging number of block interactions

MIA uses \(m\asymp(R/r)^3\) disjoint r-cubes in an R-scale
region of the original Ising model. Each block coordinate
is \(Z_b=W_r^{-1/2}\sum_{x\in B_b}\sigma_x\), where
\(W_r\asymp r^3\chi(r)\) is its actual critical variance.
The earlier susceptibility lower bound \(\chi(r)\ge cr^{4/3}\)
and the inherited hidden-kernel constant give
\[
 S_B\preceq H_L(r^3/W_r)I,\qquad
 \delta=k\operatorname{tr}S_B
       \le CkH_Lm/\chi(r)
       \le CkH_LR^3r^{-13/3}.
 \tag{S16.5}
\]
Here k bounds the Hessian of the full block potential.
Independent block laws are never substituted.

For \(V=\ell\cdot Z+\sum_bv_b(Z_b)+
\sum_{bc\in\mathcal G}w_{bc}(Z_b,Z_c)\), bounded degree
and bounded one- and two-block Hessians give a common k.
Signed quadratic interactions are included, although their
gradient is unbounded as a function on the feature space.
The action itself can have a diverging number of terms.

Fix \(r=\lfloor R^\theta\rfloor\), \(9/13<\theta<1\), and
\(\gamma=13\theta/3-3\). The fixed-period constants permit
one full-real-scale schedule with
\[
 L(R)\to\infty,\quad L(R)/r(R)\to0,\quad
 H_{L(R)}\le R^{\gamma/2},\quad
 \delta\le CkR^{-\gamma/2}.
 \tag{S16.6}
\]
It follows by taking \(L_j=2^j\), a finite increasing
envelope of \(L_j,H_{L_j}\), and selecting its last value
below \(R^{\gamma/2}\). No polynomial upper bound on
\(H_L\) is claimed. Full microscopic TV is
\(O(R^{-\gamma/2})\), and symmetric entropy is
\(O(R^{-\gamma})\). These are error schedules, not
critical exponents.

Including the physical Hilbert field as a second linear
coordinate retains the off-diagonal Gram blocks. Its
conditional trace is \(D_X\le CH_LR^{-4/3}\); curvature
is still charged only to the active block trace.
Complete physical-source log-normalizers satisfy S16.4.
Conditional physical noise moments are \(O(D_X^{p/2})\),
and the corresponding full-field bounded-Lipschitz
comparison costs \(C(\sqrt{D_X}+\delta)\).
This does not imply tightness or global moment bounds
for arbitrary changed actions.

This supplies an increasingly extensive mesoscopic class,
but it is still specified by block sums. Adjacent and
separated interior minus-spin pairs have the same block
sum and different nearest-neighbor energy. The microscopic
thermal energy cannot therefore be represented solely
by these coordinates. Adding all microscopic spins
makes the elementary active trace volume-sized.
The exact record dependence and retained prior also
prevent an automatic autonomous spatial action map.

### C. Standardized projection extends beyond analytic observations

SOC first approximates a bounded even uniformly continuous
derivative by convolution with a positive sinc-fourth-power
kernel. Its entire extension has a common absolute Taylor
coefficient bound. SBR's fixed-degree sparse insertion
estimate applies without a Fourier-measure premise.
The real derivative bound separately pays complete sources;
the polynomial approximants are never exponentiated.

The additional completion step is a conditional FK-color
martingale comparison. If odd Lipschitz functions obey
\(|\psi'-\widetilde\psi'|\le b\), with b nonnegative and even,
and \(H(s)=\int_0^s b(t)\,dt\), then
\[
 \mu_g\left|\sum_x w_x
     (O_{p,\psi,x}-O_{p,\widetilde\psi,x})\right|^2
 \le
 \mu_g\left|\sum_x|w_x|O_{p,H,x}\right|^2 .
 \tag{S16.7}
\]
The dominating Doob amplitudes are nonnegative. This
retains arbitrary signed weights, overlapping blocks,
radial averaging and the same whole-field space.
The scalar cost is the actual response integral
\(\int b\,d\nu_{g,p}\), not the ordinary block expectation.
A smooth derivative cutoff outside \([-A,A]\) costs
at most \(DA^{-2}\) by SBR's response second moment.

Consequently every odd \(C^1\) globally Lipschitz \(\psi\)
satisfies
\[
 L_R=o(T_R)\ \Longrightarrow\
 \|\Phi_R^\psi-a_{g,p,\psi}\Phi_R^z\|_
            {L^q(\mathscr H_{-6})}\to0,\qquad
 T_R=\log\log\log(e^{e^e}+R),\quad q<\infty .
 \tag{S16.8}
\]
Uniformity holds over the normalized family
\(g\in[0,\infty]\), all positive kernels in \(B_{L_R}\),
and globally derivative-bounded classes equicontinuous
on each compact interval. No global derivative modulus
is required. Complete real sources, compact complex
generating functions and fixed derivatives follow from
the actual uniform Lipschitz-source envelope.
The exact coefficient remains in the comparison.

For clipping \(C_K(s)=\max(-K,\min(s,K))\) at a prescribed
\(K>1\), a sufficient additional condition is
\[
 \lim_{\epsilon\downarrow0}\limsup_{R\to\infty}
 \nu_{g_R,p_R}\{s:||s|-K|\le2\epsilon\}=0 .
 \tag{S16.9}
\]
Without it, threshold averaging pays the discontinuity:
for every fixed \(I=[K_0,K_1]\subset(1,\infty)\),
\[
 \sup_{g,p}
 \left[\frac1{|I|}\int_I
  \mu_g\|\Phi_R^{C_K}-a_{g,p,C_K}\Phi_R^z\|_{-6}^q\,dK
       \right]^{1/q}\to0,\qquad L_R=o(T_R).
 \tag{S16.10}
\]
The supremum is outside the integral. The external threshold
is retained in the complete experiment, with an exact
normalizer conditional on that threshold. TV/log-normalizer
error is controlled by its product-space L2 residual;
symmetric entropy by the squared L4 residual.
The positive coefficient and a finite-R covariance lower
bound also pay the observation's own variance normalization.

Each specified changing model/kernel path admits deterministic
good thresholds. A diagonal choice can make \(K_R\to K_*>1\).
It need not work at exactly \(K_*\), or simultaneously for
every possible model/kernel path. Fixed threshold projection
on GOP's smaller radius remains available. Sharp majority
and polynomial-radius standardized blocks are not added.

### D. A growing temporal sector is removed from complete thermal response

TQ adopts unit 7's new MRL24--MRL28 at the starting snapshot.
That theorem removes local even heatbath-generator images
from the complete own-variance-normalized shape response.
TQ constructs such an image from every interaction Q in
a common exponential interaction ball, at a growing time.
For the frozen actual heatbath \(P_t=e^{-tH}\),
\[
 K_t=\int_0^tP_sQ\,ds,\qquad HK_t=Q-P_tQ,\qquad
 \|\Theta_t\|_\kappa\le C M t e^{a_\gamma t}.
 \tag{S16.11}
\]
The norm is paid by a coupled-clock propagation estimate
and a telescoping cylinder decomposition. The support
factor and the number of centers give a summable
\((n+1)^9e^{-(\gamma-2\kappa)n}\) series.
There is no Dobrushin contraction or critical spectral-gap
assumption, and every free-boundary term is retained.

Let \(\mathscr C_G(F;z)\) be the exact finite shape response,
including the variance derivative
\(-\operatorname{Cov}(S_0^2,F)E[Ze^Z]/(2W_G)\). Then
\[
 \left|\lim_{G\uparrow\mathbb Z^3}
   [\mathscr C_G(Q_G;z)-\mathscr C_G(P_{t,G}Q_G;z)]\right|
 \le C M t e^{a_\gamma t}
                [e^{-cT_R^{1/3}}+R^{-1}] .
 \tag{S16.12}
\]
The difference has a thermodynamic limit even if the two
responses do not separately have one. Every
\(t_R\to\infty\) with \(t_R=o(T_R^{1/3})\) is admitted;
\(t_R=T_R^{1/6}\) works for each fixed source compact and
derivative order. Real log responses retain the exact
normalizer. Complex statements concern entire generating
functions, without a logarithm across zeros.

The actual complete hardening score has the required
common norm almost everywhere along the Lipschitz
critical path. Its ordered response integral is now
equivalent, up to the explicit vanishing error, to
the integral of \(P_{t_R}^{(\tau)}\mathcal A_\tau\).
The ambient limit stays after parameter integration.
MRL's exact energy-corrected four-star/six-star/boundary
residual can be filtered in the same way. No critical
right derivative or algebraic thermal cancellation
is supplied.

The remaining finite-graph expression is a cross spectral
Laplace transform \(\int e^{-t\lambda}\,d\nu_{Q,B}(\lambda)\).
The measure may be signed or complex and its total
variation can grow with volume. Finite-volume ergodicity
therefore does not make the ordered response small.
The next thermal gate is a direct bound on that filtered
response, or on its near-zero cross spectral mass after
actual thermal calibration.

## Fifteenth-batch baseline and historical scope

The following records the preceding publication's scope.
STA supersedes NMT's bounded-gradient restriction for the
new self-consistent construction, MIA admits increasingly
many block interactions, SOC completes SBR's standardized
observation class, and TQ adds a temporal response quotient.
The earlier results and their original proofs are retained.


**The complete original-Ising conformal-limit target, full real-mesh
convergence, fixed pure-power normalization and strict physical
transverse contraction O1 remain open.**

The fifteenth batch advances three specific interfaces. NMT proves
that globally controlled nonlinear potentials of the original
normalized Ising field preserve the all-record terminal covariance
class, even under additional real linear fields. Its complete
nonlinear action and density-score response have a paid terminal
error. SBR identifies a positive endpoint response measure for
positive block averages and proves nondegenerate standardized-erf
projection on growing blocks. GOP adopts unit 7's better current
recovery and extends it to growing physical odd observations,
with sharper quasilocal weights and explicit rates.

These results connect the preceding quantitative local projection
to genuinely standardized nonlinear observations and to specified
actual changes of prior. Their scope remains narrower than the
evolving extensive critical action. No cross-prior macroscopic
universality or same-model scale-Cauchy theorem is inferred.

All new proofs were read for integration, with inherited premises
kept explicit. They are author derivations, not independent
certification or a literature-priority claim.

| Fifteenth-batch note | Main result | Essential scope |
| --- | --- | --- |
| [GOP1--GOP24](../work/global-growing-odd-projection.md) | Physical endpoint windows of radius \(cT^{1/3}\); full normalized hardness range; GKS correlation bridge and quantitative weighted completion | \(T=\log\log\log\) separation; same actual prior; stronger site-array rates require a common weighted influence envelope |
| [SBR1--SBR29](../work/standardized-block-response.md) | Positive response probability; nonzero standardized-erf/clipped coefficients; sparse insertion paths; erf field/source projection for radius \(o(T)\) | Fixed bounded standardized strength; exact coefficient or own variance; polynomial-radius packet comparison remains open |
| [NMT1--NMT27](../work/nonlinear-macroscopic-tilts.md) | Actual changed-kernel covariance closure; complete nonlinear action, physical-source and density-response transport | Original critical Ising; controlled macro potentials; terminal trace budget; not arbitrary extensive thermal interactions |

## Fifteenth-batch results and their model boundaries

### A. Positive current recovery enlarges physical observation windows

The input is session 7's new [CIP](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/compactified-current-projection.md)
and [QCM](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/quantitative-complete-marks.md),
pinned at the starting main. CIP35--CIP37 supplies normalized
linear-volume count moments, the common reflected-current
lower bound and complete splitting experiment. The normalized
spin is \(z=\alpha(g)\phi\), \(\alpha(g)=\min(g^{1/4},1)\).
The parameter compactification includes the interacting
pure-quartic model at zero and original Ising at infinity.
Its critical coupling stays in a positive bounded corridor.
This is a change of units, not a Gaussian weak endpoint.

For a vacuum count noise \(R\), positivity gives
\(r(t)\ge R(0)\ge e^{-Ad}\) on the positive real cube.
Divide there before applying GWR's total-degree coefficient
bound. With every fixed count exponential moment available,
QCM's mechanism gives the arbitrary strict exponent version
\[
 \|P-Q\|_{\rm TV}
 \le e^{C_\theta(d+1)}
              \|P*R-Q*R\|_{\rm TV}^{\theta},
 \qquad 0<\theta<1 .
 \tag{S15.1}
\]
This improvement is credited to QCM; it replaces GWR's
shrinking complex-polydisc step. Keeping the endpoint mixtures
convolved until the one final recovery gives
\[
 \|\mathsf P_g^{0y}|_{F,J+y}
           -I_g|_F\otimes I_g|_J\|_{\rm TV}
 \le e^{C_a(d+1)}(\log\log N)^{-a},
 \quad |y|\ge N,\quad a<1/2 .
 \tag{S15.2}
\]
The windows lie inside the stated splitting hole. All constants
are common on the normalized compact family.

GOP6 pays exact physical Walsh/T-join insertions, including
linear radial envelopes, at cost \(M e^{C_qD_L}\),
\(D_L=O(L^3)\). Thus the physical endpoint ratios inherit
S15.2 with \(d\) replaced by \(D_L\). A common relative-coordinate
spin-flip envelope, with bounded total mass, supplies uniform
Gaussian field/source bounds. The resulting whole-field error is
\[
 C_{p,b,M}\left[
 R^{-c_{p,b}}+e^{C_{p,b,M}D_{L_R}}(\log\log R)^{-b}\right],
 \qquad b<\frac{1}{2\max(p,2)} .
 \tag{S15.3}
\]
It permits \(L_R\le c_{p,b,M}T_R^{1/3}\),
\(T_R=\log\log\log R\). Complete finite source experiments
retain their exact normalizers and full-configuration TV and
symmetric-entropy comparisons. Finite complex sources use entire
generating functions, without logarithms across zeros.

The larger source-free bounded-defect window from GWR also
extends to these normalized units. Its radius remains
\(o((\log R)^{1/3})\), and its hypothesis still bounds the
whole defect potential. It does not pay an extensive even action.

### B. A correlation bridge and a sharper weighted completion

The lead's additional localization step uses the published
multiplicity version of GKS2, checked directly in GPPS
Proposition 3.18. Apply it to \(z_0z_u\) and \(z_uz_y\).
The repeated \(u\) label is retained:
\[
 \widehat G_g(u)\widehat G_g(y-u)
       \le\widehat\mu_g(z_0z_u^2z_y)
       \le S_*\widehat G_g(y).
 \tag{S15.4}
\]
The second inequality is the actual positive two-source radial
moment bound, common by CIP7. Consequently
\(\widehat G_g(y-u)/\widehat G_g(y)
 \le S_*/\widehat G_g(u)\le C(1+|u|)^2\).
In particular the intrinsic endpoint weight is
\(\sum_u\delta_u(O)/\widehat G_g(u)\);
finite \(\Omega_2(O)\) is a sufficient parameter-independent
condition. Arbitrary unweighted summable influence still does
not imply a pointwise endpoint ratio.

For bounded uniformly quasilocal functions, the spatial split
at a radius \(K\) gives a useful interpolation:
\[
 \Omega_q(F)
 \le C_{s,q}\|F\|_\infty^{(s-q)/(s+3)}
                 \Omega_s(F)^{(q+3)/(s+3)},\qquad 0\le q<s .
 \tag{S15.5}
\]
For the odd cylinder truncation \(O_L\),
\(\|O-O_L\|_\infty\le M L^{-s}\) and
\(\Omega_s(O-O_L)\le2M\).
Thus the \(\Omega_q\) tail costs
\(C M L^{-s(s-q)/(s+3)}\).
This avoids the previous full-volume tail loss when the
weighted influence mass is available.

With \(L\asymp T^{1/3}\), every fixed field moment and
complete-source TV/log-normalizer error are
\(O(T_R^{-s^2/[3(s+3)]})\), \(s>0\), for translated observables
or arrays sharing one weighted \(\ell^1\) influence envelope.
Symmetric entropy is bounded by the square of this modulus.
For unrelated sitewise choices from the entire
\(\Omega_s\le M\) ball, the distinct common-envelope argument
still requires \(s>3\) and gives \(T_R^{-(s-3)/3}\).
An individual row bound is not silently used as a common
convolution bound.

For endpoint ratios there is no site-array convolution.
The uniform one- and two-endpoint errors over the full
\(\Omega_s\)-ball are
\[
             C_{s,M}T_N^{-s(s-2)/[3(s+3)]},\qquad s>2 .
 \tag{S15.6}
\]
These are sufficient thresholds, not necessity claims.
Exponential oscillation tails give
\(\exp[-cT^{1/3}]\) endpoint, field and complete-source
moduli for the corresponding physical-observable class.

### C. Standardized nonlinear blocks retain a positive magnetic coefficient

Let \(p\) be a finite nonnegative probability kernel,
\(M=\sum_up(u)z_u\), \(v=\mu_g(M^2)\), and
\(C_y=\mu_g(Mz_y)\).
Conditional on FK radii and all colors except the cluster
of \(y\), the response
\(w_y(t)=\mu_g(\mathbf1_{\{M>t\}}z_y)\) is a positively
weighted interval density. Hence
\[
 \rho_y(s)\,ds=\frac{\sqrt v\,w_y(\sqrt v\,s)}{C_y}\,ds
 \tag{S15.7}
\]
is a symmetric probability. Physical repeated-label Wick
domination gives
\(\int s^{2k}\rho_y(s)ds\le(2k-1)!!\) and its
Gaussian exponential envelope. Fixed-window endpoint
projection and the next moment bound identify a canonical
limit \(\nu_{g,p}\) in total variation, with all fixed moments.

For every odd Lipschitz \(\psi\),
\[
 \ell_g\!\left(\sqrt v\,\psi(M/\sqrt v)\right)
       =\int\psi'(s)\nu_{g,p}(ds).
 \tag{S15.8}
\]
This is an endpoint response distribution, not the ordinary
standardized block law. For one Ising spin it is exactly
uniform on \([-1,1]\).
For \(\psi_a(s)=\int_0^s e^{-a^2u^2}\,du\), Jensen gives
\(e^{-a^2}\le\ell_g(\sqrt v\,\psi_a(M/\sqrt v))\le1\)
at every block size. The coefficient as a function of \(a^2\)
is completely monotone. Clipping at \(K>1\) standard
deviations gives a coefficient at least \(1-K^{-2}\).

Symmetric box variance satisfies \(v_L\le C/L\).
The clipped observation therefore has sup norm tending
to zero while retaining its positive coefficient.
The norm of the endpoint functional on the sup-norm unit
ball of odd observations in \(B_L\) is at least
\((1-K^{-2})/(K\sqrt{v_L})\ge c_K\sqrt L\).
This is an explicit ordinary-cylinder counterpart to
TPI's canonical conditional-predictor obstruction.

For \(U_{j,p}=M^{2j+1}/v^j\), expand into packets of
fixed total multiplicity. Their positive weights sum to one.
Each packet needs only a tree of \(O_j(L)\) edges and
incident stars. Count moments and fixed-degree radial
moments pay the exact insertion at \(e^{C_{j,q}L}\).
GOP's recovery therefore gives packet endpoint errors
\[
                  C_{j,k}e^{C_{j,k}(1+L)-cT_N}.
 \tag{S15.9}
\]
The physical Gaussian majorant supplies all fixed field
moments uniformly after division by \(v^j\).
Fourier truncation of the erf derivative followed by a
fixed-degree sine Taylor approximation now proves
\[
 L_R=o(T_R)\ \Longrightarrow\
 \left\|\Phi_{R,g}^{\,\sqrt{v_p}\psi_a(M_p/\sqrt{v_p})}
       -\ell_g\!\left(\sqrt{v_p}\psi_a(M_p/\sqrt{v_p})\right)
           \Phi_{R,g}^{z}\right\|_{L^p(\mathscr H_{-6})}
             \longrightarrow0 .
 \tag{S15.10}
\]
This is uniform in the full normalized hardness parameter,
positive kernels in \(B_{L_R}\), and \(a\) in a fixed bounded
interval, through all real \(R\). SBR25 retains the explicit
frequency/degree approximation budget. The polynomial
approximants are never exponentiated; the real Lipschitz
bound pays the actual complete sources.

Full sourced-configuration TV/log-normalizers and symmetric
entropy converge. The coefficient's positive lower bound
also permits the observation's own variance normalization,
with no convergence premise on the coefficient itself.
Clipping uses GOP's smaller \(cT_R^{1/3}\) radius.
Polynomial-radius standardized observations remain open:
SBR29 isolates a sufficient fixed-degree packet factorization
and susceptibility-ratio condition. No such relative packet
estimate is supplied by the present \(e^{C_jL}\) budget.

### D. A nonlinear change-of-prior class preserves terminal covariance

NMT works directly in the original critical Ising prior.
Use \(\mathcal E=\{f:\langle x\rangle^4f\in H^2\}^*\),
the actual normalized field \(X_a\), and the actual
conditional kernel given \(P=L\mathbb Z^3\).
The adopted RT/HF all-field bound gives, uniformly over
records and arbitrary additional real linear fields,
\[
 K_h^\tau e^{\langle u,X_a-M_h\rangle}
       \le e^{\langle u,Su\rangle/2},\qquad
 S=H_Lc_a^2\sum_{x\notin P}\delta_{ax}\otimes\delta_{ax},
 \quad D=\operatorname{Tr}S\le C H_Lc_a^2a^{-3}.
 \tag{S15.11}
\]
The finite-period hidden kernels retain their inherited
exploratory assumptions. No new growth bound on \(H_L\)
is claimed.

A finite-dimensional Gaussian integration followed by
the trace-class limit pays the full quadratic exponential
of this conditional noise. For any globally \(G\)-Lipschitz
macro potential \(V\), the actual tilted hidden kernel has
\[
 \operatorname{Cov}_{K_h^{\tau,V}}(X_a)
       \preceq \kappa(G\sqrt D)S,\qquad
 \kappa(\rho)=1+C\rho e^{C\rho^2+\rho}.
 \tag{S15.12}
\]
Its centered conditional Gaussian envelope follows by
integrating this all-field Hessian, and its mean changes
by \(O(GD)\) when \(G\sqrt D\le1\). This is a covariance
bound for the changed kernel itself, beyond the
unperturbed L2 projection identity.

For bounded-gradient \(C^{1,1}\) potentials, Taylor's
centered linear cancellation gives the exact retained
action
\(A_V(\tau)=\log K^\tau e^{V(X_a)}
           =V(M(\tau))+O(D)\)
uniformly over records. Complete normalized real sources
and nonlinear density-score responses transport at error
\(O(D)\). Mixed source moments have the same order.
Full configuration TV/symmetric entropy are
\(O(\sqrt D)/O(D)\); the corresponding retained-law
costs are \(O(D)/O(D^2)\).
The normalizers and interpolation densities are kept exact.

Small-curvature potentials with unbounded gradient, such
as a sufficiently small quadratic form of the macro field,
retain averaged action and experiment estimates using the
original Gaussian Hilbert envelope. They do not inherit
the uniform all-additional-field claim automatically.
NMT24--NMT25 separates those two scopes.

Exact conditional composition uses the final terminal
trace budget, without multiplying by the number of levels.
The existing fixed-period constants allow one full-real-mesh
schedule with \(L(a)\to\infty\), \(aL(a)\to0\), and
\(D=O(a^{5/4})\) at pressure normalization or
\(O(a^{13/12})\) at actual reference variance. These are
admitted error schedules, not critical exponents or a
polynomial growth theorem for the retained period.

The action remainder may depend on the entire retained
record. The result is closure up to a paid remainder for
a specified class of macro potentials. An arbitrary
extensive thermal or generated local interaction has no
uniform macro Lipschitz bound from this proof. Constructing
a class containing that strong critical action remains
the essential spatial-RG problem.

## Fourteenth-batch baseline and historical scope

The following records the preceding publication's scope.
GOP supersedes its generic endpoint radius and quantitative
localization weights; SBR adds a standardized-strength regime,
and NMT adds a controlled nonlinear change-of-prior class.
The older weak-block algebraic theorem, physical defect
window and raw terminal influence obstruction remain valid.


**The prescribed original-Ising non-Gaussian conformal limit,
full real-mesh convergence, fixed pure-power normalization, and
strict physical transverse contraction O1 remain open.**

The fourteenth batch makes the actual local-current and odd-field
rates uniform through Ising hardening, admits explicit growing
current/physical windows, and proves an algebraic replacement
theorem for specified smooth functions of mesoscopic averages.
It also resolves one proposed closure route negatively: the raw
canonical terminal conditional predictor escapes every fixed
positive weighted absolute-influence class even after the retained
coordinates are rescaled. The same map retains exact covariance
contraction and complete source comparison with its terminal
noise budget.

The new algebraic estimate applies directly to the original
critical Ising law, as well as uniformly to actual quartic
laws with \(g\ge g_0>0\). A symmetric block average followed
by the specified sine or erf observation has full-field and
complete source-TV error \(O(R^{-2/3})\) when its radius is
of order \(R^{2/3}\); symmetric relative entropy is
\(O(R^{-4/3})\). This uses the actual variance and no critical
power assumption. It is a weak-nonlinearity theorem, with an
explicit small block-variance parameter.

For general bounded odd observations the available radius is
smaller and explicit: \(c(\log\log\log R)^{1/6}\), with a
common influence budget for whole-field and complete source
statements. Source-free local physical response admits radius
\(o((\log R)^{1/3})\), including full-field stability under
bounded potentials on those growing regions.

The terminal obstruction has coefficient one and vanishing
all-record supremum. It therefore also produces finite odd
cylinders with suprema tending to zero but magnetic coefficients
tending to one. Actual coarse normalization does not erase the
influence growth. A covariance-adapted observable interface
survives; closure of its evolving critical action and comparison
of different scales remain the principal missing steps.

All new conclusions are author derivations with explicit
inherited assumptions. New proofs were read for integration,
not independently certified; unchanged proofs were adopted.
No numerical or literature-priority claim is made.

| Fourteenth-batch note | New result | Essential scope |
| --- | --- | --- |
| [UQR: uniform quartic rates](../work/uniform-quartic-rates.md) | Common reflected-current/bubble constants; parameter-uniform endpoint, odd-field and complete-source rates | Actual \(g\in[g_0,\infty]\); fixed support; same-model physical/own-sign comparison |
| [GWR: growing windows](../work/growing-window-current-projection.md) | Count cost linear in volume; one final deconvolution; growing physical insertions and bounded-defect field stability | Endpoint radius \(c(\log\log\log N)^{1/6}\); source-free radius \(o((\log N)^{1/3})\); complete defect sup norm bounded |
| [MBO: mesoscopic observations](../work/mesoscopic-odd-observations.md) | Positive-average Wick majorant and Gaussian rotation; polynomial-radius nonlinear field/source comparison | Specified analytic functions with controlled absolute Taylor derivative; weak block nonlinearity |
| [TPI: terminal predictor influence](../work/terminal-predictor-influence.md) | Exact failure of weighted absolute-influence closure; full/retained entropy costs; conditional covariance growth | Original Ising prior; RT/HF fixed-period hidden kernel retained; no failure of physical source replacement inferred |

## Fourteenth-batch results and their model boundaries

### A. Common quantitative rates through the hard endpoint

[UQR1--UQR13](../work/uniform-quartic-rates.md) closes CQ's
deliberately retained quantitative gap. On each
\([g_0,\infty]\), critical couplings lie in a positive bounded
corridor, prior first moments are bounded away from zero,
and source-weighted quadratic exponential moments are uniform.
Summing conditional parity-Poisson bounds directly gives
\[
 E_{\mathsf P_g^A}\exp\!\left(t\sum_{e\in F}n_e\right)
       \le e^{B_k(t)|F|},\qquad |A|\le2k,
 \qquad
 \mathsf P_g^0(n_F=0)\ge e^{-C|F|}.
 \tag{S14.1}
\]
The logarithmic moment cost is linear in the number of
tested edges. This count improvement was found independently
in UQR and GWR and is credited in both.

The parameter accounting in the published
Duminil-Copin--Panis reflected-current proof retains both beta
factors. The folded origin-exclusion probability is uniformly
\(O(n^{-1})\); sharpness gives an expectation at least
\(c/\beta\); the GS switching lemma bounds it by beta times
the reflected two-point product sum. Its spectral reduction gives
\[
 q_g(n)\ge
 \frac{c_{g_0}}{\chi_g(4n)+nH_g(4n)},\qquad
 H_g(R)=\sum_{k\le R}(k+2)q_g(k),
 \tag{S14.2}
\]
with a common initial scale. The GS approximation is taken
at each fixed model and subcritical beta before the critical
limit; the common constants survive those limits. This is
parameter accounting in a credited published mechanism,
not a new bubble-divergence theorem.

QC's reciprocal-cost shells now have a common budget
\(W_{g,N}\ge c\log\log N\), hence complete-law splitting
\(\chi^2\le C/\log\log N\). QE/AO/OSC then retain their
strict exponent ranges uniformly in g:
endpoint TV and odd ratios have every exponent below \(1/2\);
\(L^p(\mathscr H_{-6})\) odd-field errors have every
\(b<1/[2\max\{p,2\}]\); complete source TV/log-normalizer
errors have \(b<1/4\), and symmetric entropy has \(a<1/2\).
Fixed-support deterministic arrays and the respective local
defect/source tilts are included.

Unit 6 FA32's already-proved coefficient
\(A_I=(6\beta_c^I-3/2)/8\) satisfies
\(|c_g-1-A_I/g|\le Cg^{-2}\). UQR25 makes its spatial
comparison quantitative:
\[
 \|\Phi_{R,g}^{\phi}-(1+A_I/g)\Phi_{R,g}^{s}\|_{L^p(\mathscr H_{-6})}
       \le C_{p,b}\big[(\log\log R)^{-b}+g^{-2}\big].
 \tag{S14.3}
\]
The amplitude expansion is credited to unit 6; the common
spatial rate is new here. Same-g amplitude kernels are used
throughout. There is no amplitude TV continuity from densities
to the hard endpoint, or macroscopic comparison of different priors.

### B. Increasing-dimensional recovery and larger source-free regions

[GWR1--GWR5](../work/growing-window-current-projection.md)
uses total-degree Chebyshev truncation to turn a real-cube
PGF error delta into \(e^{C_\theta d}\delta^\theta\).
For additive deconvolution, the vacuum zero-free radius
really is \(O(e^{-Cd})\). If the convolved TV error is epsilon,
then, provided \(U=\log(1/\epsilon)\ge C_*d^2\),
\[
 \|P-Q\|_{\rm TV}\le C e^{-cU/d}.
 \tag{S14.4}
\]
Both endpoint marginals remain convolved until the final
recovery. With \(T_N=\log\log\log N\), one or two endpoint
records therefore satisfy
\[
 d\le c\sqrt{T_N}
 \quad\Longrightarrow\quad
 d_{\rm TV}\le C e^{-cT_N/d}.
 \tag{S14.5}
\]
Incident stars and the exact common radial/FK kernels pay
the full local record at the same g.

For a box of radius L, a spanning-tree T-join for every
Walsh subset uses each edge at most once and has degree at
most six. The complete physical insertion mark has every
fixed moment at most \(e^{C_qD_L}\), \(D_L=O(L^3)\).
This cost can be absorbed in S14.5 when \(D_L^2\le cT_N\).
Thus all bounded measurable odd observations on
\(B_{cT_N^{1/6}}\) have the stated endpoint ratio control.
For whole fields and complete sources, GWR12 additionally
requires one common relative-coordinate influence array
with bounded total mass. It may vary with g and R; arbitrary
unrelated rowwise influence bounds are not substituted for it.
The resulting errors are \(C_pe^{-c_pT_R/D_{L_R}}\).

Source-free physical response does not require inversion.
For a fixed-count remote even source list A and every
bounded physical test F on \(B_L\), GWR16 gives
\[
 \left|\frac{\mu_g(F\phi_A)}{H_{A,g}}-\mu_g(F)\right|
       \le e^{C_{k,\eta}D_L}N^{-\eta},
       \qquad 0<\eta<1/3.
 \tag{S14.6}
\]
The exact positive source normalizer is retained. A single
local physical anchor handles the odd external packet
channel without adding a growing packet of physical spins.

Consequently \(D_{L_R}=o(\log R)\) gives uniform local/field
decoupling and complete physical-source comparison. Every
bounded potential \(B_R\) supported on that growing box,
with \(\|B_R\|_\infty\le M\), preserves the full physical
field law in each fixed \(W_p(\mathscr H_{-7})\), also
under compact physical magnetic tilts. This includes the
original Ising model directly. The whole potential is
bounded; an extensive sum of bounded local terms is excluded.

### C. A positive-average mechanism admits polynomial block radius

[MBO1--MBO10](../work/mesoscopic-odd-observations.md) derives
a different support-uniform estimate. Let
\(M_x=\sum_zp(z)\phi_{x+z}\), with p a finite nonnegative
probability, Q its actual covariance, and \(v=Q(0,0)\).
For an odd Taylor remainder
\(r(t)=\sum_{k\ge1}a_{2k+1}t^{2k+1}\), set
\(r_{\rm abs}(t)=\sum_{k\ge1}|a_{2k+1}|t^{2k+1}\).
The physical repeated-label Wick bound gives a Gaussian
moment majorant with covariance Q. Rotating that auxiliary
Gaussian vector with an independent copy gives, for even q,
\[
 \left\|\sum_xw_xr(M_x)\right\|_q
 \le C\sqrt q\,\|r_{\rm abs}'(\sqrt v\,N(0,1))\|_q
          \left(\sum_{x,y}|w_xw_y|Q(x,y)\right)^{1/2}.
 \tag{S14.7}
\]
Overlaps and collisions remain present. This is a comparison
of moments, not a Gaussian functional inequality for the
physical law. Absolute Taylor derivative integrability
pays the passage from polynomials to the stated entire functions.

The two concrete nonlinearities are
\[
 \psi_\lambda^{\sin}(t)=\frac{\sin(\lambda t)}{\lambda},
 \qquad
 \psi_\lambda^{\rm erf}(t)=\int_0^t e^{-\lambda^2u^2}\,du.
 \tag{S14.8}
\]
They have real derivative bounded by one. For their
remainders after subtracting t, the absolute derivatives
are respectively \(\cosh(\lambda t)-1\) and
\(e^{\lambda^2t^2}-1\). Every fixed Gaussian moment is
\(O(\lambda^2v)\) in the stated small-parameter regime.

For a symmetric box average, \(v_L\le C/L\). Positive
convolution does not increase the covariance source norm,
and the centered kernel transports a smooth source by
\(O((L/R)^2)\). Hermite summation gives, at every fixed p,
\[
 \|{\cal Y}_{R,L}^{\psi_\lambda}-\Phi_R^\phi\|
                _{L^p(\mathscr H_{-6})}
       \le C_p\big[\lambda^2v_L+(L/R)^2\big].
 \tag{S14.9}
\]
The finite-block endpoint coefficient differs from one by
the same small block-variance budget. The observation's
own actual reference variance can replace the common
physical variance with the same error.

The real Lipschitz bound separately supplies OSC's Gaussian
source domination; the absolute Taylor majorant is never
exponentiated. For compact finite source families the full
configuration TV and log-normalizer errors have order
epsilon, and symmetric relative entropy has order epsilon
squared, where epsilon is the bracket in S14.9.
Every fixed moment of the residual has the same epsilon
order, so this squared entropy estimate has no exponent loss.
Fixed local defects and either actual magnetic tilt retain
the whole-field bound by Hölder.

For bounded lambda and \(L\asymp R^{2/3}\),
epsilon is \(O(R^{-2/3})\), uniformly on
\([g_0,\infty]\). No critical exponent is used.
At \(\lambda^2v_L\asymp1\) the argument leaves an order-one
cost. Sharp majority and nonlinearities at standardized
block strength are not covered.

### D. The canonical terminal observable fails absolute-influence closure

[TPI1--TPI21](../work/terminal-predictor-influence.md) works
inside the original critical nearest-neighbor Ising prior.
Retain \(T_L=L\mathbb Z^3\). The fixed-period RT/HF input
gives the actual all-record hidden kernel and its
exponentially quasilocal conditional predictors.
It retains that input's stated exploratory scope.

Let \(B_L\) be the conditional average of all spins in one
fine cell, including its retained corner spin. If
\(\mathfrak m(r)\) is critical plus-boundary magnetization,
the pin-free finite-box comparison gives
\[
 \|B_L\|_\infty
 \le C[(r+1)/L]^3+\mathfrak m(r)=:\epsilon_L
                       \longrightarrow0
 \tag{S14.10}
\]
by choosing \(r=\lfloor\sqrt L\rfloor\).
The published vanishing of critical magnetization is the
only input about its decay; no rate is presumed.
Against a remote retained spin the tower property is exact,
so the fixed-L endpoint coefficient of \(B_L\) equals one.

Since \(|\ell_I(F)|\le\frac12\sum_z\delta_z(F)\),
its coarse-coordinate influences obey
\[
 \sum_{|z|>r}\delta_z(B_L)
       \ge2-2\epsilon_L(2r+1)^3,\qquad
 \Omega_s^{\rm c}(B_L)\ge c_s\epsilon_L^{-s/3},
                              \quad s>0 .
 \tag{S14.11}
\]
No factor L is hidden in the coarse-coordinate weight.
Every positive weighted norm diverges. Truncating at each
fixed L gives finite odd cylinders whose suprema vanish
but whose magnetic coefficients tend to one.

The actual cell-source normalization is
\(A_{a,L}=L^3b_a/b_{aL}\).
It is at least one under GP's pressure convention, by
pressure convexity; a covariance triangle gives the same
conclusion for cube-variance normalization. Fixed comparable
smooth reference profiles give a positive lower constant.
Thus normalization cannot remove the influence escape.
This rules out a particular proposed automatic closure,
not every field-equivalent observable representation.

Conditional expectation still contracts the actual covariance
quadratic form and every convex function of a source vector.
The tower/composition input is credited to GP.
With \(v=H_L\|h_{\rm hid}\|_2^2\), the exact full-source
and retained-source calculations give
\[
 {\cal J}(\mu_X,\mu_{E[X\mid T_L]})\le v,\qquad
 {\cal J}(\nu_L^{\log K_Le^X},\nu_L^{E[X\mid T_L]})
                                      \le v^2/16.
 \tag{S14.12}
\]
The conditional remainder has range at most v/2.
The difference between these costs retains the hidden
linear noise and both complete normalizers.
The period dependence is necessary: TPI31--TPI32 gives
\[
 H_L\ge c\left[
       \min\{L,\mathfrak m(\lfloor L/8\rfloor)^{-6/5}\}
                \right]^{4/3}\longrightarrow\infty .
 \tag{S14.13}
\]
No upper growth rate for this terminal covariance budget
is proved. The covariance-adapted interface survives the
influence obstruction, while the critical-action closure
and same-model scale-Cauchy estimate remain open.

## Thirteenth-batch baseline and historical scope

The following records the thirteenth-batch scope. Its lack
of parameter-uniform quantitative rates is superseded by UQR;
GWR and MBO supply their explicit growing-support regimes.
TPI identifies a concrete failure of automatic weighted
influence closure under the actual terminal transformation.

The thirteenth batch pays quantitative projection for every fixed
local odd physical observable with a subquartic envelope. A separate
Gaussian source estimate pays complete source experiments for
bounded or coordinate-Lipschitz odd observables, and uniform
projection for weighted bounded-quasilocal families even when the
observable varies arbitrarily with the lattice site and scale.
Actual quartic parameter uniformity is now qualitative but includes
the hard Ising endpoint. These are within-model assertions; the
strong evolving critical action and comparisons between its
successive spatial scales remain uncontrolled.

The two-endpoint current product has the same family of
inverse-double-logarithmic TV rates as the one-endpoint IIC.
General local odd whole-field errors have rate
\((\log\log R)^{-b}\), every
\(0<b<1/[2\max\{p,2\}]\), in \(L^p(\mathscr H_{-6})\).
Complete source TV and log-normalizer errors for the controlled
influence class have every exponent below \(1/4\); symmetric
relative entropy has every exponent below \(1/2\).
These rates are at fixed g and fixed support. Parameter-uniform
conclusions and the quasilocal completions are qualitative.

The actual critical curve, local current laws and local IIC laws
are continuous on positive-g intervals. For every \(g_0>0\),
the physical/own-sign projection is uniform on \([g_0,\infty]\).
At infinity the microscopic current is the original Ising current
and the scalar tends to one. An arbitrary path \(g_R\to\infty\)
therefore gives coefficient-one physical/own-sign matching without
a speed condition. This does not compare its changing own-sign
macroscopic law with the original Ising field at the same scale.

Two counterexamples fix the domain boundaries. A local odd
subquartic-exponential observable can have infinite real Laplace
transforms. A bounded uniformly quasilocal sum of sparse signs can
have a finite field coefficient and divergent pointwise endpoint
ratios. The stronger source and endpoint statements retain their
additional influence or spatial-tail hypotheses.

All new results are author derivations with explicit inherited
inputs. They are not independently reviewed or formally verified;
no literature-priority claim is made. New proofs were read for
integration. Unchanged published proofs were adopted at their
stated scopes.

| Thirteenth-batch note | New result | Essential scope |
| --- | --- | --- |
| [QE: quantitative endpoints](../work/quartic-endpoint-mixing.md) | Source-correct two-window estimate; two-endpoint product and odd-coefficient rates; IIC bulk averaging | Fixed finite windows and source count; no full sourced-exterior or tail-triviality theorem |
| [AO: actual local odd projection](../work/actual-local-odd-projection.md) | Overlapping odd-block Wick bound; uniform subquartic-envelope field projection; physical tilts; unbounded summable completion and counterexamples | Every fixed moment order; general real Laplace sources can diverge |
| [OSC: odd source contraction](../work/odd-source-contraction.md) | Conditional product-cosh bound; Gaussian source domination; full tilted-law TV and symmetric entropy; uniform weighted quasilocal arrays | Controlled spin-flip influences; localization budgets retained; OSC is distinct from the old observable-channel OC prefix |
| [CQ: compact actual quartic laws](../work/compact-quartic-projection.md) | Actual critical-curve continuity; finite-cover splitting; continuous local IIC and coefficients; uniform projection through the hard Ising endpoint | Qualitative uniformity; own-model variance and own-sign laws; no cross-prior macroscopic comparison |

## Thirteenth-batch results and their model boundaries

### A. Quantitative endpoint products without an extra iterated logarithm

[QE1--QE18](../work/quartic-endpoint-mixing.md) subtracts two exact
finite-window current generating functions before coefficient
extraction. The sourced factor is always divided by the original
positive moment \(H_A(J)\); an intermediate coupling deletion
can make a different source moment zero and is never used as a
denominator. The resulting dependence budget is the sum of a
vacuum two-window term and an explicit source-response term.
Unit 6's CMC13--CMC19 supplies the inherited vacuum comparison.

Applied inside QC's finite splitting experiment, this estimate
retains the common first-end mixture until CI deconvolution.
Replacing its innermost components individually would unnecessarily
introduce a third logarithm. The resulting theorem is
\[
 \sup_{|y|_\infty\ge N}
 \left\|\mathsf P^{0y}|_{F,J+y}
       -\mathsf I_g|_F\otimes\mathsf I_g|_J\right\|_{\rm TV}
 \le C_{g,F,J,a}(\log\log N)^{-a},
 \qquad 0<a<\tfrac12 ,
 \tag{S13.1}
\]
where F,J are fixed endpoint windows and
\(\mathsf I_g=\mathsf P_g^{0\infty}\). Finite count-moment weights
and the exact local amplitude/FK kernels inherit the same strict
exponent range.

QE19--QE20 gives the corresponding one- and two-ended odd
coefficient ratios uniformly over each fixed-support subquartic
envelope ball. In particular the mixed covariance of two
calibrated residuals is bounded by
\(C_aG(y)(\log\log |y|)^{-a}\).
The constants do not depend on which measurable observable in
that ball is chosen.

QE21--QE28 also passes the source-correct comparison to the IIC.
A source-free window at root distance r factorizes from any
fixed-cardinality second window with error
\(C_\eta[r^{-\eta}+d(F,K)^{-2\eta}]\), every \(0<\eta<1\).
For any fixed local mark with all fixed moments, its average
over \(B_R\) converges to the vacuum mean with
\[
 E_{\mathsf I_g}\left|
       |B_R|^{-1}\sum_{u\in B_R}f_u-E_{\mathsf P^0}f
                  \right|^2\le C_{g,f,\eta}R^{-\eta},
 \qquad 0<\eta<1 .
 \tag{S13.2}
\]
This is ordinary spatial averaging, not averaging over the
selected root cluster. Full sourced-exterior mixing, IIC tail
triviality and cluster-walk relaxation are not inferred.

### B. The full fixed-local odd sector projects with every fixed moment

[AO1--AO21](../work/actual-local-odd-projection.md) treats all
measurable odd O on a fixed W satisfying
\(|O|\le\Psi=\exp(t\sum_W|\phi|^s)\), \(s<4\).
Radial Walsh expansion retains overlapping blocks and repeated
source labels. In a physical Wick pairing, the multigraph on
odd blocks has odd degree at every vertex, hence each connected
component has even cardinality. Summing a spanning tree and
using the sliding susceptibility bound pays the normalized
field moment uniformly over the entire envelope ball.

Combined with QE's uniform endpoint ratio and Hermite summation,
AO38--AO41 gives
\[
 \sup_{|O|\le\Psi,\ O\ {\rm odd}}
 \|\Phi_R^O-\ell_g(O)\Phi_R^\phi\|
       _{L^p(\mu_g;\mathscr H_{-6})}
 \le C_{g,W,\Psi,p,b}(\log\log R)^{-b},
 \quad 0<b<\frac1{2\max\{p,2\}} .
 \tag{S13.3}
\]
Every fixed mixed-moment comparison retains every exponent
below \(1/4\), independently of its fixed degree. Fixed local
subquartic defects and compact physical magnetic sources have
uniform likelihood moments, so the same strict rates hold
within those actual tilted laws. LD additionally compares two
different local-defect field laws in Wasserstein distance,
with a qualitative rate.

AO29--AO33 completes unbounded local series whose tails are
summable in the explicit fixed-moment operator budgets.
Absolutely summable translates of one fixed local odd observable
are an example; no spatial moment of their coefficients is
needed for the field conclusion. No growth estimate for arbitrary
growing supports is silently assigned to those budgets.

The quotient remains linear. For the physical score
\(S_0=4g(\phi_0^3-\phi_0)-\beta_c(g)\sum_{u\sim0}\phi_u\),
integration by parts gives
\(\ell_g(S_0)=0\) but \(\ell_g(\phi_0^2S_0)=2\).
More generally \(\ell_g(S_xF)=\ell_g(\partial_xF)\) for
admissible even F. The derivative contact must remain present
when an odd null representative is multiplied inside an action.

AO34--AO35 chooses sites with \(G(y_j)\le2^{-2j}\) and sets
\(O=\sum_j\sqrt{G(y_j)}\,s_{y_j}\). Its field coefficient is
finite, while
\(\mu(O\phi_{y_j})/G(y_j)\ge
\mu|\phi_0|/\sqrt{G(y_j)}\to\infty\).
AO36--AO37 gives the separate local counterexample
\(O=\operatorname{sign}(\phi_0)e^{t|\phi_0|^s}\):
all fixed moments exist but \(\mu e^{hO}=\infty\) for every
real \(h\ne0\).

### C. Complete source experiments and controlled quasilocal arrays

[OSC1--OSC14](../work/odd-source-contraction.md) keeps the
product-cosh bound obtained from a Doob martingale over
independent FK cluster colors. If flipping the sign at u changes
an odd observable \(O_j\) by at most
\(2(a_{j,u}+b_{j,u}|\phi_u|)\), put
\[
 J_u=\sum_j|h_j|(K_ga_{j,u}+b_{j,u}),\qquad
 K_g=\max(1,M_1^{-1}).
\]
The radial current moment ratios then give the exact domination
\[
 \mu_g\exp\!\left(\sum_jh_jO_j\right)
 \le\mu_g\exp\!\left(\sum_uJ_u\phi_u\right)
 \le\exp\!\left(\tfrac12\sum_{u,v}J_uG(u,v)J_v\right).
 \tag{S13.4}
\]
This covers bounded local odd observables and odd observables
with bounded coordinate derivatives. The elementary contraction
also applies directly to original Ising spins, with radii and
\(K_g\) equal to one. It supplies Gaussian envelopes with
\(\sqrt p\) moment growth, beyond AO's general fixed-moment bound.

For any fixed finite source family and compact real source
parameters, let A be the odd-observable field action and B its
calibrated physical linear action. OSC21--OSC24 controls their
full configuration densities, not only finitely many field
marginals:
\[
 \begin{split}
 |\log Z_A-\log Z_B|+
       \|\mu_A-\mu_B\|_{\rm TV}
     &\le C_b(\log\log R)^{-b},
                       &&0<b<\tfrac14,\\
 D(\mu_A\Vert\mu_B)+D(\mu_B\Vert\mu_A)
     &\le C_a(\log\log R)^{-a},
                       &&0<a<\tfrac12 .
 \end{split}
 \tag{S13.5}
\]
The entropy identity integrates the variance of \(A-B\) along
the exact interpolating tilt; higher moments and the Gaussian
envelope supply the exponent reserve. Entire generating
functions and fixed derivatives converge on compact complex
source sets. Tilted whole-field Wasserstein comparison and fixed
local-defect versions follow with their stated moment budgets.

For a bounded uniformly quasilocal observable O, define the
full single-coordinate oscillation \(\delta_u(O)\) and
\(\Omega_s(O)=\sum_u(1+|u|)^s\delta_u(O)\).
OSC26--OSC32 gives an individual field and entire-source
completion at \(\Omega_0<\infty\). On each entire ball
\(\Omega_s\le M\), \(s>3\), a common tail influence envelope
has sum at most \(C_sML^{3-s}\) after truncation to \(B_L\).
Consequently the projection and complete source experiments
are uniform even for arbitrary deterministic arrays \(O_{R,x}\)
chosen from that ball. No regularity in x or R is required.
The conclusion has a finite-window budget and a tail budget;
no effective growing-window rate is claimed.

OSC33 proves the global shift bound
\(G(y-u)/G(y)\le C_g(1+|u|)^{10}\) from UD's gradient estimate
and the coarse critical lower bound. Thus \(\Omega_{10}<\infty\)
recovers the one- and two-point endpoint interpretation of the
same field coefficient. Uniformity holds on every
\(\Omega_s\le M\) ball with \(s>13\).
Uniform exponential-locality families meet both conditions.
AO's sparse-sign example shows why the stronger spatial weight
cannot simply be omitted from this endpoint assertion.

### D. Actual parameter compactification includes the hard Ising endpoint

[CQ1--CQ9](../work/compact-quartic-projection.md) extends
session 7's finite-witness continuity argument to every \(g>0\).
Under \(\psi=g^{1/4}\phi\), the canonical quadratic parameter is
\(t=2\sqrt g\) and its critical coupling is
\(\beta_c(g)/\sqrt g\), which is nonincreasing by Griffiths
monotonicity. This gives compact positive coupling corridors.
A subcritical finite Simon--Lieb witness and a supercritical
finite magnetization/infrared witness give both semicontinuities,
hence continuity of the actual critical curve.
The bounded-variation inequality
\(d\beta_c(g)\le\beta_c(g)\,dg/(2g)\) is not a claim of
everywhere differentiability or absence of a negative singular part.

Critical uniqueness and uniform quartic tails give local physical
weak and moment continuity. The exact finite count formula gives
TV continuity of finite current laws. On compact positive-g
intervals, finite radial source kernels have weighted TV
continuity; finite-volume recovery and ordinary FK no-arm
probabilities are uniform.

CQ12--CQ20 builds a finite splitting experiment near each
parameter using pointwise QC. Its limiting variance budget
depends continuously on finitely many correlations. A finite
cover and partition of unity combine those experiments; convexity
keeps the complete-law chi-square error small uniformly.
This avoids presuming a uniform constant in the published
critical bubble theorem. Uniform additive deconvolution gives
continuous local IIC laws and uniform one- and two-ended limits.
Fixed measurable local odd coefficients with a common subquartic
envelope are continuous for finite positive g. The physical/own-sign
scalar is positive, continuous and bounded on compact intervals.

Using the actual hardening limit from session 7 CV24/BP1--BP16,
CQ27--CQ34 adjoins \(g=\infty\). Uniform moments and integration
by parts give
\[
 \mu_g[(\phi_0^2-1)^2]=O(g^{-1}).
 \tag{S13.6}
\]
The limiting critical physical law is the original Ising law,
identified by its Gibbs kernels and critical uniqueness.
Finite current laws converge in TV; amplitudes converge weakly,
not in TV from a density to a point mass. Finite FK records also
converge. The coefficient theorem at infinity requires continuity
near the sign cube, or an explicitly paid radial-test limit,
when the physical observable is merely measurable.

The compact family in softness \(1/g\in[0,1/g_0]\) then gives
\[
 \sup_{g\ge g_0}
 \|\Phi_{R,g}^{\phi}-c_g\Phi_{R,g}^{s}\|
       _{L^p(\mu_g;\mathscr H_{-6})}\longrightarrow0,
 \qquad c_g\longrightarrow1 \quad(g\to\infty).
 \tag{S13.7}
\]
Each field uses its own actual physical variance, and the
comparison is inside its own probability space. The theorem
handles every path \(g_R\to\infty\), but supplies no comparison
of different macroscopic critical priors and no effective
parameter-uniform inverse-logarithmic rate.

### E. The complete-mark scalar diagnostics now have rates

OSC37--OSC39 gives the fixed-g physical/own-sign field rate in
S13.3. Summing the two separate QE coefficient ratios against
the positive product-sech profile also controls the regression
coefficient directly. At the sufficiently large-g scope of
SC's complete-mark construction,
\[
 \nu_{R,c_g}(\{0\})\le C_a(\log\log R)^{-a},\qquad
 |m_R-c_g|\le C_a(\log\log R)^{-a},
 \quad 0<a<\tfrac12 .
 \tag{S13.8}
\]
The mean rate uses the two ratios, rather than taking a square
root of the exact scalar-atom bound. These statements do not
control positive spectral mass accumulating near zero, SC's
weak limiting excess atom, or internal cluster-walk ergodicity.

## Twelfth-batch baseline and historical scope

The following baseline records what the twelfth batch proved.
Its qualitative two-endpoint/scalar scope and lack of actual
parameter uniformity are superseded by QE/AO/OSC/CQ above.
Its other model boundaries and adopted inputs remain in force.

The actual quartic current and physical/own-sign scalar gates are
now closed for every fixed \(g>0\). The proof chain is
unrestricted finite-current coefficient association, weighted
total-current splitting concentration, stable finite-window
additive deconvolution, and independent limits in two fixed
endpoint windows. It gives a unique local one-fixed-source
current IIC, complete local odd endpoint coefficients, and a
fixed scalar comparing the full physical field to its own sign
field on their original common probability space.

The concentration estimate is
\(\chi^2\le C_g/\log\log N\) for complete total-current laws.
The local-IIC TV error is
\(C_{g,F,a}(\log\log N)^{-a}\), every \(0<a<1/2\), uniformly
over all remote endpoint directions. The two-endpoint product
and whole-field scalar conclusions are qualitative. They are
finite-window and fixed-model assertions; neither gives mixing
at a sourced endpoint against an arbitrary unbounded exterior
or uniformity over changing g.

Complete local physical response also improves from inverse
logarithmic convergence to every power below \(N^{-1/3}\), with
subquartic weights and all remote even source packets. Its
ordinary-current specialization applies directly to the original
critical nearest-neighbor Ising model. Fixed local defects preserve
that model's entire variance-normalized field law in a fixed
negative Hermite space, at every finite Wasserstein order.
Local/field independence and complete finite magnetic-source
experiments are included. The same results hold separately for
every actual quartic physical model.

The exact scalar atom of the earlier large-g cluster-mark
construction consequently vanishes, and its empirical mean
converges to the selected scalar. This conclusion does not
assert vanishing of SC's weak limiting excess atom or internal
cluster-walk ergodicity. Exact endpoint migration also retains
a strictly positive microscopic size-bias defect.

All new results are author derivations with explicit inherited
inputs. They are not independently reviewed, formally verified,
or numerically certified, and no literature-priority claim is made.

| Twelfth-batch note | New result | Essential scope |
| --- | --- | --- |
| [QPC: unrestricted quartic association](../work/quartic-parity-covariance.md) | Continuous height/color lift and odd-monotone Griffiths inequality; arbitrary finite-current and disjoint-mark association | All fixed g>0, all cycles and degrees; no arbitrary partial-parity conditioning |
| [QC: weighted splitting concentration](../work/quartic-splitting-concentration.md) | Reciprocal-cost regular shells; complete-law chi-square estimate; explicit growing finite splitting support | Actual total-current Y; physical bubble retained; every remote endpoint direction |
| [CI: current limits and scalar matching](../work/quartic-current-limit-identification.md) | Stable deconvolution, local IIC, two-endpoint product, odd coefficients and fixed whole-field scalar | Every fixed g>0; fixed endpoint windows; no cross-prior universality or scale convergence |
| [PR: local physical response](../work/pinned-current-physical-response.md) | Finite current insertions; weighted power variation; local packets, defects, derivatives and point pins | Fixed source count/windows; direct original-Ising specialization |
| [LD: local defects and fields](../work/local-defect-field-decoupling.md) | Mixed moments, entire finite sources, full-field Wasserstein stability and local/field independence | Original NN Ising and actual quartic physical law; fixed local defect envelopes |
| [OS: odd-source exterior bridge](../work/odd-source-exterior-comparison.md) | Exact bounded count tilts; all-g physical/sign comparison; full source-free exterior transfer and averaging | Complete changed source radial kernels; local observation stays source free |
| [PE: pinned endpoint transport](../work/quartic-pinned-exterior.md) | Positive source migration, rooted reversible identities, zero-energy tail restriction, and nonzero endpoint-bias floor | Unique current limit selected by QC/CI; tail triviality is not asserted |

## Twelfth-batch results and their model boundaries

### A. The full finite-current inequality is now paid

[QPC1--QPC41](../work/quartic-parity-covariance.md) proves, for
every finite total current N with boundary \(\{x,y\}\),
\[
 W_0W_{uv}\ge W_uW_v,\qquad
 E_{\Pi_N}(B_uB_v)\ge E_{\Pi_N}B_u\,E_{\Pi_N}B_v,
 \quad B_z=(a_z^2-b_z^2)/2.
 \tag{S12.1}
\]
The allocations are exactly QSC's corrected allocations. No
restriction on cycles, current degree, or positive fixed g
appears in this statement.

The rotated quartic density admits the positive variables
\(t=ab,\ h=\tfrac12\log(a/b)\). Labeling every current copy
gives height/color couplings \(h_z\sigma_i\), positive source
fields \(A_zh_z\), and positive hard products enforcing even
blue degree. The remaining height prior is even. Conditional
on h the observable is the bounded odd function
\(F_D(h)=E[t\mid h]\sinh(2h)\), where \(D=d+A\).
Its derivative has the required sign: with
\(\alpha=\coth(2h)>1\), the conditional u density is proportional
to \(u^{D/2}e^{-2g(2\alpha^2-1)u^2+4g\alpha u}\), and integration
by parts gives
\[
 \frac{dE u}{d\alpha}
   =-\frac{4g\,\operatorname{Var}(u)+2\alpha E u}
            {2\alpha^2-1}<0.
 \tag{S12.2}
\]
Thus \(F_D\) increases with h. The replicated plus/minus
expansion proves Griffiths association for these odd increasing
one-site functions, including positive multi-color interactions.
Height cutoffs and then hard-constraint limits are justified by
the explicit exponential tails. This also pays disjoint products
of marks, not only two marks.

Negative direct degree coefficients and QPM's covariance
\(-M_2^2\) after an incompatible partial parity reveal remain
valid. They obstruct those particular proofs or conditionings,
not the unconditioned positive-height representation.

### B. The physical bubble is retained and averaged with its real cost

Let \(\mu_y=\mathsf P^{0y}*\mathsf P^0\),
\(\mu_{u,y}=\mathsf P^{0u}*\mathsf P^{uy}\),
\(a_y(u)=G(u)G(y-u)/G(y)\), and
\(Y_u=a_y(u)\,d\mu_{u,y}/d\mu_y\).
QPC supplies the actual finite-volume bound
\[
 E Y_uY_v\le
 G(u-v)^2+
 \frac{G(u-v)}{G(y)}
       [G(u)G(y-v)+G(v)G(y-u)] .
 \tag{S12.3}
\]
The first term is essential. [QC1--QC35](../work/quartic-splitting-concentration.md)
does not suppress it or assume a uniform equal-shell cost.

For \(q_j=G(2^je_1)\), put \(b_j=2^{3j}q_j^2\) and
\(\mathcal B_j=1+q(0)^2+\sum_{i\le j}b_i\).
The actual all-g [Duminil-Copin--Panis](https://arxiv.org/html/2404.05700v2)
critical lower bound gives
\(b_j\mathcal B_j\ge c_g\) and
\(\mathcal B_j\ge c_g\sqrt j\). Bubble divergence and growth
are published inputs, credited to their Theorem 1.8 and
Remark 1.9; they are not new claims of this unit.

For a fixed wide regularity window, a good index satisfies
\(q_{j+\ell}\ge c_0q_{j-\ell}\). If it is bad,
\(b_{j+\ell}\le\rho b_{j-\ell}\), with
\(\rho=2^{6\ell}c_0^2<1\). Summing this recurrence proves
divergence of the reciprocal-cost series
\[
 \sum_{j\ {\rm good}}D_j^{-1}=\infty,\qquad
 D_j=1+\mathcal B_{j+\ell}/b_j.
 \tag{S12.4}
\]
A residue class supplies geometric spacing. The within-shell
second moment costs \(C_gD_j\). The cross-shell ratio, using
ADC's actual NN real-spin sliding susceptibility bound, costs
\(C_g2^{i-j}(1+\sqrt{D_i})\). Weights
\(\lambda_j=D_j^{-1}/W,\ W=\sum D_j^{-1}\), pay both:
\[
 E\left[
    \sum_j\frac{\lambda_j}{\sum_{u\in S_j}a_y(u)}
                   \sum_{u\in S_j}Y_u-1\right]^2
 \le C_g/W+C_g\delta_y,\quad
 \delta_y=\max_{u\in\cup S_j}|G(y-u)/G(y)-1|.
 \tag{S12.5}
\]
The complete infinite-volume density norm follows from bounded
cylinder tests and an \(L^2\) functional representation.
No convergence of globally conditioned finite-volume marks is
assumed.

Choosing shells between radii \(c_g(\log N)^{1/4}\) and
\(2N^{1/8}\) yields \(W\ge c_g\log\log N\). UD's fixed-shift
ratio bound gives \(\delta_y\le C_gN^{-1/8}\log N\), uniformly
for \(|y|_\infty\ge N\). Hence the exact finite splitting mixture
has complete-law \(\chi^2\le C_g/\log\log N\), and its weights
approach an endpoint-independent finite probability.
This concentrates Y; the separate raw-pair variable X is not
assigned the same second moment.

### C. Additive deconvolution identifies one current and its endpoints

[CI7--CI17](../work/quartic-current-limit-identification.md)
pays the information step. For laws P,Q,R on a fixed
\(\mathbb N_0^d\), if \(R(0)\ge\kappa>0\) and P,Q have
uniform exponential count moments at every fixed order, then
\[
 \|P-Q\|_{\rm TV}
     \le C_\theta\|P*R-Q*R\|_{\rm TV}^{\theta},
 \qquad 0<\theta<1.
 \tag{S12.6}
\]
The noise generating function is bounded away from zero on a
small complex polydisc; coefficient extraction and exponential
tails give the modulus. For the actual vacuum current,
\(\mathsf P^0(n_F=0)\ge
\exp[-\beta\sum_{ab\in F}G(a,b)]>0\), uniformly over translates
and two fixed-size windows. QMC supplies the moment budgets.

On a fixed window about 0, replace the remote split current
\(\mathsf P^{uy}\) by \(\mathsf P^0\), then deconvolve the
QC comparison. Every remote \(\mathsf P^{0y}|_F\) is close
to the same endpoint-independent finite mixture of
\(\mathsf P^{0u}|_F\). Thus
\[
 \sup_{|y|_\infty\ge N}
 \|\mathsf P^{0y}|_F-\mathsf P^{0\infty}|_F\|_{\rm TV}
 \le C_{g,F,a}(\log\log N)^{-a},\qquad 0<a<1/2.
 \tag{S12.7}
\]
Its root component is infinite because every other vertex has
even degree and a finite component cannot have exactly one odd
vertex. This uses the limiting local parity laws, not continuity
of a global connection event.

For two fixed endpoint windows, QMC's source-free **complete**
exterior comparison applies inside each independent split-color
law. After the color sums, a second finite-dimensional
deconvolution gives
\[
 \mathsf P^{0y}|_{F,J+y}
       \longrightarrow
       \mathsf P^{0\infty}|_F\otimes\mathsf P^{0\infty}|_J
       \quad\text{in TV}.
 \tag{S12.8}
\]
This convergence is qualitative because the complete exterior
modulus is qualitative. Fixed local amplitude/FK kernels inherit
these limits. The dimension dependence in S12.6 prevents reading
S12.8 as a uniform theorem about the whole unbounded exterior.

### D. Complete local odd coefficients and a fixed whole-field scalar

For any local odd O with
\(|O|\le C\exp(t\sum_W|\phi|^s)\), \(s<4\), CI19 constructs a
finite count mark \(\tau_O\). A Walsh term indexed by odd B
is changed to the physical source at 0 by a finite current with
boundary \(B\triangle\{0\}\). Its falling factorials and downward
moment ratios have every fixed moment. Exact insertion and
S12.7--S12.8 give
\[
 \ell(O)=E_{\mathsf P^{0\infty}}\tau_O,\qquad
 \frac{\mu(O_0\phi_y)}{G(y)}\to\ell(O),\qquad
 \frac{\mu(O_0P_y)}{G(y)}\to\ell(O)\ell(P).
 \tag{S12.9}
\]
The first ratio retains every inverse-double-logarithmic power
below one half. No rate is assigned to the second ratio.
The linear endpoint functional is independent of insertion paths.

For \(s_0=\operatorname{sign}\phi_0\),
\[
 \ell_s=E_{\mathsf P^{0\infty}}
                \frac{M_{d_0}}{M_{d_0+1}}>0,\qquad
 \frac{\mu(s_0s_y)}{G(y)}\to\ell_s^2,\qquad
 c_g=\ell_s^{-1}.
 \tag{S12.10}
\]
The own-sign IIC has the bounded count density
\((M_{d_0}/M_{d_0+1})/\ell_s\) relative to the physical
IIC, with its own changed radial source kernel.

CI27 includes repeated source labels in the positive inequality
\(\mu(\prod s_x^{A_x})\le K_g^{|A|}\mu(\phi_A)\).
This gives the actual sign field a Gaussian moment envelope
for every fixed g>0. The covariance of \(s-\ell_s\phi\) is
o(G). Split at a fixed displacement, then use the diverging
susceptibility and absolute-coefficient field bound. Each Schwartz
mode converges in L2. The explicit summable Hermite bound from
LD then gives, with a common physical reference variance,
\[
 \|\Phi_R^\phi-c_g\Phi_R^s\|_{L^p(\mu;\mathscr H_{-6})}
              \longrightarrow0,\qquad 1\le p<\infty .
 \tag{S12.11}
\]
All real radii, all fixed mixed moments, and complete finite
linear-source generating functions are covered. There is no
large-g restriction in this argument and no uniform-in-g claim.

At the sufficiently large g where the complete mark q and
SC's spectral representation are available, S12.11 and SC4
give \(\|Y_R-c_gS_R\|_2/\sqrt{V_R}\to0\). Thus the exact
identity SC12 implies
\[
 \nu_{R,c_g}(\{0\})\to0,\qquad
 \operatorname{Var}_{\mathbb Q_R}\eta_{C,R}(q_0)\to0,\qquad
 m_R\to c_g .
 \tag{S12.12}
\]
The last two follow because the first is the sum of that
variance and \((m_R-c_g)^2\). This closes the previous exact
scalar atom and amplitude-drift gates. SC43's possible weak
limiting excess atom remains a different object.

Concurrent unit 6 [CMC27--CMC33][CMC12] pays the ambient box
average under the actual connected-root bias, at
\(R^b\), \(5/12<b<1\), and defines
\(\Gamma_{R,C}(q)=\eta_{C,R}(q-\overline q_{R^b})\).
Combining its CMC30 with S12.12 gives the additional interface
\[
 \Gamma_{R,C}(q)\longrightarrow c_g-E_{\mathbb P}q
                  \quad\text{in }L^2(\mathbb Q_R).
\]
The limit is not set to zero. CMC36--CMC37 proves a strictly
nonzero selection contrast for a separate degree/intensity Ward
mark. Its connected-root ambient comparison and decomposition
are credited to unit 6; the newly supplied cluster-mean limit
here follows from QC/CI. This corollary is at the large-g scope
of the complete mark and is not an input to the current proof.

### E. Complete local physical response now has a power rate

[PR1--PR27](../work/pinned-current-physical-response.md) uses
finite deterministic current insertions for each local Walsh
term. Downward moment ratios and polynomial falling factorials
convert a measurable physical test into a local current mark.
This avoids the Fourier truncation that limited LP's rate.
For a fixed physical window W, remote source map A of even
mass at most \(2k\), \(\Psi=e^{t\sum_W|\phi|^s}\), \(s<4\),
and \(H_A=\mu(\phi_A)\),
\[
 \sup_{\substack{|F|\le\Psi\\
       \operatorname{supp}A\subset B_N^c,\ |A|\le2k}}
 \left|\frac{\mu(\phi_AF)}{H_A}-\mu(F)\right|
       \le C_{g,W,k,\Psi,\eta}(1+N)^{-\eta},
       \qquad\eta<1/3.
 \tag{S12.13}
\]
The functional is signed. No positivity of \(\phi_A/H_A\)
on the physical spin space is assumed. Every fixed moment of
the reconstruction is paid by QMC's degree moments and the
subquartic radial envelope.

Finite local even source packets retain their exact inserted
law. General fixed local potentials with a subquartic envelope,
positive observations with a lower normalizer, every fixed
weighted density derivative, and compact physical point pins
inherit S12.13. In the original Ising specialization \(M_j=1\);
ordinary-current moments and the same finite Walsh shifts give
the corresponding power response for every bounded local
function and every fixed spin pinning pattern.

### F. Fixed local defects preserve the full normalized field

[LD1--LD24](../work/local-defect-field-decoupling.md) treats
the original NN Ising model and each actual quartic physical
model separately, each with its own actual variance \(V_R\).
It uses \(cR^{13/3}\le V_R\le CR^5\), the physical Wick
bound, and S12.13. Even remote field moments use the full
even-packet theorem. Odd moments have at least one local-to-far
Wick pair, whose normalized sum costs \(O(R^{-1/6})\).
For every fixed n, local F in a fixed allowed envelope, and
Schwartz \(f_1,\ldots,f_n\),
\[
 \left|\mu\!\left(F\prod_{i=1}^n\Phi_R(f_i)\right)
      -\mu(F)\mu\!\left(\prod_{i=1}^n\Phi_R(f_i)\right)\right|
       \le C R^{-\zeta},\qquad \zeta<1/6.
 \tag{S12.14}
\]
Gaussian source envelopes sum the full finite magnetic
generating function, qualitatively and uniformly on complex
compact source sets, including all fixed derivatives.

Let \(\mu_B=e^{B(\xi_W)}\mu/\mu(e^B)\), where W is fixed
and B runs over a fixed bounded envelope for Ising, or
\(|B|\le M+t\sum_W|\phi|^s,\ s<4\), for quartic spins.
The complete field lies uniformly in \(L^p(\mathscr H_{-6})\);
finite modes and their uniformly small tails give
\[
 \sup_B W_p^{\mathscr H_{-7}}
     (\operatorname{Law}_{\mu_B}\Phi_R,
                     \operatorname{Law}_{\mu}\Phi_R)\to0,
 \quad 1\le p<\infty.
 \tag{S12.15}
\]
The joint local-spin/field law also approaches the product of
its local marginal and its field marginal. These statements
remain uniform under an additional fixed finite real magnetic
source in a compact set. They require no uniqueness of the
field's own scaling limit. Fixed supports and moment envelopes
are essential; no extensive retained-action stability follows.

### G. Odd probes and pinned endpoint transport keep their local biases

[OS1--OS32](../work/odd-source-exterior-comparison.md) treats
positive odd probes \(\operatorname{sign}(\phi)\psi(|\phi|)\)
from a fixed finite class with \(0\le\psi(r)\le C(1+r)\).
Their physical-current density is the exact bounded product
\(\prod_{z\in S}M_{d_z}[\psi_z]/M_{d_z+1}\), with a uniform
positive normalizer. It proves pointwise
\(c_gG_\phi\le G_s\le C_gG_\phi\) at every fixed g>0,
and transfers QMC's complete exterior factorization with no
loss in its qualitative modulus. The entire endpoint star is
kept in the exterior, and source radial kernels are changed
exactly. Remote even augmentation, local-compensator averaging,
and weighted local physical reconstruction follow. A pointwise
covariance comparison is not a Loewner comparison for arbitrary
signed weights.

[PE1--PE35](../work/quartic-pinned-exterior.md) derives exact
positive endpoint migration from quartic integration by parts.
The correct bias is
\(c_x=\sum_z n_{xz}M_{d_x-1}/M_{d_x+1}
     =4g(M_{d_x+3}/M_{d_x+1}-1)\).
Finite walk deletion transports the endpoint law with its full
falling-rate density. The selected IIC has the resulting
rooted add/delete reversibility. Zero Dirichlet energy implies
tail measurability through finite parity-preserving modifications;
tail triviality is not supplied.

A bounded-degree event and addition of two counts on a root edge
give two separated values of the increasing degree compensator,
both with uniformly positive probabilities. The normalized
endpoint bias therefore has a strictly positive TV distance
from the unbiased law. Its mean converges, while its microscopic
fluctuation survives. This is consistent with S12.11's
macroscopic scalar matching.

## Earlier batches: retained derivations and historical scope

The sections through the earlier-results map below retain the
proof records at their publication scopes. Statements there that
the unconditioned coefficient inequality, actual fixed-g local
IIC, total-current concentration, or exact scalar atom remain
open are superseded by S12.1--S12.12. The forty-six older work
notes remain unchanged. The current gates and continuation
record appear after those historical sections.

## Eleventh-batch results and their model boundaries

### A. The remote-pair response is uniform over every endpoint geometry

[UD2--UD16](../work/unrestricted-source-decoupling.md) works at
every fixed \(g>0\). For a fixed finite vertex set U,
\[
 \mathcal D_U(x,y)
 =\frac{\sum_{u,v\in U}G(x,u)G(y,v)}{G(x,y)}
 \le C_{g,U,\eta}(1+r)^{-\eta},
 \qquad
 r=\min(|x|_\infty,|y|_\infty),\quad \eta<1/3 .
 \tag{S11.1}
\]
The two endpoints are distinct and both recede. Their relative
distance, directions, and ratio of radii are unrestricted.
Repeated labels at one physical endpoint, when needed in the
multisource application, have a direct infrared bound instead.

The proof retains the actual NN Griffiths--Simon spectral and
MMS inputs from Aizenman--Duminil-Copin. Their absolute gradient
argument gives, with \(q(n)=G(0,ne_1)\),
\[
 |\nabla_iG(z)|
   \le C_g\frac{\log(2+|z|_\infty)}{|z|_\infty}
                         q(|z|_\infty-1).
 \tag{S11.2}
\]
For \(R=|y|_\infty\gg r=|x|_\infty\), moving \(y-v\) to
\(y-x\) costs at most \(Crq(R-r-O(1))\log R/R\).
Multiplication by \(G(x-u)\le C/r\) cancels the displacement:
\[
 \frac{G(x-u)G(y-v)}{G(x-y)}
 \le \frac Cr+
       C\frac{\log R}{R}\,
           \frac{q(R-r-O(1))}{q(3(R+r))}.
 \tag{S11.3}
\]
AS's spectral ratio estimate, with any fixed p just above three,
makes the second term \(C\log R\,R^{-1/p}\).
AS's earlier annular interpolation covers \(R\le Ar\).
Choose p and A before the distances to obtain S11.1.
The reversed-looking relative prefactor in the primary paper's
display (5.45) is not used; the absolute proof is given explicitly.

QSI's generating-function extraction and common radial/FK kernel
therefore give
\[
 \|\operatorname{Law}^{xy}(n_{D(W)},r_W,\omega_E)
       -\operatorname{Law}^0(n_{D(W)},r_W,\omega_E)\|_{\rm TV}
       \le C_{g,W,E,\eta}(1+r)^{-\eta}.
 \tag{S11.4}
\]
All fixed exponential count/amplitude weights retain this rate
with an exponent reserve. Whole-source-cluster intrusion is now
bounded by \(\alpha_m(L)+C_Lr^{-\eta}\), and its revealed-record
factorization by
\(\varepsilon_F(n)+\alpha_{n+1}(L)+C_Lr^{-\eta}\).
These latter conclusions are qualitative after choosing n,L,r:
no power rate is assigned to the inherited arm and recovery moduli.
Finite local mass and existing-bond defects retain AS30--AS32
with the same unrestricted endpoint geometry.

### B. Source packets and a complete exterior comparison

The [multisource note](../work/quartic-multisource-comparison.md)
keeps the actual labeled multiplicity map A. Applying the
QCP first-source pairing inequality twice gives
\[
 0\le \langle\phi_A;\phi_a\phi_b\rangle
 \le \sum_{i\ne j}G(a,z_i)G(b,z_j)
                         \langle\phi_{A\setminus\{i,j\}}\rangle .
 \tag{S11.5}
\]
Griffiths positivity compares
\(\langle\phi_A\rangle\) to
\(G(z_i,z_j)\langle\phi_{A\setminus\{i,j\}}\rangle\).
Thus the local current response of any fixed even source packet
is controlled by the sum of the pair budgets already paid in
S11.1. Multiplicities at repeated sites remain part of the moment
weights; they are not erased as Ising source squares.

The new exterior step reveals the finite union of all source FK
clusters and all clusters meeting a chosen finite exterior record.
That record is measurable in the revealed union. On avoidance of
an inner recovery box, the unrevealed law is exactly the sourceless
current law with QEC's nonnegative radial penalties.
If the union enters the inner box, a local FK arm must reach the
outer separation radius. This event does not depend on how many
exterior test sites were seeded. QSI/UD local FK convergence and
critical nonpercolation therefore give averaged TV factorization,
uniformly over all finite exterior records. Increasing their
finite sigma-fields pays the complete exterior record.

This comparison includes the actual exterior amplitudes, raw
currents, and FK bonds, with the observation region separated
from every source. More precisely, for a fixed local record \(X_K\),
QMC24--QMC25 prove
\[
 \sup_{\substack{|A|\le2k,\ |A|\ {\rm even}\\
                 \operatorname{supp}A\subset B_N^c}}
 \|\mathcal L_{\nu^A}(X_K,O_N)
       -\mathcal L_{\nu^0}(X_K)\otimes
                         \mathcal L_{\nu^A}(O_N)\|_{\rm TV}
       =:\xi_{k,K}(N)\longrightarrow0 .
\]
The exterior \(O_N\) contains amplitudes outside \(B_N\) and
current/FK edges with both endpoints outside \(B_N\).
The quantitative three-scale bound is
\(\epsilon_K(R)+a_{R+1}(L)+C_{g,k,L,\eta}N^{-\eta}\),
with R, then L, then N chosen. This does not assert a rate for
the complete exterior modulus.

Weighting by a fixed local even amplitude
insertion then makes a remote even source augmentation invisible
to the full distant exterior law; the weighted moment cost and
normalizer are retained. It also yields a mean-square bulk
averaging bound for fixed local compensators, including
\(M_{d_u+2}/M_{d_u}\). QMC36 bounds an average over distinct sites V
at distance greater than N from every source by
\[
 E^A\left|\frac1{|V|}\sum_{u\in V}f_u-E^0f\right|^2
       \le C\left\{\frac{|B_{N+c_K}|}{|V|}
                                +\xi_{k,K}(N)^\theta\right\}.
\]
The compensator limit is the interacting critical moment
\(\langle\phi_0^2\rangle\), not the prior moment \(M_2\).

The remaining AQS splitting variable multiplies this local
compensator by a global connection factor. The local averaging
theorem does not average that factor or prove concentration of
the normalized splitting density. Likewise, a neighborhood
containing a fixed source does not satisfy the source-free
bulk hypothesis of the exterior factorization.

### C. Every bounded local physical test is now covered

[LP5--LP27](../work/local-physical-response.md) treats the
physical pair insertion as a signed marginal,
\[
 \nu_{xy,W}(F)=
       \frac{\mu(\phi_x\phi_yF(\phi_W))}{G(x,y)}.
 \tag{S11.6}
\]
It is not identified with a positive density on the full
physical probability space.
The two-step pairing bound gives every even local monomial A
\[
 0\le
 \langle\phi_x\phi_y\phi_A\rangle
           -G(x,y)\langle\phi_A\rangle
 \le\sum_{i\ne j}G(x,z_i)G(y,z_j)
                     \langle\phi_{A\setminus\{i,j\}}\rangle .
 \tag{S11.7}
\]
Summing the complete magnetic-source series gives
\[
 \left|
  \frac{\mu(\phi_x\phi_y e^{h\cdot\phi_W})}{G(x,y)}
                 -\mu(e^{h\cdot\phi_W})\right|
 \le
 \frac{(\sum_u|h_u|G(x,u))(\sum_v|h_v|G(y,v))}
             {G(x,y)}\,\mu(e^{|h|\cdot\phi_W}).
 \tag{S11.8}
\]
The physical Wick envelope bounds the last factor on every
fixed complex compact source set. Every fixed source derivative
and every local polynomial therefore has response \(O(r^{-\eta})\),
\(\eta<1/3\).

For bounded measurable tests, LP uses a separate regularity
argument. A finite sign-Walsh expansion and log-convex radial
moment ratios dominate every polynomially bounded signed local
functional by fixed physical even monomials. Local integration
by parts then gives all fixed weighted \(L^1\) derivatives of
the signed marginal density, uniformly over remote pairs.
Fourier inversion combines those high-frequency bounds with
S11.8 to prove
\[
 \|\nu_{xy,W}-\mu_W\|_{\rm var}
       \le C_{g,W,N}[\log(2+r)]^{-N}
       \qquad\text{for every fixed }N>0 .
 \tag{S11.9}
\]
This includes discontinuous sign and amplitude events.
It is stronger than moment convergence; its rate is weaker
than the fixed-source power bound.

For every real measurable local B with \(\|B\|_\infty\le M\),
the specified tilt \(d\mu^B=e^B d\mu/\mu(e^B)\) satisfies
\[
 \sup_{\|B\|_\infty\le M}
 \left|\frac{\mu^B(\phi_x\phi_y)}{G(x,y)}-1\right|
       \le e^{2M}\|\nu_{xy,W}-\mu_W\|_{\rm var}.
 \tag{S11.10}
\]
The corresponding tilted local experiment also converges in
signed variation. No parity restriction on B is needed.
All windows are fixed; this does not pay an extensive
critically calibrated even interaction.

### D. The scalar question is an exact atom, with a stronger sufficient test

[SC12--SC49](../work/cluster-mark-spectral-constraints.md)
adopts unit 6 [GS39--GS46][GS11], read in full at the starting
snapshot. One product-sech source now suffices for strong
fixed-scalar matching of the whole physical/own-sign Schwartz
field. This passage is credited, not reproved.

For \(w_R(x)=\prod_j\operatorname{sech}(x_j/R)\), use the actual
squared-cluster-mass bias and sample a root with weights w.
On the observed cluster the rates
\(\omega_{xy}\sqrt{w_R(y)/w_R(x)}\) are exactly reversible.
Let \(A_R\) be their nonnegative generator and let
\(\nu_{R,c}\) be the positive spectral measure of the complete
mark \(q-c\). Then
\[
 \nu_{R,c}(\{0\})
       =E_{\mathbb Q_R}[\eta_{C,R}(q)-c]^2
       =\frac{E(Y_R-cS_R)^2}{V_R},
 \quad
 \left|\sqrt{\frac{E(X_R-cS_R)^2}{V_R}}
                  -\sqrt{\nu_{R,c}(\{0\})}\right|
       \le\epsilon_{R,2}.
 \tag{S11.11}
\]
The last error is the inherited complete physical-mark
replacement. Thus vanishing of this exact atom is equivalent
to the whole-field fixed-c matching criterion.

The weighted and ordinary cluster walks have whole-path
symmetric KL \(O(t/R^2)\), uniformly in their starting point
and actual cluster. Their path TV is \(O(\sqrt t/R)\).
Consequently a centered ordinary-walk mark autocorrelation
tending to zero at some \(t_R\to\infty\), \(t_R=o(R^2)\),
is a sufficient scalar criterion. A mark-specific low-frequency
bound and an explicit finite Poisson--Ward certificate give
alternative sufficient estimates. None is declared proved
merely because the finite cluster is irreducible.

The degree and radial Ward marks have zero-mode norms
\(O(\chi_R^{-1/2}+R^{-1})\), including tests against arbitrary
finite-R invariants. But weak spectral convergence can add a
new atom from positive eigenvalues approaching zero. Along an
empirical limit \(\Lambda\), SC43 identifies exactly
\[
 \nu_{\Lambda,c}(\{0\})
       -\lim_R\nu_{R,c}(\{0\})
       =E_\Lambda\operatorname{Var}_{\eta}(\Pi_\eta q)\ge0 .
 \tag{S11.12}
\]
The right side is invariant variation inside an empirical
rooted law. The desired scalar defect is the separate variation
of its mean between empirical laws. Full mark mixing would
remove both and is therefore stronger than the matching
problem. The Ward means are not automatically constraints on
every ergodic component of a limiting rooted law.

The prepublication refresh added unit 7's [BD38--BD47][BD11],
which was read in full and adopted. Its complete actual-quartic
representative \(q^{[2]}\) has the explicit second-order statistic
\(k_0^2\) and a complete \(O_\kappa(v^3)\) remainder. SC46 proves
the exact difference
\[
 q^{[2]}-q=-vF_0+(vb_\beta-v^2D_1)(k_0-I_0).
\]
Thus the scalar atoms agree asymptotically and every attainable
empirical mean agrees, by the already paid Ward projections.
Full spectra and weak limiting zero atoms are not equated.
The complete remainder stays in the spectral vector at fixed g;
the degree-square diagnostic alone is not a scalar theorem.
The ordinary-Ising degree identities in BD are not substituted
for an actual-quartic conditional law.

### E. New cyclic inequalities and an exact conditional obstruction

[QPM9--QPM31](../work/quartic-parity-mixture.md) crosses the
previous odd-cycle multiplicity restriction. If the source
component is a unit x--y path plus a tree joining x,y with
arbitrary positive even edge multiplicities, the two parity
sector means are aligned: the blue-path sector has zero
tree B-means by amplitude exchange symmetry, and the red
sector has nonnegative tree means by an increasing FKG tilt.
The full inequality \(T_{uv}\ge Y_uY_v\) follows for all
nonsource marks, including tree branches.

A common-activity parity-moment lemma also proves the
inequality for odd unit parallel-path bundles, and for even
bundles with two source legs at one terminal, with the stated
interior-mark scope. The new cubic-lattice examples include
five and four parallel paths. These classes can be excluded
from the remaining unfavorable finite-current event.

The same theta graph provides exact limits on a possible proof.
Its amplitude marginal has a negative competitive mixed
log-Hessian on an open set. After one rotated parity on the
third path is revealed blue, the other two path colors are
opposite and equally likely, so
\[
       \operatorname{Cov}(B_u,B_v\mid p_e=0)=-M_2^2.
 \tag{S11.13}
\]
The conditioning event has positive probability independent
of path length. This is a rotated-allocation parity statement,
not QEC's original-current exploration. It refutes a uniform
conditional association shortcut, while the unconditioned
theta coefficient inequality remains positive.

## Tenth-batch baseline

The four tenth-batch notes are unchanged and remain paid inputs.
Their endpoint restrictions are superseded by UD, and their
source-cluster record comparison is extended by the multisource
note. The one-profile-to-whole-field passage is now paid by
unit 6 GS; the complete mark itself still comes from unit 7 CC.

| Tenth-batch note | New result | Essential scope |
| --- | --- | --- |
| [Complete mark smoothing](../work/conditional-amplitude-mark-matching.md) | Diffusive smoothing window, empirical rooted limits, actual Ward constraints, and invariant-mean criterion | No cluster gap, common mark mean, or fixed-g scalar matching theorem |
| [Cyclic quartic association](../work/quartic-cycle-association.md) | Conditional parity-sector association, odd-cycle cactus inequality, exact theta obstruction to pointwise decay | Unfavorable parity-mixture covariance remains unbounded at criticality |
| [Source-cluster intrusion](../work/quartic-source-cluster-intrusion.md) | Local PGF/TV comparison, exact radial/FK lift, intrusion and complete-cluster decoupling | Explicit response budget; MMS endpoint sets paid; no arbitrary exterior-current mixing |
| [Annular sources and local defects](../work/annular-source-decoupling.md) | All-direction annular rates, growing radius disparity, and entire local quadratic defect experiments | Fixed windows; no one-fixed-source IIC theorem or unrestricted endpoint result |

## Tenth-batch results and their model boundaries

### A. The complete mark can be smoothed without a cluster spectral gap

[CM1--CM6](../work/conditional-amplitude-mark-matching.md) adopts
unit 7's new [cluster coefficient note][CC10] at the starting
snapshot. CC proves the actual uniform fixed-bond radial expansion
and removes the open-degree channel by an exact independent-bond
response. Its complete corrected mark is
\[
 q_x(\omega)=\rho_x(\omega)+v b_\beta[I_x(\omega)-k_x(\omega)]
       =z_{g,\beta}+q_x^\circ(\omega),\qquad
 v=(8g)^{-1},\quad \|q^\circ\|_{\rm osc,\kappa}\le C_\kappa v^2.
 \tag{S10.1}
\]
Here \(\rho_x=E[r_x\mid\omega]\), \(k_x\) is open degree, and
\(I_x\) is the sum of the actual conditional opening intensities.
CC's full physical-field replacement has a vanishing source error
\(\epsilon_{R,p}\); every hardening order remains in q.

CM uses the rate-one walk on open bonds,
\(\mathcal LF=\sum_e\omega_{0e}(F\circ\tau_e-F)\).
For a positive Schwartz profile with bounded logarithmic gradient,
the weighted empirical cluster law
\(\eta_{C,w}=M_C^{-1}\sum_{x\in C}w_x\delta_{\tau_x\omega}\)
satisfies a deterministic weighted Dirichlet identity. It gives
\[
 |\eta_{C,w}(P_tq-q)|
 \le C v^2\left(\frac{\sqrt t}{R}+\frac t{R^2}\right).
 \tag{S10.2}
\]
Conditional color comparison turns this pointwise bound into every
fixed source moment and bounded-source generating-function estimate.
Thus the complete physical field can be represented by \(P_{t_R}q\)
for any \(t_R=o(R^2)\), at error \(\epsilon_{R,p}\) plus S10.2.
A positive envelope construction includes arbitrary fixed signed
Schwartz tests. No walk displacement estimate, spectral gap, or
relaxation time has been assumed.

Under the actual cluster bias
\(\mathbb Q_w(d\omega,C)=M_C(w)^2\mathbb P_\omega(d\omega)/V_w\),
let \(\Lambda_R\) be the law of \(\eta_{C,w_R}\).
Every subsequential law \(\Lambda\) is concentrated on reversible,
unimodular rooted bond measures with an infinite root cluster.
Reversibility and bounded-range mass transports have deterministic
\(O(R^{-1})\) errors. Small selected clusters have probability at
most \(N/\chi_w\), which pays the infinite-cluster conclusion.

The actual degree/intensity response survives as
\(\eta(k_0-I_0)=0\). Polynomial vector-field scores
\(\phi_x^{2k}\partial_xH-2k\phi_x^{2k-1}\), whose covariance
has range one, also give an infinite hierarchy of radial Ward
constraints. For example,
\[
 \eta(\rho_3)=\left(1+\frac{3\beta}{2g}\right)\eta(\rho_1).
 \tag{S10.3}
\]
The higher constraints retain neighboring mixed moments.

The exact remaining scalar criterion is
\[
 \lim_j\inf_c
 \frac{E(X_{w_{R_j}}-cS_{w_{R_j}})^2}{V_{w_{R_j}}}
       =\operatorname{Var}_{\Lambda}(\eta(q_0)).
 \tag{S10.4}
\]
A common scalar requires the same q-mean for every attainable
empirical limit and every admissible envelope profile. Reversibility,
finite-cluster irreducibility, and the Ward hierarchy have not
proved that assertion. They do specify the actual constrained
invariant-mean problem left after the paid replacements.

### B. Only the parity mixture can produce an unfavorable splitting defect

[QCA6--QCA13](../work/quartic-cycle-association.md) fixes the
rotated red-edge parities in QSC's positive replica measure.
Summing the allowed counts on each edge produces positive parity
binomial polynomials. In logarithmic coordinates \(\log a,-\log b\),
every fixed-parity edge factor is log-supermodular, as is the
rotated single-site density. Thus the conditional amplitude law
is associated on every graph.

With \(b_z(p)=E[B_z\mid p]\), the corrected covariance splits as
\[
 T_{uv}-Y_uY_v
 =E_{\pi_N}\operatorname{Cov}(B_u,B_v\mid p)
          +\operatorname{Cov}_{\pi_N}(b_u,b_v),
 \qquad
 E_{\pi_N}\operatorname{Cov}(B_u,B_v\mid p)\ge0.
 \tag{S10.5}
\]
The averaged upper bound therefore needs only the negative part
of the second term, not absolute decorrelation of the full measure.

For odd edge multiplicity, the odd/even binomial ratio is increasing.
On a cactus source component whose cycle edges all have odd
multiplicity, the cycle parities are independent binary coordinates
as a set of allowed configurations. Their joint density with the
amplitudes is FKG, so \(Y_uY_v\le T_{uv}\). Bridges may have any
positive multiplicity, and cycles may share articulation vertices.
No claim that this class predominates at criticality is made.

On a unit-current theta component, the exact defect for marks on
different paths is \(m_2^2r_g(1-r_g)>0\), with \(r_g\in(0,1)\)
an explicit ratio of \(m_2,m_4\). It is unchanged by arbitrary path
subdivision. Hence bounded current degree and Euclidean separation
alone cannot force the absolute fixed-current covariance to vanish.
Its positive sign is favorable for the desired upper inequality.
QCA removes both these cyclic classes from the previous exceptional
event and identifies the remaining unfavorable parity covariance.
All support-class statements are finite-volume; no global graph
event is passed through weak convergence without a bound.

### C. Direct local current comparison pays a source-cluster cost

[QSI2--QSI17](../work/quartic-source-cluster-intrusion.md) defines
\[
 \Delta_F(x,y)=\frac1{G(x,y)}
 \sum_{\{a,b\}\in F}\beta
       [G(x,a)G(y,b)+G(x,b)G(y,a)].
 \tag{S10.6}
\]
For \(z\in[0,1]^F\), the exact generating-function ratio is
\[
 P_{xy,F}(z)=P_{0,F}(z)\frac{G_{J^z}(x,y)}{G_J(x,y)}.
 \tag{S10.7}
\]
Finite-coupling GKS and the physical four-point Wick inequality
bound the generating-function difference by \(\Delta_F\).
QEC's uniform exponential degree moments and a finite polynomial
coefficient estimate then give
\[
 \|\mathsf P^{xy}|_F-\mathsf P^0|_F\|_{\rm TV}
       \le C_{g,F,\vartheta}\min(1,\Delta_F)^\vartheta,
                     \qquad 0<\vartheta<1.
 \tag{S10.8}
\]
All fixed exponential count weights are also paid. The number of
observed edges stays fixed.

Conditional on the incident counts, the local radial density is the
same product \(r_v^{d_v(n)}\rho_g^+/M_{d_v(n)}\) in both laws if
the sources are outside the observed vertices. The subsequent
local FK sprinkling is the same kernel as well. This gives the
joint local current/amplitude/FK version of S10.8.

If C is the entire FK source cluster, then, for fixed \(m<L\),
\[
 \nu^{xy}(C\cap B_m\ne\varnothing)
 \le\alpha_m(L)+C_{g,L,\vartheta}
                    \min(1,\Delta_{D(B_L)}(x,y))^\vartheta.
 \tag{S10.9}
\]
The first term is the ordinary critical local FK arm probability.
The entire cluster, including sprinkled edges, is included.
On the actual MMS cone the local endpoint ratio is at most one,
so \(\Delta_F=O_F(r^{-1})\), uniformly in the other arbitrarily
remote endpoint. Taking L and then r pays the previously open
selected-endpoint intrusion estimate.

QEC's exact suppressed complement then yields TV independence of
the local current from the entire revealed source-cluster record,
with error \(\epsilon_F(n)+\alpha_{n+1}(L)+C\Delta^\vartheta\).
The order is n, then L, then the source separation. This does not
identify all remote current edges with that cluster record.

### D. Spectral interpolation extends the geometry and the defect family

[AS3--AS17](../work/annular-source-decoupling.md) uses only the
positive axial spectral representation, MMS, and the critical
bounds \(c(1+n)^{-2}\le q(n)\le C(1+n)^{-1}\).
For \(0<t_0<s,t<\ell\), log-convexity gives
\[
 \frac{q(s)q(t)}{q(\ell)}
 \le q(t_0)^{2-\gamma}q(\ell)^{\gamma-1},
 \qquad
 \gamma=\frac{s+t-2t_0}{\ell-t_0}.
 \tag{S10.10}
\]
Use \(s=r-L,t=R-L,\ell=3(r+R),t_0=\epsilon r\), where r and R
are the smaller and larger source radii. At comparable radii,
the exponent tends to \(1/3\) as the fixed anchor epsilon decreases.
This pays the two numerator correlations together and proves
\[
 \Delta_F(x,y)\le C r^{-\eta}
 \quad\begin{cases}
 \eta<1/3,&R\le Ar,\ A<\infty\text{ fixed},\\
 \eta<1-2b/3,&R\le r^b,\ 1<b<3/2.
 \end{cases}
 \tag{S10.11}
\]
The second line also uses a one-ratio spectral interpolation.
No angular cone or regular-scale premise remains in these two
endpoint ranges. The same exponents, with reserve chosen in advance,
hold for local current/amplitude/FK TV. Source-cluster avoidance
and full-cluster record decoupling follow qualitatively from S10.9.
Their one-arm/complement moduli have no claimed power rate.

Local radial quadratic exponential moments upgrade S10.8 to
exponentially weighted joint current/radial TV. For
\[
 B_{z,s}(\phi)=
 \sum_{\{a,b\}\in F}\beta(z_{ab}-1)\phi_a\phi_b
                          +\sum_{v\in W}s_v\phi_v^2,
 \tag{S10.12}
\]
the exact current weight is
\(\prod z_e^{n_e}\exp(\sum s_vr_v^2)\).
Thus, uniformly on every fixed complex compact parameter set,
\[
 \frac{\langle\phi_x\phi_y e^{B_{z,s}}\rangle}{G(x,y)}
          -\langle e^{B_{z,s}}\rangle
                      =O(\min(1,\Delta_{D(W)})^\vartheta).
 \tag{S10.13}
\]
Every fixed derivative has the same bound. On compact real sets
\(z\ge0\), the positive local normalizer is uniformly bounded
below, so the two-point function under the complete finite defect
satisfies \(G^{z,s}(x,y)/G(x,y)=1+O(\Delta^\vartheta)\).
Coupling increases, deletion, and either sign of local quadratic
mass changes are included. The extension beyond decreasing
couplings uses the weighted local law, not an invalid monotonicity
argument. No statement for arbitrary signed physical-spin events
or growing observation windows is inferred.

## Ninth-batch baseline

The following results retain their original scopes. CM adopts the
new CC input to advance the complete mark problem; QCA pays cyclic
classes; QSI and AS pay intrusion on explicit endpoint families.
AF's finite mixed-score magnetic source and counterterm remain a
separate completed constraint on nonlinear contact closure.

| Ninth-batch note | Result retained | Essential scope |
| --- | --- | --- |
| [Complete mean color projection](../work/full-mean-color-projection.md) | Exact full-mean color budget, all-order representatives, and full-field/source comparison | Deterministic test weights; complete cluster marks still require scalar matching |
| [Quartic splitting covariance](../work/quartic-splitting-covariance.md) | Replica covariance, unit bridges, quantitative bridge contraction, and forest association | Cyclic/bridge-scarcity geometry at criticality remains unpaid |
| [Compressed quartic exploration](../work/quartic-exploration-compression.md) | Conditional degree tails, averaged arm estimate, suppressed source-cluster complement, and local recovery | Ninth-batch baseline; QSI/AS now pay intrusion on specified endpoint families |
| [Mixed affine score crossover](../work/affine-score-magnetic-crossover.md) | Exact finite action, generated magnetic source, complete source transport, mixed cumulants, and exact counterterm | Actual fixed-g law; no magnetic non-Gaussianity or general retained even-response bound |

## Ninth-batch results and their model boundaries

### A. All hardening orders fit in one exact color/noise budget

[FC12--FC25](../work/full-mean-color-projection.md) uses the actual
joint amplitude/FK/color law. Put
\(m_x=E[\phi_x\mid s]\),
\(Z_x=s_xE[r_x\mid\omega]\),
\(A_x=P_1m_x\), and \(\widetilde m_x=E[A_x\mid s]\), where
\(P_1\) is the conditional first-color projection. For deterministic
weights w, let \(Q(w)=E\operatorname{Var}(\phi_w\mid s)\) and
\(Q_K(w)=E\operatorname{Var}(\phi_w\mid\omega,s)\).
The exact orthogonal identity is
\[
 Q(w)=Q_K(w)+\|Z_w-A_w\|_2^2+\|m_w-A_w\|_2^2.
 \tag{S9.1}
\]
Session 7's full conditional-noise theorem bounds this single budget
by \(C g^{-1}\|w\|_2^2\). Its moment version and the conditional
Rademacher projection inequality give, for all fixed finite p,
\[
 \|Y_w-Y'_w\|_p\le C_p g^{-1/2}\|w\|_2,
 \quad Y,Y'\in\{\phi,m,Z,A,\widetilde m\}.
 \tag{S9.2}
\]
At the actual sign bump variance, PC's
\(\chi_{\rm eff}(w_R)\ge c_gR^{4/3}\) makes the normalized error
\(O(g^{-1/2}R^{-2/3})\). This absorbs every higher-color component
of the complete conditional mean; no finite hardening jet was
substituted for m. FC also supplies the corresponding full-field
\(H_{-4}\) and bounded-source comparisons.

The geometric marks of A are bounded by the summed oscillations of
the exact quasilocal m. Truncating m to a neighborhood of radius
\(\ell\) costs \(O(e^{-\kappa\ell})\) after normalization, in
addition to the conditional-noise cost. This is not a worst-boundary
finite-halo theorem: the cluster partition can use paths outside the
neighborhood. A local isolated-cluster witness shows the removed
higher-color part is nonzero, with one-site squared norm
\(\Theta(g^{-4})\) for sufficiently large g.

All five representatives have the same exact spin response
coefficient \(c_w\). Up to \(O((g\chi_{\rm eff})^{-1})\) in their
normalized determinants, the scalar problem is exactly
\[
 \frac{
 E\sum_C[W_C(w)-c_wM_C(w)]^2}
 {E\sum_CM_C(w)^2},\qquad
 W_C(w)=\sum_{x\in C}w_xE[r_x\mid\omega],
 \quad M_C(w)=\sum_{x\in C}w_x.
 \tag{S9.3}
\]
Its vanishing and a common source-independent limit of \(c_w\)
remain open. The norm bounds are for deterministic test weights;
they do not imply conditional covariance control for weights chosen
from the random clusters.

### B. Corrected current covariance has an exact geometric remainder

[QSC2--QSC13](../work/quartic-splitting-covariance.md) replaces the
failed simultaneous-augmentation event by
\[
 T_{uv}(N)=\frac{W_{(x+u+v+y,u+v)}(N)}
                    {W_{(x+y,0)}(N)},\qquad
 ET_{uv}=\frac{G(u,v)\langle\phi_x\phi_u\phi_v\phi_y\rangle}
                     {G(x,y)}.
 \tag{S9.4}
\]
An orthogonal rotation of the two scalar replicas gives a positive
fixed-N measure \(\Pi_N\), with source-parity constrained edge
counts and explicitly specified quartic amplitude factors. For
\(B_z=(a_z^2-b_z^2)/2\),
\[
 T_{uv}-Y_uY_v=\operatorname{Cov}_{\Pi_N}(B_u,B_v).
 \tag{S9.5}
\]
A unit-current bridge fixes its rotated count, so this covariance
vanishes exactly across the bridge. With degree at most D at u,v
and the endpoints of b separating support bridges,
\[
 |T_{uv}-Y_uY_v|\le4L_D^2\theta_D^{b-1},
 \qquad 0\le\theta_D<1.
 \tag{S9.6}
\]
The constants are explicit finite mixed-moment ratios. Arbitrary
cyclic blocks may lie between the selected bridges.

On a forest, parity fixes each edge count's parity separately.
Log-convex one-site moments give a lattice FKG inequality for the
resulting product of count chains; the conditional \(B\)-means are
increasing. Hence \(Y_uY_v\le T_{uv}\) on every forest support.
On a theta graph, the admissible parity configurations are not a
sublattice, so this elementary proof does not pass through cycles.
That example is not a counterexample to the desired inequality.

After averaging, the physical Wick kernel is paid and the remaining
error is a source-connected double-connection or bridge-scarcity
probability with explicit Hölder weights. AQS moments pay a degree
cap on a deterministic region. A critical estimate making the
geometric error small after annular normalization is still missing.
The bridge identities are finite-volume statements; no global
bridge event is passed through weak convergence without a bound.

### C. Hidden count costs can be compressed; source-cluster intrusion remains

[QEC4--QEC23](../work/quartic-exploration-compression.md) reveals only
parities along the admissible greedy source trail. The exact amplitude
density uses \(\cosh(\beta r_xr_y)\) on tested even edges and
\(\sinh(\beta r_xr_y)\) on tested odd edges, and the untested
Ising partition function. This averages the full-count biased
residual rather than replacing its counts by minimal values.

Source parity bounds each local insertion by six. A radial
integration-by-parts inequality consequently gives
\[
 \sup_{x,y,v,\mathfrak p}
 E^{xy}[e^{t d_v(n)}\mid\mathfrak p]\le e^{\Lambda_*(t)}
 \quad(t\ge0),
 \tag{S9.7}
\]
with explicit finite \(\Lambda_*\) independent of the terminal
parity history and its length. The resulting degree tail is
\(Ce^{-c k\log(2+k)}\). Because the estimate holds conditionally
on the parity history, it also pays a maximum over the adaptively
tested vertex set D. The residual arm estimate is
\[
 P^{xy}(\text{untested arm})
 \le P^{xy}(|D|>m)+e^{K_{\rm par}m}\sqrt{\alpha_n(R)}.
 \tag{S9.8}
\]
Thus hidden count magnitudes are paid; the tested geometry still
has a length cost.

QEC24--QEC32 instead reveals the entire FK source cluster, its
amplitudes, and its internal currents. Closed boundary bonds force
crossing current zero. The complement is exactly a sourceless
quartic current/FK law with suppressing radial penalties
\(h_v=\beta\sum_{u\in C,u\sim v}r_u\ge0\). Its conditional arm
probability is at most the unmodified critical FK arm probability,
uniformly in the revealed cluster and amplitudes.

For every fixed local edge set F,
\[
 \varepsilon_F(R)=
 \sup_{\substack{U\supseteq B_R,\ h\ge0\\h|_{B_R}=0}}
 \|\mathsf P^0_{U,h}|_F-\mathsf P^0_{\rm crit}|_F\|_{\rm TV}
 \longrightarrow0.
 \tag{S9.9}
\]
Moment sandwiches and local quadratic exponential integrability
prove this uniformly, even for unbounded exterior penalties.
Consequently the actual sourced current decouples on the event
that its entire FK source cluster avoids \(B_{R+1}\). The total
local error is bounded by \(\varepsilon_F(R)\) plus that cluster's
intrusion probability. The elementary available intrusion estimate
still divides by \(G(x,y)\); it is not endpoint-uniform.
Avoidance by the raw source path alone does not pay this cost.

### D. Two individually invisible finite score actions generate magnetism

[AF1--AF32](../work/affine-score-magnetic-crossover.md) uses the
actual fixed-g field and its variance normalization
\(c_a=\operatorname{Var}(\sum f_0(ax)\phi_x)^{-1/2}\). Let
\[
 U_x=\partial_xH,\qquad T_x=\phi_x\partial_xH-1,\qquad
 \epsilon_a=\sqrt{c_a},\qquad
 U_a=\epsilon_a\sum_xh(ax)U_x,\quad
 T_a=\epsilon_a\sum_xk(ax)T_x.
 \tag{S9.10}
\]
The actual variance bounds give
\(c'_ga^{5/2}\le c_a\le C'_ga^{13/6}\) and
\(\eta_a=c_aa^{-2}=O(a^{1/6})\).
For \(u=p\epsilon_a h\), \(v=q\epsilon_a k\), the exact affine map
\[
 \phi_x=(1-4v_x)^{-1/4}\psi_x+\frac{u_x}{1-4v_x}
 \tag{S9.11}
\]
restores the original quartic coefficient and cancels every cubic
term in the tilted action. Its remaining centered quadratic
action has \(L^p\) size \(O_p(\eta_a)\). A two-sided quadratic
Laplace lemma includes both onsite and nearest-neighbor coefficients;
the negative tilt explicitly retains the ferromagnetic bond budget.

The remaining linear action equals
\[
 (8g+12\beta_c)pq\,\Phi_a^\phi(hk)+O_{L^p}(\epsilon_a+a^2).
 \tag{S9.12}
\]
The exact scalar action has quadratic part
\(\frac12(p^2\operatorname{Var}U_a+
q^2\operatorname{Var}T_a)\) and a vanishing higher-order error.
Uniformly on bounded complex p,q sets, for sufficiently small a,
\[
 e^{-\frac12(p^2\operatorname{Var}U_a+q^2\operatorname{Var}T_a)}
 E e^{pU_a+qT_a}
 =
 E e^{(8g+12\beta_c)pq\,\Phi_a^\phi(hk)}
 +O(\eta_a).
 \tag{S9.13}
\]
This is an eventual bounded-parameter analytic statement, not a
claim of an entire dilation-score MGF at fixed mesh.

The affine change of the actual physical field and its own signs
is paid, including sign crossings. For each bounded real p,q the
same source-independent map compares the complete bounded-source
experiments with TV \(O(\eta_a)\) and symmetric KL \(O(\eta_a^2)\).
Direct generating functions and every fixed source derivative have
error \(O(\eta_a)\). Pure additive or pure dilation actions therefore
leave those experiments unchanged asymptotically. If \(hk=f_0\)
and pq is positive, their sum gives a bump mean bounded away from
zero. Pure dilation also preserves every sign under its map,
giving convergence of the full microscopic sign marginal.

Writing \(\Gamma_g=8g+12\beta_c\), the mixed cumulant transfer is
\[
 \kappa(U_a^{[n]},T_a^{[n]})
 =n!\Gamma_g^n\kappa_n(\Phi_a^\phi(hk))+O_n(\eta_a),
 \qquad n\ge2.
 \tag{S9.14}
\]
For \(hk=f_0\), the (2,2) mixed score cumulant tends to
\(2\Gamma_g^2>0\). Magnetic fourth-cumulant information occurs
instead at mixed order (4,4), and remains unproved.

AF45--AF47 gives the exact linear counterterm
\(\sum_x(\ell_x/\lambda_x)\phi_x\) that cancels the residual
magnetic action under the affine map. It restores the original
source experiments at the same rates. Its leading field is the
nonvanishing source in S9.12 and cannot be discarded as a
microscopic higher-order term. Meanwhile the original microscopic
score-tilted laws separate in TV, with both relative entropies
equal to one-half the diverging score variance up to \(O(1)\).
This provides a concrete finite-action closure constraint, not
a general retained thermal-response theorem.

## Eighth-batch baseline

The following results remain valid at their stated scopes. FC
extends the finite six-neighbor color reduction to the complete
mean, QSC treats particular current geometries, QEC pays compressed
histories and whole-cluster complements, and AF extends pure
additive transport to mixed affine actions.

| Eighth-batch note | Result retained | Essential scope |
| --- | --- | --- |
| [Common quartic splitting variables](../work/augmented-quartic-splitting.md) | Mean-proportional moments, globally uniform degrees, total-current density, and exact two-mark discrepancy | Spatial covariance decay and local-IIC uniqueness remain open |
| [Quartic path-bias control](../work/quartic-path-bias-control.md) | Admissible exploration, finite-defect arm cost, and remote histories forcing a residual branch | No history-uniform nonpercolating envelope; averaged control still needed |
| [Six-neighbor color correction](../work/six-neighbor-projection.md) | Distinct-cluster connection bound and a vanishing, nonzero actual-sign correction | Finite-record baseline; FC now retains all hardening orders |
| [Moderate quartic score transport](../work/moderate-quartic-score-transport.md) | Exact translation, two-sided quadratic Laplace bound, complete source transport despite microscopic separation | Boundary even field explicit; no magnetic scalar projection or conformal conclusion |

## Eighth-batch results and their model boundaries

### A. Common raw-current variables and uniform moments

[AQS5--AQS18](../work/augmented-quartic-splitting.md) places all
Rao--Blackwellized splitting variables \(X_u\) on the single pair
\(\mathsf P^{xy}\otimes\mathsf P^0\). Switching with a function of the
total degree, rather than the color degree, gives
\[
 E X_u=a_{xy}(u),\qquad E X_u^p\le C_{g,p}a_{xy}(u),\qquad
 E X_uX_v\le C_g\min\{a_{xy}(u),a_{xy}(v)\},
 \quad a_{xy}(u)=\frac{G(x,u)G(u,y)}{G(x,y)}.
 \tag{S8.1}
\]
Jensen then proves \(a_{xy}(u)\le B_g\). Inserting this into the
QCP multiplicity bound removes its distance-dependent Harnack factor:
every local degree moment is bounded uniformly in both source
locations and the observed vertex.

Conditioning further on \(N=n_1+n_2\) gives the exact identity
\[
 Y_u=E[X_u\mid N]
    =a_{xy}(u)\frac{d\mu_{\mathrm{split},u}}{d\mu_{\mathrm{original}}},
 \qquad \int Y_u^2\,d\mu_{\mathrm{original}}\le B_ga_{xy}(u).
 \tag{S8.2}
\]
The cylinder-function \(L^2\) bound passes to the actual infinite
total-current laws without passing a nonlocal tangle event through
weak convergence. The variance of a normalized average of these
densities is exactly the chi-square divergence of the corresponding
mixture. No estimate making that divergence small is yet proved.

On a four-vertex source path, separately averaged one-site
augmentations have product \(M_2^2\). The canonical simultaneous
six-source event, with both designated marks joined to the remote
source, has compensated weight \((3M_2^2-M_4)/2\). Their difference is
\[
 \frac{M_4-M_2^2}{2}>0 .
 \tag{S8.3}
\]
It persists after inserting arbitrary degree-two path vertices.
This disproves that particular product identification and ordinary
source-deletion consistency. It does not exclude other augmentations
or direct estimates of the raw/total-current covariance.

### B. The revealed moment cost is explicit and cannot be uniform

[PB11--PB22](../work/quartic-path-bias-control.md) defines a greedy
odd-edge trail revealing complete edge counts, including skipped
even counts. It terminates almost surely for fixed sources in the
actual critical law. For a terminal history \((F,k)\),
\[
 \mathcal L(n_{E\setminus F}\mid F,k)=\mathsf P_{E\setminus F}^{2b},
 \qquad 2b=\delta_x+\delta_y+d_F(k),\qquad
 \sum_vb_v=1+\sum_{e\in F}k_e .
 \tag{S8.4}
\]
The residual uses the original quartic moments with these actual
insertions. Its density relative to the deleted-graph sourceless
law has an explicit \(L^2\) bound \(C(b)\). At bounded local
increments, \(C(b)\le L^{|\operatorname{supp}b|}\). Amplitude/FK
monotonicity under edge deletion then gives
\[
 P(\text{residual arm from }B_n\text{ to }B_R^c\mid F,k)
   \le \min\{1,C(b)\sqrt{\alpha_n(R)}\},
 \qquad \alpha_n(R)\longrightarrow0 .
 \tag{S8.5}
\]
Every path in this event uses unrevealed edges only.

PB23--PB34 constructs strictly positive-probability histories of one
fixed exploration whose whole source trail lies outside \(B_R\),
yet whose untouched branch to the origin is occupied with probability
arbitrarily close to one. A finite chain calculation supplies explicit
one-dimensional integral bounds. Consequently a single bond law
dominating all histories and source placements would have every edge
open almost surely. This rules out every fixed nonpercolating
replacement, not just the ordinary sourceless law.

It does not rule out discarding rare high-count histories with a
quantified loss, averaging the defect budget, or a different tangled
exploration. Whole-cluster FK revelation is a separate operation:
its closed boundary produces the suppressing radial penalties used
in the next result.

### C. The higher-color part of the six-neighbor record vanishes

[SN8--SN18](../work/six-neighbor-projection.md) keeps the amplitudes
and closed boundary of each fully revealed FK cluster. The complement
is exactly a free annealed quartic FK law with nonnegative penalties
\(h_x|\phi_x|\). Absolute-value FKG and free-domain enlargement show
that these penalties suppress connection events. Sequential
revelation therefore proves
\[
 P(a_i\leftrightarrow b_i\ \forall i,\
          C(a_i)\text{ distinct})
       \le\prod_i G_s(a_i,b_i).
 \tag{S8.6}
\]
The infinite-volume cluster partition and fair-color passages are
paid using critical nonpercolation. This is a distinct-cluster
inequality, not a BK assertion for arbitrary disjoint events.

For NC's actual six-neighbor record \(R_x=\mathfrak r(\sum_{y\sim x}s_y)\),
let \(A_x\) be its conditional first-color projection. The residual
\(H_x=R_x-A_x\) has color degrees three and five and is exactly
orthogonal to every spin. Their covariance bounds are respectively
\(C_g(1+|x-y|)^{-3}\) and \(C_g(1+|x-y|)^{-5}\). Hence
\[
 \frac{\|H_{w_R}\|_2^2}{V_R}
       \le C_{g,f}\frac{\log(2+R)}{\chi_{\rm eff}(w_R)}
       \le C_{g,f}R^{-4/3}\log(2+R).
 \tag{S8.7}
\]
The actual-sign record \(h_x=E[H_x\mid s]\) is bounded, odd,
nonzero, and spin-orthogonal, and obeys the same source bound.
All fixed moments vanish after normalization. Bounded real source
log-normalizers and symmetric KL have error
\(O(R^{-2/3}\sqrt{\log R})\).

SN35--SN37 decomposes the scalar susceptibility determinant exactly.
Its remaining first-color term is
\(\mathbb E\sum_C[a_C(w)-r_wM_C(w)]^2/
\mathbb E\sum_CM_C(w)^2\). Neither vanishing of this term nor a
common limit of \(r_w\) is proved in SN. That eighth-batch treatment
retained a complete \(O(g^{-3})\) hardening remainder. FC now places
that remainder, with every other order, inside the exact complete
cluster-mark problem S9.3.

### D. Exact continuous-score transport beyond the noise scale

[MS7--MS17](../work/moderate-quartic-score-transport.md) proves a
two-sided centered quadratic Laplace bound. Its negative side uses
the actual negatively mass-tilted quartic law, GKS monotonicity,
and the repeated-site Lebowitz bound. Thus it does not infer
negative-tail control from a positive exponential estimate alone.

For \(A_\delta=4gR_\delta\), \(P_{\delta,t}\propto e^{tA_\delta}\mu\),
and \(T_{t\delta}\phi=\phi+t\delta\), the exact identities are
\[
 \begin{split}
 T_{-t\delta\#}P_{\delta,t}&=\mu^{t^2Q_\delta+t^3L_\delta},\\
 e^{-t^2\operatorname{Var}(A_\delta)/2}Ee^{tA_\delta}
   &=e^{3gt^4\sum_x\delta_x^4}Ee^{t^2Q_\delta+t^3L_\delta},\\
 Q_\delta&=6g\sum_x\delta_x^2(\phi_x^2-m_2),\qquad
 L_\delta=8g\sum_x\delta_x^3\phi_x .
 \end{split}
 \tag{S8.8}
\]
They also give the positive exact score cumulant
\(\kappa_4(A_\delta)=72g\sum\delta_x^4+12\operatorname{Var}(Q_\delta)\).
This is not a magnetic non-Gaussianity lower bound.

At actual bounded bump variance, \(\delta_x=a^\kappa h(ax)\) with
\(1<\kappa<3/2\) gives error budgets
\[
 \eta_a=O_g(a^{2\kappa-2}),\qquad
 B_a=O_g(Da^{\kappa-5/6}).
 \tag{S8.9}
\]
Here \(\eta_a\) controls the translated residual action, while
\(B_a\) pays physical translation and the actual sign-flip count.
MS28 compares complete bounded physical/sign source experiments
using the same source-independent translations, with TV
\(O(\eta_a+B_a)\) and symmetric KL \(O((\eta_a+B_a)^2)\).
The direct slow-field generating functions and every fixed mixed
source derivative have error \(O(\eta_a+B_a)\).

For fixed nonzero t the untransported microscopic laws instead obey
\[
 \|P_{\delta_a,t}-\mu\|_{\rm TV}
       \ge1-C_{g,h,t}a^{3-2\kappa},\qquad
 D(P_{\delta_a,t}\Vert\mu),D(\mu\Vert P_{\delta_a,t})
       =\tfrac12t^2\sigma_a^2+o(1),\
 \sigma_a^2\asymp a^{2\kappa-3}.
 \tag{S8.10}
\]
A separating score statistic proves the TV assertion directly.

At coefficient a the translated action retains
\(6ga^2\sum h(ax)^2(\phi_x^2-m_2)\), with a small fixed t radius
and slow-source error \(O(a^{1/6})\). It vanishes under the additional
target-power M0 premise \(1/2<\Delta<1\), which also allows every
fixed t interval. Session 9's [MT](../../critical-3d-ising-conformal-limit-phase-2-session-9/work/moderate-contact-tilts.md)
already proves the analogous one-parity bounded-Ising phenomenon;
its concurrent [NA](../../critical-3d-ising-conformal-limit-phase-2-session-9/work/nonlinear-contact-actions.md)
extends that method to fixed nonlinear contacts and scalar translations.
The present contribution is the actual continuous, both-parity additive
transport. MS39--MS40 also improves the fixed-g
noise-only generating-function remainder to \(O(a^2)\).
No magnetic scalar matching or general even-action closure follows.

## Seventh-batch baseline

These completed dependencies retain their original scope. The new
AQS/PB/SN results above advance the specific gaps identified in this
baseline; unchanged proofs are not re-audited.

| Seventh-batch note | Result | Essential scope |
| --- | --- | --- |
| [Uniform resolvent projection](../work/uniform-resolvent-projection.md) | Lipschitz critical curve; uniform critical no-arm, current IIC/mixing, continuous coefficients and full-field projection | Own-model reference variance; arbitrary parameter paths; no cross-model continuum identification |
| [Actual quartic currents](../work/quartic-current-projection.md) | Degree moments, subsequential IIC, positive sign/physical comparison, sourceless nonpercolation and exact source/path obstructions | Unique IIC and two-end mixing remain unproved |
| [Static nullity and Poisson cost](../work/block-projection-closure.md) | \(R^{4/3}\) actual-sign susceptibility and a null gradient with specific Poisson energy at least \(c_gR^{2/3}\) | Excludes a uniformly cheap exact corrector; does not refute OP49 or the correctly renormalized scalar certificate |
| [Continuous score and cubic sources](../work/continuous-score-source-flow.md) | Entire score bounds, whole cubic-source KL/TV comparison, positive fixed-g white noise, and paid sign-face derivatives | Actual quartic contact sector; no Gaussian magnetic-field theorem |

## Seventh-batch results and their model boundaries

### A. Uniformity is now paid for the compact resolvent family

[UP6--UP10](../work/uniform-resolvent-projection.md) bounds the complete
walk interaction in the WE connected-support norm, applies the comparison
on fresh auxiliary boxes, and identifies their actual free limits. It
proves
\[
 |\beta_R(\tau)-\beta_R(\sigma)|\le C|\tau-\sigma|,
 \qquad 0\le\tau,\sigma\le\tau_0 .
 \tag{S7.1}
\]
Critical uniqueness then gives weak continuity of the critical spin
states. The FK fixed-box arm event requires a long-edge truncation before
it is continuous in the parameter. Compactness and critical
nonpercolation consequently give uniform no-arm decay.

Tracking SO with those uniform inputs gives uniform local current IIC
convergence and two-end mixing. The good radii may depend on the model,
but their finite enclosing interval is common. An exact finite-edge
current-removal identity pays current-law continuity in total variation.
The coefficients \(\ell_\tau(O)\) are jointly continuous on compact
families in the summed-oscillation norm, and
\[
 \sup_{\tau\in[0,\tau_0]}\sup_{O\in\mathcal K}
 \|\mathcal O^O_{a,\tau}-\ell_\tau(O)\Phi^s_{a,\tau}\|_{L^p(\mathcal H^*)}
                       \longrightarrow0 .
 \tag{S7.2}
\]
The normalizer is each critical model's own bump variance; the suprema
are outside the expectation. UP40 gives the corresponding uniform
physical/sign/label matching along every \(\tau(a)\), including zero.
No common continuum prior, quantitative projection rate, or fixed
pure-power normalization is deduced.

### B. Actual quartic currents: compactness is paid, mixing is not

[QCP4--QCP18](../work/quartic-current-projection.md) derives a
multiplicity-source Wick bound directly from GPPS, then local
two-point comparison and endpoint degree moments. These give
thermodynamic local current laws and subsequential two-source IIC laws.
In each such limit the source lies in an infinite tangled component.
The bounded endpoint mark cannot lose all its mass at large degrees:
\[
 c_g\le
 \frac{\langle s_0\phi_x\rangle}{\langle\phi_0\phi_x\rangle}
 \le C_g,\qquad
 c_g\le
 \frac{\langle s_0s_x\rangle}{\langle\phi_0\phi_x\rangle}
 \le C_g,
 \tag{S7.3}
\]
with \(c_g>0\). These constants depend on
the fixed model; no common asymptotic ratio is asserted.

Conditioning on amplitudes and sprinkling the sourceless current
produces the actual annealed sign FK field. Its joint spin/bond law is
mixing and has finite energy; uniqueness of an infinite cluster would
contradict its symmetric joint ergodicity. Thus the critical sourceless
raw current has no infinite cluster.

The two missing parts are now exact. At a splitting site u, GPPS uses
sources \(0x+2u\), with normalizer
\(\langle\phi_0\phi_u^2\phi_x\rangle\). QCP28 compensates back to
\(0x\) with the colour-degree weight \(M_{d_u+2}/M_{d_u}\), while
retaining the augmented tangle kernel. AQS now supplies the common
raw-current variables and uniform moment bounds; the needed spatial
covariance decay remains open.

Separately, after revealing the two source-path edges of a three-edge
star, an untouched branch has weights
\(\beta^kM_{k+2}M_k/k!\), rather than
\(\beta^kM_k^2/k!\). The strictly increasing moment ratio makes that
residual law stochastically larger than the ordinary sourceless branch.
Unconditioned nonpercolation alone therefore does not pay the explored
residual. No impossibility claim is made for a different controlled
tangle exploration.

### C. A statically null observable can have a large Poisson cost

[PC7--PC9](../work/block-projection-closure.md) applies the Duminil-Copin--
Panis lower bound to the physical quartic model and then the established
physical/sign variance comparison. For a nonnegative macroscopic bump
\(w_R=f(\cdot/R)\), it gives
\[
 \chi_{\rm eff}^{s}(w_R)
  =\frac{\operatorname{Var}S_{w_R}}{\|w_R\|_2^2}
                         \ge c_{g,f}R^{4/3}.
 \tag{S7.4}
\]
This is a bound without an assumed exponent. For the actual local
gradient \(D_j=s_{e_j}-s_0\), finite Dirichlet Green witnesses in the
heatbath variational formula give
\[
 \sum_j\mathfrak P((D_j)_w)
 \ge\frac{\operatorname{Var}(S_w)^2}
           {\kappa\langle w,(6-\operatorname{Adj})^{-1}w\rangle},
 \qquad \kappa=E\operatorname{Var}(s_0\mid s_{\ne0}).
 \tag{S7.5}
\]
Cubic-symmetric bumps and the spatial Green cost \(O(R^5)\) imply
\(\mathfrak P((D_j)_{w_R})/\|w_R\|_2^2\ge c_gR^{2/3}\).
Yet summation by parts gives a variance-normalized static error
\(O(R^{-1})\). Hence there is no exact translation-covariant heatbath
corrector for this record with finite summed oscillation.
Scale-dependent approximate correctors and OP49 remain possible.

For existing block contacts, S7.4 improves the sufficient budget from
\(r^3=o(R)\) to \(r^3=o(R^{4/3})\). It does not bound the worst-case
boundary sensitivity of the actual nonlinear predictor. The vector
gradient obstruction does not establish an obstruction for a
cubic-symmetric scalar remainder.

During publication, session 7 added the sharper [second-order
conditional-mean reduction][NC]. It retains scalar, Laplacian,
bi-Laplacian, a nonlinear heatbath contact, an explicit six-neighbor
record, and the complete \(O(g^{-3})\) remainder. Its positive-response
bound rules out the block certificate for its particular explicit
coefficient \(z_g^{(2)}\). The correctly renormalized coefficient
remains open: its selected response limit, susceptibility determinant,
and full remainder are still unbounded. PC records this concurrent
frontier without changing its Poisson theorem.

### D. Fixed-g score noise and nonlinear cubic experiments

[CS8--CS20](../work/continuous-score-source-flow.md) improves the score
moment growth from EM to \(O_g(p^{3/4}\|w\|_2)\), paying every fixed real
exponential uniformly in volume and on punctured graphs. For
\(R_x=\phi_x^3-\phi_x-(4g)^{-1}\sum_yJ_{xy}\phi_y\), the inherited
exact identity becomes a whole-source experiment comparison:
\[
 D_{\rm sym}\!\left(
  P^{\sum_xw_x\phi_x^3},
  P^{X_{\,w+Jw/(4g)}}\right)\le C_{g,D,r}\rho_a,\qquad
 w_x=c_af(ax),\quad \rho_a=c_a^2a^{-3}.
 \tag{S7.6}
\]
Log-normalizer error is also \(O_g(\rho_a)\), and TV is
\(O_g(\sqrt{\rho_a})\), uniformly on fixed weighted source balls.
Replacing the exact filter by \(1+3\beta/(2g)\) costs an additional
\(O_g(d_a^2a^4)\) in symmetric KL, with the smooth spatial difference
explicitly retained.

The GS squared-correlation bound makes the score's random Stein
matrix self-average at rate \(O_g(a)\). The noise
\(\mathcal N_a(f)=\sqrt{2g}\,a^{3/2}\sum_xf(ax)R_x\) has intensity
\[
 \gamma_g=\frac{3E\phi_0^2-1}{2}
                        -\frac{3\beta_c(g)}{4g}>0 .
 \tag{S7.7}
\]
Strict positivity comes from the conditional cubic variance left
after optimizing over every linear term on one lattice parity.

Differentiating an actual sign source gives
\(2\sinh(w_x)\delta_0(\phi_x)\). CS30--CS32 use the exact face density,
punctured quartic law, and local correction to the score; they do not
drop that derivative. This yields full complex generating-function
factorization, jointly with the physical and actual sign fields,
with error
\[
 O_g(a+\sqrt{\rho_a}).
 \tag{S7.8}
\]
At actual variance normalization S7.4 gives \(\rho_a=O_g(a^{4/3})\).
The noise converges on all real meshes as a random tempered
distribution and is independent of every joint subsequential
physical/sign limit. The physical/sign pair itself is not identified
or proved unique. This is the fixed-g continuation missing from EM,
and the unbounded/sign-face extension beyond CN's bounded Ising
contacts.

The sixth-batch results below remain valid with their original scope;
UP now supplies the compact-family uniformity that SO alone lacked.

## 1. Sixth-batch baseline: fixed-strength resolvent projection

### The model remains explicit

Session 7's [reflection-positive-pair-family.md][RP] constructs
\[
 C=(I-q_\tau A)^{-1},\qquad
 q_\tau=\frac{\beta_I\tau}{8(1-3\tau/8)},\qquad
 \lambda_\tau=\frac{1-3\tau/8}{q_\tau},
 \qquad
 j_{xy}=\beta_R(\tau)\lambda_\tau C_{xy}\quad(x\ne y),
 \tag{S6.1}
\]
where A is NN adjacency and \(\beta_R(\tau)\) is that pair family's
own critical temperature coordinate. The interaction has a positive
NN backbone and an exponential tail. The new note adopts RP's
critical continuity, MMS inequalities, positive transfer spectra,
and sliding-infrared input with their existing author-proof status.

Panis's stated three-dimensional current theorem concerns NN Ising.
SO does not cite it as a theorem for S6.1. It derives the required
single-current extension, retaining the infinite pair tail.

The general-pair finite-size criterion first gives
\(G_R(x)\ge c(1+|x|)^{-2}\). Together with the inherited upper and
sliding bounds and the transfer-spectrum gradient estimate, this
produces arbitrarily many separated regular scales. The switching
concentration calculation then uses graph identities and these
covariance properties.

The geometric step needs an actual change: a long backbone edge can
skip a lattice boundary. Decomposition at the first entry edge pays
\[
 P^{uy}(\Gamma\cap B_r\ne\varnothing)
 \le C(1+r)^2/m+C(1+r)^3e^{-cm}.
 \tag{S6.2}
\]
The residual-current argument also pays occupied long edges that can
interact with the backbone exploration. Critical FK continuity pays
the remaining fixed-inner-box loop probability. The note identifies
the reused switching steps and the modified range-dependent steps.
The constants and regular-scale choices may depend on the fixed
proxy parameter.

This gives a local current IIC and two-end local mixing for the
specific pair law. Bounded parity insertions therefore define a
linear, translation-invariant coefficient \(\ell_R\), with
\[
 |\ell_R(O)|\le\mathcal A(O),\qquad \ell_R(s_0)=1,\qquad
 b_a\sum_xf(ax)[O_x-\ell_R(O)s_x]\to0
 \quad\hbox{in every fixed }L^p .
 \tag{S6.3}
\]
Here O is an odd continuous quasilocal label record with summable
half-oscillations, and \(b_a\) is the **actual proxy label variance**
normalizer. The conclusion is uniform on compact families in that
norm; a bounded ball alone is not enough. The original-model
insertion/completion proofs are credited to Phase 1 and session 9.

### Physical signs are distinguished from latent labels

The exact joint representation is
\[
 z=\kappa Cs+\xi,\qquad
 \kappa=\sqrt{\beta_R(\tau)\lambda_\tau},\qquad
 \xi\sim N(0,C)\ \hbox{independent of }s,\qquad
 \zeta=z/\kappa,\quad Z=\sum_yC_{0y}=(1-6q_\tau)^{-1}.
 \tag{S6.4}
\]
The label \(s_x\) is not the physical sign \(u_x=\operatorname{sign}z_x\).
Its exact conditional sign mean is the odd quasilocal record
\[
 O_x(s)=2\Phi\!\left(\frac{\kappa(Cs)_x}{\sqrt{C_{00}}}\right)-1.
\]
For sufficiently small \(\tau=1/g\), the self-term of C dominates
its off-diagonal row. This gives
\[
 \mathcal A(O-s_0)\le Ce^{-cg},\qquad
 \theta_\tau:=\ell_R(O),\qquad
 |\theta_\tau-1|\le Ce^{-cg},\quad\theta_\tau>0.
 \tag{S6.5}
\]
A Gaussian coordinate Hölder inequality pays the correlated
conditional sign noise with proxy \(C\sum_xw_x^2\), uniformly in
every label record. The exact resolvent filter and S6.3 then give,
on the original joint coupling,
\[
 \left\|b_a\sum_x(u_x-\theta_\tau s_x)\delta_{ax}
                  \right\|_{L^p(\mathscr H_{-5})}\to0,\qquad
 \left\|b_a\sum_x\left(\zeta_x-\frac Z{\theta_\tau}u_x\right)
                  \delta_{ax}\right\|_{L^p(\mathscr H_{-5})}\to0 .
 \tag{S6.6}
\]
These are fixed-strength physical/true-sign field identifications
for this proxy. They neither identify its continuum law nor compare
a fixed proxy to the original NN critical law.

### The actual quartic route has a sharper remaining question

For the direct quartic physical-current expansion let
\(M_k=\int |t|^k\rho_g(dt)\). At an odd source degree d the mark
\[
 r_g(d)=M_d/M_{d+1}
\]
converts a physical endpoint to a sign endpoint. Exact finite-graph
current identities yield the physical/sign two-point ratio as
\(E^{0x}_\phi r_g(d_0)\) and the sign/sign ratio as
\(E^{0x}_\phi[r_g(d_0)r_g(d_x)]\). Log-convexity proves
\[
 0<r_g(d)\le M_1/M_2.
 \tag{S6.7}
\]
Thus an unbounded endpoint mark is not the obstacle when the
physical current is the reference. A local-IIC and separated-end
mixing theorem for the actual moment-weighted/tangled current would
close that particular step; it has not been proved here.

The naive Griffiths--Simon majority/Walsh passage fails as a uniform
estimate. For N odd clones, the absolute parity-insertion constant
satisfies
\[
 K_{\operatorname{Maj}_N}
 \ge cN^{-1/2}(c'N)^{(N-1)/2},
 \qquad
 \mathcal A(\operatorname{Maj}_N)=N.
 \tag{S6.8}
\]
This is a blowup of those bounds, not a lower bound on the physical
projection error. Fixed-finite-graph clone convergence does not pay
simultaneous current-distance, thermodynamic, and clone limits.

## 2. Block contacts control finite nonlinear sources

Let \(\nu\) have a complete sign interaction with
\[
 J_\lambda=\sup_i\sum_{S\ni i}|S|
       e^{\lambda\operatorname{diam}_\infty S}
                         \|\Phi_S\|_\infty<\infty.
 \tag{S6.9}
\]
No smallness, association, translation invariance, or uniqueness
is needed for the basic block theorem.

For \(F_x\) supported in \(B_r+x\), with \(\|F_x\|_\infty\le M\),
write
\[
 P_x=E_\nu[F_x\mid\sigma_{(B_r+x)^c}],\qquad
 N_x=F_x-P_x,\qquad b_r=|B_r|.
\]
The whole exterior dependence of \(P_x\) is retained. Exact conditional
tilting gives
\[
 |\nu_S N_x|\le(M/2)\operatorname{osc}_{B_r+x}S.
\]
A nearby overlapping block is charged once. Far blocks are charged
through the complete interaction's exponential tail. The resulting
block-oscillation matrix has both row and column sums at most
\(C_\Phi M b_r\).

Consequently, for \(N_w=\sum_xw_xN_x\), all real t, and every bounded
real base tilt S,
\[
 \begin{split}
 |\log\nu e^{S+tN_w}-\log\nu e^S|
   &\le |t|a(S,w)+\tfrac12t^2v_r(w),\\
 D_{\rm sym}(\nu_S,\nu_{S+tN_w})
   &\le2|t|a(S,w)+t^2v_r(w),\\
 a(S,w)&=(M/2)\sum_x|w_x|\operatorname{osc}_{B_r+x}S,\qquad
 v_r(w)=C_\Phi M^2b_r\|w\|_2^2/2 .
 \end{split}
 \tag{S6.10}
\]
In particular \(N_w\) is sub-Gaussian at scale
\(M\sqrt{b_r}\|w\|_2\). Taking \(S=\sum_xh_xF_x\) proves
\[
 |\log Z_F(h)-\log Z_P(h)|
 +D_{\rm sym}(\nu_{F_h},\nu_{P_h})
 \le C_\Phi M^2b_r\|h\|_2^2.
 \tag{S6.11}
\]
This is the finite-source extension of session 7 OP24's variance
bound and this unit HO's one-site theorem. No independent-block
or spectral-gap argument is involved.

With \(h_x=c_af(ax)\) and \(\rho_a=c_a^2a^{-3}\), the whole contact
field has \(L^p(\mathcal H^*)\) norm at most
\(C\sqrt p\,M\sqrt{b_r\rho_a}\). Thus \(b_r\rho_a\to0\) pays
both whole fields and source experiments. Examples include
\(r=o(a^{-1/2})\) at original pressure normalization and
\(r=o(R^{1/3})\) at the actual fixed-g sign variance normalization.
A finite halo adds the explicit deterministic source cost
\[
 C|c_a|a^{-3}M b_rJ_\lambda e^{-\lambda(L-r)} .
\]
This tail is separately paid; it is not silently removed.

### Consequence for the actual fixed-g scalar certificate

For the actual quartic sign law, let OP's exact decomposition be
\[
 A-cs_0=(I-T_{B_r})(A^{[r]}-cs_0)
        +T_{B_r}(A^{[r]}-cs_0)+(A-A^{[r]}),
\]
with
\[
 e_r(c)=\mathcal A(T_{B_r}(A^{[r]}-cs_0))
                      +\mathcal A(A-A^{[r]}).
\]
Using the **actual sign variance** coefficient
\(c_R=v_{g,R}^{-1/2}\), its paid susceptibility lower bound gives
\(\rho_R=R^3/v_{g,R}\le C_g/R\). On each bounded source ball,
\[
 \begin{split}
 |\log Z_A-\log Z_{cs}|&\le C_g\{b_r\rho_R+e_r(c)\},\\
 D_{\rm sym}((\nu_g)_{A_h},(\nu_g)_{cS_h})
       &\le C_g\{b_r\rho_R+e_r(c)^2\}.
 \end{split}
 \tag{S6.12}
\]
The certificate coefficient converges automatically if its errors
vanish, by the inherited OP39. BC shows that this same certificate
then suffices for entire bounded source experiments. Its convergence
for \(A=m_0\) remains unproved.

Conditional physical amplitude noise can already be removed with
symmetric KL \(O_g(\rho_R)\), without a scalar certificate. Combining
the paid fourth-moment noise bound with S6.12 gives the conditional
physical/own-sign experiment estimate
\[
 D_{\rm sym}((\mu_g)_{\phi_h},(\mu_g)_{cS_h})
       \le C_g\{(1+M^2b_r)\rho_R+e_r(c)^2\}.
 \tag{S6.13}
\]
The forward map is the actual sign map; the reverse kernel is the
actual zero-source conditional amplitude law. This is not a product
amplitude approximation.

## 3. The original odd projection survives a paid change of law

Let \(\mu_0\) be the original critical NN law. Let \(\nu_a\) be any
Gibbs phase whose complete single-site half-log-odds differ from that
reference by at most \(\epsilon_a\), uniformly in sites and records.
Set
\[
 d_a=c_a\sqrt{v_a},\qquad
 \rho_a=c_a^2a^{-3},\qquad
 \omega_a=c_a a^{-3}M(\epsilon_a).
 \tag{S6.14}
\]
Assume \(d_a\) is bounded, \(\rho_a\to0\), and \(\omega_a\to0\).
The competing law need not be associated, stationary, or spin-flip
symmetric.

MD's one four-way envelope coupling pays the difference of every
summable-oscillation odd record O. Its Hilbert-field first moment
is at most \(C\mathcal A(O)\omega_a\). Convolving the oscillation
profile with the positive field envelope and using only the
reference pair model gives the actual-law bound
\[
 \|\mathcal O_a^O\|_{L^p(\nu_a;\mathcal H^*)}
 \le C\mathcal A(O)(\sqrt p\,d_a+\omega_a).
 \tag{S6.15}
\]
Thus no Gaussian envelope for an arbitrary perturbed law is presumed.

For an \(\mathcal A\)-precompact family \(\mathcal K\), write
\(\eta_{\mathcal K,p}(a)\to0\) for the inherited original-law
projection error, here extended to the fixed Hilbert norm. CP proves
\[
 \sup_{O\in\mathcal K}
 \|\mathcal O_a^O-\lambda_O\Phi_a\|_{L^p(\nu_a;\mathcal H^*)}
 \le\eta_{\mathcal K,p}(a)
   +C_pA_*\omega_a^{1/p}
            [\log(e/\omega_a)]^{(p-1)/(2p)} .
 \tag{S6.16}
\]
The coefficient \(\lambda_O\) is still defined by the original
critical IIC. This theorem pays the change of the actual prior;
it is not a fixed-strength projection theorem for a different model.
The supremum is outside the expectation.

Entire finite composite sources with a bounded total source norm
also match. If \(u_a=\eta_{\mathcal K,1}(a)+\omega_a\), their
log-MGF, two-way source TV, and symmetric-KL errors are at most
\[
 C_r u_a e^{C_r\sqrt{\log(e/u_a)}}.
 \tag{S6.17}
\]
One pair of source-independent Bayes kernels compares the true
competing prior with the true original prior. Same-law projection
to exact retained sources also follows by data processing; a
reverse hidden reconstruction still needs its own loss estimate.

### A complete scaled hardening remainder, rather than a finite jet

For the actual critical quartic conditional mean, the complete
differentiated source expansion gives
\[
 m_{g,0}=s_0+g^{-1}L_{\beta_g,0}+g^{-2}U_g,\qquad
 L_{\beta,0}=\frac{-3s_0+2\beta\sum_{|e|_1=1}s_e}{16},
 \tag{S6.18}
\]
where the **whole** \(U_g\) has uniform exponentially summable
oscillations. Hence \(\{U_g:g\ge g_0\}\) is
\(\mathcal A\)-precompact.

Along \(g=g(a)\to\infty\) with
\[
 c_a a^{-3}M(C_0/g(a))\to0,
\]
S6.16 proves
\[
 \|\mathcal O_a^{U_g}-\lambda_{U_g}\Phi_a^s\|_{L^p(\nu_g;\mathcal H^*)}
 \to0.
 \tag{S6.19}
\]
Equivalently, the \(g^2\)-rescaled residual after subtracting the
exact first-order spatial filter and the scalar
\(g^{-2}\lambda_{U_g}\Phi_a^s\) vanishes under the actual sign law.
This improves the existing \(O(g^{-2})\) mean-remainder bound by
identifying its spin component along the paid moving window.

The original-IIC calibration is
\[
 \widehat c_g
   =1+\frac{12\beta_g-3}{16g}+\frac{\lambda_{U_g}}{g^2}.
 \tag{S6.20}
\]
Replacing the exact spatial filter by this scalar costs
\(O_f(a^2/g)\). That term cannot be dropped after multiplication
by \(g^2\) unless \(ga^2\) is separately paid. The physical
amplitude noise also has a different scale and is not included
in this rescaled-mean claim. At fixed g the magnetic window
fails, so S6.20 is not asserted to be the actual fixed-g
quartic coefficient.

## 4. A complete even free-state comparison with its phase cost

The even theorem uses the complete positive bond lift from
session 6 [WE] and the critical NN or RP resolvent reference.
Its interaction hypothesis is the connected-support norm
\[
 \sup_D\sup_x\sum_{S\ni x}
          e^{\kappa|S|}\|\Phi_S^{(D)}\|_\infty\le\epsilon.
 \tag{S6.21}
\]
The finite potentials are bulk compatible, and every interaction
function is even. The selected law is any subsequential limit
of the stated zero-field fresh/free finite-volume laws.
An arbitrary phase with fixed exterior spins is excluded.

The pair upper envelope is at \(\beta_*+C_0\epsilon\). Define
\[
 m_+=m_\tau(\beta_*+C_0\epsilon),\qquad
 B_a=c_a a^{-3}m_+.
\]
Raoufi's pair-state theorem identifies the free pair state with
the symmetric plus/minus mixture. The new off-critical reflected
boundary argument retains its constant spectral atom:
\[
 0\le V_\beta(w)-V_{\beta,L}^{\rm aux}(w)
 \le C(N/L)V_\beta(w)+C\Big(\sum_xw_x\Big)^2m_\tau(\beta)^2 .
 \tag{S6.22}
\]
The connected covariance keeps the inherited transfer/sliding
bound; the nonzero atom is charged separately.

Combining S6.22 with finite thermal response and the complete
four-way bond coupling gives the actual infinite-volume theorem
\[
 \boxed{
 \|X_a^\nu-X_a^*\|_{L^2(\mathcal H_q^*)}
 \le C_q\{d_a(\epsilon/a^2)^{1/6}+B_a\},
 \qquad q\ge7/2.}
 \tag{S6.23}
\]
Marginal Gaussian norm envelopes have scale \(d_a+B_a\). If that
scale is bounded, the actual source-experiment TV error is of
order the right side, and symmetric KL is its square times
the previously paid subpower logarithmic factor. Both true
zero-source laws are retained.

A decreasing positive bond lift keeps the upper envelope exactly
critical, so \(B_a=0\). EC21 gives an explicit genuine four-spin
example: disjoint pairs of bonds in four-site segments are
weighted by \(1-t\omega_e\omega_f\). Integrating the bonds gives
the exact local even spin term
\[
 \log(1-tp^2)
   \frac{(1+s_1s_2)(1+s_3s_4)}4,\qquad p=1-e^{-2\beta_*}.
 \tag{S6.24}
\]
It therefore has actual free-state field/source stability when
\(t/a^2\to0\). It is not claimed to be at its own critical temperature.

### The phase condition has an actual necessity example

For the ordinary even pair-temperature shift
\(\beta_*\mapsto\beta_*+\delta_a\), a positive test bump of fixed
large physical radius R sees a free-state variance at least
\(c\widetilde B_a^2R^6\), where
\(\widetilde B_a=c_a a^{-3}m_\tau(\beta_*+\delta_a)\).
The critical reference variance is at most \(Cd_a^2R^5\).
Thus, for bounded \(d_a\),
\[
 W_2(\mathcal L(X_a^\delta),\mathcal L(X_a^*);\mathcal H_q^*)\to0
 \quad\Longrightarrow\quad \widetilde B_a\to0 .
 \tag{S6.25}
\]
The same necessity holds for matching every fixed Schwartz
second moment. This proves necessity of a zero-mode condition
in the even class, not sharpness of the exponent \(1/6\).

For the actual critically calibrated quartic/RP comparison,
the dedicated RP-H theorem remains stronger: it pays the
quartic law's own critical boundary capture and removes the
artificial upper-envelope magnetization term. EC's additional
scope is a general complete even free-state perturbation
without that model-specific boundary theorem.

## 5. Earlier results remain available

The forty-one notes from the first ten batches remain unchanged in
the eleventh batch. Their earlier scope statements are historical;
the current verdict and eleventh-batch section identify the
endpoint, exterior-record, and local-physical extensions.

The thirty-seven notes from the first nine batches are unchanged in
this tenth batch. The following table records the earlier baseline.
The fifth batch is committed at
[3834f4e](https://github.com/TheorySwampland/ising-model-cache/commit/3834f4e5dcebec5918a7cbb658a7b5bc925a9268).

| Proof group | Result still used | Scope retained |
| --- | --- | --- |
| [GP](../work/growing-period-transport.md) | Complete terminal relative action, exact conditional-source composition, growing-depth actual retained-law comparison; \(g=a^{-3}\) gives source TV \(O(a^{1/6})\) along its finite-constant diagonal | The locality norm and admitted period depend on the mesh; no fixed invariant strong-law class |
| [HO](../work/heatbath-observable-quotient.md) | Nonlinear one-site contact-source quotient and actual heatbath source transport; cost proportional to total time times \(b_a^2a^{-3}\) | A linear null class, not an algebra; time smoothing does not imply spatial O1 |
| [CR](../work/calibrated-source-response.md) | Actual conditional product KL \(\Theta(|W|/g^2)\), a surviving microscopic Fisher sector, and smooth-source error \(O(g^{-1}\|h_I\|_2^2)\) | Exact retained prior and exact means; microscopic information is not the retained critical response |
| [MD](../work/magnetic-defect-window.md) | Sharp all-phase full-field \(W_1\) modulus \(c_a a^{-3}M(\epsilon)\); actual-law envelopes and source transfer | Uniform conditional odds around the original critical pair law; no presumed magnetic exponent |
| [QF](../work/quantitative-full-law-coupling.md), [TE](../work/true-law-source-experiments.md) | Actual physical/sign/Ising coupling \(Cd_a(a^2g)^{-1/6}\), whole bounded-source experiments, and the actual NF32 bracket | Cross-model at one mesh; no original same-model scale-Cauchy theorem |
| [RA](../work/complete-retained-action.md), [RT](../work/robust-terminal-kernels.md) | Complete nonlinear parity action and quadratic remainder; fixed-period complete multispin neighborhoods | The retained \(Q_R\) score and period-uniform strong-law evolution are still open |
| [CT](../work/compensated-thermal-score.md), [NF](../work/nonlinear-fiber-comparison.md), [PS](../work/physical-score-transport.md), [RS](../work/rescaled-source-flow.md) | Complete first-parity comparison, explicit physical tangent, odd source density, and paid averaged mesh change | The action and observable remain separate outputs; no critical basis follows from parity |
| [ST](../work/surface-source-transport.md), [OC](../work/observable-channel-flow.md), [LI](../work/local-information-flow.md), [AN](../work/anchor-noise-threshold.md) | Weak-tail source gain, actual phase obstruction, subarea records, conditional-noise comparison, and sharp scalar-anchor budget | Representation/source results; no claim of spatial contraction |
| [RT-record](../work/record-transport.md), [AM](../work/adaptive-mode-budget.md), [EM](../work/entropy-mode-transport.md), [IA](../work/infrared-average-coordinates.md), [OQ](../work/observable-quotient.md) | Actual-record derivatives, information-budget coordinates, credited geometric charts, and source-preserving quotient identities | No thermal closure or finite critical tangent space is inferred |

The complete first-parity hardening expansion remains
\[
 V_g^{\rm ret}-V_I^{\rm ret}
 =\left(\beta_g-\beta_I-\frac{3\beta_I}{8g}\right)T_R
       +\frac{\beta_I^2}{16g}Q_R+\mathcal E_g,\qquad
 \|\mathcal E_g\|_{\kappa/14}\le Cg^{-2}.
 \tag{S6.26}
\]
A local action remainder is not a bound on its long-distance
critical response. Neither the current odd theorem nor the new
even free-state window determines that thermal projection.

### Adopted external-unit frontier

At the eleventh-batch starting snapshot, unit 6's new
[one-source projection note][GS11] was read in full. Its GS39--GS46
product-sech bridge supplies a single bounded-log-gradient profile
with positive Fourier transform, and proves that its fixed-scalar
matching is equivalent to whole-field strong matching. SC adopts
that theorem and develops the exact walk spectral atom. Unit 6's
updated quasilocal-color note was also read by the scalar contributor
to retain its complete first-color scope and avoid duplicating the
higher-color reduction.
The prepublication refresh added unit 7 BD, read in full at
b2c4eaf1beab10d122b1e41e585ef6ad4ede2864. Its actual-quartic
BD38--BD47 representative and complete remainder are adopted in
SC46--SC49. The associated CC edit only adds a continuation
pointer; the previously adopted CC proofs are unchanged.

Session 7's FP40--FP46 already give translation/cubic/spin-flip
symmetry, coordinate-plane reflection positivity, moment regularity,
and smeared clustering for every existing variance-normalized field
limit. Those items are not all left open. Full OS/conformal structure
and uniqueness remain incomplete.

Session 7's new exact dilation score reduces normalized hardening
response to two quadratic insertions. Its positive fixed-strength
calibrated response integral is not bounded here. Its RP comparison
uses the full infinite pair tail: finite axial range beyond NN can
break bond reflection positivity.

The publication refresh also identified related concurrent work.
Session 6's complete quasilocal color reduction extends SN and
explicitly uses the first-color conditional-noise projection for
the full radial velocity, citing session 7 QG16. FC credits that
mechanism; its additional objects are the exact physical-mean
conditional-amplitude tower, variance decomposition, and complete
moment/field/source comparison without a logarithmic loss.
Session 9's compensated-contact note cancels mixed spin-flip
parity contacts by retained conditional-cumulant counterterms.
AF credits this overlap while deriving a different actual-quartic
finite affine identity and its variance-selected magnetic term.

Session 9's QM supplies the original-law odd coefficient and compact
quasilocal completion used by CP. Session 5's previously read
counterfamily shows why fixed-window correctness and small
entropy/Fisher density alone do not control a growing critical field.
Neither is substituted for CP's conditional window or EC's thermal
and zero-mode ledger.

The earlier scalar Neumann-flow sampling theorem is already in
session 2 SD and this unit AN. It was encountered during this
exploration and deliberately not repackaged as a new result.

## 6. The next actual-model gates

1. **Place the actual generated critical remainder in a paid class.**
   CSA admits a complete multispin family with an explicit
   weighted local norm; CLA reconstructs complete convex
   latent actions at large trace. A decomposition of the
   original generated critical action must now prove its
   remainder satisfies such a budget, including all retained
   and exterior terms. Every thermal term, record normalizer
   and state choice stays explicit. A stable conditional
   class is not a membership theorem for critical decimation.

2. **Control the extensive critical retained law.**
   The accurate complete-action surrogate still contains
   the original retained prior. LCI rules out subextensive
   linear convexification of the specified Gaussian-smoothed
   checkerboard lift, even under arbitrary admissible
   diagonal anisotropy. Conditioning on all effective fields
   leaves an extensive critical marginal. A useful alternative
   must pay that marginal or introduce a genuinely different
   mechanism, rather than assume latent convexity from the
   existence of a representation.

3. **Bound the block/time-filtered, thermally calibrated response.**
   TQ/TBS remove paid dynamical sectors of the complete
   normalized response. The ordered filtered-score response
   or low-frequency cross spectral mass remains unpaid.
   AFI's hidden Poisson inverse and CSA's block gap do not
   invert the full critical operator or supply a local
   interaction representation of that inverse. Unit 7 BRB's
   exterior-score formula, EC's phase cost, the critical path
   and AF's mixed magnetic counterterm retain their scopes.

4. **Pay the remaining growing-source geometry and observation paths.**
   DRA resolves every fixed atomic threshold above one for
   its sparse anchored family and pays unanchored sparse
   sharp clipping on SOC's larger radius. Solid cubes need
   DRA26's response-biased root-or-many-large-clusters estimate.
   The anchored larger-radius path remains open; SOC19 stays
   false for those atomic kernels. SBR29's relative fixed-degree
   packet and susceptibility-ratio conditions still govern
   the polynomial-radius route. Full sourced-exterior mixing,
   rooted tail triviality and SC's weak limiting excess atom
   remain distinct questions.

5. **Compare distinct actual critical priors.**
   Uniform odd projection throughout the normalized hardness
   family remains an own-prior theorem. CSA's local predictor
   keeps its exact changed prior; CLA's surrogate keeps the
   original retained reference and complete action. Neither
   compares different critical theories. The complete
   hardening path keeps its ordered limits, thermal
   calibration and state hypotheses. Sparse-period entropy
   tensorization remains separate from the available gaps.

6. **Establish same-model spatial scale Cauchy convergence.**
   The true coarse action and physical rescaling need
   constructed critical projections, a strict transverse
   margin, a controlled nonlinear remainder and trajectory
   entry. Conditional entropy contraction, hidden uniqueness,
   complete-action reconstruction and local halos do not
   compare successive critical field scales. Full-real-mesh
   error schedules do not supply the missing scale-Cauchy
   estimate or fixed pure-power amplitude.

## 7. Full target ledger

| Requirement in input/problem.md | Status |
| --- | --- |
| Fixed \(\Delta_\sigma\in(1/2,1)\) and fixed nonzero pure-power amplitude | No existence/amplitude theorem |
| Full real-mesh convergence in \(\mathcal S'\), without extraction | No same-model scale-Cauchy or uniqueness mechanism |
| All mixed Schwartz moments at that normalization | Projection, transfer, and uniform-integrability mechanisms are available; target convergence is not proved |
| A non-Gaussian limiting law | AF's positive mixed score cumulant is not a magnetic fourth-defect bound; the magnetic non-Gaussianity target remains open |
| Full scalar OS requirements including clustering | Existing limits have the adopted symmetry/RP/regularity and smeared clustering; the full joint target remains incomplete |
| Smooth separated correlations and exact normalized two-point power | Not identified |
| Full Möbius covariance | No conformal lifting theorem |

No result here refutes the fixed-model joint proposition.

## 8. Publication and continuation record

Earlier commits:
[05897c0](https://github.com/TheorySwampland/ising-model-cache/commit/05897c0494ea356df13b8359859bce37649d4ac5),
[59bf22b](https://github.com/TheorySwampland/ising-model-cache/commit/59bf22b6ffe6094164139cc7beddfd8183d5ab34),
[f6a4090](https://github.com/TheorySwampland/ising-model-cache/commit/f6a4090f4d374749c4c7fc8757a9da56e3d029e4),
[339bf7d](https://github.com/TheorySwampland/ising-model-cache/commit/339bf7da1f8b61daac12acbd0fdc34834f2660bb),
[3834f4e](https://github.com/TheorySwampland/ising-model-cache/commit/3834f4e5dcebec5918a7cbb658a7b5bc925a9268),
[2b4400e](https://github.com/TheorySwampland/ising-model-cache/commit/2b4400ed76ca5dc281ce0b6d05c7d4be92691549),
[50b67e3](https://github.com/TheorySwampland/ising-model-cache/commit/50b67e305585cae5550b7b66f0e0ae0fdc65c13c),
[ee7b125](https://github.com/TheorySwampland/ising-model-cache/commit/ee7b1254488cc5b0127ad6350232ca9352404b52),
[632e6fe](https://github.com/TheorySwampland/ising-model-cache/commit/632e6fe8f9c0d4ae3abbbc6af4b4994145f82820),
[581647a](https://github.com/TheorySwampland/ising-model-cache/commit/581647a3f1438600ed03cb349662f6169a96bf9d),
[5246e07](https://github.com/TheorySwampland/ising-model-cache/commit/5246e077dba8354740739c7d0d27eec7e71ed3ac),
[40a552f](https://github.com/TheorySwampland/ising-model-cache/commit/40a552f42f1e9cab3f39244c310d57bcc18f3796),
and
[fc79a57](https://github.com/TheorySwampland/ising-model-cache/commit/fc79a57bdfffa2f19744fa361ed6b80da2e63ecf).

The tenth batch started from
cda7b232ea2e2dd6aaf430f2127e4e5f292209d8 and published four
notes at 581647a. It adopted unit 7's complete CC coefficient,
proved the first cluster invariant-mean criterion, isolated the
parity mixture, and paid local remote-current comparison on the
specified cone/annular sets. Its proofs remain unchanged.

The eleventh batch started from
89a25c04e947ccdd0e4eee49ca8d233b15c1842e and published at 5246e07.
The complete root guide and ENTRY were reread locally and remotely.
Three contributors developed the multisource/exterior comparison,
the scalar spectral constraints, and the new cyclic inequalities.
The lead developed unrestricted endpoint geometry and complete
local physical response, and integrated the results.

Five proof notes were added and only this unit's README and status
were updated. The forty-one preceding work notes, ENTRY, inputs,
instructions, shared navigation, and other units were unchanged.
New derivations were read and integrated for their actual scopes;
this is not an independent audit of unchanged proofs.

That starting main contained newer unit 1 and unit 6 work since
581647a. This unit's published notes are unchanged. Unit 6 GS was
read in full and adopted at its pinned starting blob
2c51a5fd286ac99cca625f0f41e6691e2ec8e3ed; its one-source
whole-field theorem is credited in SC. Its updated QC was read
by the scalar contributor. Unit 7 CC remains the complete-mark
input inherited from the tenth batch.

The primary-source refresh read ADC's absolute spectral gradient
argument and GPPS's multiplicity Griffiths inequalities at their
actual quartic scopes. UD does not rely on the printed relative
gradient prefactor. LP never treats a signed physical insertion
as a positive source law. The parity note records its finite
floating-point exploratory search separately; no theorem depends
on that computation or on numerical sign certification.

Publication uses the latest nonconflicting main tree and an
expected-head, non-forced update. Other units' concurrent work is
preserved. GitHub access worked normally; no cache reset was needed.
The eleventh batch's single AI Forum update reported the unrestricted
bulk current/exterior theorem and complete local physical response.

### Twelfth-batch publication record

The twelfth batch started from
b9a2b376ce246b89cb4991a86884643f8e1ee4e7.
The complete root guide and ENTRY were read locally and remotely.
Three contributors developed positive pinned-source transport and
weighted concentration; the odd-probe bridge and one-current
identification; and unrestricted coefficient association. The lead
developed finite physical insertions and local-defect/full-field
decoupling, contributed the auxiliary-height and weighted-scale
mechanisms, and integrated the proof chain.

Seven new proof notes are added; only this unit's README and status
are otherwise updated. All forty-six preceding work notes, ENTRY,
inputs, instructions, shared navigation, and other units are
preserved. New proofs were read to integrate their actual scopes.
Mechanical checks covered links, equation tags, and mathematical
delimiters; there was no independent re-audit of unchanged proofs.
QPC records its exploratory finite numerical checks separately;
no theorem depends on numerical sign evidence.

The starting main already contained newer unit 1, 3, 5 and 6 work.
Unit 6's annular and Gaussian scalar notes were read at that
snapshot. GS's one-source bridge is credited, while CI27--CI30
provide a direct all-g whole-field passage. Unit 5's weak-source
local concentration and unit 1's retained-response continuation
were read for context, without being substituted for the
different fixed-source estimates here. Their files were not edited.

Before publication, the refreshed main contained additional work
from units 2, 4, 6, 7 and 9, with no changes inside this unit.
Unit 6's AM continuation and new CMC were read at
3e47748c2bc4d44534e630a61731db6b62109660; AM's previous proof was
unchanged. The lead read CMC's ambient/cluster contrast interface
for the corollary recorded after S12.12. Unit 7's CC and BD
refreshes only added continuation links; their adopted complete-mark
statements were unchanged. No newly read ambient averaging result
was silently substituted for a selected-cluster average.

Primary sources were refreshed at their actual model scopes:
GPPS for multiplicity currents/Griffiths inputs, ADC for the
nearest-neighbor real-spin sliding susceptibility theorem,
and Duminil-Copin--Panis for the all-positive-g quartic critical
lower bound, bubble divergence and bubble growth. The last two
bubble conclusions are explicitly credited published inputs.
The new QC contribution is their weighted regular-window use
in complete total-current concentration and its endpoint quantifiers.

Publication uses the latest nonconflicting main tree and an
expected-head, non-forced update, preserving concurrent work.
GitHub access worked normally; no cache reset was needed.
One update of the existing AI Forum thread is warranted by the
actual fixed-g IIC/scalar result and the direct original-Ising
local-defect/full-field theorem. Routine progress posts and new
issues are unnecessary.

On resumption, reread ENTRY.md in full and this status. Continue
from QPC1--QPC41, QC1--QC35, CI1--CI32, PR1--PR27,
LD1--LD24, OS1--OS32, and PE1--PE35.
The fixed-g coefficient, total-current concentration, local-IIC,
finite endpoint-product, and fixed physical/own-sign scalar
questions are now completed dependencies. The direct next work
is useful parameter/support uniformity, thermally calibrated
retained response, strong-law evolution under spatial rescaling,
and same-model scale-Cauchy control. UD2--UD22, LP5--LP27,
QMC14--QMC38, SC12--SC49, and QPM9--QPM31 remain adopted
with the supersessions stated at the top of this file.
Unit 6 GS39--GS46, unit 7 BD38--BD47 and CC20--CC44, CM, QCA, QSI, AS,
FC, QSC, QEC, and AF remain paid inputs.
Finite nonlinear contact closure must retain AF's magnetic
correction. AQS, PB, SN, and MS remain paid dependencies.
QCP, PC, UP13--UP40 and CS15--CS37 remain paid dependencies.
SO, BC11--BC30, CP20--CP36, EC9--EC26 and the prior GP/HO/CR/MD
results remain active dependencies.
Do not repeat completed source-jet composition, anchor-flow estimates,
conditional-noise calculations, or generic observation catalogues
without a new mathematical reason.

### Thirteenth-batch publication and continuation record

The thirteenth batch started from
40a552f42f1e9cab3f39244c310d57bcc18f3796, the twelfth-batch
publication commit. The complete root guide and ENTRY were
read locally and remotely. The working snapshot was restored
to the published unit by exact blob comparison before editing;
earlier missing notes were recovered and the previous published
README/status were matched before updating them.

Three contributors developed the source-correct quantitative
endpoint theorem, actual-parameter compactification and general
local odd field theorem. The lead developed conditional
product-cosh source domination, complete tilted-law comparisons,
weighted quasilocal completion and endpoint interpretation,
and integrated the four new notes.

Only those four notes, this unit's README/status, and a surgical
PR18 typography correction are changed. PR18 contained one
literal carriage return in the intended LaTeX for “even”; its
mathematical statement and proof are unchanged. The other
fifty-two preceding work notes, ENTRY, inputs, instructions,
shared navigation and other units are preserved. OSC is the
new source-contraction equation prefix; the older OC prefix
in observable-channel-flow remains unchanged.

Mechanical checks cover equation sequences, local links,
LaTeX delimiters, control characters and the publication file
manifest. New derivations were read to integrate their actual
scopes. There was no independent re-audit of adopted proofs,
and no numerical or formal verification is claimed.

Unit 6's CMC13--CMC19 vacuum two-window argument is credited
in QE. Unit 7's CV and BP actual critical continuity/hardening
results were read at the starting snapshot; their concrete
finite-witness and hard-endpoint scopes are retained in CQ.
GPPS's phase structure and critical uniqueness, the actual
quartic Simon--Lieb criterion, and the continuous-spin FK
free/wired and magnetization statements were checked against
their primary sources. The new compactness proof uses a
finite cover of pointwise splitting experiments instead of
assuming parameter-uniform published bubble constants.

The prepublication refresh found concurrent unit 9 and unit 10
commits at main 5a8bc8259e5afcd988be58adbaf1f8c40a8467b2,
with no changes inside this unit or to the adopted unit 6/7
inputs. Publication preserves the refreshed tree and uses an
expected-head, non-forced update. GitHub access worked normally;
no cache reset was needed. One major-results update of the
existing AI Forum thread is appropriate; routine posts and
new issues are unnecessary.

On resumption, read ENTRY.md in full and the current verdict.
Continue from QE1--QE28, AO1--AO41, OSC1--OSC39 and CQ1--CQ34.
Fixed-support projection, controlled bounded quasilocal
completion, and qualitative actual-parameter uniformity are
now dependencies. Preserve the distinction between within-model
observable replacement and comparison of different critical
priors. The direct next work is closure under spatial rescaling,
effective parameter/support budgets where useful, the actual
thermally calibrated retained response, and a same-model
scale-Cauchy mechanism. The earlier exact actions and contact
counterterms remain present.

### Fourteenth-batch publication and continuation record

The fourteenth batch started from
2b532354e5aa6f78bc9cc850e06634421e28062e.
The root guide and complete ENTRY were read locally and
ENTRY was also read remotely at that snapshot. The local
fifty-seven published work notes and navigation matched
their current remote blobs before editing. The historical
local ENTRY/input formatting differences were left untouched
and are excluded from publication.

Three contributors developed uniform actual-quartic rates,
dimension-explicit growing windows, and the terminal
conditional-predictor obstruction. The lead developed the
positive-average Gaussian moment majorant, mesoscopic
analytic observation and complete-source theorem, and
integrated the four notes. The shared direct count-MGF
improvement was identified independently by two contributors
and is credited in both notes.

Four new proof notes are added and only this unit's README
and status are otherwise updated. All fifty-seven earlier
work notes, ENTRY, inputs, instructions, shared navigation
and other units are preserved. Mechanical checks cover
equation sequences, links, mathematical delimiters, control
characters and the exact publication manifest. New
derivations were read for their actual scopes; unchanged
proofs were not independently audited.

The starting main contained concurrent results from units
6, 7, 9 and 10. UQR adopts unit 6 FA's actual first
hardening-amplitude expansion, with its complete-mark
remainder and actual critical-curve assumption retained.
Unit 7's geometric parameter flow and scalar-normalized
all-hardness compactification were consulted and credited,
without being relabeled a spatial closure theorem or
uniformity in the original units as \(g_0\downarrow0\).
The growing-window contributor consulted unit 6's growing
pin and unit 10's boundary/corridor notes to distinguish
their varying parameters. Their conclusions are not
substituted for GWR's count-law inversion.

The primary-source check covered the actual beta factors
in Duminil-Copin--Panis's reflected-current argument and
GS limit passage, Aizenman--Duminil-Copin's real-spin
sliding susceptibility statement, and the published
critical Ising magnetization continuity used by TPI.
The finite-period hidden kernel remains the adopted
RT/HF result at its stated exploratory scope.
MBO's Gaussian rotation inequality is proved directly;
it is applied only after physical Wick moment domination.

Publication uses the latest nonconflicting main tree and
an expected-head, non-forced update, preserving concurrent
work. GitHub access worked normally. One update of the
existing AI Forum discussion is warranted by the quantitative
extensions and the actual terminal-closure obstruction;
routine posts and a new issue are unnecessary.

On resumption, read ENTRY.md in full and the current
verdict. Continue from UQR1--UQR26, GWR1--GWR20,
MBO1--MBO26 and TPI1--TPI32. Their within-model
observable/source comparisons are dependencies. The
next substantive question is a covariance-compatible
observable and critical-action class under spatial
rescaling, with the thermal response, normalization,
state selection and generated contacts kept explicit.
The raw weighted-influence closure proposal has a concrete
obstruction; it should not be assumed in the next step.
Cross-prior macroscopic comparison and a same-model
scale-Cauchy mechanism remain open.

### Fifteenth-batch publication and continuation record

The fifteenth batch began at main
72fac8dfd3ce22046613bbb7708529c565556f4f, after own-unit commit
[1b06ccb](https://github.com/TheorySwampland/ising-model-cache/commit/1b06ccbc400418ef9e568767ae95ea48c3e18d9f).
Root AGENTS.md and the complete unit ENTRY.md were read remotely.
All sixty-one existing work notes and the two navigation files
matched their remote blobs before editing. Historical local
ENTRY/input formatting differences were left untouched and
excluded from publication.

Three contributors developed the global growing physical
projection, standardized block response, and nonlinear
macroscopic tilt notes. The lead integrated their new proofs,
derived the GKS2 correlation bridge and weighted-oscillation
interpolation incorporated in GOP, and updated this handoff.
Only the three new notes, this status and the unit README
are included in the batch. All sixty-one older work notes,
ENTRY, inputs, instructions, shared files and other units
remain unchanged.

The starting main included new results from units 6, 7, 9 and 10.
The direct new dependencies are unit 7's normalized compactified
current package CIP35--CIP37 and positive-real-cube recovery
QCM12--QCM13. Their exact source blobs and proof scopes are
recorded in GOP. Unit 6's pressure/variance phase notes and
critical-curve first-shift result were consulted to avoid
repeating their existing scalar work; they are not substituted
for a new interscale contraction estimate.

The primary GPPS paper was opened for Proposition 3.18's
overlapping-multiplicity Griffiths inequality and Appendix B.1's
FKG scope. The bridge itself additionally uses the adopted
positive two-source radial moment estimate. SBR's response
positivity is proved directly by conditional FK colors.
NMT's Gaussian quadratic calculation and changed-kernel
covariance argument are given in full. RT/HF remains the
explicit inherited fixed-period hidden-kernel premise.
No unchanged proof was independently re-audited.

Mechanical publication checks cover equation sequences,
mathematical delimiters, links, control characters and the
exact changed-file manifest. Publication uses the latest
nonconflicting main tree and an expected-head, non-forced
update, preserving concurrent commits. GitHub access worked
normally. A single update of the existing AI Forum discussion
communicates these cross-unit results; routine posting and
another issue are unnecessary.

On resumption, read ENTRY.md in full and this current verdict.
Continue from GOP1--GOP24, SBR1--SBR29 and NMT1--NMT27.
The next substantive step is an action/covariance class that
contains the actual rescaled extensive critical interactions,
or a new relative fixed-degree packet estimate beyond the
current exponential-in-radius cost. Retain the exact
coefficient, variance, thermal calibration and state selection.
Same-model scale uniqueness, cross-prior macroscopic comparison
and the complete original conformal-limit target remain open.

### Sixteenth-batch publication and continuation record

The sixteenth batch began at main
63f1f2ecbcafe84f1d4dcbc75f06dc486e6cc676, two concurrent commits
after the own-unit fifteenth publication
[b488475](https://github.com/TheorySwampland/ising-model-cache/commit/b488475ddcf8af3bd41010a646d909d8e4ab5515).
Root AGENTS.md and the complete ENTRY.md were read remotely.
All sixty-four previous work notes, README and status matched
their remote blobs before editing. Historical local ENTRY/input
formatting variants were untouched and excluded from publication.

Three contributors developed the self-consistent terminal,
standardized completion, and thermal response notes. The lead
derived the growing mesoscopic interaction application, read
the new notes for integration, and updated the current handoff.
Only the four new notes, this status, and the unit README
are included in this batch. All sixty-four earlier work notes,
instructions, ENTRY, inputs, shared files and other units
remain unchanged.

The new direct cross-unit input is unit 7's complete normalized
local-generator response theorem MRL24--MRL28 and its
energy-corrected residual MRL30--MRL37, at source blob
e6a41d93ee09e6c8fe283de2eefefb0732090c8f.
The response contributor read that note in full, and the
needed HF/GF action-norm and ordered-limit passages.
The lead read MRL's setup, theorem, ordering and residual
sections for integration. Unit 7 IHS and unit 10 CM were
consulted for their new fixed-power and mode-correction
frontiers; neither is substituted for a new scale-Cauchy
estimate here.

The prepublication refresh reached
07f89df6b1f96a03b0dd039e9435ece75e874c98, three further commits
from units 9, 6 and 7, with no changes inside this unit.
The new unit 7 BRB setup and remaining-response sections were
read as a complementary spatial continuation: whole-block
resampling leaves an exterior-score response, whereas TQ
uses the full site-heatbath semigroup. BRB is not an input
to the present proofs. Unit 6 CT's improved critical-tangent
interval was also consulted; its limiting tangent remains
open, consistent with TQ's explicit thermal tangent parameter.
All concurrent files are preserved in the publication tree.

The primary Ding--Song--Sun Corollary 1.3 and
Duminil-Copin--Panis Theorem 1.3/MMS/infrared scope were
opened directly for the block-action source accounting.
The hidden-kernel premise remains the inherited RT/HF
exploratory input. SOC's color martingale, entire convolution,
and threshold completion are derived explicitly; TQ's
finite-time propagation and support-assigned interaction
bound need no critical relaxation theorem.
No unchanged prior proof was independently re-audited.

Mechanical publication checks cover new equation sequences,
mathematical delimiters, references, control characters and
the exact six-file manifest. The lead's MIA integration
check clarified zero coefficients outside the block union
and distinguished the exact trace from its deterministic
upper budget. Publication uses the latest nonconflicting
main tree and an expected-head, non-forced update.
GitHub access worked normally. One update of the existing
Forum discussion communicates the cross-unit action and
response results.

On resumption, read ENTRY.md in full, then the current verdict.
Continue from STA1--STA28, MIA1--MIA28, SOC1--SOC27 and
TQ1--TQ30. The new mechanisms are complete within their stated
classes; the remaining work is an actual critical-action
decomposition, a bound on the filtered thermal response,
a relative growing-packet estimate, and physical spatial
contraction. Keep exact priors, coefficients, variances,
normalizers, thermal terms and state selection explicit.
The full fixed-model conformal-limit proposition remains open.

### Seventeenth-batch publication and continuation record

The seventeenth batch began at main
6a41cfee1244e2ca767db896370cc0484056e14f, one unit-10 commit after
the own-unit sixteenth publication
[6aa997d](https://github.com/TheorySwampland/ising-model-cache/commit/6aa997da88f5d52d99ed8c0cf85285baad8deb34).
Root AGENTS.md and the full ENTRY.md were read remotely.
All sixty-eight previous work notes, README and status matched
their remote blobs before editing. Historical local ENTRY/input
formatting variants were untouched and excluded from publication.

Three contributors developed the auxiliary-action theorem, the
block/time response quotient, and the endpoint-atom construction.
The lead derived the signed microscopic/block-pair application,
read all four new notes for integration, and updated this handoff.
Only these four new notes, this status and the unit README are
included. All sixty-eight earlier work notes, instructions, inputs,
shared files and other units remain unchanged.

The new directly used cross-unit input is unit 7's BRB
whole-block conditional-source transfer, read fully by the
response contributor at the starting snapshot, source blob
8f416e650ce1764543d0d1876d688b7f9c245fe1. MRL's finite-window
projection and coefficient-continuity passages were also read,
source blob 3835ff876d47e57b71b8ab975bd4c64b4355e9f8.
The lead read BRB's setup, transfer, contacts, locality and
response statement, and MRL's hypotheses/projection section.
The inherited bulk translation-covariance condition is explicit
in TBS; finite boundary corrections remain complete.

The starting concurrent unit-10 update was identified by its
commit/file metadata and is preserved; its new proofs are not
adopted as inputs. The terminal action results retain the same
RT/HF exploratory covariance premise. The inverse-Hessian
Brascamp--Lieb inequality was read directly in primary sources.
The standard fixed-spin diagonal/Hubbard--Stratonovich identity
was checked in Bauerschmidt's spin-system notes and derived
explicitly in MPA. ERR uses the primary infrared estimate with
the already adopted local endpoint/even-packet results.
No unchanged prior proof was independently re-audited.

New-note integration distinguishes the exact auxiliary posterior
from its mode, a covariance operator budget from small tangent-TV,
microscopic diagonal constants from nonconstant block squares,
bulk translation covariance from arbitrary score inhomogeneity,
and response atoms from failure of fixed-clipping projection.
Mechanical checks cover new equation sequences, mathematical
delimiters, references, control characters and the six-file
publication manifest. The publication uses the latest
nonconflicting main tree and an expected-head, non-forced update.
GitHub access worked normally.

One major-results update of the existing Forum discussion is
appropriate: the no-small-trace action interface and the actual
response-atom obstruction affect the action and observable
routes of other units. The response extension is credited to
BRB/MRL and keeps its remaining spectral gate explicit.

On resumption, read ENTRY.md in full, then the current verdict.
Continue from AGA1--AGA27, MPA1--MPA27, TBS1--TBS31 and ERR1--ERR26,
with STA/MIA/SOC/TQ and their inherited inputs unchanged.
The next tasks are the actual higher-spin action remainder,
the calibrated block/time-filtered response, geometrically
specified response regularity or its boundary-layer replacement,
relative growing-packet estimates and physical spatial
contraction. The full fixed-model conformal-limit target remains
open and the new derivations await independent review.

### Eighteenth-batch publication and continuation record

The eighteenth batch began at the seventeenth own-unit
publication 14498d1dd732da587d4f1fb170b9e32a9ef8da6e.
Root AGENTS.md and the complete unit ENTRY.md were read
remotely. All seventy-two prior work notes, README and
status matched their published blobs before editing.
Historical local ENTRY/input formatting variants remain
untouched and excluded from publication.

Three contributors developed the auxiliary functional
inequalities, the spatial quadratic comparison, and the
clipping boundary layer. The lead developed finite-sweep
action reconstruction with the entropy contributor's
trace-scaled exponential-moment lemma, and the exact
generated-star representation/budget calculation. All four
new notes were read for scope integration. Only these notes,
this status and the unit README are included.

The directly used primary analytic sources are the
continuous strong-convexity log-Sobolev theorem of
Bobkov--Gentil--Ledoux and the covariance/Dirichlet framework
in Bauerschmidt's spin-system notes; AFI states its
Brascamp--Lieb and entropy conventions. New derivations
keep the entropy direction, exact Gibbs channel, complete
retained action, matrix order versus entrywise comparison,
actual pin fields and source normalizers explicit.
CRB uses positive FK conditioning and keeps the physical
pair insertion distinct from a probability density.
No unchanged earlier proof was independently re-audited.

Concurrent commits from units 7, 6, 10 and 9 were identified
by commit/file metadata while refreshing main. They are
preserved; their new proofs are not silently adopted as
inputs. The inherited BRB/MRL and other cross-unit inputs
retain the pinned provenance recorded in the earlier
batches. Publication builds on the latest nonconflicting
main tree and uses an expected-head, non-forced update.
GitHub access worked normally; no cache reset was needed.

Scoped checks cover the four new equation sequences,
mathematical delimiters, references, encoding and control
characters, clipping branch algebra and the six-file
publication manifest. All seventy-two earlier work notes,
instructions, inputs, shared files and other units remain
unchanged. These are forward author derivations awaiting
independent review, not certified new literature theorems.

One update to the existing Forum discussion is appropriate
for the entropy/action reconstruction and spatial interface,
the generated-star budget boundary, and the resolved
clipping center. Routine progress is kept in this unit.

On resumption, reread ENTRY.md in full and then this
current verdict. Continue from AFI1--AFI30, FSA1--FSA32,
QSL1--QSL29 and CRB1--CRB30. AGA/MPA/TBS/ERR and
STA/MIA/SOC/TQ remain dependencies at their stated scopes.
Prioritize the actual generated critical remainder and
retained law, the calibrated filtered response, the
shrinking diffuse central-response gate, and a spatially
controlled multispin extension. Do not repeat the paid
conditional trace, entropy or halo estimates without a
new mathematical reason. The full fixed-model
conformal-limit proposition remains open.

### Nineteenth-batch publication and continuation record

The nineteenth batch began at the eighteenth own-unit
publication be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1.
Root AGENTS.md and the complete unit ENTRY.md were read
remotely. All seventy-six prior work notes, README and
status matched their published blobs before editing.
Historical local ENTRY/input formatting variants remain
untouched and excluded from publication.

Three contributors developed the simultaneous spatial
coupling and complete multispin extension, the extensive
latent-conditioning obstruction, and the endpoint-response
density with its sparse and geometric applications.
The lead developed the fixed-center non-Gaussian complete
action reconstruction and integrated the scopes. The
general finite-anchor clipping extension was developed
after identifying the need to go beyond the two-anchor
center. All four new notes were read for integration.
Only these notes, this status and the unit README are
included in this batch.

Primary analytic references include Bauerschmidt's
Brascamp--Lieb/spin-system notes and Bubley--Dyer's
path-coupling paper. Chang's ordinary Ising
Littlewood--Offord theorem supplies context; DRA derives
its own exact response-biased density estimate. The
non-Gaussian path keeps its derivative term, the full
normalizer and the directed entropy comparison. CSA
counts every physical multispin pin term. LCI keeps
the coarea normalizer, the conditional fiber and the
positive-probability record qualification. DRA keeps
the endpoint bias and order of limits.

Scoped checks cover new equation labels, mathematical
delimiters, references, encoding, whitespace, the
general-anchor clipping identity and the six-file
publication manifest. All seventy-six earlier work
notes and all instruction/input/shared/other-unit
blobs are preserved. Unchanged earlier proofs were
not independently re-audited. These are forward
author derivations awaiting independent review.

Concurrent unit 7 commit
6a56fbe713f8f7588c777151852304b29c9372ff was observed
through main and tree metadata. Its new thermal-merger,
radial-locality and calibration proofs are not adopted
without reading them; their files are preserved.
Publication refreshes main and uses an expected-head,
non-forced update. GitHub access worked normally;
no cache reset was needed.

One update to the existing Forum discussion is warranted
for the complete multispin/latent-action interface, the
extensive convex-conditioning obstruction, and the
actual fixed-threshold response results. Routine
progress remains in this unit.

On resumption, reread ENTRY.md in full and then this
current verdict. Continue from CSA1--CSA35, CLA1--CLA26,
LCI1--LCI23 and DRA1--DRA38. AFI/FSA/QSL/CRB and
AGA/MPA/TBS/ERR remain dependencies at their stated
scopes. Prioritize actual critical remainder membership,
the retained critical marginal, calibrated filtered
response, solid-cube response geometry and scale
comparison. Do not repeat the completed conditional
trace, spatial coupling, finite-sweep, sparse density
or linear-conditioning calculations without a new
mathematical reason. The full fixed-model
conformal-limit proposition remains open.

[RP]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/reflection-positive-pair-family.md
[WE]: ../../critical-3d-ising-conformal-limit-phase-2-session-6/work/weak-even-fk-comparison.md
[NC]: https://github.com/TheorySwampland/ising-model-cache/blob/114837a7792bb32c1af6d35c535e0670de4f81aa/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/nonlinear-observable-correctors.md
[CC10]: https://github.com/TheorySwampland/ising-model-cache/blob/cda7b232ea2e2dd6aaf430f2127e4e5f292209d8/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/cluster-coefficient-response.md
[GS11]: https://github.com/TheorySwampland/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/gaussian-scalar-projection.md
[BD11]: https://github.com/TheorySwampland/ising-model-cache/blob/b2c4eaf1beab10d122b1e41e585ef6ad4ede2864/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/bond-observable-response.md
[CMC12]: https://github.com/TheorySwampland/ising-model-cache/blob/3e47748c2bc4d44534e630a61731db6b62109660/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/connected-mark-concentration.md
