# The first pair truncation fails bond reflection positivity

Date: 2026-10-29 (UTC), fifth exploration batch. Status: author algebraic derivation, not independently reviewed or claimed novel. This finite-volume obstruction does not refute the original conformal-limit proposition.

## 1. Result and its relevance to critical matching

The first-order ferromagnetic pair action in [local-effective-action.md,
LE23](local-effective-action.md) is **not reflection positive across a
nearest-neighbor bond plane** at any positive axial-distance-two
coupling. This is an exact finite-volume statement. Its negative
reflection form is of order \(g^{-2}\), the order of the complete
interaction remainder discarded by that truncation.

For homogeneous coupling on the cubic lattice, LE23 gives the pair
couplings

\[
 J_1=\beta\left(1-\frac{3}{8g}\right),\qquad
 J_2=\frac{\beta^2}{8g},\qquad
 J_{\rm face}=2J_2=\frac{\beta^2}{4g}.
 \tag{PR1}
\]

Here \(J_1\) is nearest-neighbor, \(J_2\) is axial distance two, and
\(J_{\rm face}\) is a face-diagonal coupling. The last multiplicity is
two because such a pair has two common nearest neighbors. We take
\(\beta>0\) and \(g>3/8\), so all these couplings are ferromagnetic.
For finite free graphs the common-neighbor formula LE23 gives the
corresponding boundary multiplicities; the proof below works with
these as well.

Session 6's [weak-even-fk-comparison.md, WE30–WE35, at commit
756b875](https://github.com/TheorySwampland/ising-model-cache/blob/756b8757d63a79329b7747cb19a0de676afe130b/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/weak-even-fk-comparison.md)
uses the complete remainder to bracket the actual sign law between
pair models whose nearest-neighbor couplings differ from PR1 by
\(O(g^{-2})\), and obtains
\( |\beta_c(g)-\beta_c^{(1)}(g)|\le Cg^{-2}\).
Those correlation comparisons do not assert bond reflection
positivity of the comparison models. The calculation here establishes
why that property must not be imported from the original quartic
model merely on the strength of the comparison.

## 2. A four-spin negative reflection form

Use coordinates with the bond reflection plane at \(x_1=0\), and
select four collinear sites at

\[
 -\tfrac32e_1,\quad-\tfrac12e_1,\quad
 +\tfrac12e_1,\quad+\tfrac32e_1.
\]

Write \(s_0,s_1\) for the near and far left signs, respectively, and
\(t_0,t_1\) for their reflected partners. The part of the pair
Boltzmann factor joining the two halves is exactly

\[
 K(s,t)=\exp\{J_1s_0t_0+J_2(s_0t_1+s_1t_0)\}.
 \tag{PR2}
\]

There is no far-to-far edge, since those sites are three lattice
spacings apart. There are also no face-diagonal pairs among these
four collinear sites.

Set

\[
 u=\tanh J_1,\qquad v=\tanh J_2,\qquad
 C=\cosh J_1\cosh^2J_2.
\]

The elementary identity \(e^{Jab}=\cosh J(1+ab\tanh J)\), for
\(a,b\in\{-1,1\}\), gives

\[
 \frac{K(s,t)}{C}
 =(1+us_0t_0)(1+vs_0t_1)(1+vs_1t_0).
 \tag{PR3}
\]

For the odd Walsh functions \((s_0,s_1)\) and \((t_0,t_1)\), the
matrix of kernel coefficients is therefore

\[
 \widehat K_{ij}
 :=2^{-4}\sum_{s,t}s_iK(s,t)t_j
 =C\begin{pmatrix}u&v\\v&uv^2\end{pmatrix}_{ij}.
 \tag{PR4}
\]

Its determinant is

\[
 \det\widehat K=-C^2v^2(1-u^2)<0.
 \tag{PR5}
\]

An explicit real test is

\[
 f(s)=s_1-\frac vu s_0.
 \tag{PR6}
\]

Direct substitution yields the exact negative form

\[
 \begin{split}
 2^{-4}\sum_{s,t}f(s)K(s,t)f(t)
 &=Cv^2\left(u-\frac1u\right)\\
 &=-\frac{\sinh^2J_2}{\sinh J_1}<0.
 \end{split}
 \tag{PR7}
\]

Thus this is a negative direction of the full cross kernel, not just
of the matrix of coupling constants. The argument applies to every
finite \(J_1>0\) and every \(J_2>0\), however small. If \(J_1=0\),
the test \(s_0-s_1\) instead gives \(-2Cv<0\).

## 3. Internal interactions, fields, and arbitrary larger boxes

Let \(\theta\) reflect the lattice through the indicated bond
plane. Reflection positivity would require

\[
 \mathbb E_\mu[F\,\theta F]\ge0,
 \qquad (\theta F)(\sigma)=F(\theta\sigma),
 \tag{PR8}
\]

for every real function \(F\) of the left-half spins. It suffices to
exhibit one bounded such function with negative expectation.

First consider the four-site graph itself. Its pair log-weight has
the form

\[
 H_-(s)+H_-(t)+\log K(s,t),
 \qquad H_-(s)=J_1s_0s_1.
\]

More generally any reflected one-body fields can be included in
\(H_-\). The test

\[
 F(s)=e^{-H_-(s)}f(s)
 \tag{PR9}
\]

cancels both half weights in \(\mathbb E[F\theta F]\). With the
ordinary, unnormalized counting convention for the partition
function \(Z\), this expectation equals

\[
 \frac{16}{Z}\left[-\frac{\sinh^2J_2}{\sinh J_1}\right]<0.
 \tag{PR10}
\]

Now take any reflection-invariant finite free cubic box containing
the four selected sites. Let \(A_-\) be the two selected left sites,
and pin every other left spin to \(+1\) through an indicator in
\(F\). Its reflection pins every other right spin to \(+1\).
On this event the entire pair log-weight is

\[
 C_0+H_-(s)+H_-(t)+\log K(s,t).
 \tag{PR11}
\]

All edges with one selected and one pinned endpoint produce
one-body terms in \(H_-\) or its reflection. Edges with two pinned
endpoints contribute to \(C_0\). The selected-to-selected cross
edges remain precisely PR2. In particular, face-diagonal couplings
cannot add a far-to-far term to PR2; they only change the pinned
fields and constants. Reflection symmetry of the box, couplings,
and all-plus pinning makes the two half functions identical.

Consequently the admissible test

\[
 F(\sigma_-)
 =\mathbf 1_{\{\sigma_x=+1:\ x\in\Lambda_-\setminus A_-\}}
   e^{-H_-(s)}f(s)
 \tag{PR12}
\]

has expectation

\[
 \mathbb E_{\mu^{(1)}}[F\theta F]
 =\frac{16e^{C_0}}{Z}
       \left[-\frac{\sinh^2J_2}{\sinh J_1}\right]<0.
 \tag{PR13}
\]

This proves failure of bond reflection positivity on every such
box. No conditioning-preservation theorem for reflection positivity
is used: PR12 is an explicit test in the original finite measure.
The pinning prefactor can be small with increasing volume; no
volume-uniform lower bound on its size is asserted.

## 4. The defect is exactly at the discarded order

For fixed \(\beta>0\), substituting PR1 in PR7 gives

\[
 -\frac{\sinh^2J_2}{\sinh J_1}
 =-\frac{\beta^4}{64\sinh\beta}\,g^{-2}
       +O_\beta(g^{-3}).
 \tag{PR14}
\]

For any fixed box, the positive prefactor in PR13 has a finite
strictly positive limit. Thus

\[
 \mathbb E_{\mu^{(1)}_{\beta,g}}[F_g\theta F_g]
 =-c_{\beta,\Lambda}g^{-2}+O_{\beta,\Lambda}(g^{-3}),
 \qquad c_{\beta,\Lambda}>0.
 \tag{PR15}
\]

On the four-site path the limiting partition function is
\(16\cosh^3\beta\), so

\[
 c_{\beta,A}=\frac{\beta^4}
                   {64\sinh\beta\cosh^3\beta}.
 \tag{PR16}
\]

The family \(F_g\) is uniformly bounded for large \(g\) in each
fixed box. Changing \(J_1\) by \(O(g^{-2})\), as in the pair
envelopes, does not restore bond reflection positivity: PR7 remains
strictly negative for every positive resulting \(J_1\).

## 5. Why the exact quartic sign law retains the property

For completeness the exact nearest-neighbor quartic measure has a
direct bond-reflection proof. Split a reflection-invariant finite
box into its two halves. Its cross factor is

\[
 \prod_{x\in\partial\Lambda_-}
       e^{\beta\phi_x\phi_{\theta x}}
 =\sum_{\boldsymbol n\ge0}
      \prod_x\frac{\beta^{n_x}}{n_x!}
      \prod_x\phi_x^{n_x}
      \prod_x\phi_{\theta x}^{n_x}.
 \tag{PR17}
\]

The identical half measures include the quartic one-site factors
and all internal nearest-neighbor edges. Integrating a bounded real
left-half test \(G\) and its reflection against PR17 produces a sum
of squares of half integrals, each with a nonnegative coefficient.
Interchanging the sum and integrals is valid by absolute domination
with \(\prod_xe^{\beta|\phi_x\phi_{\theta x}|}\); the quartic
tails make this integrable in every finite box. This proves
\(\mathbb E[G\theta G]\ge0\).

The sitewise map \(\phi_x\mapsto\operatorname{sign}\phi_x\)
commutes with reflection. Every bounded left sign test lifts to
such a physical test. Hence the **exact sign marginal is bond
reflection positive**, at every \(g>0\) and \(\beta\ge0\).

Apply this to PR12 in the same fixed graph. If
\(\mu^{\rm sign}_{\beta,g}\) denotes the exact sign law, then

\[
 \begin{split}
 &\mathbb E_{\mu^{\rm sign}_{\beta,g}}[F_g\theta F_g]
       -\mathbb E_{\mu^{(1)}_{\beta,g}}[F_g\theta F_g]\\
 &\hspace{2em}\ge
       c_{\beta,\Lambda}g^{-2}
       +O_{\beta,\Lambda}(g^{-3}).
 \end{split}
 \tag{PR18}
\]

The complete local-action theorem LE3–LE4 bounds the omitted
interaction in norm by \(O(g^{-2})\). Its finite-volume density
comparison gives the matching
\(O_{\beta,\Lambda}(g^{-2})\) upper bound on the absolute difference
in PR18, since \(F_g\) is uniformly bounded. Thus this remainder
affects an explicit reflection form at precisely the order that
the first truncation omits. It can be structurally essential even
when all its coefficients are small.

## 6. Exact import limitation

The usable conclusions are these:

- Nonnegative pair couplings, monomial inequalities, and the
  \(O(g^{-2})\) critical matching WE35 do not supply bond reflection
  positivity for the extended pair model PR1. The negative test has
  signed coefficients, so monomial ordering cannot decide its sign.
- Any finite-mesh argument using this bond-reflection form must keep
  the exact quartic model or its exact sign marginal, prove an
  appropriate approximate positivity estimate, or establish a
  different reflection representation. It cannot cite positivity
  of this pair truncation.
- Nothing here contradicts WE32–WE35, addresses site-reflection
  methods, or excludes reflection positivity of a scaling limit.
  The exhibited defect vanishes as \(g\to\infty\); a limiting
  positivity statement requires the relevant convergence and
  control of the tested observables.

The result is an algebraic finite-volume obstruction and a precise
limit on transferring an exact structural property through a
truncated effective action. It supplies no new critical exponent,
non-Gaussian lower bound, or conformal-limit construction.

## Sixth-batch continuation: exact positive completions

[reflection-positive-completion.md](reflection-positive-completion.md)
constructs positive finite-amplitude models that preserve exact bond RP
and match the complete action and bounded physical sources to arbitrary
fixed order \(O(g^{-N})\). RC23–RC31 identify the full second-order
action and the distance-three term that repairs this note's negative
four-spin direction.

[reflection-positive-pair-family.md](reflection-positive-pair-family.md)
gives the sharp four-spin condition
\(\sinh(2A)\sinh(2C)\ge\sinh^2(2B)\), extends the obstruction to every
nontrivial finite axial pair range, and supplies an exact infinite-tail
resolvent pair completion. Its local Gaussian representation pays
critical uniqueness, uniform boundary capture and an \(ag\to\infty\)
comparison with the actual critical quartic family. The comparison
target is that new pair family; the direct original-Ising window is
unchanged.
