# Integrable normalization drift under exact scalar decimation

Date: 2026-10-28 (America/Los_Angeles). Research unit: Phase 2,
session 6, direction 6. Starting repository commit:
`9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`.

This is an exploratory derivation for the exact model in
[the problem](../input/problem.md). The complete unit ENTRY.md was
read. The input pressure comparison below is adopted from the
concurrent session-2 manuscript; its cell-flow proof is not independently
rechecked here. The new result controls the derivative of the
normalization transfer, not the drift of either normalization toward
an unknown fixed exponent.

## 1. Exact objects and the imported estimate

Let P be the homogeneous magnetic pressure of the prescribed critical
nearest-neighbor Ising free state. Let nu_L be its exact marginal
tau_z=sigma_(Lz), for a fixed integer L>=2. The pressure per retained
site is P_dec,L. Convert back to original volume and source units by

\[
 Q_L(h)=L^{-3}P_{\mathrm{dec},L}(L^3h),\qquad
 K=\sqrt{\frac{29}{2\beta_c}}.
 \tag{DT1}
\]

The existing [leading decimation-pressure estimate][bdp], BDP4,
gives, for every h>=0 and integer L>=2,

\[
 P(h)\le Q_L(h)\le
       \bigl(\sqrt{P(h)}+K hL^{3/2}\bigr)^2.
 \tag{DT2}
\]

Its source-flow constant and the fact that nu_L is the actual marginal
are part of this imported input. Introduce its dimensionless error

\[
 D_L(h)=K L^{3/2}\frac{h}{\sqrt{P(h)}}.
 \tag{DT3}
\]

Thus 0<=Q_L/P-1<=2D_L+D_L^2. The already established critical
magnetic lower bound has the form

\[
 P(h)\ge A h^{4/3},\qquad 0<h\le h_0,
 \tag{DT4}
\]

with A>0. Its primary source is Duminil-Copin--Tassion,
Proposition 2.3 and Section 2.6: the small-field magnetization bound
M(h)>=c h^(1/3), integrated from zero. Only its small-h form is used.
In particular D_L(h)<=K A^(-1/2)L^(3/2)h^(1/3).

## 2. Elementary pressure regularity needed for differentiation

For F=P or F=Q_L, convexity and GHS along the nonnegative source ray
give

\[
 F\ge0,\quad F(0)=0,\quad F'>0,\quad
 F'\text{ is nondecreasing and concave},\qquad
 1\le E_F(h):=\frac{hF'(h)}{F(h)}\le2.
 \tag{DT5}
\]

For Q_L these facts follow by taking the thermodynamic limit of the
finite sparse-source MGFs used to define it. This does not require a
pair-interaction presentation of the retained marginal: the finite
source ray is nonnegative in the original Ising model.

There is no differentiation-through-limit gap at positive h. At
finite volume the same GHS argument gives

\[
 0\le F_n''(h)\le \frac{F_n'(h)}{h}
                 \le\frac{2F_n(h)}{h^2}.
 \tag{DT6}
\]

Both per-original-volume source pressures satisfy F_n(h)<=h.
Consequently the derivatives are equicontinuous on each compact
positive-field interval, and convergence of the convex functions
identifies their derivative limits. Thus F is C^1 there, F' is
locally Lipschitz and concave, and DT6 holds almost everywhere.
This regularity is sufficient for every integration below.

For P specifically, writing R(h)=hP''(h)/P'(h) gives 0<=R<=1
almost everywhere and

\[
 \frac{d E_P}{d\log h}=E_P(1+R-E_P),\qquad
 -2\le\frac{dE_P}{d\log h}\le1.
 \tag{DT7}
\]

The same identity is developed in [pressure-phase-control.md](pressure-phase-control.md).
In particular E_P is 2-Lipschitz in log h. Also

\[
 0\le\frac{d\log D_L(h)}{d\log h}
      =1-\frac{E_P(h)}2\le\frac12.
 \tag{DT8}
\]

Hence D_L is increasing and D_L(th)<=sqrt(t)D_L(h) for t>=1.

## 3. A derivative-stable version of the pressure comparison

**Proposition.** If D=D_L(h)<=1/4, then

\[
 \boxed{\left|E_{Q_L}(h)-E_P(h)\right|\le20\sqrt D.}
 \tag{DT9}
\]

The constant is intentionally not optimized. Unlike a bare relative
pressure equivalence, this estimate controls the logarithmic derivative.

**Proof.** Set delta=sqrt(D)<=1/2 and y_+=(1+delta)h,
y_-=(1-delta)h. By convexity of Q=Q_L,

\[
 \frac{Q(h)-Q(y_-)}{\delta h}\le Q'(h)
             \le\frac{Q(y_+)-Q(h)}{\delta h}.
 \tag{DT10}
\]

On [h/2,3h/2], DT8 gives D_L(y)<=sqrt(3/2)D. Therefore

\[
 0\le Q(y)-P(y)\le4D P(y).
 \tag{DT11}
\]

The actual GHS scale bound gives P(y_+)<=9P(h)/4, while
P(y_-)<=P(h). Use Q(h)>=P(h) in both appropriate sides of
DT10. It follows that Q'(h) is between the backward P secant
minus 4DP(h)/(delta h) and the forward P secant plus
9DP(h)/(delta h).

By DT6, throughout [h/2,h] we have
P''(y)<=8P(h)/h^2. Throughout [h,3h/2], the monotonicity
of P(y)/y^2 gives P''(y)<=2P(h)/h^2. Integrating the
second-derivative bound against the secant's triangular kernel gives

\[
 \frac{h|Q'(h)-P'(h)|}{P(h)}
 \le 4\delta+\frac{9D}{\delta}=13\sqrt D.
 \tag{DT12}
\]

Finally Q/P-1<=3D, Q>=P and E_P<=2 imply

\[
 |E_Q-E_P|
 \le\frac{h|Q'-P'|}{P}
       +E_P\frac{Q-P}{Q}
 \le13\sqrt D+6D\le20\sqrt D.
\]

This proves DT9. All estimates use actual pressures; no critical
exponent or scaling-limit hypothesis enters. The square-root loss
comes from optimizing the secant window against the pressure error.

## 4. Inversion preserves an integrable derivative error

Define two inverse normalizers at the same original physical mesh:

\[
 b(a)=P^{-1}(a^3),\qquad
 \beta_L(a)=Q_L^{-1}(a^3),\qquad
 d_L(a)=D_L(b(a)).
 \tag{DT13}
\]

The symbol beta_L here denotes a normalizer, not an inverse temperature.
Since Q_L is continuous, strictly increasing and unbounded, its inverse
exists. DT2 and convexity of Q_L yield

\[
 \boxed{
 \frac{b(a)}{(1+d_L(a))^2}\le\beta_L(a)\le b(a),
 \qquad
 \left|\log\frac{\beta_L(a)}{b(a)}\right|\le2d_L(a).
 }
 \tag{DT14}
\]

Indeed, Q_L(b(a))<=a^3(1+d_L)^2 and
Q_L(theta b)<=theta Q_L(b) for 0<=theta<=1. Choose
theta=(1+d_L)^(-2). The other inequality follows from Q_L>=P.

Write q_P(a)=dlog b/dlog a and q_Q,L(a)=dlog beta_L/dlog a.
Implicit differentiation gives

\[
 q_P(a)=\frac3{E_P(b(a))},\qquad
 q_{Q,L}(a)=\frac3{E_{Q_L}(\beta_L(a))}.
 \tag{DT15}
\]

For d_L(a)<=1/4, monotonicity of D_L, DT9 at beta_L(a),
the log-Lipschitz bound DT7, and DT14 give

\[
 \begin{aligned}
 |E_{Q_L}(\beta_L(a))-E_P(b(a))|
 &\le20\sqrt{d_L(a)}+4d_L(a)\\
 &\le24\sqrt{d_L(a)}.
 \end{aligned}
\]

Both elasticities are at least one. Consequently

\[
 \boxed{
 \left|\frac{d}{d\log a}\log\frac{\beta_L(a)}{b(a)}\right|
 =|q_{Q,L}(a)-q_P(a)|
 \le72\sqrt{d_L(a)}.
 }
 \tag{DT16}
\]

The magnetic lower bound DT4 gives b(a)<=A^(-3/4)a^(9/4), so

\[
 d_L(a)=K L^{3/2}\frac{b(a)}{a^{3/2}}
        \le C_0 L^{3/2}a^{3/4},\qquad
 C_0=K A^{-3/4}.
 \tag{DT17}
\]

Thus, for every fixed L and sufficiently small a,

\[
 \left|\log\frac{\beta_L(a)}{b(a)}\right|
       \le2C_0L^{3/2}a^{3/4},
 \qquad
 |q_{Q,L}(a)-q_P(a)|
       \le72\sqrt{C_0}L^{3/4}a^{3/8}.
 \tag{DT18}
\]

In particular the difference of the effective dimensions is absolutely
integrable on logarithmic scales:

\[
 \boxed{
 \int_0^{a_0}|q_{Q,L}(a)-q_P(a)|\,\frac{da}{a}
 \le192\sqrt{C_0}L^{3/4}a_0^{3/8}<\infty,
 }
 \tag{DT19}
\]

provided DT4 applies and C_0 L^(3/2)a_0^(3/4)<=1/4.
This is an actual integrable error, with a specified source and exponent.

## 5. What this transfers, and what it leaves open

For any candidate fixed q, without assuming its existence as an index,
DT14 implies

\[
 \frac{b(a)}{a^q}\longrightarrow\ell\in(0,\infty)
 \quad\Longleftrightarrow\quad
 \frac{\beta_L(a)}{a^q}\longrightarrow\ell.
 \tag{DT20}
\]

Regular variation of one normalizer is likewise equivalent to regular
variation of the other with the same index, because beta_L/b->1.
DT19 supplies the stronger equivalence of absolute drift criteria:

\[
 \int_0^{a_0}|q_P(a)-q|\frac{da}{a}<\infty
 \quad\Longleftrightarrow\quad
 \int_0^{a_0}|q_{Q,L}(a)-q|\frac{da}{a}<\infty.
 \tag{DT21}
\]

The retained-site normalizer is b_dec,L(s)=P_dec,L^(-1)(s^3).
Accounting for both physical mesh and source density is essential:

\[
 b_{\mathrm{dec},L}(La)=L^3\beta_L(a),\qquad
 \frac{b_{\mathrm{dec},L}(La)}{(La)^q}
 =L^{3-q}\frac{\beta_L(a)}{a^q}.
 \tag{DT22}
\]

If a fixed amplitude exists, it therefore changes by L^(3-q) in
retained-site units. The effective dimension is compared after the
same conversion, not by comparing mismatched mesh arguments.

There is also a useful increasing-period statement. At geometric
meshes a_n=a_0 rho^n, 0<rho<1, choose integers
L_n<=C a_n^(-alpha), with alpha<1/2. The value errors in DT18
and the **frozen-L_n derivative errors** in DT16 are summable:

\[
 d_{L_n}(a_n)=O(a_n^{3/4-3\alpha/2}),\qquad
 |q_{Q,L_n}(a_n)-q_P(a_n)|
       =O(a_n^{3/8-3\alpha/4}).
 \tag{DT23}
\]

This does not differentiate a discontinuous schedule L(a), and it
does not estimate a chain of repeated approximations by multiplying
independent error factors. Each estimate is for the exact total
decimation L_n of the same original state.

**Remaining gap.** DT19 pays the change of representation. It does
not bound q_P-q, q_Q,L-q, or choose q. An uncontrolled slow drift
may be shared by both exact descriptions. To close direction 6
through coarse local actions, one still needs convergence or a
summable stability estimate for the retained critical law itself.
The error paid here can then be transferred to the original model
without introducing another logarithmic-amplitude obstruction.

## 6. Sources and status

* [Session-2 decimation pressure][bdp], BDP1--BDP18, source blob
  `60bbf649712a1209f75edee0a1ca282097e7cd7e`: adopted exact marginal,
  source/volume conventions, thermodynamic existence, cell-flow
  constant and DT2. No independent re-certification is claimed.
* [Session-2 source growth][sg], SG7--SG9: the actual pressure and
  GHS inequalities. The finite sparse-source ray justifies their
  use for Q_L as explained above.
* [Duminil-Copin--Tassion][dct], Proposition 2.3 and Section 2.6:
  primary magnetic lower bound, used only near zero field.
* [Pressure phase control](pressure-phase-control.md): companion
  derivation of the elasticity ODE and interpolation criteria.
* DT9, DT14--DT23 are the new deductions of this note. They are
  exploratory written proofs, not independent audits or claimed
  solutions of the full conformal-limit problem.

[bdp]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-decimation-pressure.md
[sg]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md
[dct]: https://arxiv.org/html/1502.03050v3
