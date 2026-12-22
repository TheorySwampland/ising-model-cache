# The local hardening scalar does not close the anisotropy Hessian channel

Date: 2026-10-28 (America/Los_Angeles). Session 9 continuation.

## Status and interface

This note proves an unconditional finite-model extension of the scalar-contact result in [quadratic-anisotropy-response.md](quadratic-anisotropy-response.md). It allows an arbitrary spatially varying coefficient of the additional scalar

\[
H_x=A_x+D_x,
\quad A_x=\sum_{i=1}^3\sigma_{x-e_i}\sigma_{x+e_i},
\quad D_x=\sum_{i<j}\sum_{s,t=\pm1}
\sigma_{x+s e_i}\sigma_{x+t e_j}.
\tag{1}
\]

Thus `H_x` is the sum of all 15 unordered pairs of distinct neighbors of `x`. The [session 7 local effective action](https://github.com/TheorySwampland/ising-model-cache/blob/17bfe834bde303a3e7160783bdd00bc489076071/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/local-effective-action.md), Eq. (LE23), identifies the same direction in its leading hardening correction,

\[
-\frac{3\beta}{8g}\sum_{\langle u,v\rangle}\sigma_u\sigma_v
+\frac{\beta^2}{8g}\sum_xH_x.
\]

That identifies a useful interface. No hardening expansion, cluster-expansion theorem, critical tuning, or limit passage from that work is assumed here. Only the explicit local spin polynomial `H_x` is used.

The comparison scalar from the diagonal anisotropy Hessian is

\[
P_x=1+\frac13A_x-\frac16D_x.
\tag{2}
\]

The result is that arbitrary local `H_x` counterterms, even with either sign, still cannot cancel this contact in the full microscopic observable space. A quantitative obstruction remains after optimizing all those coefficients. This does not imply an obstruction to the conformal-limit problem or to a quotient defined only by smooth spin tests.

## 1. Setting and theorem

Use the zero-field nearest-neighbor Ising Gibbs measure with a fixed finite coupling `beta>0` on `Z^3`, or first on a finite free box and then exhaust to the prescribed state. All source coefficient arrays below have finite support, and every active center has its complete six-neighbor star. The coupling can be set to the original `beta_c` throughout. Local score witnesses are formed only where their full spin supports lie in the finite box; every fixed witness satisfies this after a sufficiently large exhaustion.

Write

\[
q_*:=\operatorname{sech}^2(6\beta).
\]

Given arbitrary real finite-support arrays `w_x,k_x` and any finite nearest-neighbor energy combination `K`, define

\[
S_{w,k,K}=\sum_xw_xP_x+\sum_xk_xH_x+K.
\tag{3}
\]

**Theorem 1.** Uniformly in `w,k,K`,

\[
\boxed{\operatorname{Var}(S_{w,k,K})
\ge\frac3{11}\operatorname{sech}^4(6\beta)
\sum_xw_x^2.}
\tag{4}
\]

The coefficient arrays of `K` can have arbitrary signs, magnitudes, and finite supports. The same is true of `k`; no positivity or relation between `k` and `w` is assumed. Constants added to the action have no effect.

The proof gives a conditional lower bound before the two parities are combined. It also gives a genuine non-tightness corollary, stated below.

## 2. Exact coefficient reduction

Condition on all even-parity spins. The odd-parity spins are independent under this conditional law, with means `m_u` and conditional variances

\[
q_u=1-m_u^2\ge q_*.
\tag{5}
\]

Every nearest-neighbor energy term is affine in the unconditioned odd spins. Terms with odd centers in (1) and (2) use only even spins and become constants. For even centers define

\[
\alpha_x=w_x/3+k_x.
\tag{6}
\]

The coefficient of the opposite pair `{x-e_i,x+e_i}` is `alpha_x`. This pair has a unique common nearest-neighbor center, so no other center contributes to its coefficient.

For a diagonal pair of odd spins `{u,v}`, at distance `sqrt(2)`, let `x,y` be its two common even centers. Its coefficient is

\[
-\frac16(w_x+w_y)+(k_x+k_y)
=\alpha_x+\alpha_y-\frac12(w_x+w_y).
\tag{7}
\]

The even centers form the face-centered cubic graph: connect `x,y` when `y-x` is one of `+-e_i+-e_j`, `i != j`. The diagonal spin pairs are in one-to-one correspondence with its unordered edges. Let

\[
(Bf)_{\{x,y\}}=f_x+f_y
\tag{8}
\]

on this graph, with each edge counted once.

Expand the conditional polynomial in products of centered independent odd spins. Distinct degree-two products are orthogonal, including products sharing one endpoint. The degree-two coefficients are unchanged by centering. Consequently

\[
\operatorname{Var}(S_{w,k,K}\mid\sigma_{\rm even})
\ge q_*^2\left[3\|\alpha\|_2^2
+\|B(\alpha-w/2)\|_2^2\right],
\tag{9}
\]

where the vertex norms on the right run over the even centers. The three opposite pairs at each center supply the first term. All diagonal pairs supply the second term. The affine part can only add conditional variance.

## 3. A uniform signless gap on the face-centered cubic graph

**Lemma 2.** Every finitely supported real `f` on either parity sublattice satisfies

\[
\boxed{\|Bf\|_2^2\ge8\|f\|_2^2.}
\tag{10}
\]

**Proof.** Each unit cube contains four vertices of a specified parity. Those four vertices form a complete graph `K_4` in the face-centered cubic graph. For four real numbers,

\[
\sum_{1\le i<j\le4}(a_i+a_j)^2
=2\sum_{i=1}^4a_i^2+\Big(\sum_{i=1}^4a_i\Big)^2
\ge2\sum_{i=1}^4a_i^2.
\tag{11}
\]

Sum this inequality over all unit cubes. Every parity vertex belongs to eight cubes; every face-centered cubic edge is a face diagonal and belongs to two cubes. The left side is therefore `2||Bf||_2^2`, and the first term on the right is `16||f||_2^2`. Dividing by two proves (10). `QED`.

The role of the tetrahedra is substantive: pair sums cannot support a nearly alternating zero mode on this graph. A generic graph need not possess such a uniform signless gap.

Combine (9) and (10), then complete the square:

\[
\begin{aligned}
3\|\alpha\|_2^2+\|B(\alpha-w/2)\|_2^2
&\ge3\|\alpha\|_2^2+8\|\alpha-w/2\|_2^2\\
&=11\|\alpha-4w/11\|_2^2+\frac6{11}\|w\|_2^2.
\end{aligned}
\tag{12}
\]

Therefore

\[
\operatorname{Var}(S_{w,k,K}\mid\sigma_{\rm even})
\ge\frac6{11}q_*^2\sum_{x\,\rm even}w_x^2.
\tag{13}
\]

Taking expectations bounds total variance below by the same expression. Reversing parities gives the odd-center bound. One parity contains at least half the `w_x^2` mass, proving (4).

For finite boxes, extend `w,k` by zero to the full face-centered cubic graph. Any nonzero edge coefficient in (7) has at least one active center; the corresponding physical spin pair lies in that center's full star. Thus the coefficient reduction and full-graph inequality are valid when the active stars are inside the box. Safe free-box exhaustion automatically meets this requirement. No periodic boundary condition or boundary symmetry is needed.

## 4. Exact local duals annihilating both scalar counterterm families

Define the normalized conditional residual

\[
R_u=\frac{\sigma_u-m_u}{1-m_u^2}.
\]

For nonadjacent sites `u,v`, conditional independence gives the exact identity

\[
E[R_uR_v F]=E[\partial_u^B\partial_v^BF],
\tag{14}
\]

where `partial^B` is half the difference of the two spin values. Set

\[
C_x=\frac13\sum_iR_{x-e_i}R_{x+e_i}.
\tag{15}
\]

For a face-centered cubic edge `{x,y}`, let `{u,v}` be the corresponding diagonal pair of common neighbors and put

\[
\boxed{W_{xy}=R_uR_v-C_x-C_y.}
\tag{16}
\]

This is a bounded local observable, with its coefficients fixed by the original Gibbs specification. It need not be individually cubic invariant; the family transforms with its face-centered cubic edge.

The exact pair identities are

\[
EW_{xy}=0,\qquad E[W_{xy}K]=0
\quad\text{for every nearest-neighbor }K,
\tag{17}
\]

\[
\boxed{E[W_{xy}H_z]=0\quad\text{for every }z,}
\tag{18}
\]

and

\[
\boxed{E[W_{xy}P_z]
=-\frac12\big(\mathbf1_{\{z=x\}}+\mathbf1_{\{z=y\}}\big).}
\tag{19}
\]

To verify (18), the pair `{u,v}` appears in `H_z` exactly for `z=x,y`, in both cases with coefficient one. The opposite-pair score satisfies `E[C_xH_z]=1_{x=z}`; the two terms cancel. For (19), the diagonal pair coefficient in `P_x` and `P_y` is `-1/6`, whereas `E[C_xP_z]=1_{x=z}/3`. Their difference is `-1/2` at each endpoint.

It follows that

\[
\boxed{E[W_{xy}S_{w,k,K}]=-(w_x+w_y)/2,}
\tag{20}
\]

independently of all `k` and all nearest-neighbor coefficients. This provides explicit local observables detecting the uncancelled channel. If every such pairing vanished, `Bw=0`; (10) would force `w=0` on each parity.

For the original diagonal anisotropy Hessian response, finite-volume mean corrections are nearest-neighbor energy combinations. They are therefore annihilated by the same duals. This gives a response statement with all second-derivative path choices in the declared span retained.

## 5. Non-tightness for an extensive contact

The conditional polynomial in the proof remains degree at most two after including arbitrary `k_xH_x`. The following estimate is uniform in its coefficients and conditional spin means:

\[
E[X^4\mid\sigma_{\rm even}]
\le\frac{6912}{q_*^2}
\big(E[X^2\mid\sigma_{\rm even}]\big)^2,
\tag{21}
\]

for every degree-at-most-two polynomial `X`, including a deterministic centering.

For completeness, standardize the independent spins to centered variance-one variables. Their fourth moments are at most `4/q_*`. A linear polynomial obeys the corresponding fourth/second-moment bound by expansion. For the homogeneous quadratic part, randomly divide its variables into two groups and retain only cross-group terms. Each pair is retained with probability one half, so Jensen contributes a factor `16`. Condition successively on the two groups and apply the linear bound twice. Finally use `|c+L+Q|^4 <= 27(|c|^4+|L|^4+|Q|^4)`. This gives precisely the constant in (21), with no assumption on the coefficient signs or sizes.

Choose the parity containing at least half the `w_x^2` mass. Equation (13) bounds its conditional second moment of `S_{w,k,K}-c` below by `(3/11)q_*^2||w||_2^2`, for every real deterministic `c`. Conditional Paley--Zygmund gives

\[
\boxed{\mathbb P\left\{|S_{w,k,K}-c|
\ge q_*\sqrt{\frac3{22}}\,\|w\|_2\right\}
\ge\frac{q_*^2}{27648}.}
\tag{22}
\]

Thus `||w_a||_2 -> infinity` implies no tight subsequence, even after arbitrary `a`-dependent nearest-neighbor and `H_x` counterterms and deterministic centerings. For a nonzero smooth compact profile `w_a(x)=w(ax)`, the scale in (22) is `a^{-3/2}`. This is a probability statement; it does not infer non-tightness from divergent variance alone.

## 6. What is optimized, and what is not

The proof already minimizes over every local hardening coefficient. The exact minimum of its deterministic coefficient quadratic form can also be recorded. Let `L=B^*B`; then `8I <= L <=24I` (the upper bound follows from degree 12 and `(f_x+f_y)^2 <= 2f_x^2+2f_y^2`), and

\[
\inf_\alpha\{3\|\alpha\|_2^2+\|B(\alpha-w/2)\|_2^2\}
=\frac34\langle w,L(3I+L)^{-1}w\rangle.
\tag{23}
\]

The minimizer in the `ell^2` completion is

\[
\alpha_* =\frac12(3I+L)^{-1}Lw,
\qquad
k_* =\frac16(L-6I)(3I+L)^{-1}w.
\tag{24}
\]

Equation (23) is at least `(6/11)||w||_2^2`, recovering (12). These are optimizers of the coefficient lower-bound problem, **not** Gibbs-optimal thermal counterterms or a statement that the conditional variances equal their uniform lower bounds. A finite-support restriction only increases the infimum relative to this completed problem.

## 7. Slow-source boundary and the remaining research task

The local witnesses in (16) remain negligible against fixed smooth spin cylinders at the target field normalization. With `b_a=c a^{3-Delta}` and `Phi_a(f)=b_a sum_z sigma_zf(az)`, (14) gives

\[
\big|E[R_uR_v e^{i\Phi_a(f)}]\big|
\le b_a^2|f(au)f(av)|.
\]

Since (16) has total absolute coefficient mass three in these pair scores,

\[
|E[W_{xy}e^{i\Phi_a(f)}]|
\le3b_a^2\|f\|_\infty^2.
\tag{25}
\]

A compact physical sum of such witnesses contains `O(a^{-3})` terms, giving `O(a^{3-2Delta})`. Fixed `C_b^2` cylinders obey the same bound by their Hessian norm. The limit is zero when `1/2<Delta<1`. Thus (20) proves microscopic source-space nonclosure, while (25) forbids promoting that observation into a counterexample to the sought continuum stress or scaling limit.

The conditional quadratic innovation may again be subtracted explicitly. Its pair coefficients are `alpha_x` on opposite pairs and `B(alpha-w/2)` on diagonal pairs. It is orthogonal to all conditionally affine nearest-neighbor terms, and its conditional variance has the lower bound (13). Removing it is a composite source correction outside the span of the declared nearest-neighbor and `H_x` pair directions. A slow-response bound for that subtraction is proportional to the `ell^1` mass of those coefficients; arbitrary unbounded `k` does not automatically satisfy a useful such budget.

The concrete next estimate is therefore still the response of the retained local scalar component on a declared slow-source test class, after choosing and controlling a composite subtraction. The session 7 hardening direction supplies an additional scalar operator, but the exact algebra above shows that adding this one operator direction does not close the local anisotropy Hessian channel. No claim is made about the validity or failure of its critical hardening bridge, and the original conformal-limit problem remains open.


## Proof status and attribution

This is a complete author-level algebraic derivation, not an independently reviewed or formally certified result. It extends the same-batch [quadratic response note](quadratic-anisotropy-response.md), whose conditional-score and finite Gibbs differentiation foundations are explicitly attributed there. The session-7 source is used only to identify the additional operator direction. No claim about the novelty of signless graph inequalities, conditional polynomial bounds, or the existence of a continuum stress is made.
