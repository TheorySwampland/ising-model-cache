# Source labels self-average along the complete variance-loss history

Date: 2026-10-29 UTC (2026-10-28, America/Los_Angeles).
Tenth exploration batch, starting from
`main@5ac7ff843f664eb4213c0999b180b8ca491448d2`.
The unit ENTRY was read in full. This is an author derivation, not an
independent review or a literature-priority claim. The prescribed
positive Binder amplitude and conformal-limit problem remain open.

## 1. What is strengthened

The previous [CO3–CO9][CO] recovers the original marked component law
by choosing one component of the actual deletion history with
probability proportional to its variance loss. That identity averages
over the history. Here the source-pair occupation measure is shown to
concentrate **conditional on a single complete history**.

The useful extra fact is specific to source labels. For a nonnegative
pair mask, its unnormalized two-point mass decreases pointwise under
free-domain deletion, and its decrement is at most the full source
variance decrement. This pays its martingale quadratic variation by
the existing whole-history fourth budget.

Three consequences follow without a deletion-count factor:

* Every fixed bounded source-pair statistic has variance at most
  \(2B_H/3\) under the random loss-weighted occupation measure.
* On any partition into q source-label cells, the label of a
  variance-loss-selected component becomes independent of the
  **entire unselected history**, in total variation at most
  \(\sqrt{qB_H/3}\). The selected index is not retained in this
  decoupling statement.
* At the original spatial scale R, the mean Wasserstein errors are
  \(O(B_H^{1/6})\) for the ordered source pair and
  \(O(B_H^{1/3})\) for either single source endpoint. A uniform
  prefix version follows the actual correlation-loss measure.

These statements compare to the original source law at that scale;
they require no limiting two-point shape. They do not make the full
components independent or control arbitrary geometry-dependent
postselection at relative Binder precision.

## 2. The actual finite experiment and its monotone source measures

Let H be a finite zero-field free ferromagnetic pair Ising graph and
fix \(w_x\ge0\), not identically zero. In every induced remainder D
keep the original internal couplings and restricted source
\(X_D=\sum_{x\in D}w_x\sigma_x\). Set

\[
 v_D=\mu_DX_D^2,\qquad v_0=v_H>0,\qquad
 K_H=-\kappa_{4,H}(X_H),\qquad B_H=K_H/v_0^2.
 \tag{SO1}
\]

Run the original sourced-plus-vacuum deletion chain. Its record
\(\rho_j\) contains the ordered source pair
\(e_j=(a_j,b_j)\), the complete component \(C_j\), and both internal
integer currents. Write

\[
 D_0=H,\quad \rho_j\sim Q_{D_{j-1}},\quad
 D_j=D_{j-1}\setminus C_j,\quad
 \delta_j=v_{j-1}-v_j,\quad \omega_j=\delta_j/v_0.
 \tag{SO2}
\]

After source extinction append cemetery records to the deterministic
horizon \(m=|\{x:w_x>0\}|\). Thus \(v_m=0\) and
\(\sum_j\omega_j=1\). All weights remain the original ones.

On the finite ordered source-pair space \(\mathcal E\), introduce
the unnormalized remaining measure

\[
 q_D(a,b)=\frac{w_aw_b}{v_0}
       \mathbf1_{\{a,b\in D\}}G_D(a,b),\qquad
 p=q_H,\qquad q_D(\mathcal E)=v_D/v_0.
 \tag{SO3}
\]

The initial p is a probability. Griffiths monotonicity gives,
entrywise, \(0\le q_{D'}\le q_D\) when \(D'\subset D\), including
zero extension at missing endpoints and repeated marks. Define

\[
 \mu_n=\sum_{j\le n}\omega_j\delta_{e_j},\qquad
 \lambda_n=p-q_{D_n},\qquad
 a_n=1-v_n/v_0.
 \tag{SO4}
\]

Both measures are positive and have mass \(a_n\). The first records
the actual sampled source labels. The second is the actual
correlation loss in the current remainder; it is random through
\(D_n\), not replaced by a deterministic profile. At completion,
\(\lambda_m=p\) and \(\mu_m\) is a probability.

For any fixed \(0\le f\le1\) on \(\mathcal E\), put
\(L_f(D)=v_0q_D(f)=\sum_{a,b}w_aw_bG_D(a,b)f(a,b)\), with zero
extension. Then, for each actual deletion,

\[
 0\le L_f(D_{j-1})-L_f(D_j)\le\delta_j.
 \tag{SO5}
\]

This uses only nonnegative entrywise differences and that their
unmasked sum equals \(\delta_j\). No positive-semidefinite assertion
about \(G_{D_{j-1}}-G_{D_j}\) is needed. The mask need not be a product
of two sources or a positive-semidefinite matrix.

## 3. A martingale for every source-pair mask

Apply CO7 to the fixed retained-record function \(f(a,b)\). The
process

\[
 Z_n(f)=\mu_n(f)-\lambda_n(f)
 =\frac{L_f(D_n)+\sum_{j\le n}\delta_jf(e_j)-L_f(H)}{v_0}
 \tag{SO6}
\]

is a martingale. Its increment is

\[
 Z_j(f)-Z_{j-1}(f)
 =\frac{\delta_jf(e_j)-[L_f(D_{j-1})-L_f(D_j)]}{v_0}.
\]

Both terms in the numerator lie in \([0,\delta_j]\), so the absolute
increment is at most \(\delta_j/v_0\). The inherited exact
six-leg activity budget [CF10–CF11][CF] gives
\(E\sum_j\delta_j^2\le2K_H/3\). Orthogonality of martingale
increments and the elementary square-integrable maximal inequality
therefore give

\[
 \boxed{
 E|\mu_m(f)-p(f)|^2\le\frac23B_H,\qquad
 E\max_{n\le m}|\mu_n(f)-\lambda_n(f)|^2
       \le\frac83B_H.}
 \tag{SO7}
\]

The first expectation is a variance, since CO3 gives
\(E\mu_m(f)=p(f)\). For a bounded signed f, apply SO7 after subtracting
its infimum and dividing by its oscillation. Constant parts cancel
because the two measures in SO4 have the same mass. These bounds do
not require a stopping time: the maximum already includes every
prefix, including a prefix chosen after seeing the whole history.

### A partition trace bound

Let \(\mathcal P=(E_1,\ldots,E_q)\) be any deterministic partition of
the original pair space. Set
\(Z_n^{\mathcal P}=(Z_n(\mathbf1_{E_l}))_{l\le q}\). For one deletion,
write
\[
 d_l=L_{\mathbf1_{E_l}}(D_{j-1})
              -L_{\mathbf1_{E_l}}(D_j),\qquad
 d_l\ge0,\qquad\sum_ld_l=\delta_j.
\]
The vector increment is
\((\delta_j\mathbf e_{\ell(e_j)}-d)/v_0\), whence
\[
 \|\delta_j\mathbf e_{\ell(e_j)}-d\|_2^2
 =\delta_j^2+\|d\|_2^2-2\delta_jd_{\ell(e_j)}
 \le2\delta_j^2.
\]
Summing its martingale quadratic variation proves

\[
 \boxed{
 \sum_{l=1}^q\operatorname{Var}(\mu_m(E_l))
       =E\|Z_m^{\mathcal P}\|_2^2\le\frac43B_H,\qquad
 E\max_{n\le m}\|Z_n^{\mathcal P}\|_2^2\le\frac{16}{3}B_H.}
 \tag{SO8}
\]

The second inequality is the Hilbert-space maximal inequality,
obtained by applying the scalar nonnegative-submartingale inequality
to \(\|Z_n^{\mathcal P}\|_2\). In particular,

\[
 \boxed{
 E\,d_{\rm TV}(\mu_m^{\mathcal P},p^{\mathcal P})
       \le\sqrt{qB_H/3},\qquad
 E\max_n\frac12\sum_l|\mu_n(E_l)-\lambda_n(E_l)|
       \le2\sqrt{qB_H/3}.}
 \tag{SO9}
\]

Each bound may be capped at one. The prefix expression uses variation
of equal-mass positive submeasures. It controls even an arbitrary
union of partition cells chosen using the entire deletion history.
The explicit q factor is the price of increasing spatial resolution;
it has not been replaced by the number of selected components.

## 4. Coarse labels decouple from the entire unselected history

Let \(\mathcal H\) be the full retained deletion history. Independently
sample a uniform variance level and use CO9 to choose J, so
\(P(J=j\mid\mathcal H)=\omega_j\). Retain only the partition label
\(L=\ell(e_J)\), in addition to \(\mathcal H\). Conditionally on the
history, L has distribution \(\mu_m^{\mathcal P}\); unconditionally
it has precisely \(p^{\mathcal P}\). Consequently,

\[
 \boxed{
 d_{\rm TV}\!\left(
   \operatorname{Law}(\mathcal H,L),
   \operatorname{Law}(\mathcal H)\otimes p^{\mathcal P}\right)
 =E\,d_{\rm TV}(\mu_m^{\mathcal P},p^{\mathcal P})
 \le\sqrt{qB_H/3}.}
 \tag{SO10}
\]

This permits arbitrary events of the unselected history in the
comparison. It does **not** retain J or the uniform level: given the
history and J, the selected source pair is already known. Nor does
it retain the selected complete component in place of its coarse
source label.

There is an explicit entropy version. Remove cells with \(p_l=0\),
on which the random occupation is also zero almost surely. If the
remaining probabilities satisfy \(p_l\ge\beta>0\), then
\(D(u\Vert p)\le\sum_l(u_l-p_l)^2/p_l\) gives

\[
 \boxed{
 I(\mathcal H;L)
 =E D(\mu_m^{\mathcal P}\Vert p^{\mathcal P})
 \le\frac{4B_H}{3\beta}.}
 \tag{SO11}
\]

The identity follows from the exact marginal p, not from an
approximate change of source law. The lower bound beta is a stated
condition, and can be very small for an excessively fine partition.

Choose r independent variance levels, conditional on the same
history. Their labels \(L_1,\ldots,L_r\) have conditional law
\((\mu_m^{\mathcal P})^{\otimes r}\). The entropy chain rule gives

\[
 \boxed{
 D\!\left(\operatorname{Law}(\mathcal H,L_1,\ldots,L_r)
       \,middle\Vert\,
       \operatorname{Law}(\mathcal H)\otimes
                  (p^{\mathcal P})^{\otimes r}\right)
 \le\frac{4rB_H}{3\beta}.}
 \tag{SO12}
\]

Pinsker therefore bounds its TV by
\(\sqrt{2rB_H/(3\beta)}\). Without beta, product coupling and SO10
give \(r\sqrt{qB_H/3}\). The probability that two sampled levels
choose the same deletion step is at most

\[
 P(\exists i<l:J_i=J_l)
 \le {r\choose2}E\sum_j\omega_j^2
 \le\frac{r(r-1)}3B_H.
 \tag{SO13}
\]

Thus repeated selected indices can be discarded at this explicit
cost when it tends to zero. Different actual components are already
vertex-disjoint, but none of these estimates identifies their full
joint internal-current law with a product law.

## 5. Spatial concentration without counting microscopic labels

Let a deterministic function of the source pair take values in a
fixed bounded cube of \(\mathbb R^d\). Push the measures in SO4 to
that cube, retaining the notation \(\mu_n,\lambda_n\). For the
ordered pair of rescaled source positions take d=6; for its first
or second endpoint take d=3. All the partition estimates remain
valid because each spatial cell pulls back to a nonnegative pair mask.

Use Wasserstein distance \(W_1\) for equal-mass positive measures,
with the Euclidean cost. Both masses are at most one. Let
\(\mathcal P_l\) be nested dyadic cube partitions, with at most
\(C_d2^{dl}\) cells and mesh \(C_d2^{-l}\). The elementary tree
transport bound is

\[
 W_1(\mu_n,\lambda_n)
 \le C_d\left[2^{-J}
       +\sum_{l=1}^J2^{-l}
          \sum_{E\in\mathcal P_l}|\mu_n(E)-\lambda_n(E)|\right].
 \tag{SO14}
\]

One proof approximates a 1-Lipschitz function by its values at the
dyadic cell centers. The finest error is at most a constant times
\(2^{-J}\), since the total variations of the two measures sum to
at most two. The difference between the level-l and level-(l-1)
approximations is constant on level-l cells and bounded by
\(C_d2^{-l}\). The coarsest constant integrates to zero because the
two masses agree. Summing and taking the Lipschitz supremum proves
SO14. This proof works for the submeasures at every prefix.

Cauchy–Schwarz over the cells, SO8, and Minkowski in probability give

\[
 \left(E\max_{n\le m}W_1(\mu_n,\lambda_n)^2\right)^{1/2}
 \le C_d\left[2^{-J}
       +\sqrt{B_H}\sum_{l=1}^J2^{(d/2-1)l}\right].
 \tag{SO15}
\]

For \(d>2\), choose the integer J with
\(2^{-J}\asymp B_H^{1/d}\) when \(0<B_H\le1\); the trivial
diameter bound handles larger B. This proves

\[
 \boxed{
 \left(E\max_{n\le m}W_1(\mu_n,\lambda_n)^2\right)^{1/2}
 \le C_d B_H^{1/d},\qquad d>2.}
 \tag{SO16}
\]

No continuum approximation of the discrete measures was assumed.
Empty cells and lattice atoms remain in the same partition argument.
There is no factor depending on the source support size or the outer
volume. In particular, for a fixed compact source shape at scale R,

\[
 \boxed{
 \begin{aligned}
 \left(E\max_nW_1(\mu_n^{\rm pair},\lambda_n^{\rm pair})^2
                                        \right)^{1/2}
       &\le C_f B_H^{1/6},\\
 \left(E\max_nW_1(\mu_n^{\rm end},\lambda_n^{\rm end})^2
                                        \right)^{1/2}
       &\le C_f B_H^{1/3}.
 \end{aligned}}
 \tag{SO17}
\]

Positions are divided by R; the constants include the fixed support
diameter. At completion, the deterministic reference is respectively
the original pair law and its single-endpoint marginal

\[
 p_H(a,b)=w_aw_bG_H(a,b)/v_0,
 \qquad p_H^{\rm end}(a)=w_ac_a(H)/v_0.
 \tag{SO18}
\]

The average of the two endpoint measures obeys the same d=3 bound
by convexity of transport cost. These estimates also control a
Lipschitz spatial statistic chosen after the entire history is read,
because Wasserstein distance takes the supremum over all such tests
before expectation.

For r conditionally independent variance-level samples, coupling
their labels to r independent samples of the original spatial law
while keeping the unselected history fixed gives expected sum-cost
at most \(rC_f B_H^{1/d}\). This is a spatial comparison, not TV on
the microscopic pair space, and does not preserve the sampled
indices or clock levels.

## 6. Original critical family and exact scope of the limit

Use the prescribed critical nearest-neighbor free state and fixed
nonnegative compact smooth f, with the original normalization
\(\mu X_R^2=1\). Fix R first and exhaust finite free outer boxes H,
keeping those source coefficients. Then
\(v_H\to1\), \(K_H\to B_R\), and the original pair probabilities
converge on the finite source-pair space.

Every inequality above is first an inequality for the finite actual
history. Its constants are uniform in H. At source extinction the
reference is just the original finite-source pair law, so SO10,
SO11, and SO17 have immediate ordered finite-experiment limits. For
example,

\[
 \limsup_{H\uparrow\mathbb Z^3}
 E_H W_1(\mu_{m,H,R}^{\rm pair},p_R^{\rm pair})
       \le C_f B_R^{1/6}.
 \tag{SO19}
\]

Here replacement of \(p_{H,R}\) by \(p_R\) costs a quantity tending
to zero at the fixed finite source. The analogous single-endpoint
bound has exponent 1/3. In the branch \(B_R\to0\), these are
quenched self-averaging statements relative to the original law at
each scale, regardless of whether that law has a unique continuum
limit. No pure-power normalization is inserted.

The prefix bounds may remain statements about finite experiments,
with arbitrary history-dependent prefix choices. They do not by
themselves construct a unique infinite-domain deletion process or
justify convergence of an arbitrary complete-history observable.

## 7. Why this does not close the current-geometry problem

For a general nonnegative function of the complete current component,
CO7 supplies an **annealed** decrement of its activity. It does not
give SO5. Even the original source-pair monotonicity used here does
not assert that whole component laws are pointwise monotone under
deletion. Applying the martingale bracket bound to an arbitrary
current geometry event would therefore skip a missing estimate.

In particular, CO3 alone does not identify two independently chosen
variance-clock components with two independent original augmented
components. The old [NA][NA] comparison concerns one native and one
augmented component, and explicitly does not provide the analogous
two-augmented comparison. The present spatial or coarse-label
decoupling does not remove that distinction.

The coarse-partition results can pay source-label adaptation to a
whole history at controlled resolution. They do not show that a
component selected for native contact or a large geometric effect
has a small density relative to the variance-loss law. Nor are
\(B_R^{1/6}\), \(B_R^{1/3}\), or a generic \(\sqrt{B_R}\) error
relative \(o(B_R)\) errors for Binder-sized events.

The original fourth-deficit pair law of ML17 is a different bias.
SO18 is the ordinary second-moment source law recovered by CO.
Neither the occupation measure nor its deterministic reference has
been silently replaced by that fourth-deficit law.

## 8. Provenance and relation to the previous results

* [CO1–CO10][CO], published at
  `48c9ff93dc64f880e7aa12d64d5528021dff930c`: the complete retained
  record, exact positive-activity occupation exchange and the
  variance-level selection. The new step here is the source-mask
  pointwise decrement, followed by quadratic variation,
  full-history label decoupling, and multiscale spatial transport.
* [CF9–CF15][CF]: the original positive six-leg identity pays
  \(E\sum\delta_j^2\le2K_H/3\) over the complete actual history.
  Its frozen GG22 source and assumptions are retained. Its previously
  established proof is used, not independently reviewed again.
* Frozen [GI15 and GI21–GI23][GI]: the activity exchange and the
  earlier accepted-prefix endpoint comparison. GI23 compares the
  first m ordinary deletion endpoint pairs to a product law with
  error \({m\choose2}B_H/2\). The new result uses variance-loss
  sampling across the whole completed history and can retain that
  entire unselected history in the coarse-label comparison. These
  are distinct experiments.
* Griffiths domain monotonicity is used only for spin correlations.
  Its finite current setting and the distinction from general
  current monotonicity were reopened in the primary
  [Aizenman–Duminil-Copin text][ADC], Appendix A.1. The elementary
  martingale, entropy, and dyadic transport arguments needed here
  are given explicitly above.
* [NA][NA], frozen blob
  `2054dd3117b45bc616415c53e01df5fb7f92c416`, was read for the precise
  one-native/one-augmented boundary of its comparison. No later
  power-law hypotheses from that note enter this manuscript.

No numerical example or new independent audit was added. The
remaining amplitude and geometric-selection obligations are kept
explicit rather than inferred from source-label self-averaging.

[CO]: current-occupation-law.md
[CF]: cascade-field-stability.md
[GI]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/green-interaction-transfer.md
[NA]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md
[ADC]: https://arxiv.org/html/1912.07973v4
