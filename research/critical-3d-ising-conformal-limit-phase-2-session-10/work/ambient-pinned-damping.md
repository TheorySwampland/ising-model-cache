# An ambient monotone damping invariant and a local plaquette payment

Date: 2026-10-29 (America/Los_Angeles). Read baseline:
`main@e476d31912218c7b6f626411a95fdb46ad755a39`.
The complete unit ENTRY, repository guide and relevant NG, PD and CM
notes were read. This is new exploration, not an independent review
of the fixed-pair PSD input explicitly inherited in NG. No old checker
or spin enumeration was rerun. Other research units were read-only.

## 1. What transfers to an arbitrary ambient graph

[PD](pinned-damping-transfer.md) gives a positive pinned remainder
on an isolated open cube and exact separator rules. Its pendant
example also shows why a diagonal Loewner lower bound for that
remainder cannot simply be copied into a larger graph. This note
retains that obstruction and finds a different quantity which really
is monotone under arbitrary ferromagnetic ambient additions.

For a finite zero-field pair-ferromagnet on n spins, let G be its
spin covariance, P its inverse, and

\[
 \widehat Z=2^{-n}\sum_\sigma
       \exp\!\left(\sum_{e=uv}J_e\sigma_u\sigma_v\right),
 \qquad
 \boxed{\quad \Psi=-\log\det G-2\log\widehat Z.\quad}
 \tag{AP1}
\]

All logarithms are natural. The normalization makes isolated spins
contribute zero. The exact NG precision equation implies

\[
 \boxed{\quad
 \partial_{J_{uv}}\Psi=\operatorname{tr}(P R^{uv})\ge0.
 \quad}
 \tag{AP2}
\]

Thus Psi is additive on independent components, nonnegative, and
monotone under adding edges or increasing their ferromagnetic
couplings. The matrix R itself has no such lower comparison.
For every finite original side-L cube, L at least two, and even
after arbitrary finite zero-field ferromagnetic ambient additions,

\[
 \boxed{\quad
 \Psi_H>\frac1{20}\left\lfloor\frac L2\right\rfloor^3,
 \qquad \tanh\beta\ge\frac{2043}{10000}.
 \quad}
 \tag{AP3}
\]

The new exact primitive is `Psi_cube>1/20`, calculated only from
the saved PG eight-spin moments and partition counts. Monotonicity
then allows deletion to disjoint two-cubes. No separator between
those cubes is required in the original graph. For the sequence of
original free boxes, AP3 implies

\[
              \liminf_{L\to\infty}\frac{\Psi_{H_L}}{L^3}
                    \ge\frac1{160}.
 \tag{AP4}
\]

There is also a local, same-law payment. On any degree-at-most-six
ferromagnet with all edges at most `atanh(1/4)`, if an edge uv has
an alternate three-edge original plaquette path, whose three
couplings are at least `atanh(2043/10000)`, then

\[
 \boxed{\quad
 R^{uv}_{xx}>\frac1{100000},\qquad
 \operatorname{tr}(P R^{uv})>\frac1{100000}
 \quad}
 \tag{AP5}
\]

at either appropriate interior corner x of the plaquette. The
queried edge uv may have any coupling between zero and the upper
endpoint. Arbitrary other ambient connections are permitted within
the stated degree and coupling bounds.

These are actual covariance-normalized damping estimates. They do
not establish an embedded matrix floor for R, a volume-order trace
of `P R P` in the physical Euclidean coordinates, or a lower bound
in the boundary-sensitive modes required by CM. Sections 3 and 6
identify exactly the finite precision correction paid by Psi. The
original conformal-limit proposition and all-scale Binder floor
remain open.

## 2. Exact derivative and the new monotone quantity

Use the notation of NG and PD for distinct pins u,v:

\[
 E=(e_u\ e_v),\quad g=G_{uv},\quad C=GE,
 \quad Q=E^TGE=\begin{pmatrix}1&g\\g&1\end{pmatrix},
\]
\[
 B(g)=\frac1{1-g^2}
       \begin{pmatrix}-2g&1+g^2\\1+g^2&-2g\end{pmatrix}.
 \tag{AP6}
\]

The inherited fixed-pair theorem, at exactly NG's stated scope,
gives the positive remainder

\[
 R=K-2gCQ^{-1}C^T
   =\frac{1-g^2}{2}(C^{+-}-C^{++})\succeq0,
 \qquad RE=0.
 \tag{AP7}
\]

Here `K_xy=-kappa_4(sigma_x,sigma_y,sigma_u,sigma_v)`, and the two
C matrices are the actual conditional covariances with the indicated
pin records. NG's exact differential identity is

\[
 \partial_{J_{uv}}P=-E B(g)E^T+P R P.
 \tag{AP8}
\]

Every finite law has full support, hence G and P are positive
definite. Taking the trace against G yields

\[
 \begin{split}
 \partial_{J_{uv}}\log\det P
   &=-\operatorname{tr}(Q B(g))+\operatorname{tr}(P R)\\
   &=2g+\operatorname{tr}(P R).
 \end{split}
 \tag{AP9}
\]

The two-by-two multiplication gives `tr(Q B)=-2g`. Since
`partial_J log Zhat=g`, subtracting twice this last derivative
proves AP2. The positivity is the trace of the PSD matrix
`P^(1/2) R P^(1/2)`.

Start from zero couplings, where G is the identity and Zhat is one.
For every nondecreasing finite coupling path from zero to J,

\[
 \boxed{\quad
 \Psi(J)=\int\sum_e\dot J_e(s)
                   \operatorname{tr}(P_s R_s^e)\,ds\ge0.
 \quad}
 \tag{AP10}
\]

The integral is path independent because it is the derivative of
the explicit scalar AP1. It follows in particular that

\[
                         \det G\,\widehat Z^{\,2}\le1.
 \tag{AP11}
\]

This is a determinant statement, not a Gaussian domination or an
entropy identity for the spin law. Calling it a covariance determinant
deficit keeps its exact meaning visible.

Disconnected components give block-diagonal G and factorized Zhat,
so their Psi values add. Adding isolated vertices changes neither
side. Consequently any finite ferromagnetic subgraph, with couplings
no larger than the corresponding ambient ones, supplies a lower
bound for the ambient Psi. This monotonicity is precisely the step
that was unavailable for an embedded lower matrix bound on R.

There is also exact additivity at one-vertex joins. If zero-field
pieces meet only at a single articulation spin, their normalized
partition functions multiply. The covariance block identity from
PD19, or a Schur determinant at the articulation spin of variance
one, gives the corresponding product of covariance determinants.
Hence Psi adds over such pieces as well. Attaching a tree therefore
leaves Psi unchanged, consistently with the exact precision
localization and pendant null direction in PD.

## 3. One finite edge update: the exact unpaid precision determinant

This interpretation does not involve a differential approximation.
Increase one edge by `delta J>=0`, and write

\[
 t=\tanh(\delta J),\qquad \tau=\frac{t}{1+tg}.
\]

Let H be the exact-initial-correlation repeated-mark precision of
NG15/PD6. The binary-tilt identity gives

\[
 H^{-1}=G+\tau C B(g)C^T,\qquad
 G_{\rm new}=H^{-1}-\tau R.
 \tag{AP12}
\]

The matrix `H-P` is supported on the two endpoint coordinates. By
`RE=0`,

\[
                  HR=PR,\qquad HRH=PRP.
 \tag{AP13}
\]

The two nontrivial eigenvalues of the relative covariance update
`G^(-1/2) H^(-1) G^(-1/2)` are
`(1+t)/(1+tg)` and `(1-t)/(1+tg)`. Thus

\[
 \frac{\det H}{\det P}=\frac{(1+tg)^2}{1-t^2}
   =\left(\frac{\widehat Z_{\rm new}}{\widehat Z}\right)^2.
 \tag{AP14}
\]

The second equality is the exact partition tilt
`Zhat_new/Zhat=cosh(delta J)(1+tg)`. Therefore the change of Psi
is exactly the determinant gain of the actual precision over H:

\[
 \boxed{\quad
 \Psi_{\rm new}-\Psi
  =\log\det P_{\rm new}-\log\det H
  =-\log\det(I-\tau R^{1/2}P R^{1/2}).
 \quad}
 \tag{AP15}
\]

The matrix in the last determinant is positive definite by AP12.
For `X=R^(1/2)P R^(1/2)>=0`, every eigenvalue of `tau X` lies
in `[0,1)`. The elementary scalar inequalities
`z/(1-z)>=-log(1-z)>=z` then give, with `W_edge=P_new-H`,

\[
 \boxed{\quad
 P_{\rm new}\succeq H+\tau P R P,\qquad
 \operatorname{tr}(H^{-1}W_{\rm edge})
       \ge\Psi_{\rm new}-\Psi
       \ge\tau\operatorname{tr}(P R).
 \quad}
 \tag{AP16}
\]

The first inequality is the positive inverse expansion in AP12.
The first trace equals `tr[tau X(I-tau X)^(-1)]`. These formulas
show which precision correction is being measured. A positive
Psi payment is a paid *relative* correction to the repeated-mark
matrix for that actual edge update; it is not a guessed diagonal
matrix on an isolated patch.

## 4. Local paths give an ambient pinned diagonal gap

Assume the physical graph has degree at most six and every coupling
is at most `b=atanh(1/4)`. For selected path edges assume a lower
bound `a=atanh(2043/10000)`. Define

\[
 p=\frac1{1+e^{12b}}=\frac{729}{16354},\qquad
 v_*=4p(1-p),\qquad
 \rho=\frac{\sinh(2a)}{\cosh(10b)+\cosh(2a)}.
 \tag{AP17}
\]

These constants are independent of the ambient volume. The exact
rational forms used by the checker are

\[
 v_* =\frac{11390625}{66863329},\qquad
 \rho=\frac{15514031250000}{274918681854631}
        \simeq0.05643134597.
 \tag{AP18}
\]

### A pinned path covariance bound

Fix any prescribed spins outside an induced path
`x_0,...,x_ell` with positive edges at least a. Conditional on all
other spins, the path is a one-dimensional ferromagnet with endpoint
fields of absolute value at most `5b` and interior fields at most
`4b`. Summing a suffix sends a field of absolute value at most b
across its first bond. Hence the forward conditional regression is

\[
 E(\sigma_{x_i}\mid\sigma_{x_{i-1}})
       =a_i+b_i\sigma_{x_{i-1}},
 \qquad
 b_i=\frac{\sinh(2J_i)}{\cosh(2H_i)+\cosh(2J_i)}\ge\rho,
 \tag{AP19}
\]

where `|H_i|<=5b`. The marginal field at the first endpoint is at
most `6b`, so its variance is at least v_*. Iterating the conditional
regressions gives the endpoint covariance lower bound

\[
                \operatorname{Cov}_{\rm path}
                    (\sigma_{x_0},\sigma_{x_\ell})
                       \ge v_*\rho^\ell.
 \tag{AP20}
\]

This also lower-bounds the covariance in the actual ambient law,
including a law with a spin outside the path pinned. To see it,
condition on all the other ambient spins. The two conditional means
are increasing functions of those signs by ferromagnetism. Their
covariance under the marginal pinned law is nonnegative by FKG.
The law of total covariance therefore bounds the ambient covariance
below by the mean of the path conditional covariances. AP20 holds
for each sign record, so it survives this averaging. No comparison
of arbitrary-field covariance matrices in Loewner order is used.

An induced path avoids the issue of unaccounted chords. The length
one and two paths inside the original plaquette below are induced
automatically. The argument also applies to any pair of specified
induced paths of the declared lengths and coupling bounds.

### Application to the actual remainder

For an unpinned x put `A=G_xu`, `B=G_xv`. The exact PD diagonal
identity is

\[
 R^{uv}_{xx}
    =\frac{2(A-gB)(B-gA)}{1-g^2}.
 \tag{AP21}
\]

Global spin flip identifies the two factors as

\[
 A-gB=\operatorname{Cov}(\sigma_x,\sigma_u\mid\sigma_v=+1),
 \qquad
 B-gA=\operatorname{Cov}(\sigma_x,\sigma_v\mid\sigma_u=+1).
 \tag{AP22}
\]

Suppose x has an induced path of length ell_1 to u avoiding v,
and an induced path of length ell_2 to v avoiding u, with all their
bonds at least a. They need not be disjoint from each other. AP20
applied separately to the two pinned laws gives

\[
 \boxed{\quad
 R^{uv}_{xx}\ge2v_*^2\rho^{\ell_1+\ell_2}.
 \quad}
 \tag{AP23}
\]

The denominator `1-g^2<=1` was safely dropped. A plaquette
`u-x-y-v-u` supplies lengths one and two using only its three
alternate edges. The rational calculation proves

\[
 \kappa_*:=2v_*^2\rho^3
  =\frac{968944919839903364172711968421936035156250000000000000}
          {92894232271373110901742092946964690326026214330742318445431}
  >\frac1{100000}.
 \tag{AP24}
\]

Its decimal is about `0.00001043062520`. The coefficient is
deliberately uniform over all permitted external connections and
signs; it is much smaller than PD's isolated-cube matrix gap.

Finally, let `B_R=G^(-1/2) R G^(-1/2)>=0` and
`z_x=G^(1/2)e_x`. Since `G_xx=1`, z_x is a unit vector and

\[
 R_{xx}=z_x^T B_R z_x
       \le\operatorname{tr}B_R=\operatorname{tr}(P R).
 \tag{AP25}
\]

This proves AP5. It explicitly explains the covariance normalization
in the trace. Replacing this trace by `tr(P R P)` would require
additional control and is not done here.

## 5. An executed volume-order primitive

The monotone quantity can first be understood on exactly solvable
graphs. On a tree, `det G=product_e(1-t_e^2)` and
`Zhat=product_e cosh J_e`, so Psi is zero. Both formulas follow
by successively conditioning a leaf; no limiting statement is used.

For a homogeneous cycle with m at least three vertices and
`t=tanh beta`, its distance-d covariance is
`G_d=(t^d+t^(m-d))/(1+t^m)`. The cyclic tridiagonal matrix
`Q=[(1+t^2)I-t A_cycle]/(1-t^2)` obeys
`QG=(1-t^m)/(1+t^m) I`. Its determinant is
`(1-t^m)^2/(1-t^2)^m`, by the m-th roots of unity. Consequently

\[
 \det G=\frac{(1-t^2)^m(1-t^m)^{m-2}}{(1+t^m)^m},
 \qquad \widehat Z=(\cosh\beta)^m(1+t^m),
\]
\[
 \boxed{\qquad
 \Psi_{C_m}=2(m-2)\operatorname{atanh}(t^m).
 \qquad}
 \tag{AP26}
\]

In particular one original square contributes `4 atanh(t^4)`.
Disjoint square subgraphs already give an ambient extensive lower
bound. The saved eight-spin cube data provide a stronger primitive
without another state enumeration.

Let `t_0=2043/10000`, and let `g_0,...,g_3` be the saved PG cube
two-point correlations by Hamming distance at t_0. Its four covariance
eigenvalues and multiplicities are

\[
 \begin{array}{c|c}
 \text{eigenvalue}&\text{multiplicity}\\\hline
 1+3g_1+3g_2+g_3&1\\
 1+g_1-g_2-g_3&3\\
 1-g_1-g_2+g_3&3\\
 1-3g_1+3g_2-g_3&1.
 \end{array}
 \tag{AP27}
\]

All are strictly positive. The saved disagreement counts are

\[
 (a_0,\ldots,a_{12})
 =(2,0,0,16,30,48,64,48,30,16,0,0,2).
\]

With `q=(1-t_0)/(1+t_0)`, the normalized partition function is

\[
                  \widehat Z_2
                    =\frac{\sum_{k=0}^{12}a_k q^k}{256q^6}.
 \tag{AP28}
\]

Every quantity in AP27--AP28 is rational. The new checker reads
the saved PG record, forms
`r=det G_2 * Zhat_2^2`, and proves exactly

\[
 0<r<\frac{39}{41},\qquad
 -\log r\ge\frac{2(1-r)}{1+r}>\frac1{20}.
 \tag{AP29}
\]

The logarithm lower bound follows from
`-log r=2 atanh((1-r)/(1+r))`. The decimal values
`r=0.9503301641...` and `Psi_2=0.0509458136...` are orientation
only; the rational comparison with `39/41` is the acceptance test.

Tile an original side-L box by `floor(L/2)^3` vertex-disjoint
two-cubes. Delete all edges except the twelve edges of each retained
cube, and reduce their couplings to `atanh(t_0)` if necessary.
All unused sites are isolated. Additivity and AP2 give
`Psi_H>=floor(L/2)^3 Psi_2(t_0)`, proving AP3. Extra ambient
vertices and edges can be deleted in the same comparison.

This last transfer does **not** require the degree-six upper bound
or the upper coupling endpoint from Section 4. It needs only finite
zero-field ferromagnetic ambient couplings and the specified cube
subgraphs with bonds at least the lower endpoint. The different
hypotheses of the local derivative and global primitive have not
been merged.

## 6. Consequences for the gluing correction, and what is still missing

For an original cube of side L at least two, every physical edge
belongs to an original plaquette. Thus at every homogeneous beta
in the current coupling enclosure, AP5 can be summed at the same
actual covariance:

\[
 \boxed{\quad
 \frac{d\Psi_{H_L}}{d\beta}
   =\sum_{e\in E(H_L)}\operatorname{tr}(P R^e)
   >\frac{3L^2(L-1)}{100000}.
 \quad}
 \tag{AP30}
\]

Different edges can use the same plaquette or witness spin. This
causes no overcounting: AP30 is the sum of distinct derivatives
in the exact identity AP2, not a claim of independent correction
directions. It gives a volume-order instantaneous normalized
damping budget, while AP3 gives the stronger integrated budget
from the cube primitive.

For a single originally deleted edge restored by its original
coupling beta, with its alternate plaquette already present,
`tau>=t/(1+t)>1/6`. Equations AP5 and AP16 yield

\[
 \boxed{\quad
 \Psi_{\rm new}-\Psi>\frac1{600000},\qquad
 \operatorname{tr}(H^{-1}W_{\rm edge})>\frac1{600000}.
 \quad}
 \tag{AP31}
\]

There is an explicit same-law direction behind this scalar payment.
Take `q_x=H^(-1)e_x`. Then AP12 and `G_new,xx=1` give
`q_x^T H q_x=1+tau R_xx`. AP16 consequently implies

\[
 \frac{q_x^T W_{\rm edge}q_x}{q_x^T Hq_x}
       \ge\frac{\tau R_{xx}}{1+\tau R_{xx}}
       >\frac1{600001}.
 \tag{AP32}
\]

The direction is an actual covariance column and is generally
nonlocal. Its boundary overlap has not been bounded. Neither AP31
nor AP32 licenses replacing `W_edge` by a diagonal floor in the
coordinate of x, or adding independently normalized witness
directions without paying their overlaps.

The distinction from CM's correction budget is useful. CM obtained
many negative directions of a particular basic fixed-child precision
approximation and therefore an extensive rank requirement for its
missing correction W. Here the matrix being paid is the genuine
pinned remainder, and the payment survives arbitrary ambient
connections, but it is measured by an integrated normalized trace.
An extensive scalar trace can concentrate in relatively few
directions. It does not prove CM's lower matrix Delta on a selected
subspace, its hard precision gap, or its required boundary overlap.

A useful next step is a spatially resolved version of AP25 or AP32
which bounds the overlaps of the actual covariance-column witnesses.
The local path bound supplies the amplitude even in a growing
ambient graph; the missing information is now the geometry of the
paid directions. The companion
[averaged-precision spectrum](averaged-precision-spectrum.md)
reduces a periodic version of the surface problem to coordinate-axis
Fourier modes and the variation `w(q)-w(0)` of the actual correction.
The scalar determinant and trace payments here do not bound that
variation: they cannot be inserted as a positive constant in every
axis mode. The existing finite contraction, all-scale capture gap
and original-current response-amplitude gap are unchanged.

## 7. New exact record and sources

The new [checker](ambient-pinned-certificate.py) and
[report](ambient-pinned-certificate.json) passed. They certify the
local rational constants, the saved-data cube determinant inequality,
and nine exact cycle covariance determinants at three transmissions
and cycle lengths four, six and eight. They perform no spin sum and
call no earlier checker. Run from the unit directory with

```bash
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/ambient-pinned-certificate.py
```

The report records the saved PG file's SHA-256 digest. General
monotonicity, arbitrary ambient transfer and the finite-edge formulas
are the author derivations above, conditional on the same inherited
PSD theorem as NG; the finite checker is not a proof of that theorem.

* [NG](nonlinear-surface-gluing.md), NG1--NG19: inherited fixed-pair
  PSD scope, remainder and exact covariance/precision equations.
* [PD](pinned-damping-transfer.md), PD3--PD8 and PD18--PD29:
  actual pinned-covariance meaning, finite binary update, exact
  separator transfer and the obstruction to naive ambient Loewner
  transplantation.
* [PG](precision-gluing-execution.md) and its saved
  [record](precision-gluing-certificate.json): the exact eight-spin
  moment and disagreement data, and the certified lower critical
  endpoint used here. Their enumeration was not repeated.
* [CM](critical-mode-gluing.md), CM21--CM32: the distinct missing
  matrix and boundary-overlap conditions which AP3 does not settle.

The full exact conformal-limit proposition remains open.
