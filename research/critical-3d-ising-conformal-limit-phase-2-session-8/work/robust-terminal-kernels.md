# Robust fixed-terminal kernels for complete multispin perturbations

Date: 2026-10-28 (America/Los_Angeles). Fourth session-8 exploration batch, starting
from main 25ae21286e9a5065ea943f6226ae63ccbe300daf. The complete
unit ENTRY and current status were read. This is a forward author
derivation, not an independent review.

## 1. Result and adopted input

The fixed-period hidden mass theorem extends to a **finite nonlinear
neighborhood of complete signed multispin interactions**. Overlapping
block heat-bath coupling pays this neighborhood without requiring the
original one-site influence matrix to contract.

For every fixed terminal period \(L\) and input exponent \(\kappa>0\),
the note gives an explicit positive threshold
\(\varepsilon_*(L,\kappa)\). Within that threshold the conditional
kernels have all-record uniqueness, exponential pin influence, and
uniform local-function mixing at every real linear source background.
An extensive complete interaction path can consequently be integrated
through the neighborhood, giving a small quasilocal mean change and a
source-square remainder.

Both the connected support-cardinality norm of [CT] and a complete
exponential-diameter norm are treated. The diameter version admits an
exact lift from an already generated strong coarse action. In
particular, the full first-parity hardening action in [RA] enters a
genuine second-step neighborhood at every fixed further period, for
sufficiently large hardening parameter.

The imported base estimate is [HF13][HF], in precisely its stated
exploratory scope. Its derivation adopts the local current-surgery
assertion and periodic sharpness discussed in that note. This note
does not independently establish those inputs. Ding--Song--Sun and
monotone coupling, as already used in [RS, §3][RS], give the
single-pin version needed here.

More explicitly, on
\(\Omega_L=\mathbb Z^3\setminus L\mathbb Z^3\), let \(G_L\) be a
symmetric majorant, \(G_L(x,x)=1\), such that every finite hidden
subgraph, every further pin, all nearest-neighbor bond reductions
from \(\beta_c\), and every real field obey the pin-coupling bound

\[
 \Pr(\sigma_i\ne\sigma_i')\le G_L(i,y)
 \tag{RT1}
\]

when one additional hidden pin \(y\) is flipped in the original pair
law. The coupling is simultaneous in all \(i\), by monotonicity.
Adopt finite \(\chi=\chi_L,\xi=\xi_L\ge1\) with

\[
 \sup_i\sum_jG_L(i,j)\le\chi,\qquad
 \sup_i\sum_{j:|i-j|_1\ge r}G_L(i,j)
       \le\chi e^{-r/\xi}\quad(r\ge1).
 \tag{RT2}
\]

All subsequent statements are conditional on RT1--RT2. Their
constants are period dependent.

## 2. Complete norms and explicit neighborhood

Let \(P\) be a fixed retained set containing \(L\mathbb Z^3\), and
let \(V\) be any finite subset of \(\mathbb Z^3\setminus P\).
Additional fixed hidden spins are allowed. At a record \(\eta\),
the base law is the original nearest-neighbor pair model with
couplings \(0\le J_{xy}\le\beta_c\), arbitrary real fields, and the
record-induced fields. In particular its unpinned graph is a
subgraph of \(\Omega_L\).

Add the complete interaction \(\Phi=(\Phi_S)\). Local functions can
have either sign and arbitrary multispin dependence. Retained spins
and exterior spins in a support are fixed at their declared values.
All labelled terms are kept; constants can be separated. Either of
the following input norms is allowed:

\[
\begin{aligned}
 \|\Phi\|_{\kappa,\mathrm{card}}
 &=\sup_x\sum_{S\ni x}e^{\kappa|S|}\|\Phi_S\|_\infty,
 && S\text{ connected in the original lattice},\\
 \|\Phi\|_{\kappa,\mathrm{diam}}
 &=\sup_x\sum_{S\ni x}e^{\kappa\operatorname{diam}_\infty S}
                                  \|\Phi_S\|_\infty,
 && S\text{ any nonempty finite labelled support}.
\end{aligned}
 \tag{RT3}
\]

Disconnected supports are allowed in the second norm. A radius
localization represented on large balls is not asserted to have the
first norm.

Set \(\varepsilon\) equal to the chosen norm. Choose an integer

\[
 \ell\ge\max\{2,\lceil48\chi\rceil\}.
 \tag{RT4}
\]

For the cardinality and diameter cases, respectively, put

\[
\begin{aligned}
 \alpha&=\min\{\kappa/4,(2\xi)^{-1},(6\ell)^{-1}\},
 &K_\kappa&=\sup_{n\ge1}n e^{-3\kappa n/4},\\
 \alpha&=\min\{\kappa/12,(2\xi)^{-1},(6\ell)^{-1}\},
 &K_\kappa&=\sup_{r\ge0}(r+1)^3e^{-3\kappa r/4}.
\end{aligned}
 \tag{RT5}
\]

The suprema can be over integers. Both are explicit finite positive
constants. If \(d(S)=\operatorname{diam}_1S\), then in either case

\[
 \sup_x\sum_{S\ni x}|S|e^{\alpha d(S)}\|\Phi_S\|_\infty
       \le K_\kappa\varepsilon.
 \tag{RT6}
\]

For the diameter norm this uses
\(|S|\le(r+1)^3\) and \(d(S)\le3r\). For the cardinality norm it uses
\(d(S)\le|S|-1\).

One explicit threshold is

\[
 \boxed{\qquad
 \varepsilon_*(L,\kappa)
 =\frac1{8(6\ell^5+K_\kappa\ell^3)}.
 \qquad}
 \tag{RT7}
\]

The constants \(\ell,\alpha,K_\kappa\) refer to the selected norm.
The estimate is conservative. No optimal threshold is claimed.

## 3. Overlapping block coupling

Let \(Q_z=z+\{0,\ldots,\ell-1\}^3\), and update
\(B_z=Q_z\cap V\) by its exact conditional Gibbs law, for every
\(z\), at rate \(\ell^{-3}\). Empty updates are omitted. Each
unfixed site is updated at total rate one. Boundaries and further
pins cause no change to this normalization.

### 3.1 Two finite block estimates

First, if two laws on the same finite space differ by a log weight
\(U\), interpolation gives

\[
 \|\nu^U-\nu\|_{\mathrm{TV}}
 \le\frac14\operatorname{osc}U.
 \tag{RT8}
\]

Indeed the total-variation derivative of a tilt by \(tU\) is
\(\frac12E_t|U-E_tU|\le\operatorname{osc}U/4\).
For all perturbation terms meeting \(B_z\),

\[
 \operatorname{osc}U_{B_z}
 \le2\sum_{S:S\cap B_z\ne\varnothing}\|\Phi_S\|_\infty
 \le2\varepsilon\ell^3.
 \tag{RT9}
\]

Thus each perturbed block law is within
\(\varepsilon\ell^3/2\) of its base block law, uniformly in every
outside spin and real field. This finite-block estimate is the only
likelihood cost in the proof; no ambient-volume likelihood is used.

Now compare two outside configurations differing at one hidden
site \(y\notin Q_z\). If \(y\) is nearest-neighbor adjacent to
\(Q_z\), couple the two base block laws by RT1 and glue maximal
couplings for their two perturbations. For each \(i\in B_z\),

\[
 \Pr(\sigma_i\ne\sigma_i')
 \le G_L(i,y)+\varepsilon\ell^3.
 \tag{RT10}
\]

If \(y\) is not adjacent to \(Q_z\), the base block laws coincide.
Only perturbation terms containing \(y\) can change. Define

\[
 A_{Q_z}(y)=
 \sum_{\substack{S\ni y\\S\cap Q_z\ne\varnothing}}
                    \|\Phi_S\|_\infty.
 \tag{RT11}
\]

Their log-weight difference has oscillation at most
\(4A_{Q_z}(y)\). A maximal coupling and RT8 give disagreement
probability at most \(A_{Q_z}(y)\) at every \(i\in B_z\).
These estimates include long supports and do not truncate them.

Let

\[
 n(i,y)=\#\{z:i\in Q_z,\ y\notin Q_z,\
                         \operatorname{dist}_1(y,Q_z)=1\}.
\]

The following matrix, with zero diagonal, therefore dominates the
site discrepancy created by the normalized block updates:

\[
 \boxed{
 C_{iy}=
 \ell^{-3}n(i,y)G_L(i,y)+\varepsilon n(i,y)
 +\ell^{-3}
   \sum_{\substack{z:i\in Q_z\\y\notin Q_z}}A_{Q_z}(y),
 \quad i\ne y.
 }
 \tag{RT12}
\]

The final term is included also on adjacent blocks, harmlessly
overestimating RT10. For multiple outside discrepancies, telescope
single flips and glue the associated couplings. The resulting
per-site bound is the sum of RT12 times those discrepancy
indicators. This construction requires no FKG for the perturbed
law.

### 3.2 Both weighted row and column bounds

Write \(\|C\|_\alpha^{\mathrm{rc}}\) for the maximum of its weighted
row and column sums, with weight \(e^{\alpha|i-y|_1}\).
From RT2 and \(\alpha\le(2\xi)^{-1}\),

\[
 \sup_i\sum_y e^{\alpha|i-y|_1}G_L(i,y)\le2\chi.
 \tag{RT13}
\]

For example, summation by parts bounds the factor multiplying
\(\chi\) by
\((1-e^{-1/\xi})/(1-e^{\alpha-1/\xi})\le2\).

For fixed \(y\), exactly \(6\ell^2\) translated full cubes are
adjacent to \(y\) without containing it. Hence the weighted column
sum of the first term in RT12 is at most \(12\chi/\ell\).
Its row sum has the same bound: the map
\(Q\mapsto i+y-Q\) is a bijection proving \(n(i,y)=n(y,i)\), and
\(G_L\) is symmetric. This geometric argument is essential;
a column estimate alone is not silently used as a row estimate.

For the second term, each adjacent cube has \(\ell^3\) sites and
every such site is within distance \(3\ell\) of \(y\). Its weighted
column sum is at most
\(6e^{3\alpha\ell}\varepsilon\ell^5\).
Symmetry of \(n\) again proves the same row bound.

For the last term, if \(S\cap Q_z\ne\varnothing\), \(y\in S\), and
\(i\in Q_z\), then

\[
 |i-y|_1\le3\ell+d(S).
\]

There are at most \(|S|\ell^3\) cubes meeting a given \(S\).
Thus the weighted column sum is at most
\(e^{3\alpha\ell}\ell^3K_\kappa\varepsilon\).
For its row sum, first fix one of the \(\ell^3\) cubes containing
\(i\), charge every interaction meeting that cube to a site of the
cube, and apply RT6. This gives the identical bound. These two
estimates explicitly pay all long-support multiplicities.

Consequently

\[
 \boxed{
 q_\alpha:=\|C\|_\alpha^{\mathrm{rc}}
 \le\frac{12\chi}{\ell}
  +e^{3\alpha\ell}\varepsilon
                      (6\ell^5+K_\kappa\ell^3)
 \le\frac12
 }
 \tag{RT14}
\]

under RT4--RT7. We used \(e^{3\alpha\ell}\le e^{1/2}<2\).

### 3.3 Consequences of the block contraction

For a single initial discrepancy at \(y\), weighted Hamming
distance with any weights satisfying
\(w_i/w_y\le e^{\alpha|i-y|_1}\) has drift at most

\[
 -(1-q_\alpha)w_y.
 \tag{RT15}
\]

Updates containing \(y\) erase the discrepancy because their
outside configurations agree. The other updates create at most the
column sum in RT14. Telescoping configurations gives the
corresponding path-coupling contraction.

For the subsequent source estimates it is useful to keep the
stronger sitewise comparison. Couple two block chains and take a
stationary coupling. If \(p_i\) is its disagreement probability
and \(b_i\) bounds the direct normalized block discrepancy between
the two specifications, stationarity gives

\[
 p\le Cp+b,\qquad
 p\le Db,\qquad
 D=(I-C)^{-1}.
 \tag{RT16}
\]

The matrix need not be symmetric. The triangle inequality for
distance makes the weighted row and column norms submultiplicative,
so

\[
 \|D\|_\alpha^{\mathrm{rc}}
 \le\frac1{1-q_\alpha}\le2.
 \tag{RT17}
\]

This proof works on every finite \(V\), with any further pins and
arbitrary real fields. All matrices may be bounded by their
versions on the full hidden graph.

## 4. Pin response, unique hidden kernels, and source Hessians

For a single changed exterior or retained spin \(y\), a direct
block comparison can be made without the base approximation.
Its log-weight difference gives total variation at most

\[
 \beta_c\,\#\{v\in Q_z:v\sim y\}+A_{Q_z}(y).
\]

This follows from RT8: a flipped nearest-neighbor boundary spin
changes its bond term by \(2J_{vy}\sigma_v\), of range \(4J_{vy}\).
Define a common forcing matrix

\[
 B_{iy}=
 \ell^{-3}\sum_{z:i\in Q_z}
 \left[
   \beta_c\,\#\{v\in Q_z:v\sim y\}+A_{Q_z}(y)
 \right].
 \tag{RT18}
\]

Indices \(i\) are hidden; \(y\) can be any original site.
Terms on pinned sites are overcounted, which only enlarges the
majorant. The cube counting used above gives

\[
 \boxed{
 \|B\|_\alpha^{\mathrm{rc}}
 \le b_*:=
 e^{3\alpha\ell}\ell^3
                      (6\beta_c e^\alpha+K_\kappa\varepsilon).
 }
 \tag{RT19}
\]

For the nearest-neighbor term, fix \(v\sim y\), use the
\(\ell^3\) cubes containing \(v\), and sum their \(\ell^3\)
sites; the normalized count is \(\ell^3\). The row bound follows
by reversing the \(i,v\) count and summing the six choices of \(y\).
The long-support term is bounded exactly as in §3.2.

A changed single pin therefore has a coupling with

\[
 p_i\le P_{iy},\qquad P=DB,\qquad
 \|P\|_\alpha^{\mathrm{rc}}\le
 \frac{b_*}{1-q_\alpha}.
 \tag{RT20}
\]

Set

\[
 H=1+\frac{b_*}{1-q_\alpha}.
 \tag{RT21}
\]

For hidden-hidden indices use the nonnegative majorant \(I+P\);
both its weighted row and column sums are at most \(H\).
Further pins do not worsen these common bounds.

Telescoping arbitrary boundary discrepancies outside distance
\(r\) now costs at most \(H e^{-\alpha r}\) for one observed
spin. Thus all finite-volume local expectations are Cauchy,
uniformly in the record and boundary prescription. Every retained
record has a unique infinite hidden Gibbs kernel. The construction
is exponentially quasilocal in the retained record. It identifies
the conditional law of every compatible full Gibbs state almost
surely; it does not select a unique unconditioned Gibbs state.

For bounded local functions \(U,V_0\), supported on hidden sets
\(A,B_0\), pin telescoping as in [CT] yields

\[
 |\operatorname{Cov}_K(U,V_0)|
 \le4\|U\|_\infty\|V_0\|_\infty
                  \sum_{i\in A,j\in B_0}(I+P)_{ij}
 \le4H\|U\|_\infty\|V_0\|_\infty
            \min(|A|,|B_0|)e^{-\alpha\operatorname{dist}_1(A,B_0)}.
 \tag{RT22}
\]

Overlap is covered by the diagonal of \(I+P\). No monotonicity is
used at this stage. Keeping the Bernoulli prefactor for two spins
gives
\(|\operatorname{Cov}_K(\sigma_i,\sigma_j)|\le(I+P)_{ij}\).
Therefore every real-source Hessian has operator norm at most \(H\),
and

\[
 \log K\exp\{s[\sigma(h)-K\sigma(h)]\}
 \le\frac{Hs^2}{2}\|h\|_2^2.
 \tag{RT23}
\]

All these statements hold for arbitrary signed real source
backgrounds: they only change the one-site fields of the base block
laws, for which RT1--RT2 are uniform.

## 5. Complete extensive scores along a nonlinear path

Let \(\Phi_t\), \(0\le t\le1\), be an absolutely continuous path in
one fixed labelled interaction representation, with
\(\sup_t\|\Phi_t\|_\kappa\le\varepsilon_*\). Let

\[
 F_t=\sum_S f_{t,S},\qquad f_{t,S}=\partial_t\Phi_{t,S},\qquad
 M_t=\|f_t\|_\kappa,\qquad
 E=\int_0^1M_t\,dt<\infty.
 \tag{RT24}
\]

One may add a small change of nearest-neighbor inverse temperature
to \(\Phi_t\); its norm is at most \(6e^{2\kappa}|\delta\beta|\)
in the cardinality convention, or \(6e^\kappa|\delta\beta|\) in
the diameter convention. The arbitrary common real background is
held fixed.

Write \(S(s)=\sum_{z\in\mathbb Z^3}e^{-s|z|_1}\). The
three-function cumulant identity, RT22, and a support anchor give

\[
 \sup_i\sum_j
 |\kappa_K(F_t,\sigma_i,\sigma_j)|
 \le C_3 M_t,\qquad
 C_3=64H S(\alpha/4)^2.
 \tag{RT25}
\]

To record the complete support payment: for \(u=u(S)\in S\) and
\(D_3=\max\{|u-i|_1,|u-j|_1,|i-j|_1\}\), isolating each of the
three entries in turn gives the bound

\[
 |\kappa_K(f_{t,S},\sigma_i,\sigma_j)|
 \le64H\|f_{t,S}\|_\infty
              e^{\alpha d(S)}e^{-\alpha D_3/2}.
\]

A separation at least \(D_3/2-d(S)\) exists in one of those
identities. Also
\(D_3\ge(|i-u|_1+|i-j|_1)/2\).
The sums over anchors and \(j\) then factor.
The input norm pays \(e^{\alpha d(S)}\) in either convention.
Terms with no hidden dependence contribute zero. Symmetry of the
actual cumulant gives the column bound as well.

In particular,

\[
 |\kappa_K(F_t,\sigma(h),\sigma(k))|
 \le C_3M_t\|h\|_2\|k\|_2.
 \tag{RT26}
\]

This bound holds throughout the finite nonlinear multispin path
and every real source background, not merely at its original pair
endpoint.


## 6. A small quasilocal mean change and finite source comparison

Let \(m_{t,i}(\eta)=K_{t,\eta}\sigma_i\) and
\(d_i=m_{1,i}-m_{0,i}\). The covariance estimate RT22, summed
over support anchors, gives

\[
 \left|\operatorname{Cov}_{K_{t,\eta}}(F_t,\sigma_i)\right|
 \le A_*M_t,\qquad A_*=4H S(\alpha).
 \tag{RT27}
\]

Consequently \(\|d_i\|_\infty\le A_*E\).

Here is an explicit small spatial modulus, including the record
dependence of the complete score. Define

\[
 K_\kappa^+=
 \begin{cases}
 \sup_{n\ge1}(n+1)e^{-3\kappa n/4},
                     &\text{cardinality norm},\\
 \sup_{r\ge0}((r+1)^3+1)e^{-3\kappa r/4},
                     &\text{diameter norm},
 \end{cases}
\]
\[
 Q_*=36\beta_c e^\alpha+2K_\kappa^+\varepsilon,\qquad
 B_*=8H+64H K_\kappa^+ Q_* S(\alpha/4).
 \tag{RT28}
\]

Then

\[
 \boxed{
 \|d_i\|_\infty\le A_*E,\qquad
 \operatorname{osc}_y d_i
 \le B_*E e^{-\alpha|i-y|_1/4}
 \quad(y\in P).
 }
 \tag{RT29}
\]

The arbitrary common real background must be independent of the
record for this record modulus; the usual nearest-neighbor
record-induced fields are included. At zero external field, if
both endpoint interactions are spin-flip even, then
\(d_i(-\eta)=-d_i(\eta)\). Bounds RT29 do not otherwise require
parity.

**Proof of the spatial modulus.** Write
\(a_{t,i}=\operatorname{Cov}_{K_{t,\eta}}(F_t,\sigma_i)\).
Flipping \(y\) changes the score explicitly only on supports
containing \(y\). RT22 bounds this part by
\(8HM_t e^{-\alpha|i-y|_1}\).

For the change of kernel, interpolate its two conditional log
weights with the score held fixed. The interpolation still lies
in the same norm ball, since its restricted interactions are convex
combinations of the two record evaluations. The base fields remain
real. The interpolation score \(Q_y=\sum_Tq_T\) consists of
the at most six changed boundary bonds and the interaction
differences on \(T\ni y\). Thus

\[
 \sum_{T\ni y}(|T|+1)e^{\alpha d(T)}
                      \|q_T\|_\infty\le Q_*.
\]

For support anchors \(u\in S,y\in T\), the same three-function
identity as in RT25 gives

\[
 |\kappa(f_{t,S},\sigma_i,q_T)|
 \le64H\|f_{t,S}\|_\infty\|q_T\|_\infty
 (|S|+1)(|T|+1)
 e^{\alpha[d(S)+d(T)]}
 e^{-\alpha D(u,i,y)/2},
\]

where \(D(u,i,y)\) is the three-point diameter. Isolating each
entry pays at most the displayed support factors, and one
separation is at least \(D/2-d(S)-d(T)\).
The input norm absorbs the \(S\)-factor with cost
\(K_\kappa^+M_t\); the \(T\)-sum is at most \(Q_*\).
Since \(D\ge(|i-u|_1+|i-y|_1)/2\), the anchor sum gives
\(S(\alpha/4)e^{-\alpha|i-y|_1/4}\).
Integrate the record interpolation, add the explicit score change,
then integrate \(t\). This proves RT29. The argument uses
cumulants only in the massive conditional law, not in the full
critical state.

For the full linear source, with its retained part kept exactly,
write

\[
 \Gamma_{t,h}(\eta)=h_P\cdot\eta+
                        \log K_{t,\eta}e^{h_V\cdot\sigma_V}.
\]

Exact differentiation, followed by Taylor's formula along the real
source path \(sh\), gives

\[
 \left|
 \partial_t\Gamma_{t,h}
 -\sum_{i\in V}h_i\operatorname{Cov}_{K_{t,\eta}}
                                      (F_t,\sigma_i)
 \right|
 \le \frac{C_3}{2}M_t\|h_V\|_2^2.
\]

Integrating in \(t\) proves the finite nonlinear extension of
RS1/CT25:

\[
 \boxed{
 \Gamma_{1,h}-\Gamma_{0,h}
 =\sum_{i\in V}h_i d_i(\eta)+R_h(\eta),\qquad
 \|R_h\|_\infty\le\frac{C_3}{2}E\|h_V\|_2^2.
 }
 \tag{RT30}
\]

No smallness of the source is required. Smallness of the complete
interaction along the finite path is what has now been paid.
The conditional derivative sums are absolutely convergent locally
by RT22--RT29. Finite-volume exhaustion therefore proves the same
statements for the unique infinite hidden kernels, first for
finitely supported sources and then for \(h\in\ell^1\).

For physical sources \(h_x=b_a f(ax)\), the paid nonlinear
remainder is

\[
 O_{L,\kappa,f}(E b_a^2a^{-3}).
 \tag{RT31}
\]

At \(b_a\le Ca^{9/4}\) this is \(O_{L,\kappa,f}(E a^{3/2})\).
At the candidate \(b_a=c a^{3-\Delta}\) it is
\(O_{L,\kappa,f}(E a^{3-2\Delta})\). These are fixed-period
estimates. The linear odd observable \(d\) remains substantive.
When the common retained law is the original critical one, RT29
has exactly the small quasilocal form used in [NF] to control that
observable by convex domination and the original source envelope.
No association of the perturbed conditional kernel is needed.

For actual endpoint laws \(\mu_t=\nu_tK_t\), the retained-law
difference remains visible. For example,

\[
\begin{aligned}
 \log\mu_1e^{X_h}-\log\mu_0e^{X_h}
 =&\ \bigl[\log\nu_1e^{\Gamma_{1,h}}
           -\log\nu_0e^{\Gamma_{1,h}}\bigr]\\
 &+\bigl[\log\nu_0e^{\Gamma_{1,h}}
           -\log\nu_0e^{\Gamma_{0,h}}\bigr].
\end{aligned}
 \tag{RT32}
\]

RT30 controls the changing-kernel sector. It does not estimate the
first bracket. The untuned positive-tail example in [ST] is
consistent with all the present conditional estimates.

## 7. Exact lifts from generated strong coarse actions

The diameter norm supplies a concrete finite-step extension to an
already generated coarse action, without assuming that strong
action is a weak perturbation of a product law.

First let \(A\) be an invertible integer \(3\)-by-\(3\) matrix.
Write \(R=A\mathbb Z^3\), \(s_A=\|A\|_{\infty\to\infty}\), and
choose an integer \(k\) with \(k\mathbb Z^3\subseteq R\).
One may use \(k=|\det A|\). Let the base coarse law be the exact
marginal of the original pair model on \(R\), expressed in
coordinates \(z\mapsto Az\). Its strong coarse action is kept in
full.

If \(\Psi\) is a complete coarse interaction in diameter norm,
lift it to the original spins by

\[
 \widetilde\Psi_{AS}(\sigma)=
              \Psi_S((\sigma_{Az})_{z\in S}).
\]

The map is injective on sites, and
\(\operatorname{diam}_\infty(AS)
 \le s_A\operatorname{diam}_\infty S\). Hence

\[
 \boxed{
 \|\widetilde\Psi\|_{\lambda/s_A,\mathrm{diam}}
 \le\|\Psi\|_{\lambda,\mathrm{diam}}.
 }
 \tag{RT33}
\]

The lifted supports can be disconnected, which is precisely why
the diameter form of the theorem is useful.

Retaining \(M\mathbb Z^3\) in the coarse coordinates means
retaining

\[
 P_M=AM\mathbb Z^3\supseteq kM\mathbb Z^3
\]

in the original lattice. The cumulative original hidden graph is
a subgraph of \(\Omega_{kM}\). Therefore RT4--RT30 apply at
terminal period \(L=kM\), exponent \(\lambda/s_A\), whenever
the coarse perturbation is below that explicit threshold.

This is an exact marginal identity. In finite volume, adding
\(\Psi\) to the base coarse action is the same as adding
\(\widetilde\Psi\) to the original pair action and then
integrating the original spins outside \(R\). Conditioning next
on \(P_M\) is therefore the marginal, on \(R\setminus P_M\),
of the unique perturbed original terminal kernel. A coarse real
source lifts to a real source supported on \(R\), with the same
squared coefficient norm. Thus the source comparison and pin
moduli are inherited by this genuine next coarse step.

This lift represents the **coarse marginal** exactly. It need
not be the microscopic physical Hamiltonian from which that
coarse marginal was first obtained. No replacement of the strong
coarse action by a pair or weak action is made. Infinite-volume
conditional versions follow from the uniform terminal uniqueness
already proved.

## 8. The actual first-parity hardening action enters a second step

The concurrent [complete retained-action note][RA], RA1 and
§6, supplies the complete perturbation

\[
 \Psi_g=V_g^{\mathrm{ret}}-V_I^{\mathrm{ret}}
 =
 \left(\beta_g-\beta_I-\frac{3\beta_I}{8g}\right)T_R
 +\frac{\beta_I^2}{16g}Q_R+\mathcal E_g,
 \qquad
 \|\mathcal E_g\|_{\kappa/14,\mathrm{card}}
       \le C_\kappa g^{-2}.
 \tag{RT34}
\]

Its supports are complete connected hulls in the original lattice,
even when the local function depends only on retained sites in
the hull. With the adopted critical-shift input
\(|\beta_g-\beta_I|=O(g^{-1})\), that note gives
\(\|\Psi_g\|_{\kappa/14,\mathrm{card}}\le C_{\mathrm{RA}}/g\).
These are adopted companion derivations; no second derivation of
the first-parity action expansion is claimed here.

For the retained even checkerboard parity, use

\[
 A=
 \begin{pmatrix}
 1&1&0\\
 1&0&1\\
 0&1&1
 \end{pmatrix}.
\]

Its columns generate that parity,
\(\|A\|_{\infty\to\infty}=2\),
\(\|A^{-1}\|_{\infty\to\infty}=3/2\), and
\(2\mathbb Z^3\subseteq A\mathbb Z^3\).
For an original connected hull \(C\), use the coarse support
\(A^{-1}(C\cap R)\), omitting constant empty terms. Its diameter
is at most \(3|C|/2\). Thus there is no per-site amplification in

\[
 \|\Psi_g^{\mathrm{coarse}}\|_{\kappa/21,\mathrm{diam}}
 \le\|\Psi_g\|_{\kappa/14,\mathrm{card}}
 \le C_{\mathrm{RA}}/g.
 \tag{RT35}
\]

Lifting back through RT33 uses exponent \(\kappa/42\).
For any fixed integer \(M\ge2\), the second-step retained set is
\(AM\mathbb Z^3\), containing \(2M\mathbb Z^3\).
Consequently the concrete sufficient condition is

\[
 \boxed{
 \frac{C_{\mathrm{RA}}}{g}
 \le \varepsilon_*^{\mathrm{diam}}(2M,\kappa/42).
 }
 \tag{RT36}
\]

The straight coarse path
\(V_I^{\mathrm{ret}}+t\Psi_g\) is then inside the proved
terminal neighborhood after its exact lift. It ends at the
actual complete hardening retained action, including the
\(O(g^{-2})\) remainder.

Let \(K_{g,M}^{R|P_M}\) and \(K_{I,M}^{R|P_M}\) be the actual
second-step coarse conditional kernels. Their finite difference
therefore satisfies

\[
\begin{aligned}
 \Gamma_{g,M,h}-\Gamma_{I,M,h}
   &=\sum_{z\notin M\mathbb Z^3}h_zd_{g,M,z}
                                 +R_{g,M,h},\\
 \|d_{g,M,z}\|_\infty
   &\le C_{M,\kappa}g^{-1},\\
 \operatorname{osc}_{w}d_{g,M,z}
   &\le C_{M,\kappa}g^{-1}e^{-c_{M,\kappa}|z-w|_1},
             \qquad w\in M\mathbb Z^3,\\
 \|R_{g,M,h}\|_\infty
   &\le C_{M,\kappa}g^{-1}\|h\|_2^2 .
\end{aligned}
 \tag{RT37}
\]

At zero field \(d_{g,M,z}\) is odd. The coarse spatial exponent
follows from the original one and the invertibility of \(A\);
for example
\(|A(z-w)|_1\ge(2/3)|z-w|_1\), so RT29 permits
\(c_{M,\kappa}=\alpha/6\). All constants are explicit functions
of the terminal HF constants, the declared input exponent, and
the companion norm bound.

This is a genuine second-step extension of the first-parity
conditional theorem. Its base strong action is exactly
\(V_I^{\mathrm{ret}}\), and its endpoint is exactly
\(V_g^{\mathrm{ret}}\). Both true \(P_M\)-marginals are still
present. Their comparison is the retained term in RT32.

## 9. Boundary of the result and continuation

The \(\varepsilon\ell^5\) stability cost has a precise origin:
a finite block perturbation costs \(O(\varepsilon\ell^3)\) in
total variation, its worst Hamming cost is
\(O(\varepsilon\ell^6)\), only \(O(\ell^2)\) boundary blocks
can transmit a base nearest-neighbor discrepancy, and the update
rate is \(\ell^{-3}\). Long connected or diameter-weighted
supports add \(O(K_\kappa\varepsilon\ell^3)\), already included.

The result concerns a fixed terminal geometry. HF13 does not
provide period-uniform \(\chi_L,\xi_L\); in fact its own
susceptibility obstruction rules out a uniform hidden mass over
all periods. Neither RT7 nor the hardening entry condition RT36
is period uniform. One can handle every prescribed finite
sequence by its terminal lift. An infinite critical RG
neighborhood, a contraction of the strong retained action, and a
full-law Cauchy theorem are not obtained.

Small untuned perturbations can still move the unconditioned
model away from criticality, as [ST] shows. The useful new
conclusion is narrower: complete multispin paths in the declared
neighborhood have paid conditional kernels and source transport
at a second or any fixed terminal step. The true coarse
thermal/observable matching remains an independent problem.

## Sources and provenance

- [HF]: session 2, HF13--HF16, source at the stated main snapshot,
  blob 3e7948838f2947970c6559d6a148845fc96e2a71.
  Its periodic hidden-mass argument and explicit published
  dependencies are adopted in their original exploratory scope.
- [RS], §§3--6: conversion of original-pair pin influence to
  local-function mixing and extensive-score cumulants. The
  finite nonlinear mixing premise missing there is paid here by
  RT12--RT23.
- [CT], CT4--CT25: complete connected-support convention,
  source-square integration, and the first-parity neighborhood.
  The original hidden parity is not assumed at the terminal step.
- [RA], RA1, RA16 and §6: the complete retained hardening
  interaction and its norm bridge. This concurrent note supplies
  RT34--RT35; its first-parity cumulant expansion is not repeated.
- [NF]: actual-law averaging of a small odd quasilocal observable,
  used only under the original retained law.
- [DSS]: Ding, Song and Sun, Theorem 1.1. Its arbitrary-field
  pair-model comparison enters RT1 through HF/RS. It is not
  applied to the perturbed multispin law.
- [ST]: actual free-state phase obstruction to untuned tail-only
  critical stability.

[HF]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-hidden-flow.md
[RS]: rescaled-source-flow.md
[CT]: compensated-thermal-score.md
[RA]: complete-retained-action.md
[NF]: nonlinear-fiber-comparison.md
[ST]: surface-source-transport.md
[DSS]: https://arxiv.org/html/2107.09243v3


