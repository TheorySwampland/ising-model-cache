# Complete stopping-record weights and coherent local reconstruction

Date: 2026-10-28 (America/Los_Angeles). Continuation from main
15b515e7baef229dc48c925aa722bb5cb84227ca, after the published
7300a134db0c6fc3c7d7b07a017978fdd36007eb batch. The complete unit
ENTRY was reread. This is an author derivation at the fixed
ordinary-separator scale, not a critical RG closure.

## 1. Outcome and exact retained law

The companion stationary-cover construction supplies one global
timed record with almost surely finite hidden components. This
note integrates those components into the **complete zero-source
record weight**. The result is a finite-range strong reference,
with local hard transcript constraints, plus finite-component
log partition functions. All generated multispin terms remain
inside these factors.

After separating the local counting entropy of erased spins,
each component correction is nonnegative and at most a constant
times its microscopic hidden volume. Its actual-record weighted
interaction norm is explicitly summable and can be made small
on a growing-buffer schedule. Removing a finite-window sum of
these nonnegative corrections has a full-law relative-entropy
cost paid by its expectation, with no exponential activity
moment or inverse rare-event probability.

The same global component representation yields exact finitary
conditional reconstruction and a **single** approximate infinite
spin law made from BLD finite-patch kernels. Its finite-window
laws are restrictions of that same law. This resolves the
window-consistency issue left open when a causal decoder was
constructed separately in each requested window.

The retained object is still large: all original open-cell
interiors and all separator blocks revealed by the protocol.
The strong reference includes its genuine hard compatibility
constraints. The weighted norm below is under the true record
law; it is not a uniform supremum interaction norm on every
formal transcript.

## 2. The global record and its finite components

Use the notation and proved construction of
[balaban-stationary-cover.md](balaban-stationary-cover.md).
Write the entire timed transcript as \(\mathcal R\). Conditional
on its public color phase, it consists of

- all original open-cell interior spins;
- the certificate time \(c_z\) and reveal time \(v_z\) of each
  coarse cell;
- the complete raw ownership block \(S_z\) if it was revealed,
  and an erasure symbol otherwise.

Here \(m=n+1\), and
\[
 w_n=|S_z|=m^3-(m-1)^3\le3m^2,\qquad
 s=r+1,\quad v=(2s+1)^3=(2r+3)^3.
 \tag{BSA1}
\]
The number of color rounds equals \(v\). The transcript is a
function of the original block spins with deterministic radius
\[
 R_{\rm dep}=2r(v+1)+1.
 \tag{BSA2}
\]
Its admissibility equations in the transcript variables have
radius only \(r+1\): a block is revealed at its scheduled color
unless an earlier neighboring certificate freezes it, and a
certificate time is the first cut-buffer threshold crossing.
These equations never inspect an erased spin.

Let \(C=\{z:c_z<\infty\}\). Join centers at coarse distance at
most \(2s+2\), and take the domains \(D=N_s^\infty(A)\) of their
maximal components. Denote the selected family by
\(\mathcal D(\mathcal R)\). Its domains are mutually at distance
at least three. The hidden original spins are
\[
 H=\bigcup_{z:v_z=\infty}S_z,\qquad H_D=H\cap U_D.
 \tag{BSA3}
\]

For the balanced threshold \(\delta=\sqrt q\), BSC gives
\[
 Q=(\sqrt q\,e^{\epsilon_n+\eta_{n,r}})^{1/8},\qquad
 \zeta=(vQ)^{1/v}(1+v^{-1}-Q),\qquad
 \vartheta=-\log\zeta
       \ge\frac{-\log Q-\log v-1}{v}.
 \tag{BSA4}
\]
Assume \(vQ<1\) and \(\vartheta>2\log124\). Then all selected
domains are finite almost surely, and, for specified disjoint
finite domains,
\[
 \nu_{\mathcal R}\{D_1,\ldots,D_k\in\mathcal D(\mathcal R)\}
       \le\zeta^{\sum_i|D_i|}.
 \tag{BSA5}
\]
Here \(\nu_{\mathcal R}\) is the actual pushforward of the
original critical Ising state, including the independent phase
if used. It is one common correlated marginal.

Changing any terminal erased spins leaves the entire transcript
unchanged. BSC proves, by finite-set DLR on selected components,
\[
 \mu(d\sigma,d\mathcal R)
   =\nu_{\mathcal R}(d\mathcal R)
       \delta_{\rm visible}(d\sigma_{H^c})
       \bigotimes_{D\in\mathcal D(\mathcal R)}
                       K_{\mathcal R,D}(d\sigma_{H_D}).
 \tag{BSA6}
\]
Each factor is the finite original Ising pair kernel with its
actual visible boundary. No hidden good-halo event is inserted
into it.

## 3. Exact finite pushforward weight

First work with a finite raw-spin query region and an ordinary
fixed original-spin exterior, as in the finite version of the
protocol. Include the retained spins inside the original finite
Ising volume among the output variables. Count each possible
record symbol once: an erased ownership block has one symbol,
whereas a revealed block has its full raw spin alphabet.
The original source is zero.

Let \(\mathbf1_{\rm adm}(\mathcal R)\) be the product of the
local timed-transcript constraints, including the appropriate
finite boundary convention. For every admissible record its
fiber consists of all assignments of its erased raw spins,
and has no other restriction. All original edges with two
visible endpoints contribute directly to the retained positive
log weight. An edge incident to a hidden site belongs to one
hidden component, since distinct hidden regions have no
joining edge.

For \(x\in H_D\), write its actual visible-neighbor field as
\[
 h_x(\mathcal R)
   =\beta_c\sum_{\substack{y\sim x\\y\notin H}}
                         \sigma_y(\mathcal R).
 \tag{BSA7}
\]
Define the complete finite partition function relative to fair
independent hidden spins by
\[
 \begin{aligned}
 Z_D^\circ(\mathcal R)
 &=2^{-|H_D|}
    \sum_{\sigma_{H_D}}
     \exp\left\{
       \beta_c\!\!\sum_{\substack{\{x,y\}\subset H_D\\x\sim y}}
                          \sigma_x\sigma_y
        +\sum_{x\in H_D}h_x(\mathcal R)\sigma_x
         \right\},\\
 \Psi_D(\mathcal R)
 &=\mathbf1_{\{D\in\mathcal D(\mathcal R)\}}
                             \log Z_D^\circ(\mathcal R).
 \end{aligned}
 \tag{BSA8}
\]
An empty hidden set has \(Z_D^\circ=1\). Every original coupling
within the hidden region and every visible-boundary field is
kept in this formula.

Direct summation over the rectangular raw-spin fiber gives,
up to the one original finite-volume normalizing constant,
\[
 \boxed{
 W(\mathcal R)
 =\mathbf1_{\rm adm}(\mathcal R)
       \exp\left\{E_0(\mathcal R)+\sum_D\Psi_D(\mathcal R)\right\},
 }
 \tag{BSA9}
\]
where
\[
 E_0(\mathcal R)
 =\beta_c\!\!\sum_{\substack{\{x,y\}:x\sim y\\x,y\notin H}}
                  \sigma_x(\mathcal R)\sigma_y(\mathcal R)
    +w_n\log2\sum_z\mathbf1_{\{v_z=\infty\}}.
 \tag{BSA10}
\]
Only edges relevant to the finite original conditional volume
are included. Terms entirely in its fixed exterior are a
common constant.

The entropy term in (BSA10) is local because the protocol erases
whole ownership blocks. It exactly restores the factor
\(2^{|H|}\) removed in (BSA8). The hard admissibility factors
and the visible-edge terms form a complete finite-range strong
reference. The remaining \(\Psi_D\) are the complete generated
component corrections. No source Taylor expansion, spin-degree
truncation, or replacement of the original partition denominator
was used.

## 4. Positive component corrections and their finite supports

Under the fair hidden reference, every spin and every distinct
spin pair has mean zero. Thus the exponent in (BSA8) has mean
zero. Jensen's inequality and the bound on the number of
incident edges give
\[
 \boxed{
 0\le\Psi_D(\mathcal R)
 \le6\beta_c|H_D|\,
            \mathbf1_{\{D\in\mathcal D(\mathcal R)\}}
 \le B_n|D|\,
            \mathbf1_{\{D\in\mathcal D(\mathcal R)\}},
 \qquad B_n=6\beta_c w_n .
 }
 \tag{BSA11}
\]
The fields in (BSA7) may have either sign. Positivity here
comes from the fair-reference exponential average, not from
a sign assumption on the visible boundary.

For a specified candidate \(D=N_s(A)\), its selection can be
checked using the certificate field alone. Put
\(A_D=C\cap D\). The required conditions are:

- \(A_D\) is nonempty and connected in the radius-\(2s+2\)
  center graph;
- \(N_s(A_D)=D\);
- there is no additional certificate in
  \(N_{2s+2}(A_D)\setminus A_D\).

All these conditions, the hidden mask in \(D\), and the fields
at its hidden boundary are measurable in the transcript on
\[
 D^+=N_{s+2}^\infty(D).
 \tag{BSA12}
\]
Indeed \(N_{2s+2}(A_D)=N_{s+2}(D)\), and the original boundary
fields use at most one extra coarse layer. Therefore (BSA8)
is a genuine finite-support interaction on \(D^+\), including
its exact geometry selector.

There is a useful volume estimate independent of the number
of centers:
\[
 |D^+|\le27|D|.
 \tag{BSA13}
\]
To verify it, the integer interval \([-2s-2,2s+2]\) is covered
by the three translates of \([-s,s]\) with offsets
\(-(s+2),0,s+2\), for \(s\ge1\). Taking the three-dimensional
product shows that \(N_{2s+2}(A)\) is covered by 27 translates
of \(N_s(A)\). Connectivity of \(A\) is not needed for this
estimate.

The potentials can be defined arbitrarily, for example by
ignoring an erased exterior neighbor, on inconsistent formal
transcripts. Only the hard-admissible support enters (BSA9)
and all actual-law estimates. The definitions agree there.

## 5. The infinite record's finite-modification action

Formula (BSA9) is an exact finite pushforward identity. For the
global record, the same interaction describes its conditional
weights under admissible finite modifications, on the
full-measure set with finite certificate components.

Here is a finite reduction that fixes the relevant scope.
Choose a finite coarse set \(W\) of record variables to vary,
and fix the outside transcript. Its certificate components
that come within center-graph distance one of \(W\), meaning
coarse distance at most \(2s+2\), are finitely many and finite.
Deleting the unknown certificate entries in \(W\) can only
split these finite components. Any filling of the finite
record alphabet inside \(W\) can only join finitely many of
them and add finitely many centers. It cannot connect through
their fixed empty exterior center collar to a farther
component.

There is consequently a finite coarse region containing all
covered domains that can change for any such filling, every
hidden component adjacent to an original spin allowed to
change in \(W\), and every local transcript constraint affected
by that filling. Enlarge its microscopic realization to
include the corresponding original-spin boundaries.

Apply original finite-set DLR in this region. For each
admissible record filling, sum over all its erased spin
assignments. Its fiber is rectangular by the finite-round
replay property. Every variable edge leaving the affected
hidden components has a visible endpoint fixed by the
outside record. Edges to unknown hidden spins farther away
have the same fixed endpoint contribution for every filling
and cancel in a ratio. Thus the ratio is independent of
the unrecorded spins outside the finite region and remains
the same after they are averaged.

For two admissible fillings \(\mathcal R,\mathcal R'\) with
the same outside record, the conditional probability ratio is
therefore
\[
 \boxed{
 \log\frac{\nu_{\mathcal R}
          (\mathcal R_W\mid\mathcal R_{W^c})}
         {\nu_{\mathcal R}
          (\mathcal R'_W\mid\mathcal R_{W^c})}
 = E_0(\mathcal R)-E_0(\mathcal R')
      +\sum_D[\Psi_D(\mathcal R)-\Psi_D(\mathcal R')].
 }
 \tag{BSA14}
\]
Here differences of the formally infinite \(E_0\) mean their
finite local energy differences. The component sum is finite.
Every admissible finite filling has positive weight in this
finite reduction; a filling violating a local transcript
constraint has conditional probability zero.

This also proves continuity of the conditional probabilities
at such an outside record. The finitely many relevant
components, their empty center collars, and the affected
local constraints can all be fixed in one sufficiently large
finite neighborhood. Changing the record beyond that
neighborhood changes none of the finitely many weights or
their finite normalization. The neighborhood is allowed to
depend on the outside record.

There is no assertion of a uniform continuity radius on all
formal records, or of a small uniform interaction norm.
Potentially infinite exceptional center components are a
null set for the adopted true law; the finite-modification
statement above does not assign them a conditional formula.

## 6. Actual-law complete interaction norm

Put \(D_0=124\) and define, for \(D_0^2t<1\),
\[
 F_v(t)=\sum_{d\ge v}D_0^{2(d-1)}t^d
       =\frac{t(D_0^2t)^{v-1}}{1-D_0^2t},
 \qquad
 G_v(t)=tF_v'(t)
       =F_v(t)\left[v+\frac{D_0^2t}{1-D_0^2t}\right].
 \tag{BSA15}
\]
Every allowed domain has size at least \(v\) and is connected
in the degree-\(D_0\) radius-two graph. The usual fixed-root
walk count gives at most \(D_0^{2(d-1)}\) such shapes of size
\(d\) through a root.

For \(p\ge1\), (BSA5) and (BSA11) imply
\[
 \|\Psi_D\|_{L^p(\nu_{\mathcal R})}
       \le B_n|D|e^{-\vartheta|D|/p}.
 \tag{BSA16}
\]
More generally, for disjoint specified domains,
\[
 \left\|\prod_{i=1}^k\Psi_{D_i}\right\|_{L^p(\nu_{\mathcal R})}
 \le B_n^k\left(\prod_i|D_i|\right)
                  e^{-\vartheta\sum_i|D_i|/p}.
 \tag{BSA17}
\]
This is a joint estimate in the same actual record law. No
product of separately averaged masses is substituted.

Define the complete support-weighted norm in this precise
representation by
\[
 \|\Psi\|_{p,a;\nu_{\mathcal R}}
  =\sup_x\sum_{D:x\in D^+}
       e^{a|D^+|}\|\Psi_D\|_{L^p(\nu_{\mathcal R})},
 \qquad a\ge0.
 \tag{BSA18}
\]
If \(x\in D^+\), then \(D\) contains a site of
\(N_{s+2}(x)\), which has \((2s+5)^3\) sites. Combining this
anchor count with (BSA13)--(BSA16) gives
\[
 \boxed{
 \|\Psi\|_{p,a;\nu_{\mathcal R}}
 \le B_n(2s+5)^3G_v(t),\qquad
 t=e^{27a-\vartheta/p},\quad D_0^2t<1.
 }
 \tag{BSA19}
\]
Every multispin interaction within a component is already
inside \(\Psi_D\). The estimate does not require expanding
it into monomials or placing a mass theorem on a marked
posterior.

It is possible to make this norm tend to zero while
\(r\to\infty\). Choose \(K_n=\kappa\log n+O(1)\) and
\[
 v_n=(2r_n+3)^3\sim c\log n,\qquad c>0.
 \tag{BSA20}
\]
Then
\[
 -\log Q_n=\frac{\kappa}{8192}\log n+O(1),\qquad
 \vartheta_n=\frac{\kappa}{8192c}+o(1).
 \tag{BSA21}
\]
The equality follows by expanding the explicit \(\zeta\) in
(BSA4), not only from its lower bound. Since \(B_n=O(n^2)\),
the norm in (BSA19) is
\[
 O\!\left(
 n^{\,2-\kappa/(8192p)+c(27a+2\log124)+o(1)}
 \right).
 \tag{BSA22}
\]
Thus any choice
\[
 \frac{\kappa}{8192p}>
              2+c(27a+2\log124)
 \tag{BSA23}
\]
pays the complete actual-law norm and makes it vanish. It
also gives the required component summability gap.
The factor \(n^2\) from microscopic separator area has been
charged explicitly; rarity of a coarse center alone was not
declared sufficient.

## 7. A nonlinear deletion bound without exponential payment

For a finite coarse record window \(W\), set
\[
 U_W(\mathcal R)=
       \sum_{D:D^+\cap W\ne\varnothing}\Psi_D(\mathcal R).
 \tag{BSA24}
\]
At an actual transcript the sum has finitely many nonzero
terms. Indeed selected domains are disjoint, and any domain
contributing meets the fixed finite set \(N_{s+2}(W)\).
It is nonnegative and integrable, with
\[
 \nu_{\mathcal R}(U_W)
 \le B_n(2s+5)^3|W|G_v(\zeta).
 \tag{BSA25}
\]

Remove this complete finite-window correction from the true
record density:
\[
 \nu_W^-(d\mathcal R)
 =\frac{e^{-U_W(\mathcal R)}}
        {\nu_{\mathcal R}(e^{-U_W})}\,
                              \nu_{\mathcal R}(d\mathcal R).
 \tag{BSA26}
\]
This retains the same admissible support and exactly the
strong reference already present in (BSA9). It is a
specified normalized change of the actual law, not a
replacement by independent records.

For any probability \(\nu\) and nonnegative integrable \(U\),
write \(\nu^-=\nu e^{-U}/\nu(e^{-U})\). Direct calculation gives
\[
 \begin{aligned}
 D(\nu\Vert\nu^-)+D(\nu^-\Vert\nu)
      &=\nu(U)-\nu^-(U)\\
      &\le\nu(U),\\
 -\nu(U)&\le\log\nu(e^{-U})\le0.
 \end{aligned}
 \tag{BSA27}
\]
The first line is nonnegative by relative entropy; the upper
bound uses \(U\ge0\). Jensen supplies the second line.
Consequently
\[
 \boxed{
 D_{\rm sym}(\nu_{\mathcal R},\nu_W^-)
 \le B_n(2s+5)^3|W|G_v(\zeta),\qquad
 \|\nu_{\mathcal R}-\nu_W^-\|_{\rm TV}
 \le\min\left\{1,\frac12
          \sqrt{B_n(2s+5)^3|W|G_v(\zeta)}\right\}.
 }
 \tag{BSA28}
\]
For the TV constant use Pinsker in both directions and add.
Appending the same full conditional kernel (BSA6) preserves
the joint entropies; discarding the record or taking complete
spin outputs only reduces them.

This is a one-sided deletion theorem. A positive tilt by
\(e^{+U_W}\), or a general signed change of comparable size,
would need an additional exponential-moment estimate.
The mere \(L^p\) norm (BSA19) does not pay that estimate.
Likewise, small error per coarse site alone does not imply
small TV in an arbitrarily large observation window.

## 8. Exact finitary conditional sampling

Equation (BSA6) is already a finite algorithm for each hidden
component. On a selected \(D\), order its hidden microscopic
sites lexicographically and enumerate their finite raw
configurations. The finite partition sum in (BSA8), with
the visible fields, gives their exact normalized law.
Use an independent uniform attached to the lexicographically
first coarse site of \(D\) to sample this vector. Different
domains have different roots and use independent uniforms.
Visible spins are copied from the record.

This samples one full original spin field with marginal
\(\mu\) after averaging the exact \(\nu_{\mathcal R}\).
It does not require an exact infinite separator decoder.
No claim of polynomial computational complexity is made.

For an erased block at \(z\), locate a certificate within
radius \(r\), explore its finite center component, and read
the transcript on the resulting \(D^+\). This determines
the complete hidden component kernel and its uniform seed.
If \(d=|D|\), radius-two connectivity gives
\[
 \operatorname{diam}_\infty D\le2(d-1),\qquad
 \operatorname{rad}_z(D^+)\le2d+s.
 \tag{BSA29}
\]
Therefore, as a stochastic function of the original input
spins, phase and independent uniforms, the regenerated spin
at \(z\) has a coding radius at most
\(R_{\rm dep}+2d+s\); a visible spin needs only the transcript
radius. A safe tail statement is
\[
 \boxed{
 \Pr\{\mathscr R_z>R_{\rm dep}+s+2+2k\}
      \le F_{\max\{v,k+1\}}(\zeta),\qquad k\ge0.
 }
 \tag{BSA30}
\]
The right side bounds existence of a selected domain of size
greater than \(k\) containing \(z\). It decays exponentially
in \(k\) under (BSA4)'s gap.

This is finitary reconstruction **from the actual retained
record**, or a local random transformation of the original
spin field through that record. It does not construct the
critical field as a factor of independent random variables
alone. Its strong input law is still required.

## 9. One coherent approximate infinite spin law

Replace the exact finite kernel on each full selected \(D\)
by the BLD sequential kernel with a common microscopic patch
radius \(R\). Its site order is fixed from \(D\) itself,
independently of any later observation window. Write
\[
 e_R=2\Delta^2\beta_c^2\chi\rho^{R-1},
 \quad\Delta=6,\quad\chi=105,\quad\rho=2895/2956.
 \tag{BSA31}
\]
Each transition is an exactly normalized finite partition
ratio on the residual raw-pinned subgraph of \(H_D\). Define
\[
 \widehat{\mathcal K}_{\mathcal R,R}
   =\delta_{\rm visible}\otimes
       \bigotimes_{D\in\mathcal D(\mathcal R)}
                          Q_{\mathcal R,D,R},\qquad
 \widehat\mu_R
   =\int\widehat{\mathcal K}_{\mathcal R,R}
                                    \nu_{\mathcal R}(d\mathcal R).
 \tag{BSA32}
\]
This is a single countable product kernel and one infinite
spin law. All completions remain in the same transcript
fiber. Its finite-dimensional distributions are therefore
projectively consistent, with the exact original record
marginal \(\nu_{\mathcal R}\).

Let \(B\) be a finite set of original sites, contained in the
ownership cubes of a finite coarse set \(W\). Only domains
meeting \(W\) can contribute an unrecorded output to \(B\).
Apply BLD's two directed entropy bounds to their full finite
hidden vectors before taking the requested marginals:
\[
 \begin{aligned}
 D(\mu_{\mathcal R,B}\Vert\widehat\mu_{R;\mathcal R,B}),\
 D(\widehat\mu_{R;\mathcal R,B}\Vert\mu_{\mathcal R,B})
 &\le\frac{e_R^2}{8}
       \mathbb E\sum_{\substack{D\in\mathcal D(\mathcal R)\\
                                      D\cap W\ne\varnothing}}
                                                     |H_D|\\
 &\le\frac{e_R^2}{8}\,w_n|W|G_v(\zeta).
 \end{aligned}
 \tag{BSA33}
\]
The expectation uses the same actual record law in both
directions. It is finite by the rooted domain bound. The
index \((\mathcal R,B)\) includes the entire retained record
and the finite requested original-spin output.

Discarding the transcript yields the explicit coherent
finite-window estimate
\[
 \boxed{
 \|\mu_B-(\widehat\mu_R)_B\|_{\rm TV}
 \le\min\left\{1,\frac{e_R}{4}
                 \sqrt{w_n|W|G_v(\zeta)}\right\}.
 }
 \tag{BSA34}
\]
The same bound controls any common complete output channel
depending on those original spins. It is not a finite
relative-entropy bound for the entire infinite spin field.

Both exact and approximate component laws can also be
coupled by their finite maximal coupling, independently
across components conditional on the record. Their
component mismatch probability is at most
\(\min\{1,e_R\sqrt{|H_D|}/4\}\). The actual joint domain
estimate (BSA5) pays simultaneous mismatch activities,
with these factors attached before record averaging.
The common record still carries all cross-component
correlations.

The approximate law inherits the same coding-radius bound
(BSA30) if each finite component vector is sampled by a
single inverse-CDF uniform. With a uniform phase and the
translation-covariant lexicographic rule, it is stationary
under all coarse translations. This does not change the
fixed microscopic separator offset.

## 10. Sources, scales, and the remaining strong problem

The transcript map and every \(\Psi_D\) above stay fixed at
zero source. For any original source with finite
\[
 A_X=\frac{\mu(e^{2X})^{1/2}}{\mu(e^X)},
 \tag{BSA35}
\]
the specified-domain event bound becomes
\[
 \mu_X\{D_1,\ldots,D_k\ {\rm selected}\}
       \le A_X\zeta^{\frac12\sum_i|D_i|}.
 \tag{BSA36}
\]
Thus (BSA19) pays the sourced weighted norm with exponent
\(\vartheta/(2p)\) and prefactor \(A_X^{1/p}\).
The nonnegative deletion bound (BSA28) also holds in the
source-tilted true record law, replacing \(G_v(\zeta)\)
by \(A_XG_v(\sqrt\zeta)\). It uses the fixed zero-source
potential; no nonlinear source is assigned a pair kernel.
The corresponding convergence gaps must be checked.

For a finite real linear spin source, BSC's finite-component
DLR proof gives sourced ordinary pair kernels with the added
fields. BLD is uniform in those fields. Using the actual
sourced record marginal and sourced local kernels therefore
extends (BSA33)--(BSA34), again with
\(G_v(\zeta)\) replaced by \(A_XG_v(\sqrt\zeta)\).

On \(n(a)\) comparable to \(\log(1/a)\), the schedule
\(v_n\sim c\log n\) has
\[
 a m R_{\rm dep}\longrightarrow0.
 \tag{BSA37}
\]
For a fixed physical box, \(|W|=O(a^{-3}m^{-3})\).
A microscopic decoder radius
\(R(a)=\lceil c_R\log(1/a)\rceil\), with
\(c_R>3/(2|\log\rho|)\), makes (BSA34) tend to zero and
also has \(aR(a)\to0\), provided the stated component gap
is fixed. The resulting approximations are restrictions
of one global law at each \(a\), unlike independently
chosen finite-window decoders.

The action-deletion estimate has a different volume budget:
it tends to zero only when the right side of (BSA25) tends
to zero. The logarithmic schedule that makes a local
interaction norm small does not automatically pay a
physical box with \(O(a^{-3})\) sites. These two operations
must not be conflated.

The new action formula controls the complete true weights
of this specified stopping record. Its strong local
compatibility and visible-spin reference remain, and its
small correction is measured under their actual critical
law. No strict contraction, nonzero macroscopic nonlinear
amplitude, fixed pure-power normalization, all-mesh law
uniqueness, or conformal covariance follows from these
conditional constructions.

Forgetting the additional raw variables to return to the earlier
compressed BM/BRQ response record requires a further integration
of the strong retained law. The local action proved here is for
the explicitly specified timed record; it is not automatically
the action after that additional forgetting.

## Provenance

The new [stationary cover](balaban-stationary-cover.md),
especially its local transcript equations, finite-component
DLR identities and joint domain bound, is the exact retained
object adopted here. The complete component partition
formula, finite-modification action, weighted interaction
norm and one-sided nonlinear deletion estimate are derived
above by finite summation and actual-law averaging.
The normalized local kernels use
[balaban-local-decoder.md](balaban-local-decoder.md),
BLD5 and BLD12, on precisely the ordinary finite hidden
graphs supplied by that cover. The shape count and original
joint chart provenance remain those stated in
[balaban-buffered-component.md](balaban-buffered-component.md)
and [balaban-adaptive-reveal.md](balaban-adaptive-reveal.md).
No unchanged numerical certificate or old proof was rerun.
