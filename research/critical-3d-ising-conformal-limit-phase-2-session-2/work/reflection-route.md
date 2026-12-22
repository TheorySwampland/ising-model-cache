# Finite mirrors, planar spectral cutoffs, and the fixed-mollifier angular gap

Research date: 2026-10-27. Exploration note; no independent review or proof-assistant verification is claimed. This note addresses the OS/rotation component, not the full fixed-normalization Ising proposition.

## 1. Result and change from the frozen frontier

There is a usable way to combine the finite-mirror mechanism highlighted by RP1 with the Ising moment bounds. It does **not** require RP1's global `L1 + L2^2` exponential-source bound. The chain/cutoff argument already available in the frozen source supplies the appropriate replacement for a bounded field insertion.

The new reduction in this note is:

1. A direct two-mirror spectral-measure comparison proves `H_i >= |P_j|` on the **entire polynomial OS Hilbert space**. It uses finite continuous moments, stationarity, and coordinate/diagonal reflection positivity. It does not use a one-field approximation, continuous rotations, or an exponential-source estimate.
2. For a rotation in the `(i,j)` plane, the cutoff proof needs complex translations only in that plane. All other transverse translations can be kept real. Consequently the full round-cone premise in the frozen `spectral-cutoff-rotation.md` can be replaced by these plane-wise inequalities.
3. The logarithmic chain moment estimate gives, for an already supplied regular Ising-type hierarchy,

   \[
   |s_{2k+2}(R_{\alpha+ib}x)|
       \le C_x(1+|b|)e^{3|b|}.
   \tag{PR1}
   \]

   The exponent is independent of `k`. Cubic quarter-turn symmetry eliminates every nonconstant angular Fourier mode because `3 < 4`.
4. Contact reconstruction and moment continuity then make the original **fixed** Gaussian-mollified four-point angular function constant on `C*`. No mollifier width is varied with the angular parameter.

This supplies a smaller-premise analytic theorem and a direct transfer route from the frozen tangent inputs. It is not a new construction of the required pure-power full lattice limit. The frozen source already has a rotation theorem under the stronger full round-cone premise; the present advance is removal of that premise, with a short direct finite-mirror proof of the exact planar input and an explicit fixed-mollifier conclusion.

### Frozen sources and provenance

All Ising predecessor references below mean repository `TheorySwampland/ising-model` at commit `ad44e35149b82033b1705c47aabe30227b469c73`, read only:

* [Higher-point analyticity](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/higher-point-analyticity.md), especially the final fixed-Gaussian angular discussion.
* [Coordinate cone](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/polynomial-coordinate-cone.md). Its longer Yukawa/delayed-Cauchy proof already obtains the polynomial coordinate cone; Section 2 below gives a different direct proof of the needed plane-wise statement.
* [Logarithmic chain insertions](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/logarithmic-chain-insertions.md), Sections 2--5 and 7: canonical self-adjoint point insertion, chain moments, contact reduction.
* [Spectral-cutoff rotation](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/spectral-cutoff-rotation.md), Sections 2--7: real-vector tails, cutoff limits, exact Gram identity, and the two-middle-insertion method. This note specializes its domains and rederives the angular estimate without a round cone.
* [Arbitrary tangent covariance](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/arbitrary-tangent-covariance.md): the inherited radial covariance/contact decomposition and Coulomb outer bound.

The short spectral-measure comparison is prompted by the proposition `H >= |P|` in [RPM1.tex](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/af96f9c5ec6d05a5c8f251256d87970d73b7f25a/RP%20O(d)%20trick%20(RP1)/RPM1.tex), pinned at `af96f9c5ec6d05a5c8f251256d87970d73b7f25a`. That manuscript is explicitly unvetted. Its theorem is not used as an established black box: the finite-mirror lemma needed here is written out below. No claim of literature novelty is made.

## 2. A direct full-polynomial planar wedge lemma

### 2.1 Hypotheses and OS operators

Let `Phi` be a stationary real random distribution with finite continuous moments of every order. Choose coordinates `(t,x,y)`, where `y` contains the untouched coordinates. Suppose the law is invariant and polynomial-reflection-positive for

\[
\theta_0(t,x,y)=(-t,x,y),\qquad
\theta_+(t,x,y)=(-x,-t,y).
\tag{PR2}
\]

The second mirror is `t+x=0`. Test functions in the polynomial algebra have compact supports strictly inside the corresponding positive half-space. Denote the antilinear reflected action on observables by `J_0,J_+`.

Construct the coordinate-time OS Hilbert space `H_0`. Positive time translations are self-adjoint contractions, and all real spatial translations are commuting unitaries. For completeness, for a positive-time polynomial `A`, reflected Cauchy--Schwarz gives

\[
\|\tau_{s e_t}A\|_{\rm OS}^2
  \le \|A\|_{\rm OS}\,\|\tau_{2s e_t}A\|_{\rm OS},
\qquad
\|\tau_{r e_t}A\|_{\rm OS}\le\|A\|_{L^2(\mu)}.
\tag{PR3}
\]

Dyadic iteration proves contractivity and descent of null vectors. Moment continuity proves strong continuity on the dense polynomial domain, hence on the completion. The joint spectral theorem therefore supplies commuting self-adjoint operators `H >= 0`, `P` with

\[
T(s,r)=e^{-sH+irP}\qquad(s\ge0,r\in\mathbb R).
\tag{PR4}
\]

This is the same OS Hilbert space for every polynomial degree. No restriction to the linear-field subspace is made. The diagonal OS space is constructed separately in the same way; no unitary identification between the two spaces is assumed.

### 2.2 Two representations of one actual correlation

Fix an arbitrary compact-test polynomial `A`. Translate it sufficiently far forward in the coordinate time direction that all of its supports lie in `t>|x|`. This operation multiplies its coordinate spectral measure by the strictly positive weight `exp(-2bE)` and hence does not change its spectral support.

Now `A` and `B=J_+J_0 A` both have support in `t+x>0`. For `s>0` and `s+r>0`, the **same** correlation has two representations:

\[
\begin{aligned}
F(s,r)
 &=\mathbb E[(J_0A)\tau_{(s,r,0)}A]
   =\int e^{-Es+ipr}\,d\mu_A(E,p),\\
 &=\mathbb E[(J_+B)\tau_{(s,r,0)}A]
   =\int e^{-\alpha(s+r)+i\beta(s-r)}\,d\nu_A(\alpha,\beta).
\end{aligned}
\tag{PR5}
\]

Here `mu_A` is a finite **positive** measure on `E>=0`; `nu_A` is a finite complex measure with `alpha>=0` and

\[
\|\nu_A\|_{\rm TV}
 \le \|B\|_{{\rm OS},+}\|A\|_{{\rm OS},+}<\infty.
\tag{PR6}
\]

The factors `1/sqrt(2)` in orthonormal diagonal coordinates are absorbed into `alpha,beta`. Their precise values do not affect the support argument. Formula (PR5) is a comparison of matrix elements in two spaces, not an assertion that their generators coincide.

### 2.3 Laplace tests force the cone

Put `v=s+r`, `u=s-r` and restrict to `u,v>0`. For any complex `h in L1(0,infinity)`, integrate (PR5) against `h(v) conjugate(h(u))`. Absolute integrability follows from finiteness of the measures and `E,alpha>=0`. With

\[
\mathcal Lh(z)=\int_0^\infty e^{-zs}h(s)\,ds,
\]

one obtains

\[
\int\left|\mathcal Lh\!\left(\frac{E-ip}{2}\right)\right|^2
       d\mu_A(E,p)
 =\int \mathcal Lh(\alpha)\overline{\mathcal Lh(i\beta)}\,
       d\nu_A(\alpha,\beta).
\tag{PR7}
\]

In particular the left side is nonnegative and at most

\[
\|\nu_A\|_{\rm TV}
 \sup_{\alpha\ge0}|\mathcal Lh(\alpha)|
 \sup_{\beta\in\mathbb R}|\mathcal Lh(i\beta)|.
\tag{PR8}
\]

Choose `h(s)=s^(i lambda) exp(-epsilon s)`, with `epsilon>0`, `lambda` real. Then

\[
\mathcal Lh(z)=\Gamma(1+i\lambda)(\epsilon+z)^{-1-i\lambda}.
\tag{PR9}
\]

The principal argument is legitimate because `Re(epsilon+z)>0`. Dividing (PR8) by `|Gamma(1+i lambda)|^2 epsilon^(-2)` gives

\[
\int
 \frac{\epsilon^2}{|\epsilon+(E-ip)/2|^2}
 e^{2\lambda\arg(\epsilon+(E-ip)/2)}\,d\mu_A
 \le \|\nu_A\|_{\rm TV}e^{\pi|\lambda|/2}.
\tag{PR10}
\]

If the positive measure `mu_A` charged an open set on which the argument exceeded `pi/4+eta`, the left side would grow at least as `exp((pi/2+2eta)lambda)` as `lambda -> +infinity`; a negative violation is excluded by `lambda -> -infinity`. Restricting to a compact positive-mass subset also bounds the prefactor below. Consequently

\[
\left|\arg\left(\epsilon+\frac{E-ip}{2}\right)\right|
 \le\frac\pi4\quad\mu_A\text{-a.e.},
\qquad E+2\epsilon\ge|p|.
\tag{PR11}
\]

Take a countable sequence `epsilon -> 0`. Remove the preliminary forward translation, whose spectral weight was everywhere positive. Every compact positive-time polynomial has zero spectral mass in `E<|p|`. Density implies that the corresponding joint spectral projection vanishes on the **whole** coordinate OS Hilbert space:

\[
\boxed{H\ge |P|.}
\tag{PR12}
\]

Only one of the two diagonal mirrors was needed in this proof. The available cubic family supplies this argument for every coordinate plane and both choices of time coordinate.

### 2.4 The exact complex domain supplied

Let `P_y` denote the untouched commuting spatial generators. For real `v` define the combined spectral multiplier

\[
Q(z_0,z_1;v)=e^{-z_0H+iz_1P+i v\cdot P_y},
\qquad q(z)=\Re z_0-|\Im z_1|>0.
\tag{PR13}
\]

It is a contraction and locally norm-holomorphic in the **two** complex variables `z_0,z_1`. The real vector `v` is a parameter. No claim that `Q` is bounded when an arbitrary vector of transverse coordinates is complexified is needed. The construction therefore does not replace `max |p_j|` by `sqrt(sum p_j^2)` by fiat.

## 3. Hierarchy assumptions and the usable chain input

The subsequent theorem applies to an already supplied regular scalar hierarchy `s_n` in three dimensions. Assume:

* symmetric, translation-invariant, spin-flip-symmetric continuous moment forms;
* continuous densities at distinct points, cubic symmetry, and polynomial OS positivity;
* nonnegative Wick majorants

  \[
  0\le s_{2m}(x_1,\ldots,x_{2m})
   \le\sum_{\pi\in\mathcal P_2(2m)}
          \prod_{\{a,b\}\in\pi} C_0(x_a-x_b);
  \tag{PR14}
  \]

* `C_0` radial, nonincreasing, locally integrable, with

  \[
  A_0=\int_0^1 r^2C_0(r)\,dr<\infty,
  \qquad C_0(r)\le A_\infty/r\quad(r\ge1);
  \tag{PR15}
  \]

* the coordinate/diagonal OS structures needed in Section 2, either directly from a random law, or transferred from that law by the contact normal-order unitary described in Section 7.

These are model-specific **supplied hierarchy** hypotheses; they do not assert that the full limit at the target pure-power normalization exists.

Radial monotonicity need not be an independent model estimate once radiality and the stated OS/separated-continuity inputs are supplied. The single-point OS vector at height `r/2>0` is the limit of compact mollifiers, since its reflected norm samples the covariance at separation `r`, away from contact. If this vector is `v_r`, then

\[
C_0(r+s)=\langle v_r,e^{-sH}v_r\rangle
\qquad(s\ge0).
\]

The spectral theorem with `H>=0` makes this nonincreasing in `s`. Vary `r>0` and use radiality. Thus the monotonicity used in the chain bound is already forced by the inherited radial covariance and OS data.

Let `A_t` be the canonical self-adjoint insertion from the frozen chain construction. On a positive-time smooth polynomial its raw action is insertion of one field at `t e_0/2`, followed by translation of that polynomial by `t e_0`. It is not assumed bounded. The construction uses OS symmetry, the positive chain Wick majorants and entire analytic vectors, and does not use any round cone.

For a real positive-time `k`-point vector `v(y)`, whose point separations and time margins are at least `rho>0`, the chain estimate reads

\[
\|A_t^N v(y)\|^2
 \le D_{k,\rho}(1+N)^{2k}
       [B(t)\log(e+N)]^N,\qquad 0<t\le1,
\tag{PR16}
\]

uniformly over such point families; their diameters need not be bounded. One can take

\[
1\le B(t)\le B_* (1+t^{-3}).
\tag{PR17}
\]

The concrete estimate behind this is the row sum of the `2N` equally spaced insertion points:

\[
2\sum_{j=1}^{2N}C_0(jt/2)
 \le96A_0t^{-3}+4A_\infty t^{-1}H_{2N}.
\tag{PR18}
\]

For `r<=1`, radial monotonicity gives `C_0(r)<=3A_0 r^(-3)`; this is only a pointwise comparison, not an assertion that `r^(-3)` is integrable. The finitely many endpoint factors cost a fixed polynomial in `N`. Repeatedly pairing one chain vertex and summing its possible partner bounds the remaining hafnian by a power of the maximum row sum. This gives (PR16).

For clarity, the exact analytic hypothesis needed after Section 2 is **the existence of these canonical point operators and (PR16)** with some `B(t)=O(t^(-kappa))`, `kappa<4`. Radial local integrability in three dimensions plus the Coulomb tail supply `kappa=3` through (PR18). Thus (PR16), rather than a global Gaussian source domination, is the economical interface.

Spectral Markov with `N=floor(exp(R^2/(16 B(t))))` gives constants `q_0,c>0` uniform in `t` and in the stated real endpoint family such that

\[
\boxed{\|A_t1_{\{|A_t|>R\}}v(y)\|
 \le\sqrt{B(t)}\exp[-c\exp(R^2/(16B(t)))]}
\tag{PR19}
\]

whenever `R^2/B(t)>=q_0`. For example, insert (PR16) in
`||A_t 1_(|A_t|>R) v||^2 <= R^(-2N)||A_t^(N+1)v||^2`; the fixed polynomial in `N` is absorbed by a fixed geometric factor for all sufficiently large `R^2/B(t)`. This is a **real point-vector** tail bound, not an operator-norm bound and not a tail assertion for arbitrarily moving complex vectors.

## 4. Ordered planar tubes without a round cone

Fix the rotation plane `(t,x)`. Keep every remaining point coordinate `y_l` real. Introduce

\[
A_{t,R}=A_t1_{[-R,R]}(A_t),\qquad \|A_{t,R}\|\le R.
\tag{PR20}
\]

For consecutive planar gaps `zeta_l in C^2` and fixed real transverse gaps `v_l`, define

\[
F_{n,t,R}(\zeta;v)=
 \langle\Omega,A_{t,R}Q(\zeta_1-t e_0;v_1)A_{t,R}
 \cdots Q(\zeta_{n-1}-t e_0;v_{n-1})A_{t,R}\Omega\rangle.
\tag{PR21}
\]

It is holomorphic on the connected planar ordered domain `q(zeta_l)>t` and bounded there by `R^n`. Similarly the cutoff point-cluster vectors are

\[
V_{k,t,R}(z;y)=Q(z_1-t e_0/2;y_1)A_{t,R}
 \prod_{l=1}^{k-1}
 [Q(z_{l+1}-z_l-t e_0;y_{l+1}-y_l)A_{t,R}]\Omega.
\tag{PR22}
\]

Their norm is at most `R^k` where `q(z_1)>t/2` and `q(z_(l+1)-z_l)>t`.

On real planar cubes with strict positive time gaps, successive untruncated insertions act on genuine real point clusters. Telescope from right to left. Every cutoff error then acts on such a real point vector, while all factors to its left are bounded cutoffs or contractions. Equation (PR19) gives

\[
|F_{n,t,2R}-F_{n,t,R}|
 \le C R^n\exp[-c\exp(R^2/(16B(t)))],
\tag{PR23}
\]

and the same estimate in Hilbert norm for (PR22), with a possibly different fixed power of `R`.

An elementary two-constants lemma propagates this real-cube smallness to every complex compact inside the planar domain: if `f` is holomorphic and bounded by `M`, and is bounded by `m` on a real cube, then on each connected interior compact its bound is `M(m/M)^theta`, with `theta>0` depending on the domain and compact. Apply the one-variable maximum principle in rectangles in each complex coordinate, then propagate by overlapping balls. This argument works in `C^(2(n-1))`; there is no unused third complex spatial coordinate in it.

Along `R_j=2^j R_0`, (PR23) remains summable after every fixed positive power. Thus the cutoffs converge locally normally to scalar moments and Hilbert-valued point-cluster functions. Real-cube identification and holomorphic uniqueness make the limits independent of `t`; letting `t` decrease gives the complete **planar** ordered domain

\[
q(\zeta_l)>0,
\qquad q(z_1)>0,\quad q(z_{l+1}-z_l)>0.
\tag{PR24}
\]

This is all that a coordinate-plane complex rotation will use. We have not asserted that an unbounded product is everywhere defined, or that spectral cutoffs preserve a heat-sandwich identity.

At common `t,R`, multiply two expressions (PR22) and use
`Q(z;v)^*=Q(-theta_0 conjugate(z);-v)`.
Taking the established scalar and vector limits gives the exact Gram identity

\[
\langle V_k(w),V_k(z)\rangle
 =s_{2k}(\theta_0\bar w_k,\ldots,\theta_0\bar w_1,z_1,\ldots,z_k).
\tag{PR25}
\]

Here `w,z` denote the full tuples, whose uncomplexified `y` coordinates remain real. The central planar margin is at least `q(w_1)+q(z_1)>0`. There is no remaining heat slack.

## 5. A degree-independent angular bound

Write `R_u` for rotation in the chosen `(t,x)` plane, acting trivially on `y`. For a real displacement `d` with `d^0>0`,

\[
q(R_{ib}d)=d^0e^{-|b|},
\qquad \theta_0\overline{R_{ib}d}=R_{ib}\theta_0d.
\tag{PR26}
\]

Only the `x` component acquires imaginary spatial displacement, so (PR13) pays exactly this transformation.

Assume inductively that the order-`2k` moment is invariant under real rotations in this plane. For a real positive-time cluster `y`, (PR25), (PR26), and holomorphic uniqueness give

\[
\|V_k(R_{ib}y)\|=\|V_k(y)\|.
\tag{PR27}
\]

Indeed the reflected `2k`-tuple has a planar ordered continuation throughout the appropriate vertical angular strip. Its real-rotation values are constant by the induction hypothesis. For a small real angular part, first replace `y` by its real-rotated tuple; its norm stays uniformly bounded on a compact subchart. This argument assumes rotations only at order `2k`, not at order `2k+2`.

Take `2k+2` real points in strict time order. Cut in the gaps before and after the middle two points. The `k` points on each outside form endpoint clusters `Y_L,Y_R`; the three intervening displacements are `d_1,d_2,d_3`, all with positive time component. The middle-cutoff expression is

\[
\begin{split}
G_{t,R}(u)=\big\langle V_k(R_{-\bar u}Y_L),\;
 &Q(R_ud_1-t e_0/2)A_{t,R}
 Q(R_ud_2-t e_0)A_{t,R}\\
 &Q(R_ud_3-t e_0/2)V_k(R_uY_R)\big\rangle.
\end{split}
\tag{PR28}
\]

The untouched real coordinates in each `Q` are understood as in (PR13). The left vector has parameter **`-conjugate(u)`**, because
`theta_0 conjugate(R_(-conjugate(u))Y_L)=R_u theta_0Y_L`.
Thus (PR28) is holomorphic and rotates the actual cut locations together with the fields.

Choose a real angular interval `|Re u|<a_*` on which all real projected gaps and endpoint margins exceed `gamma>0`. For a target height `B>=0`, set

\[
T=B+1,\qquad t=\min(1/2,\gamma/4)e^{-T}.
\tag{PR29}
\]

All three connectors in (PR28) are contractions on the rectangle
`|Re u|<=a_*`, `0<=Im u<=T`. The endpoints are uniformly bounded by (PR27). Therefore

\[
|G_{t,2R}-G_{t,R}|\le C_xR^2
\tag{PR30}
\]

on that rectangle. On its real bottom edge, absorb the two outside real connectors into the endpoint point clusters. Their margins and separations stay uniformly positive as `t` decreases. Changing the two middle cutoffs one at a time and using (PR19) yields

\[
|G_{t,2R}-G_{t,R}|
 \le C_xR^2\exp[-c\exp(R^2/(16B(t)))].
\tag{PR31}
\]

This step does not apply a tail estimate to a complexly rotated endpoint.

At height `iB`, the harmonic measure of the real edge has the lower bound

\[
\vartheta_B\ge c_{a_*}e^{-\lambda B},
\qquad \lambda=\pi/(2a_*).
\tag{PR32}
\]

For example use the harmonic minorant
`cos(lambda Re u) sinh(lambda(T-Im u))/sinh(lambda T)`.
Choose `R_j^2=K_xB(t)4^j` with fixed sufficiently large `K_x`. The two-constants estimate gives

\[
|G_{t,R_{j+1}}(iB)-G_{t,R_j}(iB)|
 \le C_x B(t)4^j\exp[-\vartheta_B e^{4^j}].
\tag{PR33}
\]

The elementary sum

\[
1+\sum_{j\ge0}4^j e^{-\vartheta e^{4^j}}
 \le C(1+\log(1/\vartheta)),\qquad0<\vartheta\le1,
\tag{PR34}
\]

follows by splitting at `4^j` of order `1+log(1/vartheta)`. Together with the first-cutoff bound this proves the useful general estimate

\[
\boxed{|s_{2k+2}(R_{iB}x)|
       \le C_x(1+B)B(c_xe^{-(B+1)}) .}
\tag{PR35}
\]

The cutoff limit is the actual moment: on a real interval (PR19) identifies it, and local normal convergence plus the planar ordered continuation identifies it throughout the rectangle. The lower rectangle gives the same bound for negative `B`.

If `B(t)=O(t^(-kappa))`, (PR35) is `O((1+B)e^(kappa B))`. The available three-dimensional bound (PR17) gives (PR1) with `kappa=3`. No constant in the exponential depends on `k`; the improvement over multiplying `2k+2` insertion bounds comes from putting all but two fields into the lower-order endpoint norms.

## 6. Gluing angles and killing the cubic modes

For a generic real configuration, every planar pair displacement is nonzero and no two planar pair displacements are perpendicular. These conditions exclude finitely many proper algebraic subsets. At each real angle at least one of the two coordinate time projections strictly orders all points: ties for both projections would give a perpendicular pair of displacements.

Use the corresponding coordinate OS space on each angular interval. Section 2 applies to both choices of time coordinate. Equation (PR26) continues every strictly ordered chart to its full vertical strip. Overlaps contain real intervals on which both charts equal the original moment. Holomorphic uniqueness glues them to a single entire function `h_x(u)`.

Cubic symmetry makes `h_x` periodic with period `pi/2`. A finite cover of the real angular circle and (PR35) give

\[
\sup_{\alpha\in\mathbb R}|h_x(\alpha+ib)|
  \le C_x(1+|b|)e^{3|b|}.
\tag{PR36}
\]

For its Fourier coefficient at frequency `4l`, shift the contour to height `b`. Its absolute value is at most
`C_x(1+|b|)exp(3|b|+4l b)`.
Let `b` tend to the sign opposite `l`. Every coefficient with `l!=0` vanishes. Hence `h_x` is constant.

Begin the induction with the supplied radial covariance `s_2=C_0`. Odd moments vanish. Separated continuity extends the result from generic configurations to every distinct-point configuration. Perform the argument in all three coordinate planes. These rotations generate `SO(3)`, and the inherited coordinate reflections give `O(3)`.

**Planar chain rotation theorem.** Under the supplied hierarchy hypotheses of Section 3, coordinate/diagonal polynomial reflection positivity and the chain input (PR16) with `B(t)=O(t^(-kappa))`, `kappa<4`, force rotations of every separated moment. Full round-cone spectral support is not an additional premise. The Ising-type radial local-integrability/Coulomb bound gives the admissible exponent `kappa=3`.

## 7. Contact terms and the exact fixed-Gaussian observable

Suppose the full supplied law has covariance

\[
C=c\delta_0+C_0(x)\,dx
\tag{PR37}
\]

and the frozen Gaussian partial-contact expansion: its full moments are sums over disjoint contact pairs of `c delta_(ab)` times the regular moment in the unmatched labels. The same frozen contact reduction gives, for strict positive-half-space polynomials,

\[
\langle P,Q\rangle_0
 =\langle W_cP,W_cQ\rangle_{\rm full},
\qquad
W_c=\exp\!\left[-\frac c2\sum_{a,b}
          \left(\int f_af_b\right)\partial_a\partial_b\right].
\tag{PR38}
\]

This triangular polynomial map is invertible. Cross-reflection contacts vanish because the two supports lie strictly in opposite half-spaces. It intertwines translations and the separated raw insertion. Thus the planar spectral inequality established on the **full-law OS space** transfers to the regular hierarchy's OS space; a separate probability law for the regular hierarchy is unnecessary.

The Wick majorants in (PR14) are locally integrable in all point variables: the covariance factors in each pairing involve disjoint variable pairs. Hence the regular moments have no further diagonal distributions. Their separated rotations imply rotations of their full distributions. Each contact delta is rotation invariant, so the partial-contact formula gives rotations of the entire moment hierarchy.

Now retain exactly the frontier's fixed `epsilon>0` and

\[
g_{\epsilon,z}(u)=(2\pi\epsilon^2)^{-3/2}
       e^{-(u-z)\cdot(u-z)/(2\epsilon^2)},\qquad
H_\epsilon(w)=S_4(g_{\epsilon,R_\theta x_1},\ldots,
                       g_{\epsilon,R_\theta x_4}),
\quad w=e^{i\theta}.
\tag{PR39}
\]

Moment continuity on Schwartz space and the entire Schwartz-valued Gaussian family make `H_epsilon` holomorphic on `C*`, as in the frozen source. The distributional rotation theorem makes it constant for `|w|=1`. The one-variable identity theorem therefore makes it constant throughout `C*`:

\[
\boxed{H_\epsilon(w)=H_\epsilon(1)\quad(w\ne0).}
\tag{PR40}
\]

The disconnected covariance products are separately constant, so the same conclusion holds for the connected four-point function. In particular it is `O(1)`, hence has the requested `o(|w|^4)` growth at infinity and `o(|w|^(-4))` growth at zero.

This proof never applies the pointwise angular bound under an uncontrolled Gaussian integral at large imaginary angle. It first proves rotations of the moment **distributions**, then applies the already entire fixed-mollifier family. The varying parameter `t` in (PR29) is an auxiliary insertion/heat cutoff removed by uniqueness; it is not a change of the observable's mollifier width.

If the supplied random-distribution law is moment-determinate, its full moment rotations also imply rotations of the law. Moment determinacy is not needed for (PR40).

## 8. Transfer to the actual Ising tangents, and limits of the result

The transfer statement is conditional on **explicit inherited objects**, not on the desired answer to Physics Atlas #13:

* an already constructed susceptibility- or fixed-smear-normalized subsequential field law, with its all-order moment convergence and polynomial coordinate/diagonal reflection positivity;
* the frozen arbitrary-tangent covariance theorem, giving (PR37), (PR15), and radial `C_0`; radial monotonicity follows from the single-point OS argument in Section 3;
* the separated continuous hierarchy and the Gaussian partial-contact expansion recorded in the frozen sources.

Given these inputs, Sections 2--7 supply the planar spectral and angular steps without any additional strong global source bound or full round-cone assumption. This is an implication about each supplied tangent. The longer full-round-cone predecessor need not be invoked or re-audited for this route.

It remains essential not to replace these inputs by the statement that the original lattice is cubically invariant. Cubic invariance by itself leaves angular spin four. Here its elimination uses the entire chain of polynomial RP, the same-space planar spectral support, canonical chain insertions, their real-vector double-exponential tails, and the degree-independent two-middle-insertion estimate.

The result does not select one tangent, identify `Delta_sigma`, establish a constant pure-power amplitude, prove a positive connected fourth defect, or obtain special conformal covariance. In particular Gaussian tangents also satisfy the analytic hypotheses. The original full conjunction remains open in this note.

### Claim ledger

| Claim | Evidence in this note | Scope |
|---|---|---|
| Full-polynomial planar spectrum `H_i >= abs(P_j)` | Complete direct proof (PR2)--(PR12) | Finite moments and two mirrors; no RP1 global source bound |
| Planar ordered continuations suffice | Cutoff construction (PR20)--(PR25) | Only two complex coordinates; remaining coordinates are real |
| Angular estimate with exponent below four | (PR28)--(PR36), adopting the canonical chain construction and explicitly stated real-vector bounds | Supplied regular hierarchy, lower-order rotation induction |
| Original fixed-Gaussian connected angular function is constant | Contact/distribution passage and (PR39)--(PR40) | Same fixed `epsilon`; no change of observable |
| Actual Ising full conformal limit | Not established | Normalization, uniqueness, non-Gaussianity and conformal obligations remain |

No numerical test is offered as evidence for these infinite-dimensional statements. The written derivations and the explicitly identified frozen chain inputs are their evidence. The next useful work should attack a remaining model obligation, rather than repeat the stronger round-cone continuation or search for a bounded insertion in the Coulomb case.
