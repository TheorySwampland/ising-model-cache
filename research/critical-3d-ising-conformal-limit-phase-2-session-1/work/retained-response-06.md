# Area-order boundary information in the actual local retained model

Date: 2026-10-27 (America/Los_Angeles). Phase 2, session 1. Author derivation; independent review is pending. The root AGENTS.md and complete unit ENTRY.md were reread. This continuation changes direction from the tree subclasses to the prescribed critical cubic model and its actual separator posterior. No numerical search or independent audit is used.

## 1. Outcome

The local separator representation retains an area-order quantity of microscopic conditional information, even after one keeps every block moment through any fixed polynomial degree. This supplies a positive budget for the actual retained law and a quantitative obstruction to compressing its boundary state while accurately reconstructing the complete interior posterior.

Let \(\mu\) be the prescribed zero-field critical free nearest-neighbor Ising state on \(\mathbb Z^3\), with coupling \(\beta=\beta_c>0\). For an integer \(m\ge2\), set

\[
 I=\{1,\ldots,m-1\}^3,\qquad
 S=\{y\notin I:y\sim x\text{ for some }x\in I\}.
 \tag{BI1}
\]

The boundary \(S\) consists of the six open separator faces. Write
\(\mathbf X=\sigma_I\), \(\mathbf S=\sigma_S\), and let
\(\mathbf T=\mathsf T(\mathbf X)\) be the vector of interior polynomial spin moments through a fixed degree \(k\), in the interior coordinates of the session-2 separator construction. In particular \(k=0\) retains the interior magnetization.

Put

\[
 N=|S|=|\partial_e I|=6(m-1)^2,\qquad
 c_\beta=\tfrac12e^{-22\beta}\sinh(2\beta),\qquad
 \kappa_\beta=\tfrac12c_\beta^2
             =\tfrac18e^{-44\beta}\sinh^2(2\beta)>0.
 \tag{BI2}
\]

All information quantities below use natural logarithms. The new lower bound is

\[
 \boxed{
 I_\mu(\mathbf S;\mathbf X\mid\mathbf T)
 \ge \kappa_\beta N-H_\mu(\mathbf T)
 \ge \kappa_\beta N-C_k-c_k\log m.}
 \tag{BI3}
\]

It is a bound for the actual original critical law. It does not follow from a small source approximation and does not assume mixing or an unknown critical exponent.

More generally, encode the boundary by any random record \(\mathsf R\) satisfying
\(\mathbf X-(\mathbf S,\mathbf T)-\mathsf R\), and let

\[
 B_{\mathsf R}=I_\mu(\mathbf S;\mathsf R\mid\mathbf T).
 \tag{BI4}
\]

For every decoder \(Q_{\mathsf R,\mathbf T}\) assigning a probability law to the complete interior spin configuration, define
\[
 L_m=\bigl[\kappa_\beta N-H_\mu(\mathbf T)-B_{\mathsf R}\bigr]_+.
\]
Then

\[
 \boxed{
 E D\!\left(\mu(\mathbf X\in\cdot\mid\mathbf S,\mathbf T)
                \,\Vert\,Q_{\mathsf R,\mathbf T}\right)\ge L_m,
 }
 \tag{BI5}
\]

\[
 \boxed{
 E\left\|\mu(\mathbf X\in\cdot\mid\mathbf S,\mathbf T)
                   -Q_{\mathsf R,\mathbf T}\right\|_{\rm TV}
 \ge\frac{L_m}{16\beta N}.
 }
 \tag{BI6}
\]

Here \(\|P-Q\|_{\rm TV}=\frac12\sum|P-Q|\). The total-variation conclusion is not inferred from a lower relative-entropy bound for the arbitrary decoder. It is obtained first for the true mixture posterior, using a uniform boundary likelihood-ratio bound, and then transferred to every decoder by convexity and the triangle inequality.

In particular, if the encoding has \(\log|\mathcal R_m|=o(m^2)\), then \(B_{\mathsf R}\le\log|\mathcal R_m|=o(m^2)\). At fixed degree \(k\), the average reconstruction KL grows at least proportionally to \(m^2\), and the average total variation has a strictly positive lower limit. This remains true for arbitrarily complicated decoder kernels.

A second concrete result concerns signs inside the constrained posterior. In an actual \(2^3\) cubic interior, with every separator boundary spin pinned plus and the interior magnetization fixed at \(-6\), a positive one-site source has

\[
 \boxed{\kappa_3=21/32>0,\qquad \kappa_4=77/128>0.}
 \tag{BI7}
\]

Thus positive boundary pins do not restore GHS or negative-fourth-cumulant signs after an exact block-moment constraint. Section 8 gives the complete finite critical-model calculation and a dyadic-block version.

These conclusions concern microscopic posterior information and constrained-fiber signs. They do not establish a macroscopic fourth-cumulant floor or noncollapse of the continuum field.

## 2. A uniformly positive adjacent-spin response under partial spin pins

We first prove a finite-model lemma, then use it in the prescribed infinite state.

Consider nearest-neighbor ferromagnetic Ising on a subgraph of the cubic lattice, all present couplings equal to \(\beta>0\), with site fields satisfying \(|h_x|\le H\). Any additional fixed spin pins are allowed. Let \(x,y\) be an adjacent pair of unpinned spins.

Conditional on every other unpinned spin, the pair law is

\[
 P(\sigma_x=\varepsilon,\sigma_y=\delta\mid\mathrm{rest})
 =Z^{-1}e^{\beta\varepsilon\delta+u\varepsilon+v\delta},
 \quad
 |u|,|v|\le5\beta+H.
 \tag{BI8}
\]

Its covariance is exactly

\[
 \operatorname{Cov}(\sigma_x,\sigma_y\mid\mathrm{rest})
 =\frac{8\sinh(2\beta)}{Z^2}.
 \tag{BI9}
\]

Indeed the determinant of its unnormalized \(2\times2\) probability table is
\(e^{2\beta}-e^{-2\beta}=2\sinh(2\beta)\), and sign covariance is four times the normalized determinant. Since
\[
 Z\le4e^{\beta+|u|+|v|}
   \le4e^{11\beta+2H},
\]
we obtain

\[
 \operatorname{Cov}(\sigma_x,\sigma_y\mid\mathrm{rest})
 \ge c_{\beta,H}:=
      \tfrac12e^{-22\beta-4H}\sinh(2\beta).
 \tag{BI10}
\]

The same bound holds if only an arbitrary subset of the other spins has been pinned:

\[
 \boxed{\operatorname{Cov}(\sigma_x,\sigma_y
                  \mid\text{any disjoint spin pins})
        \ge c_{\beta,H}.}
 \tag{BI11}
\]

To justify this passage, apply total covariance. Its first term is the expectation of (BI9). The two conditional means
\(E(\sigma_x\mid\mathrm{rest})\) and \(E(\sigma_y\mid\mathrm{rest})\) are increasing functions of the remaining spins. This follows either by differentiating the finite pair means in \(u,v\), or by ferromagnetic field monotonicity for that pair. The remaining-spin marginal is FKG, including after arbitrary signed spin pins. Therefore the covariance of those two conditional means is nonnegative. This proves (BI11).

The argument uses ordinary scalar FKG and the finite conditional pair, not a signed-source Loewner comparison. In the infinite critical free state, first prove it in finite free boxes with the finitely many stated pins and then pass the finite joint moments to the limit. Every finite pin event has positive probability by finite energy. Equivalently, the same two-spin DLR kernel and conditional FKG give the infinite-state formula directly.

The bound also applies to an actual summable linear spin tilt of the critical law, provided its site fields satisfy \(|h_x|\le H\). The ordinary ferromagnetic specification is unchanged apart from those fields. It does not apply to arbitrary nonlinear retained-record reweightings, which can destroy the FKG property or fix the whole boundary.

## 3. The actual boundary mutual information is at least an area

For two sign-valued variables \(U,V\), the difference between their joint law and the product of their marginals has the four entries
\[
 \tfrac14\operatorname{Cov}(U,V)\,(1,-1,-1,1).
\]
Consequently
\[
 \|P_{U,V}-P_U\otimes P_V\|_{\rm TV}
 =\tfrac12|\operatorname{Cov}(U,V)|.
\]
The elementary finite-space Pinsker inequality gives

\[
 I(U;V)\ge\tfrac12\operatorname{Cov}(U,V)^2.
 \tag{BI12}
\]

For completeness, the needed Pinsker form follows by mapping to the set where \(P>Q\), applying the log-sum inequality, and noting that binary relative entropy as a function of its first probability has second derivative \(1/[p(1-p)]\ge4\). Thus \(D(P\Vert Q)\ge2\|P-Q\|_{\rm TV}^2\).

Now let \(I\) be any finite lattice interior and let \(S\) be its external nearest-neighbor boundary. For each \(s\in S\), choose one neighbor \(j(s)\in I\). Enumerate \(S=\{s_1,\ldots,s_N\}\). The chain rule and projection to one interior spin give

\[
 \begin{aligned}
 I(\sigma_S;\sigma_I)
 &=\sum_{r=1}^N
   I(\sigma_{s_r};\sigma_I
                \mid\sigma_{s_1},\ldots,\sigma_{s_{r-1}})\\
 &\ge\sum_{r=1}^N
   I(\sigma_{s_r};\sigma_{j(s_r)}
                \mid\sigma_{s_1},\ldots,\sigma_{s_{r-1}}).
 \end{aligned}
 \tag{BI13}
\]

Under each preceding-pin history the chosen adjacent pair is unpinned. Apply (BI11) and (BI12) to every history:

\[
 \boxed{
 I(\sigma_S;\sigma_I)\ge\kappa_{\beta,H}|S|,
 \qquad
 \kappa_{\beta,H}=\tfrac12c_{\beta,H}^2
 =\tfrac18e^{-44\beta-8H}\sinh^2(2\beta).}
 \tag{BI14}
\]

The chosen edges need not form a matching. No independence between their signals is asserted or required; the conditional information chain pays them one at a time.

For a deterministic interior record \(\mathbf T=\mathsf T(\sigma_I)\),

\[
 I(\sigma_S;\sigma_I)
 =I(\sigma_S;\mathbf T)+I(\sigma_S;\sigma_I\mid\mathbf T).
 \tag{BI15}
\]

Since \(I(\sigma_S;\mathbf T)\le H(\mathbf T)\), (BI14) yields

\[
 \boxed{
 I(\sigma_S;\sigma_I\mid\mathbf T)
 \ge\kappa_{\beta,H}|S|-H(\mathbf T).}
 \tag{BI16}
\]

This step is important: FKG is not being asserted after the moment constraint. The covariance estimate is used before imposing that constraint, and its entire information cost is then subtracted by entropy.

### Entropy cost of the retained moments

For the cubic \(I\) in (BI1), the interior moments are
\[
 T_\alpha=\sum_{x\in I}x^\alpha\sigma_x,\qquad |\alpha|\le k.
\]
These are integer-valued, with
\(|T_\alpha|\le m^{3+|\alpha|}\). Hence

\[
 H(\mathbf T)
 \le d_k\log3+c_k\log m,\qquad
 d_k=\binom{k+3}{3},\qquad
 c_k=\sum_{|\alpha|\le k}(3+|\alpha|).
 \tag{BI17}
\]

For \(k=0\), the sharper bound is

\[
 H(T)\le\log\big((m-1)^3+1\big).
 \tag{BI18}
\]

This proves (BI3). The use of the interior coordinates is consistent with session-2 SF7: together with the separator spins they are exactly equivalent to the full-cell moment record. It also keeps the feasible interior set independent of the boundary assignment.

The argument is about information, not the mere number of real coordinates. A single arbitrary real-valued observable with unrestricted precision could encode many spins. Bounds (BI17)–(BI18) use the actual polynomial-moment alphabets. An arbitrary alternative record must pay its own entropy or information cost explicitly.

## 4. What any boundary encoding loses in relative entropy

Let \(\mathsf R\) be any possibly randomized code generated from \((\mathbf S,\mathbf T)\), with no further dependence on \(\mathbf X\) conditional on that record. Write

\[
 \pi_{\mathbf S,\mathbf T}
   =\mu(\mathbf X\in\cdot\mid\mathbf S,\mathbf T),
 \qquad
 \bar\pi_{\mathsf R,\mathbf T}
   =\mu(\mathbf X\in\cdot\mid\mathsf R,\mathbf T).
 \tag{BI19}
\]

The second law is the genuine mixture of the first laws under the original conditional distribution of \(\mathbf S\), including any encoder randomization.

The conditional information chain gives

\[
 \begin{aligned}
 I(\mathbf X;\mathbf S\mid\mathbf T)
 &=I(\mathbf X;\mathsf R\mid\mathbf T)
    +I(\mathbf X;\mathbf S\mid\mathsf R,\mathbf T),\\
 I(\mathbf X;\mathsf R\mid\mathbf T)
 &\le I(\mathbf S;\mathsf R\mid\mathbf T)=B_{\mathsf R}.
 \end{aligned}
 \tag{BI20}
\]

The Markov condition is what removes
\(I(\mathbf X;\mathsf R\mid\mathbf S,\mathbf T)\). Therefore

\[
 I(\mathbf X;\mathbf S\mid\mathsf R,\mathbf T)
 \ge\bigl[\kappa_{\beta,H}|S|-H(\mathbf T)-B_{\mathsf R}\bigr]_+.
 \tag{BI21}
\]

For every decoder \(Q_{\mathsf R,\mathbf T}\), expanding the logarithm and conditioning on \((\mathsf R,\mathbf T)\) gives the exact identity

\[
 \boxed{
 \begin{aligned}
 E D(\pi_{\mathbf S,\mathbf T}\Vert Q_{\mathsf R,\mathbf T})
 ={}&I(\mathbf X;\mathbf S\mid\mathsf R,\mathbf T)\\
   &+E D(\bar\pi_{\mathsf R,\mathbf T}
                         \Vert Q_{\mathsf R,\mathbf T}).
 \end{aligned}}
 \tag{BI22}
\]

The identity includes \(+\infty\) when the decoder removes a set of positive posterior probability. Thus (BI21) proves (BI5), with \(\kappa_\beta\) replaced by \(\kappa_{\beta,H}\) under a bounded actual linear tilt.

For a finite code alphabet,
\[
 B_{\mathsf R}\le H(\mathsf R\mid\mathbf T)
 \le\log|\mathcal R_m|.
 \tag{BI23}
\]
An exact decoder must therefore retain at least
\(\kappa_{\beta,H}|S|-H(\mathbf T)\) nats of boundary information. A decoder with average KL \(o(|S|)\) must retain the same area-order information up to an \(o(|S|)\) loss.

## 5. A total-variation obstruction for every decoder

A large KL lower bound alone would not imply the needed total-variation lower bound. Here the actual boundary Hamiltonian supplies the additional estimate.

By the original DLR rule, for a feasible interior moment label \(t\),

\[
 \pi^{s,t}(\xi)
 =\frac{
 1_{\{\mathsf T(\xi)=t\}}
 \exp\{\beta\!\!\sum_{e\subset I}\xi_e
       +\beta\!\!\sum_{\substack{x\in I,y\in S\\x\sim y}}
                          \xi_xs_y
       +\sum_{x\in I}h_x\xi_x\}}
 {Z_I(s,t;h)}.
 \tag{BI24}
\]

The notation \(\xi_e\) means the product of the two endpoint spins. The actual external source fields are the same for each \(s\). Changing \(s\) to \(s'\) changes the boundary energy by at most
\(2\beta E_\partial\), where \(E_\partial=|\partial_e I|\). The change of log normalizer is bounded by the same number. Therefore every pair of feasible boundary posteriors on the common moment fiber satisfies

\[
 \boxed{
 \left|\log\frac{\pi^{s,t}(\xi)}
                       {\pi^{s',t}(\xi)}\right|
 \le L_\partial:=4\beta E_\partial.}
 \tag{BI25}
\]

This statement uses only the boundary energy. It holds even though the constrained interior law need not be FKG or Lee–Yang.

Since \(\bar\pi_{r,t}\) is a mixture of the \(\pi^{s',t}\)'s, the same pointwise bound holds between \(\pi^{s,t}\) and \(\bar\pi_{r,t}\), for almost every compatible \((s,r,t)\). The symmetrized entropy identity then gives

\[
 \begin{aligned}
 D(\pi^{s,t}\Vert\bar\pi_{r,t})
 &\le D(\pi^{s,t}\Vert\bar\pi_{r,t})
        +D(\bar\pi_{r,t}\Vert\pi^{s,t})\\
 &=\sum_\xi(\pi^{s,t}-\bar\pi_{r,t})(\xi)
                       \log\frac{\pi^{s,t}(\xi)}
                                      {\bar\pi_{r,t}(\xi)}\\
 &\le2L_\partial
                   \|\pi^{s,t}-\bar\pi_{r,t}\|_{\rm TV}.
 \end{aligned}
 \tag{BI26}
\]

Averaging proves

\[
 E\|\pi_{\mathbf S,\mathbf T}
                      -\bar\pi_{\mathsf R,\mathbf T}\|_{\rm TV}
 \ge\frac{I(\mathbf X;\mathbf S\mid\mathsf R,\mathbf T)}
              {2L_\partial}.
 \tag{BI27}
\]

Now consider an arbitrary decoder \(Q_{r,t}\), which need not obey any likelihood-ratio bound. At each \((r,t)\), convexity of total variation implies

\[
 \|\bar\pi_{r,t}-Q_{r,t}\|_{\rm TV}
 \le E[\|\pi_{\mathbf S,t}-Q_{r,t}\|_{\rm TV}\mid r,t].
\]

The triangle inequality, followed by averaging, therefore yields

\[
 E\|\pi_{\mathbf S,\mathbf T}
                      -\bar\pi_{\mathsf R,\mathbf T}\|_{\rm TV}
 \le2E\|\pi_{\mathbf S,\mathbf T}
                      -Q_{\mathsf R,\mathbf T}\|_{\rm TV}.
 \tag{BI28}
\]

Combining (BI21), (BI27), and (BI28) proves the general-boundary version

\[
 \boxed{
 E\|\pi_{\mathbf S,\mathbf T}-Q_{\mathsf R,\mathbf T}\|_{\rm TV}
 \ge
 \frac{[\kappa_{\beta,H}|S|-H(\mathbf T)-B_{\mathsf R}]_+}
      {16\beta E_\partial}.}
 \tag{BI29}
\]

For the cube in (BI1), \(E_\partial=|S|=N\), proving (BI6). In particular a subarea encoding has

\[
 \liminf_{m\to\infty}
 E\|\pi_{\mathbf S,\mathbf T}-Q_{\mathsf R,\mathbf T}\|_{\rm TV}
 \ge\frac{\kappa_{\beta,H}}{16\beta}>0.
 \tag{BI30}
\]

This is a statement about the complete actual conditional spin law. It is not a lower bound on errors of every particular smeared field observable.

## 6. Several blocks and observation channels with limited information

The proof also applies jointly to a finite collection \(\mathcal B\) of open separator interiors. Let \(I=\bigcup_{B\in\mathcal B}I_B\), let \(S\) be its external nearest-neighbor separator boundary, and retain a fixed-degree moment vector in every interior.

Each block has \(6(m-1)^2\) boundary bonds. A separator face site is adjacent to at most two selected interiors. Hence

\[
 E_\partial=6|\mathcal B|(m-1)^2,\qquad
 |S|\ge3|\mathcal B|(m-1)^2,\qquad
 H(\mathbf T)\le|\mathcal B|(C_k+c_k\log m).
 \tag{BI31}
\]

Equations (BI21), (BI22), and (BI29) therefore require area-order information per block for accurate joint posterior reconstruction. The actual unconditioned block and boundary variables are not assumed independent. Their conditional posterior product factorization from the session-2 separator construction is fully compatible with this lower bound.

The encoding formulation covers noisy observations as well as deterministic finite alphabets. For example, suppose one observes the boundary spins themselves through

\[
 Y_s=\sqrt{\lambda_s}\,\sigma_s+Z_s,\qquad s\in S,
 \tag{BI32}
\]

with independent standard normal noises. These are observations of separator spins, not the earlier two-replica overlap experiment. Conditional maximum entropy and the diagonal variance bound give

\[
 I(\mathbf S;Y\mid\mathbf T)
 \le\frac12\sum_{s\in S}\log(1+\lambda_s).
 \tag{BI33}
\]

To derive this, bound each conditional output variance by \(1+\lambda_s\), use subadditivity of conditional differential entropy and the Gaussian maximum-entropy formula, and subtract the independent noise entropy. This does not assume independent separator spins.

Thus a boundary Gaussian channel with total right side \(o(|S|)\) cannot reconstruct the complete constrained interior posterior with vanishing average total variation. More generally any proposed record is governed by its actual conditional information cost \(B_{\mathsf R}\), not just its number of coordinates.

## 7. The information floor coexists with disappearing separator observables

The exact local posterior (BI24) is the session-2 separator posterior SF8–SF10. The new information estimate concerns this same original law. It can coexist with the already proved vanishing of the separator's contribution to a smooth continuum observable.

The fully read session-2 [separator-observables.md](https://github.com/TheorySwampland/ising-model-cache/blob/9935bd98d1aa26489af94be5e428729115ac0a9b/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/separator-observables.md), SO3–SO4, supplies the original-state estimate

\[
 \left\|b_a\sum_{x\in\Sigma_m}f(ax)\sigma_x\right\|_{L^p(\mu)}
 \le C_{p,f}\frac{b_a a^{-5/2}}m,
 \qquad am\le1.
 \tag{BI34}
\]

Its proof uses the original infrared covariance bound, sparse-plane counting and the original positive-source moment inequalities. The displayed dependence on \(b_a\) permits both normalizations below.

* At the actual pressure normalization \(b_a=P^{-1}(a^3)\le Ca^{9/4}\), take \(\ell=am\asymp a^{1/3}\). Then \(m\asymp a^{-2/3}\), the separator field in (BI34) is \(O(a^{5/12})\), but the new one-block conditional information lower bound is of order \(m^2\asymp a^{-4/3}\), up to a logarithmic moment-label cost.
* For the original proposed pure-power field \(b_a=c a^{3-\Delta}\), with fixed \(1/2<\Delta<1\), take \(\ell\asymp a^{1/2}\). Then \(m\asymp a^{-1/2}\), and (BI34) is \(O(a^{1-\Delta})\), while the one-block information lower bound has order \(a^{-1}\).

The second application assumes no bounded variance for the pure-power source. It is only the separator-observable estimate together with the zero-source microscopic information theorem. Dyadic integer choices within a fixed factor of these \(m\)'s preserve the conclusions on all sufficiently small real meshes.

The source-transfer conclusions of local [normalization-05.md](normalization-05.md), §9.1, continue to hold for the same separator record. They do not replace the actual retained law by an independent block law. Equations (BI3)–(BI6) quantify one reason why such a replacement cannot be inferred from source approximation: a fixed-degree block record and a subarea amount of boundary information cannot reconstruct the full original interior fibers accurately.

### Actual source tilts and the limit of uniformity

For a fixed smooth source strength, the microscopic fields of either normalization satisfy
\(\|h\|_\infty\le H\) for some fixed \(H\), and tend to zero as \(a\downarrow0\). Therefore the same information and reconstruction bounds hold under these actual full-spin source tilts, with \(\kappa_{\beta,H}\). One can choose any fixed \(H>0\) for all sufficiently small meshes in a bounded source-strength window.

The result is not uniform under arbitrary nonlinear terminal-record weights. For instance a weight fixing every spin in \(S\) removes its entropy and its information cost. The stronger arbitrary-record reweighting statement in separator-flow concerns a small source reconstruction error while retaining that record; it is a different assertion.

Likewise, the theorem does not prohibit a finite-information description of selected continuum observables or a continuum RG which deliberately discards microscopic posterior information. It quantifies the cost of reconstructing the complete constrained spin posterior. It is not an impossibility theorem for the conformal scaling limit.

## 8. Positive boundary pins do not restore signs on a moment fiber

Here is an exact example in the actual cubic nearest-neighbor geometry, at the same \(\beta_c\), with no change of the original model.

Take \(m=3\), so the interior is the \(2\times2\times2\) cube \(I=\{1,2\}^3\). Pin every external nearest-neighbor boundary spin in \(S\) to plus, and retain the feasible interior magnetization

\[
 T=\sum_{x\in I}\sigma_x=-6.
 \tag{BI35}
\]

Exactly one of the eight interior spins is plus. Every interior vertex has three neighbors inside \(I\) and three plus-pinned neighbors in \(S\). For any location of the unique plus spin, the internal edge sum is \(12-2\cdot3=6\), and the boundary edge sum is \(-24+2\cdot3=-18\). Thus the total relevant interaction energy is \(-12\beta_c\), independently of that location.

The true constrained posterior is consequently uniform over the eight one-plus configurations. For any fixed interior vertex \(v\), the nonnegative one-site source \(Z=\sigma_v\) has

\[
 P(Z=+1\mid S=+,T=-6)=1/8,\qquad
 EZ=-3/4,\qquad \operatorname{Var}(Z)=7/16.
 \tag{BI36}
\]

For a sign variable with mean \(m_Z\),

\[
 \kappa_3(Z)=-2m_Z(1-m_Z^2),\qquad
 \kappa_4(Z)=-2(1-m_Z^2)(1-3m_Z^2).
 \tag{BI37}
\]

Substituting \(m_Z=-3/4\) proves (BI7):
\[
 \kappa_3(Z\mid S=+,T=-6)=21/32,\qquad
 \kappa_4(Z\mid S=+,T=-6)=77/128.
\]

The event is a genuine finite-cylinder event of positive probability under the original infinite critical state. The calculation is independent of the numerical value of \(\beta_c\).

### A dyadic version

For \(m=4\), use the \(3^3\) interior with all boundary spins plus and
\(T=-25\), again exactly one plus spin. If the plus spin has \(d\) neighbors inside the interior, its weight relative to a corner is \(e^{-4\beta_c(d-3)}\). The possible counts are eight corners with \(d=3\), twelve edge centers with \(d=4\), six face centers with \(d=5\), and one center with \(d=6\).

For a chosen corner the plus probability is therefore

\[
 p=
 \left(8+12e^{-4\beta_c}+6e^{-8\beta_c}
                 +e^{-12\beta_c}\right)^{-1}\le1/8.
 \tag{BI38}
\]

It is strictly positive. Hence
\[
 \kappa_3(\sigma_{\mathrm{corner}})
 =8p(1-p)(1-2p)>0,
\]
\[
 \kappa_4(\sigma_{\mathrm{corner}})
 =16p(1-p)\{1-6p(1-p)\}>0.
 \tag{BI39}
\]
This gives the same sign obstruction within an exactly dyadic block hierarchy.

### Consequence for a proposed conditional-nonlinearity route

The example rejects a uniform assignment of GHS third-cumulant signs, or negative fourth-cumulant signs, to the exact constrained local factors, even when their separator boundary is all plus. Such an assignment would be an invalid way to manufacture a positive blockwise nonlinear-response budget.

There is no contradiction with the global retained positive-source structure proved in session-2 SO24: the unconditioned vector of separator spins and block magnetizations is a positive linear image of the original spins. There is also no contradiction with the original single-plus-pin identity in conditional-nonlinearity.md, which does not impose an interior magnetization constraint. The additional exact constraint is the distinction.

A coarse source depending only on the retained moment labels is constant on each such fiber. Its surviving nonlinear response belongs to the actual retained marginal, not to a cumulant of that constant fiber observable.

## 9. An exact conditional-cumulant ledger, without assumed signs

For clarity about this last point, let any centered original source \(X\) be decomposed with respect to the actual record \(\mathcal Q\):

\[
 Y=E[X\mid\mathcal Q],\quad R=X-Y,\quad
 V=E[R^2\mid\mathcal Q],\quad
 T_3=E[R^3\mid\mathcal Q],\quad
 K_4^{\mathrm{fib}}=E[R^4\mid\mathcal Q]-3V^2.
 \tag{BI40}
\]

No distributional structure is assumed for \(Y\). Conditional centering and expansion of the fourth moment give the exact identity

\[
 \boxed{
 \kappa_4(X)=\kappa_4(Y)
 +6\operatorname{Cov}(Y^2,V)
 +4E[YT_3]+E K_4^{\mathrm{fib}}
 +3\operatorname{Var}(V).}
 \tag{BI41}
\]

This is recorded as elementary conditional algebra, not as a new cumulant theorem. In the local separator model, conditional independence makes \(V,T_3\) and \(K_4^{\mathrm{fib}}\) sums of the corresponding local interior quantities for an additive source residual. It does not remove the covariance with \(Y^2\), the \(YT_3\) term, or the nonnegative variance-mixture term.

Equation (BI7) shows why the signs of the local constrained cumulants cannot simply be borrowed from the unconditioned positive-source Ising law. The previous small-residual estimates can control approximation errors in this identity; they do not, by themselves, put a positive lower bound on the surviving \(-\kappa_4(Y)\).

The new lower bound in this manuscript is the information budget (BI3) and its reconstruction consequences. It is not being substituted for the missing macroscopic nonlinear-response floor.

## 10. Source, scope and continuation record

The following session-2 manuscripts were read in full at the fixed commit
9935bd98d1aa26489af94be5e428729115ac0a9b:

* [separator-flow.md](https://github.com/TheorySwampland/ising-model-cache/blob/9935bd98d1aa26489af94be5e428729115ac0a9b/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/separator-flow.md), especially SF7–SF16: interior-moment coordinates, the exact product posterior and local retained Gibbs factors. The growing interface alphabet and the area bound for boundary interactions are existing results, not new claims here.
* [separator-observables.md](https://github.com/TheorySwampland/ising-model-cache/blob/9935bd98d1aa26489af94be5e428729115ac0a9b/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/separator-observables.md), SO3–SO8 and SO24–SO27: original-law small separator observables, scalar block approximation, global positive-linear source inheritance and the existing pin-budget transfer.
* [conditional-nonlinearity.md](https://github.com/TheorySwampland/ising-model-cache/blob/9935bd98d1aa26489af94be5e428729115ac0a9b/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-nonlinearity.md), CN3–CN19: the actual original single-pin diagnostic and its precise unconstrained source law. No new lower bound for that diagnostic is inferred from the source approximation.

Local [normalization-05.md](normalization-05.md), §9 and the complete §9.1 continuation, was read for its same-record source-transfer scope. Its full Mellin error remains a previous result. This manuscript neither repeats that transfer nor changes its normalization.

New here are the explicit uniform adjacent-spin information budget, its chain-rule area lower bound after subtracting moment entropy, the arbitrary-encoding KL and TV reconstruction bounds, their application to the actual critical separator regime, and the exact cubic constrained-fiber sign certificates. All are derived above from the original local Ising specification and elementary finite information identities. No source approximation is promoted to a statement that the zero-source retained law is close to a product or to a bounded-state-space model.

The proof has not used a special long-range critical mechanism: its local information floor also holds at any fixed positive coupling. For this reason it does not imply non-Gaussianity of a macroscopic scaling limit. The conditional nonlinear-response floor, the general-tree even-response \(A\)-bound, the critical-grid predictor budget and the original full conformal-limit proposition remain open.

Only this new manuscript was written in this continuation. Other units were read only; no status file or earlier mathematical manuscript was changed.
