# Higher replica products have an unconditional white-noise normalization

Date: 2026-10-29, America/Los_Angeles. Twelfth exploration batch.
Starting main: 40a552f42f1e9cab3f39244c310d57bcc18f3796.
The research lead read the root guide and complete unit entry.
Other units remain read-only. These are author derivations from
the stated original-model inequalities, without independent review,
formal certification, or a literature-priority claim.

## 1. The normalization hierarchy

Take independent copies of the prescribed critical nearest-neighbor
Ising free state on \(\mathbb Z^3\). For a nonempty finite replica
label set \(A\), write
\[
 \tau_x^A=\prod_{a\in A}\sigma_x^a,\qquad k(A)=|A|,\qquad
 B_{k,R}=\sum_{|z|_\infty\le R}G(z)^k,\qquad
 G(z)=E\sigma_0\sigma_z .
 \tag{HR1}
\]
Thus \(B_{1,R}=\chi_R\) and \(B_{2,R}\) is the preceding
two-replica bubble. None of the \(B_{k,R}\) in this note is a
Binder cumulant. Define
\[
 \mathcal T_R^A(f)=\frac1{\sqrt{R^3B_{k(A),R}}}
                         \sum_x f(x/R)\tau_x^A,\qquad R\ge1 .
 \tag{HR2}
\]
All radii are real; cube sums have their literal lattice meaning.

**Unconditional higher-replica theorem.** For every fixed finite
collection of distinct label sets with \(k(A)\ge3\),
\[
                  (\mathcal T_R^A)_A
                         \ \Longrightarrow\ (W^A)_A
          \quad\hbox{in a finite product of }\mathcal S'(\mathbb R^3),
 \tag{HR3}
\]
where the \(W^A\) are independent unit white noises.
Every fixed Schwartz mixed moment converges along all real scales.
No regular-variation premise, two-replica \(Q_R\)-collapse, magnetic
limit, or pointwise critical exponent is assumed.

There are also direct finite moment errors. For fixed \(m\), labels
and real Schwartz probes, the difference from the corresponding
white-noise mixed moment is at most
\[
 C_{m,\mathbf A,M}\prod_{j=1}^m b_M(f_j)
 \begin{cases}
   [\log(2+R)]^{-1/4},& k(A_j)\ge3,\\
   R^{-1/2},& k(A_j)\ge4\text{ for all }j,
 \end{cases}
 \qquad
 a_M(f)=\sup_u(1+|u|_2^2)^M|f(u)|,\qquad
 b_M(f)=\max_{|\alpha|\le2}a_M(\partial^\alpha f).
 \tag{HR4}
\]
For the comparison at the actual covariance, \(a_M\) suffices;
the white covariance replacement uses \(b_M\). These rates are
not claimed optimal. A uniform factorial dependence on \(m\)
or an arbitrary-strength exponential-moment bound is not asserted.

The exact fixed-amplitude consequences are:

* For every \(k\ge4\),
  \[
      1\le b_k:=\sum_{z\in\mathbb Z^3}G(z)^k<\infty,\qquad
      b_k^{-1/2}R^{-3/2}\sum_xf(x/R)\tau_x^A
                           \Rightarrow W^A(f).
   \tag{HR5}
  \]
  This is a fixed pure-power normalization for the original
  higher-replica composite, with an explicit convergent lattice
  correlation sum as its amplitude.
* For \(k=3\), \(B_{3,R}\) is slowly varying, with a quantitative
  fixed-ratio estimate proved below. Whether \(b_3<\infty\) is
  not decided here. The pure normalization \(R^{-3/2}\)
  gives a nonzero tight field exactly when \(b_3<\infty\).
  If \(B_{3,R}\to\infty\), its canonical normalization in
  (HR2) is still white, while \(R^{-3/2}\sum f\tau^A\)
  is not tight for a nonzero nonnegative test.

The higher noises are jointly independent of every actual
joint scaling limit of the constituent magnetic fields and
their two-replica overlap fields, with mixed moments whenever
those lower fields have their existing moment bounds.
Section 8 proves a stronger bounded-test factorization directly
on the original configuration spaces. It does not assert
independence from arbitrary nonseparable functions of all full
spin configurations, which determine every composite.

The new result therefore separates three regimes:
the unresolved two-replica branch, the marginal cubic
normalizer, and the fixed central-limit normalizer for
four or more replicas. It does not identify the original
one-replica magnetic law.

## 2. Original-model inputs and a cubic Hardy estimate

The inputs already used in RO and QW are
\[
 0\le G(z)\le\frac{C}{1+|z|_\infty},\qquad
 G(z)\le\frac{C\chi_r}{r^3}\quad(|z|_\infty=r\ge1),
 \tag{HR6}
\]
\[
 \chi_L\le C(L/r)^2\chi_r,\qquad
 G(z)\le\frac{C\chi_r}{r^2|z|_\infty}
                \quad(|z|_\infty\ge r\ge1).
 \tag{HR7}
\]
They are the actual infrared, MMS mass, and sliding-scale
infrared inequalities. We also use spin-flip symmetry, original
Ising GKS, and its Wick upper bound, including repeated site
occurrences. The moment argument will keep those separate
from the Gaussian comparison diagrams.

The following estimate pays the critical cubic case:
\[
 \boxed{\quad
  \left(\frac{\chi_R}{R^2}\right)^3\log(2+R)
                         \le C B_{3,R}.
 \quad}
 \tag{HR8}
\]
Here is a dyadic proof. Put \(J=\lfloor\log_2R\rfloor\),
let \(S_0=B_1\), \(S_\ell=B_{2^\ell}\setminus B_{2^{\ell-1}}\)
for \(\ell\ge1\), and set
\[
            b_\ell=\sum_{z\in S_\ell}G(z)^3 .
 \]
Hölder on each shell gives
\[
 \sum_{z\in S_\ell}G(z)
                       \le C\,2^{2\ell}b_\ell^{1/3}.
 \]
Consequently
\[
 \frac{\chi_{2^j}}{2^{2j}}
       \le C\sum_{\ell=0}^j2^{-2(j-\ell)}b_\ell^{1/3}.
 \tag{HR9}
\]
The sequence \(2^{-2n}\mathbf1_{n\ge0}\) is summable.
The elementary convolution inequality on \(\ell^3\),
obtained by Minkowski followed by summation, gives
\[
 \sum_{j=0}^J\left(\frac{\chi_{2^j}}{2^{2j}}\right)^3
                         \le C\sum_{\ell=0}^J b_\ell
                         \le C B_{3,R}.
 \tag{HR10}
\]
On the other hand, the first inequality in (HR7) implies
\(\chi_{2^j}/2^{2j}\ge c\chi_R/R^2\) for every \(j\le J\).
There are order \(\log(2+R)\) such terms, proving (HR8).
No assumed radial exponent enters this estimate.

An infrared splitting gives another useful bound:
\[
                         B_{2,R}^2\le C\chi_R.
 \tag{HR11}
\]
Indeed, for \(1\le L\le R\), the part of \(B_{2,R}\)
inside \(B_L\) is at most \(CL\), by (HR6). Outside,
\(G^2\le (C/L)G\), so
\(B_{2,R}\le C(L+\chi_R/L)\).
Choose \(L\asymp\sqrt{\chi_R}\) if it is at most \(R\).
If it exceeds \(R\), use \(B_{2,R}\le CR\le C\sqrt{\chi_R}\).
Rounding and bounded radii only change the constant.

Combining (HR8) and (HR11) yields
\[
 \boxed{\quad
 D_{3,R}:=\frac{B_{2,R}^3}{R^3B_{3,R}^2}
       \le\frac{C}{\sqrt{\log(2+R)}\,B_{3,R}^{3/2}}
       \le\frac{C}{\sqrt{\log(2+R)}}.
 \quad}
 \tag{HR12}
\]
This is the small contraction parameter used below.
It vanishes whether \(B_{3,R}\) converges or diverges.
The two-replica signal \(Q_R=\chi_R^2/(R^3B_{2,R})\)
is not substituted for it and need not tend to zero.

## 3. Cubic slow variation and white covariance

The elementary bounds are
\[
 1\le B_{3,R}\le C\log(2+R),\qquad
 1\le B_{k,R}\le b_k<\infty\quad(k\ge4),
 \tag{HR13}
\]
with
\[
               0\le b_k-B_{k,R}\le C_k R^{3-k}
                         \quad(k\ge4,\ R\ge1).
 \tag{HR14}
\]
These follow by summing the powers of (HR6).

For \(L\ge R\), the second inequality in (HR7) gives
\[
 B_{3,L}-B_{3,R}
       \le C\left(\frac{\chi_R}{R^2}\right)^3
                           [1+\log(L/R)] .
 \]
Together with (HR8),
\[
 \boxed{\quad
 0\le\frac{B_{3,L}}{B_{3,R}}-1
       \le\frac{C[1+\log(L/R)]}{\log(2+R)}.
 \quad}
 \tag{HR15}
\]
The harmless one allows every real radius and lattice rounding.
In particular \(B_{3,R}\) is slowly varying along all real
scales. This conclusion does not decide whether its limit
is finite.

Distinct label sets have exactly zero cross-covariance:
some replica occurs only once in the product of the two
composites. Equal labels have the covariance
\[
 C_{k,R}(f,g)=\frac1{R^3B_{k,R}}
       \sum_{x,y}f(x/R)g(y/R)G(x-y)^k .
 \tag{HR16}
\]
For fixed real Schwartz probes,
\[
 \boxed{\quad
 \left|C_{k,R}(f,g)-\int fg\right|
       \le C_{f,g,k}
       \begin{cases}
          [\log(2+R)]^{-1},&k=3,\\
          R^{-1},&k=4,\\
          R^{-2}\log(2+R),&k=5,\\
          R^{-2},&k\ge6 .
       \end{cases}
 \quad}
 \tag{HR17}
\]
The constants are controlled by finitely many Schwartz
seminorms, including derivatives through order two.

To prove this, write
\[
 A_R(u)=R^{-3}\sum_xf(x/R)g(x/R-u),\qquad
 C_{k,R}=B_{k,R}^{-1}\sum_zG(z)^k A_R(z/R).
 \tag{HR18}
\]
The \(A_R\) have uniform Schwartz bounds and two-derivative
bounds. Symmetric-cell quadrature gives
\(A_R(0)=\int fg+O(R^{-2})\).
Inside \(B_R\), the mass normalized by \(B_{k,R}\) is
exactly one. Evenness of \(G^k\) cancels the first derivative
of \(A_R\), leaving the cost
\[
 \frac1{B_{k,R}}\sum_{|z|_\infty\le R}
                  G(z)^k\frac{|z|_\infty^2}{R^2}.
 \tag{HR19}
\]
Outside \(B_R\), use the Schwartz decay of \(A_R(z/R)\).

For \(k=3\), the region \(r=|z|_\infty\le\sqrt R\)
costs at most \(R^{-1}\) in (HR19).
On \(\sqrt R<r\le R\), (HR6) and (HR8) at radius \(r\)
give
\[
 G(z)^3\le\frac{C\chi_r^3}{r^9}
          \le\frac{C B_{3,r}}{r^3\log(2+r)}
          \le\frac{C B_{3,R}}{r^3\log(2+R)} .
 \tag{HR20}
\]
There are \(O(r^2)\) sites on a cube shell. Summing its
contribution to (HR19) gives \(O(1/\log(2+R))\).
For the outer region use (HR7) at \(R\):
the Schwartz-weighted shell sum is at most
\(C(\chi_R/R^2)^3/B_{3,R}\), which has the same bound
by (HR8). This proves the first line of (HR17).

For \(k\ge4\), use \(B_{k,R}\ge1\) and (HR6) directly.
The inner weighted shell sum is
\[
              \frac C{R^2}\sum_{r\le R}r^{4-k},
 \]
and the outer weighted sum is \(O(R^{3-k})\).
They give the other three lines of (HR17).

## 4. Typed covariance tensors and their contractions

We use a Hilbert-space device only to bound actual positive
Wick diagrams; the spin law is not replaced by a Gaussian law.
Let \(\mathcal H\) be the real Hilbert space generated by
vectors \(h_x\) with
\(\langle h_x,h_y\rangle=G(x-y)\).
It exists because \(G\) is a covariance. For a label set \(A\),
take a separate copy \(\mathcal H_a\) for each \(a\in A\), and
define the typed tensor
\[
 F_{A,R}(f)=\frac1{\sqrt{R^3B_{k,R}}}
                     \sum_x f(x/R)
                              \bigotimes_{a\in A}h_x^{(a)} .
 \tag{HR21}
\]
Its squared norm is \(C_{k,R}(f,f)\).
The word typed means that only slots of the same replica
color are paired. No symmetrization or factorial convention
for a stochastic integral is needed.

To handle all Schwartz sources, use QW's positive definite
envelope \(w_R(x)=(1+|x/R|_2^2)^{-M}\), \(M\ge4\).
Write \(T_{j,R}=\sum_xw_R(x)G(x)^j\).
The previously proved covariance convolution maximum
and the shell bounds give
\[
 \begin{split}
 &\sum_xw_R(x)\le C_MR^3,\qquad
 T_{2,R}\le C_MB_{2,R}\le C_MR,\\
 &T_{3,R}\le C_MB_{3,R}\le C_M\log(2+R),\qquad
 T_{j,R}\le C_{M,j}\quad(j\ge4).
 \end{split}
 \tag{HR22}
\]
For \(j=3\), the infrared outer tail adds only a constant
to \(B_{3,R}\), which is at least one.
Every integer power \(G^j\) is itself a covariance, of
the product of \(j\) independent replicas. Thus QW12
applies to every power used here.

For a finite lattice set, let
\[
 A_j(x,y)=w_R(x)^{1/2}G(x-y)^j w_R(y)^{1/2}.
 \]
These are positive semidefinite matrices, and
\[
       \|A_j\|_{\rm op}\le T_{j,R},\qquad
       \operatorname{tr}A_j^2\le C_MR^3T_{2j,R}.
 \tag{HR23}
\]
The bounds are uniform over that finite set, so monotone
limits pay every nonnegative diagram sum.

Contract \(r\) slots of \(F_{A,R}(f)\) with the same
slots of another copy, where \(1\le r\le k-1\).
Taking the squared tensor norm gives exactly
\[
 \begin{split}
 \|F_{A,R}(f)\otimes_rF_{A,R}(f)\|^2
 =\frac1{R^6B_{k,R}^2}
   \sum_{x,y,u,v}&f(x/R)f(y/R)f(u/R)f(v/R)\\
       {}\times&G(x-y)^rG(u-v)^r
         G(x-u)^{k-r}G(y-v)^{k-r}.
 \end{split}
 \tag{HR24}
\]
For signed \(f\), taking absolute values bounds it by
the same expression with the positive envelope.
With \(p=\max(r,k-r)\), \(q=\min(r,k-r)\), its matrix
sum is a trace of \(A_pA_qA_pA_q\).
Since
\(\operatorname{tr}(ABAB)=\|A^{1/2}BA^{1/2}\|_{\rm HS}^2
\le\|A\|_{\rm op}^2\operatorname{tr}B^2\),
(HR23) proves
\[
 \boxed{\quad
 \|F_{A,R}(f)\otimes_rF_{A,R}(f)\|^2
       \le C_{k,M}a_M(f)^4
                 \frac{T_{p,R}^2T_{2q,R}}{R^3B_{k,R}^2}.
 \quad}
 \tag{HR25}
\]

For \(k=3\), the last ratio is bounded by \(C D_{3,R}\).
For \(k=4\), the \(r=2\) case is \(O(R^{-1})\);
the \(r=1,3\) cases are
\(O(R^{-2}\log(2+R)^2)\), hence also \(O(R^{-1})\).
For \(k\ge5\), the cases with \(q=1\) are \(O(R^{-2})\);
those with \(q\ge2\) are \(O(R^{-3})\), except for a
possible \(O(R^{-3}\log(2+R)^2)\), still \(O(R^{-2})\).
Therefore every proper self-contraction satisfies
\[
 \|F_{A,R}(f)\otimes_rF_{A,R}(f)\|^2
                \le C_{k,M}a_M(f)^4\delta_{k,R},
 \quad
 \delta_{k,R}=
 \begin{cases}
   D_{3,R},&k=3,\\
   R^{-1},&k=4,\\
   R^{-2},&k\ge5 .
 \end{cases}
 \tag{HR26}
\]
This is an original-correlation estimate, including all
short-distance diagonals.

## 5. Every non-pair diagram has a paid small contraction

We record the elementary tensor facts needed for the
diagram passage. If two tensors share a set \(S\) of
typed slots, Cauchy--Schwarz in a tensor-product orthonormal
basis gives
\[
               \|F\otimes_S H\|\le\|F\|\,\|H\|.
 \tag{HR27}
\]
The squared norm can also be written as
\[
 \|F\otimes_S H\|^2
       =\left\langle
          F\otimes_{A\setminus S}F,\
          H\otimes_{B\setminus S}H
          \right\rangle ,
 \tag{HR28}
\]
after ordering the two surviving copies of each \(S\)-slot
consistently. This equality is checked by expanding both
sides in the same basis. If \(S=B\), the second tensor
on the right is simply \(H\otimes H\), of norm \(\|H\|^2\).
The same conventions apply when \(S=A\).

A complete pairing diagram is a network of these tensors,
with each slot paired once to an equal-color slot of another
vertex. Its absolute scalar value is at most the product
of their norms. To prove this without a graph estimate,
merge any two vertices, contracting all edges between
them. Equation (HR27) bounds the new tensor norm by the
product of the old ones. Repeat; all edges internal to a
merged block have already been contracted, so no self-loop
is introduced. The final contraction is a scalar.
If a specified pair is merged first, its contraction norm
can be retained as the improved factor.

A leading component is two vertices whose entire slot
sets are paired to each other. They necessarily have the
same replica label set. Every other connected component
has at least three vertices, and therefore has a vertex
\(i\) connected to two different vertices.
Choose one neighbor \(j\), and let \(S\) be all their
common paired slots. Then
\[
                      1\le |S|<k(A_i).
 \]
The contraction in (HR28) is proper on the \(i\)-side.
If it is proper on both sides, (HR26)--(HR28) bound
its norm by
\[
        C a_M(f_i)a_M(f_j)
                   (\delta_{k(A_i),R}\delta_{k(A_j),R})^{1/4}.
 \tag{HR29}
\]
If \(S=A_j\), then \(k(A_i)>k(A_j)\), and the bound is
\[
        C a_M(f_i)a_M(f_j)\delta_{k(A_i),R}^{1/4}.
 \tag{HR30}
\]
All other vertices cost only their uniformly bounded
tensor norms.

Since every cardinality is at least three, (HR12),
(HR26), and these two cases show that every nonleading
diagram is bounded by
\[
                    C_{\mathbf A,M}\prod_i a_M(f_i)
                               [\log(2+R)]^{-1/4}.
 \tag{HR31}
\]
For (HR30), the larger cardinality is at least four,
so its power decay is stronger than this logarithmic bound.
If all cardinalities are at least four, (HR29) is
\(O(R^{-1/2})\); in (HR30), the larger cardinality is
then at least five and gives the same \(O(R^{-1/2})\).
This proves the improved nonleading-diagram rate.

Only the finite number of slots and diagrams enters the
constant. In particular no large-order analytic series
is being summed.

## 6. The original-spin GKS/Wick squeeze

For fixed occurrence labels \(A_1,\ldots,A_m\) and sites
\(x_1,\ldots,x_m\), the exact original-spin factor is
\[
        P(\mathbf x)=
          \prod_a E\prod_{\{j:a\in A_j\}}\sigma_{x_j}.
 \tag{HR32}
\]
If some color has odd incidence, it is zero. The leading
Gaussian Wick polynomial is also zero, since pairing only
equal label sets would force every color incidence even.

Otherwise apply the original Ising Wick upper bound to
each color. A choice of color matchings gives exactly a
typed tensor diagram of Section 5. Let \(\mathcal D\)
be all these legal diagrams and \(\mathcal L\) the
diagrams whose every component is a full two-vertex pair.
Then
\[
                0\le P\le\sum_{D\in\mathcal D}D,
                 \qquad P\ge\max_{L\in\mathcal L}L.
 \tag{HR33}
\]
The second inequality is repeated original-spin GKS,
for each chosen color matching, multiplied over replicas.
It remains valid at repeated sites.

The leading sum \(\sum_{L\in\mathcal L}L\), after summing
the spatial source weights and normalizations, is exactly
the mixed Gaussian Wick moment with covariance (HR16),
and zero cross-covariance between different label sets.
For nonnegative numbers,
\[
        \sum_iL_i-\max_iL_i\le\sum_{i<j}\sqrt{L_iL_j}.
 \tag{HR34}
\]
Thus we must also control the geometric means of distinct
leading diagrams.

For each label set \(A\), choose one distinguished color
\(a(A)\). Let \(\pi_A,\pi'_A\) be the pairings of the
occurrences of \(A\) in \(L,L'\). Construct a legal diagram
\(D_1\) by using \(\pi_A\) in color \(a(A)\) and
\(\pi'_A\) in every other color of \(A\). Construct \(D_2\)
by exchanging those choices. Occurrence sets belonging
to different labels are disjoint even when their replica
colors overlap, so both choices assemble legal full color
matchings. Their weights obey exactly
\[
                           D_1D_2=LL'.
 \tag{HR35}
\]
If \(L\ne L'\), some \(\pi_A\ne\pi'_A\). Since
\(|A|\ge3\), both the distinguished-color group and its
complement are nonempty; the union contains a component
of at least four vertices. Both \(D_1,D_2\) are nonleading.

Multiply by the absolute source weights. Cauchy--Schwarz
in the complete site sum bounds the integral of
\(\sqrt{LL'}\) by the geometric mean of the integrated
\(D_1,D_2\). Section 5 pays both. This argument also
handles odd cardinalities: a geometric mean need not
itself be a legal integer-edge diagram.

Consequently
\[
 \begin{split}
 \left|E\prod_{j=1}^m\mathcal T_R^{A_j}(f_j)
            -E\prod_{j=1}^m Z_R^{A_j}(f_j)\right|
       \le C_{m,\mathbf A,M}\prod_j a_M(f_j)
       \begin{cases}
          [\log(2+R)]^{-1/4},&\min_j k(A_j)\ge3,\\
          R^{-1/2},&\min_j k(A_j)\ge4 .
       \end{cases}
 \end{split}
 \tag{HR36}
\]
Here \(Z_R^A\) denotes the Gaussian family with actual
covariance (HR16). Orders zero, one, and two agree
exactly before the covariance replacement.
For signed profiles the argument applies to the absolute
coefficient product after the pointwise squeeze; no
positivity of the probes is assumed in (HR36).

Equation (HR17) pays the covariance replacement in each
fixed Gaussian Wick polynomial and gives (HR4).
This is a direct original-spin comparison. A Gaussian
chaos central-limit theorem is not being substituted
for a theorem about the Ising products.

## 7. Field convergence and the fixed-amplitude alternatives

The diagram norm bound without a small factor gives,
for every fixed \(p<\infty\),
\[
         \sup_{R\ge1}\|\mathcal T_R^A(f)\|_p
                                  \le C_{p,A,M}a_M(f).
 \tag{HR37}
\]
For even integer powers use the original Wick upper bound
and the finite legal-diagram count. Other powers follow
by moment interpolation. The bound for the absolute source
also controls signed profiles.

In particular the second-moment Schwartz-seminorm bound
gives tightness in \(\mathcal S'\), by the same nuclear-space
criterion used in RO. A finite product of these families
is jointly tight. Equation (HR36), together with covariance
convergence, shows that every finite linear combination of
probes has all moments converging to those of the specified
Gaussian vector. Gaussian moment determinacy identifies
every subsequential probe law. Thus the only subsequential
field limit is (HR3), and convergence holds along all real
scales. Higher uniform moments give the complete
Schwartz mixed-moment assertion.

For \(k\ge4\), (HR14) makes the conversion from \(B_{k,R}\)
to \(b_k\) deterministic and convergent, proving (HR5).
The same conclusion holds for \(k=3\) if \(b_3<\infty\).
The amplitude is an original lattice correlation sum;
it is not specified by a continuum magnetic exponent.

If \(B_{3,R}\to\infty\), let \(f\) be nonzero, nonnegative,
and smooth with compact support. Since
\(\mathcal T_R^A(f)\Rightarrow N(0,\int f^2)\),
the identity
\[
       R^{-3/2}\sum_xf(x/R)\tau_x^A
                         =\sqrt{B_{3,R}}\,\mathcal T_R^A(f)
 \tag{HR38}
\]
implies non-tightness. For example choose \(a>0\) for which
the limiting Gaussian has positive probability outside
\([-a,a]\); then the left side exceeds
\(a\sqrt{B_{3,R}}\) with a probability bounded away from zero.

More generally, \(R^{-q}\sum f\tau^A\) cannot have a
nonzero tight limit at a pure power \(q\ne3/2\), for
any fixed \(k\ge3\). If \(q>3/2\), (HR13) and the
second-moment estimate give convergence to zero.
If \(q<3/2\), its deterministic multiplier of the
canonical field tends to infinity, giving the same
non-tightness argument. Thus the cubic question is
precisely whether the fixed amplitude \(b_3\) is finite,
whereas all higher fixed amplitudes are already finite.

As a conditional comparison with PI, an actual unit
magnetic covariance limit with \(\Delta>1/2\) yields
\(G(z)\sim c^{-2}|z|^{-2\Delta}\), uniformly in direction,
by PI48. Then \(b_3<\infty\), so all ranks \(k\ge3\)
have the fixed normalizer (HR5). At the boundary
\(\Delta=1/2\), the same premise gives instead
\[
                     B_{3,R}\sim4\pi c^{-6}\log R,
 \tag{HR39}
\]
and the cubic normalizer is
\(c^3R^{-3/2}/\sqrt{4\pi\log R}\).
Neither magnetic covariance premise is established here.
The original problem requires \(\Delta>1/2\); its
fixed magnetic amplitude remains a different obligation.

## 8. Box norms pay independence from the lower replica observables

The pair-overlap operator argument in RJ does not directly
apply to an arbitrary hypergraph of higher labels. A
multi-coordinate version of its copying step does.

Fix a higher label \(A=\{a_1,\ldots,a_k\}\), and a bounded
continuous test \(H\) of its distribution field, or of
finitely many Schwartz probes. Put
\[
 h=EH(W^A),\qquad
 K_R(s_1,\ldots,s_k)
                   =H(\mathcal T_R^A(s_1,\ldots,s_k))-h .
 \tag{HR40}
\]
For independent pairs of full configurations
\((s_j^0,s_j^1)\), define its box quantity
\[
 \|K_R\|_\Box^{2^k}
    =E\prod_{\epsilon\in\{0,1\}^k}
          \mathcal C^{|\epsilon|}
               K_R(s_1^{\epsilon_1},\ldots,s_k^{\epsilon_k}),
 \tag{HR41}
\]
where \(\mathcal C\) denotes complex conjugation.
Successive integrations group the expression into a
squared modulus, so it is real and nonnegative.
Repeated Cauchy--Schwarz, one coordinate at a time, gives
\[
 \left|E K_R(s_1,\ldots,s_k)
                       \prod_{j=1}^k U_j(s_{[k]\setminus\{j\}})\right|
          \le\|K_R\|_\Box\prod_{j=1}^k\|U_j\|_\infty .
 \tag{HR42}
\]
One explicit way to see the iteration is to normalize
each \(\|U_j\|_\infty\) to one. In the \(j\)-th
Cauchy--Schwarz step the factor omitting coordinate
\(j\) is removed, and the integration over that coordinate
is duplicated. After all \(k\) steps the remaining
expression is exactly (HR41).
Any finite product of bounded functions of proper
subsets of the coordinates can be grouped into the
form in (HR42), by assigning each factor to one
coordinate that it omits.

Every corner \(\epsilon\) in (HR41) uses a different
replica label set
\[
               A_\epsilon=\{(a_j,\epsilon_j):1\le j\le k\}.
 \]
All have cardinality \(k\ge3\), and the label sets are
distinct. Applying the already proved joint theorem
(HR3) to all \(2^k\) corners makes their field limits
independent white noises. Each centered limiting factor
has expectation zero. Boundedness justifies passage to
the product expectation, so
\[
                             \|K_R\|_\Box\longrightarrow0 .
 \tag{HR43}
\]
This is an actual configuration-space estimate. The
copies are independent original spin replicas, not
independent values of overlapping finite-scale fields.

### 8.1 Descending-cardinality telescoping

Let \(\mathcal A\) be a finite collection of distinct
higher labels, and let \(H_A\) be fixed bounded
continuous tests. Let
\[
        U_R=\prod_{B\in\mathcal B}U_{B,R}
              ((\sigma^a)_{a\in B}),\qquad |B|\le2,
 \tag{HR44}
\]
where \(\mathcal B\) is finite and the factors are
arbitrary measurable functions of the full indicated
configurations with uniformly bounded sup norms.
They may depend on \(R\). Then
\[
 \boxed{\quad
 E\left[U_R\prod_{A\in\mathcal A}H_A(\mathcal T_R^A)\right]
        -(EU_R)\prod_{A\in\mathcal A}EH_A(W^A)
                                  \longrightarrow0 .
 \quad}
 \tag{HR45}
\]
The convergence is uniform over the \(U_{B,R}\) when
their fixed sup-norm bounds are specified.

Order the higher labels in nonincreasing cardinality,
and telescope their factors into their white-noise
means in that order. In a term whose current centered
label is \(A\), condition on all replicas outside \(A\).
No remaining actual higher label strictly contains \(A\):
such a label was replaced earlier. Every other remaining
factor therefore depends on a proper subset of \(A\),
or only on the conditioned configurations.
The factors in (HR44) also depend on proper subsets
because \(|A|\ge3\).
Apply (HR42), and then (HR43), with all bounded factors
grouped by an omitted coordinate. The bound is uniform
in the conditioned configurations. Summing the finitely
many telescope terms proves (HR45).

Individually \(L^2\)-bounded one-replica functions can
be inserted as additional vertex factors. To prove it,
truncate each at level \(L\). With all other nonvertex
factors bounded, replica independence bounds the removed
tail by
\[
 E[|F_a|\mathbf1_{|F_a|>L}]
                    \prod_{b\ne a}E|F_b|
       \le L^{-1}\|F_a\|_2^2\prod_{b\ne a}\|F_b\|_2.
 \]
First use (HR45) for the bounded truncations, then
send \(L\to\infty\). No independence between the
finite-scale higher and lower fields is presumed.

### 8.2 Joint magnetic and pair-overlap scaling limits

Take any actual joint convergent subsequence of:

* one-replica magnetic fields, each measurable from its
  own original configuration; and
* any finite collection of two-replica overlap fields,
  with their actual normalizations and limits.

The canonical pair fields of RO are already tight, so
they may be included after a further subsequence.
Their limits need not be Gaussian or independent of
the magnetic fields.
Choose the factors in (HR44) to be characteristic
functions of the lower-field probes. Equation (HR45),
together with tightness, proves
\[
 \boxed{\quad
     (\text{actual lower fields},(\mathcal T_R^A)_A)
          \Rightarrow
     (\text{their actual limits},(W^A)_A),
 \quad}
 \tag{HR46}
\]
where the higher white noises are mutually independent
and independent of the entire lower-limit collection.
The lower law is retained exactly; no pair \(Q_R\)
condition or magnetic Gaussian assumption is inserted.

If the lower probes have their established uniform
moments of every fixed order, (HR37) and Hölder give
uniform integrability of every mixed polynomial.
Clipping the polynomial factors, applying (HR45), and
removing the clips proves all mixed-moment
factorizations in (HR46).

The separability in (HR44) is material. An arbitrary
joint function of all full pair configurations can
reconstruct a higher product. Equation (HR45) does not
claim uniform independence from such nonseparable
functions, or conditioning on all constituent replicas.

## 9. Sources, scope, and remaining normalization question

The original-model inputs are those already recorded in
[replica-overlap-normalization.md](replica-overlap-normalization.md),
[replica-joint-decoupling.md](replica-joint-decoupling.md), and
[replica-quantitative-wick.md](replica-quantitative-wick.md).
In particular QW6--QW8 supplies (HR6)--(HR7), and
QW10--QW15 supplies the positive envelope and covariance
matrix norm device. The GKS maximum/hybrid lower
comparison is extended here from pair labels to
arbitrary higher subset labels, with the two complementary
hybrids in (HR35) needed at odd cardinality.

The Hilbert-space contraction inequality is elementary
Cauchy--Schwarz; its standard formulation was checked
in Peccati--Taqqu,
[Moments, cumulants and diagram formulae for non-linear
functionals of random measures](https://arxiv.org/abs/0811.1726),
Lemma 6.1 and the contraction discussion in Section 6.2.
The note gives the required calculation directly in
(HR27)--(HR30). It does not invoke a Gaussian-chaos
central-limit theorem as an original-Ising theorem.
The cube-copy inequality in Section 8 is likewise
proved by the stated successive Cauchy--Schwarz steps.

The conditional pointwise asymptotic used only in (HR39)
is PI48 of
[replica-product-identification.md](replica-product-identification.md).
It retains its actual full covariance-limit premise.
No new external critical exponent or rotation theorem
is adopted.

The new analytic work is the cubic Hardy/sliding
contraction payment, the typed higher-replica GKS/Wick
comparison, its unconditional full-array white limit,
and the box-norm factorization retaining arbitrary
bounded pairwise full-configuration tests.
No simulation or exponent fit is used.
Only this new own-unit manuscript was written.

The original one-replica non-Gaussian conformal-limit
problem remains open. The cubic fixed amplitude
\(b_3<\infty\) is not proved without an additional
covariance premise. All amplitudes \(b_k\), \(k\ge4\),
are finite original correlation sums, but their
existence does not determine the magnetic amplitude,
the radial index, or the two-replica \(Q_R\) branch.

## Fourteenth-batch continuation: quantitative quenched normalization

[Quenched replica normalization](quenched-replica-normalization.md)
uses the unchanged HR moment bounds and credits HR42--HR45's qualitative
proper-subset factorization. It proves quantitative conditional moments
after revealing any constituent set that misses at least one member of
every observed label. For ranks at least four, exact Wick dilation
cancellation pays almost-sure whole-field convergence through all real
radii, fixed amplitudes and summable conditional normalization drift.
For an all-cubic array the same stronger conclusion holds if
\(b_3<\infty\), without any additional logarithmic tail assumption.
That cubic premise and the original magnetic conclusions remain open.

## Fifteenth-batch continuation: an original spectral criterion for cubic mass

[Cubic spectral mass](cubic-spectral-mass.md) absorbs the terminal-plane
remainder using HR7 and identifies \(b_3<\infty\) exactly with finite
logarithmic triple energy of session 9's original plane measure. It gives
finite-scale norm comparisons for every \(3/2<p\le3\), including the
double spectral energy of the bubble. Every target magnetic exponent
\(\Delta>1/2\) requires the stronger positive endpoint power bound.
Actual infinite cubic energy would obstruct the requested second moments;
neither original energy branch has been selected. The existing HR/QR
field conclusions are adopted at their unchanged scopes.
