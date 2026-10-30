# A positive pinned-covariance gap and exact separator transfer

Date: 2026-10-29 (America/Los_Angeles). Read baseline:
`main@72fac8dfd3ce22046613bbb7708529c565556f4f`.
The repository guide, complete unit ENTRY, original problem, NG and
PG were read. This is a new author derivation and finite computation,
not an independent review of the inherited fixed-pair PSD theorem.
No existing certificate was rerun and no other research unit was
modified.

## 1. What is new

[NG](nonlinear-surface-gluing.md) separated the mixed fourth-defect
damping at an edge `uv` into a repeated-mark part and a PSD remainder
`R^{uv}`. The latter is an actual pinned-covariance difference. This
note pays a strictly positive part of that remainder, rather than
only improving the endpoint-correlation bound in the first part.

Let H be the original free eight-spin cube `{0,1}^3` with the edge
between `u=(0,0,0)` and `v=(0,0,1)` deleted. All its eleven remaining
edges have the same coupling beta. Let Pi be the diagonal projection
onto its six sites other than u and v. Uniformly on the newly certified
critical enclosure,

\[
 \boxed{\qquad
 R_H^{uv}\succeq\frac1{500}\Pi,
 \qquad
 \operatorname{Cov}^{+-}_H-\operatorname{Cov}^{++}_H
       \succeq\frac1{250}\Pi,
 \qquad \frac{2043}{10000}\le\tanh\beta\le\frac14.
 \qquad}
 \tag{PD1}
\]

The two pinned covariance matrices include the pinned zero rows.
This holds for every signed linear source, not merely for a positive
or spatially constant source. The new proof is a complete exact
matrix certificate on this graph: two scalar and two two-dimensional
symmetry sectors reduce it to positive rational Bernstein
polynomials. It does not assume the general PSD theorem to establish
this particular finite gap.

Restore the deleted original edge. Let H_edge denote NG15's
single-edge precision, formed with the actual initial covariance
and endpoint correlation. The completed original cube satisfies

\[
 \boxed{\quad
 G_{\rm cube}\preceq H_{\rm edge}^{-1}-\frac1{3000}\Pi,
 \qquad
 G_{\rm cube}^{-1}\succeq
 H_{\rm edge}+\frac1{3000}H_{\rm edge}\Pi H_{\rm edge}.
 \quad}
 \tag{PD2}
\]

Thus the previously discarded pinned remainder produces a concrete
matrix correction beyond the repeated-mark precision bound.

Two exact separator rules extend such a finite calculation to
arbitrarily large finite graphs with specified geometry. Pieces
attached to a core through single articulation vertices transport
R by their conditional-mean matrix, while the **precision damping
localizes exactly on the core**. Pieces meeting only at the pinned
pair have block-diagonal conditional covariance, allowing the finite
gap to transfer with a known common correlation factor.

These are explicit structural conditions. They are not established
for the unrestricted growing cubic gluing experiment. In particular,
deleting arbitrary ambient edges does not transfer a lower bound on
R. A nine-spin pendant example below gives an exact null direction
that rules out even a tempting diagonal version of such a transfer.
The full conformal-limit proposition and all-scale Binder floor
remain open.

## 2. A single edge can retain the remainder without an interpolation error

Work in a finite zero-field pair-ferromagnet. Its covariance G is
positive definite. For distinct pins u,v let

\[
 \begin{gathered}
 g=G_{uv},\qquad E=(e_u\ e_v),\qquad C=GE,\qquad
 Q=E^TGE=\begin{pmatrix}1&g\\g&1\end{pmatrix},\\
 K_{xy}=-\kappa_4(\sigma_x,\sigma_y,\sigma_u,\sigma_v),\qquad
 R=K-2gCQ^{-1}C^T.
 \end{gathered}
 \tag{PD3}
\]

NG4--NG6 give, under the inherited fixed-pair theorem,

\[
 R=\frac{1-g^2}{2}
       (\operatorname{Cov}^{+-}-\operatorname{Cov}^{++})\succeq0.
 \tag{PD4}
\]

Increase just the coupling of uv by delta J and put
`t=tanh(delta J)`, `tau=t/(1+tg)`. The endpoint-pinned laws are
unchanged during this increase: their edge term is a constant after
u and v are fixed. The exact normalized binary tilt is therefore
particularly useful. Define

\[
 B(g)=\frac1{1-g^2}
     \begin{pmatrix}-2g&1+g^2\\1+g^2&-2g\end{pmatrix}.
 \tag{PD5}
\]

Writing H for the exact-initial-correlation precision in NG15,
the NG18--NG19 identities read

\[
 H^{-1}=G+\tau C B(g)C^T,\qquad
 \boxed{G_{\rm new}=H^{-1}-\tau R.}
 \tag{PD6}
\]

H is positive definite for every finite increment. The equality
follows directly from the binary tilt and the cumulant expansion;
there is no discretization of the coupling path.

Consequently a same-law bound `R>=gamma L L^T`, for any known
rectangular matrix L, gives

\[
 G_{\rm new}\preceq H^{-1}-\tau\gamma LL^T.
 \tag{PD7}
\]

The matrix on the right is automatically positive definite, since
it dominates the strictly positive physical covariance. If
`0<delta<=tau gamma`, set `M=H^{-1}-delta LL^T`. Inversion and the
positive Neumann series after conjugation by `H^{1/2}` yield

\[
 \boxed{\quad
 G_{\rm new}^{-1}\succeq M^{-1}
       \succeq H+\delta HLL^TH.
 \quad}
 \tag{PD8}
\]

This is a direct way to spend a pinned covariance gap. It is stronger
than merely recording that the integrated remainder is nonnegative.
If only a principal submatrix of R has been bounded, PD7 does not
follow with a coordinate inclusion L: the cross entries must also
be paid. Sections 4--6 give exact circumstances under which the
necessary full-matrix control is available.

## 3. Exact matrix gap on a cube with one deleted edge

### The finite model and polynomial data

Number the cube vertices lexicographically:

\[
 \begin{array}{c|cccccccc}
 i&0&1&2&3&4&5&6&7\\\hline
 x_i&(0,0,0)&(0,0,1)&(0,1,0)&(0,1,1)&
       (1,0,0)&(1,0,1)&(1,1,0)&(1,1,1).
 \end{array}
 \tag{PD9}
\]

Keep all nearest-neighbor cube edges except `{0,1}`. For any even
vertex mask A, let

\[
 N_A(t)=\sum_{\substack{F\subset E(H)\\\partial F=A}}t^{|F|},
 \qquad Z(t)=N_\varnothing(t),\qquad
 \langle\sigma_A\rangle_H=N_A(t)/Z(t).
 \tag{PD10}
\]

The checker constructs these integer polynomials by all `2^11=2048`
edge subsets. This is a new four-point calculation; no previous
two-point transfer or partition checker is called. Put

\[
 n=N_{\{0,1\}},\quad M_{ij}=N_{\{i\}\triangle\{j\}},\quad
 A_i=M_{i0},\quad B_i=M_{i1},\quad
 F_{ij}=N_{\{i\}\triangle\{j\}\triangle\{0,1\}}.
 \tag{PD11}
\]

An exact common positive denominator for R is

\[
 D=Z^2(Z^2-n^2)>0.
 \tag{PD12}
\]

Indeed `Z>0`, while `|n/Z|<1` follows from full support; the checker
also gives a positive Bernstein certificate for `Z-n`. The numerator
of `R_ij` is

\[
 \begin{split}
 T_{ij}={}&(Z^2-n^2)(M_{ij}n-F_{ij}Z)\\
         &+(Z^2+n^2)(A_iB_j+B_iA_j)
           -2nZ(A_iA_j+B_iB_j).
 \end{split}
 \tag{PD13}
\]

This is PD3 with its denominators cleared. The pinned rows vanish
identically as polynomials. Every numerator, denominator and exact
acceptance coefficient is saved in the report.

### Symmetry reduces the six-dimensional gap to four small sectors

Let `S_ij=500 T_ij-D 1_{i=j}` on the six unpinned vertices.
Reflection in the third coordinate swaps pins 0 and 1 and swaps each
of `(2,3)`, `(4,5)`, `(6,7)`. Exchanging the first two coordinates
exchanges the first two of those pairs. Both transformations preserve
the graph and the pin-pair cumulant. Their actions commute.

For each third-coordinate parity `epsilon=+1,-1`, define the
polynomials

\[
 \begin{split}
 a_\epsilon&=S_{22}+\epsilon S_{23},&
 b_\epsilon&=S_{24}+\epsilon S_{25},\\
 c_\epsilon&=S_{26}+\epsilon S_{27},&
 d_\epsilon&=S_{66}+\epsilon S_{67}.
 \end{split}
 \tag{PD14}
\]

The resulting three-by-three sector is

\[
 \begin{pmatrix}a&b&c\\b&a&c\\c&c&d\end{pmatrix}.
 \tag{PD15}
\]

Its tangential difference eigenvalue is `a-b`. The other two
eigenvalues are those of
`[[a+b,sqrt(2)c],[sqrt(2)c,d]]`. Therefore positivity follows from

\[
 a-b>0,\qquad a+b>0,\qquad d>0,\qquad
             (a+b)d-2c^2>0
 \tag{PD16}
\]

for both parities. The new checker proves all eight polynomial
inequalities on `[2043/10000,1/4]`: every Bernstein coefficient is
strictly positive. The maximum degree is 64. Along with the positive
denominator, this proves the strict version of the first PD1 gap.
The displayed weak inequalities are convenient uniform bounds.

For orientation only, the smallest remainder eigenvalue is about
`0.00268191` at the lower endpoint and `0.00627368` at the upper
endpoint. The gap `1/500=0.002` is certified over the entire interval;
these endpoint values are not the acceptance argument.

Equation PD4 now gives the second PD1 inequality, since
`2/(1-g^2)>=2`. Restore the edge with the same original coupling
beta. Because `t>=2043/10000>1/5` and `0<=g<1`,

\[
 \tau=\frac{t}{1+tg}\ge\frac{t}{1+t}>\frac16.
 \tag{PD17}
\]

PD7--PD8 with `gamma=1/500` and `L=Pi` prove PD2. This is an
explicit strictly positive payment for all six nonendpoint
directions, beyond the exact repeated-mark single-edge bound.

## 4. Arbitrary one-vertex attachments: covariance lifts, precision localizes

Let a zero-field ferromagnetic core have vertex set V_0 and contain
the queried pins u,v. Attach any finite collection of zero-field
ferromagnetic pieces to it. Each piece meets the core in exactly
one vertex r, and different pieces have disjoint remaining vertices
and no edges between them. A piece can contain cycles; it need not
be a tree.

Global spin flip makes each piece's partition function conditioned
on `sigma_r=+1` equal to its value at `sigma_r=-1`. Thus integrating
the pieces leaves the core Gibbs law exactly unchanged. For every
attached site y,

\[
 E(\sigma_y\mid\sigma_{V_0})=a_y\sigma_r,
 \qquad
 a_y=\langle\sigma_y\sigma_r\rangle_{\rm piece}^{\rm f}.
 \tag{PD18}
\]

Define T to be the identity on core rows and the row `a_y e_r^T`
at each attached site. The conditional covariance of the attached
spins given the core is independent of the core signs. Indeed each
piece depends on only one sign, and simultaneous spin flip preserves
covariance. Different pieces are conditionally independent. Let N
be this fixed conditional noise covariance, extended by zero core
rows. The exact total covariance is

\[
                 G_{\rm full}=T G_0T^T+N.
 \tag{PD19}
\]

Conditioning on the two pins changes only the core covariance in
this formula. The conditional noise N is the same for both pin
records. The core endpoint correlation also remains unchanged.
Consequently

\[
 \boxed{\quad
 \Delta C_{\rm full}=T\Delta C_0T^T,\qquad
 R_{\rm full}=T R_0T^T.
 \quad}
 \tag{PD20}
\]

If E_0 is the coordinate inclusion of the core, PD19 also gives
`G_full E_0=T G_0`. Multiplication by the inverse yields

\[
 P_{\rm full}T=E_0P_0,
 \qquad
 \boxed{\quad
 P_{\rm full}R_{\rm full}P_{\rm full}
       =E_0P_0R_0P_0E_0^T.
 \quad}
 \tag{PD21}
\]

This is the integrand of NG13. Along any coupling path supported
on the core, the pieces and T are fixed. Therefore the full
integrated nonlinear damping satisfies

\[
                     \Omega_{\rm full}=E_0\Omega_0E_0^T.
 \tag{PD22}
\]

Arbitrarily large attached pieces do not dilute this precision
correction. At covariance level the correct transferred gap is
`gamma T Pi T^T`, not the same diagonal matrix on the core. PD7
can use this lifted matrix directly. This statement remains
exact for signed sources supported anywhere in the attached graph.

### An exact pendant null mode prevents an unjustified diagonal transfer

Attach one new spin z to core site x by a bond of transmission t.
Then `a_z=t`, and PD20 gives

\[
 R_{zy}=tR_{xy},\quad R_{zz}=t^2R_{xx},\quad
          (e_z-te_x)^T R_{\rm full}(e_z-te_x)=0.
 \tag{PD23}
\]

But copying the core floor `R_0>=gamma Pi` unchanged into the
larger graph would assign the last vector quadratic form
`gamma t^2>0` whenever x is an unpinned core site. That assertion
is false. The failure occurs on an original cubic subgraph: take
`x=(0,1,0)` and `z=(-1,1,0)` attached to the open cube of Section 3.

The new checker verifies PD23 as a polynomial identity by the
`2^12=4096` edge subsets of that nine-spin graph. Its remainder
gap after subtracting the naïvely embedded core diagonal has
quadratic form exactly `-t^2/500` in this direction. This is a
concrete obstruction to using finite pinned matrix data without
the appropriate lifting or separator hypothesis.

## 5. Pieces meeting at the pinned pair

There is a complementary transfer rule. Suppose the graph consists
of the two pins u,v and disjoint interiors B_j, with every edge
contained in `B_j union {u,v}` or equal to uv. There are no edges
between different interiors. Pinning u,v makes those interiors
independent, hence

\[
 C_{\rm full}^{\pm}=\bigoplus_j C_j^{\pm},\qquad
 \boxed{\quad
 R_{\rm full}|_{B_j}
      =\frac{1-g_{\rm full}^2}{1-g_j^2}R_j,
 \qquad R_{\rm full}|_{B_j\times B_k}=0\ (j\ne k).
 \quad}
 \tag{PD24}
\]

Here g_j is the endpoint correlation in the isolated j-th piece,
and g_full is the actual full-graph correlation. A direct uv bond
is constant under the pinning and affects only the common prefactor.
The nonnegativity of every other block follows from the inherited
NG theorem on its isolated zero-field ferromagnet. No comparison
between different boundary fields is inserted.

If one piece is the open cube of Section 3, its conditional
covariance gap is unchanged by every other piece. Therefore

\[
 R_{\rm full}\succeq
       \frac{1-g_{\rm full}^2}{500}\Pi_{\rm cube\setminus\{u,v\}}.
 \tag{PD25}
\]

This uses `1/(1-g_j^2)>=1` to simplify the gap. Under the original
cubic degree bound and couplings at most `atanh(1/4)`, either sign
of a spin has conditional probability at least

\[
 p_* =\frac1{1+\exp(12\operatorname{atanh}(1/4))}
     =\frac{729}{16354}.
 \tag{PD26}
\]

Condition on all spins except u, including sigma_v. Then
`P(sigma_u != sigma_v)>=p_*`, so `0<=g_full<=1-2p_*` and
`1-g_full^2>=4p_*(1-p_*)`. Thus an ambient-size-independent form is

\[
 \boxed{\quad
 R_{\rm full}\succeq
   \frac{4p_*(1-p_*)}{500}
                 \Pi_{\rm cube\setminus\{u,v\}}.
 \quad}
 \tag{PD27}
\]

The exact rational constant is saved in the report. Closing the
uv edge with original transmission at least `2043/10000` spends
at least one sixth of this constant in PD7. Unlike the articulation
case, a diagonal core floor is valid here because the pinned
covariance is block diagonal across the pieces.

The two-terminal separator is an exact property of the actual
graph, not merely of a lower graph obtained by deleting bonds.
The argument does not establish this property for typical original
current complements or for the full cubic cut interpolation.

## 6. How to use the finite payment without losing the physical law

PD1 supplies a small explicit matrix gap that can seed larger
graphs covered by PD20 or PD24. The two rules preserve the actual
conditional laws and identify the correct matrix transformation.
They can also isolate which extra connections destroy the simple
local transfer and must be represented in a larger certificate.

For a completely general graph, an available principal block of R
can instead be used through its **actual full columns**. If A is a
coordinate selection and `Q_A=E_A^T R E_A` is positive definite,
the PSD Schur complement gives

\[
 R\succeq R E_A Q_A^{-1}E_A^T R.
 \tag{PD28}
\]

This bound uses actual mixed fourth moments linking A to every
required source. Replacing those columns by isolated-patch values
would be an additional, unproved comparison. Equivalently, for
fixed vectors w and z, positivity gives the affine variational
payment

\[
             w^TRw\ge2z^TRw-z^TRz.
 \tag{PD29}
\]

After a rational trial z is fixed, its matrix entries are explicit
same-law two- and four-point functions with the positive denominator
in PD3. This provides a small physical moment interface if the
separator rules do not apply. It does not by itself prove a large
scale lower bound on the required columns or on NG13's integrated
source direction.

The main remaining task is therefore concrete: either find enough
exact separator structure in the actual growing experiment, or
certify the mixed columns/conditional covariance gap in a larger
connected ambient law. Repeating the isolated cube calculation
cannot establish that missing input. The pendant null mode explains
one precise reason a local gap cannot simply be summed over patches.

## 7. Reproduction, provenance and scope

The new [checker](pinned-damping-certificate.py) and
[full exact report](pinned-damping-certificate.json) passed. They
contain the high-temperature graph polynomials, full remainder
numerators, all nine strictly positive Bernstein coefficient lists,
and the pendant null identity. From this unit:

```bash
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/pinned-damping-certificate.py
```

All acceptance uses integer or rational arithmetic. Decimal
eigenvalues are orientation only. No prior checker or large
partition sum was rerun.

Dependencies are explicit:

- [NG](nonlinear-surface-gluing.md), NG3--NG6 and NG18--NG19:
  the repeated-mark remainder, pinned covariance identity and
  exact edge closure. General PSD conclusions use NG1's inherited
  fixed-pair theorem; the finite floor PD1 has its own displayed
  polynomial proof.
- [PG](precision-gluing-execution.md), PG3: the improved critical
  enclosure used to select this new interval. Earlier certificates
  on the larger interval are unchanged.
- PD18--PD24 follow from finite conditional independence, global
  spin flip and covariance decomposition; no new external graph
  comparison theorem is invoked. PD26 is the original bounded-degree
  single-site Gibbs equation evaluated exactly.

The new finite damping and separator transfer do not prove an
all-scale surface estimate, Binder floor, pure-power normalization,
unique full scaling limit, or conformal covariance.
