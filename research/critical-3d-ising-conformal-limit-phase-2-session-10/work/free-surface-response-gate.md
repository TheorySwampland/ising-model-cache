# A free-surface spectral gate for the original conditional Hessian

Date: 2026-10-29 (America/Los_Angeles). Continuation from
`main@5a8bc8259e5afcd988be58adbaf1f8c40a8467b2`.
The complete unit entry and inputs were read. This is a new author
derivation; no independent review or rerun of existing certificates is
claimed. Other units remain read-only.

## 1. Outcome

The original conditional cube covariance has a deterministic extremal
matrix that is sharper than the bulk infrared envelope. Over the full
class of finite real one-spin fields used in PR, its Euclidean operator
norm and every positive integer trace moment are maximized by the
zero-field **free cube on the same finite graph**. This is an entrywise
and Perron comparison, not a Loewner comparison.

Consequently a vanishing free-surface spectral radius would eliminate
the strong-mode coding problem entirely: the zero matrix would be an
exact zero-information decoder with vanishing error. A finite free-cube
certificate transfers directly to every original exterior record; no
wired/free variance comparison or infinite-volume error is needed for
this conditional Hessian target.

The full six-face matrix can be controlled by one free half-space
surface susceptibility. A quantitative half-space rate is not proved
here. The new result is the exact extremal reduction, its six-face and
weighted-fourth-power consequences, and a finite certificate target
whose upper-endpoint check legitimately covers a continuous coupling
interval. The critical non-Gaussian conformal-limit problem remains
open.

## 2. Exact finite-graph extremality

Use the cube, fields, and six-face occurrence frame in
[pin-response-compression.md](pin-response-compression.md), PR2 and
PR16. Write \(I_n=\{1,\ldots,n\}^3\), \(d_n=6n^2\), and \(x(u)\)
for the physical spin of occurrence \(u\). In particular repeated edge
and corner occurrences are not independent spins. For the ordinary
pair-Ising cube kernel with exterior assignment \(S\) and finite real
field \(a\), put

\[
 C_{S,a}(u,v)=\frac{\beta^2}{n}
       \operatorname{Cov}_{K_{S,a}}(\sigma_{x(u)},\sigma_{x(v)}),
 \qquad
 \Gamma_n(u,v)=
       \langle\sigma_{x(u)}\sigma_{x(v)}\rangle^{\mathrm f}_{I_n,\beta},
 \qquad C_n^0=\frac{\beta^2}{n}\Gamma_n.
 \tag{FR1}
\]

Ferromagnetic association and Ding--Song--Sun Corollary 1.3 give,
entry by entry,

\[
       0\le C_{S,a}(u,v)\le C_n^0(u,v).
 \tag{FR2}
\]

The same-physical-site case is simply \(1-m_x^2\le1\), so FR2
also includes all occurrence duplicates. Both matrices are symmetric
positive semidefinite.

For a real vector \(v\), entrywise positivity and FR2 imply

\[
 v^{\mathsf T}C_{S,a}v
 \le |v|^{\mathsf T}C_{S,a}|v|
 \le |v|^{\mathsf T}C_n^0|v|
 \le\|C_n^0\|_{\mathrm op}\|v\|_2^2.
 \tag{FR3}
\]

For every integer \(q\ge1\), expand the trace as a sum over closed
index walks. Every summand is a product of nonnegative entries, so

\[
 \operatorname{tr}(C_{S,a}^{\,q})
       \le\operatorname{tr}((C_n^0)^q).
 \tag{FR4}
\]

Equality in these supremum statements is attainable. For any fixed
exterior assignment, choose

\[
 a_x=-\beta\sum_{\substack{y\notin I_n\\y\sim x}}S_y.
 \tag{FR5}
\]

The total field then vanishes and the kernel is exactly the free
zero-field cube. Thus

\[
 \boxed{
 \begin{split}
 \sup_{S,a}\|C_{S,a}\|_{\mathrm op}
     &=\frac{\beta^2}{n}\lambda_{\max}(\Gamma_n),\\
 \sup_{S,a}\operatorname{tr}(C_{S,a}^{\,q})
     &=\left(\frac{\beta^2}{n}\right)^q
                               \operatorname{tr}(\Gamma_n^q),
                         \qquad q=1,2,\ldots .
 \end{split}}
 \tag{FR6}
\]

No statement for arbitrary noninteger Schatten powers is inferred from
the closed-walk argument. A useful direct corollary for every integer
\(q\ge1\) and threshold \(\tau>0\) is

\[
 \operatorname{rank}\mathbf1_{[\tau,\infty)}(C_{S,a})
 \le\tau^{-q}\left(\frac{\beta^2}{n}\right)^q
                                      \operatorname{tr}(\Gamma_n^q).
 \tag{FR7}
\]

The upper bounds hold for every original record law and every measurable
finite field choice \(a(S)\). The equality assertion uses the full
all-real-field class. It is not a necessity theorem for the smaller
bounded smooth-source family of OL, because the cancelling field FR5
need not belong to that family.

For the full PR class, a zero-matrix decoder has vanishing uniform
operator error if and only if

\[
                    \lambda_{\max}(\Gamma_n)=o(n).
 \tag{FR8}
\]

This equivalence does not say that every successful nonzero decoder
requires FR8. When FR8 fails, information-efficient orientation coding
can still be a separate possible route.

## 3. Six faces reduce to a same-face susceptibility

Partition the occurrence frame into its six faces. Let

\[
 \begin{split}
 b_n&=\max_f\max_{x\in f}
       \sum_{y\in f}\langle\sigma_x\sigma_y\rangle^{\mathrm f}_{I_n,\beta},\\
 \ell_n&=\max_f\max_{x\in f}
       \sum_{y\in f}
          \left(\langle\sigma_x\sigma_y\rangle^{\mathrm f}_{I_n,\beta}\right)^2.
 \end{split}
 \tag{FR9}
\]

Cross-face correlations need not satisfy a separately assumed surface
decay estimate. Positive semidefiniteness supplies the required
comparison. For a vector with six blocks \(v_f\), covariance
Cauchy--Schwarz gives

\[
 v^{\mathsf T}\Gamma_n v
 \le\left(\sum_f\sqrt{v_f^{\mathsf T}\Gamma_{ff}v_f}\right)^2
 \le6\sum_f v_f^{\mathsf T}\Gamma_{ff}v_f
 \le6b_n\|v\|_2^2.
 \tag{FR10}
\]

For the Frobenius norm, a positive block matrix has the factorization
\(\Gamma_{fg}=\Gamma_{ff}^{1/2}T_{fg}\Gamma_{gg}^{1/2}\)
with \(\|T_{fg}\|_{\mathrm op}\le1\), interpreted on the supports
when a diagonal block is singular. Schatten Hölder therefore gives

\[
 \|\Gamma_{fg}\|_F^2
 \le\|\Gamma_{ff}\|_F\|\Gamma_{gg}\|_F.
 \tag{FR11}
\]

Every face contains \(n^2\) occurrences, so
\(\|\Gamma_{ff}\|_F^2\le n^2\ell_n\). Summing FR11 over the
36 ordered face pairs, and then using FR2 for the actual matrix,
proves

\[
 \boxed{
 \|C_{S,a}\|_{\mathrm op}\le\frac{6\beta^2}{n}b_n,
 \qquad
 \|C_{S,a}\|_F\le6\beta^2\sqrt{\ell_n}.
 }
 \tag{FR12}
\]

Duplicated physical spins are retained in this argument; the covariance
block inequalities remain valid for overlapping collections.

Now let \(H=\mathbb Z^2\times\mathbb Z_{\ge0}\) with free boundary
and the same homogeneous coupling. Its zero-field free correlations
are defined by monotone finite-volume exhaustion. Put

\[
 h(z)=\langle\sigma_{(0,0)}\sigma_{(z,0)}\rangle_H^{\mathrm f},
 \qquad
 \chi_\partial(r)=\sum_{\|z\|_\infty\le r}h(z),
 \qquad
 L_\partial(r)=\sum_{\|z\|_\infty\le r}h(z)^2.
 \tag{FR13}
\]

For each face, embed the cube in the half-space with that face in its
boundary plane. GKS monotonicity under addition of edges and vertices
and boundary-plane translation invariance imply

\[
        b_n\le\chi_\partial(n),\qquad
        \ell_n\le L_\partial(n).
 \tag{FR14}
\]

In particular

\[
 \boxed{
       \chi_\partial(n)=o(n)
       \quad\Longrightarrow\quad
       \sup_{S,a}\|C_{S,a}\|_{\mathrm op}\longrightarrow0.
 }
 \tag{FR15}
\]

FR15 is sufficient, whereas FR8 is the exact finite-cube equivalence.
The half-space estimate is not substituted for a result already proved
for the original critical model.

## 4. A quantitative weighted fourth-moment consequence

Let \(W_s\) be the weight in PR22, with
\(\|W_s\|_{\mathrm op}\le\sqrt2\,n^s\), and put
\(\Phi_{S,a}=\operatorname{tr}(W_s^2C_{S,a}^4)
=\|W_sC_{S,a}^2\|_F^2\). FR12 gives the deterministic estimate

\[
 \boxed{
 \sqrt{\Phi_{S,a}}
 \le36\sqrt2\,\beta^4 n^{s-1}b_n\sqrt{\ell_n}
 \le36\sqrt2\,\beta^4 n^{s-1}
                 \chi_\partial(n)\sqrt{L_\partial(n)}.
 }
 \tag{FR16}
\]

It covers all common-record \(L^p\) laws without an additional change
of measure. It does not assert that the weighted fourth moment itself
is maximized by the free kernel: the dyadic weight has signed matrix
entries, so the closed-walk comparison FR4 does not directly apply to
that weighted expression.

At the stipulated critical coupling, inherit the bulk infrared bound
\(h(z)\le A/(1+\|z\|_\infty)\). If for some
\(0\le\alpha<1\) and \(K<\infty\) one can prove

\[
                   \chi_\partial(r)\le K r^\alpha,
                   \qquad r\ge1,
 \tag{FR17}
\]

then a dyadic annulus sum shows

\[
 L_\partial(\infty)
 \le1+\frac{AK2^\alpha}{1-2^{\alpha-1}}
       =:B_{\partial,\alpha}<\infty.
 \tag{FR18}
\]

Indeed on \(2^j\le\|z\|_\infty<2^{j+1}\), use
\(h(z)^2\le A2^{-j}h(z)\) and FR17 at \(2^{j+1}\).
The origin contributes one. Hence

\[
 \boxed{
 \sup_{S,a}\Phi_{S,a}
 \le2592\,\beta^8K^2B_{\partial,\alpha}
                           n^{2(s+\alpha-1)}.
 }
 \tag{FR19}
\]

For \(1/2<s<1\), this pays the weighted fourth-moment target whenever
\(\alpha\le1-s\), and makes it vanish when the inequality is
strict. In particular any proved exponent \(\alpha<1/2\) would permit some
\(s\) in the required interval. The weaker \(\alpha<1\) suffices only for the
uniform zero decoder in Euclidean operator norm. These are distinct
requirements, not interchangeable uses of a surface estimate.

Without FR17, the inherited inverse-distance bound gives only
\(\chi_\partial(n)=O(n)\) and \(L_\partial(n)=O(\log n)\).
Those bounds do not close FR15 or FR19. The missing improvement is
precisely a free-boundary surface estimate, not a regularity assumption
on the actual variance multipliers in PR.

## 5. A finite certificate that transfers without a boundary-law error

Let \(t=\tanh\beta\) and \(E_n\) be the nearest-neighbor edges of the
finite cube. Its high-temperature graph polynomials are

\[
 Z_n(t)=\sum_{\substack{\omega\subset E_n\\\partial\omega=\varnothing}}
                         t^{|\omega|},\qquad
 P_{xy}(t)=\sum_{\substack{\omega\subset E_n\\\partial\omega=\{x,y\}}}
                         t^{|\omega|}\quad(x\ne y),
 \qquad P_{xx}=Z_n.
 \tag{FR20}
\]

Then \(\Gamma_n(u,v)=P_{x(u)x(v)}(t)/Z_n(t)\). Fix a positive
rational occurrence vector \(v\) and a rational target \(r>0\).
A finite collection of polynomial inequalities

\[
 \sum_w P_{x(u)x(w)}(t)v_w
             \le nr\,Z_n(t)v_u,
                    \qquad u=1,\ldots,6n^2,
 \tag{FR21}
\]

certifies \(\lambda_{\max}(\Gamma_n)/n\le r\). One proof is
the weighted max-row bound after conjugating by the diagonal matrix
with entries \(v_u\); another is the positive-vector Perron bound.
Together with FR6 this proves

\[
                    \|C_{S,a}\|_{\mathrm op}\le\beta^2r
 \tag{FR22}
\]

for every original exterior assignment and finite real field.
The finite graph is an exact comparison graph for the conditional
kernel, so no claim that a free finite-volume spin law approximates
the infinite-volume marginal is used.

For this specific target, a rational upper coupling endpoint is
enough. Every zero-field pair correlation is nondecreasing in each
ferromagnetic coupling by GKS. Therefore \(\Gamma_n(t)\) increases
entrywise with \(t\), and its Perron eigenvalue increases as well.
If \(0\le t\le t_+<1\), a certificate FR21 at \(t=t_+\)
covers the whole interval. The increasing prefactor \(\beta^2\)
can be bounded by a rigorously enclosed
\(\operatorname{arctanh}(t_+)^2\); for example the simple rational
bound \(\operatorname{arctanh}t_+\le t_+/(1-t_+^2)\) is always
available. This is a proved monotonicity exception to the general
warning against checking only endpoints of a nonlinear signed gate.

Cube symmetries can reduce FR21. The positive Perron vector is invariant
under the induced symmetry action, so its orbit quotient retains the
top eigenvalue. Choosing an invariant positive rational vector gives
one inequality per occurrence orbit. The orbit multiplicities must
include repeated edge and corner occurrences. No PSD reconstruction
of the field-dependent covariance is required for this certificate.

FR21 is a new proposed finite target, not an executed new certificate.
Existing Binder partition computations were not rerun. A single scale
does not establish FR8. In particular the unit's fixed enclosure
\(101/500\le t_c<1/4\) is not permission to treat \(t_+=1/4\)
as critical in an all-scale surface theorem. An induction must retain
the exact criticality premise or pay a scale-dependent enclosure.

## 6. What should be attempted next

The useful next analytic task is to prove a surface return estimate
strong enough for FR15 or FR17 at the original critical point, or to
propagate the finite Perron certificate FR21 through an exact growing
cube decomposition. A finite free-half-space approximation approaches
its correlations from below; it is not itself an upper certificate
for the infinite half-space susceptibility. Any such computation needs
an upper completion or a paid tail estimate.

This route competes with the PR compression route in a concrete way.
FR8, if established, removes all strong covariance directions and
their orientation information cost at the normalization used here.
If only a nonvanishing deterministic spectral envelope is obtained,
PR's variance-dressed response code can still be needed. The result
here does not decide which regime the critical three-dimensional
model satisfies.

## 7. Sources and scope of the literature check

- Ding, Song and Sun, [A New Correlation Inequality for Ising Models
  with External Fields](https://arxiv.org/pdf/2107.09243v3), Corollary
  1.3, equation (1.4), gives the finite arbitrary-field covariance
  domination used in FR2. This section of the primary paper was read.
  FR3--FR22 are the present matrix, geometric, and certificate
  consequences, with elementary GKS and covariance positivity.
- This unit's [PR](pin-response-compression.md), especially PR2,
  PR9, PR16, PR21--PR24, supplies the exact kernel class, occurrence
  normalization, inherited infrared comparison and weighted target.
  [OL](original-covariance-localization.md), OL1--OL6 and OL37,
  distinguishes the compact smooth-source class from full Euclidean
  covariance coding.
- Camia, Jiang and Newman, [The effect of free boundary conditions on
  the Ising model in high dimensions](https://arxiv.org/abs/2011.02814),
  studies d>=4 and estimates correlations away from the boundary under
  the stated bulk assumptions. Its abstract was checked; that result
  is not a three-dimensional surface estimate for FR17.
- Binder and Hohenberg, [Phase Transitions and Static Spin Correlations
  in Ising Models with Free Surfaces](https://doi.org/10.1103/PhysRevB.6.3461),
  develops phenomenology, series expansions and surface scaling.
  Its primary abstract was checked. No proposed surface exponent is
  inserted into FR17 as a theorem.

The bounded source search did not supply the needed rigorous critical
three-dimensional rate. This is a report of the material inspected,
not a claim that the entire literature has been exhausted. The exact
finite reduction above does not depend on a literature-priority claim
or an assumed surface exponent.
