# Scalar decimation: quantitative escape of conditional influence

Date: 2026-10-28 (America/Los_Angeles). Exploratory derivation for phase-2 session-5. The root guide and complete unit ENTRY.md were read before research. This note records author derivations, without a claim of independent review or literature novelty.

## Research decision

Current input `TheorySwampland/ising-model-cache@9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5` already contains session-2's `balaban-hidden-flow.md` HF13–HF16: every fixed-period scalar decimation has a complete local action, and every finite repeated decimation is associative. Repeating the proposed two-step construction would duplicate that input. The useful next geometric question is whether this scalar orbit can lie in a single uniformly local class after only the usual length relabelling.

The answer below is negative, quantitatively. At least an absolute amount `1/2` of the single-site influence sum lies beyond coarse radius `c sqrt(L)`, i.e. original distance `c L^(3/2)`. Consequently a fixed-exponent exponential-diameter norm of any complete scalar interaction must grow at least like `L^(-3/2) exp(c sqrt(L))`. A fixed-range strong core cannot absorb this obstruction; its remainder obeys the same lower bound. This is a restriction on this raw-spin map and this norm, not a negative answer to the original Ising limit problem.

## 1. Model and adopted public input

Let `mu` be the exact original critical free-boundary Ising state, and put

\[
 G(x)=\mu(\sigma_0\sigma_x),\qquad
 \nu_L=\operatorname{Law}_\mu((\sigma_{Lz})_{z\in\mathbb Z^3}),
 \quad L\ge2.
 \tag{GE1}
\]

The coarse spins are still raw binary spins. They have not been multiplied by a field-renormalization factor and are not block magnetizations. Coarse distance below is the `l-infinity` lattice distance.

The public inputs used at their precise scopes are:

1. Critical spontaneous magnetization vanishes for the nearest-neighbor three-dimensional model, hence the critical state is unique. Aizenman–Duminil-Copin–Sidoravicius, [arXiv:1311.1937](https://arxiv.org/abs/1311.1937), [author PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf).
2. Ding–Song–Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Theorem 1.1, equation (1.3), allows `g_v in [-infinity,infinity]` and `h_v in [0,infinity]` provided their infinite supports do not overlap. It says
   \[
   \langle\sigma_o\rangle_{g+h}-\langle\sigma_o\rangle_{g-h}
   \le\langle\sigma_o\rangle_h-\langle\sigma_o\rangle_{-h}.
   \tag{GE2}
   \]
   Corollary 1.3 additionally bounds every arbitrary-field covariance by the free zero-field two-point function on the same finite pair graph. Theorem 1.1, rather than just Corollary 1.3, gives the sharpest influence estimate below.
3. The pointwise infrared bound combined with MMS gives a fixed `C_IR>=1` such that
   \[
    0\le G(x)\le C_{\rm IR}/|x|_\infty\quad(x\ne0).
    \tag{GE3}
   \]
   The exact nearest-neighbor scope is stated in Duminil-Copin–Panis, [arXiv:2404.05700](https://arxiv.org/abs/2404.05700), [author PDF](https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf), equation (1.6), with the role of MMS specified in footnote 1. Only this classical upper bound is used, not the paper's new lower bound.
4. Critical susceptibility diverges, and the Simon–Lieb finite-size criterion is available. A convenient primary statement is Duminil-Copin–Tassion, [arXiv:1502.03050v3](https://arxiv.org/html/1502.03050v3), Section 2.2, Proposition 2.2, and Lemma 2.7. In particular their `varphi_beta(S)` uses `tanh(beta J_xy)` and at `beta_c` is at least one for every finite `S` containing the origin.
5. The standard Dobrushin comparison/covariance theorem: a translation-invariant single-site influence matrix with row sum `q<1` has summable covariance, bounded by its resolvent. One original reference is H. Föllmer, *A covariance estimate for Gibbs measures*, J. Funct. Anal. 46 (1982), 387–395, [DOI](https://doi.org/10.1016/0022-1236(82)90053-2). The derivative use needed below is explained directly in Section 3.

No use is made of an epsilon-expansion, a guessed critical exponent, a coefficientwise GKS property of the generated action, or the disputed signed covariance comparison.

## 2. All-record specification and pointwise influence

The original critical state gives a canonical continuous conditional specification on all sparse-spin records. This does not require the periodic hidden-mass theorem. In a finite original box, impose any sparse record as fields `+/-infinity`. Two possible outer boundaries are bounded between all-plus and all-minus outer boundary. Apply (GE2) with `g` equal to the interior pin fields and `h` equal to the nonnegative finite fields produced by the plus outer boundary. The influence on an observed unpinned spin is at most the original zero-field plus-minus box influence. That tends to zero by critical continuity, uniformly in the pinned record. A monotone coupling gives the same conclusion for every fixed finite set of unpinned spins.

Consequently finite-box conditional laws have a unique limit for every record, independent of the outer boundary. Records agreeing in a sufficiently large neighborhood have conditional laws differing by the same vanishing bound, so the resulting specification is quasilocal. This also covers the pair of unpinned spins used below. Original finite energy bounds keep every one-spin probability between `(1+exp(12 beta_c))^(-1)` and its complement. The construction agrees with the conditional law of `mu` almost surely and supplies its continuous version on all records.

Let `p_L(+|eta)` be the one-site conditional probability of the coarse spin at the origin. Define, for `z!=0`,

\[
 c_L(z)=\sup_{\eta\in\{\pm1\}^{\mathbb Z^3\setminus\{0,z\}}}
  \left|p_L(+\mid\eta,\eta_z=+1)
             -p_L(+\mid\eta,\eta_z=-1)\right|,
 \qquad c_L(0)=0.
 \tag{GE4}
\]

This is the total-variation distance between the two Bernoulli single-site laws, with only the indicated coordinate changed. Ferromagnetic monotonicity makes the difference nonnegative.

In a finite original box `D`, put `h=+infinity` at `Lz` and zero elsewhere. Put the arbitrary signed pins at every other retained site except the origin into `g`; any fixed outer boundary can also be encoded in `g`. The supports at which `g` and `h` are infinite are disjoint, exactly as required by DSS. Equation (GE2) bounds half the magnetization difference by

\[
 \tfrac12\big[\langle\sigma_0\rangle_{h}
                    -\langle\sigma_0\rangle_{-h}\big]
   =\langle\sigma_0\sigma_{Lz}\rangle_{D,\beta_c}^{\rm f}.
\]

The equality follows by conditioning the zero-field spin at `Lz` to be plus or minus and using spin reversal. GKS bounds the last quantity by `G(Lz)`. The finite-box limit established above is uniform over records, so taking the supremum preserves the bound. Thus

\[
 \boxed{c_L(z)\le G(Lz)\le \frac{C_{\rm IR}}{L|z|_\infty}.}
 \tag{GE5}
\]

In particular no variance denominator or plus-boundary magnetization factor is needed. A derivation using only DSS Corollary 1.3 gives the weaker bound `G(Lz)/(1-delta_L^2)`; that loss is unnecessary.

## 3. Criticality forces influence to escape

At every fixed `L` the coarse susceptibility diverges. To see this without a new lower-bound input, write `x=Lz+r`, with `r in {0,...,L-1}^3`, and let `t=tanh(beta_c)>0`. GKS and the positive nearest-neighbor path give

\[
 G(x)\,\mu(\sigma_x\sigma_{Lz})\le G(Lz),\qquad
 \mu(\sigma_x\sigma_{Lz})\ge t^{|r|_1}\ge t^{3(L-1)}.
\]

It follows that

\[
 \sum_xG(x)\le L^3t^{-3(L-1)}\sum_zG(Lz).
 \tag{GE6}
\]

The left side is infinite. Hence `chi(nu_L)=sum_z G(Lz)=infinity`.

Set `q_L=sum_z c_L(z)`, allowing infinity. If `q_L<1`, apply Dobrushin comparison to `nu_L` and its bounded perturbation proportional to `exp(t eta_0)nu_L`. The one-site specifications are unchanged except at 0, where the total-variation change is at most `|t|/2`. The comparison resolvent `D=(I-C)^(-1)` therefore bounds the change of the mean at site `z` by `|t|D_(z0)`. Differentiate at `t=0`: `G(Lz)<=D_(z0)`. Translation invariance gives `sum_zD_(z0)=1/(1-q_L)`, contradicting (GE6). Thus

\[
 q_L\ge1.
 \tag{GE7}
\]

The shell of coarse `l-infinity` radius `r` has `24r^2+2` sites. Therefore, for every integer `R>=1`,

\[
 \begin{aligned}
 \sum_{0<|z|_\infty\le R}c_L(z)
 &\le \frac{C_{\rm IR}}L
       \left(12R(R+1)+2\sum_{r=1}^R\frac1r\right)\\
 &\le \frac{26C_{\rm IR}R^2}{L}.
 \end{aligned}
 \tag{GE8}
\]

Combining (GE7)–(GE8) yields the representation-independent estimate

\[
 \boxed{T_L(R):=\sum_{|z|_\infty>R}c_L(z)
                  \ge1-\frac{26C_{\rm IR}R^2}{L}.}
 \tag{GE9}
\]

Let

\[
 R_L=\left\lfloor\sqrt{\frac{L}{52C_{\rm IR}}}\right\rfloor.
 \tag{GE10}
\]

For sufficiently large `L`, `R_L>=1` and `T_L(R_L)>=1/2`. This is an absolute `1/2` of the influence sum, not necessarily half of `q_L` if `q_L` is much larger than one. It lies at original distance at least `L(R_L+1)`, of order `L^(3/2)`.

For any increasing nonnegative weight `w`, the same conclusion gives

\[
 \sum_z w(|z|_\infty)c_L(z)\ge\tfrac12 w(R_L+1).
 \tag{GE11}
\]

For example every positive moment of the influence radius grows at least as a corresponding power of `sqrt(L)`. In particular there is no common summable spatial envelope for all the `c_L`, even though each individual `c_L(z)` tends to zero.

## 4. Every complete exponential action norm must grow

Consider any interaction representation of `nu_L`, with all generated many-spin terms kept, and write its logarithmic weight as `sum_A Phi_(L,A)`. Its one-spin conditional log odds is the absolutely convergent sum of the differences obtained by setting the spin at 0 to plus or minus. Define

\[
 M_{L,a}=\sup_i\sum_{A\ni i}
            e^{a\operatorname{diam}_\infty A}\|\Phi_{L,A}\|_\infty,
 \qquad a>0.
 \tag{GE12}
\]

Repeated labelled supports are allowed. Additive constants and singleton terms cause no difficulty. If this norm is infinite, the stated lower bounds are automatic.

Flipping the spin at `z` changes the conditional log odds at 0 by at most `4 sum_(A contains 0,z)||Phi_A||`. The derivative of the logistic function is at most `1/4`, hence

\[
 c_L(z)\le\sum_{A\ni0,z}\|\Phi_{L,A}\|_\infty.
 \tag{GE13}
\]

If a support contains the origin and has diameter `n`, it has at most `(2n+1)^3` sites. Sum (GE13) over `|z|>R` to obtain

\[
 T_L(R)\le M_{L,a} K_a(R),\qquad
 K_a(R)=\sup_{n\in\mathbb N:\ n>R}(2n+1)^3e^{-an}.
 \tag{GE14}
\]

No particular choice of potential gauge was assumed. The inequality therefore holds for every representing interaction, including the infimum over all such representations.

For `R>=3/a`, the displayed function of `n` decreases, so

\[
 K_a(R)=(2R+3)^3e^{-a(R+1)}.
\]

Equations (GE9)–(GE10) and (GE14) prove, for all sufficiently large `L`,

\[
 \boxed{M_{L,a}\ge
        \frac{e^{a(R_L+1)}}{2(2R_L+3)^3}
        \ge c_aL^{-3/2}e^{c'_a\sqrt L}.}
 \tag{GE15}
\]

Thus exact scalar decimation followed only by identifying `Lz` with `z` cannot stay inside a single bounded exponential-diameter class. This is stronger than the statement that the hidden microscopic susceptibility cannot be uniform.

Two useful consequences are immediate.

* If a complete exact scalar interaction has finite coarse range `r`, then `q_L<=26C_IR r^2/L`, so necessarily `r>=sqrt(L/(26C_IR))`.
* Suppose `Phi_L=Phi_L^core+W_L` with every core support of diameter at most `r_L<=R_L`. Every influence reaching beyond `R_L` is generated by `W_L`; the same proof gives
  \[
    \|W_L\|_a\ge\frac{e^{a(R_L+1)}}{2(2R_L+3)^3}.
    \tag{GE16}
  \]
  The core strength can be arbitrary. In particular a fixed-range core plus a small exponential-norm remainder cannot describe the increasingly sparse raw-spin orbit. This does not contradict BIL32 for full-cell variables: those variables have a growing alphabet and are a different transformation.

## 5. A lower tradeoff for the hidden mass constants

This section additionally assumes session-2's fixed-period hidden-mass statement HF13, at its actual scope. Let

\[
 \Omega_L=\mathbb Z^3\setminus L\mathbb Z^3,
 \qquad G_{\Omega_L}(u,v)=\langle\sigma_u\sigma_v\rangle^{\rm f}_{\Omega_L,\beta_c}.
\]

Take any admissible row-tail constants `chi_L,xi_L` such that

\[
 \sup_{u\in\Omega_L}\sum_vG_{\Omega_L}(u,v)\le\chi_L,
 \qquad
 \sup_{u\in\Omega_L}\sum_{v:\ |v-u|_1\ge s}
       G_{\Omega_L}(u,v)\le\chi_L e^{-s/\xi_L},\quad s\ge1.
 \tag{GE17}
\]

For `L>=2`, there are no nearest-neighbor bonds between distinct anchors. To compare the records `eta_z=+/-1`, keep the origin unpinned, delete all other anchors, and interpolate the field at the hidden neighbors of `Lz` as `s beta_c`, `-1<=s<=1`. In this pair model the exact two-state conditioning identity is

\[
 \operatorname{Cov}(\sigma_0,\sigma_v)
 =\frac{\operatorname{Var}(\sigma_0)}2
   \big(\mathbb E[\sigma_v\mid\sigma_0=+1]
       -\mathbb E[\sigma_v\mid\sigma_0=-1]\big).
\]

The conditional graph on the right is precisely `Omega_L`, in arbitrary real fields. Interpolating the fields at the six hidden neighbors of 0 and using DSS Corollary 1.3 gives

\[
 \operatorname{Cov}(\sigma_0,\sigma_v)
       \le\beta_c\sum_{u\sim0}G_{\Omega_L}(u,v).
\]

Now integrate the field change at the neighbors of `Lz` and remember that `c_L` is half the change of the spin mean. This yields

\[
 \boxed{c_L(z)\le\beta_c^2
         \sum_{u\sim0}\sum_{v\sim Lz}G_{\Omega_L}(u,v).}
 \tag{GE18}
\]

This derivation first holds in finite boxes and then passes to the all-record kernel; all covariance bounds are uniform over the interpolated real fields. It never applies DSS to a generated many-body visible Hamiltonian.

For `L>=3`, no hidden site is adjacent to more than one anchor. If `|z|_infinity>R`, each pair in (GE18) has `|u-v|_1>=L(R+1)-2`. Consequently

\[
 T_L(R)\le6\beta_c^2\chi_L
          \exp\left(-\frac{L(R+1)-2}{\xi_L}\right).
 \tag{GE19}
\]

Using `R=R_L` and `T_L(R_L)>=1/2`,

\[
 \boxed{\xi_L\log(12\beta_c^2\chi_L)
            \ge L(R_L+1)-2\ge cL^{3/2}.}
 \tag{GE20}
\]

The logarithm is positive automatically by the preceding inequality. An equivalent weaker display may replace it by `log(1+12 beta_c^2 chi_L)` to avoid any separate positivity convention.

This is a lower tradeoff for every allowed pair of tail constants; it is not an upper bound on either one. For example:

* If `chi_L` is bounded by a fixed polynomial in `L`, then necessarily `xi_L >= c L^(3/2)/log L`.
* If `xi_L=O(L)`, then `chi_L` must be at least `exp(c sqrt(L))` up to a fixed factor.

There is also a simple linear susceptibility lower bound. Put `t=tanh(beta_c)`. At criticality the finite-size criterion gives

\[
 t\sum_{x\in B_r,\ y\notin B_r:\ x\sim y}
        G^{\rm f}_{B_r}(0,x)\ge1.
\]

Each boundary vertex has at most six outgoing edges, so its boundary-shell sum is at least `1/(6t)`. By GKS these bounds can be summed over the disjoint shells inside `B_R`:

\[
 \sum_{x\in B_R}G^{\rm f}_{B_R}(0,x)\ge1+\frac{R}{6t}.
\]

The punctured graph contains a translated hole-free cube of radius `floor(L/2)-1`. Thus any susceptibility row bound in (GE17) satisfies

\[
 \boxed{\chi_L\ge1+\frac{\lfloor L/2\rfloor-1}{6\tanh\beta_c}}
 \quad(L\ge4).
 \tag{GE21}
\]

## 6. Scope and next direction

The main escape and action-norm results (GE5)–(GE16) use only public inequalities and the exact raw-spin marginal. They do not depend on the periodic critical-gap/current-surgery argument. Equations (GE17)–(GE20) are a consequence for any hidden-mass constants once those constants are supplied, and therefore can be read as a conditional constraint even before adopting HF13.

No statement here rules out a block-sum or other collective variable with a different normalization and a finite-dimensional critical coordinate. It does show that plain sparse sampling of original spins is poorly matched to a fixed local Banach neighborhood: the exact orbit becomes locally weak while a critical influence budget moves to longer coarse distances. A constructive RG using that orbit must include an additional spatial rescaling or retain a collective variable, rather than attempt uniform closure in the present exponential-diameter norm.

The [strong-core decimation theorem](strong-core-decimation.md) instead preserves a local class on full-cell variables, and the [pressure and Gaussian-window theorem](scalar-pressure-window.md) describes the singular local-product limit of the raw scalar orbit.

The work does not establish a non-Gaussian fixed point, attraction of the original Ising model, a power-law field normalization, or full Möbius covariance. Its useful new content is the quantitative obstruction and the resulting required growth of locality scales.

