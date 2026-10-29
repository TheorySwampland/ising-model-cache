# Source-dependent pair response and a susceptibility hardening window

Date: 2026-10-28 (America/Los_Angeles). Status: author derivation, not
independently reviewed. This continuation uses the complete amplitude
action already established in [local-effective-action.md](local-effective-action.md).
It improves a finite-box hardening window by paying for a source response
through susceptibility, rather than through the total number of first-order
interaction terms. It does not take a critical infinite-volume limit.

## 1. Finite-graph pair-response theorem

**Third-batch continuation.** The pair-response theorem below is retained as an input. [critical-boundary-comparison.md](critical-boundary-comparison.md), BC38a–BC42, combines it with an exact FK comparison to remove the logarithm and the extensive action-remainder cost from positive normalized critical block moments: their error is \(O_k(\chi_0/g)\), and \(R^2/g\to0\) suffices in free cubes. [spatial-response.md](spatial-response.md) gives a spatial matrix refinement and an infinite-volume theorem for finite softened regions in the critical Ising background. Neither result identifies a polynomial hardening window for the homogeneous infinite-volume critical soft state.

Let $V$ be finite. For a symmetric matrix $K$ with zero diagonal and
nonnegative entries, use the zero-field Ising measure

\[
 \nu_K(s)=Z_K^{-1}\exp\!\left\{\sum_{x<y}K_{xy}s_xs_y\right\},
 \qquad s_x\in\{-1,1\}.
 \tag{LR1}
\]

All unordered pairs can be included by allowing zero couplings. Define

\[
 W_K(h)=\log E_{\nu_K}e^{h\cdot s},\qquad
 G_K(x,y)=E_{\nu_K}s_xs_y,
 \qquad V_K(h)=h^TG_Kh.
 \tag{LR2}
\]

For two such matrices $K^0,K^1$, set

\[
 \delta=\max_x\sum_y|K^1_{xy}-K^0_{xy}|,
 \quad \chi_0=\max_x\sum_yG_{K^0}(x,y),
 \quad \epsilon=\delta\chi_0.
 \tag{LR3}
\]

**Theorem 1.** If $\epsilon<1$, then for every coordinatewise
nonnegative real source $h$,

\[
 \boxed{
 |W_{K^1}(h)-W_{K^0}(h)|
 \le \frac{\epsilon}{2(1-\epsilon)^2}V_{K^0}(h).
 }
 \tag{LR4}
\]

Neither endpoint is assumed subcritical. The smallness hypothesis is a
finite-volume susceptibility condition. In particular it is not a
Dobrushin condition on $K^0$, and the individual nearest-neighbor
couplings of $K^0$ need not be small.

The published inputs are finite-graph GKS, GHS, and the zero-field
four-spin Lebowitz inequality. All apply to ferromagnetic **pair**
interactions; their use for the effective action will be restricted to its
explicit pair truncation. Lebowitz [L], equations (1.5), (1.8), and the
remarks following the theorem in Section 2, supplies these inputs. The
argument below derives the response and susceptibility estimates from
them.

### 1.1 Response of a single bond

Write $m_x(h)=E_{K,h}s_x$. GKS and GHS imply, respectively,

\[
 E_{K,h}s_xs_y-G_K(x,y)\ge0,
 \qquad
 \operatorname{Cov}_{K,h}(s_x,s_y)\le G_K(x,y),
 \quad h\ge0.
 \tag{LR5}
\]

For the first inequality, integrate the nonnegative field derivatives of
the even spin product from zero to $h$. For the second, integrate the
nonpositive third Ursell function along the same coordinatewise
nonnegative segment. These statements include coincident indices when
needed. Consequently

\[
 0\le E_{K,h}s_xs_y-G_K(x,y)\le m_x(h)m_y(h),
 \qquad 0\le m(h)\le G_Kh
 \tag{LR6}
\]

coordinatewise. The last inequality follows by integrating the covariance
matrix along $th$, using zero-field spin-flip symmetry and LR5.

For a differentiable pair-coupling path $K_t$, direct differentiation
gives

\[
 \frac{d}{dt}W_{K_t}(h)
 =\sum_{x<y}\dot K_{t,xy}
       \bigl(E_{K_t,h}s_xs_y-G_{K_t}(x,y)\bigr).
 \tag{LR7}
\]

Thus, if $\max_x\sum_y|\dot K_{t,xy}|\le\delta$,

\[
 \left|\frac{d}{dt}W_{K_t}(h)\right|
 \le\frac\delta2\|m_t(h)\|_2^2
 \le\frac\delta2\|G_{K_t}h\|_2^2
 \le\frac\delta2\chi_t V_{K_t}(h).
 \tag{LR8}
\]

The first bound uses $2m_xm_y\le m_x^2+m_y^2$. For the final bound,
$G_{K_t}$ is a positive semidefinite covariance matrix and its operator
norm is at most its maximum row sum $\chi_t$. This is the source-dependent
quantity replacing the total number of perturbed bonds.

### 1.2 Controlling the interpolation without assuming it stays critical

Let $K^*_{xy}=\max(K^0_{xy},K^1_{xy})$, and put $A=K^*-K^0\ge0$.
Its row norm is at most $\delta$. For the monotone path
$K^0+tA$, zero-field Lebowitz gives

\[
 \begin{split}
 0\le\frac{d}{dt}G_t(i,j)
 &=\sum_{u<v}A_{uv}
     \operatorname{Cov}_t(s_is_j,s_us_v)\\
 &\le\sum_{u<v}A_{uv}
       \bigl(G_t(i,u)G_t(j,v)+G_t(i,v)G_t(j,u)\bigr)
 =(G_tAG_t)(i,j).
 \end{split}
 \tag{LR9}
\]

The four-spin upper bound follows from the nonpositivity of the fourth
Ursell function. Repeated indices cause no difficulty: cancellation of
$s_x^2=1$ leaves the same upper bound, or a weaker nonnegative right-hand
side.

Let $\chi_t=\max_i\sum_jG_t(i,j)$. Its upper Dini derivative obeys

\[
 D^+\chi_t\le\delta\chi_t^2,
 \qquad
 \chi_t\le\frac{\chi_0}{1-t\epsilon},\quad 0\le t\le1.
 \tag{LR10}
\]

Indeed, summing LR9 over $j$ bounds every maximizing row derivative by
$\delta\chi_t^2$, and the scalar comparison equation is explicit. For
$h\ge0$, multiply LR9 by $h_ih_j$ and sum. Since the spectral norm of
$A$ is at most $\delta$,

\[
 \frac{d}{dt}V_t(h)
 \le h^TG_tAG_th
 \le\delta\chi_tV_t(h),
 \qquad
 V_t(h)\le\frac{V_{K^0}(h)}{1-t\epsilon}.
 \tag{LR11}
\]

The first multiplication uses $h\ge0$; no matrix order is inferred from
the entrywise inequality in LR9. The subsequent spectral bound is a
separate quadratic-form estimate. Integrating LR10 yields LR11.

The actual straight path $\widehat K_t=(1-t)K^0+tK^1$ is entrywise
bounded by $K^*$. GKS therefore gives

\[
 \chi_{\widehat K_t}\le\frac{\chi_0}{1-\epsilon},
 \qquad
 V_{\widehat K_t}(h)\le\frac{V_{K^0}(h)}{1-\epsilon},
 \quad h\ge0.
 \tag{LR12}
\]

Insert these bounds into LR8 and integrate $t\in[0,1]$. This proves
LR4. The construction needs no information about the infinite-volume
phase of the intermediate models.

## 2. Applying the theorem to the exact hardening expansion

Take a finite graph with maximum degree $D$, uniform soft coupling
$0\le\beta\le B$, and hardening parameter $g$ above the threshold in
LE3–LE4. Compare with the Ising model at a chosen coupling
$\beta_0\ge0$ on the same edges. Let $K^0_{xy}=\beta_0\mathbf1_{x\sim y}$.

The complete first-order zero-source correction LE23 is a pair model
$K^1$. In a triangle-free graph, in particular every free cubic-lattice
box,

\[
 K^1_{xy}=
 \beta\left(1-\frac3{8g}\right)\mathbf1_{x\sim y}
 +\frac{\beta^2}{8g}|N(x)\cap N(y)|\mathbf1_{x\ne y}.
 \tag{LR13}
\]

The same formula, with overlapping contributions added, also defines the
pair action on a general simple graph. It is ferromagnetic for
$g\ge3/8$. Its discrepancy row norm satisfies

\[
 \delta\le
 D\left|\beta\left(1-\frac3{8g}\right)-\beta_0\right|
 +\frac{D(D-1)\beta^2}{8g}
 \le C_{D,B}\bigl(|\beta-\beta_0|+g^{-1}\bigr).
 \tag{LR14}
\]

The counting identity behind the second term is that a vertex has at most
$D(D-1)$ two-step paths with different endpoints. Thus the source-response
criterion includes the temperature displacement; it does not silently set
$\beta_c(g)=\beta_c^{\rm Ising}$.

Write $N=|V|$ and

\[
 (Mh)_x=\left(1-\frac3{16g}\right)h_x
          +\frac\beta{8g}\sum_{y\sim x}h_y,
 \qquad c_M=\frac3{16}+\frac{D\beta}{8}.
 \tag{LR15}
\]

Then $M$ preserves nonnegative sources and
$\|(M-I)h\|_2\le(c_M/g)\|h\|_2$. The complete local-action estimate
LE26, with all generated interactions retained in its remainder, says

\[
 \left|W_{\rm soft}(h)-\frac{\|h\|_2^2}{16g}
                    -W_{K^1}(Mh)\right|\le\frac{2CN}{g^2},
 \quad \|h\|_\infty\le H.
 \tag{LR16}
\]

Here $C,g_0$ depend only on $D,B,H$, not on $V$. For the source-map
error, interpolate between the nonnegative vectors $h$ and $Mh$.
LR6, $G_{K^1}\le G_{K^*}$, and the operator bound in LR12 give

\[
 \begin{split}
 |W_{K^1}(Mh)-W_{K^1}(h)|
 &\le \frac{\chi_0}{1-\epsilon}
       \|(M-I)h\|_2\bigl(\|h\|_2+\|(M-I)h\|_2\bigr)\\
 &\le\frac{c_M\chi_0}{g(1-\epsilon)}
       \left(1+\frac{c_M}{g}\right)\|h\|_2^2.
 \end{split}
 \tag{LR17}
\]

**Theorem 2.** Under the preceding assumptions, if $\epsilon=\delta\chi_0<1$,
then every $h\ge0$ with $\|h\|_\infty\le H$ satisfies

\[
 \boxed{\begin{split}
 |W_{\rm soft}(h)-W_{K^0}(h)|
 \le{}&\frac{\epsilon}{2(1-\epsilon)^2}V_{K^0}(h)\\
 &+\left[\frac{c_M\chi_0}{g(1-\epsilon)}
              \left(1+\frac{c_M}{g}\right)+\frac1{16g}\right]\|h\|_2^2
 +\frac{2CN}{g^2}.
 \end{split}}
 \tag{LR18}
\]

The complete remainder retains its $N/g^2$ cost. GHS is never applied to
that remainder or to a general multispin interpolation. This is why the
improvement is justified despite the absence of an attractive coefficient
expansion for every generated interaction.

## 3. Critical free boxes: $g\gg R^2$ for normalized block laws

Let $\Lambda_R=[-R,R]^3\cap\mathbb Z^3$, take free boundaries, and put
$\beta_0=\beta_c^{\rm Ising}$. Finite-volume GKS comparison with the
infinite-volume critical state and the classical infrared/MMS bound yield

\[
 G_{K^0}(x,y)\le\frac{C}{1+|x-y|_\infty},
 \qquad \chi_0\le C_{\rm IR}(R+1)^2.
 \tag{LR19}
\]

The pointwise input is recorded in Duminil-Copin–Panis [DP], equation
(1.6), together with its reflection-positivity and MMS sources. Summing
over three-dimensional shells proves the susceptibility bound. It is used
only for the original nearest-neighbor Ising model; no uniform infrared
bound for the perturbed pair model is assumed.

For any nonzero weights $w_R\ge0$ on the box, define

\[
 v_R=w_R^TG_{K^0}w_R,\qquad
 X_R=\frac{\sum_xw_{R,x}s_x}{\sqrt{v_R}},\qquad
 Y_{R,g}=\frac{\sum_xw_{R,x}\phi_x}{\sqrt{v_R}}.
 \tag{LR20}
\]

Both use the **same** Ising variance normalization. Since
$v_R\ge\|w_R\|_2^2$, the source
$h=t w_R/\sqrt{v_R}$ has $\|h\|_\infty\le|t|$.

**Corollary 3.** Suppose $R_j\to\infty$, $g_j\to\infty$, and the soft
couplings $\beta_j$ remain bounded. If

\[
 \bigl(|\beta_j-\beta_c^{\rm Ising}|+g_j^{-1}\bigr)(R_j+1)^2\longrightarrow0,
 \tag{LR21}
\]

then, for every fixed integer $k\ge0$,

\[
 E Y_{R_j,g_j}^{\,k}-E X_{R_j}^{\,k}\longrightarrow0.
 \tag{LR22}
\]

The two sequences have the same possible subsequential laws. In particular
their variances tend to the same value $1$, and their fourth-order
variance-normalized defects differ by $o(1)$. No positive lower bound
for either defect is supplied.

**Proof.** LR21 gives $\epsilon_j\to0$, $\chi_{0,j}/g_j\to0$, and

\[
 N_j/g_j^2=O((R_j+1)^3/g_j^2)\longrightarrow0.
 \tag{LR23}
\]

The last implication follows already from $g_j/(R_j+1)^2\to\infty$.
Applying LR18 to $t w_R/\sqrt{v_R}$ makes its first two terms $o(1)t^2$,
uniformly on each fixed real interval $|t|\le H$; symmetry treats negative
$t$. Moreover, GHS gives

\[
 E e^{tX_R}\le e^{t^2/2}
 \tag{LR24}
\]

by integrating $W''(t)\le W''(0)=1$. Thus the exponential moments of
$Y_{R_j,g_j}$ are uniformly bounded on a fixed interval containing zero,
as are those of $X_{R_j}$.

For completeness, the step from real generating functions to moments does
not differentiate an uncontrolled real error. Both generating functions
are entire for every finite box: spins are bounded and the soft potential
is quartic. On a complex disk $|z|<H$,
$|Ee^{zY}|\le Ee^{(\operatorname{Re}z)Y}$, so the preceding real bounds
make their difference a locally bounded holomorphic family. Its values tend
to zero on the real interval. The elementary normal-family/identity
argument therefore gives locally uniform convergence to zero on the disk,
and Cauchy's formula gives all derivatives at zero. This proves LR22.
Exponential moments imply tightness and moment determinacy of any
subsequential limits, which then coincide. The same reasoning gives
uniform integrability of all fixed powers. Finally, LR22 for $k=2,4$
proves the defect statement. \(\square\)

At the common coupling $\beta_j=\beta_c^{\rm Ising}$, LR21 reduces to

\[
 \boxed{g_j\gg R_j^2.}
 \tag{LR25}
\]

The previous whole-sign-law comparison required $g_j\gg R_j^3$.
LR25 concerns normalized block observables and their moments, so the two
claims have different scopes. In LR25 the soft model is evaluated at the
original Ising critical coupling, not asserted to be soft-critical.

For $\beta_j=\beta_c(g_j)$, LR21 additionally requires
$R_j^2|\beta_c(g_j)-\beta_c^{\rm Ising}|\to0$. The parallel continuation
[critical-shift-quantitative.md](critical-shift-quantitative.md), CQ3–CQ5,
derives a lower shift bound of order $g^{-1}$. Combined with the previous
Wells upper bound in [critical-temperature.md](critical-temperature.md), it gives
$|\beta_c(g)-\beta_c^{\rm Ising}|\le C\log(2g)/g$. Thus the now explicit
**moving-critical** sufficient window is

\[
 \boxed{\frac{R_j^2\log(2g_j)}{g_j}\longrightarrow0.}
 \tag{LR25a}
\]

For example, every choice $g_j=R_j^{2+\varepsilon}$ with fixed
$\varepsilon>0$ satisfies LR25a. The normalized all-moment and
fourth-defect conclusions of Corollary 3 therefore hold for soft free boxes
at their own critical couplings along this window. This uses the new
two-sided rate; the older one-sided Wells estimate alone did not suffice.

## 4. Unnormalized target sources and mixed observables

For a fixed nonnegative bounded bump $f$, supported inside a fixed
physical cube, let $R=a^{-1}$ and

\[
 h_{a,x}=c\,a^{3-\Delta}f(ax),\qquad \tfrac12<\Delta<1.
 \tag{LR26}
\]

Changing $R$ by a fixed physical-box factor affects only constants. Then

\[
 \|h_a\|_2^2\le C_fR^{-3+2\Delta},\qquad
 V_{K^0}(h_a)\le C_fR^{-1+2\Delta}.
 \tag{LR27}
\]

For $\beta=\beta_0=\beta_c^{\rm Ising}$, LR18 implies, once
$CR^2/g\le1/2$,

\[
 |W_{\rm soft}(h_a)-W_{K^0}(h_a)|
 \le C_f\left(\frac{R^{1+2\Delta}}g+\frac{R^3}{g^2}\right).
 \tag{LR28}
\]

The source-map and contact terms are smaller powers of $R$ and are
included in this bound. Thus the sufficient unnormalized-source window
under just the classical infrared upper bound improves to

\[
 \boxed{g(a)a^{1+2\Delta}\longrightarrow\infty.}
 \tag{LR29}
\]

This lies strictly between $g\gg R^2$ and $g\gg R^3$. It gives
generating-function differences for the indicated sources; it does not
make their individual variances bounded, since LR27 still permits
$R^{2\Delta-1}$ growth. Consequently LR29 alone is not a proof of moment
convergence at the requested anomalous normalization.

At the moving soft critical coupling, the shift estimate just used instead
gives

\[
 |W_{{\rm soft},\beta_c(g)}(h_a)-W_{K^0}(h_a)|
 \le C_f\left(\frac{\log(2g)}gR^{1+2\Delta}
                  +\frac{R^3}{g^2}\right),
 \tag{LR30}
\]

once $CR^2\log(2g)/g\le1/2$. A sufficient window is
$g/[R^{1+2\Delta}\log(2g)]\to\infty$; for example
$g=R^{1+2\Delta+\varepsilon}$ with fixed $\varepsilon>0$. The conclusion
still concerns real generating-function differences, unless the missing
target-scale variance bound is additionally supplied.

If the correct target-normalized Ising source variances are separately
uniformly bounded, then LR18 instead gives the stronger $g\gg R^2$
window for those sources. That conditional statement uses the missing
variance input explicitly. At the moving critical coupling, replace that
window by LR25a.

Finite lists can be treated without claiming that GHS holds at mixed-sign
fields. For nonnegative profiles $w^{(1)},\ldots,w^{(m)}$, apply the scalar
argument to every fixed nonnegative linear combination, with one common
normalization for which the Ising variance of their sum stays bounded.
GKS bounds each combination by that envelope. Polarization, or finite
polynomial interpolation on a positive grid, then recovers all mixed
moments. A real profile can be split into its positive and negative parts;
the same reasoning applies provided a common nonnegative envelope has the
required variance bound. This is an observable-level statement and does
not require smoothness of those finite-lattice parts.

## 5. Limitations and the next useful improvement

1. All comparison theorems here are for finite graphs, with the field
   supported in the same free box. Although the first-order response is
   localized through $G h$, its norm can diverge when an otherwise empty
   surrounding box grows. In three dimensions the square of the critical
   $1/r$ potential is not summable. LR18 is therefore not a volume-free
   infinite-volume response estimate.
2. Replacing the box by the prescribed critical infinite-volume state
   requires a boundary-control argument not supplied by this note.
3. The $O(g^{-2})$ complete interaction remainder still costs $N/g^2$.
   No GHS inequality is inferred for arbitrary even multispin interactions.
4. LR21 is a genuine finite-scale temperature-window requirement. The
   coupling interpolation is not declared to remain critical.
5. Equal normalized fourth defects do not imply a nonzero defect. The
   Ising/soft common limit, its pure-power normalization, and its conformal
   properties remain unresolved.

The new interface is that a critical-shift modulus combined with control
on boundary effects can now be tested against a susceptibility scale
$R^2$, rather than the previous total-volume scale $R^3$. A sharper
critical covariance estimate, or cancellation of the thermal component,
could further reduce the source-response cost. Those improvements are not
assumed here.

## Sources

- [L] Joel L. Lebowitz, *GHS and other inequalities*, Communications in
  Mathematical Physics **35** (1974), 87–92;
  [author-hosted primary paper](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf),
  [DOI](https://doi.org/10.1007/BF01646608). Equations (1.5), (1.8), and
  Section 2 provide the GKS/GHS and zero-field fourth-Ursell inputs.
- [DP] Hugo Duminil-Copin and Romain Panis, *New lower bounds for the (near)
  critical Ising and \(\varphi^4\) models' two-point functions*,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), 10 January 2025,
  equation (1.6) and its preceding discussion: classical infrared/MMS
  upper bound for the original nearest-neighbor model.
- [local-effective-action.md](local-effective-action.md), LE23–LE26:
  the exact soft-spin action, explicit pair truncation, source map, and
  complete $O(g^{-2})$ remainder. This is an earlier author derivation of
  this unit, not a published theorem.
- [critical-shift-quantitative.md](critical-shift-quantitative.md):
  the parallel author derivation of the lower critical shift, used with the
  previous Wells bound only in LR25a and LR30. The finite-graph response
  theorem and Corollary 3 under its stated LR21 condition do not depend on
  that result.

The finite-graph response integration, its susceptibility envelope, the
hardening windows, and the analytic moment-transfer argument are the
derivations of the present continuation. No literature-novelty claim is
made.
