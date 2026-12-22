# Four Poisson marks: joint tails, conditional center geometry, and separated record scales

Date: 2026-10-27 (America/Los_Angeles). Seventh exploration batch, continuing from main `df84fb4f9a4c238aff8594eac0f2bca520cc3ebe`. The root `AGENTS.md` and this unit's complete `ENTRY.md` were reread. This manuscript contains author derivations and explicit adoptions, without an additional independent review or literature-priority claim. The prescribed critical nearest-neighbor free state on \(\mathbb Z^3\) is unchanged.

## 1. Additions and the prior separation results

The single-mark localization in [magnetic-localization-03.md](magnetic-localization-03.md) extends to several useful properties of the **actual joint fourth-defect endpoint law**, without assuming that its total defect has a positive limit.

* Specified marks have multiplicative joint tail bounds. In particular k specified marks simultaneously approaching the point at infinity on the source sphere cost \(O(\varepsilon^{2\alpha k})\), for \(k=1,\ldots,4\). Products of pole singularities of order strictly below \(2\alpha\) in each coordinate are uniformly integrable.
* Conditional on all relative displacements, the common source center has an explicit density depending only on the deterministic Poisson profile. The discrete normalizer differs from its continuum integral by a **uniform relative** exponentially small error. This pays a complete translation-score hierarchy with arbitrary bounded relative-coordinate insertions even on a vanishing-defect branch.
* That conditional density is an explicit positive mixture of Student densities, with a Dirichlet mixing parameter. Its conditional covariance has a source-scale lower bound. Consequently every joint subsequential limit has a precisely identified absolutely continuous common-center direction, while its relative-coordinate law remains an unknown probability measure.
* The existing Gaussian record-scale separation theorem transfers to the full Poisson source, uniformly in fractional center. It supplies all-pair no-contact limits and a strict upper bound below one for the original fourth angular pair mean on that same positive-logarithmic-density set of scales. This is a profile transfer of a prior theorem, not a new all-scale separation theorem.
* With the stronger inherited Binder-growth input transferred to Poisson profiles in the companion normalization note, the entire pinned and symmetric four-mark probabilities become asymptotically identical in total variation. Their joint subsequential limits coincide, including root/leaf permutation symmetry in the limit. This strengthening has the additional source dependency displayed in Section 9.1; it is not inferred from the earlier elementary half-capture bound.

The elementary crossed-pair estimate and its near-diagonal summation are already in frozen Phase 1 `3.3.2/work/complete-source-separation.md`. The stronger block contraction and Gaussian record selection are already in frozen `3.3.3/work/fourth-block-collision-separation.md`. Both complete original manuscripts were read at commit `ad44e35149b82033b1705c47aabe30227b469c73` before choosing this continuation. They are credited explicitly below. In particular, the basic bound \(O(\varepsilon^3/B_R)\) and selected Gaussian no-contact result are not counted as new observations.

No step proves that the unnormalized fourth defect stays positive. Joint tightness, conditional center regularity, and selected no-contact geometry do not provide that amplitude.

## 2. The exact original joint law

Let

\[
\frac12<\Delta<1,\quad s=3-\Delta,\quad
\alpha=s-\frac32\in(\tfrac12,1),\quad
p(x)=(1+|x|^2)^{-s}.
\tag{J1}
\]

At every real radius \(R\ge1\) in lattice units and every fractional center \(c\in\mathbb R^3\), use

\[
w_i=p((i-c)/R),\qquad
W=\sum_iw_i\sigma_i,\qquad V=E_0W^2.
\]

The deterministic amplitude of the original pure-power source cancels from the probability measures below. Thus these are the unchanged source profiles with \(R=r/a\) and \(c=z/a\), not a change of the underlying spin law.

Write the nonnegative symmetric fourth tensor as

\[
D(i,j,k,l)=-\kappa_4(\sigma_i,\sigma_j,\sigma_k,\sigma_l),
\quad
\mathcal T(f_1,f_2,f_3,f_4)
=\sum_{i,j,k,l}D(i,j,k,l)\prod_{m=1}^4f_m(i_m),
\]

\[
K_R=\mathcal T(w,w,w,w)>0,\qquad B_R=K_R/V^2,
\quad
\boxed{\Pi_R(i,j,k,l)=\frac{w_iw_jw_kw_lD(i,j,k,l)}{K_R}.}
\tag{J2}
\]

Every repeated occurrence is retained. Positivity and \(D(i,i,i,i)=2\) give strict positivity of the denominator at fixed R. All fixed-scale sums converge absolutely because \(w\in\ell^1\) and the spin cumulant is bounded. Finite free-box limits followed by fixed-source truncations give precisely the original critical free-state tensor.

The inherited fixed-pair theorem says that \(D(\cdot,\cdot,k,l)\) is positive semidefinite for each pair of fixed marked sites, including coincidences. Contracting the fixed sites against nonnegative sources gives the same signed quadratic-form positivity for \(\mathcal T\). The full theorem is the frozen Phase 1 result, not a consequence of entrywise positivity alone.

The physical endpoints are \(x_m=(i_m-c)/R\). Every single marginal of \(\Pi_R\) is the fourth-source mark in magnetic-localization-03. In particular its normalized Harnack, maximum-atom, and tail estimates already hold without a lower bound on \(B_R\).

## 3. A mixed-source inequality and joint tails

### 3.1 The required mixed-source bound

For nonnegative f and g, put \(a_k=\mathcal T(f^{[k]},g^{[4-k]})\), where brackets count repeated arguments. The inherited fixed-pair positivity and Cauchy--Schwarz give

\[
a_k^2\le a_{k-1}a_{k+1},\qquad k=1,2,3.
\tag{J3}
\]

For example, at \(k=2\) the two fixed arguments are f and g, and the two testing vectors are f and g. Consequently

\[
a_k\le a_4^{k/4}a_0^{1-k/4}.
\tag{J4}
\]

Zeros follow by a positive regularization and continuity, or directly from the same Cauchy--Schwarz inequalities.

There is also a four-source version. Two successive applications with two arguments fixed give

\[
\mathcal T(f_1,f_2,f_3,f_4)^4
\le
\mathcal T(f_1,f_1,f_3,f_3)
\mathcal T(f_1,f_1,f_4,f_4)
\mathcal T(f_2,f_2,f_3,f_3)
\mathcal T(f_2,f_2,f_4,f_4).
\]

Apply J4 at \(k=2\) to each factor. If
\(N(f)=\mathcal T(f,f,f,f)^{1/4}\), the result is

\[
\boxed{0\le\mathcal T(f_1,f_2,f_3,f_4)
\le\prod_{j=1}^4N(f_j).}
\tag{J5}
\]

This is an algebraic consequence of the prior signed fourth-form theorem. It is recorded here to make the multi-mark argument complete, without a separate priority claim for this mixed-norm inequality.

### 3.2 Simultaneous remote marks

The already proved Poisson norm comparison, ML34--ML38, gives

\[
\frac{N(w\mathbf1_{\{|x|>L\}})}{N(w)}
\le A_s L^{-2\alpha},\qquad L\ge1,
\quad A_s=2^s e^{s\sqrt3/2}.
\tag{J6}
\]

It retains the positive continuous-translation radius mixture and its bounded fractional-lattice correction. Apply J5 to the four sources obtained by restricting any selected coordinates to their tails. For every subset \(I\subset\{1,2,3,4\}\) and thresholds \(L_j\ge1\),

\[
\boxed{
\Pi_R\bigl(|x_j|>L_j\text{ for all }j\in I\bigr)
\le A_s^{|I|}\prod_{j\in I}L_j^{-2\alpha}.
}
\tag{J7}
\]

The usual union bound gives tightness of the entire joint law; J7 additionally controls simultaneous tails, rather than only the event that at least one mark is remote. Constants are uniform in all real R and fractional centers.

For any \(0\le q_j<2\alpha\), multidimensional layer-cake integration, using J7 for each subset of coordinates, gives

\[
\boxed{
\sup_{R,c}E_{\Pi_R}\prod_{j=1}^4(1+|x_j|)^{q_j}<\infty.
}
\tag{J8}
\]

For example one may expand each factor as
\(1+\int_0^{|x_j|}q_j(1+t)^{q_j-1}dt\), use the trivial bound for thresholds below one, and apply J7 above one. Each large-threshold integral is finite exactly for \(q_j<2\alpha\). The same argument with slightly larger exponents proves uniform integrability of the displayed product whenever every inequality is strict.

### 3.3 A spherical joint anti-contact estimate at infinity

Use the original source-sphere coordinates

\[
U(x)=\left(\frac{|x|^2-1}{1+|x|^2},
\frac{2x}{1+|x|^2}\right)\in S^3,
\qquad N=(1,0,0,0).
\tag{J9}
\]

Since \(|U(x)-N|=2/(1+|x|^2)^{1/2}\), J7 proves, for \(0<\varepsilon_j\le1\),

\[
\boxed{
\Pi_R\bigl(|U(x_j)-N|<\varepsilon_j\text{ for all }j\in I\bigr)
\le C_s^{|I|}\prod_{j\in I}\varepsilon_j^{2\alpha}.
}
\tag{J10}
\]

In particular a specified pair approaching that pole simultaneously costs \(O(\varepsilon^{4\alpha})\). Products of pole singularities
\(\prod_j|U(x_j)-N|^{-q_j}\) are uniformly integrable for \(q_j<2\alpha\), by J8. This is a genuine joint statement with no defect floor. It concerns the fixed point at spatial infinity, not the interior pair-collision set \(\{U(x_i)=U(x_j)\}\).

## 4. Exact disintegration over relative positions

Put \(v_1=0\), \(v_j=i_j-i_1\in\mathbb Z^3\) for \(j=2,3,4\), and \(d_j=v_j/R\). For a common first-site index n define

\[
F_d(a)=\prod_{j=1}^4p(a+d_j),\qquad
H_s(d)=\int_{\mathbb R^3}F_d(a)da>0,
\]

\[
Z_R(v,c)=\sum_{n\in\mathbb Z^3}
F_{v/R}((n-c)/R).
\tag{J11}
\]

Translation invariance of the original spin law gives the exact ordered-coordinate identities

\[
K_R=\sum_{v_2,v_3,v_4}D(0,v_2,v_3,v_4)Z_R(v,c),
\tag{J12}
\]

\[
\boxed{
\Pi_R(i_1=n\mid v)
=\frac{F_{v/R}((n-c)/R)}{Z_R(v,c)}.
}
\tag{J13}
\]

Thus the critical tensor affects the relative-coordinate marginal, while the conditional common-center law is completely explicit. This is a disintegration of the original joint law, not a replacement spin measure.

### 4.1 A uniform multiplicative lattice error

Choose \(b>0\) so small that \(3b^2<1\). For every real a, every real relative tuple d, and every imaginary vector \(\eta\) with \(|\eta_j|\le b\),

\[
\operatorname{Re}(1+|a+d_j+i\eta|_{\mathbb C}^2)
\ge(1-3b^2)(1+|a+d_j|^2).
\]

Here the complex square is the analytic bilinear square. The positive-real-part branch of the power therefore satisfies

\[
|F_d(a+i\eta)|\le C_s F_d(a),
\tag{J14}
\]

uniformly in all d. Contour shifting in the Fourier transform gives

\[
|\widehat F_d(2\pi Rm)|
\le C_s e^{-2\pi bR|m|_1}H_s(d),
\qquad m\in\mathbb Z^3.
\tag{J15}
\]

The functions and the needed derivatives are integrable; at each fixed relative tuple they decay polynomially of order \(8s>3\). The shifted integrand has the uniform relative majorant J14. Poisson summation now proves

\[
\boxed{
Z_R(v,c)=R^3H_s(v/R)[1+\epsilon_R(v,c)],
\qquad
\sup_{v,c}|\epsilon_R(v,c)|\le C_se^{-b_sR}.
}
\tag{J16}
\]

Every fixed center derivative has the same type of bound, with its polynomial factor in R absorbed by a smaller exponential. The important point is that the error is relative to \(H_s(v/R)\) uniformly even for arbitrarily large relative tuples. It is not an additive estimate later divided by an unknown \(K_R\).

Define

\[
A_P(R)=\sum_vD(0,v)H_s(v/R),\qquad
\widehat\pi_R(v)=\frac{D(0,v)H_s(v/R)}{A_P(R)}.
\tag{J17}
\]

Then J12--J16 imply

\[
K_R=R^3A_P(R)[1+O(e^{-b_sR})],\qquad
\left\|\frac{d\pi_R}{d\widehat\pi_R}-1\right\|_\infty
\le C_se^{-b_sR},
\tag{J18}
\]

where \(\pi_R\) is the actual relative marginal. The ratio is taken on their common positive support. It stays controlled even if any variance-normalized defect tends to zero.

### 4.2 An explicit common-center kernel in every joint subsequential limit

Let

\[
\boxed{q_d(a)=F_d(a)/H_s(d).}
\tag{J19}
\]

Its logarithmic gradient has norm at most \(4s\), uniformly in d. Spread the atom in J13 uniformly over its physical lattice cell of side \(R^{-1}\), moving all four endpoints by the same within-cell displacement. The density so obtained differs from \(q_d\) in total variation by at most \(C_s/R\), uniformly in d: on a cell the logarithm of \(F_d\) changes by at most \(C_s/R\), and J16 controls its normalizer.

Before this cell interpolation, the bounded-Lipschitz distance to the continuous-center law is also \(O(R^{-1})\), because the common displacement moves the point in \(\mathbb R^{12}\) by at most \(C/R\). No claim of small total variation between an atomic and a continuous measure is made.

Joint tightness from J7 makes the laws of \((d_2,d_3,d_4)\) tight as well. Extract any subsequence with relative limit \(\pi\). The map \(d\mapsto q_d\) is continuous in \(L^1\) on compact d sets by dominated convergence and positivity of \(H_s\). The complete joint limit is consequently

\[
\boxed{
\mu(dx_1\,dx_2\,dx_3\,dx_4)
=\pi(dd_2\,dd_3\,dd_4)\,
q_d(a)da,
\qquad x_j=a+d_j,\quad d_1=0.
}
\tag{J20}
\]

The relative probability \(\pi\) is not identified. Formula J20 determines exactly the part of the joint law that is regular without a non-Gaussian floor: its common three-dimensional translation direction.

For example, the limiting law gives zero mass to any fixed affine constraint
\(\sum_j b_jx_j=t\) with scalar coefficients satisfying \(\sum_jb_j\ne0\). Conditional on d, that constraint fixes a to a lower-dimensional set. In contrast, a pair diagonal has coefficients summing to zero and is a constraint on d alone; J20 does not exclude it. No twelve-dimensional joint density has been proved.

## 5. The conditional center has an explicit Dirichlet--Student representation

The kernel J19 admits a useful positive closed representation. Let
\(q=(q_1,q_2,q_3,q_4)\) have the Dirichlet distribution with parameters \((s,s,s,s)\). Set

\[
\bar d_q=\sum_jq_jd_j,\qquad
D_q(d)=\sum_{i<j}q_iq_j|d_i-d_j|^2
=\sum_jq_j|d_j|^2-|\bar d_q|^2\ge0.
\tag{J21}
\]

The elementary gamma integral for each of the four positive denominators, followed by \(t_j=Uq_j\), gives the Feynman-parameter identity

\[
\boxed{
F_d(a)=E_q\,[1+D_q(d)+|a+\bar d_q|^2]^{-4s}.
}
\tag{J22}
\]

For clarity, the four gamma variables have joint density proportional to
\(\prod_jt_j^{s-1}e^{-t_j}dt_j\). Their sum is Gamma\((4s,1)\), their normalized proportions have the stated Dirichlet law, and completing the square gives J21. Thus the representation is a positive integral, with no auxiliary signed measure.

Integrating a in J22 proves

\[
\boxed{
H_s(d)=\frac{\pi^{3/2}\Gamma(4s-3/2)}{\Gamma(4s)}
E_q[1+D_q(d)]^{-(4s-3/2)}.
}
\tag{J23}
\]

To sample J19, first tilt the Dirichlet law by the positive weight
\([1+D_q(d)]^{-(4s-3/2)}\). Conditional on q and d, take

\[
a=-\bar d_q+\sqrt{1+D_q(d)}\,Y,
\quad
\Pr(Y\in dy)=
\frac{\Gamma(4s)}{\pi^{3/2}\Gamma(4s-3/2)}
(1+|y|^2)^{-4s}dy.
\tag{J24}
\]

In particular

\[
E(a\mid q,d)=-\bar d_q,\qquad
\operatorname{Cov}(a\mid q,d)
=\frac{1+D_q(d)}{8s-5}I_3.
\tag{J25}
\]

The covariance follows by the radial beta integral; for density proportional to \((1+|y|^2)^{-m}\) in dimension three, each coordinate variance is \(1/(2m-5)\). Here \(m=4s\).

The law of total covariance therefore gives the uniform conditional lower bound

\[
\boxed{\operatorname{Cov}_{q_d}(a)\succeq\frac1{8s-5}I_3.}
\tag{J26}
\]

This is genuine source-scale width in the common translation direction, even when the total defect is arbitrarily small. It does not bound the relative distances below. The centered mixture in J24 is a deterministic source-geometry construction, not Euclidean rotation invariance of the critical four-spin tensor. Unconditional second moments may be infinite under the available Poisson tails; J25--J26 are conditional statements for each finite relative tuple.

### The joint entropy separates into a paid center and an unknown relative part

There is a corresponding information statement. Let \(H\) denote discrete Shannon entropy, and let \(v=(v_2,v_3,v_4)\) retain the exact integer relative tuple. Uniformly in v, the log-Lipschitz bound for the product source gives
\(\sup_n\Pi_R(i_1=n\mid v)\le C_sR^{-3}\): sum its Harnack lower bound over the order-\(R^3\) sites within distance R of a maximizing site. Hence
\(H(i_1\mid v)\ge3\log R-C_s\).

Put \(D_* =\max_j|d_j|\). In J24 the conditional center location has norm at most \(D_*\), and its conditional scale is at most \(1+D_*\). Thus
\(E_{q_d}\log(1+|a|/(1+D_*))\le C_s\).
The same estimate holds for the discrete law by the pointwise cell-density comparison used after J19. Compare this discrete law with the probability proportional to
\([1+|n-c|/(R(1+D_*))]^{-t}\), for any fixed \(t>3\). Its normalizing sum is comparable to \(R^3(1+D_*)^3\); the entropy inequality therefore gives

\[
3\log R-C_s\le H(i_1\mid v)
\le3\log R+3\log(1+D_*)+C_s.
\tag{J26a}
\]

The joint tail J7 bounds \(E_{\Pi_R}\log(1+D_*)\) uniformly. The same tail comparison makes the joint and relative entropies finite, so the exact entropy chain rule applies to the bijection \((i_1,i_2,i_3,i_4)\leftrightarrow(i_1,v)\). Consequently

\[
\boxed{
H(\Pi_R)=H(\pi_R)+3\log R+O_s(1).
}
\tag{J26b}
\]

Only the common-center entropy is paid. No \(9\log R\) asymptotic for the relative entropy, or \(12\log R\) asymptotic for the full joint entropy, is asserted. This is another precise separation between single/common-location regularity and the unresolved relative geometry.

## 6. Translation-score identities with arbitrary relative insertions

Let \(u_j=U(x_j)\), with radial coordinate \(u_{j,0}\) and spatial coordinates \(u_{j,a}\), \(a=1,2,3\). Write the first and second common-center logarithmic derivatives of \(F_d\) as

\[
S_a=-s\sum_{j=1}^4u_{j,a},
\qquad
M_{ab}=s\sum_{j=1}^4
\{u_{j,a}u_{j,b}-\delta_{ab}(1-u_{j,0})\}.
\tag{J27}
\]

These are bounded functions of the four spherical marks. Direct differentiation gives
\(\partial_aF_d/F_d=S_a\) and
\(\partial_{ab}F_d/F_d=S_aS_b+M_{ab}\).

For the continuous conditional density J19, integration by parts gives zero expectation for both expressions. For the original discrete conditional law, differentiate the Fourier expansion used in J16. Its main integral is independent of the fractional center; every nonzero mode is exponentially small. Uniformly in the complete relative tuple,

\[
\left|E(S_a\mid v)\right|
+\left|E(S_aS_b+M_{ab}\mid v)\right|
\le C_se^{-b_sR}.
\tag{J28}
\]

Every fixed higher derivative \(\partial^\beta F_d/F_d\) has an analogous bound. The polynomial factors from differentiating the reciprocal-lattice modes are absorbed into the exponential, uniformly in v by J14.

Consequently, for any bounded measurable relative test \(\psi(d_2,d_3,d_4)\), even one depending on R,

\[
\boxed{
\left|E_{\Pi_R}\psi\sum_ju_{j,a}\right|
\le C_se^{-b_sR}\|\psi\|_\infty,
}
\tag{J29}
\]

\[
\boxed{
\left|E_{\Pi_R}\psi
\left[
s\Big(\sum_ju_{j,a}\Big)\Big(\sum_ju_{j,b}\Big)
 +\sum_ju_{j,a}u_{j,b}
 -\delta_{ab}\sum_j(1-u_{j,0})
\right]\right|
\le C_se^{-b_sR}\|\psi\|_\infty.
}
\tag{J30}
\]

This is a relative-coordinate-localized translation Ward budget for the actual normalized fourth-defect law. Its error has already been paid conditionally before division by the total defect. The zero-error identities hold in every joint limit J20 for bounded continuous relative insertions, and conditionally under J19 for every d.

The same argument works for any nonnegative translation-invariant four-tensor in place of D. Permutation symmetry and fixed-pair positivity are not needed for J11--J30. In particular, the actual plus-pinned third-cumulant tensor discussed below has the identical conditional-center kernel.

A relative insertion \(\psi\) need not preserve fixed-pair matrix positivity. It is therefore incorrect to apply the original PSD angle inequalities inside an arbitrary such conditioning. These identities establish common translations, not the missing dilation or special-conformal identities in the relative law.

## 7. The prior absolute collision estimate and its exact remaining denominator

This section records the elementary comparison needed to distinguish the results above from the old separation lemma. It is not claimed as a new finite-Ising inequality.

Use the variance-one coefficients \(f=w/\sqrt V\), let
\(g_i=E_0[(\sum_jf_j\sigma_j)\sigma_i]\), and put \(\nu_i=f_i g_i\). GKS applied to the two spin products gives, with all repetitions retained,

\[
0\le D(i,j,k,l)
\le G_{ik}G_{jl}+G_{il}G_{jk}.
\tag{J31}
\]

The unnormalized fourth measure
\(\mathfrak M_R(i,j,k,l)=f_if_jf_kf_lD(i,j,k,l)\), of total mass \(B_R\), therefore has pair marginal

\[
\boxed{\sum_{k,l}\mathfrak M_R(i,j,k,l)\le2\nu_i\nu_j.}
\tag{J32}
\]

The already proved actual Poisson bound is
\(\nu_i\le C_sR^{-3}p((i-c)/R)\). Thus

\[
\mathfrak M_R\bigl(\min_{m<n}|x_m-x_n|\le\varepsilon\bigr)
\le C_s(\varepsilon+R^{-1})^3,
\tag{J33}
\]

including exact coincidences and the lattice correction. The normalized estimate remains

\[
\Pi_R\bigl(\min_{m<n}|x_m-x_n|\le\varepsilon\bigr)
\le\frac{C_s(\varepsilon+R^{-1})^3}{B_R}.
\tag{J34}
\]

This is the Poisson-profile version of the prior crossed-pair mechanism. If \(B_R\) has a positive lower bound along a family, it gives all-pair no-contact on that family. Without such a bound it is not a uniform normalized collision estimate.

After cell interpolation, the pair projections of \(\mathfrak M_R\) have a uniform density envelope proportional to \(p(x)p(y)\). Their limits are therefore absolutely continuous and give zero mass to the pair diagonal. The limit can be the zero measure. An absolute-continuity statement for \(\Pi_R\) does not follow by dropping \(B_R\) from J34.

## 8. Transferring the existing separated record scales to Poisson sources

The following input is adopted from the complete frozen manuscript `fourth-block-collision-separation.md`, not re-proved as a new record theorem. Define the Gaussian relative sum

\[
A_G(R)=\sum_{v_2,v_3,v_4}D(0,v_2,v_3,v_4)
e^{-\mathcal R(v)/(2R^2)},
\quad
\mathcal R(v)=\frac14\sum_{i<j}|v_i-v_j|^2.
\tag{J35}
\]

For every \(0<\gamma<59/12\), the original theorem supplies a closed set \(\mathcal E_\gamma\) of real widths such that

\[
\frac{A_G(t)}{A_G(R)}\le(t/R)^\gamma
\quad(R\in\mathcal E_\gamma,\ R_0\le t\le R),
\]

\[
\underline d_{\log}(\mathcal E_\gamma)
\ge\frac{59/12-\gamma}{9-\gamma}>0.
\tag{J36}
\]

These are its BC19 and BC28--BC31. The original critical growth inputs and their scope remain those of that source.

### 8.1 A relative-radius comparison for the full Poisson source

There is \(m_s>0\) with
\(p(x)\ge m_s e^{-|x|^2/2}\) for all x; one may take
\(m_s=e^{s-1/2}(2s)^{-s}\). Positivity of D and the Gaussian common-center sum consequently give

\[
K_R^{P}\ge c_sR^3A_G(R)
\tag{J37}
\]

uniformly in fractional center for sufficiently large R. The Gaussian center sum is uniformly comparable to \(R^3\), including its shifted lattice phases; this is part of the explicit BC16--BC17 computation.

For every relative tuple v, discrete Hölder and integer translation give

\[
Z_R(v,c)\le
\prod_{j=1}^4\left(\sum_n p((n-c+v_j)/R)^4\right)^{1/4}
=\sum_n p((n-c)/R)^4\le C_sR^3.
\tag{J38}
\]

If \(\mathcal R(v)\le\eta^2R^2\), then
\(e^{-\mathcal R(v)/(2(\eta R)^2)}\ge e^{-1/2}\). Equations J12, J37, and J38 prove

\[
\Pi_R^P\bigl(\mathcal R(v)/R^2\le\eta^2\bigr)
\le C_s\frac{A_G(\eta R)}{A_G(R)}
\le C_{s,\gamma}\eta^\gamma
\tag{J39}
\]

whenever \(R\in\mathcal E_\gamma\), \(0<\eta\le1\), and \(\eta R\ge R_0\). The entire Poisson tail and the true fourth normalizer remain in this comparison.

### 8.2 All six pair diagonals

The prior finite block-contraction theorem, BC2 and BC7--BC14, states for this same symmetric nonnegative fixed-pair-positive tensor and **any** spatial partition that

\[
\Pi_R(x_1,x_2\text{ in one cell})^3
\le\Pi_R(x_1,x_2,x_3,x_4\text{ in one cell}).
\tag{J40}
\]

Its proof is independent of Gaussian weights, so it applies directly to J2. Use the eight shifted partitions into cubes of side \(4\varepsilon R\) from that theorem. A pair at distance at most \(\varepsilon R\) lies in one cell of at least one partition. If all four points lie in one cell, then \(\mathcal R(v)/R^2\le72\varepsilon^2\). Apply J39, then J40, and take the finite union over partitions and pairs. The result is

\[
\boxed{
\Pi_R^P\bigl(\min_{m<n}|x_m-x_n|\le\varepsilon\bigr)
\le C_{s,\gamma}\varepsilon^{\gamma/3},
}
\tag{J41}
\]

uniformly in fractional center, for
\(R\in\mathcal E_\gamma\),
\(0<\varepsilon<1/\sqrt{72}\), and
\(\sqrt{72}\varepsilon R\ge R_0\).

Together with J7, every subsequence of these widths has a further joint weak limit with total probability one and zero mass on every pair diagonal. The open-set side of the portmanteau theorem, applied to the strict neighborhoods \(\min|x_m-x_n|<\varepsilon\), pays that last passage. This gives a Poisson-source joint law, with the conditional center description J20, on the **same previously proved** record set. It neither supplies new record density nor proves all-real-scale normalized separation.

### 8.3 A strict actual spherical pair-angle bound on those scales

For the symmetric fourth law define the original pair-angle mean

\[
\eta_R=E_{\Pi_R}U(x_1)\cdot U(x_2).
\tag{J42}
\]

The previously proved fixed-pair PSD contraction gives \(\eta_R\ge0\). The exact stereographic identity is

\[
|U(x)-U(y)|^2
=\frac{4|x-y|^2}{(1+|x|^2)(1+|y|^2)}.
\tag{J43}
\]

Choose a fixed L so that the two endpoint tails in J7 have total probability at most \(1/4\). Choose a fixed \(\varepsilon>0\) so that the right side of J41 is at most \(1/4\). For all sufficiently large \(R\in\mathcal E_\gamma\), the event
\(|x_1|,|x_2|\le L\), \(|x_1-x_2|>\varepsilon\)
then has probability at least \(1/2\). Equations J42--J43 give

\[
\boxed{
0\le\eta_R\le1-c_{s,\gamma},\qquad
c_{s,\gamma}=\frac{\varepsilon^2}{(1+L^2)^2}>0,
\quad R\in\mathcal E_\gamma\text{ sufficiently large}.
}
\tag{J44}
\]

This is an actual Poisson angular constraint beyond the universal upper bound one. It is a consequence of separated geometry on the inherited record scales, not a conclusion about every mesh or about the stationary selection threshold \(\Delta/(3s)\). It does not identify a quadrupole moment.

## 9. Transfer to the actual zero-strength pinned joint remainder

The companion [magnetic-localization-04.md](magnetic-localization-04.md), PC3/PC12 and PC19, supplies a new actual-model input for this continuation. For the same full Poisson profile, define

\[
H_i(j,k,l)
=-\kappa_3(\sigma_j,\sigma_k,\sigma_l\mid\sigma_i=+1)
=D(i,j,k,l)-2G_{ij}G_{ik}G_{il}\ge0,
\]

\[
P_R=\sum_{i,j,k,l}w_iw_jw_kw_lH_i(j,k,l),\qquad
g_i=(Gw)_i,\quad S_R=\sum_iw_i g_i^3,
\quad K_R=P_R+2S_R.
\tag{J45}
\]

The inherited equality and positivity in J45 are the original pinned-GHS identities. The new companion estimate is

\[
\boxed{
\frac{P_R}{K_R}\ge\frac12-C_sR^{-2/3},
\qquad \frac{P_R}{K_R}\ge\frac13
\quad\hbox{for all sufficiently large real }R,
}
\tag{J46}
\]

uniformly in fractional center. Its finite double-pin input is explicitly attributed there to frozen Phase 1, and the critical spatial estimate is the companion's addition. The ratio is unchanged by multiplying the source by any common positive scalar. No positive lower bound on \(K_R/V^2\) is assumed.

The actual ordered pinned joint law is

\[
\Pi_R^{\mathrm{pin}}(i,j,k,l)
=\frac{w_iw_jw_kw_lH_i(j,k,l)}{P_R}.
\tag{J47}
\]

Its first label is the pinned root; the other three are the conditional source occurrences. It is symmetric in the three leaves, not in all four labels. Since \(0\le H_i(j,k,l)\le D(i,j,k,l)\), the companion's PC24 and J46 give the pointwise comparison

\[
\boxed{\Pi_R^{\mathrm{pin}}\le3\Pi_R}
\tag{J48}
\]

at all sufficiently large R. Consequently J7--J10 hold for this pinned joint law with one extra factor three, including joint product-moment uniform integrability. Its joint limits are tight on all scales without a defect floor. The same comparison transfers J41 to the pinned joint on the inherited record set, so all six pair diagonals have zero mass in its record-scale limits as well.

There is also a direct conclusion which does not need J46. The tensor \(H_i(j,k,l)\) is nonnegative and covariant under simultaneous integer translations of its four indices. Replacing \(D(0,v)\) by \(H_0(v_2,v_3,v_4)\) in J11--J18 therefore gives exactly the same conditional common-center density \(q_d\), with the same uniform relative alias. In particular J20--J30, including the Dirichlet--Student description, center covariance lower bound, conditional entropy formula, and relative-tested translation Ward identities, apply directly whenever the pinned total is positive. J48 then pays their joint tail and compactness premises uniformly on the original Poisson family.

For any two leaves, the fixed-pair PSD statement is also available: in the actual plus-pinned graph the external field is nonnegative, so the inherited positive-field signed covariance monotonicity gives
\(-\kappa_3(Z,Z,\sigma_l\mid\sigma_i=+1)\ge0\).
Contracting the root and third leaf against w proves positivity of the two-leaf marginal matrix. Thus on the record scales the two-leaf spherical angle has the analogue

\[
0\le E_{\Pi_R^{\mathrm{pin}}}U(x_2)\cdot U(x_3)
\le1-c'_{s,\gamma}.
\tag{J49}
\]

The upper estimate uses J48, J7, and J43 exactly as before, with adjusted fixed cutoffs. A nonnegative lower bound for a root--leaf angular pair is not asserted. This pinned angle is a different statistic from the fully symmetric fourth angle in J42.

Finally \(H_i(i,k,l)=0\), and likewise when either of the other leaves equals the pinned root, because the corresponding conditional observable is constant. This exact exclusion of repeated root labels does not by itself exclude a shrinking physical root--leaf distance. The latter uses the record estimate above; it is not upgraded to all scales by the microscopic identity.

All statements in this section concern the zero-strength pinned fourth/third-cumulant joint measure J47. They do not identify it with a finite-strength pin allocation or with the covariance-transported inverse remainder.

### 9.1 Stronger inherited growth makes the two complete joint laws equivalent

This subsection uses an additional, stronger prior input. The frozen Gaussian Binder-growth theorem, after the actual profile transfer proved in [normalization-06.md](normalization-06.md) and adopted as PC51 in [magnetic-localization-04.md](magnetic-localization-04.md), gives for this same full Poisson family

\[
\boxed{R^{3/4}\log(2+R)B_R\longrightarrow\infty,
\qquad B_R=K_R/V_R^2.}
\tag{J50}
\]

The profile-transfer theorem retains all sufficiently large real scales and uniform fractional-center comparisons. This is not a consequence of the two-point infrared estimate or of J46 alone. The original Gaussian growth theorem and its migration between profiles remain credited to those sources; the deductions here begin with J50.

The already established Poisson maximal-influence bound gives

\[
\frac{S_R}{V_R^2}
\le\frac{\sup_i g_i^2}{V_R}\le\frac{C_s}{R}.
\]

The first inequality is simply
\(\sum_iw_i g_i^3\le(\sup_i g_i^2)\sum_iw_i g_i
=(\sup_i g_i^2)V_R\). Thus the actual mass ratio satisfies the companion's PC52 estimate

\[
\boxed{
\delta_R:=\frac{2S_R}{K_R}
\le\frac{C_s}{R B_R}
=o\!\left(R^{-1/4}\log(2+R)\right)\longrightarrow0,
\qquad \frac{P_R}{K_R}=1-\delta_R.
}
\tag{J51}
\]

This rate is unchanged under any common positive source amplitude. It does not require \(B_R\) itself to have a positive lower limit.

Define the positive ordered regression probability, with its first mark distinguished, by

\[
\mathsf G_R(i,j,k,l)
=\frac{w_iw_jw_kw_lG_{ij}G_{ik}G_{il}}{S_R}.
\tag{J52}
\]

Its total mass is one because summing the three leaves gives \(\sum_iw_i g_i^3=S_R\). The tensor identity in J45 gives the exact probability mixture, also recorded as PC53 in the companion:

\[
\boxed{
\Pi_R=(1-\delta_R)\Pi_R^{\mathrm{pin}}+\delta_R\mathsf G_R.
}
\tag{J53}
\]

Use \(d_{\mathrm{TV}}(\mu,\nu)=\sup_A|\mu(A)-\nu(A)|\). Then

\[
\boxed{
d_{\mathrm{TV}}(\Pi_R^{\mathrm{pin}},\Pi_R)\le\delta_R,
\quad
|E_{\Pi_R^{\mathrm{pin}}}F_R-E_{\Pi_R}F_R|
\le2\delta_R\|F_R\|_\infty.
}
\tag{J54}
\]

The test \(F_R\) may be any bounded function of the complete ordered tuple and may depend on R. In particular it includes every bounded relative-position test, spherical-angle test, quadrupole test, or their products. It is not restricted to a single marked marginal. Neither a current law nor a finite-strength pin allocation replaces the endpoint space in this formula.

Pushforward under physical rescaling and under the relative-coordinate map cannot increase total variation. Consequently, along every sequence of real scales tending to infinity, convergence of either complete joint law implies convergence of the other to the **same** limit. The two families have exactly the same joint subsequential limits. Their relative-coordinate probabilities in J20 likewise share their subsequential limits, rather than merely sharing the same conditional common-center kernel.

Let \(\tau\) be any permutation of the four occurrence labels. Since \(\tau_*\Pi_R=\Pi_R\),

\[
\boxed{
d_{\mathrm{TV}}(\tau_*\Pi_R^{\mathrm{pin}},\Pi_R^{\mathrm{pin}})
\le2\delta_R\longrightarrow0.
}
\tag{J55}
\]

Thus the distinction between the pinned root and the leaves disappears in every limiting marked law. At finite R the pinned law still has a distinguished root and is not asserted to be fully permutation invariant.

For example, because the symmetric fourth law has the common pair mean \(\eta_R\), J54 yields for every pair \(m\ne n\), including a root--leaf pair,

\[
\boxed{
\left|E_{\Pi_R^{\mathrm{pin}}}U(x_m)\cdot U(x_n)-\eta_R\right|
\le2\delta_R.
}
\tag{J56}
\]

It follows that these finite-R pinned pair means are at least \(-2\delta_R\). On the existing record set they are at most
\(1-c_{s,\gamma}+2\delta_R\), hence at most \(1-c_{s,\gamma}/2\) eventually. This does **not** prove finite-R root--leaf PSD or a finite-R nonnegative root--leaf angle. Its nonnegativity in a limit follows from J56 and the original symmetric PSD theorem. Equivalence holds at all scales; the separated-support and strict upper-angle assertions keep their record-set restriction.

The comparison also extends to the subcritical moment range already paid by the joint tails. Suppose

\[
|F_R(x_1,\ldots,x_4)|
\le C\prod_{j=1}^4(1+|x_j|)^{q_j},
\qquad 0\le q_j<2\alpha.
\]

Choose \(r>1\) with \(r q_j<2\alpha\) for every j. Equations J8 and J48 bound the r-th moments uniformly under both probabilities. Applying Hölder to the signed measure difference, whose total variation mass is at most \(2\delta_R\), gives

\[
\boxed{
|E_{\Pi_R^{\mathrm{pin}}}F_R-E_{\Pi_R}F_R|
\le C_{s,q,r}\delta_R^{1-1/r}\longrightarrow0.
}
\tag{J57}
\]

One way to see the inequality is to dominate the absolute measure difference by
\(\Pi_R^{\mathrm{pin}}+\Pi_R\); its Radon--Nikodym density lies between zero and one and has integral at most \(2\delta_R\). This proves the displayed Hölder bound without requiring any moment estimate for the regression probability \(\mathsf G_R\). The same argument applies to products of pole singularities of order below \(2\alpha\) in each coordinate, by J10 and its uniform-integrability conclusion. No assertion is made at the threshold exponent or about entropy differences, for which total variation alone is insufficient.

The total fourth amplitude can still vanish under J50. The conclusion is that its normalized pinned and symmetric geometries have the same limits, not that either gives a nonzero unnormalized limiting cumulant.

## 10. Limits of the conclusions and the next comparison

The multi-mark tail and pole estimates hold on all real scales with no defect floor. The explicit conditional common-center kernel also holds on all scales, with a relative lattice error that remains harmless when the defect vanishes. The all-pair interior no-contact theorem and strict angular upper bound have the stated record-set restriction. The old elementary absolute collision bound has its separate \(B_R^{-1}\) factor.

These distinctions matter. A spread single-mark law is compatible with four occurrences moving together, as already noted in magnetic-localization-03's independent-spin scope example. In the disintegration J20 that possibility is exactly a relative law supported at \(d_2=d_3=d_4=0\); the common-center density is then proportional to \(p(a)^4\). The new conditional width and translation Ward identities alone do not eliminate such relative support. This is a limitation of the deductions, not a proof that the specified critical model has that behavior.

Nor does selected separation supply the missing amplitude. The normalized Poisson law can have a fully separated subsequential limit while \(B_R\) tends to zero on those widths. The immediate analytic task remains a lower bound for an actual current or conditional response on one of the fixed separated macroscopic source regions supplied by J41. The present work makes their location record, tail payments, and common-translation geometry explicit; it does not replace that lower response with geometric nonemptiness.

## 11. Source ledger

* [magnetic-localization-03.md](magnetic-localization-03.md), read in full: the original Poisson normalized single-mark Harnack, density, norm-tail comparison ML34--ML38, and the distinction between single marks and relative positions. J7--J30 develop the joint tail and conditional-center consequences.
* [magnetic-localization-04.md](magnetic-localization-04.md), read in full after its companion author draft was completed, PC3/PC12, PC19, and PC24: the uniform actual Poisson pinned fraction J46 and its pointwise joint consequence. These are adopted inputs to Section 9; the positive conditional-center geometry and joint-tail consequences are then proved by the displayed arguments here. The finite-strength statements PC4--PC5 and PC39--PC46 have their separate probability objects and are not substituted for J47.
* [normalization-06.md](normalization-06.md), its inherited-Binder-growth profile-transfer subsection, and [magnetic-localization-04.md](magnetic-localization-04.md), PC51--PC53: the additional actual Poisson growth input J50, vanishing rooted fraction, and exact probability-mixture comparison adopted in Section 9.1. The frozen Gaussian growth is an older theorem; its profile transfer and the resulting complete-joint-law equivalence are distinguished. J54--J57 explicitly derive equality of subsequential geometries, restored limiting permutation symmetry, and bounded/subcritical-moment comparisons from those inputs.
* [symmetry-03.md](symmetry-03.md): the original fourth pair PSD/Markov structure and its universal angular trace bounds. J44 adds only the stated record-scale strict upper bound.
* [symmetry-04.md](symmetry-04.md) and [symmetry-05.md](symmetry-05.md): the exact positive Poisson dilation mixture, fixed-center alias methods, and the distinct spatial jump-production budget. A source mark and a translation jump remain different variables.
* [Frozen Phase 1 unit 3.3.2, fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), blob `0737ca3d32e3fbb2078b86e61830b2560bdb92c7`: the adopted fixed-pair fourth-form and positive-source norm inputs, whose original proof was read in the preceding provenance continuation. The finite mixed-source algebra used here is written explicitly in J3--J5.
* [Frozen Phase 1 unit 3.3.2, complete-source-separation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/complete-source-separation.md), read in full, blob `88943b1c8af6720db554adff6dc7441f037b48b7`: the existing crossed-pair mechanism, complete Taylor extensions, and CS25's normalized four-point collision bound. The much broader complete-surplus construction is not re-proved or claimed by this note.
* [Frozen Phase 1 unit 3.3.3, fourth-block-collision-separation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fourth-block-collision-separation.md), read in full, published blob `69b2d6aa2cc34ae6d0581ffad514faed5881eb8b`: BC2/BC7--BC14 fixed-pair block contraction, BC16--BC19 relative Gaussian comparison, and BC28--BC31 record family with its proved density. J37--J44 transfer these existing inputs to the complete Poisson source and its angle.
* [Frozen Phase 1 unit 3.3.2, normalized-fourth-macroscopic-spread.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/normalized-fourth-macroscopic-spread.md), read in full, blob `8e7b30a201b60e074f42aa5628c495d289e46b01`: the earlier off-full-diagonal conclusion and its explicit distinction from complete pair separation. This prevents counting that older geometric mechanism as new.

All calculations in this manuscript are analytic. No numerical experiment or fresh independent audit is used.
