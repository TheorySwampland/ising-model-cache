# Growing families of mesoscopic interactions through the terminal kernel

Date: 2026-10-29, America/Los_Angeles. Sixteenth exploration batch.
Starting main: 63f1f2ecbcafe84f1d4dcbc75f06dc486e6cc676.
Status: author derivation, conditional on the explicitly inherited
RT/HF terminal-kernel input. Not independently reviewed or formally
certified; no priority claim.

## 1. What changes relative to a fixed macroscopic potential

The self-consistent construction in [STA] permits a growing number
of nonlinear interactions of variance-normalized block spins.
Their complete potential need not have bounded oscillation or a
bounded global gradient. A uniform Hessian bound, together with a
summed conditional noise budget, is enough.

Here the starting law is always the specified original critical
nearest-neighbor free Ising state. Partition a region of diameter
R into disjoint lattice cubes of side r. There are
\(m\asymp(R/r)^3\) blocks. Normalize each block sum by its actual
unperturbed critical standard deviation. For a potential on the m
block coordinates with Hessian norm at most k, the sufficient budget is
\[
 \boxed{\quad
 \delta_{R,r,L}
   =kH_Lm\,\frac{r^3}{W_r}
   \le CkH_L R^3r^{-13/3},\qquad
 W_r=\mu\left(\sum_{x\in\{1,\ldots,r\}^3}\sigma_x\right)^2 .
 \quad}                                                     \tag{MIA1}
\]
The fixed-period constant \(H_L\) is inherited, not newly estimated.
The susceptibility power \(4/3\) is the earlier lower bound [PC7].

For \(r=\lfloor R^\theta\rfloor\), every \(9/13<\theta<1\)
admits a growing retained period \(L(R)\) with \(\delta\to0\).
The number of nonlinear terms may grow as \(R^{3(1-\theta)}\).
The exact changed law has an explicit record-dependent, linearly
tilted-kernel approximation with full-configuration total variation
O(delta), symmetric relative entropy O(delta squared), and complete
log-normalizer error O(delta). These are consequences of a common
conditional calculation, not of small total microscopic energy.

The class includes signed quadratic block interactions and nonlinear
interactions on a graph of bounded degree. It still does not contain
the original microscopic nearest-neighbor energy with a vanishing
budget. Nor does the construction identify a critical trajectory,
an autonomous finite-coordinate action, or a contraction under
spatial rescaling. The exact underlying retained marginal remains.

## 2. The original law, physical block normalization, and kernel input

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\) on \(\mathbb Z^3\), and put
\[
 G(x)=\mu(\sigma_0\sigma_x),\qquad
 \chi(r)=\sum_{|x|_\infty\le r}G(x).
\]
For integer \(r\ge2\), let \(B_r=\{1,\ldots,r\}^3\),
\(n_r=r^3\), and define \(W_r\) as in MIA1. The adopted inputs give
\[
 c r^3\chi(r)\le W_r\le C r^3\chi(r),\qquad
 c r^{4/3}\le\chi(r)\le Cr^2.                                \tag{MIA2}
\]
For completeness, the block comparison only counts overlap:
\(W_r=\sum_uG(u)|B_r\cap(B_r-u)|\). The upper bound is immediate.
For \(|u|_\infty\le r/2\) the overlap is at least \(c r^3\);
MMS and fixed-factor susceptibility doubling compare
\(\chi(r/2)\) to \(\chi(r)\). This uses [PC5--PC9] at the original
Ising endpoint. The \(4/3\) bound is an adopted repository
derivation from the reflected inequality of [Duminil-Copin--Panis],
not a claim that the primary paper states a susceptibility exponent.

Choose disjoint translates \(B_b\) of \(B_r\), \(1\le b\le m\),
inside a cube of side at most \(C R\), and set
\[
 Z_b(\sigma)=W_r^{-1/2}\sum_{x\in B_b}\sigma_x,\qquad
 Z=(Z_1,\ldots,Z_m)\in\mathbb R^m.                            \tag{MIA3}
\]
In particular, \(\mu Z_b^2=1\). The Z coordinates are not assumed
independent. Their covariance across different blocks is retained
in the actual prior and in every action below.

For \(P=L\mathbb Z^3\), let \(\nu=\mu|_{\mathcal F_P}\) and
\(K^\tau=\mu(\,\cdot\,|\mathcal F_P=\tau)\), with the all-record
version supplied by [RT18--RT23]. The inherited premise is that,
after any finite real microscopic linear field h, the hidden
spin Hessian satisfies
\[
 \operatorname{Var}_{K_h^\tau}\sum_{x\notin P}a_x\sigma_x
       \le H_L\sum_{x\notin P}a_x^2
       \quad\hbox{for all finitely supported signed }a.        \tag{MIA4}
\]
The same finite \(H_L\) works for every record, finite hidden
subgraph, further pin, and real field. These are the RT/HF
exploratory inputs, including HF's stated hidden-mass
dependencies. They are not proved again here.

The published [Ding--Song--Sun] inequality supplies entrywise
covariance comparison at arbitrary real fields. The signed
quadratic bound MIA4 is obtained in RT using the row and column
sum of its common nonnegative majorant. An entrywise comparison
is not silently promoted to comparison by the original physical
covariance matrix.

Write \(e_b\) for the b-th Euclidean unit vector and
\[
 v_x=W_r^{-1/2}e_b\quad(x\in B_b),\qquad
 v_x=0\quad(x\notin\cup_b B_b),\qquad
 S_B=H_L\sum_{x\notin P}v_xv_x^T,\qquad D_B=\operatorname{tr}S_B .
\]
Disjointness makes \(S_B\) diagonal, whether or not the physical
block variables are correlated:
\[
 \boxed{\quad
 S_B\preceq s_r I,\quad s_r=H_Ln_r/W_r,\qquad
 D_B\le m s_r\le C H_Lm r^{-4/3}.
 \quad}                                                     \tag{MIA5}
\]
This is a conditional covariance majorant, not a diagonalization
of the actual block covariance. MIA4 holds at all additional
linear Z fields, so integration of the Hessian also gives the
centered Gaussian Laplace bound with \(S_B\).
Below \(\delta=kD_B\) is the exact trace budget; MIA1's
\(\delta_{R,r,L}=km s_r\) is its deterministic upper bound.

## 3. The growing action and its self-consistent representation

Let \(V:\mathbb R^m\to\mathbb R\) be \(C^{1,1}\) with
\(\operatorname{Lip}(\nabla V)\le k\). V may depend on R, r,
and the whole block graph. No bound is imposed on
\(\nabla V(0)\), \(\sup|\nabla V|\), or the size of V on the
configuration space. All normalizers are finite at each R:
each \(Z_b\) is bounded on the actual Ising space.

The actual changed law is
\[
             d\mu^V=\frac{e^{V(Z)}}{\mu e^{V(Z)}}\,d\mu .
                                                               \tag{MIA6}
\]
For each retained record define
\[
 F_\tau(p)=\log K^\tau e^{p\cdot Z},\qquad
 z_\tau=\nabla F_\tau(\nabla V(z_\tau)),\qquad
 p_\tau=\nabla V(z_\tau).
                                                               \tag{MIA7}
\]
If \(q=k\|S_B\|<1\), MIA7 has a unique solution by contraction:
\(\nabla F_\tau\) is \(\|S_B\|\)-Lipschitz at every p.
For instance, iteration from zero converges geometrically with
factor q. Measurability in the record follows from this iteration.
No assumption of a unique global mean-field phase is involved;
the contraction is inside the conditional kernel.

Define the exact linear-reference kernel and approximate action
\[
 \begin{split}
 Q_\tau(d\sigma)&=
             e^{p_\tau\cdot Z-F_\tau(p_\tau)}K^\tau(d\sigma),\\
 T_\tau&=F_\tau(p_\tau)+V(z_\tau)-p_\tau\cdot z_\tau,\\
 A_\tau&=\log K^\tau e^{V(Z)}=T_\tau+r_\tau .
 \end{split}                                                 \tag{MIA8}
\]
Under \(Q_\tau\), \(Y=Z-z_\tau\) is centered with the same
Gaussian majorant \(S_B\). Taylor's theorem gives the exact residual
\[
 R_\tau(\sigma)=V(Z)-V(z_\tau)-p_\tau\cdot(Z-z_\tau),
 \qquad |R_\tau|\le(k/2)|Y|^2,\qquad
 r_\tau=\log Q_\tau e^{R_\tau}.                               \tag{MIA9}
\]
The Gaussian quadratic integral of [NMT5], used in [STA], yields
\[
              -kD_B/2\le r_\tau
                  \le\frac{kD_B}{2(1-q)}.                    \tag{MIA10}
\]
Every record has this bound. The gradient can grow with m or
with an external source; it has been included exactly in
\(p_\tau\), rather than paid through a global Lipschitz constant.

Hereafter suppose \(\delta=kD_B\le\delta_0\), for one small
absolute \(\delta_0\). In particular \(q\le\delta_0\).
The reference noise obeys
\(Q_\tau e^{|Y|^2/(4D_B)}\le e^{1/2}\). Thus, for
\(0\le t\le1\),
\[
 Q_\tau^{tR_\tau}|R_\tau|^j\le C_j\delta^j,\qquad
 \left\|\frac{e^{R_\tau}}{Q_\tau e^{R_\tau}}-1\right\|_2
       \le C\delta,                                         \tag{MIA11}
\]
for every fixed positive integer j. The denominator is bounded
below by \(\exp(-\delta/2)\). The numerator estimate follows
from \(|e^R-1|\le |R|e^{|R|}\) and the same quadratic
exponential. These bounds also hold for a mixture of the
records because their constants are uniform.

## 4. A full microscopic approximation, with the retained prior intact

Let
\[
 d\bar\nu(\tau)=\frac{e^{T_\tau}}{\nu e^T}\,d\nu(\tau),\qquad
 d\bar\mu^V(\sigma)=d\bar\nu(\tau)Q_\tau(d\sigma\mid\tau).
                                                               \tag{MIA12}
\]
Equivalently, this one well-defined probability law has density
\[
 \frac{d\bar\mu^V}{d\mu}=
 \frac{\exp\{V(z_\tau)+p_\tau\cdot(Z-z_\tau)\}}
      {\mu\exp\{V(z_\tau)+p_\tau\cdot(Z-z_\tau)\}} .
                                                               \tag{MIA13}
\]
It is a linearly tilted *hidden* kernel, with a retained
record-dependent field and its exact normalizer. The retained
law is not replaced by an independent or Gaussian block law.

The likelihood between MIA6 and MIA12 is exactly
\(e^{R_\tau}/\bar\mu^V e^{R_\tau}\). MIA11 applies after
mixing with \(\bar\nu\). Consequently
\[
 \begin{split}
 |\log\mu e^{V(Z)}-\log\nu e^T|&\le C\delta,\\
 \|\mu^V-\bar\mu^V\|_{\rm TV}&\le C\delta,\\
 D_{\rm KL}(\mu^V\|\bar\mu^V)
       +D_{\rm KL}(\bar\mu^V\|\mu^V)&\le C\delta^2 .
 \end{split}                                                 \tag{MIA14}
\]
For the last line interpolate by \(tR_\tau\). The symmetric
entropy equals the integral of
\(\operatorname{Var}_{\bar\mu^{V,tR}}R_\tau\), which is
\(O(\delta^2)\) by MIA11. Total variation also follows directly
from the L2 density bound. Pushforward to the entire retained
record preserves these upper bounds.

All finite microscopic spin marginals and all bounded measurable
configuration observables therefore compare with this same
error. The theorem does not require that \(\mu^V\) have the
uniform global field moments of the unperturbed critical law.
Such moments can fail for a large changed action and are not
inferred from a conditional covariance bound.

The actual changed hidden kernels also satisfy
\[
 \operatorname{Cov}_{K_h^{\tau,V}}(Z)
       \preceq (1+C\delta)S_B,\qquad
 \log K_h^{\tau,V}
       e^{u\cdot(Z-K_h^{\tau,V}Z)}
       \le\tfrac12(1+C\delta)u^TS_Bu .
                                                               \tag{MIA15}
\]
For every additional field h, repeat MIA7 with that field
already present. The density comparison and scalar fourth
moment bound prove the covariance assertion; integrating
the resulting all-field Hessian proves the second assertion.
The constants are uniform in h, m, the block locations, and
the gradient of V. Their only small parameter is the stated
trace-curvature budget.

## 5. Network interactions and a weighted budget

A concrete class is
\[
 V(z)=\ell\cdot z+\sum_{b=1}^m v_b(z_b)
                       +\sum_{bc\in\mathcal G}w_{bc}(z_b,z_c).
                                                               \tag{MIA16}
\]
Assume the graph \(\mathcal G\) has degree at most d,
\(|v_b''|\le k_0\), and each two-variable Hessian has
operator norm at most \(k_1\). Then
\(\|\nabla^2V\|\le k_0+d k_1\). Indeed, the quadratic
form of the sum of edge Hessians is bounded in absolute
value by
\(k_1\sum_{bc\in\mathcal G}(u_b^2+u_c^2)\le d k_1|u|^2\).
The same conclusion holds for \(C^{1,1}\) terms through
their almost-everywhere Hessians. Linear fields \(\ell\)
have no curvature cost.

Examples include arbitrary fixed-strength signed terms
\(\lambda_b z_b^2/2\), bounded-curvature saturation potentials,
and nearest-neighbor block terms
\(J_{bc}(z_b-z_c)^2/2\), at uniformly bounded degrees and
strengths. With \(\lambda_b=\lambda\), the quadratic example is
\[
 \frac{\lambda}{2}\sum_bZ_b^2
   =\frac{\lambda}{W_r}
          \sum_b\sum_{\{x,y\}\subset B_b}\sigma_x\sigma_y
           +\frac{\lambda mn_r}{2W_r}.                       \tag{MIA17}
\]
It has a diverging number of interaction terms and an increasing
spatial range. Its fixed exponential-diameter interaction norm
need not be small, so MIA14 is not merely an application of
RT's original short-range perturbation neighborhood.

An anisotropic version pays heterogeneous curvature.
Suppose a deterministic positive definite matrix B satisfies
\(-B\preceq\nabla^2V(z)\preceq B\) almost everywhere.
Use coordinates \(w=B^{1/2}z\). The transformed potential
has gradient Lipschitz constant one and reference majorant
\(B^{1/2}S_BB^{1/2}\). The corresponding sufficient quantities are
\[
 q_B=\|B^{1/2}S_BB^{1/2}\|<1,\qquad
 \delta_B=\operatorname{tr}(B S_B)
      =H_L\sum_b B_{bb}\frac{|B_b\setminus P|}{W_r}.
                                                               \tag{MIA18}
\]
MIA10--MIA15 apply in those coordinates, with the covariance
bound transformed back. This directly handles unequal block
variances by replacing \(W_r\) by each block's own variance.
For positive semidefinite B, apply this statement to
\(B+\varepsilon I\) and pass to zero at fixed finite m;
the affine directions are absorbed in the exact linear
reference. No dimension-independent inverse of B is assumed.

## 6. One full-real-scale schedule with a growing number of terms

Fix
\[
 \frac9{13}<\theta<1,\qquad
 r(R)=\lfloor R^\theta\rfloor,\qquad
 \gamma=\frac{13\theta}{3}-3>0 .
                                                               \tag{MIA19}
\]
Take a maximal regular array of disjoint r-cubes in a
fixed R-scaled cube. Then \(m\asymp R^{3(1-\theta)}\).
Let \(L_j=2^j\) and choose a finite nondecreasing envelope
\[
 W_j^*\ge 2^j+\max_{1\le i\le j}H_{L_i}.
\]
For every sufficiently large real R put
\[
 j(R)=\max\{j:W_j^*\le R^{\gamma/2}\},\qquad L(R)=2^{j(R)} .
                                                               \tag{MIA20}
\]
Then \(L(R)\to\infty\), \(H_{L(R)}\le R^{\gamma/2}\), and
\[
 \frac{L(R)}{r(R)}\longrightarrow0,\qquad
 \delta_{R,r(R),L(R)}
             \le C k R^{-\gamma/2}.                          \tag{MIA21}
\]
The first limit follows from
\(\gamma/2-\theta=(7\theta/3-3)/2<0\).
The retained fraction \(L(R)^{-3}\) tends to zero, while
the number of blocks diverges. Floors and changes in the
maximal block array only alter constants. The statement
holds at every sufficiently large real R, not just on a
selected sequence.

Thus any network class MIA16 with a common curvature bound
has full microscopic TV error \(O(R^{-\gamma/2})\) and
symmetric entropy \(O(R^{-\gamma})\) under this schedule.
These are admitted approximation rates. They are not
critical exponents and do not estimate \(H_L\) at a
prescribed polynomial period.

The gain over a direct bounded-gradient calculation is
concrete. If every single-block derivative is bounded but
nonzero, the Euclidean gradient of the summed action can
be of order \(\sqrt m\). The earlier frozen-mean estimate
then pays \(m^2H_L/\chi(r)\), which using MIA2 would require
\(\theta>9/11\) for a growing-period diagonal of this kind.
Self-consistent centering instead pays
\(mH_L/\chi(r)\) and admits \(\theta>9/13\).
For quadratic block terms the global bounded-gradient
premise is unavailable altogether.

## 7. Original physical sources can be kept as a second coordinate

This action theorem can retain the complete normalized
physical field without assigning independent priors to
the blocks. Let
\[
 X_R=c_R\sum_x\sigma_x\delta_{x/R}\in\mathcal E,\qquad
 \mathcal E=\{f:\langle z\rangle^4f\in H^2\}^* ,
 \quad
 c_R=\left[\mu\left(\sum_xf_0(x/R)\sigma_x\right)^2\right]^{-1/2},
                                                               \tag{MIA22}
\]
with the same positive reference bump as [NMT1].
The action remains V(Z). Apply [STA] to the joint linear
coordinate \((Z,X_R)\in\mathbb R^m\oplus\mathcal E\), with
potential \(\widetilde V(z,x)=V(z)\).
The joint majorant is the actual Gram sum
\[
 S_{\rm joint}
  =H_L\sum_{x\notin P}
       (v_x,c_R\delta_{x/R})\otimes(v_x,c_R\delta_{x/R}),\qquad
 \operatorname{tr}S_{\rm joint}=D_B+D_X,\quad
 D_X\le C H_L R^{-4/3}.                                     \tag{MIA23}
\]
The off-diagonal blocks are kept. The trace identity does
not assert their vanishing. The last bound uses the point
evaluation estimate in NMT2 and the original \(V_R\ge cR^{13/3}\).

The self-consistent reference is the same \(Q_\tau\) as
before; its field coordinate is \(x_\tau=Q_\tau X_R\).
The feature version STA27--STA28 charges curvature only
to Z, so the small parameters remain
\(\delta=kD_B\) and \(q=k\|S_B\|\). The physical trace
\(D_X\) is not added to the action budget.
The variational/source calculation of [STA] gives, for
every fixed source ball,
\[
 \boxed{\quad
 \left|\log\mu^V e^{X_R(f)}
       -\log\bar\nu e^{x_\tau(f)}\right|
 \le C\delta+C\delta\sqrt{t_f}+\frac{t_f}{2(1-q)}
 \le C_{k,\|f\|_{\mathcal H}}(D_B+D_X),\quad
 t_f=H_Lc_R^2\sum_{x\notin P}f(x/R)^2 .
 \quad}                                                     \tag{MIA24}
\]
Both log-MGFs use their own exact zero-source normalizers.
To make the source mechanism explicit, add f before solving
the conditional self-consistency equation. The approximate
action \(T_\tau(f)\) is convex in f, has derivative
\(x_{\tau,f}\), and its gradient increments are bounded
by the physical part of \(S_{\rm joint}/(1-q)\).
Integrating from zero yields
\[
 0\le T_\tau(f)-T_\tau(0)-x_\tau(f)
       \le
       \frac{t_f}{2(1-q)}.
                                                               \tag{MIA25}
\]
The two action remainders are \(O(\delta)\) uniformly
over records. More sharply, STA21 bounds their
difference by \(C\delta\sqrt{t_f}\). Integrating against
the actual \(\nu\) proves MIA24. No uniform bound on the
global value of either log-MGF is needed.

If the complete retained marginal
\(\nu^A=\nu^{T+r}\) is kept, there is no \(O(\delta)\)
zero-source action replacement cost:
\[
 \left|\log\mu^V e^{X_R(f)}
       -\log\nu^A e^{x_\tau(f)}\right|
       \le C\delta\sqrt{t_f}+\frac{t_f}{2(1-q)}.
                                                               \tag{MIA26}
\]
STA24 also compares the full configuration laws obtained
by tilting the same \(\mu^V\) with \(X_R(f)\) and
\(x_\tau(f)\): TV is \(O(\sqrt{t_f})\), and symmetric
relative entropy is \(O(t_f)\), for \(t_f\le1\).
Replacing the latter's base by MIA12 costs an additional
\(O(\delta)\) in TV. This last assertion uses the
record-only extension of MIA14; it does not use a triangle
inequality for symmetric relative entropy.

The conditional physical noise also satisfies, for each
fixed p,
\[
 \sup_\tau K^{\tau,V}\|X_R-x_\tau\|_{\mathcal E}^p
                       \le C_pD_X^{p/2}.                    \tag{MIA27}
\]
Under \(Q_\tau\) it has the original physical covariance
majorant. Cauchy--Schwarz with the uniformly bounded L2
conditional likelihood, and the Gaussian norm moment
bound at order 2p, prove MIA27. Combining the induced
coupling with the retained-law TV part of MIA14 gives
\[
 d_{\rm BL}\!\left(\mathcal L_{\mu^V}(X_R),
                  \mathcal L_{\bar\nu}(x_\tau)\right)
             \le C\big(\sqrt{D_X}+\delta\big) .              \tag{MIA28}
\]
Here the bounded-Lipschitz metric is for the Hilbert norm.
The estimate does not itself imply tightness of either
varying changed law. Nor does TV alone give uniform
unbounded mixed-moment comparison in this extensive
class; that would require an additional global moment
envelope. Conditional centered moments MIA27 and the
normalized real-source comparison MIA24 are the claims.

## 8. The remaining spatial-action obstruction is explicit

This is an actual class of increasingly many mesoscopic
interactions, not merely a fixed finite-dimensional
macroscopic perturbation. Nevertheless it remains a
class specified in advance by block sums. The exact
reference \(F_\tau\), its self-consistent point, and
the retained marginal can depend on the entire retained
configuration. Neither their bounded conditional noise
nor MIA14 supplies an autonomous local action after a
spatial rescaling.

The nearest-neighbor energy is not determined by the
block sums. For example, in a block large enough to
contain two interior minus spins, put all other spins
plus. Adjacent minus spins and separated minus spins
have the same block sum but different nearest-neighbor
energy: the number of disagreeing incident edges is
10 versus 12. Thus a potential solely of these Z
coordinates cannot represent that microscopic energy.
If all microscopic spins are instead included as
coordinates, the simple trace budget is of volume
order and is not small.

The construction also leaves the change of critical
parameter and the selection of a critical state
untouched. \(\mu^V\) is the stated finite-region tilt
of the original infinite critical state. It need not
be critical, translation invariant, or in a common
macroscopic moment class. This precise choice is why
the normalizers and record priors above are unambiguous.

The next useful question is whether the generated
critical action admits a decomposition into such
controlled block modes and a separately paid residual,
with its thermal component actually calibrated.
MIA14 gives the comparison once that decomposition
is supplied. It does not supply the decomposition,
a strict physical O1 margin, a same-model scale-Cauchy
estimate, fixed pure-power normalization, non-Gaussianity,
or full conformal covariance.

## Sources and lineage

The complete root guide and ENTRY were read for this batch.
The all-record/all-field kernel premise is [RT]/[HF], with
its exploratory dependencies retained. Physical block
variance growth is [PC], and the Hilbert point-evaluation
trace and quadratic exponential are [NMT]. The new
self-consistent centering and full likelihood construction
are derived by the companion [STA]. This note contributes
the increasing-dimensional block/network application,
its variance-calibrated curvature budget, the real-scale
schedule, weighted curvature version, and joint physical
source/field consequences.

Primary scope was checked directly in [Ding--Song--Sun],
Corollary 1.3, and [Duminil-Copin--Panis], Theorem 1.3,
equation (1.6) and footnote 1. They do not provide the
entire hidden-mass premise or assert the new action theorem.

[STA]: self-consistent-terminal-actions.md
[RT]: robust-terminal-kernels.md
[RT18--RT23]: robust-terminal-kernels.md
[HF]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-hidden-flow.md
[PC]: block-projection-closure.md
[PC7]: block-projection-closure.md
[PC5--PC9]: block-projection-closure.md
[NMT]: nonlinear-macroscopic-tilts.md
[NMT1]: nonlinear-macroscopic-tilts.md
[NMT5]: nonlinear-macroscopic-tilts.md
[Ding--Song--Sun]: https://arxiv.org/html/2107.09243v3
[Duminil-Copin--Panis]: https://arxiv.org/html/2404.05700v2
