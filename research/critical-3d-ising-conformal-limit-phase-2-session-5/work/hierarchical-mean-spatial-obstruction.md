# Spatial memory survives the actual hierarchical scalar mean readout

**Date:** 2026-10-28 (America/Los_Angeles).  
**Unit:** `critical-3d-ising-conformal-limit-phase-2-session-5`.  
**Continuation baseline:** `main@acebc241cb3cc1fc21336081b420549786dfc6c3`.  
**Status:** new actual-model extension of MP to the fine-boundary skeleton, the RM27 scalar hierarchy, and the current RC decoder-mean readout. The complete ENTRY was reread. No unchanged proof or numerical example is retested.

## 1. Result

The spatial obstruction in [mean-prior-spatial-obstruction.md](mean-prior-spatial-obstruction.md) persists through the actual homogeneous hierarchical constructions, provided their already controlled rounding error resolves one original spin defect. It does not rely merely on closeness to an exact mean: the published scalar and decoder algorithms also preserve the two specific fibers that produce the obstruction.

Let the initial block side be `l=L_0>=2`, let `L=L_J=b^J l`, and retain the disjoint `l`-block inner boundaries inside each terminal `L`-cube. The exact predictor is

\[
 \psi(\xi)=E_\mu[M_{B_L}/s_L\mid\xi],\qquad
 s_a=\sqrt{V(a)}.
\tag{HM1}
\]

The conditioning is on the complete **fine skeleton inside the terminal cube**, including internal fine-block boundaries. It is not conditioning only on the outer terminal boundary.

For the actual scalar hierarchy RM27, or for the mean of the current RC latent decoder, let `F(xi)` be the terminal scalar readout. Its pointwise error satisfies

\[
 |F-\psi|\le B_J,\qquad
 B_0=d_0,\qquad B_j=r a_jB_{j-1}+d_j,
 \quad r=b^3,\quad a_j=s_{L_{j-1}}/s_{L_j}.
\tag{HM2}
\]

For an additional terminal mean rounding of error `d_end`, replace `B_J` everywhere by `B_J+d_end`. Define

\[
 a_\beta=2\beta\operatorname{sech}^2(6\beta),\qquad
 g_\beta=\min\{2,a_\beta\}>0.
\tag{HM3}
\]

At the original critical `beta=beta_c`, the sufficient precision condition is

\[
                 2s_LB_J<g_\beta.
\tag{HM4}
\]

Under HM4, the actual scalar prior of `F` fails the Gibbs lattice condition and has no finite interaction-range Markov specification on the terminal block lattice. This holds for every fixed finite hierarchy satisfying HM4, and for every finite `beta>0`. The ordinary RM27 scalar hierarchy is still associated, because all its maps are increasing. Association of the general RC decoder-mean map is not inferred from its numerical error bound.

For a corridor containing two endpoint terminal blocks and `k>=1` intermediate terminal blocks, an explicit positive-probability scalar cylinder gives the full-exterior conditional covariance

\[
 \operatorname{Cov}(F_0,F_{(k+1)e_1}\mid\mathcal G_k)
 =(-1)^k\frac{\alpha_0^2(D_F)^2[p\lambda]^{k-1}}
                     {Z_k^2}\ne0,
 \qquad \lambda=e^{4\beta}-1,
\tag{HM5}
\]

where

\[
 q=L/l=b^J,\qquad
 N=q^3(12l-16),\qquad p=q^2(4l-4).
\tag{HM6}
\]

All constants and conditional laws are defined below from the actual original Ising model. In particular no fresh independent prior is substituted for the correlated current-code prior.

The existing `d_j=W^{-3}` schedule, with `W=e+R+N_0`, `L_J<=R/log R`, and `J=O(log R)`, satisfies HM4 for all sufficiently large `R`. Thus the obstruction applies to the actual scalar-only and RC-mean routes in their published growing-depth magnetic source window. It does not apply to the full RC code merely because its mean has this property.

## 2. The fine-skeleton predictor has a uniformly separated second fiber

Let `S_(l,L)` be the union of the inner boundaries of the `q^3` disjoint fine cubes inside one terminal cube. Its size is

\[
 A=|S_{l,L}|=q^3a_l,\qquad a_l=6l^2-12l+8.
\tag{HM7}
\]

Write `I_D` for the strict interior of a fine cube `D`. Original nearest-neighbor separation gives

\[
 \psi(\xi)=\frac1{s_L}\left[
       \sum_{x\in S_{l,L}}\xi_x
       +\sum_D E_{\gamma_{I_D}^{\xi}}M_{I_D}\right]
 =\frac{s_l}{s_L}\sum_D m_l(\xi_D).
\tag{HM8}
\]

Each boundary spin flip from minus to plus increases this function by at least `2/s_L`. Set

\[
 \psi^+=\psi(\mathbf+),\qquad
 \psi^*=\psi^+-2/s_L.
\tag{HM9}
\]

For each fine cube, call a boundary site inert if at least two of its local coordinates equal `1` or `l`. It then has no neighbor in that fine cube's strict interior. It also has no neighbor in any other fine cube's strict interior: crossing a fine-cube face reaches a boundary site of the next fine cube. Thus these sites have no nearest neighbor outside the retained skeleton. Let `E_(l,L)` be their union over the `q^3` fine cubes.

The exact top and next fibers are

\[
\begin{split}
 \{\psi=\psi^+\}
   &=\{\text{all fine-skeleton spins plus}\},\\
 \{\psi=\psi^*\}
   &=\{\text{one skeleton spin minus, located in }E_{l,L}\}.
\end{split}
\tag{HM10}
\]

The second set has `N` possible defect positions from HM6. A single inert defect leaves every fine-interior conditional law unchanged, so it lowers the boundary sum by exactly two. At least two skeleton defects lower that sum by at least four, and no interior expectation can exceed its all-plus-boundary value.

There is also a quantitative gap for a single non-inert defect. It has a neighboring fine-interior site. Flipping it lowers that site's original field by `2 beta`. The derivative of the total fine-interior magnetization with respect to this field is a sum of nonnegative original spin covariances containing that site's variance. Conditional single-spin fields remain bounded by `6 beta`, and hence this variance is at least `sech^2(6 beta)`. The fine-interior mean therefore decreases by at least `a_beta`. This proves

\[
 \psi(\xi)\le\psi^*-g_\beta/s_L
 \quad\text{for every }\xi
       \text{ outside the two fibers in HM10}.
\tag{HM11}
\]

For `l=2` there are no non-inert boundary sites or strict interiors, and the gap to two defects is `2/s_L`; the same conservative HM11 remains valid.

The skeleton geometry is different from retaining only the terminal outer boundary. Its inert positions number `q^3(12l-16)`. On the left or right **terminal** face, their allowed transverse labels form a set `P_(l,L)` of size `p=q^2(4l-4)`: there are `q^2` fine faces, each contributing its fine-face perimeter. All other inert positions are neutral for the two corridor endpoints. This proves both counts in HM6 without identifying a fine skeleton with a terminal shell.

## 3. Fiber stability requires constancy, not just a small error

The elementary principle used here is the following. Suppose a scalar `F` obeys `|F-psi|<=B` and is constant, with values `F^+,F^*`, on each of the two fibers in HM10. If `2s_LB<g_beta`, then

\[
\begin{split}
 \{F=F^+\}&=\{\psi=\psi^+\},\qquad
 \{F=F^*\}=\{\psi=\psi^*\},\\
 F^+-F^*&\ge 2/s_L-2B>0,\\
 F^*-F(\xi)&\ge g_\beta/s_L-2B>0
     \quad\text{outside these two fibers}.
\end{split}
\tag{HM12}
\]

Thus `F^+` and `F^*` are the actual top two values of its finite alphabet, and their preimages are exact. Each inequality follows by putting the two approximation errors on opposite sides of HM9 or HM11.

The constancy assumption matters. MP explained that arbitrarily small injective real relabelings can retain the full boundary. The next two sections establish the required constancy from the actual RM and RC rules rather than from the error estimate alone.

## 4. The actual scalar recursion preserves both fibers

RM27 specifies one fixed scalar rounding map at each level and homogeneous child sums:

\[
 C_{0,D}=Q_{d_0}(m_l(\xi_D)),\qquad
 C_{j,z}=Q_{d_j}\left(a_j\sum_{i\text{ child of }z}C_{j-1,i}\right).
\tag{HM13}
\]

The same map and parameters are used for all blocks at a given level. On a fine all-plus boundary, `C_0` has one value `c_0^+`. A single fine inert defect has one value `c_0^*`, independent of its site. At the next level an all-plus input consists of `r` copies of `c_0^+`; a single-defect input consists of one `c_0^*` and `r-1` copies of `c_0^+`. Their sum does not depend on the exceptional child's location. Induction gives the explicit two-value recursion

\[
 c_j^+=Q_{d_j}(r a_jc_{j-1}^+),\qquad
 c_j^*=Q_{d_j}(a_j[c_{j-1}^*+(r-1)c_{j-1}^+]).
\tag{HM14}
\]

Therefore the terminal map in HM13 is constant on both fibers in HM10. Every intermediate rounding is present in this induction. The error recurrence HM2 is exactly RM28; expanding it gives

\[
 B_J=\frac1{s_L}\sum_{j=0}^J
             d_jr^{J-j}s_{L_j}.
\tag{HM15}
\]

Under HM4, HM12 applies to this actual rounded hierarchy. If the grid map is odd and nondecreasing, as in RM27, the map from the original skeleton spins to every current scalar is increasing. Original association then proves association of the full scalar prior, despite its conditional obstruction below.

## 5. The current RC decoder means preserve the same fibers

This section concerns the mean **readout of the full current code**, including exceptional codes. It makes no claim that the full code can be recovered from that mean.

### 5.1. The published good encoder is a function of its input law

At each level, fix all the RC parameters: `K_j,t_j,epsilon_j,d_j`, the truncation and atom-count constants, and the fixed node grid. RC specifies deterministic tie choices so that its good encoder is an encoding map **from the input probability law**, fixed before the source is chosen. The construction has the following law dependence:

* The centered winsorization in RC7 uses the input mean and truncated mean, so equal input laws give equal centered truncated laws.
* The Gauss rule in RC10 is the spectral measure of the compressed multiplication operator at the constant vector. It is determined by that law; its representation is independent of a choice of polynomial basis. If the law has at most the prescribed number of support points, the rule keeps it. Sorting equal-law nodes numerically gives the same weighted measure.
* In RC15, rounding each atomic weight down and placing the removed mass at its barycenter is determined by the weighted measure. An arbitrary zero-weight node when the removed mass vanishes has no effect on the decoded law.
* The fixed scalar node grid in RC16 and its deterministic tie rule depend on node values, not on raw-boundary labels or the location of an exceptional child.

These are the existing RC choices at the level of the decoded law; no extra location-dependent relabeling is introduced. Let `A_j(p)` denote this good decoded law. The good/bad decision also depends only on the input law through its exponential-square moment. Consequently the decoded-law operation is

\[
 \mathcal R_j(p)=
 \begin{cases}
   A_j(p),&E_p e^{cX^2}\le K_j,\\
   p,&E_p e^{cX^2}>K_j.
 \end{cases}
\tag{HM16}
\]

The second line is an identity on laws, even though the corresponding bad **code** retains the entire ordered child tuple. At level zero a bad raw record is retained exactly; its decoded law is likewise the original conditional law.

### 5.2. Equal one-defect laws propagate through the actual hierarchy

Let `p_0^+` be the original normalized fine-block law given its all-plus boundary. For a single inert boundary defect, the original interior law is identical, and only the fixed boundary sum changes. Thus every such defect has exactly the same conditional law

\[
 p_0^*=T_{-2/s_l\,\#}p_0^+.
\tag{HM17}
\]

Applying HM16 gives two current level-zero decoder laws, independent of the defect's location. Write them as `hat p_0^+,hat p_0^*`.

If the level-`j-1` decoder laws on the two fibers are `hat p_(j-1)^+,hat p_(j-1)^*`, the parent input laws are, exactly,

\[
\begin{split}
 p_j^{-,+}
   &=D_{a_j\,\#}\bigl((\widehat p_{j-1}^+)^{*r}\bigr),\\
 p_j^{-,*}
   &=D_{a_j\,\#}\bigl(
          \widehat p_{j-1}^**(\widehat p_{j-1}^+)^{*(r-1)}\bigr),\\
 \widehat p_j^+&=\mathcal R_j(p_j^{-,+}),\qquad
 \widehat p_j^*=\mathcal R_j(p_j^{-,*}).
\end{split}
\tag{HM18}
\]

Here `D_a(x)=ax`, and the stars between measures denote convolution. Convolution is commutative, so the exceptional child's position does not enter. If a parent is bad, its exact convolution remains the same law for every such position, even when the stored ordered tuples are different. If it is good, HM16 returns the same decoded law from the same input law. This proves the induction through every genuine code-to-code recoding.

The induction does not require the decoder to commute with translation of its input law. In general `hat p_j^*` need not be a translate of `hat p_j^+`; only constancy within each of the two raw fibers is used. It also does not assume independence of the actual correlated child-code prior. The convolution in HM18 is the decoder operation defined by RC23, used here to compute a deterministic readout.

Taking the first moment of HM18 proves that

\[
 F^{\rm RC}(\xi)=E_{p_{J,C_J(\xi)}}X
\tag{HM19}
\]

is constant on the two fibers in HM10. RM10 gives its pointwise error HM2, including all node roundings and exact exceptional branches. Hence HM12 applies to the current RC mean under HM4. A further fixed scalar rounding of HM19 preserves constancy and only adds its uniform error to `B_J`.

Both the scalar map and the RC mean map are invariant under geometric cube reflections that preserve the nested partition: reflections permute children, the original fine conditional magnetization law is cube invariant, and decoded convolution and law-only recoding ignore child ordering. This supplies equal reflected endpoint response lists below. No spin-flip or stochastic monotonicity property of the RC recoding is needed. In particular, numerical mean closeness is not used to assert association of the RC mean prior.

## 6. Applying the original-model corridor argument to the actual readout

Fix the level parameters and one of the terminal readouts `F` above. The local maps can be applied to every terminal block of the infinite original lattice with those same parameters. Their pushforward defines a stationary scalar prior `mu_F`. Its restriction to a finite union of terminal blocks is exactly the scalar readout of the published finite-window construction. No new encoder parameters or original kernels are selected when defining this extension.

Consider a corridor of terminal block indices
`0,e_1,...,(k+1)e_1`. Let `S_k` be its nearest-neighbor outer block shell, of size `4k+10`, and set

\[
 \mathcal E_k^F
 =\{F_z=F^+\text{ for }z\in S_k\}
   \cap\{F_{ie_1}=F^*\text{ for }1\le i\le k\},
 \qquad
 \mathcal G_k=\sigma(F_z:z\ne0,(k+1)e_1).
\tag{HM20}
\]

HM12 turns the first condition into all fine-skeleton spins in each shell block being plus. In particular every spin touching the outside of the physical corridor is plus. This separates the entire corridor from more distant original spins. The shell fine interiors remain unpinned and do not need to be specified.

The intermediate condition forces exactly one inert skeleton defect in each intermediate terminal cube. Every fine interior in such a cube has its unchanged all-plus fine-boundary kernel. Integrating all those interiors contributes a constant independent of every defect position. A defect has six original neighbors, all in the skeleton; its isolated Boltzmann cost is `exp(-12 beta)`. Two defects in successive terminal cubes share an original bond exactly when the first is on the right terminal face and the second on the left terminal face with the same allowed transverse label.

There are `N` allowed defect sites and `p` allowed labels on each terminal face, as in HM6. Thus the exact hidden-position transfer matrix is

\[
 \mathsf T=\mathbf1\mathbf1^{\mathsf T}+\lambda\mathsf E,
 \qquad
 \mathsf E_{st}=\mathbf1_{\{s=R_a,t=L_a\text{ for some }a\}},
 \qquad\mathsf E^2=0.
\tag{HM21}
\]

Its derivation counts all original bonds; it does not use a nearest-neighbor ansatz for the scalar prior.

### Endpoint factors and the readout response

For an endpoint physical `L`-cube let

\[
 W_L(\sigma)=e^{-12\beta|D(\sigma)|}
                   e^{4\beta e_{B_L}(D(\sigma))},
 \quad D(\sigma)=\{x:\sigma_x=-1\}.
\]

This is its actual all-plus-boundary weight relative to the all-plus configuration. For the endpoint site `u_a` facing a possible terminal-face defect label, put

\[
 \alpha_0=\sum_\sigma W_L(\sigma),\qquad
 \alpha_a=\sum_\sigma W_L(\sigma)
                    e^{4\beta\mathbf1_{\{\sigma_{u_a}=-1\}}}.
\tag{HM22}
\]

As in MP16, the omitted constant `exp(-2 beta)` from changing one exterior neighbor belongs to the common defect weight. The normalized second law is the original endpoint Ising law with that one exterior neighbor minus. Thus
`alpha_0<=alpha_a<=e^{4 beta}alpha_0`.

Let `u_0^F,u_a^F` be the expectations of `F` under these two endpoint laws, and let `delta_a^F=u_0^F-u_a^F`. The exact predictor satisfies the same strict original response estimate as MP18. Indeed `psi-sigma_(u_a)/s_L` is increasing, because `u_a` is in the retained fine skeleton and its explicit boundary contribution in HM8 is `sigma_(u_a)/s_L`. Original FKG and the conditional variance lower bound give

\[
 u_0^\psi-u_a^\psi\ge a_\beta/s_L.
\]

The pointwise approximation then yields, for both the scalar and RC readouts,

\[
 \delta_a^F\ge a_\beta/s_L-2B_J
       =:d_{\rm eff}/s_L>0,\qquad
 d_{\rm eff}=a_\beta-2s_LB_J.
\tag{HM23}
\]

Only the exact predictor needs to be increasing for this argument. This is why no unproved monotonicity of the RC recoding is used. Under the more convenient margin `s_LB_J<=g_beta/4`, one has `d_eff>=a_beta/2`.

Define

\[
 D_F=\sum_{a\in P_{l,L}}\alpha_a\delta_a^F>0,
 \quad
 \ell_s=\begin{cases}\alpha_a,&s=L_a,\\\alpha_0,&\text{otherwise},\end{cases}
 \quad
 r_s=\begin{cases}\alpha_a,&s=R_a,\\\alpha_0,&\text{otherwise},\end{cases}
 \quad Z_k=\ell^{\mathsf T}\mathsf T^{k-1}r.
\tag{HM24}
\]

Given all defect positions, the endpoint original spin laws are independent. Their mean readout expectations are `u_0^F` minus the decrement `delta_a^F` only if the first defect occupies `L_a`, respectively the last occupies `R_a`. Their covariance therefore comes entirely from those two hidden decrements.

The algebra of MP24--MP26 now applies with the actual counts `N,p` from HM6. In detail,

\[
 \mathsf T\mathbf1=N\mathbf1+\lambda e_R,
 \qquad \mathsf T e_R=p\mathbf1,
 \qquad
 \mathsf M=\begin{pmatrix}N&p\\\lambda&0\end{pmatrix},
 \qquad\det\mathsf M=-p\lambda.
\tag{HM25}
\]

If `S=sum ell=sum r` and endpoint decrement vectors have total `D_F`, their two-variable generating coefficient matrix is the product of
`[[S,p alpha_0],[-D_F,0]]`, `mathsf M^(k-2)`, and
`[[S,-D_F],[lambda alpha_0,0]]` for `k>=2`.
Its determinant is `(-1)^k alpha_0^2 D_F^2(p lambda)^(k-1)`.
For `k=1`, the two decrements have disjoint supports, giving
`-alpha_0^2 D_F^2/Z_1^2` directly. This proves HM5.

The maximum-pinned shell isolates the original corridor before any exterior means are specified. Additional conditioning on all more distant scalar readouts therefore leaves the inside law unchanged. HM5 holds for the **full** conditional law given `mathcal G_k`, almost surely on HM20. It is not just a covariance after averaging an omitted exterior.

## 7. Spatial and quantitative consequences

### Failure of the lattice condition and of every finite interaction range

At `k=1`, HM5 is strictly negative on HM20. If the finite-dimensional scalar prior had the Gibbs lattice condition, fixing the shell and intermediate scalar coordinates would preserve that condition and force the two endpoint scalar coordinates to have nonnegative covariance. Thus the actual readout prior fails that lattice condition.

If its complete interaction had range at most `r`, two scalar sites farther apart than `r` would have independent conditional laws given every other scalar coordinate: no interaction term could contain both. Choose `k+1>r`; HM5 contradicts this factorization. The conclusion allows arbitrary multibody interaction terms within the proposed range. It is therefore a failure of any exact finite-range scalar specification, not only of a pairwise representation.

Within a finite published window, the same conclusion holds at every endpoint separation for which the displayed corridor and shell fit in that window. The infinite pushforward extension permits arbitrarily long corridors for each fixed set of encoder parameters.

### Explicit positive information and covariance bounds

With `epsilon_beta=(1+e^(12 beta))^(-1)`, prescribing one particular allowed defect in each intermediate fine skeleton and all-plus fine skeletons in the shell gives

\[
 \mu_F(\mathcal E_k^F)
 \ge\varepsilon_\beta^{A(5k+10)}>0,
 \qquad A=q^3(6l^2-12l+8).
\tag{HM26}
\]

This pays for the **whole fine skeleton**, not merely its terminal outer area. Let `c_k^F` be the positive magnitude in HM5. Since `|F|<=K_L+B_J`, `K_L=L^3/s_L`, the same bounded-observable and Pinsker calculation as MP30 yields

\[
 I_{\mu_F}(F_0;F_{(k+1)e_1}\mid\mathcal G_k)
 \ge\varepsilon_\beta^{A(5k+10)}
      \frac{(c_k^F)^2}{2(K_L+B_J)^4}>0.
\tag{HM27}
\]

The explicit strict-response estimate in HM23 gives

\[
 c_k^F\ge
 \frac{p^2d_{\rm eff}^2}{N^2e^{16\beta}s_L^2}
   \left[\frac{p\lambda}{(N+\lambda)^2}\right]^{k-1}.
\tag{HM28}
\]

Indeed `D_F>=p alpha_0 d_eff/s_L`, every row sum of `mathsf T` is at most `N+lambda`, and
`Z_k<=N e^(8 beta) alpha_0^2(N+lambda)^(k-1)`.
These small lower bounds require no numerical value or certification of `beta_c`; all quantities belong to the prescribed original model and the actual encoder schedule.

The two nonzero transfer eigenvalues and its conditional memory ratio are

\[
 \tau_\pm=\frac{N\pm\sqrt{N^2+4p\lambda}}2,
 \qquad
 \rho=\frac{|\tau_-|}{\tau_+}
   =\frac{4p\lambda}{(N+\sqrt{N^2+4p\lambda})^2}
   \le\frac{p\lambda}{N^2}
   =\frac{\lambda(4l-4)}{q^4(12l-16)^2}.
\tag{HM29}
\]

For fixed hierarchy parameters, `c_k^F` is asymptotic to a positive constant times `rho^(k-1)`. Thus this particular conditional memory never vanishes at finite distance, while its rate can become very small as the hierarchy grows. HM29 controls this one explicit cylinder family; it is not an upper bound on arbitrary exterior response or on a complete interaction norm.

## 8. The published growing-depth precision already isolates the fibers

HM15 gives an exact deterministic budget in original spin units:

\[
 s_LB_J=\sum_{j=0}^J d_jr^{J-j}s_{L_j}.
\tag{HM30}
\]

The elementary bound `s_a<=a^3` follows from `|M_(B_a)|<=a^3`. Since `r^(J-j)L_j^3=L^3`, the actual schedule `d_j=W^(-3)` therefore obeys

\[
 s_LB_J\le(J+1)L^3W^{-3}.
\tag{HM31}
\]

No critical power law is needed for this estimate. In RM25 and RM32,
`W>=R`, `L=L_J<=R/log R`, and `J=O(log R)`, so

\[
 s_LB_J=O((\log R)^{-2})\longrightarrow0.
\tag{HM32}
\]

The possible additional terminal `W^(-3)` rounding adds at most
`s_LW^(-3)<=L^3W^(-3)=O((log R)^(-3))`.
Thus HM4, and eventually the convenient margin for `d_eff>=a_beta/2`, hold on the published fully integer growing-depth schedule.

This microscopic-fiber conclusion is separate from RM's macroscopic source-error estimate. A small macroscopic weighted rounding budget alone would not ensure HM4. Here the actual coordinate precision is much finer, and HM30--HM32 verify the stronger requirement directly.

The result can consequently be stated for the current construction without changing its parameters: for all sufficiently large physical scales in RM25/RM32, both the terminal scalar-only prior and the terminal RC-mean-readout prior have the explicit conditional memory HM5 at every terminal block separation in their infinite homogeneous extensions. The same priors already have the published magnetic field and source comparison. Spatial memory and macroscopic source sufficiency coexist.

## 9. Full code, scalar readout, and remaining scope

The current RC code and its scalar mean are different random variables. A bad code may preserve the complete ordered child tuple and hence the defect's location. HM18 only says that these different codes can have exactly the same decoder law and mean. Conditioning on their common scalar mean leaves the location unresolved; conditioning on the full code can reveal it. No failure of finite-range locality for the full code prior is inferred from the scalar theorem.

Conversely, the present proof is stronger than a generic statement about approximate encodings. It identifies the actual homogeneous RM and RC maps, proves constancy of their top two original fibers, pays every rounding, and computes their actual prior's full-exterior conditional law. It makes no arbitrary-encoder claim. A location-dependent tie rule or a record-dependent perturbation that encodes hidden positions would require a different argument; those are not the law-only decoder and fixed-grid scalar rules used here.

There is also no inference that a scalar prior with these conditional covariances is non-Gibbs, non-quasilocal, or incompatible with a summable infinite-range interaction. Its explicit memory is exponentially decaying, and the exhibited cylinder probabilities include a large paid fine-skeleton cost. The new theorem rules out exact finite-range closure on the actual scalar readout and rules out importing a ferromagnetic lattice condition into that scalar action. It does not rule out controlled finite-range approximations, locality after keeping auxiliary records, or the existing source reconstruction theorem.

No reflection positivity, complete interaction-norm contraction, fixed critical action, or original conformal limit is proved. These conclusions use the actual `s_L=sqrt(V(L))` normalization and make no replacement by an unresolved pure power.

## 10. Input record

* [mean-prior-spatial-obstruction.md](mean-prior-spatial-obstruction.md), MP3--MP4, MP10, MP16--MP31: the original exact mean map, finite boundary response, full-exterior corridor mechanism, and determinant calculation. This note extends its exact fibers and geometry to the retained fine skeleton and verifies them for the actual hierarchical maps; the old proof is not independently audited.
* [retained-mean-field-renormalization.md](retained-mean-field-renormalization.md), RM10--RM11 and RM27--RM32: pointwise RC mean transport, homogeneous scalar rounding, its complete error recurrence, and the published growing-depth precision schedule.
* [iterated-analytic-recoding.md](iterated-analytic-recoding.md), RC7, RC10, RC15--RC17, RC23--RC24: the actual good encoder as a deterministic input-law map, exact bad decoder branches, symmetric latent convolution, and exact pushforward of the correlated prior. Only these algorithm dependencies are used to establish the new fiber induction.
* [mean-coordinate-sufficiency.md](mean-coordinate-sufficiency.md): the complementary source-independent reconstruction statement. The present failure of finite-range scalar closure does not alter that comparison kernel or its source bounds.
* The original FKG input remains the finite ferromagnetic association theorem at arbitrary real fields cited and read in MP: Fortuin, Kasteleyn and Ginibre, [original article](https://pdos.csail.mit.edu/~petar/behind/bib/fkg.pdf), Proposition 1 and its Ising application. All uses here are on original finite Ising graphs or monotone pushforwards of the original state; none is applied to an RC decoder or a putative scalar effective action.

HM10--HM12, HM14--HM19, the fine-skeleton counts and conditional law in HM20--HM29, and the current-schedule implication HM30--HM32 are the new forward derivations in this note.
