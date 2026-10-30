# Simultaneous coupling and complete action stability around signed pairs

Date: 2026-10-29, America/Los_Angeles. Nineteenth exploration batch.
Starting main: be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1.
Status: forward author derivation with the inherited RT/HF
terminal-kernel premise; not independently reviewed. No
literature-priority claim.

## 1. Result

[QSL] proves an entrywise covariance majorant for an actual signed
quadratic Ising action. Its sequential local-TV comparison does
not, by itself, give a coupling that realizes all individual-site
disagreement bounds at once. This note constructs such a coupling.
For each pair of real fields h,h', one coupling of the exact
signed-pair kernels satisfies

\[
 \boxed{\quad
 \Pr(\sigma_i\ne\sigma'_i)
       \le\tfrac12[Q|h-h'|]_i\quad\text{for every }i,
 \qquad Q=(I-G|A|)^{-1}G .
 \quad}
 \tag{CSA1}
\]

The construction couples the auxiliary diffusions synchronously,
then uses a monotone coupling only in the original ferromagnetic
kernel. It does not assert that the signed target is ferromagnetic.

CSA1 pays an overlapping-block Hamming contraction for the signed
pair model. A second coupling lemma, which preserves a common
part of a coupling after exact reweighting, admits an additional
**complete signed multispin interaction**. With
\(s=\|Q|W|\|_\kappa^{\rm rc}\), choose a block side
\(\ell\ge16s/\kappa\). One sufficient neighborhood is

\[
 \boxed{\quad
 \sup_x\sum_{S\ni x}|S|e^{\lambda\operatorname{diam}_1S}
                     \|\Phi_S\|_\infty
       \le \frac1{32\ell^3(1+s)} .
 \quad}
 \tag{CSA2}
\]

Here W is the complete physical pair matrix, including the
original and added boundary interactions. The diagonal used in
the Gaussian lift is not part of W. The resulting complete
kernel has simultaneous pin couplings, exponential local mixing,
unique hidden disintegration at every record, and quasilocal
retained conditional log odds. All estimates hold at every real
linear source and after further pins.

The block heat-bath gap also preserves the good conditional
covariance scale: it is at most a constant times the pair bound,
without an extra factor \(\ell^3\). For geometrically local
signed block networks at \(r=R^\theta\), every \(0<\theta<1\)
therefore admits a growing period, a paid complete multispin
addition, and an actual retained-record halo of radius
\(O(H_Lr\log R)=o(R)\). The total extra action can have diverging
oscillation. The theorem is a local-norm neighborhood, not a
small global likelihood approximation.

## 2. Data, actual actions, and restrictions

Fix \(P=L\mathbb Z^3\) and
\(\Omega=\mathbb Z^3\setminus P\). On every finite free hidden
set \(V\subset\Omega\), retain the original graph boundary and
all fixed spins. The base is the original ferromagnetic
nearest-neighbor Ising law, with all real fields allowed. Adopt
the symmetric nonnegative all-field covariance majorant G, with
a fixed positive spatial exponent \(\kappa>0\), from
[RT1--RT2][RT] and [QSL2--QSL3][QSL]:

\[
 |\operatorname{Cov}_{K_h}(\sigma_i,\sigma_j)|\le G_{ij},
 \qquad
 g_\kappa=\|G\|_\kappa^{\rm rc}<\infty .
 \tag{CSA3}
\]

The norm is the maximum of row and column sums weighted by
\(e^{\kappa|i-j|_1}\). It is submultiplicative for compatible
rectangular matrices. A restriction to fewer free spins uses
the restriction of the same G. The original finite-volume
monotone heat-bath construction is also available, since the
base pair couplings remain nonnegative. The exploratory
current-surgery and periodic-sharpness dependencies in RT/HF
are inherited without a new proof.

Let J be a record-independent symmetric added pair matrix.
Choose a diagonal D so that its hidden completion
\(A=J_{\Omega\Omega}+D\) is positive semidefinite on every
finite restriction. For a finite action the completion may be
zero outside its active coordinates. Assume

\[
 \begin{split}
 a_\kappa&=\||A|\|_\kappa^{\rm rc},\qquad
 q=g_\kappa a_\kappa<1,\\
 Q&=(I-G|A|)^{-1}G,\qquad
 H_{\rm pair}=\frac{g_\kappa}{1-q},\\
 W_{ij}
   &=\beta_c\mathbf1_{\{\{i,j\}\text{ is a present original edge}\}}
                               +J_{ij}\quad(i\ne j),\qquad W_{ii}=0,\\
 B&=|W|,\qquad b_\kappa=\|B\|_\kappa^{\rm rc}<\infty,\\
 \Pi&=QB_{\Omega,\mathbb Z^3},\qquad
 s=\|\Pi\|_\kappa^{\rm rc}\le H_{\rm pair}b_\kappa .
 \end{split}
 \tag{CSA4}
\]

All inverses in these nonnegative majorants denote their
convergent Neumann series. A diagonal completion makes only
the constant change
\(\sigma^{\mathsf T}J\sigma/2=
\sigma^{\mathsf T}A\sigma/2-\operatorname{Tr}D/2\).
All retained-only and cross-pair terms remain in the actual
action. There is no volume or trace condition.

On a smaller set V, or on one update block, use the principal
completion \(A_V\). The corresponding nonnegative resolvent
with \(G_V\) is entrywise at most Q, by its series. In
particular all block and further-pin estimates below have a
common majorant. No translation invariance of G, A or W is
required.

The complete extra interaction is a fixed labelled family
\(\Phi=(\Phi_S)\) of bounded functions on finite original-site
supports S. Supports may be disconnected, functions may have
either sign, and their dependence on retained and exterior
spins is evaluated exactly. For \(\lambda>0\), define

\[
 \begin{split}
 \varepsilon
    &=\|\Phi\|_{\lambda,\sharp}
      :=\sup_x\sum_{S\ni x}|S|
             e^{\lambda\operatorname{diam}_1S}\|\Phi_S\|_\infty,\\
 \varepsilon_0
    &=\sup_x\sum_{S\ni x}\|\Phi_S\|_\infty\le\varepsilon .
 \end{split}
 \tag{CSA5}
\]

All labelled terms are counted. Constants and arbitrary common
one-site fields can be separated exactly before applying this
norm. A finite original-configuration action defines the actual
tilt of the original state. For an infinite summable
specification, the results first concern its finite-volume
conditional laws and then its unique hidden kernels; no
unconditional changed state is selected.

## 3. A simultaneous field coupling in the original pair kernel

For two finite real fields h,h', put
\(h^-=h\wedge h'\), \(h^+=h\vee h'\).
Run four original ferromagnetic heat-bath chains, at fields
\(h^-,h,h',h^+\), with the same update sites and uniforms.
The single-site conditional probabilities increase in both
the field and the neighboring spins. Starting from a common
configuration preserves the two sandwich inequalities. A
stationary limit of this finite joint chain has the desired
four Gibbs marginals and preserves those inequalities.

In that one joint law,
\[
 \mathbf1_{\{\sigma_i^h\ne\sigma_i^{h'}\}}
    \le\mathbf1_{\{\sigma_i^-\ne\sigma_i^+\}} .
 \]
The ordered extreme pair has disagreement probability equal
to half its mean difference. Integrating the covariance along
\(h^-+t(h^+-h^-)\), and using CSA3, proves

\[
 \Pr(\sigma_i^h\ne\sigma_i^{h'})
   \le\tfrac12\{M_i(h^+)-M_i(h^-)\}
   \le\tfrac12[G|h-h'|]_i\quad\text{for all }i .
 \tag{CSA6}
\]

This is a simultaneous coordinate bound, not a reconstruction
of a joint coupling from separate one-site marginal bounds.
The finite common-update construction can be chosen measurably
in the fields, for example through its Cesaro stationary limit.
This will allow the two fields to be random auxiliary fields.

## 4. Synchronous auxiliary diffusions give the signed-pair coupling

For a finite V, write
\(F(h)=\log K\exp(h\cdot\sigma)\), \(M=\nabla F\). As in
[QSL5][QSL], the exact signed-pair kernel has the mixture

\[
 K_h^J=\int K_{h+y}\,\pi_h(dy),\qquad
 \pi_h(dy)=
       \frac{e^{F(h+y)}\gamma_A(dy)}
            {\int e^{F(h+z)}\gamma_A(dz)} .
 \tag{CSA7}
\]

The Gaussian normalization and the microscopic diagonal constant
remain in the complete retained action. Assume first \(A>0\).
Couple the two posterior diffusions at h,h' with the same
Brownian motion:

\[
 \begin{split}
 dY_t&=(-Y_t+A M(h+Y_t))\,dt+\sqrt{2A}\,dB_t,\\
 dY'_t&=(-Y'_t+A M(h'+Y'_t))\,dt+\sqrt{2A}\,dB_t .
 \end{split}
 \tag{CSA8}
\]

Each marginal is reversible for the corresponding posterior.
The all-field bound implies the componentwise Lipschitz estimate
\[
 |M(u)-M(v)|\le G|u-v|.
\]
Let \(N=|A|G\) and \(d_h=|h-h'|\). Cancellation of the common
Brownian increment and variation of constants give

\[
 |Y_t-Y'_t|
   \le e^{-t}|Y_0-Y'_0|
     +\int_0^t e^{-(t-u)}
          N\{d_h+|Y_u-Y'_u|\}\,du .
 \tag{CSA9}
\]

A stationary coupling for this joint diffusion exists. To see
this without requiring nondegeneracy of its joint noise, start
the two marginals in their posterior laws. Their joint
time-averaged laws are tight because both marginals are fixed.
The drift is globally Lipschitz, so the joint diffusion is
Feller; a subsequential time-average limit is stationary. Its
first moments are finite, since both posterior marginals have
Gaussian tails. The uniform convexity established in QSL6 is
also available.

In such a stationary coupling put \(v=E|Y-Y'|\). Taking
expectations in CSA9 and using stationarity gives
\(v\le N(d_h+v)\). Since \(\|N\|_0^{\rm rc}\le q<1\),

\[
 E|Y-Y'|\le(I-|A|G)^{-1}|A|G\,|h-h'| .
 \tag{CSA10}
\]

Conditional on this auxiliary pair, apply CSA6 to the original
ferromagnetic kernels at \(h+Y\) and \(h'+Y'\). The resulting
spin marginals are precisely the two signed-pair laws in CSA7,
and the one resulting coupling satisfies

\[
 \begin{split}
 \Pr(\sigma_i\ne\sigma'_i)
 &\le\tfrac12\bigl[G\{d_h+E|Y-Y'|\}\bigr]_i\\
 &\le\tfrac12[G(I-|A|G)^{-1}d_h]_i
   =\tfrac12[Qd_h]_i .
 \end{split}
 \tag{CSA11}
\]

This proves CSA1. It establishes one simultaneous-site coupling
for each pair of backgrounds. It does not claim a monotone
grand coupling of all the signed-pair targets.

For singular A, use \(A+\delta I\) and add the same \(\delta I\)
to D. The physical spin laws stay exactly unchanged. For small
\(\delta>0\) the budget remains below one; CSA11 holds with
the corresponding Q. The finite spin-coupling simplex is
compact, so a subsequential coupling limit as
\(\delta\downarrow0\) gives CSA11 with the original Q.
Finite-volume exhaustion gives the corresponding infinite
hidden coupling when its right side is finite, using QSL's
already established hidden uniqueness.

In particular, changing a physical pin y changes the hidden
field by exactly \(2W_{\cdot y}\). Thus the exact signed-pair
laws admit the simultaneous bound

\[
 \Pr(\sigma_i\ne\sigma_i')\le \Pi_{iy}.
 \tag{CSA12}
\]

This is the additional structure needed beyond QSL's
sequential local-TV proof. The same statement holds inside
every update block, with its true restricted matrix dominated
by the common \(\Pi\). Further pins only reduce that restricted
majorant.

## 5. A coupling lemma for exact bounded reweighting

Let \(\gamma\) couple finite laws \(\mu,\nu\), with
\(p_i=\gamma(X_i\ne Y_i)\). Suppose the two added log weights
U(X),V(Y) satisfy \(|U|,|V|\le M\). Set
\(f(X)=e^{U(X)}/\mu e^U\), \(g(Y)=e^{V(Y)}/\nu e^V\).
The measure \(\min(f(X),g(Y))\gamma(dX,dY)\) has submarginals
of the two desired tilted laws. Couple their remaining
submarginals arbitrarily. This gives an exact coupling
\(\widehat\gamma\) with

\[
 \boxed{\quad
 \widehat\gamma(X_i\ne Y_i)
       \le e^{2M}\{p_i+E_\gamma|U(X)-V(Y)|\}
                      \quad\text{for every }i .
 \quad}
 \tag{CSA13}
\]

Indeed the shared part contributes at most \(e^{2M}p_i\).
Its missing mass is
\(\frac12E_\gamma|f-g|\). If \(a=e^U\), \(b=e^V\), then
\[
 \tfrac12E|a/Ea-b/Eb|
   \le E|a-b|/Ea
   \le e^{2M}E|U-V|.
\]
Every coordinate uses the same common-part construction.
No optimality claim is made for this bound.

This estimate matters for spatially summable pair interactions.
Gluing two unrelated block-TV errors would add a fixed error
for every exterior spin that weakly affects the block. For
long-range pairs there can be infinitely many such spins.
CSA13 instead charges the perturbation to the actual base
disagreements and to the explicit change of its complete
log weight.

## 6. A paid block update for the complete interaction

Choose the integer block side and the comparison exponent by

\[
 \ell\ge\max\{2,\lceil16s/\kappa\rceil\},\qquad
 \alpha=\min\{\kappa/2,\lambda,(6\ell)^{-1}\},\qquad
 \varepsilon\ell^3(1+s)\le1/32 .
 \tag{CSA14}
\]

Use every translated full cube
\(Q_z=z+\{0,\ldots,\ell-1\}^3\), updating
\(B_z=Q_z\cap V\) by its exact complete conditional law at
rate \(\ell^{-3}\). Empty updates are omitted. Each free site
belongs to exactly \(\ell^3\) full cubes, hence is updated at
total rate one, even at the actual graph boundary and after
arbitrary further pins.

For a fixed exterior record \(\eta\), the complete extra
block log weight is
\[
 U_z^\eta(\sigma_{B_z})
     =\sum_{S:S\cap B_z\ne\varnothing}
                    \Phi_S(\sigma_{B_z}\eta_{B_z^c}) .
\]
Constants on the block may be kept; terms disjoint from it
cancel from this conditional law. Every series is absolutely
convergent, with
\[
 |U_z^\eta|\le\varepsilon_0|B_z|
                  \le M:=\varepsilon_0\ell^3 .
\]

Suppose two exterior configurations differ only at a free
hidden site \(y\notin Q_z\). Couple the two pair block laws
by CSA12, so their coordinate discrepancies satisfy
\(p_v\le\Pi_{vy}\). Define the complete explicit boundary
amplitude

\[
 A_z(y)=\sum_{\substack{S\ni y\\S\cap Q_z\ne\varnothing}}
                                      \|\Phi_S\|_\infty .
 \tag{CSA15}
\]

Telescope the internal spin differences and then the exterior
flip. For that same base coupling,
\[
 E|U_z^\eta(X)-U_z^{\eta'}(Y)|
    \le2\varepsilon_0\sum_{v\in B_z}p_v+2A_z(y).
\]
CSA13 therefore produces a simultaneous coupling of the two
complete block laws satisfying

\[
 \Pr(\widehat X_i\ne\widehat Y_i)
  \le e^{2M}\left\{
       \Pi_{iy}+2\varepsilon_0\sum_{v\in B_z}\Pi_{vy}
                          +2A_z(y)\right\},\quad i\in B_z.
 \tag{CSA16}
\]

Every term containing y is charged, even if it has large arity
or a disconnected support. A change of the record is not
treated as an affine field change after the multispin action
has been added. Its non-affine part is exactly CSA15.

For multiple exterior disagreements, telescope their single
flips and glue the resulting block couplings. A union bound
on each coordinate gives the sum of CSA16 over the changed
sites, simultaneously in all block coordinates.

## 7. Both weighted matrix bounds and Hamming contraction

Let
\[
 n_\ell(i,y)=\#\{z:i\in Q_z,\ y\notin Q_z\}.
\]
The number of cubes containing both i and y is
\(\prod_{a=1}^3(\ell-|i_a-y_a|)_+\). Consequently

\[
 n_\ell(i,y)
   \le\ell^2|i-y|_1,\qquad n_\ell(i,y)\le\ell^3 .
 \tag{CSA17}
\]

Set
\[
 C^0_{iy}=\ell^{-3}n_\ell(i,y)\Pi_{iy}
                  \quad(i,y\in V).
\]
For either its weighted row sum or its weighted column sum,
\[
 \|C^0\|_\alpha^{\rm rc}
     \le\frac{2s}{e\kappa\ell}\le\frac18 .
\]
Here \(d e^{-(\kappa-\alpha)d}\le2/(e\kappa)\).
Both bounds use the actual row-and-column norm of \(\Pi\);
no symmetry of that matrix is assumed. This crossing count
handles exponentially summable pair tails, not only a finite
pair range.

Two further matrices record the perturbation cost:

\[
 \begin{split}
 (T_\ell)_{iv}
    &=\ell^{-3}\#\{z:i,v\in Q_z\},\\
 \mathcal A_{iy}
    &=\ell^{-3}\sum_{z:i\in Q_z}A_z(y),\\
 \|T_\ell\|_\alpha^{\rm rc}
    &\le e^{3\alpha\ell}\ell^3,\qquad
 \|\mathcal A\|_\alpha^{\rm rc}
    \le e^{3\alpha\ell}\ell^3\varepsilon .
 \end{split}
 \tag{CSA18}
\]

T is restricted to free hidden indices when used in products.
For its bound, each of the \(\ell^3\) cubes containing i has
\(\ell^3\) sites within distance \(3\ell\), and T is symmetric.

For the row bound on \(\mathcal A\), fix a cube containing i
and charge each support meeting it to one of its sites.
For \(y\in S\) and \(i\in Q_z\) with \(S\cap Q_z\ne\varnothing\),
\(|i-y|_1\le3\ell+\operatorname{diam}_1S\). The sum over y
costs \(|S|\), exactly the factor in CSA5. For the column
bound, a given S meets at most \(|S|\ell^3\) cubes, each of
which has \(\ell^3\) sites. The rate \(\ell^{-3}\) cancels
one cube-volume factor. This proves both bounds and pays all
support multiplicities.

Define C on free hidden sites by zero diagonal and, for \(i\ne y\),

\[
 C_{iy}
   =e^{2M}\ell^{-3}
       \sum_{\substack{z:i\in Q_z\\y\notin Q_z}}
       \left\{\Pi_{iy}
          +2\varepsilon_0\sum_{v\in B_z}\Pi_{vy}
          +2A_z(y)\right\}.
 \tag{CSA19}
\]

It dominates the disagreement created by the normalized complete
block updates. Dropping the exterior restrictions only in the
two perturbation terms gives
\[
 C\le e^{2M}(C^0+2\varepsilon_0T_\ell\Pi
                              +2\mathcal A)
\]
entrywise. Therefore

\[
 \begin{split}
 c_\alpha:=\|C\|_\alpha^{\rm rc}
   &\le e^{2M}
       \left\{\frac18+
            2e^{3\alpha\ell}\varepsilon\ell^3(s+1)\right\}\\
   &\le e^{1/16}\left(\frac18+\frac{e^{1/2}}{16}\right)
       <\frac12,\qquad
 \gamma:=1-c_\alpha>\frac12 .
 \end{split}
 \tag{CSA20}
\]

This is an explicit complete multispin stability neighborhood
around the signed pair action, uniform in V, all fields, all
records, and all further pins.

For a single initial discrepancy at y, updates whose cube
contains y erase it, because their exterior configurations
then agree. Their total rate is one. Other updates create
weighted discrepancies bounded by the y-column of C. For
positive weights satisfying \(w_i/w_y\le e^{\alpha|i-y|_1}\),
the weighted Hamming drift is at most \(-\gamma w_y\).
Telescoping configurations proves contraction at rate
\(\gamma\). This is the elementary path-coupling argument
of [BD, section 2][BD], with the actual block coupling and
rates supplied above.

The finite complete block heat-bath chain is irreducible and
reversible. Its spectral gap is at least \(\gamma\). One
direct proof uses Hamming contraction to contract the
Lipschitz seminorm of its semigroup. A nonconstant eigenfunction
with generator eigenvalue \(-\lambda\) has seminorm multiplied
by \(e^{-\lambda t}\), forcing \(\lambda\ge\gamma\).
The corresponding Poincare inequality is

\[
 \operatorname{Var}_{K^{J,\Phi}}f
   \le\gamma^{-1}\sum_z\ell^{-3}
                K^{J,\Phi}\operatorname{Var}_{B_z}(f).
 \tag{CSA21}
\]

This gap refers to the stated overlapping-block dynamics.
It is not relabelled as a size-independent microscopic
single-site heat-bath gap for the original critical model.

## 8. Pin response and complete action comparison

For a changed retained or exterior pin y, the same direct
block comparison is valid even when y lies inside the full
cube but is fixed rather than free. Averaging CSA16 over
all cubes containing i yields the forcing matrix

\[
 \begin{split}
 \mathcal B
    &=e^{2M}\{\Pi+2\varepsilon_0T_\ell\Pi+2\mathcal A\},\\
 \|\mathcal B\|_\alpha^{\rm rc}
    &\le e^{2M}
       \{s+2e^{3\alpha\ell}\varepsilon\ell^3(s+1)\}
      \le2(s+1).
 \end{split}
 \tag{CSA22}
\]

Its columns can be all original sites. In particular, both
the pair cross fields and the complete multispin boundary
variation are paid. The original graph's absent edges stay
absent.

Couple the two complete block chains with their prescribed
pin difference and take a stationary joint law. If p is
the vector of disagreement probabilities, stationarity gives
\(p\le Cp+\mathcal B e_y\). Thus

\[
 \begin{split}
 \mathcal D&=(I-C)^{-1},\qquad
 \|\mathcal D\|_\alpha^{\rm rc}\le\gamma^{-1}\le2,\\
 \mathcal P&=\mathcal D\mathcal B,\qquad
 \|\mathcal P\|_\alpha^{\rm rc}\le4(s+1),\\
 \Pr(\sigma_i\ne\sigma'_i)&\le\mathcal P_{iy}.
 \end{split}
 \tag{CSA23}
\]

This is again a simultaneous-site coupling. More general
discrepancy sets D give \(p_i\le\sum_{y\in D}\mathcal P_{iy}\).
In particular, if their distance from a local set S is at
least t,

\[
 \begin{split}
 d_{\rm TV}(K^{\eta,J,\Phi}|_S,
                     K^{\eta',J,\Phi}|_S)
     &\le4|S|(s+1)e^{-\alpha t},\\
 |m_i(\eta)-m_i(\eta')|
     &\le8(s+1)e^{-\alpha t}
             \quad(d(i,D)\ge t).
 \end{split}
 \tag{CSA24}
\]

Limits over finite discrepancy sets are justified by the
summable rows. Exhausting finite hidden graphs makes all
local marginals Cauchy uniformly in their exterior boundary
and retained record. Compactness and the summable interaction
specification give a unique hidden Gibbs kernel for every
record. Each compatible full Gibbs state disintegrates through
this kernel; its retained law is still undetermined.

The same all-further-pins comparison gives
\[
 |\operatorname{Cov}(F_S,G_T)|
   \le4\|F_S\|_\infty\|G_T\|_\infty
               \sum_{i\in S,j\in T}(I+\mathcal P)_{ij},
\]
with the identity term covering overlap. Both weighted norms
give exponential local mixing. This uses coupling, not
association of the complete changed law.

There is also an explicit comparison of complete actions.
Let \(\Phi,\Psi\) both belong to the same norm ball, with
J and the real background held fixed. In a single block
their conditional log-weight difference has oscillation at
most
\(2\sum_{S:S\cap B_z\ne\varnothing}
                    \|\Phi_S-\Psi_S\|_\infty\).
The elementary tilt-TV estimate
\(\|\rho^U-\rho\|_{\rm TV}\le\operatorname{osc}(U)/4\)
follows by differentiating a finite tilt. A maximal block
coupling therefore has direct forcing

\[
 \begin{split}
 \mathfrak b_i(\Phi,\Psi)
   &=\tfrac12\ell^{-3}\sum_{z:i\in Q_z}
       \sum_{S:S\cap Q_z\ne\varnothing}
                    \|\Phi_S-\Psi_S\|_\infty,\\
 p&\le\mathcal D\,\mathfrak b(\Phi,\Psi),\\
 \sup_i|K^{J,\Phi}\sigma_i-K^{J,\Psi}\sigma_i|
   &\le\gamma^{-1}\ell^3
       \sup_x\sum_{S\ni x}\|\Phi_S-\Psi_S\|_\infty .
 \end{split}
 \tag{CSA25}
\]

Use the C and \(\mathcal D\) of \(\Phi\) for the change of
exterior configuration, then compare \(\Phi\) with \(\Psi\)
at the same exterior. No common entrywise maximizer over
every interaction in the norm ball is assumed. Every score
term is present in the forcing, including those evaluated
on retained and exterior spins.
This is a local conditional-action comparison; it contains
no bound on the difference between the two retained priors.

## 9. The good all-field covariance scale survives

The elementary density comparison inside each update block
gives, for a linear observable \(a\cdot\sigma\),

\[
 \begin{split}
 \operatorname{Var}_{B_z}^{J,\Phi}(a\cdot\sigma)
   &\le e^{2M}
          \operatorname{Var}_{B_z}^{J}(a\cdot\sigma)\\
   &\le e^{2M}H_{\rm pair}
                           \sum_{i\in B_z}a_i^2.
 \end{split}
 \tag{CSA26}
\]

For the first inequality, choose the pair-law mean in the
variational characterization of the changed variance and
bound its exact density ratio by \(e^{2M}\). The second
inequality is QSL's covariance bound on the block, at the
actual pair boundary and real field.

Insert CSA26 in CSA21. The normalized cube coverage is
exactly one at every free site, so

\[
 \boxed{\quad
 \operatorname{Cov}_{K_h^{\eta,J,\Phi}}(\sigma_V)
       \preceq H_{\rm full} I,\qquad
 H_{\rm full}=\gamma^{-1}e^{2M}H_{\rm pair}
                    \le3H_{\rm pair}.
 \quad}
 \tag{CSA27}
\]

This holds uniformly after every real source and further
pin. In particular
\[
 \log K_h^{\eta,J,\Phi}
       e^{t(a\cdot\sigma-K_h^{\eta,J,\Phi}(a\cdot\sigma))}
       \le\tfrac12H_{\rm full}t^2\|a\|_2^2 .
\]
There is no extra \(\ell^3\) covariance loss: that volume
occurred in the local perturbation budget, and cancels from
the Poincare sum by the actual update normalization.

This all-field covariance premise can be used in subsequent
AGA/MPA-type exact action constructions, when their own
conditions hold. The present proof supplies a block
Poincare inequality and covariance bounds; it does not
assert a global entropy tensorization or a microscopic
modified log-Sobolev constant without another argument.

## 10. Retained log odds include the full multispin variation

There is an explicit retained-specification consequence.
For a retained y, evaluate the full finite-volume log
weight at \(y=+1\) and \(y=-1\), denoting these weights by
\(H^+(\sigma)\), \(H^-(\sigma)\). Put
\[
 H_t=\tfrac12(1+t)H^++\tfrac12(1-t)H^-,
 \qquad -1\le t\le1.
\]
Its hidden pair matrix is unchanged; its one-site fields
remain real; and its restricted multispin terms are convex
combinations of the two record evaluations. Their labelled
norm is at most \(\varepsilon\), so all preceding bounds
hold uniformly along this interpolation.

The local score for changing y is

\[
 \begin{split}
 \mathcal Q_y(\sigma,\eta)
  &=\tfrac12(H^+-H^-)\\
  &=\ell_y+\sum_{z\in P\setminus\{y\}}W_{yz}\eta_z
       +\sum_{i\in\Omega}W_{iy}\sigma_i\\
  &\hspace{1em}
       +\tfrac12\sum_{S\ni y}
             \{\Phi_S(\sigma,\eta^{y,+})
                          -\Phi_S(\sigma,\eta^{y,-})\},\\
 h_y^{\rm ret}(\eta_{\ne y})
  &=\tfrac12\log(Z^+/Z^-)
    =\tfrac12\int_{-1}^1 K_t\mathcal Q_y\,dt .
 \end{split}
 \tag{CSA28}
\]

This half log odds determines the retained conditional
probability by \((1+e^{-2h_y^{\rm ret}})^{-1}\). All
retained-only terms are included in the score. In infinite
volume the integral is the definition: its score series
is absolutely summable and the hidden kernels are unique.
No infinite partition function is used.

Define
\[
 E^\Phi_{xy}=\sum_{S\ni x,y}\|\Phi_S\|_\infty,\qquad
 F=B+E^\Phi .
\]
Its weighted row and column norms obey
\(\|F\|_\alpha^{\rm rc}\le b_\kappa+\varepsilon\).
Flipping another retained spin z changes the score in
CSA28 explicitly by at most \(2F_{yz}\). The coordinate
oscillation of that score at a hidden i is at most
\(2F_{yi}\). Couple the two interpolated hidden kernels
using CSA23. If \(\delta_z h_y^{\rm ret}\) denotes half
the supremum of the log-odds-field difference, then

\[
 \begin{split}
 \delta_z h_y^{\rm ret}
   &\le F_{yz}+\sum_{i\in\Omega}F_{yi}\mathcal P_{iz},\\
 \mathcal C^{\rm ret}
   &=F_{PP}+F_{P\Omega}\mathcal P_{\Omega P},\\
 \|\mathcal C^{\rm ret}\|_\alpha^{\rm rc}
   &\le (b_\kappa+\varepsilon)\{1+4(s+1)\}.
 \end{split}
 \tag{CSA29}
\]

Thus the retained conditional log odds are exponentially
quasilocal, with the direct complete action and its
hidden-mediated response both present. No row norm below
one is asserted. Hidden block contraction does not imply
retained Dobrushin contraction or uniqueness of the full
critical Gibbs state.

## 11. Relation to other complete interaction norms

CSA5 directly pays support size and diameter. It also yields
neighborhoods in the two norms used by RT. For connected
supports and the cardinality norm with exponent \(\zeta>0\),
take \(\lambda=\zeta/2\); then
\[
 \|\Phi\|_{\lambda,\sharp}
  \le K_{\zeta,\mathrm{card}}\|\Phi\|_{\zeta,\mathrm{card}},
 \qquad K_{\zeta,\mathrm{card}}
       =\sup_{n\ge1}n e^{-\zeta n/2}<\infty .
\]
For the diameter-in-\(\ell^\infty\) norm with arbitrary
finite supports, take \(\lambda=\zeta/6\). Since
\(|S|\le(r+1)^3\) and
\(\operatorname{diam}_1S\le3r\) for
\(r=\operatorname{diam}_\infty S\),

\[
 \begin{split}
 \|\Phi\|_{\zeta/6,\sharp}
   &\le K_{\zeta,\mathrm{diam}}
                             \|\Phi\|_{\zeta,\mathrm{diam}},\\
 K_{\zeta,\mathrm{diam}}
   &=\sup_{r\ge0}(r+1)^3e^{-\zeta r/2}<\infty .
 \end{split}
 \tag{CSA30}
\]

Divide CSA2's threshold by the corresponding K to obtain
an explicit threshold in those conventions. An infinite
collection of long or high-arity supports is allowed only
when this complete sum is paid. A finite maximum degree
of the pair network does not pay the added multispin norm.

## 12. Growing mesoscopic networks and a nonempty extensive neighborhood

Use the signed geometric block networks of [QSL23--QSL26][QSL]:
disjoint r-cubes, their original variance
\(W_r\asymp r^3\chi(r)\), the adopted
\(\chi(r)\ge cr^{4/3}\), and a symmetric block matrix
with absolute row bound k and interaction distance at
most \(c_0r\). Its exact microscopic lift has
\[
 \|J_R\|_{1/r}^{\rm rc}\le Ck r^{-4/3},
 \qquad
 \||A_R|\|_{1/r}^{\rm rc}\le Ck r^{-4/3}.
\]
This retains all block-retained cross terms and the original
physical normalization.

Fix \(r(R)=\lfloor R^\theta\rfloor\), \(0<\theta<1\).
Choose, for definiteness,
\[
 \eta=\min\{\theta/3,(1-\theta)/8\}>0 .
\]
At periods \(L_j=2^j\), let
\(\|G_{L_j}\|_{\alpha_{L_j}}^{\rm rc}\le H_{L_j}\),
with \(H_{L_j}\ge1\) and \(\alpha_{L_j}>0\). An increasing
finite envelope and the full-real-scale schedule are

\[
 \begin{split}
 E_j&\ge1+2^j+
       \max_{i\le j}\{H_{L_i},\alpha_{L_i}^{-1}\},\\
 j(R)&=\max\{j:E_j\le R^\eta\},\qquad
 L(R)=2^{j(R)},\qquad \kappa_R=\lambda_R=r(R)^{-1}.
 \end{split}
 \tag{CSA31}
\]

For all sufficiently large real R this is defined,
\(L(R)\to\infty\), \(L(R)/r(R)\to0\), and
\(\kappa_R\le\alpha_{L(R)}\). The inverse base decay
exponent is paid, as in QSL. The exponent is chosen
slower here because the complete action argument uses
blocks of length \(O(H_Lr)\), not just r.

With \(s_R=\|\Pi_R\|_{\kappa_R}^{\rm rc}\), choose
\(\ell_R=\max\{2,\lceil16s_R/\kappa_R\rceil\}\) and
\(\alpha_R\) by CSA14. Then

\[
 \begin{split}
 q_R&\le Ck H_{L(R)}r(R)^{-4/3}
             \le CkR^{\eta-4\theta/3}\longrightarrow0,\\
 H_{\rm pair,R}+s_R&\le C H_{L(R)}\le C R^\eta,\\
 \ell_R&\le C H_{L(R)}r(R)\le C R^{\theta+\eta}=o(R),\\
 \alpha_R^{-1}
   &=\max\{2r(R),6\ell_R\}
                  \le C H_{L(R)}r(R),\\
 \|\Phi_R\|_{\lambda_R,\sharp}
   &\le\frac1{32\ell_R^3(1+s_R)}
       \quad\text{is the complete-action condition}.
 \end{split}
 \tag{CSA32}
\]

For a small enough fixed c, the simple sufficient condition
\[
 \|\Phi_R\|_{1/r(R),\sharp}
             \le cR^{-3\theta-4\eta}
\]
implies the last line of CSA32. No factor equal to the
number of blocks appears.

This neighborhood is nonempty even for extensive additional
actions. For example, take disjoint fixed-size four-spin
supports throughout an R-scale box and coefficients of
order \(R^{-3\theta-4\eta}\). Their CSA5 norm has that
order, while the oscillation of their sum has order
\(R^{3-3\theta-4\eta}\), which diverges for the stated
choice of \(\eta\). Their full action and retained
normalizer must therefore be kept.

The result does not show that a particular generated
critical higher-spin action belongs to this neighborhood.
That membership requires its own complete labelled norm
estimate. The polynomial budget above is a sufficient
admissible schedule, not a critical exponent or a bound
on \(H_L\) at a prescribed polynomial period.

## 13. Actual finite-halo reconstruction for the complete changed law

For finite total actions
\[
 U_R=a_R\cdot Z+
        \tfrac12 Z^{\mathsf T}\mathsf B_R Z+\sum_S\Phi_{R,S},
\]
with arbitrary real linear coefficients \(a_R\), let
\(\mu^{U_R}=e^{U_R}\mu/\mu e^{U_R}\).
Its exact retained action and conditional law are
\[
 \mathcal A_R(\tau)=\log K^\tau e^{U_R},\qquad
 \mu^{U_R}(d\sigma)=
        \nu^{\mathcal A_R}(d\tau)K^{\tau,U_R}(d\sigma).
\]
The entire quadratic and multispin action is present.

Let \(m_i(\tau)=K^{\tau,U_R}\sigma_i\). At a hidden i
replace the retained record outside the radius
\[
 h_R=\left\lceil(3+\eta)\alpha_R^{-1}\log R\right\rceil
\]
by one fixed reference record, and use the resulting
exact conditional mean as \(m_i^{\rm halo}(\tau)\).
At retained sites keep \(m_i^{\rm halo}=\tau_i\).
CSA24 and CSA32 give

\[
 \sup_{\tau,i}|m_i(\tau)-m_i^{\rm halo}(\tau)|
        \le C R^{-3},\qquad
 h_R\le C R^{\theta+\eta}\log R=o(R).
 \tag{CSA33}
\]

Each predictor is a bounded function of a finite actual
retained halo. It may depend on the specified whole action
and graph. No fast method for evaluating it is asserted.

Use the physical Hilbert coordinate and original reference
variance from [MPA13--MPA17][MPA]:
\[
 X_R=c_R\sum_x\sigma_x\delta_{x/R},\qquad
 c_R^{-2}\ge cR^{13/3},\qquad
 \sum_x\|\delta_{x/R}\|_{\mathcal E}\le CR^3 .
\]
CSA27 gives an all-field conditional covariance constant
\(H_{\rm full,R}\le C H_{L(R)}\), so the usual centered
Hilbert-field estimate and CSA33 imply

\[
 \begin{split}
 X_R^{\rm halo}(\tau)
      &=c_R\sum_xm_x^{\rm halo}(\tau)\delta_{x/R},\\
 \sup_\tau\|K^{\tau,U_R}X_R-X_R^{\rm halo}(\tau)\|_{\mathcal E}
      &\le C R^{-13/6},\\
 \|X_R-X_R^{\rm halo}(\tau)\|_{L^p(\mu^{U_R};\mathcal E)}
      &\le C_p\left(R^{-2/3+\eta/2}+R^{-13/6}\right)
                       \quad(1\le p<\infty).
 \end{split}
 \tag{CSA34}
\]

The deterministic term uses \(c_RR^3R^{-3}\le CR^{-13/6}\).
The stochastic term follows from the conditional covariance
trace \(O(H_{\rm full,R}R^{-4/3})\), not from a global
moment assumption on the changed prior.

For a bounded physical real-source ball, put
\(S=X_R(f)\), \(B_{\rm halo}=X_R^{\rm halo}(\tau)(f)\).
The same all-field premise as MPA15--MPA16 gives a conditional
variance parameter \(v_f\le C_fR^{-4/3+\eta}\).
The deterministic halo source error is
\(\epsilon_f\le C_fR^{-13/6}\). Keeping both exact
normalizers as in QSL29 gives

\[
 \begin{split}
 -\epsilon_f
  &\le\log\mu^{U_R}e^S
        -\log\nu^{\mathcal A_R}e^{B_{\rm halo}}
                     \le v_f/2+\epsilon_f,\\
 d_{\rm TV}\left(
     \frac{e^S\mu^{U_R}}{\mu^{U_R}e^S},
     \frac{e^{B_{\rm halo}}\mu^{U_R}}
          {\mu^{U_R}e^{B_{\rm halo}}}\right)
  &\le\min\{1,\sqrt{v_f/2}+(e^{2\epsilon_f}-1)/2\}.
 \end{split}
 \tag{CSA35}
\]

The exact zero-source retained prior is common to these
two experiments. These estimates do not compare distinct
unconditional critical theories, prove tightness of an
arbitrary changed-law family, or calibrate its thermal
coordinate.

## 14. Scope and next question

The new ingredient beyond QSL is an actual simultaneous
disagreement coupling. The original monotone field coupling
and synchronous auxiliary diffusion make it available for
signed microscopic pair actions. The common-part
reweighting lemma then pays a complete non-affine multispin
boundary variation, including exponentially summable pair
tails for which a separate additive block-TV error would
not sum.

The completed class has four distinct properties: a paid
complete local interaction norm; a block Hamming contraction;
an all-field covariance bound of the original conditional
order; and a quasilocal retained specification with its
whole action preserved. It remains necessary to distinguish:

* The original fixed-terminal G and its exponential constants
  inherit RT/HF's stated exploratory premises.
* The signed pair budget is a weighted absolute budget.
  MPA's arbitrary bounded-operator block class need not
  satisfy it.
* The extra complete interaction must satisfy CSA2 or one
  of its explicit norm conversions. A general generated
  multispin critical action is not automatically admitted.
* Pair coefficients are record-independent. Extra record
  dependence must be represented by complete local
  functions and included in the interaction norm and pin
  score.
* The spatial length increases from the pure-pair scale r
  to a controlled scale \(O(H_Lr)\) in the block argument.
  The growing period was slowed explicitly to keep this
  length below the macroscopic scale.
* The block gap and hidden uniqueness do not determine the
  retained marginal, prove its contraction, or solve the
  original full critical conformal-limit problem.

A next step is to estimate a complete labelled higher-spin
remainder produced by an actual calibrated retained-action
map against CSA32. The present theorem supplies a concrete
target norm and preserves the covariance premise needed
for further exact auxiliary-action extensions. It does
not establish that critical action membership.

## Sources and provenance

[QSL]: quadratic-spatial-locality.md
[RT]: robust-terminal-kernels.md
[MPA]: microscopic-pair-action-closure.md
[AGA]: auxiliary-gaussian-actions.md
[BD]: https://www.math.cmu.edu/~af1p/Teaching/Markov_Chain_Mixing/Papers/Pathcouple.pdf
[B]: https://cims.nyu.edu/~bauerschmidt/teaching/darmstadt2018/darmstadt.pdf

* [QSL]: the inherited all-field entrywise majorant, exact
  Gaussian representation, singular diagonal regularization,
  signed geometric block networks, and physical halo/source
  conventions. CSA6--CSA13 strengthen its comparison
  mechanism rather than assuming a simultaneous coupling
  from its sequential-TV estimate.
* [RT]: complete labelled interaction conventions and the
  original overlapping-block strategy. The new base here
  can have signed and exponentially summable pair
  interactions; CSA13 and CSA16 pay that extension.
* [MPA] and [AGA]: the exact changed retained prior,
  microscopic diagonal identity, all-field covariance
  premise, and its physical conditional reconstruction
  consequences.
* Russ Bubley and Martin Dyer, [Path Coupling: A Technique
  for Proving Rapid Mixing in Markov Chains][BD],
  FOCS 1997, section 2: the primary path-coupling framework.
  The continuous-time block contraction, matrix
  coefficients and covariance consequence used here are
  derived explicitly in CSA14--CSA27.
* Roland Bauerschmidt, [A short course on spin systems][B],
  section 1.4: the uniform-convexity and
  covariance/Dirichlet-form framework used for the
  auxiliary posterior in QSL. The synchronous coupling
  and common-part reweighting arguments needed here
  are given in full.
