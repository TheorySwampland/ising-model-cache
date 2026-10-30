# Safe mode separation and an extensive correction budget for cube gluing

Date: 2026-10-29 (America/Los_Angeles). Read baseline:
`main@72fac8dfd3ce22046613bbb7708529c565556f4f`.
The repository guide, complete unit ENTRY, fixed problem and NG/PG
gluing notes were read. This is new exploration, using the explicitly
inherited fixed-pair PSD theorem at the scope stated in NG. No
independent review of that theorem or old certificate is claimed.

## 1. What a mode-based continuation must pay

The finite `c_4 <= (31/32)c_2` result in
[precision-gluing-execution.md](precision-gluing-execution.md) (PG)
uses a loop correction and the full inner-to-outer matrix. It does
not show that a fixed number of exceptional modes can be removed
from a repeated fixed-child precision bound at all larger volumes.
This note supplies both a quantitative obstruction to that shortcut
and a safe finite matrix interface for a more informed continuation.

For a free box of physical side `2N`, partitioned into `N^3`
two-cubes, let H be the **basic repeated-mark precision matrix NG16**,
using the exact free eight-spin covariance inside every child. Let
`P=G_box^{-1}` be the actual joined precision, and `W=P-H`. Then
throughout the now-certified interval

\[
                 \frac{2043}{10000}\le t=\tanh\beta\le\frac14,
 \tag{CM1}
\]

H has a negative subspace of dimension at least
`floor(N/21)^3`, with every normalized vector in that subspace
having quadratic form at most `-21/22100`. Consequently

\[
 \boxed{\quad
 W\succeq0,\qquad
 \operatorname{rank}W\ge\left\lfloor\frac N{21}\right\rfloor^3,
 \qquad
 \operatorname{tr}W>
       \frac{21}{22100}\left\lfloor\frac N{21}\right\rfloor^3.
 \quad}
 \tag{CM2}
\]

These are properties of the missing correction to this specified
lower precision matrix. The true physical precision is positive;
its negative modes are not being asserted. A correction supported on
a fixed-dimensional subspace cannot restore positivity of this basic
matrix on growing boxes. In fact a rank `o(N^3)` correction cannot.
The result is compatible with PG: spatially distributed loop
corrections, larger exact children and the pinned-covariance remainder
can all change the base matrix.

The constructive part is a matrix criterion that separates a chosen
low-eigenvalue subspace U from a complement with precision gap eta.
One must pay the coupling of the two subspaces; a lower bound only
on the diagonal U block of W is insufficient. Given a certified
same-law lower matrix Delta on `U^T W U` and an upper bound M on
`V^T W V`, Sections 5--6 give an explicit positive precision lower
bound and a boundary covariance bound. The upper M has a uniform
finite-energy choice, less than `12.341`, in the present geometry.

No growing-scale Delta or efficient low-mode family is certified here.
The full conformal-limit proposition and the all-scale Binder floor
remain open.

## 2. The exact fixed-child matrix and its block-constant restriction

Work first in the original finite free box `{1,...,2N}^3`, with
homogeneous coupling beta on every nearest-neighbor bond. Let G_2
be the free physical covariance of one two-cube and let G_0 be its
block-diagonal repetition. Write

\[
 a=\frac{t^2}{1-t^2},\qquad
 b=\frac{t}{1-t^2},\qquad
 k=b-a=\frac t{1+t}.
 \tag{CM3}
\]

The new proof does not recompute G_2. Its precise role is in the
already-derived NG16 matrix

\[
 H=G_0^{-1}
     +\sum_{e=xy\text{ between children}}
       \{a(e_xe_x^T+e_ye_y^T)
                     -b(e_xe_y^T+e_ye_x^T)\}.
 \tag{CM4}
\]

NG12--NG16 prove `P>=H` in Loewner order even when H is not positive.
Thus W is PSD. It includes both the improvement from using actual
cut-edge correlations instead of `tanh J` and the integrated pinned
remainder Omega of NG13. CM2 is **not** a separate rank or trace
lower bound for Omega alone.

The eight-spin cube graph is vertex-transitive, so its constant
vector is an eigenvector of G_2. Let its eigenvalue be

\[
 \lambda(t)=1+3g_1(t)+3g_2(t)+g_3(t)
          =\tfrac13\lambda_{\max}(\Gamma_2(t)),
 \tag{CM5}
\]

with the distance correlations of PG. Positivity makes this its
largest eigenvalue. GKS makes lambda nondecreasing in t.

Let v be a function on the coarse `N x N x N` box of children.
Lift it to the physical spin coordinates by assigning `v_q/sqrt(8)`
to every site of child q. This lift is isometric. Adjacent children
share four cut bonds. On the lifted subspace, CM4 has the quadratic
form of

\[
 H_{\rm coarse}
 =\lambda(t)^{-1}I+\frac a2D-\frac b2A,
 \tag{CM6}
\]

where A and D are the nearest-neighbor adjacency and degree matrices
of the coarse finite box. The factor one-half is `4/8`, coming from
the four physical bonds and the normalization of the block constants.

Put `L_D=6I-A`, the discrete Laplacian with zero continuation outside
the coarse box. Then

\[
 \begin{split}
 H_{\rm coarse}
 &=m(t)I+\frac b2L_D-\frac a2(6I-D),\\
 m(t)&=\lambda(t)^{-1}-3k(t).
 \end{split}
 \tag{CM7}
\]

The last term is negative semidefinite. Free outer boundaries
therefore only lower the trial quadratic form compared with the
bulk expression `m I+(b/2)L_D`.

### A uniform negative mass already forced by the saved data

The saved PG report at `t_0=2043/10000` gives exactly

\[
 \begin{split}
 -m(t_0)
 &=\frac{3t_0}{1+t_0}
        -\frac{3}{\lambda_{\max}(\Gamma_2(t_0))}\\
 &=\frac{20280960566022918502584844953659819}
         {2027649565961676105510194753128693273}
   >\frac1{100}.
 \end{split}
 \tag{CM8}
\]

Its decimal is about `0.0100022020109`. Since both lambda and k
increase, `m(t)<=m(t_0)<-1/100` on CM1. Also

\[
                          b(t)\le\frac4{15}.
 \tag{CM9}
\]

These are new consequences of the saved small-child data. No earlier
spin sum or certificate is rerun. The mass calculation belongs to
the basic NG16 matrix; replacing k by the loop-improved PG coefficient
changes it and is deliberately outside this obstruction.

## 3. Compact rational packets give a volume-order negative subspace

Use the one-dimensional integer profile

\[
 p_i=i(21-i),\quad 1\le i\le20,
 \qquad p_0=p_{21}=0.
 \tag{CM10}
\]

Its squared norm and Dirichlet energy are exactly

\[
 \sum_{i=1}^{20}p_i^2=136136,\qquad
 \sum_{i=0}^{20}(p_{i+1}-p_i)^2=3080,
 \qquad \frac{3080}{136136}=\frac5{221}.
 \tag{CM11}
\]

More generally `p_i=i(M-i)` has energy-to-norm ratio
`10/(M^2+1)`, obtained by summing the elementary integer powers.
The checker records the direct sums for the chosen packet.

In a coarse `20^3` cube, take
`v_(i,j,k)=p_i p_j p_k` and set it to zero elsewhere. The tensor
product separates the three coordinate energies, giving

\[
 \frac{v^TL_Dv}{\|v\|^2}=3\frac5{221}.
 \tag{CM12}
\]

Lift this packet to the physical spins as in Section 2 and normalize
it to a unit vector phi. Equations CM7--CM12 imply

\[
 \boxed{\quad
 \phi^TH\phi
   <-\frac1{100}+\frac32\frac4{15}\frac5{221}
   =-\frac{21}{22100}=-\gamma.
 \quad}
 \tag{CM13}
\]

Place packets on coarse boxes
`21q+{1,...,20}^3`, with `q` varying over the available integer
positions. There is an empty layer between any two neighboring
packet supports. CM4 has no matrix elements between their supports:
its dense child part stays inside one child, and its other entries
connect only neighboring children. The normalized packets are
therefore orthonormal and have zero mutual H quadratic forms.
There are at least

\[
                          r_N=\left\lfloor\frac N{21}\right\rfloor^3
 \tag{CM14}
\]

of them. If E is their span and Pi its orthogonal projector,

\[
                  \Pi H\Pi\prec-\gamma\Pi\quad\text{on }E.
 \tag{CM15}
\]

This explicitly constructs a negative subspace; no numerical
eigenvalue count is used. Its dimension is asymptotically one per
`8*21^3=74088` physical sites. For example a physical side-84 box
admits eight such disjoint packets.

Because the true finite spin law has full support, `P>0`. Combining
this with `P=H+W` gives

\[
                 \Pi W\Pi\succ\gamma\Pi\quad\text{on }E.
 \tag{CM16}
\]

Its rank is at most rank W, and `tr(Pi W)<=tr W` since W is PSD.
This proves CM2. The asymptotic trace lower bound per physical
site is `gamma/74088`. The constant is small but independent of N.

The packets have fixed physical diameter, unlike a single global
magnetization mode. The basic approximation is missing corrections
on many spatially separated regions. This is a statement about
the approximation's artificial instabilities, not a claim that the
true critical law has many unstable directions.

## 4. A uniform upper budget for the missing precision correction

A useful upper bound on W requires no critical exponent. At every
site of the original finite cubic graph, the probability of either
spin value given all other spins is at least

\[
 p_*:=\frac1{1+\exp(12\operatorname{atanh}(1/4))}
       =\frac{729}{16354}.
 \tag{CM17}
\]

Its conditional variance is at least `4p_*(1-p_*)`. Split the
cubic graph into its even and odd sublattices. Conditional on one
sublattice, spins on the other are independent. For any signed
coefficient vector z, total variance therefore gives, for each
of the two colors a,

\[
 z^TGz\ge4p_*(1-p_*)\sum_{x\text{ of color }a}z_x^2.
 \tag{CM18}
\]

One color carries at least half the squared norm. Hence

\[
 \boxed{\quad
 G\succeq c_*I,\qquad
 P\preceq c_*^{-1}I,
 \qquad c_*=2p_*(1-p_*).
 \quad}
 \tag{CM19}
\]

This uses the physical covariance at zero field, not an assumed
bound on a conditional precision from an unrelated graph. It also
holds with finite additional fields if their total magnitudes are
included in the single-site finite-energy constant; no such extension
is needed here.

Every NG16 edge correction has smallest eigenvalue `-k>=-1/5`.
Each site of a tiling by cubes of side at least two belongs to at
most three cut edges. Since `G_0^{-1}>0`,

\[
 H\succeq-\frac35I,
 \qquad
 \boxed{\quad 0\preceq W\preceq M_*I,
 \quad M_*:=c_*^{-1}+\frac35<12.341.\quad}
 \tag{CM20}
\]

A loop-improved H with a stronger Loewner lower bound has the same
safe upper constant for its nonnegative remainder. More generally,
any proved `H>=-b_0 I` gives `W<= (c_*^{-1}+b_0)I`. The estimate
is coarse but uniform in volume. A tighter upper bound on W only
on the hard subspace can improve the following interface.

## 5. Safe separation of the low and high precision modes

This section is finite-dimensional algebra applied to the actual
same-law decomposition `P=H+W`, with `W>=0`. Let U and V be
orthonormal matrices spanning complementary H-invariant subspaces.
Choose U to contain every eigenvector of H below a declared threshold
eta, so that

\[
 U^THV=0,\qquad H_U=U^THU,
 \qquad H_V=V^THV\succeq\eta I,
 \quad\eta>0.
 \tag{CM21}
\]

Suppose actual same-law certificates supply

\[
 A:=U^TWU\succeq\Delta\succeq0,
 \qquad 0\preceq D:=V^TWV\preceq M I,
 \qquad B:=U^TWV.
 \tag{CM22}
\]

The volume-uniform M_* is always a permissible M for the geometry
in Section 4. Delta is an additional requirement, not a consequence
of knowing the diagonal entries of W or of its PSD sign.

### The exact Schur payment

The hard precision block `C=H_V+D` is positive definite. The soft
Schur complement of P is

\[
                     S=H_U+A-BC^{-1}B^T.
 \tag{CM23}
\]

PSD of W implies that B annihilates the kernel of D and
`BD^dagger B^T<=A`. Since `C>=eta I+D` and `D<=MI`,

\[
 \begin{split}
 BC^{-1}B^T
 &\preceq B(\eta I+D)^{-1}B^T\\
 &\preceq\frac M{\eta+M}\,BD^\dagger B^T
 \preceq\frac M{\eta+M}A.
 \end{split}
 \tag{CM24}
\]

The middle bound follows on each positive eigenvalue d of D from
`d/(eta+d)<=M/(eta+M)`. Consequently

\[
 \boxed{\quad
 S\succeq S_0:=H_U+\frac\eta{\eta+M}\Delta.
 \quad}
 \tag{CM25}
\]

If `S_0>0`, then the full P is positive by the Schur criterion and
the actual soft covariance obeys

\[
                       U^TGU=S^{-1}\preceq S_0^{-1}.
 \tag{CM26}
\]

In the present physical application P was already positive; the
value of the condition is the explicit quantitative upper covariance
bound. Cross blocks of the covariance have not been discarded.

It is unsafe to replace CM25 by `S>=H_U+Delta`. For instance the
abstract matrices `H=diag(-1,1)` and `W=[[2,2],[2,2]]>=0` have
`H_U+A=1>0` on the first coordinate, but `det(H+W)=-1`.
This example is linear algebra, not an asserted Ising covariance.
It shows precisely why an unpriced off-diagonal correction can
defeat a soft-block-only positivity check.

## 6. A complete boundary covariance bound with the cross coupling paid

For a convenient full-matrix consequence, choose `0<theta<1` and
put

\[
 S_\theta=H_U+
       \frac{\theta\eta}{M+\theta\eta}\Delta.
 \tag{CM27}
\]

When `M>0`, the PSD Cauchy--Schwarz inequality for W gives, for
`0<a<1`,

\[
 \begin{pmatrix}u\\v\end{pmatrix}^{\!T}
 W\begin{pmatrix}u\\v\end{pmatrix}
 \ge(1-a)u^TAu-(a^{-1}-1)v^TDv.
 \tag{CM28}
\]

Take `a=M/(M+theta eta)`, use CM21--CM22, and obtain

\[
 \boxed{\quad
 P\succeq U S_\theta U^T
                  +(1-\theta)\eta\,VV^T.
 \quad}
 \tag{CM29}
\]

If `S_theta>0`, inversion gives the full, explicit comparison

\[
 G\preceq U S_\theta^{-1}U^T
                    +\frac1{(1-\theta)\eta}VV^T.
 \tag{CM30}
\]

If `M=0`, PSD makes B zero and the stronger block-diagonal bound
uses `H_U+Delta` and `H_V` directly. No limiting convention is needed.

Let `P_partial` map physical parent sites to the complete six-face
occurrence frame. Projecting CM30 yields

\[
 \boxed{\quad
 \Gamma_{\rm parent}\preceq
 P_\partial U S_\theta^{-1}U^T P_\partial^T
 +\frac1{(1-\theta)\eta}P_\partial VV^T P_\partial^T.
 \quad}
 \tag{CM31}
\]

This bound explicitly retains the overlap of the retained precision
modes with the exterior boundary. It does not bound that overlap by
the full bulk norm. For a parent of side L at least two,
`||P_partial||op^2<=3` because a physical site occurs on at most
three faces. Hence its normalized spectral target satisfies

\[
 c_L\le\frac{\beta^2}{L}
   \left\{\|P_\partial U S_\theta^{-1/2}\|_{\rm op}^2
            +\frac3{(1-\theta)\eta}\right\}.
 \tag{CM32}
\]

For fixed positive eta and theta bounded away from one, the hard
part is already `O(1/L)`. A proved
`||P_partial U S_theta^{-1/2}||op^2=o(L)` would therefore give
vanishing normalized surface norm. This is a precise sufficient
condition on the remaining modes, not a bound proved here.

To use it for the original conditional covariance class, FR supplies
the separate free-cube spectral envelope. CM31 is a zero-field
physical Loewner comparison; it does not assert arbitrary-field
Loewner domination or a noncommuting weighted fourth-trace bound.

For the basic two-cube H, CM14--CM15 force U to have at least r_N
columns for every positive eta. Thus a fixed-rank implementation of
this interface is excluded for that base matrix. A local distributed
description of Delta, larger exact children, or an improved base
precision can still make the interface useful. None is replaced by
the fact that the true finite P is positive.

## 7. Critical selection and the next useful input

The packet theorem is uniform on CM1, including couplings above the
critical point. It is therefore not a critical selection theorem.
Its purpose is to identify missing corrections in a particular
fixed-child approximation. Similarly, passing one finite gluing
test throughout a fixed enclosure does not make that entire
enclosure eligible for an all-scale critical decay argument.
The inherited upper endpoint is strictly supercritical; a future
critical induction must retain the exact critical prescription or
justify a shrinking admissible parameter window, rather than
repeatedly substituting that fixed upper endpoint.

The two most concrete next inputs are:

* A same-law lower certificate for Delta in CM22, obtained from
  the actual edge-correlation improvement and/or the pinned
  remainder of NG6--NG13. Its whole matrix on U must be paid,
  including signed combinations, not just a list of positive
  diagonal responses.
* A geometrically organized precision lower bound whose retained
  subspace has manageable boundary overlap in CM31. CM2 excludes
  a fixed number of repair directions only for the stated basic
  two-cube tiling. It does not exclude the loop-improved PG bound
  or an induction that changes the child size and retained data.

The full-matrix formulation separates three concrete tasks: a hard
precision gap, a paid soft correction, and a boundary projection
budget. The current finite contraction provides none of them
uniformly at arbitrary child size. They remain research targets.

## 8. New exact record and sources

The new [checker](critical-mode-certificate.py) and
[report](critical-mode-certificate.json) passed. They read the saved
PG report, record its digest, and check the new strict mass gap,
integer packet energy, packing margin, finite-energy constants and
two illustrative matrix calculations. They perform no Ising spin
sum and execute no earlier checker. From the unit directory:

```bash
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/critical-mode-certificate.py
```

The report's two-by-two examples illustrate the algebraic
cross-block payment; they are explicitly not physical covariance
data. The physical packet/rank implication is the proof in
Sections 2--4, using the inherited NG comparison.

* [NG](nonlinear-surface-gluing.md), NG1--NG16: the adopted fixed-pair
  PSD theorem, exact precision equation, positive remainder and
  basic repeated-mark block matrix. NG22--NG33 explain why full
  matrices and critical selection matter beyond scalar tests.
* [PG](precision-gluing-execution.md), PG3 and PG26--PG28: the
  certified strict lower critical endpoint and saved eight-spin
  moments used in CM8. PG2 remains the earlier finite contraction.
* [FR](free-surface-response-gate.md), FR1--FR7: original conditional
  covariance envelopes, used only for the stated transfer of a
  future surface spectral bound.
* CM6--CM32 are derived here by finite quadratic forms, conditional
  independence on the cubic bipartition, and explicit matrix
  inequalities. No additional spectral-gap or critical-exponent
  theorem is imported.

The original conformal-limit proposition remains open.
