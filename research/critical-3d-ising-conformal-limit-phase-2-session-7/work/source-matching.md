# Conditional source matching after amplitude elimination

Date: 2026-10-28 (client date). Status: author derivation, not independently
reviewed. This note extends the amplitude cluster construction in
[local-effective-action.md](local-effective-action.md) to bounded complex
sources. It concerns the conditional amplitude law at a fixed sign record
and the actual soft-spin sign marginal. It does not replace that marginal by
the nearest-neighbor Ising law.

**Continuation update.** [quartic-transfer.md](quartic-transfer.md) removes
the \(\ell^1\)-source loss for the conditional-mean remainder in the
symmetric translation-invariant setting. It proves a scale-uniform
\(O(g^{-1})\) Binder comparison with the actual sign field and an
\(O(g^{-2})\) comparison after first-order source matching and covariance
contact correction. Under a bounded variance for nonnegative test
envelopes, any joint \(g(a)\to\infty\) now suffices for source and mixed-moment
transfer in that setting. The general finite-graph estimates and sufficient
windows below remain valid with their original, weaker assumptions.

## 1. Result

**Fourth-batch continuation.** [conditional-noise-transfer.md](conditional-noise-transfer.md) extends the conditional source expansion to sources of size \(\sqrt g\), removes the additional \(\|w\|_\infty\) term from SM4, and identifies explicit conditional skewness and fourth-cumulant coefficients. It proves a full white-noise limit for the normalized residual under any \(g(a)\to\infty\), independent of retained sign information, and a target-scale residual bound in one Hilbert norm without a critical variance hypothesis.

Use the finite-graph model and notation of LE1–LE4, with maximum degree $D$,
$0\le J_{xy}\le B$, and zero background source. There are $g_0,C<\infty$,
depending only on $D,B$, such that for $g\ge g_0$, every graph volume, and
every sign record $s$,

$$
m_x(s):=\mathbb E[\phi_x\mid\operatorname{sign}\phi=s]
=s_x+\frac{-3s_x+2\sum_{y\sim x}J_{xy}s_y}{16g}
+r_x(s),\qquad \sup_{s,x}|r_x(s)|\le Cg^{-2}.
\tag{SM1}
$$

For the same conditional law, the covariance has an absolute row estimate

$$
\sup_{s,x}\sum_y\left|
\operatorname{Cov}_s(\phi_x,\phi_y)-\frac{\delta_{xy}}{8g}
\right|\le Cg^{-2}.
\tag{SM2}
$$

For real coefficients $w=(w_x)$, write

$$
N_w=\sum_xw_x\bigl(\phi_x-m_x(s)\bigr),\qquad
\widetilde w_y=
\left(1-\frac3{16g}\right)w_y
+\frac1{8g}\sum_{x\sim y}J_{xy}w_x.
\tag{SM3}
$$

For every fixed $p\ge1$, uniformly in $s$,

$$
\|N_w\|_{L^p(\mu(\cdot\mid s))}
\le C_p\left(\frac{\|w\|_2}{\sqrt g}+\|w\|_\infty\right).
\tag{SM4}
$$

Consequently, under the original soft-spin law with its own signs,

$$
\begin{aligned}
\left\|\sum_xw_x\phi_x-\sum_xw_xs_x\right\|_p
&\le C_p\left(\frac{\|w\|_2}{\sqrt g}+\|w\|_\infty\right)
+\frac Cg\|w\|_1,\\
\left\|\sum_xw_x\phi_x-\sum_x\widetilde w_xs_x\right\|_p
&\le C_p\left(\frac{\|w\|_2}{\sqrt g}+\|w\|_\infty\right)
+\frac C{g^2}\|w\|_1.
\end{aligned}
\tag{SM5}
$$

The second line keeps the first-order local source correction. The norm
bound on the random fluctuation uses a bounded-tilt moment-generating
function; the term $\|w\|_\infty$ records that tilt restriction. For $p=2$,
SM2 gives the sharper bound $\|N_w\|_2\le C\|w\|_2/\sqrt g$ directly.

## 2. Holomorphic extension of the local remainder

Here are the extra arguments needed before taking source derivatives.
Retain the exact polymer representation LE13–LE15. Allow the independent
source coordinates to be complex, with $|h_x|\le2$. Then

$$
b_x(s)=s_x\left(h_x+\sum_yJ_{xy}s_y\right),\qquad |b_x|\le DB+2=:A.
$$

The one-site Laplace argument LE11–LE12 is uniform on the complex disk
$|b|\le A$: all of its remainder estimates use only $|b|$, and its odd
coefficients still integrate to zero. In particular,

$$
\frac{z_g(b)}{z_g(0)}=1+O_A(g^{-1}),\qquad
\log\frac{z_g(b)}{z_g(0)}
=\frac{b^2-3b}{16g}+O_A(g^{-2}).
\tag{SM6}
$$

Increase $g_0$ so that the ratio in the first formula lies within $1/2$ of
one throughout the disk. It is then nonzero, and the logarithm is the
analytic branch equal to zero at $b=0$.

The normalized complex tilted measure is not positive, but its total
variation moments obey the same powers of $g$ as LE7. Indeed,

$$
\frac{\int_{-1}^{\infty}|u|^k e^{Ku^2}e^{-gV(u)+\operatorname{Re}(b)u}\,du}
{|z_g(b)|}
\le C\,\mathbb E_{\nu_{g,\operatorname{Re}b}}
\left[|u|^k e^{Ku^2}\right]
\le C'_kg^{-k/2},
\tag{SM7}
$$

where $K=BD/2$ and the first constant is uniform by SM6. The integration by
parts identity LE8 also holds for complex $b$, so the **signed** complex
first moment remains $O(g^{-1})$.

It follows that the absolute polymer estimates LE16–LE20 still hold with
enlarged constants. In particular, the single-edge cancellation remains
$O(g^{-2})$; factorization of its linear term uses algebraic independence,
not positivity. The same absolute cluster criterion gives a normally
convergent expansion on the source polydisc. Every remainder interaction is
holomorphic there, depends on source coordinates only in its assigned
support $S$, and, for any fixed $\kappa>0$,

$$
\sup_x\sum_{S\ni x}e^{\kappa|S|}
\sup_{s,\,|h_y|\le2}|\mathcal R_{g,S}(s;h)|\le Cg^{-2}.
\tag{SM8}
$$

This is a direct extension of the proof of LE4, not an inference from a
bound known only on real sources. The conditional radial partition function
has no zeros in this polydisc: its factored one-site terms are nonzero by
SM6, and the convergent polymer logarithm supplies a nonzero exponential for
the remaining factor.

## 3. Differentiation and the covariance row bound

Let

$$
L_s(h)=\log\int_{r_x\ge0}
\exp\left\{\sum_{xy}J_{xy}s_xs_yr_xr_y
+\sum_xh_xs_xr_x-g\sum_x(r_x^2-1)^2\right\}\prod_xdr_x.
$$

LE3 and SM8 give its holomorphic expansion

$$
L_s(h)=|V|\log z_g(0)+H_{\rm Is}(s;h)
+\frac1{16g}\sum_x\bigl(b_x(s)^2-3b_x(s)\bigr)
+R_s(h),\qquad R_s(h)=\sum_S\mathcal R_{g,S}(s;h).
\tag{SM9}
$$

For real sources $|h_x|\le1$, apply Cauchy's formula in coordinate circles
of radius $1/2$. A first derivative costs at most a factor $2$; a second
derivative costs at most $8$, including the case of two derivatives in the
same coordinate. A derivative in a coordinate outside $S$ is zero. Hence

$$
\sup_{s,x,\,|h_y|\le1}|\partial_xR_s(h)|\le Cg^{-2},
\qquad
\sup_{s,x,\,|h_y|\le1}\sum_y|\partial_x\partial_yR_s(h)|
\le Cg^{-2}.
\tag{SM10}
$$

For the second bound, sum $8|S|\sup|\mathcal R_{g,S}|$ over $S\ni x$ and
absorb $|S|$ in the exponential weight of SM8. This avoids a factor of the
graph volume.

At real sources, differentiating the original quartic integral shows that
$\partial_xL_s(h)$ is the conditional mean of $\phi_x=s_xr_x$, and
$\partial_x\partial_yL_s(h)$ is its conditional covariance. Differentiating
the explicit terms in SM9 gives

$$
\partial_xL_s(h)
=s_x+\frac{-3s_x+2h_x+2\sum_yJ_{xy}s_y}{16g}+O(g^{-2}),
\tag{SM11}
$$

and

$$
\partial_x\partial_yL_s(h)
=\frac{\delta_{xy}}{8g}+\partial_x\partial_yR_s(h).
\tag{SM12}
$$

The error in SM11 is uniform at all sign records; the error in SM12 has the
absolute row bound SM10. Taking $h=0$ proves SM1–SM2. The off-diagonal
conditional covariances of the physical variables $\phi$ are nonnegative
at real sources: the conditional density lives on a product of sign
half-lines and has mixed log-density derivative $J_{xy}\ge0$, so the
FKG lattice condition applies. They are $O(g^{-2})$ in absolute row sum.
Radial covariances can instead have either sign, since
$\operatorname{Cov}(\phi_x,\phi_y\mid s)=s_xs_y
\operatorname{Cov}(r_x,r_y\mid s)$. This corrects the earlier wording
which conflated physical and radial covariances; the absolute estimates
and all arguments using them are unchanged.

## 4. Bounded-tilt concentration of the conditional noise

Let

$$
v_w=\left(\frac1{8g}+\frac C{g^2}\right)\|w\|_2^2,
\qquad b_w=\|w\|_\infty.
$$

At every real source $|h_x|\le1$, the symmetric covariance matrix has
operator norm at most $1/(8g)+C/g^2$, by its absolute row bound. Taylor's
formula along $h=tw$ therefore gives

$$
\begin{aligned}
\log\mathbb E_s e^{tN_w}
&=L_s(tw)-L_s(0)-t\nabla L_s(0)\cdot w\\
&\le\frac12v_wt^2,
\qquad |t|b_w\le1.
\end{aligned}
\tag{SM13}
$$

This uses a real tilt segment; holomorphic control was needed to justify its
uniform Hessian estimate. For $0<t<1/b_w$, the right-hand side of SM13 is
also bounded by $v_wt^2/[2(1-b_wt)]$. The elementary Chernoff optimization
for this bound yields

$$
\mathbb P_s\left(|N_w|\ge\sqrt{2v_wu}+b_wu\right)
\le2e^{-u},\qquad u>0.
\tag{SM14}
$$

The case $w=0$ is trivial. Integrating this tail gives SM4. Since every
constant is uniform in the sign record, the same moment bound holds after
averaging over its actual soft-spin sign marginal. Adding the deterministic
conditional-mean errors from SM1 proves SM5.

The construction also passes to free-box thermodynamic limits for $g\ge g_0$.
The cluster tails make each $m_x(s)$ converge uniformly as a boundary recedes;
the finite-box conditional identities then pass against every local sign
test. Summable coefficient fields can be included by $L^p$ approximation,
using the volume-independent moment bound in
[critical-window.md](critical-window.md), Lemma 3.1. No assumption about
uniqueness or decay of correlations of the retained signs is needed.

## 5. Consequences for shrinking lattice sources

For a trial exponent $\Delta\in(1/2,1)$, a fixed $c>0$, and a fixed real
Schwartz function $f$, put $w_x=c\,a^{3-\Delta}f(ax)$. Uniformly for
$0<a\le1$,

$$
\|w\|_1\le C_fa^{-\Delta},\qquad
\|w\|_2\le C_fa^{3/2-\Delta},\qquad
\|w\|_\infty\le C_fa^{3-\Delta}.
\tag{SM15}
$$

Thus the uncorrected source comparison has the bound

$$
\left\|\sum_xw_x\phi_x-\sum_xw_xs_x\right\|_p
\le C_{p,f}\left(
\frac{a^{3/2-\Delta}}{\sqrt g}+a^{3-\Delta}
+\frac{a^{-\Delta}}g\right).
\tag{SM16}
$$

It tends to zero if $g(a)a^{\Delta}\to\infty$. With the exact first-order
matched source in SM3, the last term improves to $a^{-\Delta}/g^2$, so the
sufficient condition becomes

$$
g(a)^2a^{\Delta}\longrightarrow\infty.
\tag{SM17}
$$

In both cases $g(a)\ge g_0$ is understood. The centered amplitude noise
already vanishes for fixed $g\ge g_0$ because $\Delta<3/2$; the joint-window
conditions here pay for the worst-case bias of the conditional mean.

These sufficient windows improve the direct Minkowski estimate
$g(a)a^{2\Delta}\to\infty$ in `critical-window.md`. They are statements
about a coupling of the soft field with its own sign field. They do not pay
for changing the sign interaction, moving $\beta$ to a soft critical
parameter, or replacing a finite box by the prescribed critical infinite
volume state. Comparing the sign marginal with the first-order truncated
action still has the separate $|V|/g^2$ cost in LE26.

For all fixed finite lists of test functions, SM16–SM17 give $L^p$
differences tending to zero for every fixed $p$. If one field family has
uniform moments of every fixed order, Hölder's inequality transfers all
mixed moments to the other. Neither source matching nor its contact
covariance proves those field-scale moment bounds, a positive fourth-order
defect, pure-power normalization, or a conformal scaling limit.

## Dependencies and next use

- The proof uses the explicit local amplitude cluster construction
  LE5–LE22 in [local-effective-action.md](local-effective-action.md), together
  with its cited abstract cluster theorem. SM6–SM8 supply the additional
  complex-source argument needed for differentiation.
- The conditional mean correction is the microscopic source map LE25.
  It is not the final critical field-amplitude constant: subsequent
  renormalization scales can contribute further normalization.
- The remaining task is to control the response of the retained critical
  signs to the local effective action. The vanishing conditional amplitude
  noise does not settle that task or establish a common infrared limit.
