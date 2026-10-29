# Wired mass concentration and sparse boundary detection

Date: 2026-10-28 (America/Los_Angeles). Baseline: main
`9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`.
This note works in the prescribed critical nearest-neighbor model.
It strengthens the variance estimate for the ordinary boundary-connected
FK mass to a two-sided concentration estimate and a one-number detection
formula. It does not bound the standardized boundary mean.

## 1. Outcome

Use the definitions of SB1--SB16 in
[scalar-boundary-entropy.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/scalar-boundary-entropy.md).
Thus the interior is `B_R`, the plus box is `B_(2R)`, and

\[
S_R=\sum_{x\in B_R}\sigma_x,\qquad
V_R=\operatorname{Var}_{\mu}(S_R),\qquad
m_R=\nu_R(S_R),\qquad u_R=m_R/\sqrt{V_R}.
\tag{WM1}
\]

The variance is always from the infinite-volume critical free state
`mu`. Let `W_R` count the vertices of `B_R` connected by actual FK edges
to the exterior neighbor layer of `B_(2R)`. The exterior is pinned plus;
no additional inner shell is pinned.

The following estimates hold for every integer `R>=1`:

\[
\boxed{
\log\mathbb E_{\rm FK}e^{\lambda(W_R-m_R)}
\le\frac12V_R\lambda^2\qquad(\lambda\in\mathbb R).
}
\tag{WM2}
\]

For a fixed dimensionless detection strength `t>0`, define

\[
Q_R(t)=\mathbb E_{\rm FK}
             e^{-tW_R/\sqrt{V_R}},\qquad
c_R(t)=-\frac1t\log Q_R(t).
\tag{WM3}
\]

Then

\[
\boxed{
e^{-tu_R}\le Q_R(t)\le
\min\{1,e^{-tu_R+t^2/2}\},\qquad
\max\{0,u_R-t/2\}\le c_R(t)\le u_R.
}
\tag{WM4}
\]

Thus one fixed sparse detection experiment determines the standardized
mean up to the additive error `t/2`. This is a quantitative interface,
not a proof that the detection probability stays positive at large radii.

## 2. Centered concentration in the actual plus measure

On the finite graph `B_(2R)`, encode the ordinary plus boundary by its
nonnegative boundary fields. For arbitrary real `z`, a further source
`z S_R` may make some fields negative. The published
Ding--Song--Sun covariance inequality, Corollary 1.3, applies to these
arbitrary inhomogeneous real fields. Its entrywise comparison, summed
with the nonnegative coefficients of `S_R`, gives

\[
\operatorname{Var}_{\nu_{R,z}}(S_R)
\le\operatorname{Var}_{B_{2R},{\rm f},0}(S_R)
\le V_R.
\tag{WM5}
\]

The last inequality is zero-field ferromagnetic volume comparison.
If `K_R(z)=log nu_R(exp(z S_R))`, then `K_R''(z)` is the left side of
WM5, `K_R(0)=0`, and `K_R'(0)=m_R`. Taylor's integral formula for both
signs of `z` proves

\[
\log\nu_R(e^{z(S_R-m_R)})\le\tfrac12 V_R z^2.
\tag{WM6}
\]

GHS in nonnegative fields alone would not justify the negative-source
part of this argument. The arbitrary-field covariance theorem is used
at exactly that point. No signed matrix order is needed: all block
weights in the covariance sum are nonnegative.

## 3. Conditional cluster coloring transfers the whole bound

In the ordinary plus Edwards--Sokal coupling, conditional on the FK
edges `omega`, every physical cluster meeting the exterior plus layer
has sign plus, while the other clusters have independent fair signs.
Consequently

\[
\mathbb E[S_R\mid\omega]=W_R,
\qquad \mathbb E_{\rm FK}W_R=m_R.
\tag{WM7}
\]

Conditional Jensen applied to the convex exponential gives, for every
real `lambda`,

\[
\mathbb E_{\rm FK}e^{\lambda(W_R-m_R)}
\le\nu_R(e^{\lambda(S_R-m_R)}).
\tag{WM8}
\]

Combining WM6 and WM8 proves WM2. More generally, the centered wired
mass is below the centered spin sum in convex order. The familiar
variance estimate in SB14 is one consequence; WM2 also controls the
entire centered Laplace transform.

The proof works unchanged for any finite nonnegative weight vector
`w` supported inside the observation region, with
`S_w=sum_x w_x sigma_x`, `W_w=sum_x w_x 1_{x connected to exterior}`,
and `V_w=Var_mu(S_w)`. It does not assert the same comparison with
`V_w` for arbitrary signed weights: the entrywise covariance bound
would not justify that step.

Optimizing WM2 gives the two one-sided tails

\[
\Pr\{W_R-m_R\ge r\sqrt{V_R}\}\le e^{-r^2/2},\qquad
\Pr\{W_R-m_R\le-r\sqrt{V_R}\}\le e^{-r^2/2}
\quad(r>0).
\tag{WM9}
\]

In particular, the lower-quantile premise
`Pr{W_R<=K sqrt(V_R)}>=epsilon`, with `0<epsilon<=1`, implies

\[
\boxed{u_R\le K+\sqrt{2\log(1/\varepsilon)}.}
\tag{WM10}
\]

If `u_R<=K` this is immediate; otherwise apply the lower tail at
`r=u_R-K`. The case `epsilon=1` also follows directly from the mean.
This improves the Cantelli constant in SB16. Conversely, `u_R<=U`
implies `Pr{W_R<=(U+r)sqrt(V_R)}>=1-exp(-r^2/2)` for every `r>0`.

## 4. An exact sparse-mark interpretation

Independently of the unchanged original FK configuration, mark every
vertex of `B_R` with Bernoulli probability

\[
\pi_R(t)=1-e^{-t/\sqrt{V_R}}.
\tag{WM11}
\]

Conditional on the FK edges, the probability that no marked vertex
belongs to an exterior-connected cluster is
`(1-pi_R(t))^(W_R)=exp(-t W_R/sqrt(V_R))`. Therefore

\[
\boxed{Q_R(t)=
\Pr\{\text{no marked interior vertex is FK-connected to the exterior}\}.}
\tag{WM12}
\]

This experiment allows the wired cluster to enter the observation box.
The marks are an independent diagnostic and do not tilt the FK law or
change the physical bond parameter.

Jensen gives `Q_R(t)>=exp(-t u_R)`. Apply WM2 at
`lambda=-t/sqrt(V_R)` for the upper bound. This proves WM4.
For fixed `t`, a detection-survival bound `Q_R(t)>=eta>0` gives

\[
u_R\le\frac{-\log\eta}{t}+\frac t2.
\tag{WM13}
\]

Such a bound is another sufficient input for the original pressure
bridge. Small marking probability alone is insufficient: the number
of candidate vertices grows with `R`, and no lower bound for WM12 is
inferred from `pi_R(t)` tending to zero.

## 5. Averaged cost on the same spatial grid

Take exactly the radii
`r_j=floor(2^(j+j_0)/3)` used in Theorem PS-B of
[pressure-scale.md](pressure-scale.md). At `t=1`, WM4 gives

\[
0\le\log(1+u_R)-\log(1+c_R(1))\le\log(3/2).
\tag{WM14}
\]

Hence the following two finite-prefix liminf bounds are equivalent:

\[
\begin{split}
&\liminf_{N\to\infty}\frac1N
  \sum_{j=1}^N\log(1+u_{r_j})<\infty,\\
&\liminf_{N\to\infty}\frac1N
  \sum_{j=1}^N\log(1-\log Q_{r_j}(1))<\infty.
\end{split}
\tag{WM15}
\]

Here `c_R(1)=-log Q_R(1)>=0`, so the second logarithm is defined.
Either would supply the averaged hypothesis of PS-B and therefore
a selected nonzero non-Gaussian pressure tangent with the stated
moment convergence. Neither bound in WM15 has been proved.

There is also a direct FK log-mass version that needs only SB14.
For `Z_R=W_R/sqrt(V_R)`, its variance is at most one. Since
`f(z)=log(1+z)` has `-1<=f''(z)<=0` on `z>=0`, Taylor's lower bound
and Jensen yield

\[
\boxed{
0\le\log(1+u_R)
 -\mathbb E_{\rm FK}\log(1+Z_R)\le\tfrac12.
}
\tag{WM16}
\]

Thus the finite averaged cost in WM15 is also equivalent to a finite
liminf of the prefix averages of
`E_FK log(1+W_(r_j)/sqrt(V_(r_j)))`. This equivalence makes it possible
to pursue the averaged target through actual cluster mass, without
replacing the required free-state denominator.

## 6. Remaining estimate

The unconditional result is concentration around the actual mean,
and the detection cost approximates that same mean in fluctuation
units. Concentration does not locate the mean. If `u_R` grows, WM9
instead says that the boundary mass is concentrated far above the
bulk fluctuation scale.

The new useful geometric target is WM12 on sufficiently many of the
prescribed scales, or the averaged cost WM15/WM16. A proof using an
annulus exploration must control the induced boundary partitions;
independent marks do not make FK annuli independent. No three-dimensional
crossing estimate, pressure noncollapse, fixed pure-power normalization,
or conformal covariance is asserted here.

## Source

- Ding--Song--Sun, *A New Correlation Inequality for Ising Models with
  External Fields*, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
  Corollary 1.3, equation (1.4): the arbitrary-field entrywise covariance
  bound in WM5. The primary source was read at this exact scope.
- [scalar-boundary-entropy.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/scalar-boundary-entropy.md),
  baseline above, SB1--SB16: original normalization, plus-box convention,
  Edwards--Sokal conditional mean and variance, and the pressure bridge.
- [boundary-response.md](boundary-response.md), BR5--BR8: the same
  arbitrary-field input yields centered two-sided concentration along
  positive boundary-source paths. This note applies it to the endpoint
  and transfers it to FK mass by conditional expectation.
- [pressure-scale.md](pressure-scale.md), PS-B and PS23: the discrete
  spatial-record matching and averaged-cost implication used in Section 5.
  The geometric premise stays open in both notes.

All displayed deductions are written here. No independent audit,
formal verification, or external novelty claim is made.
