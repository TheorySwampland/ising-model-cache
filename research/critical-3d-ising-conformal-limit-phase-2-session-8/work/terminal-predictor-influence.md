# Terminal conditional predictors escape uniform absolute-influence classes

Date: 2026-10-29, America/Los_Angeles. Fourteenth exploration batch.
Starting main: 2b532354e5aa6f78bc9cc850e06634421e28062e.
Status: author derivations with the inherited inputs stated below;
not independently reviewed or formally certified. No priority claim.

## 1. Outcome and the actual model

The weighted quasilocal class in [OSC] is not automatically preserved
by the canonical conditional observable of actual spatial decimation.
This failure occurs in the original nearest-neighbor critical Ising
model, after the retained coordinates have already been rescaled.
It therefore cannot be dismissed as the growth of a support measured
in fine lattice units.

The mechanism has two exact parts. A conditional cell-average
predictor has magnetic endpoint coefficient one, by the tower
property. Its supremum over all retained records nevertheless tends
to zero when the retained lattice becomes sparse, by vanishing
critical plus-boundary magnetization. Its absolute coordinate
influence must consequently spread over an increasing number of
coarse sites. Every positive spatially weighted influence norm
diverges. The canonical coarse-source normalization cannot cancel
this divergence.

The same conditional map remains a contraction for the actual
covariance form and for convex functions of complete source vectors.
The already available terminal conditional-noise budget therefore
remains useful. A short additional calculation gives exact
full-configuration symmetric entropy bounds and a smaller retained
source error. This separates failure of one absolute-influence
closure proposal from failure of physical source replacement.

Fix the original critical free nearest-neighbor Ising law \(\mu\)
on \(\{\pm1\}^{\mathbb Z^3}\), and write
\[
 G(x,y)=\mu(\sigma_x\sigma_y),\qquad
 T_L=L\mathbb Z^3,\qquad
 \mathcal F_L=\sigma(\sigma_y:y\in T_L),\qquad
 Q_L=E_\mu[\,\cdot\mid\mathcal F_L].
 \tag{TPI1}
\]
Integers \(L\) tend to infinity. This note does not change the
critical prior with L. Let \(\nu_L\) be its actual marginal on
\(T_L\), identified with a law on coarse coordinates
\(\tau_z=\sigma_{Lz}\).

We adopt [RT1--RT2, RT18--RT23], and hence the fixed-period
hidden-mass input [HF13] on which those statements depend.
For each fixed L this gives a unique all-record hidden kernel
\(K_L^\tau\), exponentially quasilocal in \(\tau\), and a finite
all-field conditional covariance bound \(H_L\). The current-surgery
and periodic-sharpness inputs of HF retain their exploratory status.
Nothing here proves those inputs or makes \(H_L\) uniform in L.

For every fine site x put
\[
 m_{L,x}(\tau)=K_L^\tau\sigma_x ,
 \tag{TPI2}
\]
with \(m_{L,Lz}(\tau)=\tau_z\) at retained sites. These are the
actual conditional expectations almost surely and the RT
all-record versions everywhere. They are odd, bounded by one,
and exponentially quasilocal for each fixed L. Translation by
\(Lz\) commutes with the kernel.

The original-Ising endpoint functional is the one constructed at
the hard endpoint in [CQ, Section 9], or equivalently the adopted
ordinary-current odd projection. [OSC28, OSC35] applies to every
fixed exponentially quasilocal odd spin function and gives
\[
 \ell_I(F)
   =\lim_{|y|\to\infty}\frac{\mu(F\sigma_y)}{G(0,y)},
 \qquad
 |\ell_I(F)|\le\frac12\sum_u\delta_u(F).
 \tag{TPI3}
\]
The Ising specialization has \(K_g=1\). Only fixed-L endpoint
limits will be used. No interchange of L and y is assumed.

## 2. Vanishing size and a preserved magnetic coefficient

For \(r\ge1\), let
\[
 \mathfrak m(r)=
   \langle\sigma_0\rangle_{B_r}^{+,\beta_c},
 \qquad B_r=[-r,r]^3\cap\mathbb Z^3 .
 \tag{TPI4}
\]
Plus-boundary monotonicity and vanishing critical spontaneous
magnetization imply \(\mathfrak m(r)\downarrow0\).
The latter is the published original three-dimensional Ising
input of [Aizenman--Duminil-Copin--Sidoravicius][ADS].
No quantitative exponent for this convergence is used.

Whenever \(B_r(x)\cap T_L=\varnothing\), the DLR specification
and ferromagnetic boundary comparison give, for every record,
\[
             |m_{L,x}(\tau)|\le\mathfrak m(r).
 \tag{TPI5}
\]
Indeed condition also on the spins outside \(B_r(x)\). The
resulting finite Ising expectation is between the all-minus
and all-plus boundary expectations. Averaging leaves the
same bound. This argument uses the original pair law, rather
than a monotonicity assertion about a generated coarse action.

Take a cell midpoint
\(x_L=(\lfloor L/2\rfloor,\lfloor L/2\rfloor,\lfloor L/2\rfloor)\).
For all sufficiently large L,
\[
 M_L=m_{L,x_L},\qquad
 \|M_L\|_\infty\le
   \epsilon_L^{\rm mid}:=\mathfrak m(\lfloor L/8\rfloor)
                      \longrightarrow0 .
 \tag{TPI6}
\]
The use of \(L/8\) leaves a pin-free neighborhood also for
the covariance estimate in Section 7.

More directly relevant to [GP23], define the conditional
cell-average record
\[
 C_L=\{0,\ldots,L-1\}^3,\qquad
 B_L(\tau)=L^{-3}\sum_{x\in C_L}m_{L,x}(\tau).
 \tag{TPI7}
\]
It includes the retained spin at the cell corner. For
\(1\le r<L/4\), at most \(C(r+1)^3\) sites of \(C_L\) lie
within \(\ell^\infty\) distance r of \(T_L\). TPI5 bounds all
other sites. Hence
\[
 \|B_L\|_\infty
       \le C\left(\frac{r+1}{L}\right)^3+\mathfrak m(r).
 \tag{TPI8}
\]
With \(r=\lfloor\sqrt L\rfloor\), write the right side,
clipped at one, as \(\epsilon_L^{\rm av}\). Then
\(\epsilon_L^{\rm av}\to0\). This is an all-record bound,
including atypical retained configurations.

Despite these vanishing suprema, both endpoint coefficients
are exactly one:
\[
                      \ell_I(M_L)=\ell_I(B_L)=1 .
 \tag{TPI9}
\]
For \(y\in T_L\), the tower property gives
\[
 \mu(M_L\sigma_y)=G(x_L,y),\qquad
 \mu(B_L\sigma_y)=L^{-3}\sum_{x\in C_L}G(x,y).
 \tag{TPI10}
\]
For each fixed L, divide by \(G(0,y)\) and let y tend to
infinity through \(T_L\). Every fixed displacement ratio
tends to one by [UD10] at its ordinary-Ising scope. The
endpoint limit TPI3 exists for these fixed exponentially
quasilocal records, so this retained subsequence identifies
the same functional. The order of limits is essential.

## 3. Influence escapes even in rescaled coordinates

For a bounded function F of the retained record define
\[
 d_z(F)=\sup_{\tau_w=\tau'_w\ (w\ne z)}
                   |F(\tau)-F(\tau')|,\qquad
 \Omega_s^{\rm c}(F)=
       \sum_{z\in\mathbb Z^3}(1+|z|_\infty)^s d_z(F).
 \tag{TPI11}
\]
These are coarse-coordinate weights. There is no factor L
inside the weight. As a fine-lattice function, F has
coordinate oscillations only at \(Lz\), so the unweighted
sum in TPI3 is exactly \(\Omega_0^{\rm c}(F)\).

Let \(F_L\) stand for either \(M_L\) or \(B_L\), and let
\(\epsilon_L\) be the corresponding bound in TPI6 or TPI8.
Equations TPI3 and TPI9 imply
\[
 \Omega_0^{\rm c}(F_L)\ge2,\qquad
                         d_z(F_L)\le2\epsilon_L .
 \tag{TPI12}
\]
Consequently, for every integer \(R\ge0\),
\[
 \boxed{\quad
 \sum_{|z|_\infty>R}d_z(F_L)
      \ge 2-2\epsilon_L(2R+1)^3 .
 \quad}
 \tag{TPI13}
\]
For every fixed coarse radius R the lower bound tends to two.
Thus the family has no common summable influence envelope,
and its unweighted influence tails cannot vanish uniformly.
It cannot be relatively compact in the \(\Omega_0^{\rm c}\)
topology: the fixed-coordinate oscillations tend to zero,
while their total mass remains at least two.

Optimizing the radius makes the weighted obstruction explicit:
for every fixed \(s>0\) and all sufficiently large L,
\[
 \boxed{\quad
 \Omega_s^{\rm c}(F_L)
                \ge c_s\,\epsilon_L^{-s/3}\longrightarrow\infty .
 \quad}
 \tag{TPI14}
\]
Choose \(R\) to be a sufficiently small fixed multiple of
\(\epsilon_L^{-1/3}\), rounded down. Then
\(2\epsilon_L(2R+1)^3\le1\); at least one unit of influence
lies outside \(B_R\). Multiplying it by \((1+R)^s\) proves
TPI14. The exponent comes only from counting coarse sites
in three dimensions.

In particular these actual canonical records cannot remain
in a fixed ball of OSC30, whose exponent is greater than
three. They fail every positive weighted ball, not only
the particular sufficient exponent used there.
This is a statement about the raw conditional observable.
It does not say that every field-equivalent representative
must have a large norm.

### 3.1 Even plain supremum convergence does not control the coefficient

For each fixed L, truncate \(F_L\) to a finite set of retained
coordinates by freezing the exterior and odd-symmetrizing.
Call the result \(F_{L,n}\). [OSC27] gives
\[
 \|F_{L,n}\|_\infty\le\epsilon_L,\qquad
 \Omega_0^{\rm c}(F_{L,n}-F_L)\longrightarrow0
                         \quad(n\to\infty).
 \tag{TPI15}
\]
Choose a finite \(n(L)\) making the second quantity tend to
zero with L. Then the bounded odd cylinders
\(O_L=F_{L,n(L)}\) satisfy
\[
       \|O_L\|_\infty\longrightarrow0,\qquad
                         \ell_I(O_L)\longrightarrow1 .
 \tag{TPI16}
\]
Thus the endpoint functional is unbounded in the plain
supremum norm on the union of finite odd cylinder spaces.
In particular \(O_L/\epsilon_L\) is bounded by one, while
its endpoint coefficient diverges.

There is also a field-scale consequence, with no new
probabilistic assumption. Normalize a fixed positive reference
profile by its actual variance. For every fixed L, apply
the ordinary-Ising odd projection to \(O_L\), then choose
a sufficiently large field radius \(R_L\). The radii can
be chosen increasing so that
\[
 \|\Phi_{R_L}^{O_L}-\ell_I(O_L)\Phi_{R_L}^{\sigma}\|_2
       \longrightarrow0,\qquad
 \liminf_L\|\Phi_{R_L}^{O_L}(f_0)\|_2\ge1 .
 \tag{TPI17}
\]
Here \(f_0\) is the profile used to make
\(\|\Phi_R^\sigma(f_0)\|_2=1\). This is a diagonal
counterexample to replacing a growing family by zero merely
because its microscopic supremum vanishes. It is not a
counterexample to the fixed-window theorem or to OSC's
weighted uniformity theorem.

## 4. The actual coarse-source normalization does not remove the escape

Let the fine mesh be a and the retained mesh \(\bar a=aL\).
For a source constant on fine cells, the following identity
is exact:
\[
 b_a\sum_{z\in\mathbb Z^3}f(aLz)
                  \sum_{x\in C_L}m_{L,x+Lz}
   =b_{\bar a}\sum_z f(\bar a z)\,
                 A_{a,L} B_L(\theta_z\tau),
 \qquad
 A_{a,L}=L^3\frac{b_a}{b_{\bar a}}.
 \tag{TPI18}
\]
This retains the complete conditional record and the real
normalization ratio. For a smooth fine source \(f(ax)\),
[GP23] pays the cell replacement at \(O_f(aL)\) in each
fixed moment norm under its original source envelope.
That estimate is separate from the exact cell-constant
identity TPI18.

For GP's pressure convention \(b_a=P_I^{-1}(a^3)\), the
normalization factor obeys
\[
                              A_{a,L}\ge1 .
 \tag{TPI19}
\]
Indeed \(P_I\) is the relative magnetic pressure, convex
and increasing on nonnegative arguments, with \(P_I(0)=0\).
Convexity gives
\(P_I(L^3b_a)\ge L^3P_I(b_a)=(aL)^3=P_I(b_{aL})\),
which proves TPI19. No magnetic exponent is used.

There is an equally direct actual-variance version. For
integer \(R=Lr\), put
\[
 V_R^\square=\mu\left(\sum_{x\in C_R}\sigma_x\right)^2,
 \qquad b_{1/R}=(V_R^\square)^{-1/2}.
 \tag{TPI20}
\]
Partition \(C_R\) into \(L^3\) translates of \(C_r\).
The triangle inequality in the actual covariance Hilbert
space gives \(\sqrt{V_R^\square}\le L^3\sqrt{V_r^\square}\).
Thus TPI19 holds for these variance normalizers too.
Fixed positive smooth reference profiles comparable to
cubes give a positive constant lower bound in place of one.

Combining TPI14 and TPI19 proves
\[
 \Omega_s^{\rm c}(A_{a,L}B_L)
       \ge c_s(\epsilon_L^{\rm av})^{-s/3}\longrightarrow\infty
 \qquad (L\to\infty)
 \tag{TPI21}
\]
in the stated normalizations, including admissible paths
with \(aL\to0\). The actual canonical cell observable used
by GP therefore cannot enter a fixed OSC weighted ball
just by inserting its prescribed normalization.

More generally, if scalars \(a_L\) keep
\(|\ell_I(a_LF_L)|=|a_L|\) bounded away from zero, their
weighted norms still diverge. Keeping a positive weighted
norm bounded by scalar shrinking instead forces the
magnetic coefficient to zero.

## 5. A covariance-adapted interface survives exactly

Absolute influences take separate worst cases for each pin.
The preceding obstruction does not destroy the cancellations
and correlations present under the actual retained prior.
For every finite real source h, put
\[
 X_h=\sum_xh_x\sigma_x,\qquad M_{L,h}=Q_LX_h
                             =\sum_xh_xm_{L,x}.
 \tag{TPI22}
\]
Conditional expectation is an orthogonal projection in
\(L^2(\mu)\), so
\[
 \|M_{L,h}\|_2^2+\|X_h-M_{L,h}\|_2^2
      =\|X_h\|_2^2,\qquad
 \operatorname{Cov}(M_L)\preceq\operatorname{Cov}(\sigma)
 \tag{TPI23}
\]
as quadratic forms on all finitely supported signed sources.
The bound has constant one at every period. Equivalently,
the map from the original linear-source covariance Hilbert
space to the nonlinear retained-source space has norm at
most one, even though TPI21 diverges.

For every finite source vector \(\mathbf X\) and every convex
function F for which the expectations exist,
\[
 E_\mu F(Q_L\mathbf X)\le E_\mu F(\mathbf X).
 \tag{TPI24}
\]
In particular \(\mu e^{M_{L,h}}\le\mu e^{X_h}\).
The original physical source envelopes pass with no
period-dependent influence prefactor. For signed h,
one may further use the established envelope with
absolute source coefficients; TPI24 is not an unsupported
Gaussian covariance bound for arbitrary signed h.

For nested retained sets
\(T_{L_0}\supset T_{L_1}\supset\cdots\supset T_{L_n}\),
the tower identity gives \(Q_{L_j}Q_{L_i}=Q_{L_j}\) for
\(j\ge i\). The martingale differences are orthogonal:
\[
 \|X-Q_{L_n}X\|_2^2
   =\|X-Q_{L_0}X\|_2^2
       +\sum_{j=1}^n
          \|Q_{L_{j-1}}X-Q_{L_j}X\|_2^2 .
 \tag{TPI25}
\]
The Jensen and exact terminal-composition mechanisms are
already in GP17--GP23 and are credited here. Their role
in this note is to identify a viable covariance interface
in the presence of the new absolute-influence obstruction.
They do not construct a closed nonlinear critical action
space or compare different critical priors.

## 6. Exact entropy costs distinguish full and retained sources

The following finite-source consequence sharpens the explicit
information comparison at one terminal kernel. It uses
RT23's all-field conditional Hessian; no new hidden-mixing
argument is needed.

Keep \(X=X_h\), \(M=Q_LX\), let \(h_{\rm hid}\) be h
restricted to hidden sites, and put
\[
 v=H_L\|h_{\rm hid}\|_2^2,\qquad
 \Gamma(\tau)=\log K_L^\tau e^X=M(\tau)+r(\tau).
 \tag{TPI26}
\]
For \(q_\tau(t)=\log K_L^\tau e^{tX}\), RT23 gives
\(0\le q_\tau''(t)\le v\) at every real t. Therefore
\[
 0\le r(\tau)\le v/2,\qquad
 0\le q_\tau'(1)-q_\tau'(0)\le v .
 \tag{TPI27}
\]
The first statement is precisely the complete conditional
remainder already retained in GP18.

On the full spin space write
\(d\mu_X=e^X\,d\mu/Z_X\) and
\(d\mu_M=e^M\,d\mu/Z_M\). Since \(\mu_M\) changes only
the retained prior, \(E_{\mu_M}(X-M)=0\). Direct calculation
then gives
\[
 \begin{split}
 D(\mu_M\Vert\mu_X)&=\log(Z_X/Z_M),\\
 D(\mu_X\Vert\mu_M)+D(\mu_M\Vert\mu_X)
          &=E_{\mu_X}(X-M).
 \end{split}
 \tag{TPI28}
\]
Conditional on the retained record under \(\mu_X\), the
last mean is \(q_\tau'(1)-q_\tau'(0)\). Hence the exact
full-configuration bounds are
\[
 \boxed{\begin{split}
 0\le\log(Z_X/Z_M)&\le v/2,\\
 D_{\rm sym}(\mu_X,\mu_M)&\le v,\\
 \|\mu_X-\mu_M\|_{\rm TV}&\le \tfrac12\sqrt v.
 \end{split}}
 \tag{TPI29}
\]
The entropy is the sum of its two orientations, and TV
uses the usual half-\(L^1\) convention. The estimates
are valid for every finite real h, not only a small
source expansion. Absolutely summable h follow by uniform
source truncation, which includes each fixed-mesh Schwartz
source used below.

The retained marginal of \(\mu_X\) is the actual law
\(\nu_L^\Gamma\), whereas that of \(\mu_M\) is
\(\nu_L^M\). Their relative action is r, of range at
most \(v/2\). Interpolation of the exact densities gives
\[
 D_{\rm sym}(\nu_L^\Gamma,\nu_L^M)
       =\int_0^1\operatorname{Var}_{\nu_L^{M+tr}}(r)\,dt
       \le v^2/16,\qquad
 \|\nu_L^\Gamma-\nu_L^M\|_{\rm TV}
       \le v/8.
 \tag{TPI30}
\]
The variance bound uses the elementary range-squared
bound \( \operatorname{Var}(r)\le(\sup r-\inf r)^2/4 \).
For TV, differentiate the normalized density along
\(\nu_L^{M+tr}\). Its variation is at most one half
the mean absolute deviation of r, hence at most one
quarter of its range, integrated over \(0\le t\le1\).
This better retained-source error is compatible with
the \(O(\sqrt v)\) full-configuration error: observing
the record has integrated out the linear hidden noise.
No equality of the full and retained experiments is
asserted at nonzero v.

For normalized smooth sources,
\(\|h_{\rm hid}\|_2^2\le C_f b_a^2a^{-3}\).
Thus any admitted terminal schedule satisfying
\(H_{L(a)}b_a^2a^{-3}\to0\) has the complete comparisons
TPI29--TPI30, even while TPI21 diverges. This is the same
terminal conditional-noise budget already present in GP;
the exact entropy identities expose its different costs
before and after retention. They require neither a
uniform absolute-influence norm nor a new comparison
between critical laws.

## 7. The conditional covariance constants must grow

The dependence on terminal period cannot simply be dropped.
Let \(\mathcal H_L\) be the optimal uniform conditional
covariance operator bound for \(K_L^\tau\), at zero
additional source. It is no larger than RT's chosen
finite \(H_L\). We now give a lower bound on this
constant, and hence on every admissible upper bound.

Let \(a_L=\lfloor L/8\rfloor\), center a cube \(D_r\) at
\(x_L\), and take \(1\le r\le a_L\). Every site of this
cube has a pin-free neighborhood of radius \(a_L\).
Write \(\varepsilon=\mathfrak m(a_L)\). For
\(S_r=\sum_{x\in D_r}\sigma_x\),
\(|Q_LS_r|\le\varepsilon|D_r|\). The variance identity,
the original critical susceptibility lower bound of
[PC7] and positivity of correlations give
\[
 \begin{split}
 \mathcal H_L
 &\ge |D_r|^{-1}E_\mu\operatorname{Var}(S_r\mid\mathcal F_L)\\
 &= |D_r|^{-1}\{\mu(S_r^2)-\mu[(Q_LS_r)^2]\}\\
 &\ge c r^{4/3}-C\varepsilon^2r^3 .
 \end{split}
 \tag{TPI31}
\]
Indeed, pairs with one point in the middle half of \(D_r\)
give \(\mu(S_r^2)\ge c r^3\chi(c r)\), and
\(\chi(r)\ge c r^{4/3}\). Choosing r to be a sufficiently
small multiple of
\(\min\{L,\varepsilon^{-6/5}\}\), with integer rounding,
yields for all large L
\[
 \boxed{\qquad
 \mathcal H_L\ge
 c\left[\min\{L,\mathfrak m(\lfloor L/8\rfloor)^{-6/5}\}
      \right]^{4/3}\longrightarrow\infty .
 \qquad}
 \tag{TPI32}
\]
This does not assign a power law to \(\mathfrak m\), and
does not provide an upper growth rate for \(H_L\).
It proves that a period-independent conditional covariance
budget is impossible for this actual sparse terminal map.

## 8. Consequences for spatial closure

There are three distinct statements.

1. The raw canonical conditional observable, including its
   actual coarse-source normalization, escapes every fixed
   positive weighted absolute-influence class. The same
   phenomenon produces local cylinders with vanishing
   suprema and nonvanishing magnetic field coefficients.
2. The conditional map retains exact covariance and convex-order
   contraction, and complete source experiments obey the
   terminal noise budget. These are compatible with the
   escaping influences because they use the actual prior.
3. A useful spatial renormalization theorem still needs a
   critical action class and an observable representation
   controlled in that class. A signed or covariance-adapted
   norm is a possible interface; TPI23 alone does not control
   changing priors, nonlinear action response or scale-Cauchy
   convergence.

The obstruction does not exclude the specially controlled
growing-support nonlinear averages proved concurrently in
[MBO]. That positive-kernel and Taylor-derivative mechanism
retains algebraic field/source rates without a fixed weighted
influence ball. This note also does not refute O1 or the prescribed
conformal-limit proposition. It rules out automatic closure
of a specific proposed absolute-influence class under the
actual terminal conditional transformation.

The concurrently read unit 7 [critical-geometric-flow note][GF]
removes coefficient drift from integrated parameter response.
That is a different critical-parameter operation; it does
not supply a spatial absolute-influence bound for the
terminal records studied here.

## Sources and scope

The root guide and complete unit ENTRY were read. New
derivations concern TPI9--TPI21, the exact entropy identities
TPI28--TPI30 and the unavoidable covariance growth
TPI31--TPI32. The fixed-period hidden kernels, critical
endpoint functional, original susceptibility estimates and
GP's conditional composition are adopted at their stated
scopes; unchanged proofs were not independently audited.

[ADS]: https://arxiv.org/abs/1311.1937
[HF13]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-hidden-flow.md
[RT1--RT2, RT18--RT23]: robust-terminal-kernels.md
[RT23]: robust-terminal-kernels.md
[OSC]: odd-source-contraction.md
[OSC28, OSC35]: odd-source-contraction.md
[OSC27]: odd-source-contraction.md
[CQ, Section 9]: compact-quartic-projection.md
[GP23]: growing-period-transport.md
[PC7]: block-projection-closure.md
[UD10]: unrestricted-source-decoupling.md
[MBO]: mesoscopic-odd-observations.md
[GF]: https://github.com/TheorySwampland/ising-model-cache/blob/2b532354e5aa6f78bc9cc850e06634421e28062e/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-geometric-flow.md
