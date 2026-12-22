# A quantitative white-noise comparison at an actual lattice mesh

Fix the critical infinite-volume nearest-neighbor free state from the [problem](../input/problem.md). Write $G(z)=\langle\sigma_0\sigma_z\rangle$, $R=1/a\ge1$, and
$$
 H_R=\sum_zG(z)e^{-|z|^2/R^2},\qquad
 h_R=\frac1{H_R}\sum_zG(z)\frac{|z|^2}{R^2}e^{-|z|^2/R^2},
 \qquad
 Y_R(f)=\frac{\sum_x f(x/R)\sigma_x}{\sqrt{R^3H_R}} .
$$
Both scalars use the original two-point function. A small $h_R$ concentrates the heat-weighted displacement near the origin. The estimate below transfers this information to the full field at the same mesh, including signed sources.

For each fixed real $f\in C_c^\infty(\mathbb R^3)$, write $v_R(f)=\mathbb E Y_R(f)^2$. For $R\ge1$ and any integer $N\ge1$,
$$
\begin{split}
 |v_R(f)-\|f\|_2^2|&\le C_f h_R+C_{f,N}R^{-N},\\
 \left|\mathbb E e^{iY_R(f)}-e^{-v_R(f)/2}\right|
 &\le C_f(\sqrt{h_R}+R^{-1})^3 .
\end{split}                                                     \tag{1}
$$
The second line compares with a Gaussian of the actual variance. Its error comes entirely from the Ising Wick deficit. Each fixed mixed even moment has the same bound against its Gaussian Wick expression with the actual covariances. Odd moments vanish.

## A four-current bound with the actual weights

Choose a bounded compact nonnegative envelope $g\ge |f|$, and a fixed $D\ge1$ larger than the diameter of its support. On $\Lambda_R=R^{-1}\mathbb Z^3$ use $d\mu_R=R^{-3}$ times counting measure. Put
$$
 p_R(y)=\frac{R^3G(Ry)}{H_R}\mathbf1_{\{|y|\le D\}}.
$$
On this ball the Gaussian cutoff costs at most $e^{D^2}$. Thus
$$
 \int p_R(y)(1+|y|^2/h_R)\,d\mu_R(y)\le2e^{D^2}.                 \tag{2}
$$
Here $h_R>0$ since the nearest-neighbor correlations are positive. Hölder gives
$$
 \left(\int p_R^{2/3}\,d\mu_R\right)^3
 \le (2e^{D^2})^2\int (1+|y|^2/h_R)^{-2}\,d\mu_R
 \le C_D(\sqrt{h_R}+R^{-1})^3.                                    \tag{3}
$$
For the last bound, if $R\sqrt{h_R}\ge1$, sum over the ball of radius $\sqrt{h_R}$ and dyadic annuli outside it. Annulus $j$ contributes at most $C h_R^{3/2}2^{-j}$. If $R\sqrt{h_R}<1$, isolate the origin and use $\sum_{z\ne0}|z|^{-4}<\infty$ in three dimensions.

The current inequality for four marked occurrences is
$$
 0\le -U_4(x_1,x_2,x_3,x_4)
 \le 2\min\{G_{12}G_{34},G_{13}G_{24},G_{14}G_{23}\}
 \le 2\prod_{i<j}G_{ij}^{1/3}.                                    \tag{4}
$$
See [the fixed-model fourth-current input, equation (9)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md#retained-exact-model-input) and its primary source. The finite marked inequality extends to coincidences by attaching distinct spin leaves to each marked occurrence, applying it to the leaves, then taking their ferromagnetic attachment strengths to infinity. The factors produced by summing unobserved leaves cancel from the law of the original spins. Finite free volume then tends to the infinite free state for all fixed marks.

For $q_R(g)=3v_R(g)^2-\mathbb E Y_R(g)^4$, inserting the normalizations turns (4) into
$$
 q_R(g)\le 2\int \prod_{j=1}^4g(y_j)
                   \prod_{i<j}p_R(y_i-y_j)^{1/3}\,d\mu_R^{\otimes4}.
$$
Bound the four sources by $\|g\|_\infty$, retaining $y_1\in\operatorname{supp}g$. Each edge of the complete graph on four vertices belongs to half of its spanning trees, by symmetry and the count of three edges in each tree. Hence the edge product in this integral is the geometric mean over those trees $T$ of $\prod_{ij\in T}p_R(y_i-y_j)^{2/3}$. Apply Hölder to the trees. With vertex 1 anchored, successively integrate out the leaves of each tree. Translation invariance gives the factor $\int p_R^{2/3}\,d\mu_R$ at each of the three integrations. It follows that
$$
 q_R(g)\le C_g\left(\int p_R^{2/3}\,d\mu_R\right)^3
          \le C_g(\sqrt{h_R}+R^{-1})^3 .                            \tag{5}
$$

## Signed sources, covariance and the fixed window

The [repaired Lee–Yang scalar estimate and domination by a positive envelope, (3.2) and (5.2)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md) apply to a finite source in the infinite free state. For signed $f$, positivity of the labelled Wick deficit gives
$$
 |(2m-1)!!\,v_R(f)^m-\mathbb E Y_R(f)^{2m}|
 \le \binom{2m}{4}(2m-5)!!\,v_R(g)^{m-2}q_R(g),\qquad m\ge2 .
$$
The same bound covers signed mixed tuples with one common envelope. The envelope variance is bounded uniformly by compact support and $\int p_R\,d\mu_R\le e^{D^2}$. Dividing by $(2m)!$ and summing absolutely bounds the error in the characteristic function by $e^{v_R(g)/2}q_R(g)/24$. Lee–Yang factorization is applied only to the positive envelope.

For the covariance, let $k_R(y)=\int f(x)f(x+y)\,d\mu_R(x)$, with $y\in\Lambda_R$. The exact identity
$$
 k_R(0)-k_R(y)=\tfrac12\int(f(x+y)-f(x))^2\,d\mu_R(x)
$$
and smoothness bound the difference by $C_f|y|^2$ on $|y|\le D$. Outside that ball $k_R(y)=0$. Since $D\ge1$, on the entire lattice
$$
 |k_R(y)-k_R(0)e^{-|y|^2}|\le C_f |y|^2 e^{-|y|^2}.
$$
Summing against $G(Ry)/H_R$ using counting measure gives $|v_R(f)-k_R(0)|\le C_f h_R$. Smooth compact support gives $k_R(0)=\|f\|_2^2+O_{f,N}(R^{-N})$ by Poisson summation. This proves (1), and polarization gives the covariance estimate for mixed sources.

For the prescribed $\psi$, exactly $X_a(f)=Y_R(f)/\sqrt{v_R(\psi)}$. Once $h_R$ is below a fixed sufficiently small threshold and $R$ sufficiently large, (1) bounds $v_R(\psi)$ below by $\|\psi\|_2^2/2$. Scaling the source in (1) now gives
$$
 \left|\mathbb E e^{iX_a(f)}
 -\exp\!\left(-\frac{\|f\|_2^2}{2\|\psi\|_2^2}\right)\right|
 \le C_{f,\psi}(h_R+R^{-3}).                                      \tag{6}
$$
The Gaussian approximation with the exact $X_a$-covariance has error $C_{f,\psi}(\sqrt{h_R}+R^{-1})^3$. Any fixed finite list of compact sources is covered through its real linear combinations. Along a sequence with $h_R\to0$, tightness and the common Schwartz estimate from [the foundation](../input/foundation.md) identify the full strong-$\mathcal S'$ limit as white noise with this normalization and give convergence of all fixed Schwartz mixed moments. No rate on a general Schwartz source is asserted.

Prior work identifies pure contact as white noise and gives equivalent qualitative lattice criteria [in the contact note](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-white-noise-criterion.md). The [Gaussian-shell curvature test](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/gaussian-shell-curvature.md) already uses this displacement weighting to recognize homogeneous covariance along selected scales. Estimates (1) and (5) quantify a full-law comparison directly on an individual original mesh. Whether $h_R$ becomes arbitrarily small at arbitrarily large $R$ remains open. Prior work constructs a contact-free tangent, which rules out convergence of the entire family to white noise. In particular $\liminf_{R\to\infty} h_R=0$, if proved on this model, would demonstrate failure of field-law uniqueness.

## Propagation across a growing interval of meshes

Write $H(sR)$, $h(sR)$ for the same lattice sums at radius $sR$. For $0<s\le1$, the heat-weighted law at $R$ is further tilted by $\exp[-(s^{-2}-1)U]$, where $U=|z|^2/R^2$. This decreasing tilt can only lower $\mathbb E U$, hence $h(sR)\le s^{-2}h_R$.

For $s\ge1$ use the fixed-model [MMS comparison and susceptibility bounds](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/normalization-flow.md#exponent-bound-from-the-exact-lattice). Put $q(n)=G(ne_1)$ and $n=\lfloor R\rfloor$. MMS gives $q(|z|_1)\le G(z)\le q(|z|_\infty)$ with $q$ nonincreasing. The shell $n/2\le |z|_1\le n$ has at least $cR^3$ sites for $R\ge4$. Its heat weight and $U$ are bounded below, so
$$
 R^3q(n)\le C h_R H_R.                                             \tag{7}
$$
For $|z|_\infty\le n$, the ratio of the heat weights at $sR$ and $R$ is at most $e^3$. Outside this cube $G(z)\le q(n)$. The ordinary sums of $e^{-|z|^2/(sR)^2}$ and of $(|z|/(sR))^2 e^{-|z|^2/(sR)^2}$ are each at most $C(sR)^3$. Since $H(sR)\ge H_R$, the split yields
$$
 H(sR)\le C H_R(1+s^3h_R),\qquad h(sR)\le C s^3h_R
 \quad(s\ge1,\ R\ge4).                                             \tag{8}
$$
Thus (6) holds uniformly with vanishing error across the interval of radii $[R h_R^\alpha,Rh_R^{-\beta}]$ whenever $R\to\infty,\ h_R\to0,\ 0<\alpha<1/2,\ 0<\beta<1/3$. Indeed the preceding inequalities bound its largest slope by $C\max(h_R^{1-2\alpha},h_R^{1-3\beta})$. Its smallest radius diverges since $R^2h_R\ge1-1/H_R$, and $H_R\to\infty$.

The reflected critical susceptibility inequality gives an additional constraint on every starting radius. Consider $h_R\le1/4$; larger values satisfy the bound below immediately. At $s_-=2\sqrt{h_R}\le1$, the inequality $e^{-x}\ge1-x$ gives
$$
 H(s_-R)/H_R=\mathbb E_R e^{-(s_-^{-2}-1)U}\ge 3/4.
$$
Here $s_-R\ge1$ for large $R$ by $R^2h_R\ge1-1/H_R$. The infrared bound summed against the Gaussian gives $H(L)\le C L^2$ for $L\ge1$, hence $H_R\le C R^2h_R$.

Write $\chi_{4n}=\sum_{|z|_\infty\le4n}G(z)$ and $A_{4n}=\sum_{k=0}^{4n}(k+2)q(k)$. On the cube $|z|_\infty\le4n$ the Gaussian weight at $R$ is at least $e^{-48}$, so $\chi_{4n}\le C R^2h_R$. Split $A_{4n}$ at $L=\max(1,R\sqrt{h_R})$. On $k\le L$, the pointwise infrared bound $q(k)\le C/(1+k)$ costs $C L$. On $k>L$, the [MMS shell comparison, equation (2)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md#input) bounds the sum by $C\chi_{4n}/L$. Consequently $A_{4n}\le C R\sqrt{h_R}$. The [reflected critical two-point lower bound, equation (3) there](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md#input) now gives
$$
 \frac{c}{R^2\sqrt{h_R}}\ \le\ \frac{c'}{\chi_{4n}+n A_{4n}}\
 \le\ q(n)\ \le\ \frac{C h_R H_R}{R^3}\ \le\ \frac{C'h_R^2}{R}.
$$
The upper estimate is (7). In particular, at every sufficiently large real radius,
$$
                      h_R\ \ge\ c R^{-2/5}.                        \tag{9}
$$
This floor permits a positive limit inferior and also permits subsequences tending slowly to zero.
