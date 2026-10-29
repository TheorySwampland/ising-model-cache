# The retained boundary mean is associated but has no finite interaction range

**Date:** 2026-10-28 (America/Los_Angeles).  
**Research unit:** `critical-3d-ising-conformal-limit-phase-2-session-5`.  
**Baseline:** `main@9d328408537c028a3687382f527a8eb20de97dbd`; the complete unit entry and root guide were reread.  
**Status:** forward derivation on the actual nearest-neighbor Ising model; no replacement boundary law and no numerical input about `beta_c`.

## 1. Result and its scope

Let `mu` be the prescribed critical nearest-neighbor Ising state on `Z^3`, and partition the lattice into disjoint `L`-cubes. Retain in each cube the exact conditional mean of its normalized total magnetization given its own inner boundary spins. For every integer `L>=2`, the resulting scalar prior is associated: increasing functions of finitely many retained means have nonnegative covariance.

It nevertheless fails the Gibbs lattice condition, also called multivariate total positivity of order two (MTP2). More strongly, it is not a Markov random field of any finite interaction range on the block lattice. Both conclusions follow from explicit positive-probability cylinders in the actual prior. They do not require a hidden phase transition or an infinite exceptional conditioning configuration.

The exact conditional covariance is particularly simple. Consider a straight corridor with two endpoint blocks and `k>=1` intermediate blocks. Pin the surrounding block means to their maximum and each intermediate mean to the value immediately below that maximum. Positive constants defined by finite original-model partition sums satisfy

\[
\operatorname{Cov}_{\mu_m}
 \bigl(m_0,m_{(k+1)e_1}\mid\mathcal G_k\bigr)
 =(-1)^k
   \frac{\alpha_0^2D_L^2
       [p_L(e^{4\beta_c}-1)]^{k-1}}
        {Z_{L,k}^2}\ne0
 \quad\text{on the corridor cylinder},
\tag{MP1}
\]

where `mathcal G_k` contains **all other retained means**. Here
`p_L=4L-4`; none of the endpoint, boundary, or generated interaction terms is discarded. The sign is negative when there is one intermediate block. It alternates as the corridor is lengthened, and it remains nonzero at every separation.

The proof works at every finite inverse temperature `beta>0`; it therefore applies at the original `beta_c` without changing the reference. Association is asserted for the prescribed associated state. The conditional obstruction itself holds in any original nearest-neighbor Gibbs state at finite positive `beta`.

This is not a non-Gibbsianness theorem. It does not exclude an infinite-range summable interaction, quasilocality, finite-range approximations, or a local model after adding auxiliary variables. In particular, its explicit corridor memory decays exponentially with corridor length. The obstruction is to an **exact finite-range action on the retained means alone**, and to transferring original ferromagnetic lattice inequalities to that scalar action.

## 2. The exact mean map and the association that survives

Write a representative block, its strict interior, and its inner boundary as

\[
 B=\{1,\ldots,L\}^3,\qquad
 I=\{2,\ldots,L-1\}^3,\qquad
 \partial B=B\setminus I.
\]

For `L=2`, `I` is empty. Put

\[
 a_L=|\partial B|=6L^2-12L+8,\qquad
 s_L=\sqrt{E_\mu M_B^2},\qquad
 M_B=\sum_{x\in B}\sigma_x.
\tag{MP2}
\]

The normalization could be any positive deterministic number; the stated choice is the unit's actual variance normalization. With `gamma_I^xi` the original Ising conditional law on the strict interior,

\[
 m(\xi)
 =E_\mu[M_B/s_L\mid\sigma_{\partial B}=\xi]
 =\frac1{s_L}\left[
       \sum_{x\in\partial B}\xi_x
       +E_{\gamma_I^\xi}\sum_{x\in I}\sigma_x
                  \right],
 \qquad m_i=m(\xi_i).
\tag{MP3}
\]

The equality is the original nearest-neighbor Markov property. External spins do not alter the interior kernel once `xi` is specified. Let `mu_m` be the actual joint pushforward of all the disjoint raw records `xi_i` under this map.

Increasing one boundary spin from minus to plus increases the first term in MP3 by `2/s_L`. Original ferromagnetic monotonicity makes the second term nondecreasing. Consequently,

\[
 m(\xi^{x,+})-m(\xi^{x,-})\ge\frac2{s_L}>0.
\tag{MP4}
\]

Thus `m` is increasing, odd under simultaneous spin flip, and invariant under the cube symmetries. If `F,G` are increasing functions of finitely many scalar means, `F(m(xi)),G(m(xi))` are increasing functions of the original spins. Original FKG association gives

\[
 \operatorname{Cov}_{\mu_m}(F,G)\ge0.
\tag{MP5}
\]

The FKG input is used only on the original ferromagnet. Its usual finite-volume inequality passes to the prescribed infinite-volume state by its defining limit. No lattice condition for the pushforward is being inferred.

At finite `beta`, each prescribed value of an original spin, conditional on all other spins, has probability at least

\[
 \varepsilon_\beta=\frac1{1+e^{12\beta}}>0.
\tag{MP6}
\]

The same lower bound holds after conditioning on fewer spins, by conditional expectation. Iterating it over a finite set shows that every finite boundary assignment has positive probability. Hence the finite-dimensional support of the mean prior is the full product of its finite one-block alphabet. The obstruction below is not a failure of product support.

## 3. An exact scalar level set that exposes a hidden defect

Let

\[
 m_L^+=m(\mathbf +),\qquad
 m_L^*=m_L^+-\frac2{s_L}.
\tag{MP7}
\]

By MP4, `m_L^+` occurs if and only if every boundary spin is plus. This fixes the boundary only; it does not fix the strict interior.

Define the edge-and-corner set

\[
 E_L=\{x\in B:\text{at least two coordinates of }x
                     \text{ belong to }\{1,L\}\}.
\tag{MP8}
\]

These are exactly the boundary sites with no nearest neighbor in `I`. Their number is

\[
 N_L=|E_L|=12(L-2)+8=12L-16.
\tag{MP9}
\]

The following level-set identity is exact:

\[
 \{\xi:m(\xi)=m_L^*\}
 =\{\xi:\text{exactly one boundary spin is minus,
                  and its site belongs to }E_L\}.
\tag{MP10}
\]

**Proof.** Flipping a single site in `E_L` leaves every boundary field on the strict interior unchanged. The interior term in MP3 is therefore unchanged, and the boundary sum falls by exactly two. A single flipped boundary site outside `E_L` has a nearest neighbor in `I`. Its flip lowers that interior site's field by `2 beta`; the expected total interior magnetization strictly decreases. Indeed its derivative with respect to that field is a sum of nonnegative original spin covariances containing the strictly positive variance of the affected spin. Finally, two or more flipped boundary spins lower the boundary sum by at least four, while the interior expectation cannot exceed its all-plus-boundary value. These three cases prove MP10. For `L=2` the second case is absent.

In particular, conditioning on this scalar level does not reveal the position of the minus spin. That unresolved position is the spatial variable transmitted through the corridor.

## 4. A finite shell isolates the corridor inside the actual law

Let the corridor of block indices be

\[
 \mathcal C_k=\{0,e_1,\ldots,(k+1)e_1\},\qquad k\ge1,
\]

and let `mathcal S_k` consist of the blocks outside the corridor that share a block face with one of its blocks. The shell has
`|mathcal S_k|=4(k+2)+2=4k+10` blocks. Define the event

\[
 \mathcal E_{L,k}
 =\{m_j=m_L^+\text{ for }j\in\mathcal S_k\}
   \cap
   \{m_{ie_1}=m_L^*\text{ for }1\le i\le k\}.
\tag{MP11}
\]

It depends on no endpoint mean. The shell condition pins every shell **boundary** spin to plus. Every microscopic edge leaving the union of the corridor blocks meets one of these pinned boundary spins. Thus, by the original DLR specification, the spins inside the corridor have exactly the finite-volume original Ising law with plus boundary, independently of all spins farther outside the shell. The shell interiors need not be specified.

MP10 turns the remaining condition into one edge-or-corner minus boundary spin in each intermediate block. Once those positions are given, each intermediate strict interior has the same all-plus-boundary law, and the two endpoint blocks are independent. Intermediate interior partition functions are independent of the defect positions and cancel from the conditional law.

Let

\[
 \mathcal G_k=\sigma(m_j:j\ne0,(k+1)e_1).
\tag{MP12}
\]

The endpoint conditional law given `mathcal G_k`, on `mathcal E_{L,k}`, equals this same finite corridor law almost surely. Additional conditioning on any collection of more distant means leaves it unchanged, because those means depend only on spins outside the isolated corridor. This is the step that converts a finite-cylinder computation into a statement about conditioning on the complete scalar exterior.

The cylinder is not null. Specifying one particular allowed defect position in each intermediate block and all-plus boundaries on the shell gives the explicit lower bound

\[
 \mu_m(\mathcal E_{L,k})
 \ge\varepsilon_\beta^{\,a_L(5k+10)}>0.
\tag{MP13}
\]

No spins in the strict interiors are fixed to obtain this bound.

## 5. Endpoint partition factors and a strict original-model response

For an endpoint cube with all exterior spins plus, write its Boltzmann weight relative to the all-plus configuration as

\[
 W(\sigma)
 =e^{-12\beta |D(\sigma)|}
    q^{e_B(D(\sigma))},\qquad
 q=e^{4\beta},\qquad
 D(\sigma)=\{x\in B:\sigma_x=-1\}.
\tag{MP14}
\]

Here `e_B(D)` counts nearest-neighbor edges inside `B` with both endpoints in `D`. Every original site has six neighbors, including its fixed exterior neighbors. Counting broken bonds relative to the all-plus configuration proves MP14 directly.

The possible defect positions on a shared face form its perimeter, indexed by

\[
 \mathcal P_L=\{(y,z)\in\{1,\ldots,L\}^2:
                     y\in\{1,L\}\text{ or }z\in\{1,L\}\},
 \qquad p_L=|\mathcal P_L|=4L-4.
\tag{MP15}
\]

For `a in mathcal P_L`, let `u_a` be the endpoint site facing that possible defect. Define

\[
 \alpha_0=\sum_\sigma W(\sigma),\qquad
 \alpha_a=\sum_\sigma W(\sigma)
                    q^{\mathbf1_{\{\sigma_{u_a}=-1\}}}.
\tag{MP16}
\]

These are finite positive partition sums and
`alpha_0<=alpha_a<=q alpha_0`. The normalized law with the extra factor in MP16 is exactly the endpoint law with the corresponding exterior neighbor changed from plus to minus. Indeed that boundary change multiplies the original weight by
`exp(-2 beta sigma_{u_a})=exp(-2 beta) q^{1_{sigma_{u_a}=-1}}`; its constant factor is omitted in MP16 and is included in the common defect energy in the corridor. This convention prevents an extra spurious endpoint field or orientation weight.

Let `u_0` and `u_a^-` be the expectations of the retained mean under these two endpoint laws, and put

\[
 \delta_a=u_0-u_a^->0,\qquad
 D_L=\sum_{a\in\mathcal P_L}\alpha_a\delta_a>0.
\tag{MP17}
\]

The expectation of the retained mean under either endpoint law is also the expectation of `M_B/s_L`: the exterior change acts only on a boundary spin, leaving the original interior kernel in MP3 unchanged.

There is a useful uniform strictness estimate. As a function of the endpoint configuration,
`m(xi)-sigma_{u_a}/s_L` is increasing. Under every intermediate original boundary field, FKG therefore gives

\[
 \frac{d}{dh_{u_a}}E[m]
 =\operatorname{Cov}(m,\sigma_{u_a})
 \ge\frac1{s_L}\operatorname{Var}(\sigma_{u_a})
 \ge\frac{\operatorname{sech}^2(6\beta)}{s_L}.
\]

For the last step, condition on all other spins: the absolute single-site field is at most `6 beta`, so its conditional variance is at least `sech^2(6 beta)`. Total variance can only increase it. The actual boundary change has field size `2 beta`, hence

\[
 \delta_a\ge
 \frac{2\beta\operatorname{sech}^2(6\beta)}{s_L}.
\tag{MP18}
\]

Face labels need not be symmetry-equivalent when `L>2`. The proof retains every `alpha_a` and `delta_a`; it does not replace them by a common value. Reflection across the corridor supplies the same list of endpoint factors at its two ends.

## 6. The exact transfer matrix for the hidden defect position

Split `E_L` into left-face sites `L_a`, right-face sites `R_a`, and the neutral sites with first coordinate strictly between `1` and `L`. There are `p_L` sites of each face type and `N_L-2p_L=4(L-2)` neutral sites.

Put `lambda=q-1>0`. Define the `N_L` by `N_L` matrix

\[
 \mathsf E_{st}
 =\mathbf1_{\{s=R_a,\ t=L_a\text{ for some }a\}},\qquad
 \mathsf T=\mathbf1\mathbf1^{\mathsf T}+\lambda\mathsf E.
\tag{MP19}
\]

Given one defect per intermediate block, its single-defect energy is the same at every site: it has six neighbors and none in the strict interior. Two successive defects share a microscopic bond precisely when they occupy `R_a,L_a` with the same face label. Each such pair changes the relative weight by `exp(4 beta)=q`. Therefore MP19 is the exact interaction between successive hidden positions, with all their other single-defect factors common and canceled.

The endpoint vectors are

\[
 \ell_s=\begin{cases}\alpha_a,&s=L_a,\\\alpha_0,&\text{otherwise},\end{cases}
 \qquad
 r_s=\begin{cases}\alpha_a,&s=R_a,\\\alpha_0,&\text{otherwise},\end{cases}
 \qquad Z_{L,k}=\ell^{\mathsf T}\mathsf T^{k-1}r.
\tag{MP20}
\]

The hidden positions `s_1,...,s_k` have conditional probability

\[
 \frac1{Z_{L,k}}\,
    \ell_{s_1}\left(\prod_{i=1}^{k-1}\mathsf T_{s_i s_{i+1}}\right)r_{s_k}.
\tag{MP21}
\]

This is a conditional law derived from the actual prior on MP11, not a replacement prior. It includes the genuine endpoint partition functions. The fixed intermediate interior partition sums and the common one-defect energy cancel before MP21.

Conditional on the positions, the expected endpoint means are

\[
 E[m_0\mid s_1,\ldots,s_k]
 =u_0-\delta_a\mathbf1_{\{s_1=L_a\}},\qquad
 E[m_{(k+1)e_1}\mid s_1,\ldots,s_k]
 =u_0-\delta_a\mathbf1_{\{s_k=R_a\}},
\tag{MP22}
\]

with summation over `a` understood. Conditional endpoint covariance is zero before averaging these positions. Thus their final covariance is the covariance of the two nonnegative decrements in MP22.

For one intermediate block, a defect cannot touch both endpoints. The decrements have disjoint supports, so

\[
 \operatorname{Cov}(m_0,m_{2e_1}\mid\mathcal G_1)
 =-\frac{\alpha_0^2D_L^2}{Z_{L,1}^2}<0
 \quad\text{on }\mathcal E_{L,1}.
\tag{MP23}
\]

When `L=2`, all four face positions are equivalent and there are no neutral sites. If their common response is `delta`, MP23 reduces to `-delta^2/4`.

## 7. A two-dimensional determinant proves nonzero memory at every distance

Although MP19 acts on `N_L` positions, its relevant propagation has dimension two. Let `e_R` indicate the right-face states. Since `mathsf E^2=0`,

\[
 \mathsf T\mathbf1=N_L\mathbf1+\lambda e_R,\qquad
 \mathsf T e_R=p_L\mathbf1.
\]

On the ordered basis `(1,e_R)`, the matrix is

\[
 \mathsf M_L=
  \begin{pmatrix}N_L&p_L\\\lambda&0\end{pmatrix},
 \qquad\det\mathsf M_L=-p_L\lambda\ne0.
\tag{MP24}
\]

Set
`S_L=sum_s ell_s=sum_s r_s=N_L alpha_0+sum_a(alpha_a-alpha_0)`.
Let vectors `d_left,d_right` have values `alpha_a delta_a` on `L_a,R_a`, respectively, and zero elsewhere. Their coordinate sums are both `D_L`. Introduce two formal bookkeeping variables `x,y` and, for `n=k-1>=1`, write

\[
\begin{split}
 Z(x,y)
 &=(\ell-xd_{\rm left})^{\mathsf T}
           \mathsf T^n(r-yd_{\rm right})\\
 &=\begin{pmatrix}S_L-xD_L&p_L\alpha_0\end{pmatrix}
      \mathsf M_L^{n-1}
      \begin{pmatrix}S_L-yD_L\\\lambda\alpha_0\end{pmatrix}.
\end{split}
\tag{MP25}
\]

To see the second equality directly, `r-yd_right` has value `alpha_0` on every left-face state. Its first image under `mathsf T` is
`(S_L-yD_L)1+lambda alpha_0 e_R`. The left vector acts on the basis `(1,e_R)` as the displayed row. This also explains why no equality among the individual face-label weights was needed.

If `Delta_left,Delta_right` denote the endpoint decrements, the first line of MP25 is

\[
 Z_{L,k}\left[1-xE\Delta_{\rm left}
                -yE\Delta_{\rm right}
                +xyE(\Delta_{\rm left}\Delta_{\rm right})\right].
\]

The determinant of its two by two coefficient matrix is consequently
`Z_{L,k}^2 Cov(Delta_left,Delta_right)`. Taking that determinant in the second line of MP25 gives

\[
\begin{split}
 Z_{L,k}^2\operatorname{Cov}(\Delta_{\rm left},\Delta_{\rm right})
 &=\det\begin{pmatrix}S_L&p_L\alpha_0\\-D_L&0\end{pmatrix}
       (\det\mathsf M_L)^{n-1}
       \det\begin{pmatrix}S_L&-D_L\\\lambda\alpha_0&0\end{pmatrix}\\
 &=(-1)^{n-1}\alpha_0^2D_L^2(p_L\lambda)^n.
\end{split}
\tag{MP26}
\]

Because `n=k-1`, MP26 has sign `(-1)^k`. The direct one-block calculation MP23 covers `k=1`. Combining these cases proves MP1 for all `k>=1`.

One can also read off the exact exponential scale of this particular conditional memory. The two nonzero transfer eigenvalues are

\[
 \tau_\pm=\frac{N_L\pm\sqrt{N_L^2+4p_L\lambda}}2,
 \qquad \tau_+>0>\tau_-,\qquad
 0<\rho_{L,\beta}=\frac{|\tau_-|}{\tau_+}<1.
\tag{MP27}
\]

The positive endpoint vectors give `Z_{L,k}` a strictly positive leading coefficient at `tau_+^{k-1}`. Therefore the magnitude in MP1 is asymptotic to a positive constant times `rho_{L,beta}^{k-1}`. This explicit decay is one reason the result must not be promoted to a non-quasilocality or nonsummability claim.

## 8. Consequences for the complete scalar action

### 8.1. Association does not supply the lattice condition

Suppose the finite-dimensional distributions of `mu_m` satisfied the lattice condition on the ordered scalar alphabet. Fixing coordinates to particular values preserves that condition. In the finite window consisting of the corridor and shell for `k=1`, condition on the values in MP11. The resulting two-variable endpoint distribution would have nonnegative covariance.

For completeness, this last implication can be checked without an additional representation theorem. For a probability mass `p(u,v)` on two finite chains,

\[
 \operatorname{Cov}(U,V)
 =\sum_{u<u',\,v<v'}(u'-u)(v'-v)
    [p(u,v)p(u',v')-p(u,v')p(u',v)].
\tag{MP28}
\]

Every summand is nonnegative under the lattice condition. MP23 contradicts it. The scalar prior is thus associated by MP5 but fails MTP2 at every `L>=2` and every finite `beta>0`.

In particular, one cannot apply the original ferromagnetic Ising comparison inequalities to a proposed scalar action merely because the mean map is monotone. The failure occurs in the actual conditional law with all original terms included.

### 8.2. No exact finite interaction-range specification

If the scalar prior had a Gibbs specification whose interaction terms all had block diameter at most `r`, the two endpoint variables at distance `k+1>r`, conditional on every other scalar variable, would be independent. No interaction term could meet both endpoints; the two-site conditional density would factor into its two one-site factors. The same conditional independence is a necessary property of a positive Markov random field of range `r`.

MP1 gives nonzero covariance for that full conditional law on the positive-probability event MP11. Choosing `k+1>r` contradicts the necessary independence. Since `r` was arbitrary,

\[
 \boxed{\text{For every }L\ge2,\ \mu_m
       \text{ has no exact finite interaction-range scalar specification.}}
\tag{MP29}
\]

The argument already permits arbitrary multibody terms within a putative finite range. Thus adding all generated terms at a fixed range cannot evade it. A complete representation on these scalar coordinates must retain interactions reaching arbitrarily far, or enlarge the local state.

### 8.3. An explicit positive conditional-information witness

Let `K_L=L^3/s_L`, so `|m_i|<=K_L`, and denote the magnitude in MP1 by `c_{L,k}>0`. If `P` is an endpoint joint conditional law and `P_1 P_2` its product of marginals, total variation and Pinsker's inequality give

\[
 c_{L,k}\le2K_L^2\|P-P_1P_2\|_{\rm TV},\qquad
 D(P\|P_1P_2)\ge\frac{c_{L,k}^2}{2K_L^4}.
\]

Consequently the actual conditional mutual information obeys

\[
 I_{\mu_m}(m_0;m_{(k+1)e_1}\mid\mathcal G_k)
 \ge\varepsilon_\beta^{a_L(5k+10)}
           \frac{c_{L,k}^2}{2K_L^4}>0.
\tag{MP30}
\]

Here conditional mutual information includes expectation over the complete exterior. The bound is deliberately small: it uses one specific finite boundary assignment to lower-bound the cylinder probability. It is a nonzero finite-range obstruction, not a useful lower bound on typical large-scale information.

Every constant is an original finite-volume quantity. An entirely elementary positive lower bound on the covariance magnitude is also available. With `d_beta=2 beta sech^2(6 beta)`, MP16--MP18 and the row-sum bound `||mathsf T||_infty<=N_L+lambda` give

\[
 c_{L,k}\ge
 \frac{p_L^2d_\beta^2}{N_L^2q^4s_L^2}
 \left[\frac{p_L\lambda}{(N_L+\lambda)^2}\right]^{k-1}.
\tag{MP31}
\]

Indeed `D_L>=p_L alpha_0 d_beta/s_L` and
`Z_{L,k}<=N_L q^2 alpha_0^2(N_L+lambda)^{k-1}`. These explicit bounds require no numerical evaluation or certification of `beta_c`.

## 9. What this settles for the mean route, and what it does not

The exact mean projection can retain the relevant macroscopic field law and every off-diagonal block covariance, as developed separately in [mean-coordinate-sufficiency.md](mean-coordinate-sufficiency.md). That favorable projection property is compatible with MP29. Preserving the macroscopic law does not make the surviving scalar prior a nearest-neighbor or finite-range reference.

The spatial mechanism is already visible in the simplest exact mean fiber: a single unresolved edge defect must choose which neighboring block it touches. That creates negative conditional dependence between the two neighbors. Along a corridor, matching defect positions transmit this dependence through a nonsingular two-dimensional transfer matrix. Both effects survive the full original exterior and apply to all `L>=2`.

The finite-range obstruction is stronger than merely observing that the mean loses boundary labels. It supplies a specified finite cylinder, exact conditional partition factors, a signed covariance at every separation, and the conditional-information lower bound MP30. It is also narrower than a non-Gibbs theorem: the conditional tail displayed here is exponentially small in the corridor length, and the result leaves summable interactions and approximate actions open.

It is essential that the theorem concerns the **exact mean fibers**. A uniform error estimate for another real-valued boundary encoding does not by itself transfer this result. There is a simple reason. The boundary alphabet is finite, so, for any `d>0`, its elements can be assigned distinct real numbers within distance `d` of their exact mean values. This injective relabeling recovers the full raw boundary. The raw boundary prior has a nearest-neighbor block specification: its one-block term contains the original boundary bonds and `log Z_I^xi`, and its interblock terms are the original face bonds. An invertible relabeling retains that specification. Moreover, if `d<1/s_L`, MP4 shows that these arbitrarily small perturbations can remain increasing for the boundary partial order. Their precision cost can retain the entire area-size boundary alphabet. They need not preserve the cube symmetries of the exact mean.

Thus a mean-rounding or decoder result must identify its actual fibers before claiming an exact spatial theorem. The current statement does not assert the same obstruction for every approximate decoder mean, nor does it assert that the original boundary information can be encoded at low precision by an injective scalar.

No reflection positivity, contraction of a complete interaction norm, conformal limit, or uniform critical RG theorem follows. The mean route remains viable as a macroscopic sufficient-statistic route, with its surviving prior's infinite-range interaction still requiring control.

## 10. Inputs and source record

* [conditional-emission-compression.md](conditional-emission-compression.md), SC3--SC5: the same actual inner-boundary decomposition and normalized block magnetization used in MP2--MP3. This note studies the exact scalar mean prior rather than the complete decoded emission kernel.
* [surface-fiber-renormalization.md](surface-fiber-renormalization.md): retaining the full boundary supplies an explicit local strong reference. The distinction between that vector record and the scalar mean is essential here.
* [mean-coordinate-sufficiency.md](mean-coordinate-sufficiency.md): complementary exact projection, source sufficiency, and covariance statements; MP29 does not weaken those statements.
* C. M. Fortuin, P. W. Kasteleyn and J. Ginibre, *Correlation inequalities on some partially ordered sets*, Communications in Mathematical Physics **22** (1971), 89--103, [publisher record](https://link.springer.com/article/10.1007/BF01651330), [original article PDF](https://pdos.csail.mit.edu/~petar/behind/bib/fkg.pdf). Proposition 1 on p. 91 and the original ferromagnetic Ising application on pp. 98--99 were opened and read at the scope used here. The input is association for the original finite Ising laws with arbitrary real one-site fields; the pushforward obstruction is derived above.

MP7--MP31 and the exact corridor reduction are derivations in this note. The session-8 block-projection and continuous-score notes concern different fixed-`g` physical/sign and score sectors; no Poisson-corrector, continuous-score, or independent-noise conclusion from them is used here.
