# Bond parameter comparison and a Lipschitz critical hardening curve

**Twelfth-batch continuation.** [CH](completion-compactified-hardness.md) extends BP39 to uniform relative critical-threshold convergence over all positive hardnesses and identifies the pure-quartic weak-hardness endpoint. [GF](critical-geometric-flow.md) uses BP's Lipschitz path and complete derivative bounds to remove the normalized-shape source drift after integration. The complete bond-geometry covariance remains the changing-prior obstruction.

Date: 2026-10-28, America/Los_Angeles. Eleventh exploration batch.
Starting main: 0b0279a3e709174b94e363dde490f7096df736fb.
The complete unit ENTRY was reread, including its remote copy.
Status: author derivation with the stated inherited inputs; no
independent review, formal certification or literature-priority claim.

**Thirteenth-batch continuation.** [GCR](geometric-cluster-response.md) uses BP's associated monotone score cone to construct a common positive thermal opening flow and bounded softness velocity for the complete action, without assuming conditional soft-bond attractiveness. Its merger response retains the critical-versus-calibration slope mismatch and the unpaid growing-scale covariance.

## 1. Results and exact model scope

The previous [CV](calibration-variation.md) established continuity,
one-sided logarithmic variation and weighted derivative measures for
the actual critical hardening curve. This note strengthens that result
near the hard endpoint:
\[
 b(\tau)=\beta_c(1/\tau),\quad b(0)=\beta_c^I
 \quad\Longrightarrow\quad
 |b(\tau_2)-b(\tau_1)|\le L|\tau_2-\tau_1|
 \qquad(0\le\tau_1,\tau_2\le T).
 \tag{BP1}
\]
Here \(T>0\) is sufficiently small and \(L<\infty\); neither depends
on a volume or source scale. In particular the critical derivative
measure has no singular part on this interval.

The mechanism is a comparison of the **actual annealed FK bond laws**.
Their full density has a small, differentiable local correction to
ordinary FK-Ising. A suitable temperature derivative makes the
density score increasing in every bond. Association then orders the
expectations of every increasing event. No lattice condition for
bond measures conditioned on arbitrary outside bonds is assumed.

The same comparison constructs different finite calibration roots:
they keep a **sign variance** equal to its critical Ising value and
have a uniform two-sided slope bound. These are not a claim that
CV's original physical-variance calibration roots have bounded slopes.

A final independent consequence extends the earlier hardening
comparison to every positive quadrature order at once. It gives a
uniform \(O(g^{-1})\) critical window for those completions, including
\(N=1\), and upgrades CS's critical-threshold convergence to uniform
convergence over all positive hardnesses. The weak-hardness
endpoint is paid separately by an explicit one-site infrared
bound. The convergence is absolute, with no claimed relative
error or effective rate in the alphabet order.

Throughout, graphs are finite free subgraphs of the cubic lattice,
with maximum degree six, unless an infinite free limit is explicitly
taken. Edges are counted once. There is no external field. The
physical law is exactly
\[
 d\mu_{\tau,\beta}(\phi)\ \propto\
 \exp\left\{\beta\sum_{\{x,y\}\in E}\phi_x\phi_y
       -\tau^{-1}\sum_x(\phi_x^2-1)^2\right\}\prod_xd\phi_x.
 \tag{BP2}
\]
At \(\tau=0\) it means the ordinary nearest-neighbor Ising law.
The target infrared and conformal assertions remain open.

## 2. The complete bond action and its parameter derivatives

Fix a compact interval \(I=[\beta_-,\beta_+]\subset(0,\infty)\).
All constants below can depend on \(I\), the degree bound and the
chosen support exponent. Put
\[
 v=\tau/8,\qquad
 p=1-e^{-2\beta},\qquad
 B_\beta=\frac{2\beta}{p},\qquad
 h_\beta=\beta^2\operatorname{csch}^2\beta.
 \tag{BP3}
\]
The symbol \(B_\beta\) here is a coefficient, not the upper endpoint
of a parameter interval.

Write \(r_x=|\phi_x|\), and retain the actual Edwards--Sokal bonds
\(\omega\). Conditional on \(\omega\), cluster colors are independent
fair signs and independent of the radii. Let \(k(\omega)\) be the
number of connected components, isolated vertices included;
\(k_x\) is the open degree and \(d_x\) the graph degree at \(x\).
With the normalized radial prior
\[
 \rho_\tau(dr)=z_\tau^{-1}
       e^{-(r^2-1)^2/\tau}\mathbf1_{r>0}\,dr,
\]
the bond log weight is
\[
 \begin{split}
 H_{\tau,\beta}(\omega)
  ={}&k(\omega)\log2-\beta|E|
       +\log(e^{2\beta}-1)|\omega|
       +\mathcal E_{\tau,\beta}(\omega),\\
 \mathcal E_{\tau,\beta}
  ={}&\frac{\tau}{8}\sum_x c_x(\omega)+\mathcal R_{\tau,\beta},
 \end{split}
 \tag{BP4}
\]
where
\[
 \ell_x=B_\beta k_x-\beta d_x,\qquad
 c_x=\frac12\ell_x^2-\frac32\ell_x-\frac12h_\beta k_x.
 \tag{BP5}
\]
This is the logarithm of the complete radial integral. In particular
\(\mathcal R\) is an exact remainder, not an action discarded after
matching a finite Taylor polynomial.

For a representation by bond supports, write
\[
 \|U\|_{\kappa,E}
   =\sup_{e\in E}\sum_{S\ni e}e^{\kappa|S|}
                                  \|U_S\|_\infty.
\]
Supports include every bond on which the coefficient depends,
including closed bonds incident to a marked site. Bond-independent
constants may be omitted. For sufficiently small \(T>0\),
\[
 \boxed{
 \begin{aligned}
 \|\mathcal R_{\tau,\beta}\|_{\kappa,E}&\le C_\kappa\tau^2,\\
 \|\partial_\tau\mathcal R_{\tau,\beta}\|_{\kappa,E}
                                      &\le C_\kappa\tau,\\
 \|\partial_\beta\mathcal R_{\tau,\beta}\|_{\kappa,E}
                                      &\le C_\kappa\tau^2
 \end{aligned}}
 \quad(0<\tau\le T,\ \beta\in I).
 \tag{BP6}
\]
Consequently
\[
 \|\mathcal E\|_{\kappa,E}\le C\tau,\qquad
 \|\partial_\tau\mathcal E\|_{\kappa,E}\le C,\qquad
 \|\partial_\beta\mathcal E\|_{\kappa,E}\le C\tau.
 \tag{BP7}
\]

### 2.1 Why the zero-source action has these bounds

This uses the complete fixed-bond expansion in
[CC10--CC22](cluster-coefficient-response.md), retaining its
zero-source logarithm instead of only a difference of source
logarithms. The same calculation was developed in this batch's
[six-color-response.md](six-color-response.md) for its geometric
response representation. The parameter comparison below is a
separate use of that common local calculation.

For an edge define
\[
 f_0(r,t)=e^{-\beta rt},\qquad
 f_1(r,t)=2\sinh(\beta rt),\qquad
 K_\epsilon(r,t)=
 \frac{f_\epsilon(r,t)f_\epsilon(1,1)}
      {f_\epsilon(r,1)f_\epsilon(1,t)}.
\]
CC12--CC14 give the exact factorization and
\[
 |\log K_\epsilon(r,t)|\le C|r-1||t-1|.
 \tag{BP8}
\]
After extracting \(\prod_e f_{\omega_e}(1,1)\), the one-site
factor, divided by its value at \(r=1\), has first and second
logarithmic derivatives \(\ell_x\) and \(-h_\beta k_x\).
The normalized radial prior has
\[
 E(r-1)=-\tfrac32v+O(v^2),\qquad
 E(r-1)^2=v+O(v^2).
\]
Its complete one-site integral therefore has logarithm
\(v c_x+O(v^2)\), including its first coupling derivatives.

Factoring these one-site laws leaves the residual edge factors
\(K_\epsilon\). Their connected \(m\)-edge activities have absolute
bound \((Cv)^m\). The signed single-edge expectation improves to
\(O(v^2)\): its leading bilinear term uses two signed means
\(E(r-1)=O(v)\), and the higher terms are bounded by centered
Gaussian moments. Thus the full rooted cluster logarithm after
the one-site terms has norm \(O(v^2)\), as in CC19.
The exponential support norm pays enlargement to the incident bonds.

The derivative assertions require more than differentiating a real
error estimate. Around any \(\tau_*>0\), use the complex disk
\(|\tau-\tau_*|\le c\tau_*\) with \(c>0\) fixed small, and a fixed
small complex neighborhood of \(I\) with \(\operatorname{Re}\beta>0\).
The quartic real-radius integral is absolutely dominated by
\(\exp[-c'(r^2-1)^2/\tau_*]\). Its normalized one-site denominators
have their nonzero \(\sqrt{\tau}\) saddle asymptotics uniformly
on this disk, and the normalized absolute centered moments are
\(O_m(\tau_*^{m/2})\). The signed first moments are \(O(\tau_*)\).

Open-edge factors have no zeros for positive radii and
\(\operatorname{Re}\beta>0\). Their separate zeros at a zero radius
cancel in \(K_1\). The mixed logarithmic derivative in CC12 stays
bounded on the indicated complex sector: its singular terms cancel
near zero, and its large-real-part correction decays exponentially.
Thus BP8 and the connected-activity bounds hold with fixed larger
constants on these disks. The complete cluster logarithm is
holomorphic there with remainder norm \(C\tau_*^2\).
Cauchy estimates give BP6. They also give
\(\partial_\tau\mathcal R\to0\) and
\(\partial_\beta\mathcal E\to0\) at the hard endpoint.
All constants are independent of the graph and bond record.

## 3. Association is sufficient; conditional bond attractiveness is unnecessary

Let \(\mathsf P_{\tau,\beta}\) denote the finite bond law with
log weight BP4. It is associated. Here is the actual-law argument
already used in [NG](nonlinear-projection-geometry.md).

The radial marginal is proportional to
\(Z_I(\beta,r)\prod_x\rho_\tau(dr_x)\), where \(Z_I\) is the
ordinary Ising partition function with couplings \(\beta r_xr_y\).
For \(x\ne y\),
\[
 \partial_{r_x}\partial_{r_y}\log Z_I
 =\beta\mathbf1_{\{x,y\}\in E}\langle s_xs_y\rangle
                       +\operatorname{Cov}(A_x,A_y)\ge0,\qquad
 A_x=\beta\sum_{z\sim x}r_zs_xs_z .
 \tag{BP9}
\]
Ordinary Ising GKS proves the sign. Product-grid FKG, followed by
radial cutoff and dominated limits, gives radial association.
For bounded increasing bond functions \(F,G\), conditional FK
association gives
\[
 E[FG\mid r]\ge E[F\mid r]E[G\mid r].
\]
Both conditional means are increasing in every radius, by ordinary
FK monotonicity in its couplings. Applying radial association proves
\[
 \operatorname{Cov}_{\mathsf P_{\tau,\beta}}(F,G)\ge0.
 \tag{BP10}
\]
This also follows from the published joint association in
Gunaratnam--Panagiotis--Panis--Severo,
[arXiv:2501.05353v2, Proposition 4.9](https://arxiv.org/html/2501.05353v2).
Its proof uses the same two levels of association. It does not
supply an FKG lattice condition after fixing arbitrary outside
bonds; no such assertion is used here.

For a bond function \(U\), let
\(\Delta_e U=U(\omega^{e,1})-U(\omega^{e,0})\).
The support norm bounds
\(|\Delta_e U|\le2\sum_{S\ni e}\|U_S\|_\infty\).
By BP4--BP7,
\[
 \begin{split}
 |\Delta_e\partial_\tau H_{\tau,\beta}|&\le M,\\
 \Delta_e\partial_\beta H_{\tau,\beta}
   &=\frac2{1-e^{-2\beta}}
                      +\Delta_e\partial_\beta\mathcal E_{\tau,\beta}
     \ge m>0 ,
 \end{split}
 \tag{BP11}
\]
uniformly in \(e,\omega,\beta,\tau\), after decreasing \(T\).
For example choose \(T\) so the correction in the second line
has absolute value at most one; then \(m=1\) is sufficient.
Set \(L=M/m\), enlarged if necessary.

Both \(L\partial_\beta H+\partial_\tau H\) and
\(L\partial_\beta H-\partial_\tau H\) are increasing bond
functions. Therefore BP10 gives, for every bounded increasing
bond observable \(F\),
\[
 \boxed{
 |\partial_\tau E_{\tau,\beta}F|
      \le L\,\partial_\beta E_{\tau,\beta}F .}
 \tag{BP12}
\]
Indeed the two derivatives are precisely covariances with the two
density scores. Bond-independent normalizing derivatives disappear.
This argument concerns finite laws and requires no differentiation
of an infinite critical Gibbs state.

### 3.1 Exact stochastic comparison

For \(\delta=|\tau_2-\tau_1|\), whenever the parameter paths stay
in \(I\times[0,T]\),
\[
 \boxed{
 \mathsf P_{\tau_1,\beta-L\delta}
      \preccurlyeq\mathsf P_{\tau_2,\beta}
      \preccurlyeq\mathsf P_{\tau_1,\beta+L\delta}.}
 \tag{BP13}
\]
For the first inequality, interpolate softness monotonically from
\(\tau_1\) to \(\tau_2\) and increase temperature at rate
\(L\) times the absolute softness speed. The total score is
increasing by BP11, so the expectation of each increasing \(F\)
is nondecreasing. Reverse the softness interpolation for the
second inequality. The \(\tau=0\) endpoint follows by the complete
finite hardening limit.

The comparison holds on every finite free graph with the same
constants. Increasing cylinder events and their finite unions
therefore give the corresponding infinite free comparisons.
In particular it applies to pair connectivity and to the event
that every FK component contains an even number of a fixed even
set of source marks. Thus it orders all zero-field sign
correlations represented by these increasing parity events.

## 4. Lipschitz criticality and explicit slope bounds

The retained BC conditional moment bounds give, for all sufficiently
small \(\tau\), all \(\beta\in I\), and all finite free graphs,
\[
 e^{-C\tau}\langle s_xs_y\rangle
 \le \langle\phi_x\phi_y\rangle
 \le e^{C\tau}\langle s_xs_y\rangle.
 \tag{BP14}
\]
For \(x=y\) the same statement means the corresponding one-site
moment bound. It follows by retaining
\(E[r_xr_y\mid\omega]\) inside the connectivity event.
The inequalities pass to infinite free states and show that sign
and physical susceptibilities have the same finiteness threshold.
For the actual quartic law this is the critical parameter used in
the unit, by the retained sharpness and critical-uniqueness inputs.

Choose \(I\) with a buffer around \(\beta_c^I\). The known hardening
critical window places all \(b(\tau)\), \(0\le\tau\le T\), in that
buffer after decreasing \(T\). If
\(\beta<b(\tau_1)\), BP13 gives finite susceptibility at
\((\tau_2,\beta-L\delta)\). If \(\beta>b(\tau_1)\), the reverse
comparison gives infinite susceptibility at
\((\tau_2,\beta+L\delta)\). Let \(\beta\) approach \(b(\tau_1)\).
This proves BP1, including the hard endpoint.

Consequently
\[
 b\in W^{1,\infty}([0,T]),\qquad
 db=b'(\tau)\,d\tau,\qquad
 \|b'\|_\infty\le L,
 \tag{BP15}
\]
and, for \(a>-1\),
\[
 \int_0^s\tau^a|db|
       \le\frac{L}{a+1}s^{a+1}.
 \tag{BP16}
\]
The earlier Stieltjes identities remain valid. On this hardening
interval they now have an absolutely continuous critical
temperature measure. No assertion about the critical curve at
arbitrary large softness follows from this local expansion.

### 4.1 What the first complete action already says about the slope

There is an explicit, though generally nonsharp, interval.
Before an edge \(e=xy\) is opened, let
\(K=k_x+k_y\) and \(d=d_x+d_y\). Directly from BP5,
\[
 \Delta_e\sum_zc_z
      =B_\beta^2(K+1)-\beta B_\beta d-3B_\beta-h_\beta.
 \tag{BP17}
\]
Here \(2\le d\le12\), \(0\le K\le d-2\).
Since \(B_\beta>\beta\), the extremes over these possibilities are
\[
 \begin{split}
 m_1(\beta)&=B_\beta^2-B_\beta(12\beta+3)-h_\beta,\\
 M_1(\beta)&=11B_\beta^2-B_\beta(12\beta+3)-h_\beta .
 \end{split}
 \tag{BP18}
\]
Thus clipped finite free boundaries do not enlarge the bulk
extrema. Define
\[
 a_-(\beta)=-\frac{\beta M_1(\beta)}{8B_\beta},
 \qquad
 a_+(\beta)=-\frac{\beta m_1(\beta)}{8B_\beta}.
 \tag{BP19}
\]
BP6 shows that the score
\(\partial_\tau H+[a_+(\beta)+C\tau]\partial_\beta H\)
is increasing, and the analogous score with
\(a_-(\beta)-C\tau\) is decreasing. Parameter comparison along
these scalar differential equations gives
\[
 a_-(b(\tau))-C\tau\le b'(\tau)
           \le a_+(b(\tau))+C\tau
 \quad\hbox{for almost every }\tau\in(0,T).
 \tag{BP20}
\]
To justify the differential conclusion, start an increasing
comparison path at \((\tau,b(\tau)+\varepsilon)\); it stays in
the susceptibility-divergent side. The decreasing comparison
path starting at \(b(\tau)-\varepsilon\) stays subcritical.
Let \(\varepsilon\downarrow0\), divide the resulting local
difference inequalities by the softness increment, and use
BP15 at its differentiability points.

The same reasoning and BP1 imply the endpoint bounds
\[
 a_-(\beta_c^I)-C\tau
 \le\frac{b(\tau)-\beta_c^I}{\tau}
 \le a_+(\beta_c^I)+C\tau.
 \tag{BP21}
\]
These inequalities do not prove a right derivative at zero or
identify a first-order critical shift. No numerical estimate of
\(\beta_c^I\) is needed.

## 5. Finite sign-variance calibrations with uniformly bounded slopes

Let \(w_N(x)=\psi(x/N)\ge0\), where \(\psi\) is a fixed nonzero
smooth compactly supported bump, positive on an inner cube.
Put its support inside a connected free ambient box \(D_H\),
with \(H>N\), and define
\[
 V^s_{N,H}(\beta,\tau)
 =E_{\tau,\beta}\left(\sum_xw_N(x)s_x\right)^2
 =E_{\mathsf P_{\tau,\beta}}
        \sum_{x,y}w_N(x)w_N(y)\mathbf1_{\{x\leftrightarrow y\}}.
 \tag{BP22}
\]
The bond observable in the last expectation is increasing and
independent of both parameters. Let
\[
 T^I_{N,H}=V^s_{N,H}(\beta_c^I,0).
\]
Assume \(N\) is large enough that at least two source sites
belong to the connected ambient graph. By BP13,
\(T^I_{N,H}\) lies between the sign variances at
\(\beta_c^I-L\tau\) and \(\beta_c^I+L\tau\).
The actual sign thermal inequality TC6 makes the variance
strictly increasing in \(\beta\). Hence there is a unique root
\[
 \boxed{
 V^s_{N,H}(\gamma_{N,H}(\tau),\tau)=T^I_{N,H},
 \qquad |\gamma_{N,H}(\tau)-\beta_c^I|\le L\tau.}
 \tag{BP23}
\]
At positive softness the finite integrals and the root are smooth.
Implicit differentiation and BP12 give
\[
 \boxed{|\gamma'_{N,H}(\tau)|\le L.}
 \tag{BP24}
\]
The uniform bound extends its Lipschitz control through zero.
The refined bounds BP20 with \(b\) replaced by \(\gamma_{N,H}\)
also hold: covariance with the increasing or decreasing scores
in Section 4.1 brackets its implicit derivative.

These are actual calibration roots of the actual quartic sign
law. No interpolation between separately chosen temperatures
is involved, and no critical slope is inserted into their
definition.

### 5.1 They select the true critical curve

For every fixed \(\tau\),
\[
 \lim_{N\to\infty}\limsup_{H\to\infty}
                  |\gamma_{N,H}(\tau)-b(\tau)|=0.
 \tag{BP25}
\]
The proof keeps HF's ambient-first order but uses the new target.

Below \(b(\tau)\), the infinite sign susceptibility is finite by
BP14, so \(V^s_{N,H}\le C_{\tau,\beta}\|w_N\|_2^2\).
The critical Ising target divided by \(\|w_N\|_2^2\) diverges
in the ambient-first limit, by its critical susceptibility
divergence and fixed interior subboxes. Thus a sufficiently
large source cannot have its root a fixed distance below
\(b(\tau)\).

Above \(b(\tau)\), the infinite free even quartic correlations
equal those of the plus state. Their lower bound by the square
of the positive plus magnetization, together with BP14, gives
\(V^s_{N,\infty}\ge c_{\tau,\beta}(\sum_xw_N(x))^2\),
of order \(N^6\). The critical Ising infrared upper bound puts
\(T^I_{N,H}\le C N^5\). Passing \(H\to\infty\) first rules out
a root a fixed distance above \(b(\tau)\) when \(N\) is large.
These are the same published ordered-state and infrared inputs
as HF/CV, with their exact scopes retained.

Both sides of BP25 have Lipschitz constant at most \(L\).
A finite softness grid therefore upgrades BP25 to
\[
 \boxed{
 \lim_{N\to\infty}\limsup_{H\to\infty}
       \sup_{0\le\tau\le T}
                 |\gamma_{N,H}(\tau)-b(\tau)|=0.}
 \tag{BP26}
\]
For clarity, first fix a grid fine enough that the two
Lipschitz oscillations between neighboring points total less
than the desired error. At its finitely many points BP25
gives eventual bounds for every sufficiently large \(N\)
and then every sufficiently large \(H\). Taking maxima of
these finitely many cutoffs proves BP26.

One can therefore select growing \(N_j,H_j\) with any prescribed
uniform error. Fixing a separate finite observation graph first,
uniform continuity of each of its observables supplies every
required observation tube, just as CV29. The selected roots
retain the uniform slope bound BP24. Their derivative densities
satisfy
\[
 \gamma'_j\ \stackrel{*}{\rightharpoonup}\ b'
                  \quad\hbox{in }L^\infty([0,T]).
 \tag{BP27}
\]
Integration by parts proves convergence against smooth tests;
the common \(L^\infty\) bound and density of smooth functions
in \(L^1\) give the stated weak-* convergence.

### 5.2 Consequences for the retained response estimates

LT's complete score and conditional-kernel formulas can be
evaluated on these paths using each observation law's actual
physical variance. Calibration of that variance to HF's
particular target is not needed for its differentiation
identity. BP26 pays the required critical observation tubes,
while BP24 replaces their formerly weighted-only slope control.

For example,
\[
 \int_0^T[\tau^2+\tau^3|\gamma'_j(\tau)|]\,d\tau
          \le T^3/3+LT^4/4,
 \tag{BP28}
\]
uniformly in \(j\); the same holds with \(b'\).
At a fixed finite observation graph, the separate low-color
integrals now have bounded parameter derivatives at zero.
This does not give a scale-uniform vanishing estimate for them.
The complete physical reorganization in
[six-color-response.md](six-color-response.md) supplies the
distinct exact cancellation of the sign higher colors.

The scalar physical amplitude is not set by the sign-variance
target. Its complete kernel and response remain in the
transport formula, and this calibration is not a fixed
pure-power normalization for the eventual field.

## 6. Uniform hardening of every quadrature critical point

This section uses UQ's positive quadrature domination, not
parameter differentiation of a quadrature rule. In particular
it does not assume derivative bounds uniform in the order \(N\).

Let \(Q_{g,N}\) be the exact positive \(N\)-node radial Gaussian
quadrature used in RC/UQ/CS, with symmetric physical prior
\(Q_{g,N}(dr)\) and independent fair signs. Its interaction is
the original \(\beta\phi_x\phi_y\). Its critical parameter is
the infinite free physical susceptibility threshold
\(\beta_c^{[N]}(g)\) of CT/CS.

Uniformly for all \(N\ge1\), all sufficiently large \(g\),
and \(\beta\in I\),
\[
 \boxed{
 \mathsf P^{I}_{\beta e^{-C/g}}
       \preccurlyeq\mathsf P^{Q}_{g,N,\beta}
       \preccurlyeq\mathsf P^{I}_{\beta e^{C/g}}.}
 \tag{BP29}
\]
These are finite free bond laws on any graph of degree at most
six, with the same constants. The full conditional radial
moments satisfy, for each fixed total degree \(p\),
\[
 e^{-C_p/g}\le
 E_{Q}\!\left[\prod_xr_x^{m_x}\mid\omega\right]
                    \le e^{C_p/g},
 \qquad \sum_xm_x\le p.
 \tag{BP30}
\]

Here are the changes needed to extend BC's continuous proof.
Set \(u=r-1\). UQ8 and UQ9 give, simultaneously in \(g,N\),
\[
 Q_{g,N}e^{g u^2/2}\le C,\qquad
 Q_{g,N}u=O(g^{-1}),\qquad
 Q_{g,N}|u|^m e^{A u^2}=O_{m,A}(g^{-m/2}).
 \tag{BP31}
\]
The exponent \(g/2\) is exactly UQ8's exponent after
\(u=(8g)^{-1/2}z\).

BC20 represents each open-edge factor as a positive integral
of \(r_xr_y e^{j_er_xr_y}\), with \(|j_e|\le\beta\).
At a fixed auxiliary record the one-site tilted quadrature
weights are
\[
 (1+u)^k e^{a u}\,Q_{g,N}(du),\qquad
 0\le k\le6+p,\quad |a|\le6\beta_+.
\]
Their normalizers are bounded away from zero because the tilt
differs from one by at most
\(C|u|(1+|u|)^{6+p}e^{C|u|}\) in absolute value.
BP31 then pays all the tilted centered moments. More
specifically,
\[
 |Q[u(\text{tilt}-1)]|\le C Q[u^2(1+|u|)^{6+p}e^{C|u|}]
                                      \le C/g,
\]
so the tilted **signed** first moment is \(O(g^{-1})\);
no discrete integration-by-parts formula is asserted.

After factoring these one-site laws, the residual signed-edge
Mayer factors are \(e^{j_eu_xu_y}-1\). Their connected
\(m\)-edge activities are bounded by \((C/g)^m\), with the
single-edge mean improving to \(O(g^{-2})\).
The same rooted logarithm as BC15--BC17 therefore has norm
\(O(g^{-2})\), uniformly in \(N\). A local moment insertion
changes \(k\) at finitely many sites; its one-site ratios are
\(1+O_p(g^{-1})\), and the change of the complete rooted
logarithm is \(O_p(g^{-2})\). This proves BP30 at each auxiliary
record and then in its positive mixture.

For a selected edge, keep its coupling as
\(a\in[-\beta,\beta]\), exactly as BC24. Its radial partition
ratio has derivative \(E_a(r_xr_y)\), now controlled by BP30.
Thus its conditional effective coupling lies between
\(\beta e^{-C/g}\) and \(\beta e^{C/g}\) for every outside
bond record. The two ordinary FK-Ising comparison kernels
are attractive, so BC's ordered heatbath construction proves
BP29. Attractiveness of the middle completion kernel is not
needed.

The conditional moment comparison BP30 identifies the
finiteness thresholds of the completion's sign and physical
susceptibilities. BP29 then yields
\[
 \boxed{
 \beta_c^I e^{-C/g}
       \le\beta_c^{[N]}(g)\le\beta_c^I e^{C/g}
                    \quad\hbox{for every }N\ge1.}
 \tag{BP32}
\]
If required, first choose \(g_0\) so all endpoint comparison
parameters lie in \(I\); testing just below and above these
two displayed values proves the threshold bracket. No
completion transition-continuity assertion is required.
The same bracket for the continuous model is BC's retained
critical window. Hence
\[
 \sup_{N\ge1}|\beta_c^{[N]}(g)-\beta_c(g)|\le C'/g.
 \tag{BP33}
\]

Combining BP33 with CS39's order convergence uniform on
compact positive \(g\)-intervals gives the new conclusion
\[
 \boxed{
 \lim_{N\to\infty}\sup_{g\ge g_0}
       |\beta_c^{[N]}(g)-\beta_c(g)|=0.}
 \tag{BP34}
\]
Given \(\varepsilon>0\), choose \(G\) with \(C'/G<\varepsilon\).
The tail \(g\ge G\) is paid by BP33 uniformly in \(N\); CS39
pays \(g\in[g_0,G]\) for every sufficiently large \(N\).
This is uniform convergence on the compactified hardening
half-line. It supplies no quantitative \(N\)-rate at a fixed
finite hardness.

In particular, for arbitrary choices \(N(g)\ge1\),
\[
 \beta_c^{[N(g)]}(g)\longrightarrow\beta_c^I
                   \qquad(g\to\infty).
 \tag{BP35}
\]
A choice with \(N(g)=1\) is included.

### 6.1 The weak-hardness endpoint and global uniform convergence

The opposite endpoint also has an order-uniform bound, from
CT's subcritical infrared inequality rather than a hardening
expansion. Let
\[
 G_{\mathcal L}(0)=\mathcal E(\delta_0)
      =\int_{[-\pi,\pi]^3}\lambda(k)^{-1}\frac{dk}{(2\pi)^3},
 \qquad
 m_0=\frac{\Gamma(1/2)}{\Gamma(1/4)}>0.
 \tag{BP36}
\]
Apply CT6 to the nonnegative source \(\delta_0\) in the
one-vertex free graph. Its variance is the physical prior
second moment. If \(\beta\le\beta_c^{[N]}(g)\), CT6 gives
\(Q_{g,N}r^2\le G_{\mathcal L}(0)/\beta\).
Equivalently,
\[
 \beta_c^{[N]}(g)
          \le \frac{G_{\mathcal L}(0)}{Q_{g,N}r^2}.
 \tag{BP37}
\]
One may instead apply the strict finite witness CT15 at every
\(\beta\) larger than the right side and take its infimum.
No assertion of continuity at a completion's transition is used.

Under \(z=g^{1/4}r\), the radial prior becomes
\(\nu_t(dz)\propto e^{-z^4+t z^2}\mathbf1_{z>0}\,dz\),
where \(t=2\sqrt g\). Let \(m(t)=\nu_t z\).
Gaussian quadrature matches its first moment for every
\(N\ge1\), and positivity gives
\[
 Q_{g,N}r^2\ge (Q_{g,N}r)^2
       =g^{-1/2}m(2\sqrt g)^2\ge g^{-1/2}m_0^2.
\]
The last inequality follows from
\(m'(t)=\operatorname{Cov}_{\nu_t}(z,z^2)\ge0\);
the sign is the elementary two-independent-copy identity for
two increasing functions on the line. Direct gamma integrals
give \(m(0)=m_0\). Therefore
\[
 \boxed{
 0<\beta_c^{[N]}(g)\le C_{\rm weak}\sqrt g,\qquad
 C_{\rm weak}=G_{\mathcal L}(0)/m_0^2,
 \quad N\ge1,\quad g>0.}
 \tag{BP38}
\]
CS's pointwise order limit gives the same upper bound for
\(\beta_c(g)\). In particular both thresholds tend to zero
as \(g\downarrow0\), uniformly in the quadrature order.

Choose a small lower cutoff using BP38 and a large upper
cutoff using BP33. On the intervening positive compact
interval use CS39. This proves
\[
 \boxed{
 \lim_{N\to\infty}\sup_{g>0}
             |\beta_c^{[N]}(g)-\beta_c(g)|=0.}
 \tag{BP39}
\]
This is a statement about the unscaled, physical inverse
temperatures. It does not control a relative error near
\(g=0\), where the temperatures themselves vanish.
These critical temperature statements do not provide a
fixed-alphabet universality theorem or an unrestricted
simultaneous hardening/mesh limit for the fields.

## 7. Sources, retained limits and handoff

The new monotone-score argument uses the following exact inputs.

- [CC](cluster-coefficient-response.md), CC10--CC22:
  factorization of a complete fixed-bond radial integral,
  signed single-edge cancellation, and its rooted expansion.
  BP4--BP8 retain the zero-source logarithm and supply the
  parameter disks needed for its differentiated norm.
- [NG](nonlinear-projection-geometry.md), its radial and joint
  association proof; and
  [GPPP25](https://arxiv.org/html/2501.05353v2),
  Propositions 4.8--4.10, opened directly for the actual
  association scope. Only unconditioned annealed bond
  association is needed.
- [BC](critical-boundary-comparison.md), BC18--BC30:
  the positive auxiliary-radius representation, conditional
  edge-odds interpolation, and ordered Ising heatbaths.
  Section 6 supplies the additional uniform quadrature
  moment argument before reusing them.
- [UQ](uniform-quadrature-completion.md), UQ2--UQ9:
  positive Gaussian-quadrature domination of centered even
  powers and the uniform scaled-radial exponential bound.
- [TC](thermal-completion-response.md), TC6:
  strict and uniform actual sign thermal response.
- [HF](critical-hardening-flow.md) and
  [CV](calibration-variation.md): critical source divergence,
  ordered-state witnesses, infrared upper bounds and the
  ambient-first selection structure. The new roots have a
  different, explicitly sign-based target.
- [CS](completion-subcritical-stability.md), CS37--CS39:
  uniform critical-threshold convergence on compact positive
  hardness intervals, used only after BP33 and BP38 pay
  the two ends of the positive hardness range.
- [CT](completion-critical-threshold.md), CT6 and CT15:
  the infrared bound for compact even scalar priors and its
  finite strict witness. Their one-site specialization in
  BP37 has a constant independent of the quadrature nodes.
- [SX](six-color-response.md): the shared complete bond
  action calculation and the separate full physical
  response reorganization in this batch.

The obstacle to a two-sided critical-curve bound in CV was
not an uncontrolled critical derivative. It was the absence
of a comparison controlling both parameter directions.
BP12 supplies such a comparison using the full bond density
and ordinary association. It does not require decay or
uniqueness of the mass-biased cluster mean.

The remaining tasks are geometric covariance estimates for
the full response, concentration of the complete coefficient,
and a compatible critical infrared construction with its
fixed amplitude. The original pure-power, non-Gaussian and
conformal-limit conclusions remain unproved.

