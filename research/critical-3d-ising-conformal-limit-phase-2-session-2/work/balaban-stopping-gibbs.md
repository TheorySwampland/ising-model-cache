# An exact global Gibbs action for the stopping record

Date: 2026-10-28 (America/Los_Angeles). Forward continuation at
main cda7b232ea2e2dd6aaf430f2127e4e5f292209d8.
The complete unit ENTRY and repository guide were read.
This is an author derivation using the existing separator
mass and local timed-record construction.

## 1. Result and distinction from the preceding constructions

The global stopping record has an exact autonomous Gibbs
specification with finite local admissibility constraints
and a uniformly absolutely summable soft interaction.
The soft interaction has exponentially summable diameter
tails on the coarse lattice. It is defined on every
admissible record, including records with infinite hidden
components. Changes of the hidden mask are included.

The construction uses the canonical all-plus prefix pressure
of BRM, now as a radius telescope on the global record
alphabet. A boundary cancellation estimate identifies the
resulting specification with the pushforward of every
original Gibbs state with the specified bounded real
linear field. This identification does not require
finite exceptional components or a rare-domain estimate.
The target zero-source critical state is one application.

There is also an ordinary unconstrained raw-spin Gibbs
interaction: compose the record action with the global
finite local record map and subtract the local counting
entropy of the erased spins. Its Gibbs measures are
exactly the independent fair-hidden lifts of the record
Gibbs measures. This supplies an autonomous infinite-volume
construction without an initial true-record sample.

Truncating the radius telescope gives coherent finite-range
reference specifications on the same global admissible
alphabet. All crossing interactions are retained in their
finite-window kernels. These kernels approximate the
exact record conditionals uniformly in their record
exterior, with a quadratic two-sided entropy bound.

BSA supplied a component action and continuity on its
full-measure finite-component set. BIL supplied uniformly
local actions for a fixed eliminated set. The additions
here are the changing stopping mask, all admissible
infinite records, the raw-exterior versus record-exterior
boundary argument, and the exact Gibbs correspondences.
The converse physical reconstruction is proved in
section 11, so the exact record action has no additional
Gibbs phases beyond those of the original model.

The correspondence assumes no uniqueness. At zero-source
critical nearest-neighbor \(\mathbb Z^3\), the separately
cited known uniqueness theorem gives fixed-\(n\) uniqueness
of the exact record and fair-hidden lift, and qualitative
convergence of arbitrary truncation Gibbs states as their
radius tends to infinity. No mixing or convergence rate
is inferred.

## 2. The global admissible alphabet has rectangular fibers

Fix \(n\ge2\), \(m=n+1\), the BSC certificate parameters,
and one public color phase. Throughout this note the
phase is fixed. Its randomization can be retained as an
external recorded parameter; discarding it is not part
of the assertion.

An original ownership block consists of its open-cell
interior and its separator block \(S_z\), with
\[
 |S_z|=w_n=m^3-(m-1)^3\le3m^2,\qquad
 \Sigma_m=\bigcup_zS_z.
 \tag{BSG1}
\]
Let \(\mathcal A\) be the finite raw block alphabet and
\(\mathcal B\) the finite timed-record alphabet. A record
block contains its complete interior spin vector, its
certificate and reveal times, and either its complete
separator vector or an erasure symbol. The local alphabet
requires the separator vector precisely when the block
is marked revealed.

The global BSC map is
\[
 T:\mathcal A^{\mathbb Z^3}\longrightarrow
                  \mathcal B^{\mathbb Z^3}.
 \tag{BSG2}
\]
Its deterministic coarse input radius is
\[
 d_T=2r\bigl((2r+3)^3+1\bigr)+1.
 \tag{BSG3}
\]
Let \(\Omega\) be the set of records satisfying all BSC
timed admissibility equations. Each equation has coarse
radius at most \(r+1\). Their dependence on the fixed
color schedule is periodic.

For \(\mathcal R\in\Omega\), write
\[
 H(\mathcal R)=\bigcup_{z:v_z=\infty}S_z
 \tag{BSG4}
\]
and let \(s^+(\mathcal R)\) keep every visible raw spin
and fill every hidden spin with plus. Finite-round replay
gives the following statements pointwise, without any
probability or component-finiteness hypothesis:
\[
 \boxed{
 \begin{split}
 T(s^+(\mathcal R))&=\mathcal R,\\
 T^{-1}\{\mathcal R\}
   &=\{\sigma:\sigma_{H(\mathcal R)^c}
                         =\mathcal R_{\rm visible}\},\\
 T(\mathcal A^{\mathbb Z^3})&=\Omega.
 \end{split}}
 \tag{BSG5}
\]
Indeed the time equations prescribe, at each of finitely
many rounds, exactly which blocks are exposed. Each risk
uses only the exposed values and retained interiors
specified in the record. Changing any still-erased values,
even at infinitely many sites, changes none of these
inputs. Induction through the rounds proves replay for
every completion. Conversely every actual transcript
satisfies the same equations.

Thus \(\Omega\) is a nonempty compact local constraint
space. Infinite hidden components are permitted in it.
Its hard constraints inspect no value that has been erased.
The original finite protocols of BRM are not used to
define this global space.

## 3. Uniform canonical prefix pressures on arbitrary masks

For clarity the main uniform norm is stated for a bounded
real linear field \(h\), with
\(\|h\|_\infty\le H_*<\infty\). The record map remains its
zero-source map. All conditional probabilities below use
the actual \(h\). The zero-source target has \(H_*=0\).

Fix a translation-invariant microscopic lexicographic
order. For \(x\in H(\mathcal R)\), pin every hidden
\(y\prec x\) to plus and retain every visible spin at
its recorded value. On the remaining graph
\(H(\mathcal R)\cap\{y:y\succeq x\}\), use original pair
bonds and those original pin fields.

For \(L\ge1\), let \(q_{x,L}^+(\mathcal R)\) be the plus
probability at \(x\) in the finite ambient \(l^1\)-ball
patch of radius \(L\). All adjacent visible and earlier
hidden pins are retained, including pins just outside
the patch. Only bonds to later unpinned hidden vertices
outside the patch are deleted.

Every such graph is an induced subgraph of the massive
original separator. BLD's log-odds estimate is
\[
 e_L=2\Delta^2\beta_c^2\chi\rho^{L-1},
 \qquad
 \Delta=6,\quad\chi=105,\quad\rho=2895/2956.
 \tag{BSG6}
\]
For \(M>L\), apply that finite estimate to the radius-\(M\)
model and its radius-\(L\) patch. It makes the log odds
of \(q_{x,M}^+\) a uniformly Cauchy family. Its limit,
denoted \(p_x^+(\mathcal R)\), satisfies
\[
 \left|\operatorname{logit}p_x^+
            -\operatorname{logit}q_{x,L}^+\right|\le e_L,
 \qquad
 |\log p_x^+-\log q_{x,L}^+|\le e_L.
 \tag{BSG7}
\]
This limit also agrees with the unique infinite
future-hidden pair kernel when that graph is infinite.
No enumeration of the whole lattice by successive
lexicographic sampling is being asserted. The order is
used to define local pin fields and pressure functions.

Set the following functions to zero when \(x\notin H\):
\[
 g_{x,L}(\mathcal R)
     =-{\bf1}_{\{x\in H\}}\log q_{x,L}^+(\mathcal R),
 \qquad
 g_x(\mathcal R)
     =-{\bf1}_{\{x\in H\}}\log p_x^+(\mathcal R).
 \tag{BSG8}
\]
They obey
\[
 \begin{split}
 |g_x-g_{x,L}|&\le e_L,\\
 \|g_{x,L}\|_\infty,\ \|g_x\|_\infty
    &\le G_*:=\log(1+e^{2H_*+12\beta_c}),\\
 \|g_{x,L}-g_{x,L-1}\|_\infty
    &\le e_L+e_{L-1}\qquad(L\ge2).
 \end{split}
 \tag{BSG9}
\]
The last inequality holds uniformly over changing masks:
at any record either both functions vanish or (BSG7)
applies to its particular induced hidden graph.

A permitted coarse support for \(g_{x,L}\) is the ball
about the owner of \(x\) with radius
\[
 \ell_L=\left\lceil\frac{L+1}{m}\right\rceil+2.
 \tag{BSG10}
\]
The mask and all pin values needed by the patch are
visible in that ball. The functions can be defined by
the same finite-graph rule on the whole product alphabet
\(\mathcal B^{\mathbb Z^3}\), even when a timed constraint
fails. Their uniform bounds do not depend on admissibility.

## 4. The exact summable interaction

Use positive log weights: finite-volume probabilities
will be proportional to the exponential of the sum of
interaction terms.

The local canonical energy contains the original bond
and site terms
\[
 \beta_c s_x^+(\mathcal R)s_y^+(\mathcal R)
       \quad(x\sim y),\qquad
 h_xs_x^+(\mathcal R).
 \tag{BSG11}
\]
Add the labelled pressure terms
\[
 \phi_{x,1}=g_{x,1},\qquad
 \phi_{x,L}=g_{x,L}-g_{x,L-1}\quad(L\ge2).
 \tag{BSG12}
\]
Together these define the soft record interaction
\(\Phi\). Its hard support is separately specified by
\(\Omega\). All original bonds and all generated
many-spin dependence remain in these functions.

Repeated supports may be kept as labelled terms or
summed into one potential for each finite set. Write
\[
 \|\Phi\|_a
 =\sup_z\sum_{A\ni z}
        e^{a\,{\rm diam}_\infty A}\|\Phi_A\|_\infty.
 \tag{BSG13}
\]
Here the infinite hard penalties are excluded; their
finite radius has already been specified.

Put \(\lambda=-\log\rho>0\) and choose \(a=\lambda/4\).
A pressure support has diameter at most \(2\ell_L\).
For a fixed coarse block \(z\), the number of microscopic
separator anchors whose radius-\(\ell_L\) support contains
it is at most
\[
 w_n(2\ell_L+1)^3.
 \tag{BSG14}
\]
Equations (BSG9)--(BSG10), and \(m\ge3\), therefore give
\[
 \begin{split}
 \sum_{x,L\ge2:\,z\in{\rm supp}\phi_{x,L}}
 e^{a\,{\rm diam}({\rm supp}\phi_{x,L})}
                   \|\phi_{x,L}\|_\infty
 &\le Cw_n\sum_{L\ge2}
       (1+L/m)^3 e^{2aL/m}\rho^{L-2}\\
 &\le C' w_n<\infty.
 \end{split}
 \tag{BSG15}
\]
The base pressure terms cost at most \(C G_*w_n\);
the canonical bond and source terms cost at most
\(C(\beta_c+H_*)m^3\). In particular
\[
 \boxed{\ \|\Phi\|_a\le C(H_*,\beta_c,\chi,\rho)m^3.\ }
 \tag{BSG16}
\]
The constants are independent of the mask, component
sizes, volume and stopping record. The soft norm does
not use the certificate radius; that radius enters the
hard constraints.

Let \(\Phi^{(R)}\) keep the canonical terms and all
pressure shells through \(R\). Their sum at anchor \(x\)
is exactly \(g_{x,R}\). The same count gives
\[
 \boxed{\quad
 t_R:=\|\Phi-\Phi^{(R)}\|_a
       \le Cw_n(1+R/m)^3\rho^{R/2}.
 \quad}
 \tag{BSG17}
\]
For example, sum the geometric-polynomial series after
writing \(L=R+j\), and use
\(e^{2aL/m}\rho^{L-2}\le C\rho^{L/2}\).
This is a uniform supremum interaction norm, not an
actual-law averaged norm.

For \(m\ge8\), take \(R_0=\lfloor m/4\rfloor\).
Then \(\ell_{R_0}=3\), so the entire soft core has
coarse diameter at most six, while
\[
 \|\Phi-\Phi^{(R_0)}\|_a
       \le Cw_n e^{-\lambda m/8}.
 \tag{BSG18}
\]
The core is strong, with norm allowed to be \(O(m^3)\).
The hard timed constraints still have their stated
radius \(r+1\). The small quantity is the distant
remainder, not the complete interaction.

## 5. A global specification, including its boundary terms

For finite coarse \(W\), define the absolutely convergent
conditional action
\[
 \mathcal H_W^\Phi(\mathcal R)
       =\sum_{A:A\cap W\ne\varnothing}\Phi_A(\mathcal R).
 \tag{BSG19}
\]
For an outside record \(\rho_{W^c}\) extendible to
\(\Omega\), set
\[
 \gamma_W^\Phi(a\mid\rho)
 =\frac{
   {\bf1}_{\{a\rho\in\Omega\}}
       e^{\mathcal H_W^\Phi(a\rho)}
 }{
   \sum_{b:\,b\rho\in\Omega}
       e^{\mathcal H_W^\Phi(b\rho)}
 }.
 \tag{BSG20}
\]
The denominator is a positive finite sum, with at least
one allowed filling. Every allowed filling has positive
weight. Absolute summability gives the usual consistency
of these kernels under nested conditional volumes.

All interactions whose support meets \(W\) occur in
(BSG19). In particular a pressure anchor outside \(W\)
can contribute if its patch reaches \(W\). Omitting such
terms would change the conditional law. Original
crossing bonds and affected timed constraints are kept
as well.

For two admissible records \(\mathcal R,\mathcal R'\)
coinciding outside \(W\), telescoping the pressure shells
gives the finite-modification identity
\[
 \begin{split}
 \mathcal H_W^\Phi(\mathcal R)
       -\mathcal H_W^\Phi(\mathcal R')
  ={}& E_{\rm can}(\mathcal R)
                 -E_{\rm can}(\mathcal R')\\
     &+\sum_{x\in\Sigma_m}
                        [g_x(\mathcal R)-g_x(\mathcal R')].
 \end{split}
 \tag{BSG21}
\]
The canonical energy difference is finite. The anchor
difference sum is absolutely convergent, either by
(BSG15) or by the direct localization estimate in the
next section. Thus (BSG21) does not posit a globally
finite total energy or an infinite-volume partition sum.

The finite-range reference specification
\(\gamma_W^{(R)}\) is defined by the same formula with
\(\Phi^{(R)}\) and exactly the same \(\Omega\). These
are conditionals of one global finite-range interaction
at fixed \(R\). They are not defined by rerunning a
different stopping protocol in each requested window.

## 6. Boundary cancellation for canonical pressure differences

This section pays the difference between an outside
record and an ordinary raw exterior. It also removes
the finite-component limitation of the earlier BSA
identification.

Fix two admissible records \(\mathcal R,\mathcal R'\)
agreeing outside finite \(W\). Let
\(\Lambda=N_L^\infty(W)\), with \(L\ge10\), and let
\(V_\Lambda\) be its original ownership volume. A raw
configuration \(\xi\) outside \(V_\Lambda\) is called
compatible if it has the visible values specified by
the common outside record. Its hidden values are
arbitrary.

For either record, sum the original finite conditional
energy over every hidden spin in \(V_\Lambda\), with
the record's visible spins fixed and raw boundary
\(\xi\). Denote this unnormalized weight by
\[
 w_\Lambda^\xi(\mathcal R)
  =\sum_{\sigma_{H(\mathcal R)\cap V_\Lambda}}
                 e^{E_{V_\Lambda}^{\xi,h}(\sigma)}.
 \tag{BSG22}
\]
No transcript constraint is inserted into this sum
beyond admissibility: (BSG5) says its entire hidden
fiber is allowed.

Let \(p_{x,\Lambda}^{\xi,+}\) be the exact canonical
prefix probability in this finite hidden volume.
All earlier hidden sites inside \(V_\Lambda\) are
plus; all raw exterior sites have their actual \(\xi\)
values. Define
\[
 g_x^{\Lambda,\xi}(\mathcal R)
   =-{\bf1}_{\{x\in H(\mathcal R)\}}
                      \log p_{x,\Lambda}^{\xi,+}
        \quad(x\in\Sigma_m\cap V_\Lambda).
 \tag{BSG23}
\]
The finite all-plus fiber identity gives
\[
 \log w_\Lambda^\xi(\mathcal R)
   =E_{V_\Lambda}^{\xi,h}
           (s^+(\mathcal R)|_{V_\Lambda})
      +\sum_{x\in\Sigma_m\cap V_\Lambda}
                       g_x^{\Lambda,\xi}(\mathcal R).
 \tag{BSG24}
\]

### Two local bounds

Put \(\theta=\rho^m<1\). For a coarse distance \(k\ge5\),
the microscopic radius \(m(k-4)\) has permitted coarse
support radius \(k-1\), by (BSG10). A finite constant
\(C_0\), independent of \(m,h,\xi\), can be chosen so that
\[
 b(k)=C_0\theta^{(k-4)_+}
 \tag{BSG25}
\]
has both properties below.

First, for \(x\) in ownership block \(z\in\Lambda\),
\[
 |g_x^{\Lambda,\xi}(\mathcal R)-g_x(\mathcal R)|
       \le b(d_\infty(z,\Lambda^c)).
 \tag{BSG26}
\]
When the displayed distance is at least five, use the
common patch wholly inside \(\Lambda\). Both exact
probabilities are within \(e_{m(k-4)}\) of its log
probability. The earlier pins inside the patch agree;
different raw pins at the enclosing boundary are
outside that patch. For smaller distances, each
one-site log odds lies between
\(2h_x-2\Delta\beta_c\) and
\(2h_x+2\Delta\beta_c\). The difference of its two
log probabilities is at most \(4\Delta\beta_c\),
uniformly in the real \(h_x\).

Second, if \(z\notin W\), both records give the same
hidden status at \(x\), and
\[
 \begin{split}
 |g_x(\mathcal R)-g_x(\mathcal R')|
       &\le b(d_\infty(z,W)),\\
 |g_x^{\Lambda,\xi}(\mathcal R)
             -g_x^{\Lambda,\xi}(\mathcal R')|
       &\le b(d_\infty(z,W))
          \qquad(z\in\Lambda).
 \end{split}
 \tag{BSG27}
\]
For distance at least five, the two common local
patches cannot see \(W\). In the finite-volume case,
parts cut by \(\Lambda\) and all their prescribed
raw fields are common in the two models. Apply the
same BLD bound to each exact probability. At smaller
positive distances the one-site log-odds range just
used is enough. No bound on the amplitude of a
retained-action covariance is involved.

### Summing the cancellation

For anchors at coarse distance at most \(L/2\) from
\(W\), the distance to \(\Lambda^c\) is at least \(L/2\).
Use (BSG26) for each record. For the remaining anchors
inside \(\Lambda\), use (BSG27) for the difference
between records. There are at most
\(|W|(2L+1)^3\) coarse anchors in \(\Lambda\).
For anchors outside \(\Lambda\), only the infinite
pressure difference remains; sum (BSG27) by distance
shells about \(W\).

The geometric-polynomial sum is uniform because
\(\theta\le\rho^3<1\). Since each coarse anchor owns
at most \(w_n\) hidden sites, this proves
\[
 \begin{split}
 &\left|
 \sum_{x\in\Sigma_m\cap V_\Lambda}
      [g_x^{\Lambda,\xi}(\mathcal R)
                     -g_x^{\Lambda,\xi}(\mathcal R')]
 -\sum_{x\in\Sigma_m}
      [g_x(\mathcal R)-g_x(\mathcal R')]
 \right|\\
 &\hspace{15mm}\le
 \mathfrak b_{W,L}
 :=Cw_n|W|(L+1)^3
           \theta^{(\lfloor L/2\rfloor-4)_+}
 \ \longrightarrow\ 0 .
 \end{split}
 \tag{BSG28}
\]
All constants are uniform in the compatible raw exterior,
the admissible fillings, and the real source.

Every canonical spin that changes between the records
lies in \(V_W\). Once \(L\ge1\), all bonds incident to
those spins are internal to the enlarged volume or
have the same fixed visible endpoint. Consequently
the difference of the two canonical finite energies
in (BSG24) equals the finite canonical difference in
(BSG21). Combining the identities yields
\[
 \boxed{
 \left|
 \log\frac{w_\Lambda^\xi(\mathcal R)}
                {w_\Lambda^\xi(\mathcal R')}
 -[\mathcal H_W^\Phi(\mathcal R)
             -\mathcal H_W^\Phi(\mathcal R')]
 \right|\le\mathfrak b_{W,L}.
 }
 \tag{BSG29}
\]
An individual finite pressure has a boundary contribution
that need not tend to zero. The convergent quantity here
is its difference for a fixed finite record modification.
Both localization estimates are needed to cancel the
extensive boundary contribution.

## 7. Exact DLR identification under the original law

Let \(\mu\) be any original Ising Gibbs state for the
specified coupling and bounded field, and let
\(\nu=T_*\mu\). Condition first on an outside record
\(\rho_{W^c}\) and on the original raw exterior
\(\xi_{V_\Lambda^c}\), with \(\Lambda\supset W\).
The original finite-volume DLR equation and (BSG5)
give
\[
 \nu(\mathcal R_W=a\mid
             \mathcal R_{W^c}=\rho,\sigma_{V_\Lambda^c}=\xi)
   =\frac{
      {\bf1}_{\{a\rho\in\Omega\}}w_\Lambda^\xi(a\rho)
     }{
      \sum_{b:\,b\rho\in\Omega}w_\Lambda^\xi(b\rho)
     }
 \tag{BSG30}
\]
for almost every compatible conditioning.

To see why there is no missing hidden constraint,
the outside record fixes all visible raw values in
\(V_\Lambda\setminus V_W\) and all outside time fields.
Each allowed filling \(a\) fixes the remaining visible
values. Given compatible raw \(\xi\), every assignment
of the hidden spins inside \(V_\Lambda\) completes
that whole record by (BSG5). Different record fillings
have disjoint raw fibers and are counted once. The
condition on the outside record therefore restricts
the finite raw sum exactly as in (BSG22).

By (BSG29), all pairwise log-weight ratios in (BSG30)
converge to those of \(\gamma_W^\Phi\), uniformly in
the raw exterior \(\xi\). Normalizing finite positive
weights preserves this convergence; the likelihood
ratio error is at most \(e^{\mathfrak b_{W,L}}-1\).

Now average (BSG30) over \(\xi\), still conditional on
the outside record. The left side becomes
\(\nu(\mathcal R_W=a\mid\mathcal R_{W^c})\) for every
\(L\). The uniform right-side error tends to zero.
Hence
\[
 \boxed{\qquad \nu\gamma_W^\Phi=\nu
             \quad\hbox{for every finite }W.\qquad}
 \tag{BSG31}
\]
This proof uses no rare-component estimate, original
critical boundary-screening rate, or assumption that
the unobserved exterior spins are independently sampled.
It treats those raw exterior spins by the actual
conditional average only after a uniform ratio estimate.

Since every original finite raw cylinder has positive
Gibbs probability and \(T\) is a continuous surjection
onto \(\Omega\), the topological support of \(\nu\)
is all of \(\Omega\). The specification in (BSG20)
therefore gives a continuous version on the full
admissible support, including records that have
infinite hidden components.

## 8. Uniform quasilocality and conditional truncation

Suppose two admissible exteriors of \(W\) agree in
\(N_L^\infty(W)\setminus W\), with \(L\ge2r+2\).
They permit exactly the same fillings: every hard
constraint affected by \(W\) is contained in that
collar. A soft interaction that both meets \(W\)
and sees the discrepancy has diameter greater than
\(L\). Therefore, at any common filling,
\[
 |\mathcal H_W^\Phi(a\rho)
           -\mathcal H_W^\Phi(a\rho')|
       \le2|W|\|\Phi\|_a e^{-aL}.
 \tag{BSG32}
\]
After normalization,
\[
 \left|\log
       \frac{\gamma_W^\Phi(a\mid\rho)}
            {\gamma_W^\Phi(a\mid\rho')}\right|
       \le4|W|\|\Phi\|_a e^{-aL}.
 \tag{BSG33}
\]
This is uniform continuity of a fixed finite
conditional kernel. It does not bound long-distance
correlations when a large unconditioned region lies
between two observables.

The exact and radius-\(R\) specifications have the
same admissible fillings. Their unnormalized log
tilt at a fixed outside record has absolute value
at most \(|W|t_R\), by (BSG17). The bounded-range
variance argument used in BRM then gives
\[
 \boxed{
 \begin{split}
 D(\gamma_W^\Phi(\cdot\mid\rho)
               \Vert\gamma_W^{(R)}(\cdot\mid\rho)),
 \quad
 D(\gamma_W^{(R)}(\cdot\mid\rho)
               \Vert\gamma_W^\Phi(\cdot\mid\rho))
       &\le \frac12|W|^2t_R^2,\\
 D_{\rm sym}(\gamma_W^\Phi(\cdot\mid\rho),
                    \gamma_W^{(R)}(\cdot\mid\rho))
       &\le |W|^2t_R^2 .
 \end{split}}
 \tag{BSG34}
\]
Both inequalities hold for every extendible record
exterior, independently of its probability under
the actual state.

The same uniform bounds give, for a common initial
record law and the same predictable policy kernel
on identical recorded histories,
\[
 \begin{split}
 D(\mathbf P_N\Vert\mathbf Q_N)
     &\le\frac12\sum_{i=1}^N
                   \mathbb E_{\mathbf P_N}
                          [|W_i|^2t_{R_i}^2],\\
 D(\mathbf Q_N\Vert\mathbf P_N)
     &\le\frac12\sum_{i=1}^N
                   \mathbb E_{\mathbf Q_N}
                          [|W_i|^2t_{R_i}^2].
 \end{split}
 \tag{BSG35}
\]
Here the exact transition is the record heat bath
\(\gamma_{W_i}^\Phi\) and the approximate transition
is \(\gamma_{W_i}^{(R_i)}\). Selection factors cancel
at the same history; (BSG34) holds at its actual
record boundary in both directions. At fixed \(R\)
all approximate kernels belong to one global
finite-range specification. Variable radii still
give the displayed finite-path comparison.

The conditional and path estimates alone do not
identify the stationary law of an arbitrary fixed
truncation with the original critical state.
Section 12 separately proves a qualitative
radius-to-infinity statement using the exact Gibbs
correspondence and the known zero-source uniqueness
theorem.

## 9. A rectangular-fiber Gibbs lifting identity

Let \(F_{\mathcal R}\) keep the visible raw spins and
fill all sites in \(H(\mathcal R)\) independently and
fairly. This is a normalized product kernel even
when \(H(\mathcal R)\) is infinite, and
\(T_*F_{\mathcal R}=\delta_{\mathcal R}\) by (BSG5).

The following construction applies to \(\Phi\) or
to any of its truncations. For each soft record
interaction \(\Phi_A\), use the raw-spin potential
\(\Phi_A\circ T\), with permitted support
\(N_{d_T}^\infty(A)\). Add the local entropy term
\[
 -w_n\log2\ {\bf1}_{\{v_z(T\sigma)=\infty\}}
                    \quad\hbox{at each coarse }z.
 \tag{BSG36}
\]
Call the resulting raw interaction \(\Xi\).
There are no hard constraints in this raw action:
every raw configuration already maps into \(\Omega\).

The norm transformation is explicit:
\[
 \boxed{
 \|\Xi\|_a
 \le (2d_T+1)^3 e^{2ad_T}
                     \bigl(\|\Phi\|_a+w_n\log2\bigr).
 }
 \tag{BSG37}
\]
A composed support meeting raw block \(z\) comes from
a record support meeting \(N_{d_T}(z)\). Sum over
that finite set and use the increase of at most
\(2d_T\) in its diameter. The same argument proves
\[
 \|\Xi-\Xi^{(R)}\|_a
       \le(2d_T+1)^3e^{2ad_T}t_R.
 \tag{BSG38}
\]
Thus the exact fair-hidden lift has a uniformly
summable ordinary raw-spin interaction. At fixed
\(R\), its reference lift has a finite-range
ordinary raw-spin interaction.

### Forward Gibbs implication

Suppose \(\nu\) is Gibbs for \((\Phi,\Omega)\) and
put \(\bar\mu=\nu F\). Take a finite raw ownership
window \(\Lambda\), and let \(V=N_{d_T}(\Lambda)\)
in coarse coordinates. The record outside \(V\)
is determined by the raw spins outside \(\Lambda\).

Condition on that raw exterior. The record conditional
inside \(V\) has its Gibbs weight
\(\exp\mathcal H_V^\Phi\), multiplied by compatibility
with the raw pins in \(V\setminus\Lambda\). Fair
hidden pins there contribute
\(2^{-|H\cap(V_V\setminus V_\Lambda)|}\).
For a specified raw filling inside \(\Lambda\),
its fair hidden probability contributes
\(2^{-|H\cap V_\Lambda|}\).
The full raw filling has exactly one compatible
record, namely \(T\sigma\). Thus its conditional
weight is proportional to
\[
 \exp\{\mathcal H_V^\Phi(T\sigma)\}
                         2^{-|H(T\sigma)\cap V_V|}.
 \tag{BSG39}
\]
Raw variables farther outside \(V\) have the same
conditional product law for every candidate record
filling, and cancel. This statement can equivalently
be checked first with finite outside cylinders and
then extended by the product-kernel disintegration;
no positive probability is assigned to one infinite
raw configuration.

The finite-change differences in (BSG39) are exactly
those of \(\Xi\). Record terms that do not actually
depend on the changed raw spins contribute a common
constant. Therefore \(\bar\mu\) is Gibbs for \(\Xi\).

### Reverse Gibbs implication

Conversely, let \(\bar\mu\) be Gibbs for \(\Xi\) and
set \(\nu=T_*\bar\mu\). Flipping any finite set of
currently hidden raw spins leaves \(T\sigma\) and
the erasure count unchanged. Its \(\Xi\) action
difference is zero. The finite conditional Gibbs
equation therefore gives independent fair spins
on that set, also after conditioning on the whole
record. Testing all finite sets proves
\[
 \bar\mu(d\sigma)=\nu(d\mathcal R)
                              F_{\mathcal R}(d\sigma).
 \tag{BSG40}
\]

To recover the record conditional weights, fix an
outside record of a finite \(W\). The raw hidden
spins outside \(V_W\) are now fair and their law
depends only on that outside record, not on its
filling inside \(W\). For any common compatible
raw exterior, apply the \(\Xi\) finite-volume DLR
equation and restrict to the prescribed outside
record. The raw fiber of an allowed filling \(a\)
has \(2^{|H(a\rho)\cap V_W|}\) completions.

Between two such fillings, the raw action ratio
is the record action ratio minus
\(\log2\) times the change of hidden volume in
\(V_W\). Summing over the fiber cancels that
entropy term exactly. The conditional record
ratio is consequently the ratio in (BSG20),
independently of the compatible exterior raw
hidden values. Averaging them preserves it.
Thus \(\nu\) is Gibbs for \((\Phi,\Omega)\).

The result is the affine correspondence
\[
 \boxed{
 \mathcal G(\Phi,\Omega)
   \ \underset{T_*}{\stackrel{\,F\,}{\rightleftarrows}}\
                   \mathcal G(\Xi,\mathcal A^{\mathbb Z^3}).
 }
 \tag{BSG41}
\]
This correspondence concerns the fair-hidden lift.
That lift is a different spin law from the original
Ising reconstruction.

## 10. Autonomous existence and exact physical reconstruction

The raw interaction \(\Xi\), and each \(\Xi^{(R)}\),
is defined directly from finite patch probabilities,
the global finite local map, and a summable radius
telescope. No unknown record marginal occurs in
their definitions.

Their Gibbs states can be obtained autonomously:
choose an arbitrary fixed raw boundary, form the
ordinary finite-volume Gibbs distributions for
this interaction, and take a weakly convergent
subsequence along growing boxes. The finite raw
alphabet gives compactness. Summable tails make
each finite conditional kernel continuous, so
its DLR equations pass to the weak limit.
Equation (BSG41) then supplies record Gibbs states
for the exact or truncated specification.

This argument defines and proves existence of
the states. It supplies no efficient sample from
them, no finite mixing-time bound, and no uniqueness
or boundary-independent selection.

For the actual original state there is an exact
global decoder beyond the finite-component
representation. Given any admissible record,
keep its visible values and put the ordinary
original pair interaction on its induced hidden
separator \(H(\mathcal R)\). The inherited
arbitrary-field mass estimate gives a unique
infinite hidden Gibbs kernel \(K_{\mathcal R}\),
including for infinite hidden components.

For example, on any fixed finite requested hidden
set, the sequential raw-prefix bound compares two
far-boundary finite-volume laws through common
interior patches. The conditional one-site
probability differences tend to zero uniformly.
The finite chain rule or a sequential coupling
then gives a unique finite-set limit, consistent
over requested sets. This is exactly the infinite
hidden-kernel convention already used in BLD.

Under an original Gibbs state, conditioning on
the record leaves every finite hidden raw fiber
unrestricted by (BSG5). Its finite hidden
conditional equations are therefore the ordinary
original pair DLR equations. Uniqueness of that
hidden kernel proves
\[
 \boxed{\qquad
       \mu(d\sigma)=\nu(d\mathcal R)
                              K_{\mathcal R}(d\sigma),
       \qquad \nu\in\mathcal G(\Phi,\Omega).
       \qquad}
 \tag{BSG42}
\]
This assertion does not require that the hidden
components be finite. It retains the actual
strong record Gibbs state selected by the
original \(\mu\). The converse is proved next.

## 11. Converse physical reconstruction and exact correspondence

Let \(\nu\) now be an arbitrary Gibbs state for
\((\Phi,\Omega)\), and define \(\mu_\nu=\nu K\).
This section proves that \(\mu_\nu\) is an original
Ising Gibbs state. It uses the same specified
couplings and bounded real field as the action.

Fix a finite set \(U\) of original spins, let
\(A\) be its finite set of ownership blocks,
and choose a coarse record window
\[
 W\supset N_{d_T}^\infty(A).
\]
Write \(P_U\) for the original Ising heat bath in
\(U\). By the coding radius, changing the raw
spins in \(U\) changes no record entry outside
\(W\).

For an extendible outside record \(\rho_{W^c}\),
put
\[
 M_\rho^W
   :=\sum_{a:\,a\rho\in\Omega}
           \gamma_W^\Phi(a\mid\rho)K_{a\rho}.
 \tag{BSG43}
\]
The Gibbs equation for \(\nu\) shows that these
are the conditional full-spin measures in
\(\mu_\nu\) given the outside record. It suffices
to prove \(M_\rho^W P_U=M_\rho^W\) for every
extendible \(\rho\).

Take \(\Lambda_L=N_L^\infty(W)\) and any raw
exterior \(\xi\) compatible with \(\rho\).
For example the visible values from \(\rho\)
and plus at its hidden sites give one. Define
the finite original Ising measure, extended
by its fixed exterior, conditioned on the
outside-record constraint:
\[
 M_{L,\rho,\xi}
   :=\mu_{V_{\Lambda_L}}^{\xi,h}
           \bigl(\,\cdot\mid
                 T\sigma|_{W^c}=\rho\,\bigr).
 \tag{BSG44}
\]
This conditional event has positive finite-volume
probability. Every admissible filling of \(W\)
has a nonempty unrestricted raw fiber inside
the finite volume by (BSG5).

Its exact record weights are the normalized
\(w_{\Lambda_L}^\xi(a\rho)\) of (BSG22).
Its conditional hidden law at that record is
the finite ordinary pair kernel
\(K_{a\rho,\Lambda_L}^{\xi}\). By (BSG29), the
record weights converge uniformly in \(\xi\)
and \(a\) to \(\gamma_W^\Phi(a\mid\rho)\).
For a fixed finite original spin set \(F\),
the hidden kernels satisfy
\[
 \sup_{\substack{a:\,a\rho\in\Omega\\
                 \xi\ {\rm compatible}}}
 \left\|
 K_{a\rho,\Lambda_L}^{\xi}|_F
                       -K_{a\rho}|_F
 \right\|_{\rm TV}\longrightarrow0.
 \tag{BSG45}
\]
For a direct bound, choose a common patch radius
\(q_L\to\infty\) about \(F\) whose patches and
adjacent pins lie in \(V_{\Lambda_L}\). At every
finite raw prefix of its hidden output spins,
the finite and infinite probabilities are
within \(e_{q_L}\) in log odds of the same
patch probability. Their Bernoulli probability
difference is at most \(e_{q_L}/2\). A sequential
coupling bounds (BSG45) by
\(|F|e_{q_L}/2\), capped at one. Visible outputs
are identical. The estimate is uniform in the
record and raw boundary.

Combining the finite record decomposition with
(BSG29) and (BSG45) gives the local convergence
\[
 M_{L,\rho,\xi}|_F\longrightarrow M_\rho^W|_F,
 \tag{BSG46}
\]
uniformly in compatible \(\xi\). One explicit
upper bound on the total variation error is
\(e^{\mathfrak b_{W,L}}-1+|F|e_{q_L}/2\).

Crucially, the constraint in (BSG44) is
measurable with respect to the raw spins
outside \(U\), since \(W\) contains its whole
coding cone. Conditioning an original Gibbs
measure on that constraint therefore leaves
its \(U\) conditional kernel unchanged:
\[
 M_{L,\rho,\xi}P_U=M_{L,\rho,\xi}
              \qquad(U\subset V_{\Lambda_L}).
 \tag{BSG47}
\]
For a bounded local function \(f\), \(P_Uf\)
is again a bounded local function, because
the original interaction is nearest-neighbor.
Pass (BSG47) to (BSG46). This yields
\(M_\rho^W P_U=M_\rho^W\). Finally average
\(\rho\) under the outside-record marginal
of \(\nu\):
\[
 \boxed{\qquad
             \mu_\nu P_U=\mu_\nu
                  \quad\hbox{for every finite raw }U.
             \qquad}
 \tag{BSG48}
\]
The limit argument uses only ordinary finite
conditional measures and their local limits;
it does not take ratios of probabilities of
infinite raw configurations.

Since every \(K_{\mathcal R}\) is supported
on the exact fiber, \(T_*(\nu K)=\nu\).
Equation (BSG42) gives the reverse identity
\((T_*\mu)K=\mu\) for every original Gibbs
state. Thus the physical correspondence is
\[
 \boxed{
 \mathcal G_{\rm Ising}(\beta_c,h)
   \ \underset{K}{\stackrel{\,T_*\,}{\rightleftarrows}}\
                         \mathcal G(\Phi,\Omega).
 }
 \tag{BSG49}
\]
It is affine and one-to-one. Combined with
(BSG41), it also identifies the Gibbs states
of the fair-hidden lift. No spurious exact
record phases are introduced by the pressure
representation. This statement does not assert
uniqueness for arbitrary bounded fields.

## 12. Truncation limits and the zero-source critical corollary

First fix \(n,r\), all chart parameters, the
public phase, and the bounded field \(h\).
Let \(R_j\to\infty\) and choose arbitrary states
\(\nu_j\in\mathcal G(\Phi^{(R_j)},\Omega)\).
Every weak cluster point \(\nu\) is an exact
record Gibbs state:
\[
 \nu_j\Rightarrow\nu\ \hbox{along a subsequence}
       \quad\Longrightarrow\quad
                  \nu\in\mathcal G(\Phi,\Omega).
 \tag{BSG50}
\]
Indeed \(\Omega\) is compact. For each finite
\(W\), (BSG34) and Pinsker give uniform
convergence of \(\gamma_W^{(R_j)}\) to
\(\gamma_W^\Phi\). The latter sends bounded
local functions to continuous functions on
\(\Omega\), by (BSG32)--(BSG33) and the local
hard constraints. Passing
\(\nu_j f=\nu_j\gamma_W^{(R_j)}f\) to the limit
proves the DLR equation for \(\nu\).

The physical decoder is a Feller kernel:
for every bounded local raw function \(f\),
\(\mathcal R\mapsto K_{\mathcal R}(f)\) is
continuous on \(\Omega\). To prove this,
replace its finite hidden output by the
BLD normalized radius-\(L\) decoder. This
uses only finitely many record entries.
For output support \(F\), a sequential
coupling has uniform error at most
\(|F|e_L/4\), capped at one, since each
exact/patch log-odds difference is at most
\(e_L\). Hence \(K(f)\) is a uniform limit
of local functions. The fair-hidden kernel
\(F\) is local on each finite output already.

It follows from (BSG49)--(BSG50) that
\[
 \begin{split}
 \nu_j\Rightarrow\nu
       &\ \Longrightarrow\
        \nu_jK\Rightarrow\nu K
                      \in\mathcal G_{\rm Ising}(\beta_c,h),\\
 \nu_jF\Rightarrow\nu F
       &\in\mathcal G(\Xi).
 \end{split}
 \tag{BSG51}
\]
Equivalently, every weak cluster point of
Gibbs states of the raw interactions
\(\Xi^{(R_j)}\) belongs to \(\mathcal G(\Xi)\);
this also follows directly from (BSG38).
These are statements at a fixed retained
geometry. They do not select a phase when
the original model has more than one.

### The known uniqueness input at the actual critical model

For the zero-field nearest-neighbor Ising
model on \(\mathbb Z^3\), the original Gibbs
state at \(\beta_c\) is unique. The imported
source is Aizenman, Duminil-Copin and
Sidoravicius, *Random Currents and Continuity
of Ising Model's Spontaneous Magnetization*,
[arXiv:1311.1937v3](https://arxiv.org/abs/1311.1937v3),
Theorem 1.2 and Corollaries 1.4--1.5,
published in *Communications in Mathematical
Physics* 334 (2015),
[DOI:10.1007/s00220-014-2093-y](https://doi.org/10.1007/s00220-014-2093-y).
The theorem explicitly gives uniqueness;
the corollaries cover the reflection-positive
nearest-neighbor model in dimension three.
This is an external theorem, not a new
critical uniqueness proof here.

Write that state as \(\mu_c\), and keep the
geometry and phase fixed as above. The exact
correspondences now give
\[
 \boxed{
 \begin{split}
 \mathcal G(\Phi,\Omega)
       &=\{\nu_c\},\qquad \nu_c=T_*\mu_c,\\
 \mathcal G(\Xi)&=\{\nu_cF\},\\
 \nu_R\in\mathcal G(\Phi^{(R)},\Omega),\
 R\to\infty
       &\ \Longrightarrow\
       \nu_R\Rightarrow\nu_c,\quad
       \nu_RK\Rightarrow\mu_c,\quad
       \nu_RF\Rightarrow\nu_cF .
 \end{split}}
 \tag{BSG52}
\]
The conclusion holds for every choice of a
Gibbs state at each truncation radius, because
every subsequential limit must be the same
unique exact state. The raw truncated-lift
states obey the corresponding conclusion
through (BSG41).

No uniqueness is asserted for a fixed finite
truncation radius. There is no convergence
rate, no mixing-time estimate, and no
uniformity as \(n\), the stopping radius or
the chart parameters change. The uniqueness
input in this subsection is restricted to
the actual zero-field critical nearest-neighbor
\(\mathbb Z^3\) model; the preceding general
bounded-field correspondences remain separate.

## 13. Boundary and state-selection scope

There are three different boundaries in the
construction, and each has been specified.

* The canonical patch uses a free boundary only
  for its unpinned future-hidden graph. Visible
  values, canonical earlier pins and the full
  source are retained.
* The finite pressure comparison (BSG22) uses
  an ordinary raw exterior. Its possibly large
  boundary pressure cancels only in the
  finite-modification ratio (BSG29).
* The global record conditional (BSG20) fixes an
  outside timed record. It includes every soft
  interaction and hard constraint meeting the
  conditional window.

The finite BRM protocol suppresses certificate
centers near its own raw boundary. It agrees
with the global map sufficiently far inside,
but its finite law is not by definition the
record conditional in (BSG20). The present proof
does not identify these two boundary conventions
or omit their crossing terms.

The fixed original critical record is now the
unique Gibbs state of its explicit exact action,
using the cited zero-source uniqueness theorem
and the physical correspondence. Its arbitrary
truncation states converge locally at fixed
geometry as in (BSG52). The interaction bounds
give no quantitative rate for that equilibrium
convergence and do not control critical
sensitivity when the retained scale changes.
For general bounded fields, the exact action
inherits precisely the original model's Gibbs
state choices through (BSG49).

The exponentially small remainder in (BSG18)
is a diameter norm. It is not a small norm of
the strong core, an exponential-in-cardinality
polymer estimate, a Walsh coefficient norm,
or a contraction after a new scale decimation.
The retained interiors and the genuine local
stopping constraints still carry the critical
problem.

## 14. Derivation sources and advance

* [balaban-stationary-cover.md](balaban-stationary-cover.md),
  BSC6--BSC9: the global finite-round map, local timed
  constraints and deterministic input radius.
* [balaban-stopping-action.md](balaban-stopping-action.md),
  BSA7--BSA14: complete finite pushforward counting
  and the earlier finite-component action ratios.
* [balaban-interface-locality.md](balaban-interface-locality.md),
  BIL12--BIL19 and BIL31--BIL32: radius telescoping
  and diameter-norm localization for fixed hidden sets.
* [balaban-local-decoder.md](balaban-local-decoder.md),
  BLD3--BLD9: finite and infinite original hidden
  kernels, raw-prefix patches and arbitrary-field
  log-odds localization.
* [balaban-reference-measure.md](balaban-reference-measure.md),
  BRM7--BRM15 and BRM23: canonical prefix pressure,
  bounded-range entropy and the finite fair-hidden lift.
* [balaban-local-correction.md](balaban-local-correction.md),
  BLC31--BLC34: uniform conditional entropy and
  the common-policy path chain rule.
* Aizenman, Duminil-Copin and Sidoravicius,
  [arXiv:1311.1937v3](https://arxiv.org/abs/1311.1937v3),
  Theorem 1.2 (PDF p.6), Corollaries 1.4--1.5
  (PDF pp.8--9): the external uniqueness input
  for the original zero-field critical
  nearest-neighbor \(\mathbb Z^3\) Gibbs state.

The global changing-mask action, uniform boundary
pressure cancellation, all-admissible-record DLR
specification, exact physical and fair-hidden Gibbs
correspondences, coherent infinite-volume reference
interaction, and fixed-geometry truncation limits
are derived here. They close the infinite Gibbs/action
representation issue at this retained-variable scale.
They do not prove a critical RG contraction, the
non-Gaussian amplitude, or the complete conformal
scaling-limit statement.
