# Cluster-walk smoothing and the invariant mean of the complete amplitude mark

Date: 2026-10-28, America/Los_Angeles. Tenth exploration batch.
Starting main: cda7b232ea2e2dd6aaf430f2127e4e5f292209d8.
The root guide and complete unit ENTRY were read.
Status: author derivations with the inherited inputs identified below;
not an independent review, formal certification, or priority claim.

## 1. Result and the new remaining object

The previous [complete mean note](full-mean-color-projection.md), FC,
reduced the physical/sign scalar problem to exact first-color marks.
The subsequently published session 7
[cluster coefficient note, CC][CC] makes those marks uniformly
quasilocal in the bonds, proves the needed fixed-bond amplitude
estimates, and removes the leading open-degree channel by an exact
bond response. Those advances are adopted here, not repeated.

This note proves three further statements.

1. The entire corrected amplitude mark can be averaged by random
   walk on its actual FK cluster for times \(t=o(R^2)\), at a
   quantitative error in every fixed smooth-source moment. The
   bound is uniform over every finite cluster and every bond record.
   It uses a weighted Dirichlet identity, with no cluster spectral
   gap or heat-kernel premise.
2. Under the actual squared-source-mass cluster bias, the empirical
   rooted bond laws have subsequential random limits that are
   reversible and unimodular, and whose root lies in an infinite
   open cluster. Their stationarity error is \(O(R^{-1})\).
3. These limiting empirical laws satisfy the exact degree/intensity
   balance and an explicit hierarchy of radial Ward constraints.
   The full scalar determinant becomes the variance, across those
   random empirical laws, of one continuous bounded mark mean.

The last variance is not shown to vanish. In particular, finite-cluster
irreducibility is not replaced by a claim of ergodicity of every
limiting empirical law. The new interface is a constrained invariant
mean problem for the actual complete mark.

## 2. Exact law and the newly available complete bond mark

Fix sufficiently large finite \(g\), put \(v=(8g)^{-1}\), and
\(\beta=\beta_c(g)\). Work with the actual critical quartic/FK law
on the cubic lattice. Its FK clusters are finite and receive
independent fair colors:
\[
 \phi_x=r_xs_x,\qquad s_x=\varepsilon_{C(x)},\qquad
 \rho_x(\omega)=E[r_x\mid\omega].
 \tag{CM1}
\]
No pair approximation to the actual sign marginal is made.

CC was read in full at the starting revision. Its new
fixed-bond-record expansion CC20--CC23 gives a bounded continuous
function \(\rho_0\) of the whole bond record, with exponential
oscillation tails. It also gives, uniformly in that record,
\[
 \left\|\sum_xb_x(r_x-\rho_x)\right\|_{L^p(\pi_\omega)}
       \le C_{g,p}\sqrt v\,\|b\|_2 .
 \tag{CM2}
\]
Here \(\pi_\omega\) is the actual conditional radial law.
For every fixed integer \(j\), its one-site moments, and every
fixed two-site mixed moment at neighboring sites, are bounded
continuous bond functions. These statements follow by fixed
Cauchy derivatives of the same complete complex-source expansion.
No uniform assertion for arbitrary unbounded exterior radii is used.

Write
\[
 p=1-e^{-2\beta},\qquad
 b_\beta=\beta(1+\coth\beta),\qquad
 k_x(\omega)=\sum_{y\sim x}\omega_{xy},
\]
\[
 \bar p_{xy}(\omega)
     =E[1-e^{-2\beta r_xr_y}\mid\omega],\qquad
 I_x(\omega)=\sum_{y\sim x}\bar p_{xy}(\omega).
 \tag{CM3}
\]
CC40 defines the exact corrected mark
\[
 q_x(\omega)
   =\rho_x(\omega)+v b_\beta[I_x(\omega)-k_x(\omega)]
   =z_{g,\beta}+q_x^\circ(\omega),\qquad
 z_{g,\beta}=1+v(6\beta-\tfrac32),
\]
\[
 \|q_0^\circ\|_\infty+
       \sum_e e^{\kappa\,{\rm dist}(0,e)}
                       \delta_e q_0^\circ\le C_\kappa v^2.
 \tag{CM4}
\]
All hardening orders remain in \(q\).

For \(w_R(x)=f(x/R)\ge0\), let
\[
 S_w=\sum_xw_xs_x,\quad X_w=\sum_xw_x\phi_x,\quad
 V_w=E S_w^2,\quad \chi_w=V_w/\|w\|_2^2.
 \tag{CM5}
\]
For fixed smooth Schwartz profiles, CC43 pays
\[
 \frac{\|X_w-\sum_xw_xs_xq_x\|_p}{\sqrt{V_w}}
 \le C_{g,p,f}
 \left[\sqrt{\frac v{\chi_w}}+
       \frac v{\sqrt{\chi_w}}+vR^{-2}+v^2R^{-1}\right]
 =:\epsilon_{R,p}.
 \tag{CM6}
\]
The adopted actual susceptibility bound is
\(\chi_{w_R}\ge c_{g,f}R^{4/3}\). CC supplies CM6 also for
fixed signed Schwartz sources at a common positive reference
variance, and for fixed mixed moments. The proof below does
not reinterpret a deterministic-weight noise estimate as a
bound for arbitrary cluster-chosen weights.

## 3. Slowly varying positive weights and a deterministic cluster identity

For the geometric estimates first take a strictly positive
Schwartz profile satisfying
\[
                         |\nabla\log f|\le L<\infty .
 \tag{CM7}
\]
Such profiles exist, for example
\(f(z)=e^{-\sqrt{1+|z|^2}}\).
For any neighboring lattice sites put
\[
 \delta_R=\sup_{x\sim y}
             \frac{|w_x-w_y|}{w_x+w_y}
        \le \tanh\!\left(\frac{L}{2R}\right)\le\frac{L}{2R}.
 \tag{CM8}
\]

This restriction does not confine the eventual comparison to
exponential-tail tests. Given finitely many Schwartz functions,
take a nonnegative rapidly decreasing envelope of their absolute
values and first derivatives, including their local suprema on
balls of radius two, and convolve it with
\(K(z)=e^{-\sqrt{1+|z|^2}}\). Add K to make the result positive.
The resulting smooth Schwartz f has bounded logarithmic gradient
because \(|\nabla K|\le K\), and it dominates those functions and
derivatives. Thus fixed signed sources can use this f as a common
envelope. Its variance is bounded by the inherited reference-bump
source envelope; no asymptotic ratio of two variances is assumed.

For a finite open cluster C set
\[
 M=M_C(w)=\sum_{x\in C}w_x,\qquad
 \eta_{C,w}(F)=\frac1M\sum_{x\in C}w_xF(\tau_x\omega).
 \tag{CM9}
\]
The translation convention is
\((\tau_x\omega)_{\{u,v\}}=\omega_{\{x+u,x+v\}}\).
Below write \(F_x=F(\tau_x\omega)\).

Let the cluster-walk generator be
\[
 (\mathcal L F)(\omega)
     =\sum_{e:\,|e|_1=1}\omega_{0e}
                    [F(\tau_e\omega)-F(\omega)] .
 \tag{CM10}
\]
Each open edge has rate one; the total rate is at most six.
This is an auxiliary walk on the observed bond configuration,
not a change to the physical Gibbs law.

Define the weighted energy
\[
 \mathcal E_{C,w}(F)
   =\frac1{2M}\sum_{\{x,y\}\subset C:\,\omega_{xy}=1}
                   (w_x+w_y)(F_y-F_x)^2 .
 \tag{CM11}
\]
Each edge is counted once. Discrete summation by parts gives
\[
 \eta_{C,w}(\mathcal L F)
   =-\frac1M\sum_{\{x,y\}\subset C:\,\omega_{xy}=1}
                           (w_y-w_x)(F_y-F_x),
 \tag{CM12}
\]
and therefore, with maximum degree \(D=6\),
\[
 \left|\eta_{C,w}(\mathcal L F)\right|
       \le\delta_R\sqrt{2D\,\mathcal E_{C,w}(F)}.
 \tag{CM13}
\]
Indeed
\(\sum_{\{x,y\}\subset C}(w_x+w_y)\le DM\), and
Cauchy--Schwarz gives CM13. This is pointwise in C and \(\omega\).

A second exact identity is
\[
 -\eta_{C,w}(F\mathcal L F)
 =\mathcal E_{C,w}(F)
  +\frac1{2M}\sum_{\{x,y\}\subset C:\,\omega_{xy}=1}
                         (w_x-w_y)(F_x^2-F_y^2).
 \tag{CM14}
\]
Its last term has absolute value at most
\[
          \delta_R\|F\|_\infty
                         \sqrt{2D\,\mathcal E_{C,w}(F)} .
 \tag{CM15}
\]
No sign, expansion or mixing assertion about the radial law
is used in these identities.

## 4. A diffusive window for complete mark smoothing

The bounded operator \(\mathcal L\) generates a Markov semigroup
\(P_t\). Conditional on \(\omega\),
\[
 (P_t q)(\tau_x\omega)
       =E_x^\omega[q(\tau_{X_t}\omega)] .
 \tag{CM16}
\]
On a finite cluster this is the ordinary finite-state walk.
On the full compact bond space it is equivalently the uniformly
convergent bounded-generator construction, which preserves
continuous functions.

For a bounded mark q and a constant c set
\[
 F_t=\int_0^tP_s(q-c)\,ds,\qquad
 \mathcal L F_t=P_tq-q,\qquad
 \|F_t\|_\infty\le t\|q-c\|_\infty .
 \tag{CM17}
\]
Since \(\|\mathcal LF_t\|_\infty\le2\|q-c\|_\infty\),
CM14--CM15 and Young's inequality give
\[
 \mathcal E_{C,w}(F_t)
 \le\bigl[4t+2D\delta_R^2t^2\bigr]\|q-c\|_\infty^2.
 \tag{CM18}
\]
Applying CM13 proves the configuration-uniform estimate
\[
 \boxed{
 |\eta_{C,w}(P_tq-q)|
 \le C_D\|q-c\|_\infty
                [\delta_R\sqrt t+\delta_R^2t].}
 \tag{CM19}
\]
The square root in time comes from the weighted energy estimate,
not from an asserted displacement bound for the cluster walk.

Apply this to the exact mark CM4 with \(c=z_{g,\beta}\).
Conditional color comparison gives, for every fixed \(p\ge1\),
\[
 \boxed{
 \frac{\left\|\sum_xw_xs_x
                 [P_tq(\tau_x\omega)-q_x(\omega)]\right\|_p}
      {\sqrt{V_w}}
 \le C_{g,p,f}v^2
                 \left[\frac{\sqrt t}{R}+\frac t{R^2}\right].}
 \tag{CM20}
\]
To see the probability-space step, the coefficient of
\(\varepsilon_C\) on the left before normalization is
\(M_C\eta_{C,w}(P_tq-q)\). CM19 bounds its absolute value
by a common constant times \(M_C\). Convex comparison for
independent fair colors then bounds its \(L^p\) norm by that
constant times \(\|S_w\|_p\), whose normalized moment envelope
is inherited. No random-source conditional-noise inequality
has been introduced.

There is also a signed-source version. If \(u_R\) is sampled from
a fixed Schwartz function dominated, together with its first
derivatives, by f, then
\[
 \delta_{u|w,R}
   :=\sup_{x\sim y}\frac{|u_x-u_y|}{w_x+w_y}\le C_f/R .
 \tag{CM21}
\]
Replace \(w_x-w_y\) by \(u_x-u_y\) in CM12, but keep w in
the energy CM11. Its bound becomes
\(\delta_{u|w,R}\sqrt{2D\mathcal E_{C,w}(F_t)}\).
Thus CM20 holds with \(u\) in the numerator and the same
reference variance \(V_w\). This proves every fixed joint
smooth-source moment comparison.

Combining CM6 and CM20 yields the complete physical replacement
\[
 \boxed{
 \frac{\|X_w-\sum_xw_xs_xP_{t_R}q(\tau_x\omega)\|_p}
      {\sqrt{V_w}}
 \le\epsilon_{R,p}
       +C_{g,p,f}v^2
          \left[\frac{\sqrt{t_R}}R+\frac{t_R}{R^2}\right]
 \longrightarrow0
 \quad\text{if }t_R=o(R^2).}
 \tag{CM22}
\]
The same applies to each signed source in CM21 at the common
variance. Both mark fields are bounded-color fields and have
uniform exponential envelopes on bounded source sets. The
usual exponential-segment argument therefore transfers their
bounded-source log-generating functions and each fixed derivative.

CM22 is a genuine growing-time smoothing window for the
complete actual mark. It neither bounds the walk's mixing time
on a critical cluster nor identifies its eventual invariant mean.
Taking \(t_R\) past \(R^2\) is not justified by this estimate.

## 5. Random empirical rooted limits under the actual cluster bias

Define the actual probability measure on \((\omega,C)\) by
\[
 \mathbb Q_w(d\omega,C)
      =\frac{M_C(w)^2}{V_w}\,\mathbb P_\omega(d\omega).
 \tag{CM23}
\]
This is exactly the squared-source-mass bias in FC38 and CC2.
Let \(\Lambda_R\) be the law, under \(\mathbb Q_{w_R}\), of
the random probability measure \(\eta_{C,w_R}\) on
\(\Omega=\{0,1\}^{E(\mathbb Z^3)}\).
The product space \(\Omega\) is compact, so the probability
measures on it, and the laws \(\Lambda_R\), are compact as well.
This defines possible empirical limits without assuming a
local-IIC limit is unique.

### 5.1 Reversibility has a deterministic error

For bounded F,G, summing over each open edge gives
\[
 \eta_{C,w}(F\mathcal LG-G\mathcal LF)
 =\frac1M\sum_{\{x,y\}\subset C:\,\omega_{xy}=1}
             (w_x-w_y)(F_xG_y-G_xF_y).
\]
Consequently
\[
 \boxed{
 |\eta_{C,w}(F\mathcal LG-G\mathcal LF)|
       \le2D\delta_R\|F\|_\infty\|G\|_\infty .}
 \tag{CM24}
\]
Taking \(G=1\) gives stationarity error \(O(R^{-1})\).
For continuous F,G the expressions are continuous functions
of the measure \(\eta\). Apply CM24 to a countable dense
algebra of cylinder functions. Every subsequential law
\(\Lambda\) is therefore concentrated on measures satisfying
\[
 \eta(\mathcal LF)=0,\qquad
 \eta(F\mathcal LG)=\eta(G\mathcal LF).
 \tag{CM25}
\]
Density and the boundedness of \(\mathcal L\) extend these
identities to continuous functions and then to the associated
\(L^2(\eta)\) semigroup. Thus each such \(\eta\) is stationary
and reversible for the root walk.

### 5.2 The empirical root belongs to an infinite cluster

For any \(N<\infty\),
\[
 \mathbb Q_w(|C|\le N)
 =\frac{E\sum_C M_C^2\mathbf1_{\{|C|\le N\}}}{V_w}
 \le\frac{N\|w\|_2^2}{V_w}
 =\frac N{\chi_w}.
 \tag{CM26}
\]
This is Cauchy--Schwarz inside each selected cluster. If the
root's open cluster is contained in \(B_\ell\), its size is
at most \(|B_\ell|\). Hence
\[
 E_{\Lambda_R}\eta\{C(0)\subseteq B_\ell\}
                          \le |B_\ell|/\chi_w\longrightarrow0.
 \tag{CM27}
\]
The event in braces is a cylinder event: explore its component
inside the finite ball and check its boundary edges. Therefore
it passes through weak convergence. For each fixed \(\ell\),
\(\eta\{C(0)\subseteq B_\ell\}=0\) almost surely under \(\Lambda\).
A countable union proves
\[
                    \eta\{|C(0)|=\infty\}=1
                         \quad\Lambda\text{-almost surely}.
 \tag{CM28}
\]
This does not contradict nonpercolation of the unweighted
critical law; the measures in CM28 arise after a diverging
source-cluster bias.

### 5.3 The full mass-transport identity

The same argument gives more than stationarity of the
nearest-neighbor walk. Let \(H(\omega,x,y)\) be translation
covariant, bounded, and zero unless x,y are connected by an
open path of length at most K. Initially take its dependence
on \(\omega\) to be through finitely many bonds.
The difference of its outgoing and incoming empirical averages is
\[
 \frac1M\sum_{x,y\in C}
                   (w_x-w_y)H(\omega,x,y).
\]
There are at most \(1+D+\cdots+D^K\) allowed y for each x,
and CM7 implies \(w_y/w_x\in[e^{-LK/R},e^{LK/R}]\).
Thus the absolute difference is at most
\[
                 C_{D,K}\|H\|_\infty(e^{LK/R}-1).
 \tag{CM29}
\]
Taking limits, a monotone-class argument for the finite-path
transports and then increasing K gives
\[
 \boxed{
 \int\sum_{y\in C(0)}H(\omega,0,y)\,d\eta(\omega)
 =
 \int\sum_{x\in C(0)}H(\omega,x,0)\,d\eta(\omega)}
 \tag{CM30}
\]
for every nonnegative Borel covariant transport. The full
ambient lattice bond configuration is retained as a mark.
This is the unimodular mass-transport identity. Its terminology
and relation to reversible root walks are standard; see
[Aldous--Lyons][AL]. CM29 supplies the quantitative weighted
finite-cluster approximation used here.

## 6. Actual constraints beyond root-walk invariance

Stationarity alone forgets which empirical laws came from the
physical quartic/FK measure. Two families of actual constraints
survive the bias.

### 6.1 Exact degree/intensity balance

CC32--CC34 conditions the independent FK bonds on the physical
field. It gives
\[
 D_w-\bar J_w=\mathcal E_w,\qquad
 \|\mathcal E_w\|_2\le C\|w\|_2,
\]
\[
 D_w=\sum_xw_xs_xk_x,\qquad
 \bar J_w=\frac12\sum_{\{x,y\}}\bar p_{xy}
                                 (w_x+w_y)(s_x+s_y).
\]
Reindexing the last sum gives
\[
 \bar J_w-\sum_xw_xs_xI_x
   =\frac12\sum_{\{x,y\}}\bar p_{xy}
                           (w_y-w_x)(s_x-s_y).
\]
Since \(0\le\bar p_{xy}\le1\), CM8 and conditional coloring
bound the last field by \(C\delta_R\sqrt{V_w}\) in \(L^2\).
Consequently
\[
 \boxed{
 E_{\mathbb Q_w}|\eta_{C,w}(k_0-I_0)|^2
                   \le C[\chi_w^{-1}+\delta_R^2].}
 \tag{CM31}
\]
Both \(k_0\) and \(I_0\) are bounded continuous bond functions.
Every limiting empirical law therefore satisfies, almost surely,
\[
 \eta(k_0-I_0)=0,\qquad
 \boxed{\eta(q_0)=\eta(\rho_0).}
 \tag{CM32}
\]
The second identity uses the exact correction in CM4.
In particular every possible complete mark mean lies in
\([z_{g,\beta}-Cv^2,z_{g,\beta}+Cv^2]\).
This interval does not shrink at fixed g when R grows.

### 6.2 An infinite hierarchy of radial Ward constraints

Write
\[
 \rho_j(\omega)=E_{\pi_\omega}r_0^j,\qquad
 m_{k,e}(\omega)=E_{\pi_\omega}[r_e^{2k}r_0].
\]
For \(k\ge0\), define the bounded continuous bond function
\[
 F_k(\omega)
   =4g[\rho_{2k+3}(\omega)-\rho_{2k+1}(\omega)]
       -2k\,\rho_{2k-1}(\omega)
       -\beta\sum_{|e|_1=1}m_{k,e}(\omega).
 \tag{CM33}
\]
The middle term is omitted for \(k=0\).
The uniform boundedness and continuity are the fixed-moment
consequences of CC20 noted after CM2.

To prove the constraint, let
\[
 U_x=\partial_{\phi_x}H
     =4g(\phi_x^3-\phi_x)-\beta\sum_{y\sim x}\phi_y,
 \qquad
 B_x^{(k)}=\phi_x^{2k}U_x-2k\phi_x^{2k-1}.
 \tag{CM34}
\]
Integration by parts gives
\(E[B_x^{(k)}G]=E[\phi_x^{2k}\partial_xG]\).
Its finite-volume boundary terms vanish by the quartic tails,
and the inherited uniform moments pay passage to the free
infinite-volume state.

For x distinct from y, differentiation shows
\[
 E[B_x^{(k)}B_y^{(k)}]
   =-\beta\mathbf1_{\{x\sim y\}}
                         E[\phi_x^{2k}\phi_y^{2k}].
\]
On the diagonal, writing \(a(t)=t^{2k}\), another integration
by parts gives
\[
 E[(B_x^{(k)})^2]
       =E[(a'(\phi_x))^2+a(\phi_x)^2
                                      (12g\phi_x^2-4g)].
\]
Thus the covariance has range one and a finite absolute row
sum, so
\[
                    \|B_w^{(k)}\|_2
                           \le C_{g,k}\|w\|_2.
 \tag{CM35}
\]
These are polynomial score identities in the actual model.
The \(k=0\) contact and cubic equation were already paid in
CS/EM; the new use here is their full rooted hierarchy.

Conditional on \((\omega,s)\), every term of \(B_x^{(k)}\)
is first color: even powers carry no sign. Reindexing its
neighbor terms gives
\[
 \sum_xw_xs_xF_k(\tau_x\omega)
   =E[B_w^{(k)}\mid\omega,s]
      +\beta\sum_xs_x\sum_{y\sim x}
                      (w_y-w_x)
                       E_{\pi_\omega}[r_y^{2k}r_x].
\]
The second term has normalized \(L^2\) norm at most
\(C_{g,k}\delta_R\), by CM8, the uniform mixed-moment bound,
and conditional coloring. Conditional Jensen pays the first
term by CM35. Therefore
\[
 \boxed{
 E_{\mathbb Q_w}|\eta_{C,w}(F_k)|^2
       \le C_{g,k}[\chi_w^{-1}+\delta_R^2],
 \qquad
             \eta(F_k)=0\quad\Lambda\text{-almost surely}.}
 \tag{CM36}
\]
The last statement holds simultaneously for every integer k.
For example,
\[
             \eta(\rho_3)
                 =\left(1+\frac{3\beta}{2g}\right)\eta(\rho_1).
 \tag{CM37}
\]
Higher equations retain their actual neighboring mixed moments.
They do not close by replacing those moments with products.

## 7. An exact scalar criterion on the constrained empirical limits

For a deterministic scalar c let
\[
 \mathscr D_\phi(w;c)=\frac{E(X_w-cS_w)^2}{V_w}.
\]
Conditional coloring gives the exact identity
\[
 \frac{E(\sum_xw_xs_xq_x-cS_w)^2}{V_w}
             =E_{\mathbb Q_w}[\eta_{C,w}(q_0)-c]^2.
\]
The triangle inequality and CM6 therefore imply
\[
 \boxed{
 \left|\sqrt{\mathscr D_\phi(w;c)}
       -\left(E_{\Lambda_R}[\eta(q_0)-c]^2\right)^{1/2}\right|
                         \le\epsilon_{R,2}.}
 \tag{CM38}
\]
For best-scalar regression this becomes
\[
 \left|
 \sqrt{\inf_c\mathscr D_\phi(w;c)}
       -\sqrt{\operatorname{Var}_{\Lambda_R}(\eta(q_0))}
       \right|\le\epsilon_{R,2},
\]
\[
 \left|\frac{E X_wS_w}{V_w}
                    -E_{\Lambda_R}\eta(q_0)\right|
                              \le\epsilon_{R,2}.
 \tag{CM39}
\]
The regression inequality is the contraction of distance to the
one-dimensional span of \(S_w\); the means follow by Cauchy--Schwarz.

The mark \(q_0\) is bounded and continuous on the compact bond
space. If \(\Lambda_{R_j}\) converges to \(\Lambda\), CM38--CM39
and bounded convergence prove
\[
 \lim_j\inf_c\mathscr D_\phi(w_{R_j};c)
       =\operatorname{Var}_{\Lambda}(\eta(q_0)),\qquad
 \lim_j\frac{E X_{w_{R_j}}S_{w_{R_j}}}{V_{w_{R_j}}}
       =E_\Lambda\eta(q_0).
 \tag{CM40}
\]
Thus scalar matching with coefficient c along the full sequence
for this profile is equivalent to
\[
       \eta(q_0)=c
       \quad\text{almost surely under every subsequential }\Lambda.
 \tag{CM41}
\]
Every measure occurring here already has CM25, CM28, CM30,
CM32 and CM36. The question is not an arbitrary stationary-measure
problem: only empirical limits actually obtained from CM23 are
included.

A common coefficient for the complete smooth-source family requires
the same c for every admissible positive envelope profile. The
envelope construction following CM8 makes this sufficient for each
fixed signed Schwartz source u: choose f to dominate
\(2|u|+|\nabla u|\), so both f and \(f+u\) are admissible positive
profiles with bounded logarithmic gradients, and subtract their
field comparisons. The inherited source envelope compares their
variances to a common reference. One bump is not silently
substituted for this requirement.

For each limiting reversible \(\eta\), the bounded self-adjoint
semigroup \(P_t\) on \(L^2(\eta)\) has invariant projection
\(\Pi_\eta\). The spectral theorem gives
\(P_tq_0\to\Pi_\eta q_0\) in \(L^2(\eta)\), and
\(\eta(q_0)=\eta(\Pi_\eta q_0)\).
This is an interpretation of CM41, not a proof that
\(\Pi_\eta q_0\) is a common constant. It would suffice to prove
that all attainable empirical laws have the same q-mean;
uniqueness and ergodicity of one limiting rooted law would be
a stronger sufficient result.

## 8. Scope and continuation

The new paid operation is CM22: diffuse the complete physical
coefficient along its actual cluster for any time \(o(R^2)\)
without changing the macroscopic smooth-source experiment.
The proof is configuration-uniform and does not import a critical
walk exponent. It also identifies why a formal long-time
ergodic theorem does not itself finish scalar matching:
the smoothing estimate has a growing-time budget, while no
uniform cluster relaxation or uniqueness of the invariant mean
has been supplied.

CM40--CM41 gives a precise remaining object with all microscopic
radial noise, bond-degree contacts and finite smoothing errors
already paid. The limiting empirical laws retain actual
degree/intensity and polynomial Ward identities. A useful next
step would be to prove a mark-specific zero-mode estimate under
those laws, or to obtain a quantitative uniqueness/ergodicity
mechanism for their actual source-biased construction.

No scalar determinant decay, fixed-g quartic/Ising universality,
local-IIC uniqueness, strict spatial contraction O1, same-model
scale convergence, or conformal limit is claimed here.

## Sources and work record

- [FC](full-mean-color-projection.md): exact complete first-color
  representatives and annealed conditional-noise budget. Its
  deterministic-weight scope is retained.
- [CC], read in full at the starting revision: CC20--CC23 supply
  the new uniform fixed-bond expansion; CC34--CC43 supply the
  independent-bond contact, exact corrected coefficient and
  complete field comparison. Those results are not re-derived
  as new results of this note.
- [CS](continuous-score-source-flow.md), especially CS3--CS8,
  and its explicitly credited EM inputs: physical integration
  by parts, local moments and the previously paid cubic contact.
- [PC](block-projection-closure.md), PC9: actual sign
  susceptibility lower bound. [QF](quantitative-full-law-coupling.md)
  and the inherited positive-source comparison pay the common
  Schwartz moment envelopes.
- [Aldous--Lyons][AL]: standard unimodular-network and reversible
  root-walk framework. The weighted identities, diffusive-window
  estimate, actual constraints and scalar criterion are derived
  explicitly above; no general result from that paper is used
  as an unproved critical mixing input.

The derivation is analytic. No simulation, numerical extrapolation
or independent audit of unchanged proofs was performed. Only this
new note was written; other units remain read-only.

[CC]: https://github.com/TheorySwampland/ising-model-cache/blob/cda7b232ea2e2dd6aaf430f2127e4e5f292209d8/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/cluster-coefficient-response.md
[AL]: https://arxiv.org/abs/math/0603062v6

