# Uniform odd projection on the compact critical resolvent family

Date: 2026-10-28, America/Los_Angeles. Seventh exploration batch.
Starting repository revision: `2b4400ed76ca5dc281ce0b6d05c7d4be92691549`.
Status: author derivations, adopting the explicitly listed earlier author
proofs. Not independently reviewed or formally certified. No literature
novelty claim is made.

## 1. Result, dependencies, and model boundary

The fixed-model projection in [SO] can be made uniform over a sufficiently
small **closed** interval of resolvent parameters, including the original
NN model at zero. The missing uniform input is supplied here: the actual
critical states depend continuously on the parameter, and critical FK
no-arm probabilities converge uniformly by compactness. The long edges
must be truncated before applying that compactness argument. No uniform
mixing assumption or quantitative critical exponent is introduced.

The resulting statements are:

1. The critical curve is Lipschitz on the parameter interval. Critical
   spin states, finite-edge current laws, and local current IIC laws are
   continuous in the appropriate weak or local total variation topology.
2. Single-current local convergence and the two-end decoupling used in
   SO are uniform in the parameter. Odd projection coefficients vary
   continuously, and odd field projection is uniform on every
   precompact set in the summable-oscillation norm.
3. These conclusions hold along **arbitrary** parameter paths
   `tau=tau(a)` in the interval. In the actual joint resolvent law, the
   variance-normalized labels, normalized physical field, and actual
   sitewise signs match uniformly, with their own continuous amplitude
   factors. Bounded source experiments match as well.

Every model is at its **own actual critical parameter**, and its field is
normalized by its **own actual reference variance**. This is a theorem
about observables within each resolvent model. It does not identify
different resolvent priors with each other or with the NN prior at a
common mesh. In particular, it does not prove a common continuum law,
a pure-power normalization, conformal invariance, or the corresponding
fixed-strength theorem for the actual quartic sign marginal.

Frozen dependencies are as follows.

- [RP], RP6--RP10, RP17--RP18, RP22 and Section 5.1: exact resolvent
  family and fresh-box/free-state identification; critical uniqueness;
  uniform covariance and transfer-spectrum inputs. These retain their
  author-proof status.
- [WE], WE1--WE7 and WE26--WE29: the complete even-interaction norm and
  comparison around any positive pair law with a uniformly positive NN
  backbone. Its extra positive edges are allowed to have zero strength.
- [SO], Sections 3--6: the paid infinite-range current argument and
  bounded parity insertion, including its first-entry-edge and tested
  even-current-edge estimates. We reuse that completed proof and track
  the newly needed parameter uniformity; we do not re-audit it here.
- [CP], CP17 and CP21--CP23: the Hilbert-valued form of the arbitrary-pair
  odd moment comparison and the covariance-to-field argument. The
  parameter-dependent covariance input is proved below. The
  law-independent local truncation in [QM] supplies completion in the
  oscillation norm.
- [DT], Section 2.1 and the comment before Proposition 2.2, supplies the
  susceptibility threshold and finite-size criterion for summable
  positive pair interactions. [ADCS], Proposition 1.3, Corollary 1.4 and
  Theorem 1.2, is the critical-continuity input already used in RP.
  Panis's stated NN current theorems are not being cited as a uniform
  theorem about this family; the extension is through SO's author proof.

All model-independent constants below may depend on a sufficiently small
fixed endpoint `tau_0`, on the reference bump, and on the displayed local
supports. No constant is allowed to depend on the variable `tau`.

## 2. A continuous compact critical family, including zero

Put `I=[0,tau_0]` and, as in RP,
\[
 a_\tau=1-\frac{3\tau}{8},\qquad
 q_\tau=\frac{\beta_I\tau}{8a_\tau},\qquad
 C_\tau=(I-q_\tau A)^{-1},\qquad
 Z_\tau=\frac1{1-6q_\tau}.
 \tag{UP1}
\]
For positive tau put `lambda_tau=a_tau/q_tau`. Define the spin pair
kernel by its extension through zero:
\[
 K_\tau(x,y)=a_\tau\sum_{n\ge1}q_\tau^{\,n-1}(A^n)_{xy},
 \quad x\ne y;
 \qquad K_0(x,y)=\mathbf1_{\{|x-y|_1=1\}}.
 \tag{UP2}
\]
Thus `K_tau=lambda_tau C_tau` off the diagonal when tau is positive.
The linear-temperature pair law has couplings `beta K_tau`; its actual
critical point is `beta_R(tau)`, with `beta_R(0)=beta_I`. Write
\[
 j_\tau(x,y)=\beta_R(\tau)K_\tau(x,y),\qquad
 \mu_\tau=\mu_{j_\tau},\qquad
 G_\tau(x)=\mu_\tau(s_0s_x).
 \tag{UP3}
\]
RP supplies uniqueness of each critical state, including zero. Shrink
`tau_0` so that `a_tau>=1/2`, `6q_tau<=1/2`, and the RP critical corridor
is contained in a fixed positive compact temperature interval `J`.

### 2.1 Complete-norm continuity and a Lipschitz critical curve

For a finite box D, the **fresh auxiliary** spin kernel is
\[
 K_{\tau,D}(x,y)
   =a_\tau\sum_{n\ge1}q_\tau^{\,n-1}(A_D^n)_{xy},\qquad x\ne y.
 \tag{UP4}
\]
Use the pair action `U^R_{beta,tau,D}=(beta/2)sum_{x!=y}
K_{tau,D}(x,y)s_xs_y`. Assign each walk contribution to the complete
connected set of vertices visited by that walk, even though the spin
monomial uses only its two endpoints. Delete equal-endpoint constants.
This is the complete connected-support convention required by WE.

Choose the WE exponent kappa for a uniform lower NN backbone strength
`j_*>0` valid throughout J. Shrink the interval once more so that
`6 exp(kappa) q_tau_0<1`. The number of length-n oriented walks whose
visited set contains a fixed site is at most `(n+1)6^n`. Also
\[
 \left|\partial_\tau(a_\tau q_\tau^{n-1})\right|
 \le |a'_\tau|q_\tau^{n-1}
       +a_\tau(n-1)q_\tau^{n-2}|q'_\tau|.
 \tag{UP5}
\]
The second term is absent for n=1; for n=2 it has its usual continuous
value at zero. Multiplication by `exp(kappa(n+1))`, followed by summation
over n, is uniformly finite. Since beta ranges in J, this proves
\[
 \boxed{\sup_{D,\,\beta\in J}
 \|U^R_{\beta,\tau,D}-U^R_{\beta,\sigma,D}\|_\kappa
       \le C_\kappa|\tau-\sigma|.}
 \tag{UP6}
\]
This is an estimate for the complete interaction, not its truncation to
the first few walks.

Apply WE with reference pair interaction `beta K_sigma,D` and perturbation
`U^R_{beta,tau,D}-U^R_{beta,sigma,D}`. Its lower and upper pair envelopes
change only the NN backbone couplings by at most `C|tau-sigma|`.
For every NN edge, `K_sigma,D>=a_sigma>=1/2`; for every other edge it is
nonnegative. Therefore ordinary pair monotonicity puts these envelopes
between the same sigma model at temperatures
`beta-h` and `beta+h`, where `h=C_1|tau-sigma|`. For every spin monomial,
\[
 \langle s_B\rangle^{{\rm fresh},D}_{\beta-h,\sigma}
 \le\langle s_B\rangle^{{\rm fresh},D}_{\beta,\tau}
 \le\langle s_B\rangle^{{\rm fresh},D}_{\beta+h,\sigma}.
 \tag{UP7}
\]
Here beta and its small shifts remain in J; choose a smaller interior
corridor around all the critical points if needed. Small tau_0 makes
WE's norm threshold hold for every pair in I. Equivalently one may first
compare sufficiently close parameters and concatenate the resulting
critical-parameter bounds.

**Thermodynamic-limit payment.** UP4 is not the restriction to D of the
infinite covariance `C_tau`. Walks in UP4 stay in D, so their supports
really lie in the finite NN backbone to which WE is applied. RP10
identifies the limit of these fresh-box spin states with the ordinary
free state for the full kernel UP2: for each inner box, use the paths
inside that box for a lower comparison, and use the restriction of the
infinite kernel for an upper comparison; then take the two volumes in
order. This works at each fixed beta, tau and sigma. Passing UP7 to
these limits needs no uniform thermodynamic-limit rate.

Summing the resulting infinite-volume two-point comparison gives the
same inequality for free susceptibilities. The general-pair sharpness
input identifies their finiteness threshold with the actual critical
point, exactly as in RP18. Consequently
\[
 \boxed{|\beta_R(\tau)-\beta_R(\sigma)|
                    \le C_1|\tau-\sigma|,\qquad \tau,\sigma\in I.}
 \tag{UP8}
\]
In particular the critical kernels are continuous in the row `ell^1`
norm and have a common exponential tail:
\[
 \sum_z|j_\tau(0,z)-j_\sigma(0,z)|\le C|\tau-\sigma|,
 \qquad \sup_\tau\sum_z e^{c|z|_\infty}j_\tau(0,z)\le C.
 \tag{UP9}
\]
Nearest-neighbor couplings have a uniform positive lower bound. No
monotonicity in tau has been asserted; UP7 is the signed complete-norm
comparison that replaces it.

### 2.2 Continuity of the actual critical spin and FK laws

Suppose `tau_k->tau`. Spin configurations form a compact product space,
so any subsequence of `mu_tau_k` has a weakly convergent further
subsequence. For a finite set Lambda, UP9 makes its DLR kernels converge
uniformly over all exterior configurations. Indeed the difference of
the finite-volume conditional energies is at most
`C|Lambda|sum_z|j_tau_k(0,z)-j_tau(0,z)|`. Their uniformly summable tails
also make the limiting kernels quasilocal. Passing the DLR identities
to a weak subsequential limit therefore gives a Gibbs state for
`j_tau`. Critical uniqueness identifies it with `mu_tau`. Thus
\[
 \boxed{\tau\longmapsto\mu_\tau\text{ is weakly continuous on }I.}
 \tag{UP10}
\]
In particular every finite spin moment is continuous, even at tau=0.
This argument uses uniqueness at the limiting parameter, not a
uniform finite-volume mixing estimate.

Construct the canonical Edwards--Sokal law by first sampling `s` from
`mu_tau` and then opening edges independently with conditional
probabilities
\[
 p_\tau(x,y)\mathbf1_{\{s_x=s_y\}},\qquad
 p_\tau(x,y)=1-e^{-2j_\tau(x,y)}.
 \tag{UP11}
\]
This is the actual infinite-volume critical FK law `phi_tau`. Equality
of the critical spin free and plus states identifies the FK free and
wired laws through their finite-edge Edwards--Sokal marginals. The
critical zero-magnetization conclusion of RP/ADCS implies no infinite
FK cluster. Every finite-edge FK cylinder probability is continuous in
tau by UP9--UP11.

For fixed integers `n<N`, set
`F_{n,N}(tau)=phi_tau(B_n<->B_N^c)`, where `B_r` is the ell-infinity
box and connectivity is by endpoints of open edges. This event is not
a cylinder: an edge exiting B_N can have an arbitrarily remote other
endpoint. Let `F^{(L)}_{n,N}` require the first exit endpoint to lie in
`B_L`, for `L>N`. A path before its first exit stays in B_N, so this
truncation is a finite-edge event. UP9 and `p<=2j` give
\[
 0\le F_{n,N}(\tau)-F^{(L)}_{n,N}(\tau)
 \le\sum_{u\in B_N,\,v\notin B_L}p_\tau(u,v)
 \le C|B_N|e^{-c(L-N)}.
 \tag{UP12}
\]
The last estimate is uniform in tau. Hence `F_{n,N}` is a uniform limit
of continuous functions, and is continuous. For each tau these
functions decrease to zero as `N->infinity`, by absence of infinite
clusters. Their decay is uniform on I:
\[
 \boxed{\forall n<\infty:\qquad
 \alpha_n(N):=\sup_{\tau\in I}
       \phi_\tau(B_n\leftrightarrow B_N^c)\longrightarrow0.}
 \tag{UP13}
\]
For clarity, fix epsilon. At each tau choose an N with
`F_{n,N}(tau)<epsilon`; continuity supplies a neighborhood where the
same strict inequality holds. A finite subcover and the largest of
its finitely many N's prove UP13. This is the decreasing-function
compactness argument, with the otherwise missing long-edge cylinder
approximation paid by UP12. It supplies no numerical rate.

## 3. Uniformizing the completed current argument

All currents in this section are those of the **actual infinite pair
kernel** `j_tau`. Their finite graph approximations restrict that kernel
to a box. They are not the fresh auxiliary currents used for UP7.

### 3.1 Uniform numerical and geometric inputs

The SO5 finite-size criterion, UP9, and the uniformly NN-comparable
infrared bound RP17/RP22 give, with uniform constants,
\[
 \frac{c}{(1+|x|_\infty)^2}\le G_\tau(x)
       \le\frac{C}{1+|x|_\infty},\qquad
 cr\le\chi_{\tau,r}\le Cr^2,\qquad
 \chi_{\tau,R}\le C(R/r)^2\chi_{\tau,r}.
 \tag{UP14}
\]
To check the lower constant, SO's cut estimate uses only
`sum_z |z|_1 j_tau(0,z)` and the uniform exponential tail. Its finitely
many small-distance covariances are bounded below by products of the
uniformly positive NN edge correlations. Thus no hidden parameter
minimum is being assumed in UP14.

The four regular-scale constants in SO Section 3 can consequently be
chosen uniformly. Its transfer/MMS gradient deduction is numerical
once these constants and the positive transfer spectrum are given.
The good-scale counting argument uses only the constants in UP14 and
fixed geometric `K,T`. It follows that for every `m,k` there is a finite
`M=M(m,k)`, independent of tau, containing k well-separated regular
radii beyond m for every model. **The selected radii may depend on
tau.** The proof needs a common enclosing interval, not one set of
radii regular for all models.

The remaining estimates in SO have the following uniform inputs.

| Current step in SO | Uniform bound or input here |
| --- | --- |
| SO17 concentration | `C/k`, using the common regular-scale constants |
| SO19 first entry into B_r | `C(1+r)^2/m+C(1+r)^3 exp(-cm)` from UP9 and UP14 |
| SO19a tested positive even edges | `C(1+r)^3 exp(-cr)` from the same tail and covariance lower bound |
| SO20 residual crossing | The preceding two bounds plus `alpha_n(r)` |
| SO21 outer crossing for sources in B_M | `alpha_M(N)/[c(1+2M)^(-2)]` |

The last row explicitly pays the source denominator uniformly; it is
not enough to say that it is positive separately at each tau.

Fix an inner radius n and an error epsilon. First choose a common r
using UP13 and the SO19a term, then a common m large enough for the
SO19 term and `m>=1000n`. Choose a common k for the concentration
error. The preceding good-scale count supplies a common M enclosing
the needed model-dependent regular lists. Finally choose a common N
using `alpha_M(N)` and the displayed denominator. Increase N to pay
the geometric `M/N` errors. With this order, SO22 gives
\[
 \left|P_\tau^{xy}(E\cap F)
   -\sum_u\delta_{\tau,xy}(u)
             P_\tau^{xu}(E)P_\tau^{uy}(F)\right|\le\epsilon
 \tag{UP15}
\]
uniformly in tau, `x in B_n`, sufficiently remote y, all events E on
edges inside B_n, and all events F on edges outside B_N. The weights
are SO22's probability weights on the selected regular annuli within
B_M. All large-scale choices in this assertion are independent of
tau; neither the weights nor the regular radii must be continuous.

### 3.2 Uniform local current IIC and two-end mixing

Here is the additional quantifier check in the passage from UP15 to
SO23. Restrict y and y' first to regular annuli of their own model.
For the selected intermediate list, regular gradients replace each
weight `delta_tau,xy` by the weight proportional to `G_tau(u-x)` on
its full annulus, with error `CM/|y|`, uniformly in tau. These new
weights do not depend on the remote endpoint. Set F to the full event
in UP15 and compare the two endpoint laws. Their restrictions to any
fixed finite inner edge set are uniformly Cauchy in total variation
along all sufficiently remote regular endpoints. Each model has
arbitrarily distant such endpoints by the good-scale count. This
defines its local limiting law with a common convergence threshold
along regular endpoints.

Next choose the intermediate lower radius m beyond that common
threshold. Every selected u is in a regular annulus; its inner law
is uniformly close to the just constructed limit. For an arbitrary
remote y, UP15 with F full is a probability-weighted average of these
inner laws, up to epsilon. This proves
\[
 \boxed{\sup_{\tau\in I}\sup_{|y|_\infty\ge N}
  \|P_\tau^{0y}|_F-P_\tau^{0\infty}|_F\|_{\rm TV}
                   \longrightarrow0\quad(N\to\infty)}
 \tag{UP16}
\]
for every fixed finite edge set F. The events in the preceding
estimates are arbitrary on that set, so this is total variation,
including the integer-valued counts. Completeness of total variation
and consistency of the finite marginals produce a local current law.
No assertion about infinite-cluster events under that local limit is
needed or added.

Finally choose the intermediate endpoints beyond the same threshold
in UP15. Replace `P_tau^{xu}(E)` and `P_tau^{xy}(E)` by their common
local limit. The version of UP15 with E full then gives
\[
 \boxed{\sup_{\tau\in I}
 |P_\tau^{xy}(E\cap F)-P_\tau^{xy}(E)P_\tau^{xy}(F)|
                         \longrightarrow0}
 \tag{UP17}
\]
as the separating outer radius tends to infinity, with the same
inner-source and outer-endpoint scope as SO24. The supremum also
covers the permitted inner and outer events and remote endpoints.
This is the uniform single-current input needed for two bounded odd
insertions. It is stronger than selecting a sufficiently slow diagonal
after a sequence of fixed-model conclusions.

### 3.3 Continuity of current laws: an edge-removal identity

Weak spin continuity by itself should not be silently identified with
current continuity. Let F be a finite edge set, let `m in N^F`, and
let S be a fixed finite even source set. Finite graph expansion with
the edges F removed gives exactly
\[
 P_\tau^S(n_F=m)=
 \frac{\prod_{e\in F}j_\tau(e)^{m_e}/m_e!}{\mu_\tau(s_S)}
 \mu_\tau\left[
  s_{S\mathbin\triangle\partial m}
       \exp\left\{-\sum_{e\in F}j_\tau(e)s_{e^-}s_{e^+}\right\}
          \right].
 \tag{UP18}
\]
For the infinite law, first apply this identity to restricted finite
graphs and pass to their spin free limits. It also constructs the
finite current marginals. Use `0^0=1`; at tau=0 any positive count on
a non-NN edge has probability zero, exactly as required.

For fixed S, NN paths and GKS give
`inf_tau mu_tau(s_S)>0`. The right side of UP18 is therefore
continuous by UP9--UP10. To pass from individual count probabilities
to total variation, the exact finite-edge generating identity gives,
for every fixed positive t,
\[
 \begin{split}
 E_{P_\tau^S}e^{t\sum_{e\in F}n_e}
 &=\frac{\mu_\tau\left[s_S
     e^{(e^t-1)\sum_{e\in F}j_\tau(e)s_{e^-}s_{e^+}}\right]}
                  {\mu_\tau(s_S)}\\
 &\le \frac{\exp\{(e^t-1)\sup_{\sigma\in I}
                             \sum_{e\in F}j_\sigma(e)\}}
                  {\inf_{\sigma\in I}\mu_\sigma(s_S)}<\infty.
 \end{split}
 \tag{UP19}
\]
The tail bound is uniform. A finite truncation of the count alphabet
now proves total variation continuity of `P_tau^S|_F`. Take fixed
endpoints `y_N=N e_1` and then apply the uniform limit UP16:
\[
 \boxed{\tau\longmapsto P_\tau^{0\infty}|_F
              \text{ is continuous in total variation.}}
 \tag{UP20}
\]
This proof pays both the current thermodynamic limit and the endpoint
limit. It does not interchange them without a uniform estimate.

## 4. Continuous coefficients and uniform odd projection

For odd quasilocal O use SO's norm
\[
 \delta_iO=\tfrac12\sup_s|O(s^{i,+})-O(s^{i,-})|,
 \qquad \mathcal A(O)=\sum_i\delta_iO.
 \tag{UP21}
\]
For a finite odd monomial, choose the finite NN parity insertion
SO25. Its factors are powers of `tanh j_tau(e)` and its inverse. The
NN lower bound makes the insertion uniformly bounded; its coefficients
are continuous in tau. UP16--UP17, followed by the finite Walsh
expansion, therefore give for every fixed pair of local odd O,P
\[
 \begin{split}
 &\sup_\tau\sup_{|x|_\infty>R}
 \left|\frac{\mu_\tau(O_0s_x)}{G_\tau(x)}-\ell_\tau(O)\right|
                          \longrightarrow0,\\
 &\sup_\tau\sup_{|x|_\infty>R}
 \left|\frac{\mu_\tau(O_0P_x)}{G_\tau(x)}
                         -\ell_\tau(O)\ell_\tau(P)\right|
                          \longrightarrow0.
 \end{split}
 \tag{UP22}
\]
UP20 and the continuous parity insertions make `ell_tau(O)` continuous
for every local O. SO's shifted-spin argument and arbitrary-pair
covariance inequality then give, uniformly,
\[
 \ell_\tau(s_u)=1,\qquad
 |\ell_\tau(O)|\le\mathcal A(O),\qquad
 \ell_\tau(O\circ\text{translation})=\ell_\tau(O).
 \tag{UP23}
\]
For `R_tau=O-ell_tau(O)s_0`, the bounded insertion proof, including
overlapping supports, also gives
\[
 |\mu_\tau(R_{\tau,0}R_{\tau,x})|\le C_OG_\tau(x),\qquad
 e_O(L):=\sup_{\tau,\,|x|_\infty>L}
   \frac{|\mu_\tau(R_{\tau,0}R_{\tau,x})|}{G_\tau(x)}
                                  \longrightarrow0.
 \tag{UP24}
\]
The finite-support constant is uniform because all its parity marks
use finitely many NN edges with the same positive lower bound.

Average outside a growing box against independent fair signs to get
the local approximation `O_L`. QM's law-independent argument gives
`A(O-O_L)->0`. UP23 extends ell_tau uniquely and contractively to the
odd quasilocal completion, uniformly in tau. A uniform limit of the
local coefficient functions is continuous. More precisely,
\[
 \boxed{(\tau,O)\longmapsto\ell_\tau(O)
 \text{ is jointly continuous on }I\times\mathcal K}
 \tag{UP25}
\]
for every `A`-precompact family K whose closure is in that completion.
Use `|ell_tau(O)-ell_sigma(P)|<=A(O-P)
+|ell_tau(P)-ell_sigma(P)|` and a finite net. No differentiability or
Lipschitz bound for ell_tau is asserted.

### 4.1 A uniform theorem for the full random distributions

Fix a nonnegative smooth bump `f_0`, at least one on a sufficiently
large unit cube. Use the actual-model reference variance and the fixed
weighted Hilbert spaces
\[
 \begin{split}
 v_{a,\tau}&=\mu_\tau\left(\sum_xf_0(ax)s_x\right)^2,
       &b_{a,\tau}&=v_{a,\tau}^{-1/2},\\
 \mathcal H&=\{f:\langle z\rangle^4f\in H^2(\mathbb R^3)\},
       &\mathcal E&=\mathcal H^*.
 \end{split}
 \tag{UP26}
\]
UP14 yields `v_{a,tau}>=c a^{-4}`, uniformly for small real a, so
\[
 \sup_\tau b_{a,\tau}^2a^{-3}\le Ca\longrightarrow0.
 \tag{UP27}
\]
Let
\[
 \Phi_{a,\tau}^s=b_{a,\tau}\sum_xs_x\delta_{ax},\qquad
 \mathcal O_{a,\tau}^O=b_{a,\tau}\sum_xO_x\delta_{ax}.
 \tag{UP28}
\]
Sobolev evaluation gives `||delta_z||_E<=C<z>^{-4}`. Comparing
macroscopic cube sums with the reference bump, using nonnegative
covariance and stationarity, bounds the spin variance of this
integrable weight by `C v_{a,tau}`, uniformly. The arbitrary-pair
odd moment comparison consequently has the Hilbert form
\[
 \|\mathcal O_{a,\tau}^O\|_{L^p(\mu_\tau;\mathcal E)}
                    \le C\sqrt p\,\mathcal A(O),\qquad p\ge2.
 \tag{UP29}
\]
To see that the constant is dimension-free, project onto finitely
many orthonormal coordinates of E and use the scalar comparison in
each. The sum of its variance proxies is bounded by
`A(O)^2` times the spin variance of the evaluation-norm weight, by
`sum_j |<h_x,e_j><h_y,e_j>|<=||h_x||||h_y||` and Cauchy--Schwarz
for translated spin weights. Minkowski applied to the sum of squared
coordinates and then finite-coordinate approximation give UP29.
This is the CP17 argument, now with the uniform actual-model envelope.

For a fixed local O, expand the squared E norm of its residual field.
For displacements larger than L, UP24 bounds the sum by `C e_O(L)`.
For each near displacement, Cauchy--Schwarz on the sampled evaluation
weights bounds the contribution by `C_O b_{a,tau}^2 a^{-3}`. Thus
\[
 \sup_\tau
 \|\mathcal O_{a,\tau}^O-\ell_\tau(O)\Phi_{a,\tau}^s
                         \|_{L^2(\mu_\tau;\mathcal E)}^2
       \le C e_O(L)+C_Oa(1+L)^3.
 \tag{UP30}
\]
First take a to zero at fixed L, then L to infinity. UP29 and
interpolation give every fixed finite p. Local approximation and a
finite net in K give the uniform field theorem
\[
 \boxed{\eta_{\mathcal K,p}(a):=
 \sup_{\tau\in I}\sup_{O\in\mathcal K}
 \|\mathcal O_{a,\tau}^O-\ell_\tau(O)\Phi_{a,\tau}^s
                   \|_{L^p(\mu_\tau;\mathcal E)}
                   \longrightarrow0,
        \qquad 1\le p<\infty.}
 \tag{UP31}
\]
The supremum is **outside** the expectation. This does not assert
convergence of the random supremum over an arbitrary compact class;
that would need a separate entropy argument. Since `S` embeds
continuously into H, UP31 implies the corresponding tested-field
statements and distributional coupling in `S'`.

There is no relation to impose between `tau(a)` and a in UP31. If in
addition `tau(a)->tau_*` and `O_a->O_*` in A, UP25 identifies the
limiting scalar as `ell_tau_*(O_*)`. The label field itself has not
been proved to have a unique continuum limit along that path.

The normalization is essential to the statement. Replacing b by a
common scalar `c_a` multiplies the bound for a given model by
`d_{a,tau}=c_a sqrt(v_{a,tau})`. Projection transfers whenever those
factors remain bounded on the chosen path or parameter set. This
note neither proves that they converge nor identifies them with a
fixed power of a. Standard GHS fourth-moment and Paley--Zygmund bounds
show that tightness of the corresponding reference-bump field would
already force these factors to remain bounded; no such tightness at
a proposed pure power is assumed here.

### 4.2 Bounded whole-source experiments

For a finite collection `O_j in K`, `f_j in H`, and real coefficients
with `sum_j |t_j| ||f_j||_H<=r`, put
\[
 X=\sum_jt_j\langle\mathcal O_{a,\tau}^{O_j},f_j\rangle,
 \qquad
 Y=\left\langle\Phi_{a,\tau}^s,
                  \sum_jt_j\ell_\tau(O_j)f_j\right\rangle.
 \tag{UP32}
\]
UP29 gives uniform Gaussian moment envelopes for X,Y, and UP31 gives
`||X-Y||_4<=r eta_K,4(a)`. These bounds do not depend on the number
of terms. For real sources let `P^X,P^Y` be their ordinary
exponential tilts of the same actual prior `mu_tau`. Along
`S_t=Y+t(X-Y)`, zero mean and Jensen give `E exp(S_t)>=1`.
Differentiating the log partition function yields
\[
 \begin{split}
 D(P^X\Vert P^Y)+D(P^Y\Vert P^X)
 &=\int_0^1\operatorname{Var}_{P^{S_t}}(X-Y)\,dt\\
 &\le C_r\|X-Y\|_4^2
 \le C_r\eta_{\mathcal K,4}(a)^2\longrightarrow0.
 \end{split}
 \tag{UP33}
\]
The middle bound is Cauchy--Schwarz and the uniform exponential
envelope. Thus total variation and log-normalizer differences vanish
uniformly. The same moment and exponential bounds give convergence
of all fixed mixed moments and of Laplace transforms on bounded
complex source sets. Data processing applies to observations of any
joint fields used here. These are comparisons of ordinary tilts under
the same actual prior; no changing-prior assertion is hidden in them.

## 5. Uniform normalized physical-field and true-sign conversion

For positive tau use the exact actual critical joint law from RP/SO:
\[
 z=\kappa_\tau C_\tau s+\xi_\tau,\qquad
 \kappa_\tau=\sqrt{\beta_R(\tau)\lambda_\tau},\qquad
 \xi_\tau\sim N(0,C_\tau)\text{ independent of }s,\qquad
 \zeta=z/\kappa_\tau,\quad u_x=\operatorname{sign}z_x.
 \tag{UP34}
\]
At tau=0 define `zeta=u=s`. The divergent auxiliary quantity kappa
does not define a raw z field at zero; the continuous object here is
the normalized physical field zeta.

The label records relevant to these two observables are
\[
 L_\tau(s)=(C_\tau s)_0,\qquad
 O_\tau(s)=E(u_0\mid s)
     =2\Phi\left(\frac{\kappa_\tau(C_\tau s)_0}
                         {\sqrt{C_\tau(0,0)}}\right)-1.
 \tag{UP35}
\]
At zero both records are `s_0`. The uniform resolvent tail makes
`tau->L_tau` continuous in A. On every interval bounded away from
zero, the Gaussian distribution function, UP8--UP9, and a uniform
summable bound on the coordinate oscillations make `tau->O_tau`
continuous in A: first truncate the common oscillation tail, then
use uniform convergence of the functions on the remaining finite
coordinates. At zero, SO36--SO37 give the stronger bound
\[
 \mathcal A(O_\tau-s_0)\le C e^{-c/\tau}.
 \tag{UP36}
\]
Here the constants are uniform: the off-diagonal resolvent row sum
is at most 1/3, the critical temperature lies in J, and
`kappa_tau^2` is comparable to `1/tau`. Thus both record families are
A-compact, and UP23/UP25 imply
\[
 \ell_\tau(L_\tau)=\sum_yC_\tau(0,y)=Z_\tau,\qquad
 \theta_\tau:=\ell_\tau(O_\tau)\text{ is continuous},\qquad
 |\theta_\tau-1|\le Ce^{-c/\tau},\quad\theta_0=1.
 \tag{UP37}
\]
Shrink tau_0 one last time so that `inf_tau theta_tau>0`. Absolute
summability and UP23 justify the first equality; it is not an
unproved identification of a physical sign with a label.

SO40's conditional Gaussian coordinate inequality has constant
`D_tau=Z_tau/C_tau(0,0)<=C` uniformly. Therefore for every finite real
weight array w, conditionally on any s,
\[
 E\left[e^{t\sum_xw_x(u_x-O_{\tau,x}(s))}\mid s\right]
          \le e^{Ct^2\sum_xw_x^2}.
 \tag{UP38}
\]
Apply its scalar moment bound to Hilbert coordinates, and sum their
variance proxies as in UP29. The physical Gaussian residual is
treated by `||C_tau||_{ell^2->ell^2}<=Z_tau` and the uniform bound on
`kappa_tau^{-1}`. UP27 gives, for every fixed finite p,
\[
 \begin{split}
 \left\|b_{a,\tau}\sum_x
       [u_x-O_{\tau,x}(s)]\delta_{ax}\right\|_{L^p(\mathcal E)}
       &\le C\sqrt p\,a^{1/2},\\
 \left\|b_{a,\tau}\sum_x
       \kappa_\tau^{-1}\xi_{\tau,x}\delta_{ax}\right\|_{L^p(\mathcal E)}
       &\le C\sqrt p\,a^{1/2}.
 \end{split}
 \tag{UP39}
\]
At zero both residuals are defined as zero. These estimates include
all correlations of the physical sign noise; conditional independence
of the signs has not been assumed.

Apply UP31 to the compact families in UP35, and add UP39. With the
normalization b from UP26, define `Phi^u=b sum_x u_x delta_ax` and
`Phi^zeta=b sum_x zeta_x delta_ax` on each actual joint law. The
conclusion is
\[
 \boxed{\begin{split}
 \sup_{\tau\in I}
 \|\Phi_{a,\tau}^{u}-\theta_\tau\Phi_{a,\tau}^{s}
                                      \|_{L^p(\mathcal E)}&\to0,\\
 \sup_{\tau\in I}
 \|\Phi_{a,\tau}^{\zeta}-Z_\tau\Phi_{a,\tau}^{s}
                                      \|_{L^p(\mathcal E)}&\to0,\\
 \sup_{\tau\in I}
 \left\|\Phi_{a,\tau}^{\zeta}
             -\frac{Z_\tau}{\theta_\tau}\Phi_{a,\tau}^{u}
                                      \right\|_{L^p(\mathcal E)}&\to0.
 \end{split}}
 \tag{UP40}
\]
The fields in each line live on their original joint law UP34. The
supremum ranges over their norms, not over an invented common sample
of all parameter values. Their uniform moment envelopes and residual
L4 bounds also give the ordinary whole-source comparison UP33 for
these physical, sign and label sources.

In particular UP40 is valid for every choice `tau=tau(a)` in I. It
requires neither a lattice-spacing window nor a slow parameter
diagonal. What remains unproved is equality of the **different
critical priors** as tau varies on that path. The QF/RP cross-model
windows continue to have that separate role. The compactness method
here provides no numerical projection rate, no fixed-strength
quartic-current IIC theorem, and no resolution of the unit's original
conformal-limit target.

## 6. Frozen references

[SO]: soft-odd-projection.md
[CP]: changing-law-odd-projection.md
[RP]: https://github.com/TheorySwampland/ising-model-cache/blob/2b4400ed76ca5dc281ce0b6d05c7d4be92691549/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/reflection-positive-pair-family.md
[WE]: https://github.com/TheorySwampland/ising-model-cache/blob/2b4400ed76ca5dc281ce0b6d05c7d4be92691549/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/weak-even-fk-comparison.md
[QM]: https://github.com/TheorySwampland/ising-model-cache/blob/2b4400ed76ca5dc281ce0b6d05c7d4be92691549/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/quasilocal-odd-matching.md
[DT]: https://arxiv.org/abs/1502.03050
[ADCS]: https://www.unige.ch/~duminil/publi/Ising3d.pdf
