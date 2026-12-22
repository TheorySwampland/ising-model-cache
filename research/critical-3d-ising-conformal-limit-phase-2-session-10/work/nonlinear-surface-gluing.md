# Nonlinear cut damping, inverse covariance, and reflected cube gluing

Date: 2026-10-29 (UTC). Read baseline:
`main@1b06ccbc400418ef9e568767ae95ea48c3e18d9f`.
The repository guide, complete unit ENTRY and fixed problem were read.
This is a new author derivation continuing
[surface-gluing-obstruction.md](surface-gluing-obstruction.md) (SG).
No unchanged checker was rerun and no independent review of the
inherited correlation theorem is claimed.

## 1. Outcome and the extra inherited input

SG retained the entrywise fourth-Ursell sign in the exact equation
`G'=GEG-U`. The present continuation imports the stronger **fixed-pair
positive-semidefinite theorem already adopted in Section 2.1** of
[source-cone-propagation.md](source-cone-propagation.md):

\[
 -\kappa_4(Z,Z,A,B)\ge0
 \quad\hbox{for signed linear }Z
 \hbox{ and nonnegative linear }A,B.
 \tag{NG1}
\]

Its source is the frozen Phase-1 3.3.2 manuscript identified in SC
Section 7. The results below use that input at its stated finite
zero-field pair-ferromagnetic scope. Entrywise fourth-Ursell positivity
alone would not license the matrix arguments. SG did not assert that
its damping matrix was non-PSD; it had not used NG1 to obtain the
stronger comparison.

The new conclusions are:

* The repeated-mark entries of each fixed-pair cumulant matrix pay an
  explicit, nonzero part of the gluing damping by a Schur complement.
  The remainder is PSD and is exactly a difference of two actual
  endpoint-pinned covariance matrices.
* Integrating the resulting **inverse-covariance** inequality gives a
  block gluing bound. Its one-site specialization has the familiar
  Bethe-Hessian coefficients, but the initial blocks retain their exact
  finite Ising covariances.
* For eight reflected equal cubes, the potentially unstable sector is
  exactly the sector even under all three central reflections. The
  feedback coefficient is `t/(1+t)`, where `t=tanh beta`, instead of
  SG's `beta`. The full outer-to-inner covariance blocks remain in the
  bound. This is a derived nonlinear correction, not an unexplained
  substitution of `tanh beta` for a physical coupling.
* Same-law lower bounds on the cut-edge correlations improve this
  coefficient further. Two original square returns supply one explicit
  such bound. The companion
  [precision-gluing-execution.md](precision-gluing-execution.md)
  executes the new finite tests.

These are finite propagation results. The scalar full-face criterion
still cannot become a strict uniform contraction at criticality;
Section 8 gives its precise strengthened obstruction. The full outer
matrix and the remaining pinned covariance difference are more
informative targets. No all-scale surface estimate or conformal-limit
theorem is established.

## 2. A Schur lower bound on the actual mixed fourth defect

Work in a finite zero-field Ising model with finite nonnegative pair
couplings. Let `G` be its physical spin covariance. It is positive
definite because the measure has full support. Fix distinct sites
`u,v`, and write

\[
 \begin{gathered}
 g=G_{uv},\qquad 0\le g<1,\qquad
 E_{uv}=(e_u\ e_v),\\
 C=GE_{uv},\qquad
 Q=E_{uv}^{\mathsf T}GE_{uv}
    =\begin{pmatrix}1&g\\g&1\end{pmatrix},\\
 K_{xy}=-\kappa_4(\sigma_x,\sigma_y,\sigma_u,\sigma_v).
 \end{gathered}
 \tag{NG2}
\]

NG1 gives `K >= 0` in Loewner order. The identity `sigma_u^2=1`
and zero means give the exact columns

\[
 KE_{uv}=2gC,\qquad
 E_{uv}^{\mathsf T}KE_{uv}=2gQ.
 \tag{NG3}
\]

For `g>0`, the Schur-complement inequality for the PSD matrix K
therefore gives

\[
 \boxed{\quad
 K\succeq 2gC Q^{-1}C^{\mathsf T},\qquad
 R^{uv}:=K-2gC Q^{-1}C^{\mathsf T}\succeq0.
 \quad}
 \tag{NG4}
\]

At `g=0`, the right side of the first inequality is zero, and the
same assertion holds directly by NG1; the formula is continuous.
All these quantities refer to one common physical law. In particular,
for a signed linear source X with `a=E(X sigma_u)`,
`b=E(X sigma_v)`,

\[
 \boxed{\quad
 -\kappa_4(X,X,\sigma_u,\sigma_v)
 \ge\frac{2g}{1-g^2}\{a^2+b^2-2gab\}.
 \quad}
 \tag{NG5}
\]

For a source invariant under a reflection exchanging u and v,
`a=b`. The right side becomes `4g a^2/(1+g)`. Thus the Gaussian
variance gain `2a^2` at that bond is reduced to at most
`2a^2(1-g)/(1+g)` before the residual R is used. This is the
local origin of the reflection-even coefficient below.

### The unspent part is a pinned covariance difference

Let `C^{++}` and `C^{+-}` be the covariance matrices of all physical
spins in this same finite graph conditioned respectively on
`(sigma_u,sigma_v)=(+,+)` and `(+,-)`. The pinned rows are zero.
Then

\[
 \boxed{\quad
 R^{uv}=\frac{1-g^2}{2}\{C^{+-}-C^{++}\}\succeq0.
 \quad}
 \tag{NG6}
\]

Here is a direct derivation of the identity. Global spin flip pairs
the four endpoint records. Their two classes have masses
`p_+=(1+g)/2` and `p_-=(1-g)/2`. If
`m_x^+=E(sigma_x|++)`, `m_x^-=E(sigma_x|+-)`, then

\[
 m_x^+=\frac{G_{xu}+G_{xv}}{1+g},\qquad
 m_x^-=\frac{G_{xu}-G_{xv}}{1-g}.
 \tag{NG7}
\]

The conditional mean is an odd function of two binary endpoint spins,
so it is exactly linear in those spins. Its covariance is therefore
`C Q^{-1}C^T`. Expanding the fourth cumulant through the two endpoint
classes gives

\[
 K=2g\{p_+m^+(m^+)^{\mathsf T}
          +p_-m^-(m^-)^{\mathsf T}\}
       +\frac{1-g^2}{2}(C^{+-}-C^{++}),
\]

which is NG6. The PSD conclusion in NG6 uses NG1 and the Schur
complement; it is not inferred from entrywise field domination.
No entrywise sign of R is needed or asserted.

The diagonal is already determined by two-point data. With
`a_x=G_xu`, `b_x=G_xv`,

\[
 R^{uv}_{xx}
  =\frac{2(a_x-gb_x)(b_x-ga_x)}{1-g^2},
 \qquad R^{uv}e_u=R^{uv}e_v=0.
 \tag{NG8}
\]

GKS also gives the nonnegativity of each numerator factor. The
off-diagonal information in this remainder is still genuinely
four-point information. Keeping only its known diagonal does not
give a nonzero universal Loewner lower bound for the whole R.

## 3. Integrate inverse covariance instead of a Gaussian Riccati bound

Let `J_e(s)` be any piecewise continuously differentiable,
coordinatewise nondecreasing finite coupling path, `0<=s<=1`.
All fields remain zero. Denote its covariance and inverse by
`G_s` and `P_s=G_s^{-1}`; let `g_e(s)=G_s(u,v)` for `e={u,v}`.
For a two-coordinate matrix define

\[
 B(g)=\frac1{1-g^2}
       \begin{pmatrix}-2g&1+g^2\\1+g^2&-2g\end{pmatrix}.
 \tag{NG9}
\]

The exact SG5 derivative and NG4 give the exact decomposition

\[
 \boxed{\quad
 P_s'=-\sum_e\dot J_e(s)E_e B(g_e(s))E_e^{\mathsf T}
       +\sum_e\dot J_e(s)P_sR_s^eP_s.
 \quad}
 \tag{NG10}
\]

The second sum is PSD. To check the first, use
`P_s C_e=E_e` and subtract the edge adjacency from
`2g Q^{-1}`. This is an equality in the actual intermediate law,
not a replacement of that law by a block-independent approximation.

The eigenvalues of B in the normalized endpoint sum and difference
directions are

\[
 b_+(g)=\frac{1-g}{1+g},\qquad
 b_-(g)=-\frac{1+g}{1-g}.
 \tag{NG11}
\]

Both decrease as g increases. Thus any certified same-path lower
bound `0<=r_e(s)<=g_e(s)` gives

\[
 \begin{split}
 P_1&\succeq H_r,\\
 H_r&:=G_0^{-1}-\sum_e\int_0^1
       \dot J_e(s)E_e B(r_e(s))E_e^{\mathsf T}\,ds,\\
 H_r\succ0&\quad\Longrightarrow\quad
 \boxed{\ G_1\preceq H_r^{-1}.\ }
 \end{split}
 \tag{NG12}
\]

Inversion reverses Loewner order only after the positive-definiteness
test displayed here. The precision lower bound itself does not
require H_r to be positive. A failed positivity test says nothing
negative about the existence or positivity of the physical covariance.

The exact unspent damping matrix is

\[
 \Omega=\int_0^1\sum_e\dot J_e(s)P_sR_s^eP_s\,ds\succeq0.
 \tag{NG13}
\]

Using actual g rather than r, NG10 integrates to the equality
`P_1=H_g+Omega`. A quantitative lower bound on Omega is therefore a
specific further nonlinear propagation target. It requires the
same pinned conditional covariances in NG6 and the same intermediate
inverse covariance; separate optimizations in unrelated laws cannot
be substituted.

## 4. Explicit rational bond increments and the block Bethe form

Suppose bond e is increased by `delta J_e>=0`, with
`t_e=tanh(delta J_e)`. Let `0<=l_e<=g_e(0)` be a certified initial
correlation lower bound and put `h_e=atanh(l_e)`. Keeping only this
edge increase and the initial graph gives, by the exact binary tilt
and GKS,

\[
 g_e(s)\ge
 \tanh\{h_e+J_e(s)-J_e(0)\}.
 \tag{NG14}
\]

This remains valid while any other couplings increase. The primitive
in NG12 can consequently be evaluated explicitly:

\[
 \begin{split}
 A_e&=\sinh^2(h_e+\delta J_e)-\sinh^2h_e
   =\frac{t_e\{2l_e+t_e(1+l_e^2)\}}
          {(1-l_e^2)(1-t_e^2)},\\
 B_e&=\sinh(h_e+\delta J_e)\cosh(h_e+\delta J_e)
          -\sinh h_e\cosh h_e
   =\frac{t_e(1+l_e^2+2l_et_e)}
          {(1-l_e^2)(1-t_e^2)},\\
 H_l&=G_0^{-1}+\sum_{e=uv}
       \{A_e(e_ue_u^{\mathsf T}+e_ve_v^{\mathsf T})
          -B_e(e_ue_v^{\mathsf T}+e_ve_u^{\mathsf T})\}.
 \end{split}
 \tag{NG15}
\]

If H_l is positive definite, `G_1 <= H_l^{-1}` in Loewner order.
Everything in NG15 is rational when l and t are rational. Its
edge correction has sum-direction eigenvalue
`-t_e(1-l_e)/[(1+t_e)(1+l_e)]` and difference-direction eigenvalue
`t_e(1+l_e)/[(1-t_e)(1-l_e)]`. Increasing an initial lower bound l
improves H_l in Loewner order.

In particular, start from independent free blocks and add previously
absent cross-block bonds. Taking `l_e=0`,

\[
 \boxed{\quad
 H_{\rm block}=G_0^{-1}
     +\sum_{e=uv}\left\{
       \frac{t_e^2}{1-t_e^2}(e_ue_u^{\mathsf T}+e_ve_v^{\mathsf T})
       -\frac{t_e}{1-t_e^2}(e_ue_v^{\mathsf T}+e_ve_u^{\mathsf T})
                      \right\}.
 \quad}
 \tag{NG16}
\]

For singleton initial blocks this is the usual weighted Bethe Hessian.
The classical matrix and entrywise nonbacktracking susceptibility
bounds appear in Saade, Krzakala and Zdeborova [SKZ], equation (7),
Theorem 2.2 and Corollary 2.3. The present derivation starts with exact
block covariances and uses the inherited fixed-pair PSD input to
obtain Loewner order. No claim of a new Bethe-Hessian formula is made,
and the entrywise theorem in [SKZ] is not cited as a Loewner theorem.

The new precision exceeds the earlier Gaussian precision. For a
single increment `delta J` and `t=tanh(delta J)`, the difference
between its NG16 edge correction and the Gaussian edge correction
`-delta J (e_ue_v^T+e_ve_u^T)` has eigenvalues

\[
 \delta J-\frac{t}{1+t}>0,\qquad
 \frac{t}{1-t}-\delta J>0
 \quad(t>0).
 \tag{NG17}
\]

These inequalities follow by integrating NG11 from the strict
inequality `g>0` along the nonzero edge increase, or directly from
the integral for atanh. Thus NG16 can pass a finite gluing test after
the Gaussian resolvent has reached its pole. It remains necessary
to certify positivity of the new precision.

### A single exact update has no artificial pole

If only one bond is increased and l is its **actual** initial
correlation g, the NG15 precision is positive definite for every
finite increment. In the two endpoint sum and difference directions,
the relevant whitened eigenvalues are
`(1+tg)/(1+t)` and `(1+tg)/(1-t)`, both positive. Its inverse is

\[
 H_g^{-1}=G+\frac{t}{1+tg}\,GE_{uv}B(g)E_{uv}^{\mathsf T}G.
 \tag{NG18}
\]

The exact binary-tilt update gives the sharper identity

\[
 G_{\rm new}=H_g^{-1}-\frac{t}{1+tg}R^{uv}.
 \tag{NG19}
\]

If the added bond joins two initially independent components, g=0
and the initial fixed-pair cumulant matrix is zero. Equation NG19 is
then equality without a remainder. Consequently NG16 is exact when
independent blocks are joined by single bonds along a block tree.
Loops and multiple bonds between connected blocks are precisely where
the additional damping can matter. Iterating NG19 with an arbitrary
upper covariance in place of its actual input is not justified by
this formula; NG12 supplies the valid certificate with explicit
lower bounds and positivity tests.

## 5. Eight-cube reflection reduction

Now take eight free n-cubes, `n>=2`, and join them into the free
`2n` cube with the original homogeneous coupling beta on each cut
bond. Write `t=tanh beta`,

\[
 a=\frac{t^2}{1-t^2},\qquad
 b=\frac{t}{1-t^2},\qquad
 k=b-a=\frac{t}{1+t}.
 \tag{NG20}
\]

As in SG, reflect the local coordinates inside every child so its
three inner faces are `x_j=1`. Let G_n be its physical covariance,
`D_j=diag(1_{x_j=1})`, and `D_I=D_1+D_2+D_3`. The diagonal counts
face occurrences; corners and edges are not collapsed to one
occurrence. Let `P_I` and `P_O` be the inner and outer three-face
occurrence maps. Set

\[
 \Gamma_{II}=P_IG_nP_I^{\mathsf T},\quad
 \Gamma_{OO}=P_OG_nP_O^{\mathsf T},\quad
 \Gamma_{OI}=P_OG_nP_I^{\mathsf T},\quad
 \Gamma_{IO}=\Gamma_{OI}^{\mathsf T}.
 \tag{NG21}
\]

The matrix `Gamma_II` is SG's `Gamma_n^(3)`.

The octant labels form `{0,1}^3`. Fourier transformation in these
labels, with characters `epsilon=(epsilon_1,epsilon_2,epsilon_3)`
and `epsilon_j=+1` for even reflection parity, splits NG16 into
the eight physical n-cube matrices

\[
 H_\epsilon=G_n^{-1}
         +\sum_{j=1}^3(a-b\epsilon_j)D_j.
 \tag{NG22}
\]

This follows directly because each cut bond connects a local face
site to the identical local site in the neighboring octant. A matched
endpoint pair contributes `a` to each diagonal and `-b` times the
octant flip. Therefore

\[
 H_\epsilon\succeq H_+,
 \qquad H_+=G_n^{-1}-kD_I,
 \qquad
 H_{\rm block}\succ0
 \ \Longleftrightarrow\\
 q_n^{\rm rep}:=k\lambda_{\max}(\Gamma_n^{(3)})<1.
 \tag{NG23}
\]

The last equivalence uses the common nonzero spectra of
`G_n^{1/2}D_IG_n^{1/2}` and `P_IG_nP_I^T`. It is exact for the
specified reflection-matched assembly; it is not a bound for arbitrary
interface identifications.

Both `k=t/(1+t)` and every free covariance entry increase with t.
Perron comparison therefore makes the scalar test in NG23 monotone
in t. A rational positive-vector certificate at the upper endpoint
of the critical enclosure certifies the test on the whole interval.
This argument does not assume that `G_n(t)` increases in Loewner
order; that stronger statement is not used.

## 6. Retain the complete outer matrix

The physical parent covariance and its boundary-occurrence covariance
commute with the three central reflections. At beta>0 the latter is
entrywise strictly positive, so its Perron vector is invariant under
those reflections. Its top eigenvalue is consequently attained in the
all-even sector.

On that sector NG12 and NG23 give the outer matrix bound

\[
 \boxed{\quad
 \lambda_{\max}(\Gamma_{2n})
  \le\lambda_{\max}(\mathcal B_n(k)),\qquad
 \mathcal B_n(k)
   :=\Gamma_{OO}
       +k\Gamma_{OI}(I-k\Gamma_{II})^{-1}\Gamma_{IO}.
 \quad}
 \tag{NG24}
\]

Here Gamma_2n is the full six-face parent occurrence covariance,
while the matrices on the right are the three inner and three outer
faces of one child. The Fourier transform uses normalized octant
characters, so no factor eight appears in the eigenvalue bound.
The identity for the projected inverse follows from the Neumann
series for `(G_n^{-1}-kP_I^TP_I)^{-1}`.

If `q_n^rep<1`, every factor in that series is entrywise nonnegative.
For a known `k_bar>=k` satisfying
`k_bar lambda_max Gamma_II<1`, replacing k by k_bar is safe. Likewise,
known entrywise upper bounds on the free blocks are safe in this
particular nonnegative series. This is the interval mechanism used by
the companion finite execution; it is separate from Loewner
monotonicity in beta.

The scalar weakening is

\[
 \lambda_{\max}(\mathcal B_n(k))
    \le\frac{\lambda_{\max}(\Gamma_n^{(3)})}{1-q_n^{\rm rep}}
    \le\frac{\lambda_{\max}(\Gamma_n)}{1-q_n^{\rm rep}},\\
 c_{2n}\le\frac{c_n}{2(1-q_n^{\rm rep})},
 \qquad c_n=\frac{\beta^2}{n}\lambda_{\max}(\Gamma_n).
 \tag{NG25}
\]

For the first inequality, write
`H_+^{-1}=G_n^{1/2}(I-kG_n^{1/2}D_IG_n^{1/2})^{-1}G_n^{1/2}`
and project to the outer faces. Their norm equals that of the inner
three faces by inversion symmetry. The full matrix NG24 retains
information discarded by NG25, including the size of the
outer-to-inner covariance.

The Loewner comparison above concerns zero-field physical
covariances. To obtain the corresponding operator bound for every
original conditional covariance and finite additional field, use
FR's separate exact spectral envelope
`sup ||C||op=(beta^2/(2n))lambda_max(Gamma_2n)`.
No Loewner comparison between arbitrary-field covariance and the
zero-field covariance is asserted. Nor does Loewner order by itself
give the noncommuting weighted fourth-trace target of FR.

## 7. Lower edge correlations retain small return loops

Suppose the cut bonds have common intermediate coupling J, while
each child keeps its final internal coupling beta. If a uniform lower
bound `r(J)<=G_J(u,v)` holds for every cut bond, then the same
reflection decomposition replaces k in NG23--NG25 by

\[
 k_r=\int_0^\beta\frac{1-r(J)}{1+r(J)}\,dJ.
 \tag{NG26}
\]

The odd-parity edge coefficient is instead the positive quantity
`integral_0^beta (1+r)/(1-r) dJ`, so the all-even sector is still the
least precision sector. A lower r is safe because both eigenvalues
in NG11 are decreasing. An arbitrary independently chosen final-law
correlation cannot replace a same-path lower bound r(J).

### Two original square returns

For every cut bond of an n-cube assembly with `n>=2`, choose one
available step in each of the two tangential directions within its
interface. Together with the neighboring cut bond each step gives
a length-three path between the original endpoints. The two path
interiors are disjoint. Their other two edges remain inside the
free children, with transmission t; their middle cut edge has
transmission `u=tanh J`.

Delete all other edges except the direct cut bond and these two
paths. Exact path integration and GKS give

\[
 r(J)=\tanh\{J+2\operatorname{atanh}(t^2\tanh J)\}
       \le G_J(u_0,v_0).
 \tag{NG27}
\]

The names `u_0,v_0` here denote the fixed endpoint sites, to distinguish
them from the integration variable u. Internal partition factors
cancel before the two endpoint correlation is taken. The construction
also works for cross bonds in arbitrary finite box tilings by n-cubes,
not only the eight-cube assembly.

Substituting NG27 in NG26 gives the explicit scalar

\[
 \boxed{\quad
 k_2(t)=\int_0^t
      \frac{1}{(1+u)^2}
      \left(\frac{1-t^2u}{1+t^2u}\right)^2du
       <\frac{t}{1+t}\quad(t>0).
 \quad}
 \tag{NG28}
\]

The integrand is rational and positive. Whole-interval use must bound
both the moving upper endpoint and the internal factor t. For example,
on `t_-<=t<=t_+`, replacing the latter by t_- and integrating to
t_+ gives a safe upper bound. A numerical evaluation at t_+ alone
does not establish monotonicity of k_2. A rational analytic majorant
or a proved derivative sign supplies a finite certificate.

More disjoint return paths or a larger exactly integrated finite
patch may give a stronger same-path r. The price and the residual
matrix Omega remain explicit. Merely observing a larger final
nearest-neighbor correlation is insufficient.

## 8. A stronger finite critical test and its remaining scalar limit

Let `k(beta)>0` be a coefficient obtained uniformly for cut bonds in
arbitrary tilings by fixed n-cubes, as for NG20 or NG28. Every edge
precision correction has smallest eigenvalue `-k`; hence on any
tiled finite box

\[
 H\succeq G_0^{-1}-kD_{\rm cut}.
 \tag{NG29}
\]

The cut occurrence diagonal is bounded by the six-face occurrence
diagonal in every child. Therefore, if

\[
 q_{\rm full}:=k(\beta)\lambda_{\max}(\Gamma_n(\beta))<1,
 \tag{NG30}
\]

then `H >= (1-q_full)G_0^{-1}>0`, and NG12 implies

\[
 \|G_{\rm joined}\|_{\rm op}
  \le\frac{\|G_n\|_{\rm op}}{1-q_{\rm full}}
 \tag{NG31}
\]

uniformly in the number of tiles. The free-exhaustion, susceptibility,
and positive-field argument of SG19--SG21 then gives finite infinite
free susceptibility and zero spontaneous magnetization. The strict
finite inequality persists on an open coupling interval by
continuity. It therefore cannot hold at or above the original
critical point:

\[
 \boxed{\quad
 k(\beta_c)\lambda_{\max}(\Gamma_n(\beta_c))\ge1.
 \quad}
 \tag{NG32}
\]

This is also a usable certified lower-bound criterion for beta_c:
an explicit beta_0 satisfying NG30 is strictly subcritical. For
singleton blocks and `k=t/(1+t)`, it reduces to `6t/(1+t)<1`,
or `t<1/5`. Exact larger child covariances and loop corrections can
strengthen that finite test. The companion execution records any
new rational endpoints actually certified; none is presumed here.

Finally, covariance block Cauchy--Schwarz gives the inherited relation
`lambda_max Gamma_n <= 2 lambda_max Gamma_n^(3)`. Thus at criticality

\[
 k(\beta_c)\lambda_{\max}(\Gamma_n^{(3)}(\beta_c))\ge\frac12.
 \tag{NG33}
\]

The coarse last inequality in NG25 consequently cannot strictly
contract at criticality, even after replacing k by a uniformly valid
loop-improved coefficient. The sharper first inequality and full
outer matrix NG24 are not excluded by this argument. Nor does NG33
prevent the actual normalized surface norm from vanishing.

The substantive next target is to retain enough outer-to-inner
information or enough of the actual pinned difference NG6 to pay a
uniform scale step. This continuation supplies a finite nonlinear
comparison that can pass where the previous Gaussian comparison
fails, while keeping that unproved all-scale requirement explicit.

## 9. Sources, computation and scope

* [SC](source-cone-propagation.md), Sections 2.1 and 7: the inherited
  fixed-pair PSD theorem for signed first sources and nonnegative
  last sources. Its frozen source is
  [fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md),
  Sections 1 and 7, blob `0737ca3d32e3fbb2078b86e61830b2560bdb92c7`.
  The theorem is an explicitly inherited input, not independently
  re-proved here.
* [SG](surface-gluing-obstruction.md), SG5, SG15--SG16 and SG19--SG22:
  the exact physical cut equation, reflection-matched geometry and
  finite-tile critical obstruction. NG4--NG33 supply the new
  nonlinear precision and return-patch deductions.
* [CR](collective-response-flow.md), CR2 and CR5: the elementary
  normalized binary-tilt identity, used in NG14 and NG19.
* [FR](free-surface-response-gate.md), FR1--FR7: transfer of finite
  free-cube spectral bounds to the original conditional Hessians.
* [SKZ] A. Saade, F. Krzakala and L. Zdeborova,
  [Spectral Bounds for the Ising Ferromagnet on an Arbitrary Given
  Graph](https://arxiv.org/pdf/1609.08269), equation (7), Theorem 2.2
  and Corollary 2.3: the classical singleton Bethe-Hessian formula
  and entrywise susceptibility bound. The primary paper was read
  for attribution; its entrywise theorem is not used as a substitute
  for NG1.

The new exact finite calculation is owned by
[precision-gluing-execution.md](precision-gluing-execution.md), with
its linked script and saved report. This analytic note does not
independently rerun that calculation. All other units were treated
as read-only. The full original conformal-limit proposition and
an all-scale Binder floor remain open.
