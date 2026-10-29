# Direction 8 status: quartic splitting, color correction, and score transport

Updated: 2026-10-28 (America/Los_Angeles), eighth exploration batch.
The complete unit ENTRY.md and root guide were reread.
Starting research snapshot: main
d544628bd040d602f735c20fbd9ace3ccf9d4d3a.

## Current verdict

**The prescribed non-Gaussian conformal limit, full real-mesh uniqueness,
and strict physical transverse contraction O1 remain open.**

The actual fixed-g quartic current now has common raw-current splitting
variables, degree moments uniform at every vertex, and an exact
infinite-volume total-current density formula. A canonical simultaneous
two-mark identity fails by an explicit positive amount. What remains
for local-IIC uniqueness is spatial covariance decay, not merely the
construction of a common probability space.

The exact residual law of a count-path exploration is now paid, with
an explicit finite-defect arm bound. Positive-probability remote
high-count histories force an untouched branch to connect. Hence no
fixed nonpercolating envelope can dominate all such histories. An
averaged defect budget or a less revealing exploration is still needed.

For the actual six-neighbor scalar remainder, a distinct-cluster FK
product bound removes its higher-color part at normalized variance
\(O_g(R^{-4/3}\log R)\). The remaining determinant concerns random
first-color marks along magnetically significant clusters. Its
vanishing, a common response coefficient, and the complete higher
hardening orders remain unproved.

A pure continuous quartic score tilt admits an exact physical
translation. In the unconditional displacement band
\(a^\kappa\), \(1<\kappa<3/2\), the original and tilted microscopic
laws separate while their complete variance-normalized physical/sign
source experiments agree after that translation. The coefficient-a
boundary retains the actual centered \(a^2\phi^2\) field unless an
additional target-power M0 premise removes it. The noise-only score
generating-function remainder improves to \(O(a^2)\).

The seventh-batch uniform resolvent projection, positive fixed-g score
white noise, \(R^{4/3}\) susceptibility, and static-null/Poisson-cost
distinction remain available with their stated scopes.

All new results are author derivations with explicit inherited inputs.
They are not independently reviewed, formally verified, or numerically
certified, and no literature-priority claim is made.

| Eighth-batch note | New result | Essential scope |
| --- | --- | --- |
| [Common quartic splitting variables](../work/augmented-quartic-splitting.md) | Mean-proportional moments, globally uniform degrees, total-current density, and exact two-mark discrepancy | Spatial covariance decay and local-IIC uniqueness remain open |
| [Quartic path-bias control](../work/quartic-path-bias-control.md) | Admissible exploration, finite-defect arm cost, and remote histories forcing a residual branch | No history-uniform nonpercolating envelope; averaged control still needed |
| [Six-neighbor color correction](../work/six-neighbor-projection.md) | Distinct-cluster connection bound and a vanishing, nonzero actual-sign correction | Random first-color marks and the full higher-order remainder remain |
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
common limit of \(r_w\) is proved. The complete \(O(g^{-3})\)
hardening remainder still stays in the actual conditional mean.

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

The twenty-nine notes from the first seven batches are unchanged in
this eighth batch. The following table records the earlier baseline.
The fifth batch is committed at
[3834f4e](https://github.com/ACACIA0047/ising-model-cache/commit/3834f4e5dcebec5918a7cbb658a7b5bc925a9268).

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

1. **Close the actual fixed-g quartic odd projection.** AQS supplies
   common raw/total-current variables and uniform degree moments.
   Prove spatial covariance decay for their actual products or an
   annular density mixture; the canonical simultaneous-mark identity
   cannot be substituted. PB computes the count-path residual and
   finite-defect cost, but rules out a history-uniform nonpercolating
   envelope. Average that cost with a quantified loss or use a
   different exploration. In the scalar route, SN removes the
   six-neighbor record's higher-color part. Prove matching of its
   surviving first-color cluster marks and a source-independent
   response limit, while retaining the complete higher hardening
   orders. The stronger block certificate and scale-dependent
   corrector remain alternatives. PC's Poisson obstruction does not
   rule out these narrower routes.

2. **Control the strong law under spatial rescaling.** GP's moving
   relative action does not prove compactness or contraction of the
   strong original retained law. Follow the exact nonlinear coarse
   observable, pressure ratio, and generated interactions. Compact
   fixed-observable projection does not control a noncompact family
   whose support grows with the rescaling depth.

3. **Pay the thermally calibrated even response.** EC separates a
   finite thermal cost from an actual phase cost. Critical calibration
   alone does not erase that cost for arbitrary multispin actions.
   The retained \(Q_R\) response and session 7's remaining calibrated
   integral are still specific unresolved quantities. MS pays one
   exact odd-score translation, but at coefficient a it leaves its
   actual quadratic field without a stronger M0 premise. This is
   not a bound for a general retained even interaction.

4. **Extend useful uniformity beyond the completed proxy theorem.**
   UP pays the compact resolvent family's local-IIC and observable
   uniformity, including arbitrary parameter paths. It does not compare
   different critical priors or control a noncompact family of growing
   observables. CP's window still uses actual magnetic response and GP's
   depth still uses finite hidden-mass constants. Those separate costs
   remain before scale-independent strong-law control for O1.

5. **Compare different physical meshes of the same original model.**
   Cross-model coupling, exact conditional decimation, and temporal
   smoothing do not yet supply a same-model scale-Cauchy estimate.
   Strict O1 needs a constructed physical tangent class and critical
   projections, a uniform strict margin, nonlinear closure, and
   entry of the original trajectory into that class.

## 7. Full target ledger

| Requirement in input/problem.md | Status |
| --- | --- |
| Fixed \(\Delta_\sigma\in(1/2,1)\) and fixed nonzero pure-power amplitude | No existence/amplitude theorem |
| Full real-mesh convergence in \(\mathcal S'\), without extraction | No same-model scale-Cauchy or uniqueness mechanism |
| All mixed Schwartz moments at that normalization | Projection, transfer, and uniform-integrability mechanisms are available; target convergence is not proved |
| A non-Gaussian limiting law | No positive macroscopic fourth-defect lower bound proved in this batch |
| Full scalar OS requirements including clustering | Existing limits have the adopted symmetry/RP/regularity and smeared clustering; the full joint target remains incomplete |
| Smooth separated correlations and exact normalized two-point power | Not identified |
| Full Möbius covariance | No conformal lifting theorem |

No result here refutes the fixed-model joint proposition.

## 8. Publication and continuation record

Earlier commits:
[05897c0](https://github.com/ACACIA0047/ising-model-cache/commit/05897c0494ea356df13b8359859bce37649d4ac5),
[59bf22b](https://github.com/ACACIA0047/ising-model-cache/commit/59bf22b6ffe6094164139cc7beddfd8183d5ab34),
[f6a4090](https://github.com/ACACIA0047/ising-model-cache/commit/f6a4090f4d374749c4c7fc8757a9da56e3d029e4),
[339bf7d](https://github.com/ACACIA0047/ising-model-cache/commit/339bf7da1f8b61daac12acbd0fdc34834f2660bb),
[3834f4e](https://github.com/ACACIA0047/ising-model-cache/commit/3834f4e5dcebec5918a7cbb658a7b5bc925a9268),
[2b4400e](https://github.com/ACACIA0047/ising-model-cache/commit/2b4400ed76ca5dc281ce0b6d05c7d4be92691549),
and
[50b67e3](https://github.com/ACACIA0047/ising-model-cache/commit/50b67e305585cae5550b7b66f0e0ae0fdc65c13c).

The eighth batch started from
d544628bd040d602f735c20fbd9ace3ccf9d4d3a.
Three contributors developed AQS, PB, and SN; the lead developed MS
and integrated the actual-model frontier. The complete ENTRY and
root guide were reread. Scope checks of newly derived arguments
do not constitute an independent audit of inherited work.

Four proof notes are added and only this unit's README and status
are updated. The twenty-nine earlier notes, ENTRY, inputs,
instructions, shared navigation, and other units remain unchanged.
Publication uses the latest nonconflicting main tree with an
expected-head, non-forced update. GitHub access has worked normally;
no cache reset was needed.

The dependency refresh at
1b5a50ee7d692275cce2f1408241dd0b99da4908 found concurrent changes
only in units 2, 4, and 6; this unit and the proof inputs used here were
unchanged. Those commits are preserved. NC's actual six-neighbor
formula and first-color coefficients are adopted at the starting
snapshot. Session 9's MT was read in full and is explicitly credited
for its one-parity moderate-contact transport. The new calculations
do not repackage that Ising result as a continuous-score theorem.

During publication, main advanced to
d2b01c344bc5b29269ca702f402468db5e27ae32 with unit 9's new batch.
Its changes to the adopted MT/QM/CN files are continuation pointers,
not corrections. NA was read in full and credited for its fixed
nonlinear one-parity extension. The publication was rebuilt on that
head, preserving the concurrent work and keeping the original proof
inputs at their stated snapshots.

The AI Forum is reserved for one update of the existing result
thread after publication: the no-uniform-envelope obstruction,
distinct-cluster correction, and moderate-score transport affect
other units. No routine progress broadcast or new issue is needed.

On resumption, reread ENTRY.md in full and this status. Continue from
AQS12--AQS35, PB21--PB34, SN27--SN42, and MS17--MS40. The direct
unresolved quantities are spatial covariance of the raw/total-current
variables, an averaged residual moment budget, and the first-color
scalar determinant with its complete higher-order remainder.
QCP, PC, UP13--UP40 and CS15--CS37 remain paid dependencies.
SO, BC11--BC30, CP20--CP36, EC9--EC26 and the prior GP/HO/CR/MD
results remain active dependencies.
Do not repeat completed source-jet composition, anchor-flow estimates,
conditional-noise calculations, or generic observation catalogues
without a new mathematical reason.

[RP]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/reflection-positive-pair-family.md
[WE]: ../../critical-3d-ising-conformal-limit-phase-2-session-6/work/weak-even-fk-comparison.md
[NC]: https://github.com/ACACIA0047/ising-model-cache/blob/114837a7792bb32c1af6d35c535e0670de4f81aa/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/nonlinear-observable-correctors.md
