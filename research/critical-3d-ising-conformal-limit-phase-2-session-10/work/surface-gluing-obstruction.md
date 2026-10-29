# Exact free-cube gluing and the critical obstruction to scalar contraction

Date: 2026-10-29 (America/Los_Angeles). Research baseline:
`main@2b532354e5aa6f78bc9cc850e06634421e28062e`.
The repository guide, complete unit ENTRY, three input documents and
[free-surface-response-gate.md](free-surface-response-gate.md) were
read. This is a new author derivation, not an independent review of
the inherited correlation inequalities. No old computation was rerun.

## 1. Outcome

The finite free-cube Perron certificate in FR controls every original
conditional covariance on that cube. This note supplies a genuine
finite gluing inequality and identifies a precise limit on the most
direct attempt to propagate its scalar norm bound.

Let `Gamma_n` be the free covariance on all six face-occurrence
frames of an n-cube. Let `Gamma_n^(3)` be its principal matrix on
three adjacent faces, retaining all repeated edge/corner occurrences.
Define

\[
 c_n=\frac{\beta^2}{n}\lambda_{\max}(\Gamma_n),\qquad
 q_n=\beta\lambda_{\max}(\Gamma_n^{(3)}).
 \tag{SG1}
\]

For the exact assembly of eight free n-cubes into one free 2n-cube,
the Gaussian resolvent comparison is valid if `q_n<1`. It gives

\[
 \boxed{\quad c_{2n}\le\frac{c_n}{2(1-q_n)}.\quad}
 \tag{SG2}
\]

The feedback parameter contains the *raw* face covariance. It is not
the normalized conditional Hessian norm `c_n`. At the stipulated
critical coupling, however,

\[
 \boxed{\quad
 \beta_c\lambda_{\max}(\Gamma_n)\ge1,
 \qquad q_n\ge\frac12\quad(n\ge2).
 \quad}
 \tag{SG3}
\]

Consequently the scalar factor in SG2 cannot be strictly less than
one at criticality. A small fixed value of `c_n` cannot by itself be
fed into this Gaussian gluing rule to prove its decay. This is an
obstruction to the stated scalar certificate, not a lower bound
preventing the actual `c_n` from tending to zero.

The stronger matrix gluing inequality keeps the outer-to-inner
covariance blocks. Those blocks, or the exact negative four-point
term discarded by the Gaussian comparison, remain possible sources
of a surface improvement. They are explicitly retained below.
No critical surface exponent or all-scale Binder bound is proved.

## 2. A finite covariance gluing inequality

Start with a finite zero-field pair-ferromagnetic graph. Its coupling
matrix is increased along

\[
 J(s)=J(0)+sE,\qquad 0\le s\le1,
 \tag{SG4}
\]

where `E` is symmetric, zero on the diagonal, and entrywise
nonnegative. A coupling on an unordered pair `{u,v}` is `E_uv`;
there is no factor two in the Hamiltonian sum over unordered pairs.
Let `G_s(x,y)=E_s sigma_x sigma_y`. At zero field it is also the
covariance matrix. The exact derivative is

\[
 \begin{split}
 \frac{d}{ds}G_s(x,y)
 &=\sum_{u<v}E_{uv}
   \{G_s(x,u)G_s(y,v)+G_s(x,v)G_s(y,u)\}
       -U_s(x,y),\\
 U_s(x,y)&=\sum_{u<v}E_{uv}
    [-\kappa_{4,s}(\sigma_x,\sigma_y,\sigma_u,\sigma_v)]\ge0.
 \end{split}
 \tag{SG5}
\]

This follows by differentiating the normalized Gibbs expectation
and expanding the four-point cumulant. The nonnegative sign is the
usual zero-field fourth-Ursell sign, including repeated marks. Thus,
entry by entry,

\[
                 G_s'\le G_s E G_s.
 \tag{SG6}
\]

The initial matrix `G_0` is positive definite because the finite
spin measure has full support. If `rho(G_0 E)<1`, set

\[
 R_s=(I-sG_0E)^{-1}G_0
     =\sum_{k\ge0}s^k(G_0E)^kG_0,
                   \qquad 0\le s\le1.
 \tag{SG7}
\]

The series is entrywise nonnegative. It solves `R_s'=R_s E R_s`
with `R_0=G_0`. The coordinate system `F(G)=GEG` is cooperative
on nonnegative matrices: each output entry is a polynomial with
nonnegative coefficients in the input entries. The ordinary finite
dimensional differential comparison theorem, or its first-crossing
proof with a positive perturbation, therefore gives

\[
 \boxed{\quad G_s\le R_s\quad\text{entrywise},\quad 0\le s\le1.\quad}
 \tag{SG8}
\]

All hypotheses concern the actual graph and couplings. In particular
SG8 does not replace the joined law by independent block marginals.
The independent law appears only at the declared initial point.

For completeness, `G_0 E` is similar to the symmetric matrix
`T=G_0^(1/2) E G_0^(1/2)`. Since `G_0 E` is entrywise nonnegative,
its Perron eigenvalue is its spectral radius and dominates the
absolute values of the other eigenvalues. Thus the assumption in
SG7 also implies `I-T` is positive definite and

\[
 R_1=G_0^{1/2}(I-T)^{-1}G_0^{1/2},\qquad
 \|R_1\|_{\rm op}\le
 \frac{\|G_0\|_{\rm op}}{1-\rho(G_0E)}.
 \tag{SG9}
\]

The *resolvent matrices* have this quadratic-form comparison.
SG8 itself is entrywise, not an asserted Loewner inequality between
the actual Ising covariances. To pass to a norm, use nonnegative
entries and Perron comparison, as in FR3.

The coefficient in SG4 is the physical coupling increment. For
homogeneous nearest-neighbor gluing it is `beta`, not `tanh beta`.
The present derivative proof does not justify replacing it by the
smaller transmission. Such a replacement would need a separate
binary-update or backbone argument.

## 3. Gluing in occurrence coordinates

Partition a finite collection of lattice sites into disjoint cubes.
Before adding cross-cube edges, the law is the product of their free
zero-field Gibbs measures. Let `P` map physical spin coordinates to
the boundary occurrence coordinates used by the cross edges. Repeated
occurrences of one physical corner or edge spin are retained.

For homogeneous cross couplings write

\[
 E=\beta P^{\mathsf T} A P,
 \qquad\Gamma=P G_0P^{\mathsf T},
 \tag{SG10}
\]

where `A` matches the two endpoint occurrences of each cross edge.
Every occurrence is used at most once, so `A` is a symmetric partial
permutation matrix and `||A||op<=1`. Unpaired outer occurrences may
be included with zero rows and columns in `A`.

The nonzero spectra of `G_0 E` and `beta Gamma A` agree. Consequently
a finite matrix test

\[
                 \rho(\beta\Gamma A)<1
 \tag{SG11}
\]

is sufficient for the actual gluing inequality. Projecting the
Neumann series in SG7 gives

\[
 \boxed{\quad
 P G_1P^{\mathsf T}
 \le\Gamma+\beta\Gamma A\Gamma
       +\beta^2\Gamma A\Gamma A\Gamma+\cdots
       =(I-\beta\Gamma A)^{-1}\Gamma
 \quad}
 \tag{SG12}
\]

entrywise. The finite matrices contain only free-child correlations
and the physical edge matching. A positive rational vector can
certify SG11 through a row inequality, just as in FR21. Interval
upper bounds on free-child correlations give a safe nonnegative
majorant, but the actual coupling increment must also be enclosed.

### The full outer matrix

For the eight-cube assembly, split each child's six faces into its
three inner faces `I`, pointing toward the central cut, and its
three outer faces `O`, lying on the parent boundary. Over all eight
children write the initial occurrence covariance as

\[
 \Gamma=
 \begin{pmatrix}\Gamma_{OO}&\Gamma_{OI}\\
                 \Gamma_{IO}&\Gamma_{II}\end{pmatrix}.
 \tag{SG13}
\]

Only the inner occurrences are matched, by `A_I`. The parent
boundary-occurrence covariance is exactly the `OO` block of the
joined covariance. SG12 yields the more informative bound

\[
 \boxed{\quad
 \Gamma_{2n}\le\Gamma_{OO}
    +\beta\Gamma_{OI}A_I
       (I-\beta\Gamma_{II}A_I)^{-1}\Gamma_{IO}.
 \quad}
 \tag{SG14}
\]

Here and below the parent boundary is ordered by its child faces;
a permutation changes no assertion. The product is entrywise
nonnegative by its series expansion. The matrices `Gamma_OI` and
`Gamma_IO` have not been replaced by their largest operator norms.
They measure how the cut feedback reaches the exterior surface.

## 4. The exact feedback parameter for eight equal cubes

Reflect the coordinate axes inside each child so that its three
inner faces are always the coordinate planes at local coordinate
one. These transformations are symmetries of the free child law.
In these coordinates

\[
              \Gamma_{II}=I_8\otimes\Gamma_n^{(3)}.
 \tag{SG15}
\]

The matching `A_I` sends an occurrence to the same local face and
the same two tangential coordinates in the neighboring child. All
inner occurrences are paired. If `v>0` is the Perron vector of
`Gamma_n^(3)`, the vector consisting of eight copies of `v` is
fixed by `A_I`. It is therefore a strictly positive eigenvector of
`Gamma_II A_I` with eigenvalue `lambda_max(Gamma_n^(3))`.
Perron--Frobenius gives the exact identity

\[
 \boxed{\quad
 \rho(\beta\Gamma_{II}A_I)
      =\beta\lambda_{\max}(\Gamma_n^{(3)})=q_n.
 \quad}
 \tag{SG16}
\]

This uses identical children and the actual reflection-matched
geometry. It is not a statement for an arbitrary interface matrix.

For `q_n<1`, project the symmetric resolvent in SG9 to the complete
child face frame. Its nonzero feedback eigenvalues are those in
SG16, while the initial complete-frame norm is
`lambda_max(Gamma_n)`. Thus SG12 and Perron comparison imply

\[
 \lambda_{\max}(\Gamma_{2n})
 \le\frac{\lambda_{\max}(\Gamma_n)}{1-q_n}.
 \tag{SG17}
\]

Multiplying by `beta^2/(2n)` proves SG2. As a conditional analytic
induction statement, a scale-independent bound `q_n<=q<1/2`
would contract `c_n` at geometric scales by `1/[2(1-q)]<1`.
The next section shows why that particular premise is unavailable
at the original critical point.

## 5. Why the scalar contraction cannot hold at criticality

First consider the stronger full-face inequality at any fixed n:

\[
                    \beta\lambda_{\max}(\Gamma_n)<1.
 \tag{SG18}
\]

Tile successively larger free boxes by translates of the n-cube.
The initial full physical covariance is block diagonal, with
operator norm `B_n=||G^f_{I_n}||op`, independent of the number of
tiles. The corresponding initial face matrix is block diagonal
with norm `lambda_max(Gamma_n)`. Because the cut matching always
has norm at most one, the symmetric feedback matrix has norm at
most `beta lambda_max(Gamma_n)`. SG8--SG9 imply the volume-uniform
bound

\[
 \|G^{\rm f}_{\Lambda}\|_{\rm op}
 \le\frac{B_n}{1-\beta\lambda_{\max}(\Gamma_n)}=:B<\infty
 \tag{SG19}
\]

for all these tiled boxes. Take free exhaustion at fixed source
support. The same quadratic bound holds in the infinite free state.
For indicators of increasing boxes, translation invariance and
nonnegative correlations give

\[
 \sum_{z\in\mathbb Z^3}G_\beta^{\rm f}(0,z)
 =\lim_{L\to\infty}\frac1{|\Lambda_L|}
       \sum_{x,y\in\Lambda_L}G_\beta^{\rm f}(x,y)
 \le B.
 \tag{SG20}
\]

The equality follows by the usual intersection weights
`|Lambda_L intersection (Lambda_L-z)|/|Lambda_L|`, which tend to
one for each fixed z; positivity justifies the limit.

Here is also a direct reason SG18 is a strict subcritical criterion,
without inserting a critical power law. At finite volume, DSS (or
positive-field GHS) bounds the derivative of a spin mean in a
uniform nonnegative field by its zero-field susceptibility row.
The latter is at most the infinite free susceptibility in SG20.
Integrating from field zero gives `m_beta(h)<=Bh`, and taking the
infinite-volume limit followed by `h down to 0` gives zero
spontaneous magnetization. The usual positive-field limiting
prescription is the plus state, as in the original critical
definition.

If SG18 held at `beta_c`, the strict finite inequality would persist
at some `beta'>beta_c`, since its finite covariance entries depend
continuously on beta. Repeating SG19--SG20 there would force zero
spontaneous magnetization above `beta_c`, a contradiction. The same
argument excludes SG18 for every `beta>=beta_c`. In particular

\[
 \boxed{\quad
        \beta_c\lambda_{\max}(\Gamma_n)\ge1.
 \quad}
 \tag{SG21}
\]

To pass to three faces, partition the six-face frame into three
adjacent faces and the opposite three faces. The two diagonal
blocks are related by inversion and have the same norm
`lambda_max(Gamma_n^(3))`. Covariance Cauchy--Schwarz, or FR10
with two blocks, gives

\[
              \lambda_{\max}(\Gamma_n)
              \le2\lambda_{\max}(\Gamma_n^{(3)}).
 \tag{SG22}
\]

Combining SG21 and SG22 proves `q_n>=1/2`. Thus the coefficient
in SG2 is at least one whenever that formula is available; if
`q_n>=1`, the Gaussian resolvent has already ceased to provide a
finite endpoint bound. Neither case proves a decreasing scalar
surface norm from one scale to the next.

This does not prohibit `lambda_max(Gamma_n)=o(n)`: SG21 is only a
constant lower bound on that unnormalized spectral radius. It also
does not rule out use of the outer matrix SG14, surface-selective
positive vectors, a different decomposition, or retained nonlinear
four-point response. No statement about all possible finite-scale
inductions is intended.

## 6. The precise nonlinear term omitted by the resolvent

The exact SG5 is the matrix equation

\[
                         G_s'=G_s E G_s-U_s.
 \tag{SG23}
\]

For every fixed nonnegative source vector `w`, its variance therefore
satisfies the exact scalar identity

\[
 \frac{d}{ds}(w^{\mathsf T}G_sw)
 =w^{\mathsf T}G_sEG_sw
   -\sum_{u<v}E_{uv}
       [-\kappa_{4,s}(X_w,X_w,\sigma_u,\sigma_v)].
 \tag{SG24}
\]

The second term is a nonnegative mixed fourth-defect contraction in
the *same intermediate joined law*. A finite lower certificate for
it can reduce the Gaussian feedback. The source-cone and common-law
mixed-moment machinery developed elsewhere in this unit has the
right kind of observable for this correction. A separately optimized
child cumulant or an unrelated replica law is not its value.

The entries of `U_s` are nonnegative, but `U_s` has not been shown
positive semidefinite. Thus SG23 cannot be turned into a signed
operator or Loewner improvement merely by dropping its source
restriction. That distinction matters for the weighted spectral
target in FR.

The next finite target is consequently more specific than a scalar
Perron bound on the child. One can retain the actual matrices in
SG14 and pay their outer-to-inner response, or keep enough of SG24
to compensate the feedback that the Gaussian comparison loses.
The present note proves the finite bridge and its critical scalar
obstruction; it does not yet supply either missing all-scale input.

## Sources and scope

- [free-surface-response-gate.md](free-surface-response-gate.md),
  FR1--FR7 and FR10: exact conditional/free-cube comparison,
  occurrence normalization and covariance block control. These
  existing results are used without rerunning their proofs.
- Camia, Jiang and Newman,
  [Monotonicity of Ursell functions in the Ising model](https://arxiv.org/html/2207.12247v2),
  equation (6), Theorem 1 and Remark 1: the zero-field even-Ursell
  signs, including repeated marks. Only the fourth-order sign is
  needed in SG5; the gluing argument is derived above.
- Ding, Song and Sun,
  [A New Correlation Inequality for Ising Models with External Fields](https://arxiv.org/pdf/2107.09243v3),
  Corollary 1.3: covariance domination under finite one-spin fields,
  already adopted with its precise pair-Ising scope in FR.
- Duminil-Copin and Tassion,
  [A new proof of the sharpness of the phase transition for Bernoulli percolation and the Ising model](https://arxiv.org/html/1502.03050v3),
  Section 2 and Theorem 2.1: the standard critical prescription and
  positive spontaneous magnetization above beta_c. SG19--SG21 give
  the required finite-block exclusion directly, rather than assuming
  a numerical critical coupling or a surface exponent.

A bounded source search did not provide a rigorous critical
three-dimensional free-surface rate sufficient for FR15 or FR17.
No claim of an exhaustive literature search is made. The new finite
gluing and obstruction statements do not depend on such a rate.
