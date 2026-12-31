# Full-strength Mellin transfer through the actual nonlinear retained source

Date: 2026-10-27, America/Los_Angeles. Sixth continuation batch, from main `9511aeb7d09e57e4bb755330e9caa0b088659833`.

The complete root `AGENTS.md`, unit `ENTRY.md`, and current status were reread. This manuscript advances the fractional-source route by paying an error for the **actual nonlinear conditional predictor**, including all magnetic strengths in the Mellin integral. It does not assume that a retained law is Ising, that its predictor has Lee--Yang zeros, or that the original pure-power variance is bounded.

The read-only session-2 manuscripts `replica-geometry.md` and `retained-flow.md` already prove quadratic fixed-strength conditional-projection errors, fourth-order retained-record information errors, and the deterministic block-flow estimate. Those results are inputs, not new claims here. The new step is an explicit dependence on an arbitrary real strength, using the original sub-Gaussian proxy even when it grows with the mesh. This yields a polynomial error for the **complete** variance-subtracted Mellin functional and for finite-radius positive-source production.

## 1. Main original-model conclusions

Let the underlying law be precisely the prescribed critical infinite-volume free Ising state. Fix the original candidate exponent `1/2<Delta<1`, a fixed positive constant `c`, and a nonnegative smooth source `f`. Schwartz sources are allowed; the Poisson profiles used in this unit are also covered by the summable derivative conditions stated in Section 7. Keep the original field

\[
X_a(f)=ca^{3-\Delta}\sum_x f(ax)\sigma_x.
\tag{T1}
\]

Partition the fine lattice into deterministic cubes of physical side `ell_a` and retain their polynomial spin moments through a fixed degree `k`. Let `\mathcal Q_a` be this actual record and

\[
Y_a(f)=E[X_a(f)\mid\mathcal Q_a].
\tag{T2}
\]

The predictor is generally nonlinear in the retained variables. For `ell_a` comparable to `a^theta`, put

\[
\gamma=(2k+4)\theta+2-4\Delta.
\tag{T3}
\]

When `gamma>0`, the following original-model estimates hold along **all sufficiently small real meshes**:

\[
\boxed{
0\leq\log\frac{Ee^{tX_a(f)}}{Ee^{tY_a(f)}}
\leq C_{f,c,\Delta,k,T}a^\gamma
\qquad(|t|\leq T).
}
\tag{T4}
\]

The two true probability laws on the full original spin configuration, tilted respectively by `tX_a` and by `tY_a`, have the sum of their relative entropies `O_T(a^gamma)`. Their retained-record marginals have the sum of their relative entropies `O_T(a^{2gamma})`. More explicitly, the bounds remain small on every strength window

\[
|t|\leq T_a,
\qquad T_a=o(a^{-\gamma/4}).
\tag{T5}
\]

These conclusions do **not** require bounded `Var X_a`: the actual infrared bound allows it to grow as `a^{1-2Delta}`. The result pays the error in integrating the source, rather than asserting that its pressure or its moments converge.

For `2<p<4`, define the generalized even Mellin functional of a centered random variable `U` by

\[
\begin{aligned}
P_U^{\rm ev}(t)&=\tfrac12\log Ee^{tU}
                  +\tfrac12\log Ee^{-tU},\\
\mathfrak F_p(U)&=\frac1{c_p}\int_0^\infty
 \left\{\frac{t^2\operatorname{Var}U}{2}
                 -P_U^{\rm ev}(t)\right\}t^{-p-1}\,dt,
\qquad c_p=-\frac\pi{p\sin(\pi p/2)}.
\end{aligned}
\tag{T6}
\]

For the original positive Ising source, `mathfrak F_p(X_a)` is exactly the established `F_p(w_a)`. For `Y_a`, the integral is a well-defined real number which may be negative; it is **not** assigned an unproved root spectrum. The new full-strength estimate is

\[
\boxed{
|F_p(w_a)-\mathfrak F_p(Y_a(f))|
\leq C_{p,f,c,\Delta,k}a^{\gamma p/4}.
}
\tag{T7}
\]

In particular, retain only block sums (`k=0`) at physical block side `ell_a` comparable to `a^{1/2}`. Then the entire original range `1/2<Delta<1` is covered:

\[
\boxed{
\gamma=4(1-\Delta)>0,
\qquad
|F_p(w_a)-\mathfrak F_p(Y_a)|=O(a^{p(1-\Delta)}).
}
\tag{T8}
\]

This keeps the prescribed pure-power source amplitude unchanged. No variance normalization or pressure normalization is substituted in (T4)--(T8).

A second actual application uses variance-one sources. The already proved session-2 susceptibility lower bound supplies

\[
\boxed{
\ell_a\asymp a^{1/3},\ k=0,
\quad |F_p(X_a/\sqrt{\operatorname{Var}X_a})
       -\mathfrak F_p(E[X_a/\sqrt{\operatorname{Var}X_a}\mid\mathcal Q_a])|
=O(a^{p/6}).
}
\tag{T9}
\]

This second normalization is used only for a shape comparison. Section 8 keeps it distinct from the original fixed-amplitude obligation.

## 2. A conditional-projection theorem with a variable Gaussian proxy

The analytic step is not restricted to Ising. Work on one probability space. Let `X` be centered, `Y=E[X|Q]`, and `R=X-Y`. Suppose

\[
Ee^{sX}\leq e^{A s^2/2},\qquad
Ee^{sR}\leq e^{\epsilon^2s^2/2}
\quad(s\in\mathbb R),
\qquad 0<\epsilon\leq\sqrt A.
\tag{T10}
\]

Here `A` is a proxy, not necessarily `Var X`. It may depend on the mesh and diverge. If `epsilon=0`, every result below is exact with zero error. The applications can choose a deterministic upper proxy so that the displayed ordering holds for small meshes.

Conditional Jensen gives the same proxy `A` for `Y`. For

\[
H_u=Y+uR=(1-u)Y+uX,\qquad0\leq u\leq1,
\]

Hölder gives

\[
Ee^{sH_u}\leq(Ee^{sY})^{1-u}(Ee^{sX})^u
\leq e^{As^2/2}.
\tag{T11}
\]

All these variables are centered. Conditional orthogonality also gives the exact variance identity

\[
\delta^2:=ER^2
=\operatorname{Var}X-\operatorname{Var}Y,
\qquad0\leq\delta^2\leq\epsilon^2.
\tag{T12}
\]

For positive Ising `X`, the accepted nonnegative-field covariance bound, integrated twice along its source ray, permits `A=Var X`. For the pure-power application we use an explicit infrared upper bound on this variance. No Lee--Yang input concerning `Y` or `H_u` is required.

### Two elementary entropy estimates

For a centered variable `H` with proxy `A`, let `mu_{tH}` denote its ordinary exponential tilt. Writing `P_H(t)=log E exp(tH)`, convexity and `P_H>=0` give

\[
D(\mu_{tH}\|\mu)
=tP_H'(t)-P_H(t)
\leq P_H(2t)-2P_H(t)
\leq2At^2.
\tag{T13}
\]

The negative-strength case follows by applying the positive-strength argument to `-H`.

The entropy variational inequality

\[
E_\nu F\leq D(\nu\|\mu)+\log E_\mu e^F
\tag{T14}
\]

is Jensen applied after changing density. Using `F=sR` and optimizing over either sign of `s` gives

\[
|E_\nu R|\leq\epsilon\sqrt{2D(\nu\|\mu)}.
\tag{T15}
\]

There is a convenient exponential-square estimate with an exact constant. Gaussian integration in the second bound of (T10) gives

\[
E\exp\!\left(\frac{R^2}{4\epsilon^2}\right)
\leq\sqrt2.
\tag{T16}
\]

Indeed, integrate `E exp(ZR/(sqrt(2)epsilon))` over an independent standard Gaussian `Z`. Apply (T14) with this square, and then (T13), to obtain

\[
\boxed{
\operatorname{Var}_{tH_u}R
\leq E_{tH_u}R^2
\leq\epsilon^2(2\log2+8At^2),
\qquad0\leq u\leq1.
}
\tag{T17}
\]

This estimate is polynomial in the source strength. A direct fixed-strength Hölder estimate would instead introduce an exponential of `At^2`, which is unsuitable when `A` grows or when the whole Mellin axis is integrated.

## 3. Exact source interpolation and information at growing strengths

Set

\[
d(t)=P_X(t)-P_Y(t)\geq0.
\]

The sign is conditional Jensen. The first derivative in the interpolation `u` vanishes at `u=0`, because `e^{tY}` is `Q`-measurable and `E[R|Q]=0`. Taylor's exact integral formula therefore gives

\[
\boxed{
d(t)=t^2\int_0^1(1-u)
            \operatorname{Var}_{tH_u}R\,du.
}
\tag{T18}
\]

By (T17), and separately by (T13)--(T15) applied to the first interpolation derivative,

\[
\boxed{
0\leq d(t)\leq
\min\{2\epsilon\sqrt A\,t^2,
       \epsilon^2t^2(\log2+4At^2)\},
\qquad t\in\mathbb R.
}
\tag{T19}
\]

These are relative partition-function bounds: `exp(d(t))` is the ratio of the two generating functions. A small logarithmic error is not claimed to be a small absolute generating-function error when the common generating functions are large.

### The full original probability space

Let

\[
\frac{d\mu_{tX}}{d\mu}=\frac{e^{tX}}{Ee^{tX}},
\qquad
\frac{d\mu_{tY}}{d\mu}=\frac{e^{tY}}{Ee^{tY}}.
\tag{T20}
\]

Both laws are on the full original space. The second changes only the retained-record density and leaves the original conditional law given `Q` unchanged. Exact entropy identities are

\[
\begin{aligned}
D(\mu_{tY}\|\mu_{tX})&=d(t),\\
D(\mu_{tX}\|\mu_{tY})
 &=t^2\int_0^1u\operatorname{Var}_{tH_u}R\,du.
\end{aligned}
\tag{T21}
\]

Their sum is `t E_{tX}R`. Thus

\[
\boxed{
D(\mu_{tY}\|\mu_{tX})+D(\mu_{tX}\|\mu_{tY})
\leq\min\{2\epsilon\sqrt A\,t^2,
           2\epsilon^2t^2(\log2+4At^2)\}.
}
\tag{T22}
\]

The fixed-strength quadratic information estimate was already obtained in session 2. The displayed uniform dependence on both `t` and a possibly divergent `A` is the additional estimate used here.

### The actual retained marginal, with its normalization retained

Let `nu_{tX}` and `nu_{tY}` be the pushforwards to `Q`. Put

\[
L(Q)=E[e^{tR}\mid Q]\geq1,
\qquad m=E_{\mu_{tY}}L\geq1.
\tag{T23}
\]

Then `d nu_{tX}/d nu_{tY}=L/m` exactly. Write

\[
h(t)=\epsilon^2t^2(1+At^2).
\tag{T24}
\]

An explicit whole-strength retained bound is

\[
\boxed{
\chi^2(\nu_{tX}\|\nu_{tY})
+\chi^2(\nu_{tY}\|\nu_{tX})
\leq\frac{512}{e}\,h(t)^2e^{16h(t)}.
}
\tag{T25}
\]

Consequently the same bound controls the sum of relative entropies, and retained total variation is at most `C h(t) exp(8h(t))`. The term `m` is not dropped from the actual density ratio.

Here is a direct proof. From (T16), Cauchy--Schwarz, `M_Y(t)>=1`, and its proxy `A`,

\[
E_{tY}\exp\!\left(\frac{R^2}{8\epsilon^2}\right)
\leq2^{1/4}e^{At^2}.
\]

Concavity of the power `1/(1+At^2)` then gives

\[
E_{tY}\exp\!\left(\frac{R^2}{K_t^2}\right)\leq e,
\qquad K_t^2=8\epsilon^2(1+At^2).
\tag{T26}
\]

Conditional centering gives
`0<=L-1<=(t^2/2)E[R^2 exp(|tR|)|Q]`. Conditional Jensen, under the actual `Y` tilt, bounds its squared expectation by
`(t^4/4)E_{tY}[R^4 exp(2|tR|)]`. The inequalities

\[
2|tR|\leq\frac{R^2}{2K_t^2}+2t^2K_t^2,
\qquad
u^2e^{u/2}\leq16e^{-2}e^u\quad(u\geq0)
\]

and (T26) imply

\[
E_{tY}[R^4e^{2|tR|}]
\leq16e^{-1}K_t^4 e^{2t^2K_t^2}.
\]

Finally the exact formulas

\[
\chi^2(\nu_{tX}\|\nu_{tY})=\frac{\operatorname{Var}_{tY}L}{m^2},
\qquad
\chi^2(\nu_{tY}\|\nu_{tX})
=E_{tY}\frac{(L-m)^2}{mL}
\]

are each at most `E_{tY}(L-1)^2`, because `L,m>=1`. Substitution proves (T25).

Thus, whenever `h(T_a)->0`, both full-space tilts and both retained marginals are close uniformly on `|t|<=T_a`. The original retained record and the original conditional law are used at every strength. No induced pairwise Hamiltonian is assumed.

## 4. The fourth-order compensation needed by the Mellin integral

The integral (T6) exists for every centered variable with a finite sub-Gaussian proxy. Near zero its even variance-subtracted pressure is `O(t^4)` by its moment expansion. At infinity both its even pressure and its quadratic variance term are between zero and `At^2/2`, so the absolute difference is at most `At^2/2`. These pay exactly `2<p<4`.

Define the variance-compensated difference

\[
B(t)=\frac{\delta^2t^2}{2}
      -\frac{d(t)+d(-t)}2.
\tag{T27}
\]

It is precisely the original-minus-predictor difference of the two integrands in (T6). The important uniform estimate is

\[
\boxed{
|B(t)|\leq
\min\left\{C_4\epsilon^2 A t^4,
            \frac52\epsilon\sqrt A\,t^2\right\},
\qquad C_4=512e.
}
\tag{T28}
\]

The particular numerical constant is deliberately conservative.

To prove the small-strength part, set `b_u(t)=Var_{tH_u}R`. Its second derivative is the actual fourth joint cumulant
`kappa_{tH_u}(R,R,H_u,H_u)`. For `|t|<=A^{-1/2}`, sub-Gaussian tails and Cauchy--Schwarz bound all mixed centered moments in this cumulant by a constant times `epsilon^2 A`, uniformly in `u`. A fully explicit estimate is as follows. A centered variable of proxy `s^2` has eighth moment at most `768 s^8`, by integrating its two-sided Chernoff bound. Hence

\[
E_{tH_u}R^4\leq28e\epsilon^4,
\qquad E_{tH_u}H_u^4\leq28e A^2.
\]

Centering costs at most a factor `16`. Cauchy--Schwarz in the centered fourth moments then bounds the absolute fourth cumulant by `1792e epsilon^2 A`. The even part of `b_u(t)-b_u(0)` is therefore at most `896e epsilon^2 A t^2`. Insert this into (T18), use `b_u(0)=delta^2`, and integrate `1-u`; this gives `448e epsilon^2 A t^4`, which is covered by `C_4`.

For `|t|>=A^{-1/2}`, (T12) and the second bound of (T19) give directly

\[
|B(t)|\leq\epsilon^2t^2(\tfrac12+\log2+4At^2)
\leq6\epsilon^2A t^4.
\]

The global quadratic bound follows from the first bound in (T19), (T12), and `epsilon<=sqrt(A)`. This completes (T28). No sign of `B` has been assumed.

## 5. Complete Mellin error and finite-strength certificates

Put `beta=epsilon sqrt(A)`. Split the integral of (T28) at `t=beta^{-1/2}`. Both pieces are explicit, giving

\[
\boxed{
|\mathfrak F_p(X)-\mathfrak F_p(Y)|
\leq C_p\,(\epsilon\sqrt A)^{p/2},
\qquad
C_p=\frac1{c_p}
\left\{\frac{512e}{4-p}+\frac{5/2}{p-2}\right\}.
}
\tag{T29}
\]

This estimate is uniform in the number of spins, in the retained sigma-field, and in the number of intermediate conditional integrations. It depends on the residual of the **final true conditional projection**. The exact retained hierarchy from session 2 supplies that residual without summing separate stage errors.

The comparison uses the generalized integral for the predictor, not a root formula. In the Ising application the original `F_p` remains the existing nonnegative spectral functional.

For a finite upper strength `T`, define `mathfrak F_p^{<=T}` by restricting (T6) to `(0,T]`. Equation (T28) gives the sharper finite-window estimate

\[
\boxed{
|\mathfrak F_p^{\leq T}(X)-\mathfrak F_p^{\leq T}(Y)|
\leq\frac{512e}{c_p(4-p)}\epsilon^2A T^{4-p}.
}
\tag{T30}
\]

For a positive Ising `X`, its omitted Mellin tail is nonnegative and at most `Var(X) T^{2-p}/[2c_p(p-2)]`. Thus the actual finite-scale two-sided certificate is

\[
\begin{aligned}
\mathfrak F_p^{\leq T}(Y)-E_{p,T}
&\leq F_p(X),\\
F_p(X)
&\leq\mathfrak F_p^{\leq T}(Y)+E_{p,T}
 +\frac{\operatorname{Var}X}{2c_p(p-2)}T^{2-p},\\
E_{p,T}&=\frac{512e}{c_p(4-p)}\epsilon^2A T^{4-p}.
\end{aligned}
\tag{T31}
\]

The remaining variance in the upper tail can, if needed, be bounded by `Var Y+epsilon^2` using (T12). A positive lower value from the first line is therefore a valid original-source witness even when the predictor itself has no Lee--Yang property. The prior root interpolation can then turn that original `F_p` witness into a fourth-defect lower bound; that interpolation is not newly proved here. No scale-uniform positive witness has been established by this error estimate alone.

For completeness, the same bound controls a finite number of derivatives with respect to the fractional exponent. On each compact `I` inside `(2,4)` and for fixed `m`, differentiation of the Mellin weight gives

\[
|\partial_p^m\{\mathfrak F_p(X)-\mathfrak F_p(Y)\}|
\leq C_{I,m}\beta^{p/2}
 (1+|\log\beta|^m),\qquad p\in I.
\tag{T32}
\]

Indeed, substitute `s=sqrt(beta)t` in (T28); both integrable endpoint powers remain uniformly separated from their boundaries, and each derivative introduces only powers of `log s-(log beta)/2` and bounded derivatives of `1/c_p`. This is exponent-parameter stability, not an assertion about higher signed source Hessians.

## 6. Why the predictor must not be assigned a Lee--Yang spectrum

An actual three-spin example makes the scope distinction necessary. Take independent symmetric Ising spins and

\[
X=\sigma_1+\sigma_2+\sigma_3.
\]

Retain the value `X` when all three spins agree, and otherwise retain only a single common symbol. Equivalently retain `T=X 1_{|X|=3}`. Spin flip gives

\[
Y=E[X\mid T]=T,
\qquad
\Pr(Y=3)=\Pr(Y=-3)=\tfrac18,
\quad\Pr(Y=0)=\tfrac34.
\tag{T33}
\]

Consequently

\[
Ee^{tY}=\tfrac34+\tfrac14\cosh(3t),
\qquad\kappa_4(Y)=\frac{81}{16}>0.
\tag{T34}
\]

Its zeros are not confined to the imaginary axis: they solve `cosh(3z)=-3`. Also

\[
\lim_{p\uparrow4}\mathfrak F_p(Y)
=-\frac{\kappa_4(Y)}{12}=-\frac{27}{64}<0.
\tag{T35}
\]

The limit follows from the fourth Taylor term in (T6), with the bounded large-strength tail killed by `1/c_p`. Thus the generalized functional is negative for exponents sufficiently close to four. This is a genuine finite ferromagnetic Ising source and an actual conditional record; the issue is introduced by conditional prediction, not by an invented tensor or effective law.

The residual here is bounded by one and has a Gaussian proxy at most one, so it also lies within the transfer theorem. Positivity, convexity, and a root measure are asserted for the original positive source only. The estimates (T29)--(T31) are exactly what allows one to use the predictor without inheriting those false extra properties.

## 7. Paying the original pure-power estimates without a variance premise

The two adopted original-model inputs are explicit.

First, the critical infrared bound and the elementary convolution estimate used in session-2 `collective-response.md`, (CR13)--(CR14), give for fixed smooth `f` with adequate decay

\[
\sum_x|f(ax-z)|\leq C_fa^{-3},
\qquad
\sup_i\sum_x\frac{|f(ax-z)|}{1+|x-i|}
\leq C_fa^{-2}.
\tag{T36}
\]

Both constants are uniform in the real physical center `z`. For the second estimate, split at lattice distance `a^{-1}`: the inner part uses `||f||_infinity`, while the outer kernel is at most `a` and the first estimate applies. Hence

\[
\operatorname{Var}\left(\sum_x f(ax-z)\sigma_x\right)
\leq C_fa^{-5}.
\tag{T37}
\]

For positive coefficients, the original source is sub-Gaussian with its actual variance. At the unchanged pure-power normalization we may therefore use

\[
A_a=C_f a^{1-2\Delta}.
\tag{T38}
\]

This upper proxy is allowed to diverge. It is not a claimed asymptotic formula for the variance.

Second, the exact multipole/block-Neumann construction of session-2 `replica-geometry.md`, (RG31)--(RG36), gives for any deterministic scalar source normalizer `b_a`

\[
E\exp\{s(X_a-E[X_a\mid\mathcal Q_a])\}
\leq\exp(\epsilon_a^2s^2/2),
\qquad
\epsilon_a^2\leq
C_{k,f,\beta_c}b_a^2a^{-5}\ell_a^{2k+4}.
\tag{T39}
\]

Its proof retains a block Taylor polynomial and its block mean correction, solves the mean-zero residual using the internal Neumann Laplacian, and applies original-state Gaussian domination followed by conditional centering. The conditional predictor is the true one in the original infinite state. It is not the raw block polynomial.

For these multipole records the evenization in (T6) changes no actual source pressure. Global spin flip negates every retained moment, so it preserves the retained sigma-field; equivariance of conditional expectation gives `Y_a(-sigma)=-Y_a(sigma)`. Thus both `X_a` and `Y_a` are symmetric and `P^{ev}_{Y_a}(t)=log E exp(tY_a)`. The general even definition also permits other records without imposing this symmetry on the abstract theorem.

The scalar-normalizer dependence in (T39) is quadratic, so it applies to (T1) directly. One obtains

\[
\epsilon_a^2\leq C a^{1-2\Delta}\ell_a^{2k+4},
\qquad
A_a\epsilon_a^2\leq C a^{2-4\Delta}\ell_a^{2k+4}.
\tag{T40}
\]

For `ell_a` comparable to `a^theta`, the second exponent is precisely `gamma` in (T3). If `gamma>0`, then `epsilon_a^2` also tends to zero, and `epsilon_a<=sqrt(A_a)` for small meshes. Substitution into (T19), (T22), (T25), and (T29)--(T30) proves (T4)--(T8).

More explicitly,

\[
h_a(t)\leq
C\{a^{\gamma+2\Delta-1}t^2+a^\gamma t^4\}.
\tag{T41}
\]

This pays (T5). For block sums at `ell_a` comparable to `a^{1/2}`, it gives the particularly simple whole-strength budget

\[
h_a(t)\leq C\{a^{3-2\Delta}t^2
                       +a^{4(1-\Delta)}t^4\}.
\tag{T42}
\]

All constants are independent of the mesh. Integer or dyadic rounding of the fine block side changes them only by a fixed factor.

### Profile and uniformity scope

Schwartz decay is more than is needed here. It suffices that `f` and its derivatives through order `k+1` have bounds by `C(1+|x|)^{-m}` for some `m>3`. These pay both (T36) and the squared Taylor-remainder sum in (T39). In particular the Poisson profile `(2r/(r^2+|x-z|^2))^{3-Delta}` is admissible, uniformly for `r` in a compact positive interval and all real `z`.

For translations, the squared remainder proof sums weights centered at `z`, and `sum_x(1+|ax-z|)^{-2m}<=C a^{-3}` uniformly in `z`. Thus the same fixed aligned record can be used for every translated profile, with uniform residual constants. No translation invariance of the conditional predictor is asserted.

For a finite family of nonnegative profiles, these estimates are uniform over bounded sets of nonnegative source coefficients, with one common retained record. Homogeneity extends the corresponding scalar estimates to the whole positive cone with the explicit source-amplitude powers.

The unchanged session-2 statement (RG39) requires a further source budget to obtain its uniform absolute generating-function and all-cumulant conclusions at an unknown pure-power normalization. The present argument pays the **relative pressure, information, and full Mellin errors** from (T38)--(T40) without that additional premise. It does not infer bounded original generating functions, convergence of all derivatives, or convergence of the field from the error estimate.

## 8. Actual variance-one and pressure-normalized rates

The read-only session-2 `boundary-load.md`, (BL5)--(BL11), already derives from the published Duminil-Copin--Panis reflected-current inequality, MMS, and infrared control the unconditional bounds

\[
\chi_R\geq cR^{4/3},
\qquad\operatorname{Var}S_{B_R}\geq cR^{13/3}.
\tag{T43}
\]

That proof was read in full. Its separate upper-pressure hypothesis (BL3), subsequently excluded in `current-pressure.md`, is **not** used here. The bounds in (T43) are the unconditional part of that earlier manuscript and are not counted as new results.

For any nonzero nonnegative continuous profile `f`, there is a fixed physical ball on which it is bounded below by a positive number. A translated lattice box of radius comparable to `1/a` fits in that ball for every sufficiently small real mesh. Positivity of `G` and (T43) therefore give

\[
v_a(f):=\operatorname{Var}\sum_x f(ax)\sigma_x
\geq c_f a^{-13/3}.
\tag{T44}
\]

This estimate is uniform over real translations of the same profile. Define the actual variance-one source and its predictor by

\[
\widehat X_a(f)=v_a(f)^{-1/2}\sum_x f(ax)\sigma_x,
\qquad\widehat Y_a(f)=E[\widehat X_a(f)\mid\mathcal Q_a].
\tag{T45}
\]

Now `A=1`, while (T39) and (T44) give

\[
\boxed{
\epsilon_a^2\leq C_f a^{-2/3}\ell_a^{2k+4}.
}
\tag{T46}
\]

Thus for `ell_a` comparable to `a^theta` and
`gamma_v=(2k+4)theta-2/3>0`,

\[
\begin{aligned}
|F_p(\widehat X_a)-\mathfrak F_p(\widehat Y_a)|
  &=O(a^{\gamma_vp/4}),\\
|F_p^{\leq T}(\widehat X_a)
       -\mathfrak F_p^{\leq T}(\widehat Y_a)|
  &=O_T(a^{\gamma_v}),\\
h_a(t)&=O(a^{\gamma_v}t^2(1+t^2)).
\end{aligned}
\tag{T47}
\]

For block sums and `theta=1/3`, this is the explicit original-model package

\[
\boxed{
\epsilon_a^2=O(a^{2/3}),\quad
\text{full Mellin error}=O(a^{p/6}),\quad
\text{fixed-window error}=O(a^{2/3}),\quad
T_a=o(a^{-1/6}).
}
\tag{T48}
\]

The full-space relative entropy error at fixed strength is `O(a^{2/3})`, while the retained-record relative entropy error is `O(a^{4/3})`. These are estimates for the same actual predictor and record, not a fitted coarse Hamiltonian.

If the predictor is itself divided by its own standard deviation, the conclusion remains at the same order. Indeed
`Var(hat Y)=1-delta^2`, `delta^2<=epsilon^2`, and homogeneity gives an additional `O_p(epsilon^2)` change in its generalized Mellin value. Its absolute value is uniformly bounded under proxy one by the endpoint estimates for (T6). Since `p/2<2`, this additional error is no larger than the order in (T29).

For a fixed finite collection of nonnegative nonzero profiles, the variance-one conclusions are uniform on their positive coefficient simplex: at least one coefficient is at least the reciprocal of the number of profiles, which pays (T44) uniformly; the required derivative bounds are uniform on that simplex. Thus this is a comparison for every positive source in that finite-dimensional cone, rather than for a selected linear combination.

At the actual pressure normalizer `b_a=P^{-1}(a^3)`, the previously established uniform variance/source bounds permit a fixed proxy `A`. The older block-flow estimate is

\[
\epsilon_a^2=O(a^{\gamma_P}),
\qquad\gamma_P=(2k+4)\theta-\tfrac12>0.
\]

The new complete Mellin error is consequently `O(a^{gamma_P p/4})`. For block sums at `theta=1/3`, it is `O(a^{5p/24})`. This last statement is an **absolute** functional estimate and needs no positive limiting pressure-scale variance. A standardized shape claim at that normalization would still have to pay its variance denominator.

## 9. Finite spatial production survives the nonlinear projection

The preceding estimates are compatible with positive source mixing. Let `X_omega` be positive linear sources in the same original Ising law, mixed by a probability law `pi`. Suppose each has proxy at most `A`, and, for one fixed record `Q`, each residual
`R_omega=X_omega-E[X_omega|Q]` has proxy at most `epsilon^2`. Define

\[
\bar X=\int X_\omega\,\pi(d\omega),
\qquad
Y_\omega=E[X_\omega\mid Q],
\qquad\bar Y=E[\bar X\mid Q]
             =\int Y_\omega\,\pi(d\omega).
\tag{T49}
\]

Jensen shows that the averaged residual has the same Gaussian proxy `epsilon^2`; similarly `bar X` has proxy at most `A`. The original positive-source convexity, inherited from normalization-03, gives a nonnegative finite production

\[
\mathcal D_p=\int F_p(X_\omega)\,\pi(d\omega)-F_p(\bar X)\geq0.
\tag{T50}
\]

Define its actual retained-source counterpart, without assuming its sign,

\[
\widetilde{\mathcal D}_p
=\int\mathfrak F_p(Y_\omega)\,\pi(d\omega)
 -\mathfrak F_p(\bar Y).
\]

Then the full-strength transfer is

\[
\boxed{
|\mathcal D_p-\widetilde{\mathcal D}_p|
\leq2C_p(\epsilon\sqrt A)^{p/2}.
}
\tag{T51}
\]

The finite-window version has error at most
`2 E_{p,T}` from (T30). All mixtures, conditional expectations, variances, and tilts refer to the same probability law. Finite mixtures prove the statement first; uniformly bounded summable-source mixtures pass by deterministic truncation and the displayed domination. No factor counting mixture components or intermediate retained levels appears.

For integer-translation convolution of a source, the prior finite smoothing upper budget from normalization-04 also remains available for `mathcal D_p`. Thus the retained production lies within the same actual variance-loss interval, enlarged only by the error in (T51). It need not be exactly nonnegative at finite mesh.

### The original Poisson finite-radius budget

The complete prior [symmetry-04.md](symmetry-04.md) was read. Its positive Bessel hitting-time kernel `Q_{R,r}` proves, for the original Poisson source and `R>r`,

\[
(r/R)^\Delta X_{a,z,R}
=\int X_{a,z-y,r}\,Q_{R,r}(dy).
\tag{T52}
\]

This is the same exact source mixture as that manuscript's (B12), without any change of spin law. Fix the aligned block-sum record with `ell_a` comparable to `a^{1/2}`, and write `Y_{a,z,r}=E[X_{a,z,r}|Q_a]`. The translated residual bound from Section 7 is uniform in every real `z` and in radii in compact positive intervals. Therefore the actual nonnegative production

\[
\mathcal D_{p,a}(z;r,R)
=\int F_p(X_{a,z-y,r})Q_{R,r}(dy)
  -(r/R)^{p\Delta}F_p(X_{a,z,R})\geq0
\tag{T53}
\]

has the explicit retained-source approximation

\[
\boxed{
\begin{aligned}
\widetilde{\mathcal D}_{p,a}(z;r,R)
={}&\int\mathfrak F_p(Y_{a,z-y,r})Q_{R,r}(dy)\\
 &-(r/R)^{p\Delta}\mathfrak F_p(Y_{a,z,R}),\\
|\mathcal D_{p,a}-\widetilde{\mathcal D}_{p,a}|
\leq{}&C_{p,r,R,\Delta}a^{p(1-\Delta)}.
\end{aligned}
}
\tag{T54}
\]

The error is absolute and uniform in the center. In particular this conclusion requires neither a non-Gaussian floor nor a uniform pure-power variance bound. The full original Mellin axis is included.

The fixed aligned record does not have every microscopic translation as a symmetry. Accordingly the translated predictor average in (T54) is retained; it is not collapsed to a predictor at a single center. Averaging (T54) over an original center cell is permitted, but does not remove this distinction. Nor may the additive bound be divided by `R-r` and sent to zero to claim an unproved infinitesimal-production estimate.

This identifies a concrete retained-source realization of the original finite-radius production, with an actual vanishing error. Its size or scale stability still depends on the true retained law and its nonlinear predictor. The estimate itself uses no locality; the following continuation adopts a separately proved exact local record.

### 9.1 Read-only continuation: the exact local separator record

Before publication, the parallel session-2 manuscripts
[separator-flow.md](https://github.com/TheorySwampland/ising-model-cache/blob/9935bd98d1aa26489af94be5e428729115ac0a9b/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/separator-flow.md)
and [separator-observables.md](https://github.com/TheorySwampland/ising-model-cache/blob/9935bd98d1aa26489af94be5e428729115ac0a9b/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/separator-observables.md)
were read in full at the fixed commit `9935bd98d1aa26489af94be5e428729115ac0a9b`.
Their exact locality results permit a more concrete version of the preceding transfer.

For the same full cells `B_z=mz+{0,...,m-1}^3`, enlarge the retained record by every spin on

\[
\Sigma_m=\{x:\text{some }x_i\in m\mathbb Z\},
\qquad
\mathcal Q_{m,k}^{\rm sep}
=\sigma\bigl(\sigma_x:x\in\Sigma_m;
  \text{full-cell moments through degree }k\bigr).
\tag{T55}
\]

The original Taylor polynomial plus its block-mean correction remains measurable with respect to this larger record. Thus the **same deterministic flow, with the same energy**, pays (T39). This preservation was already proved in session 2 as (SF22); the short argument fixing its constant is useful here. If `T_a` is that measurable polynomial source and `F_a=X_a-T_a`, then

\[
X_a-E[X_a\mid\mathcal Q_{m,k}^{\rm sep}]
=F_a-E[F_a\mid\mathcal Q_{m,k}^{\rm sep}].
\]

Original-state Gaussian domination supplies
`E exp(sF_a)<=exp(s^2 E_a/(2 beta_c))`. Cauchy--Schwarz and conditional Jensen give

\[
\begin{aligned}
E e^{s(F_a-E[F_a\mid\mathcal Q_{m,k}^{\rm sep}])}
&\leq (Ee^{2sF_a})^{1/2}
       (Ee^{-2sE[F_a\mid\mathcal Q_{m,k}^{\rm sep}]})^{1/2}\\
&\leq (Ee^{2sF_a})^{1/2}(Ee^{-2sF_a})^{1/2}
\leq e^{2s^2\mathcal E_a/\beta_c}.
\end{aligned}
\tag{T56}
\]

Hence the proxy is still exactly `epsilon_a^2=4 E_a/beta_c`, bounded by the same right side of (T39). This uses the original unprojected flow variable, rather than a purported general monotonicity of sub-Gaussian proxies under enlargement of a record.

**Corollary.** All estimates (T19)--(T32), the pure-power application (T40)--(T42), the variance-one application (T46)--(T48), and the finite-production transfer (T51), (T54) hold with the separator record (T55) and its true predictor, without an additional error or increase of the flow constant. In particular, retaining block sums plus separator spins gives the pure-power full Mellin error `O(a^{p(1-Delta)})` at `ell_a` comparable to `a^{1/2}`, and the variance-one error `O(a^{p/6})` at `ell_a` comparable to `a^{1/3}`.

The relevant predictor is now explicitly local, by the **existing session-2** posterior formula (SF9) and predictor formula (SF14). With `I_B=B\setminus\Sigma_m`, interior moment label `t_B`, and the actual constrained finite posterior `pi_{I_B}^{s,t_B}` defined in (SF8), it is

\[
Y_a^{\rm sep}(f)
=b_a\sum_{x\in\Sigma_m}f(ax)\sigma_x
 +b_a\sum_B\sum_{x\in I_B}f(ax)
       \pi_{I_B}^{s_{\partial I_B},t_B}(\sigma_x).
\tag{T57}
\]

Each summand depends on one cell's moment record and its neighboring separator boundary, at physical range `O(ell_a)`. Session 2 also already proves the exact finite-range retained Gibbs specification (SF10) and the product backward kernels (SF15)--(SF19). Those locality results are not newly attributed to the present manuscript. The new conclusion here is their direct compatibility with the whole-strength and unchanged pure-power source transfer proved above.

The full separator source in (T57) is retained. Deleting its direct observable contribution would require the separate estimates in separator-observables and is not part of this corollary. That note's Lee--Yang inheritance for the degree-zero **positive linear retained vector** also does not assign Lee--Yang structure to the nonlinear predictor (T57). The finite-range Gibbs representation has a growing interface alphabet and does not provide a uniform interaction norm or a closed critical RG trajectory.

## 10. What this advances, and the remaining obstruction

The new mechanism is the combination of conditional centering with entropy control at **every** source strength. It changes the cost from an exponential of a growing source proxy to the polynomial bounds in (T19), (T22), and (T25). The variance-compensated fourth-order estimate then makes the complete Mellin error a power of the actual residual scale, rather than leaving an uncontrolled large-strength tail.

For the original pure-power sources this pays a real estimate, not a newly stated convergence assumption: degree-zero records at physical scale `a^{1/2}` approximate the full source action and fractional functionals at the rates (T4), (T8), and (T42), for every candidate exponent in the original interval. For variance-one sources, the adopted actual susceptibility lower bound improves the coarser `a^{1/3}` record rate to (T48). The original Poisson finite-radius production is transferred with (T54), preserving its mixing law and its normalization.

These error estimates do not control the scaling of the surviving predictor law. They do not provide a positive production floor, a convergent variance-clock average, a fixed pure-power amplitude, or full-mesh higher-law uniqueness. In particular, a small difference of logarithmic generating functions with a possibly divergent common variance does not by itself establish all-moment convergence. The exact target remains open.

The higher signed cumulant-Hessian conjecture is unchanged; no scan or independent review was added. The old full Loewner comparison, fourth-root theorem, scalar Binder interpolation, and forest results have not been counted as new contributions here.

## Source and dependency record

The initial parallel-unit reads were fixed at `9511aeb7d09e57e4bb755330e9caa0b088659833`. The separator continuation in Section 9.1 uses the later fixed snapshot `9935bd98d1aa26489af94be5e428729115ac0a9b`. All were read only.

* [Session 2, replica-geometry.md](https://github.com/TheorySwampland/ising-model-cache/blob/9511aeb7d09e57e4bb755330e9caa0b088659833/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/replica-geometry.md), blob `34b5719a1637dc95414f23b8e13fafeea30e1d12`, read in full: fixed-strength quadratic source errors and fourth-order retained information are already (RG8)--(RG21); the actual deterministic multipole flow is (RG31)--(RG36), with the arbitrary-normalizer dependence recorded in (RG39).
* [Session 2, retained-flow.md](https://github.com/TheorySwampland/ising-model-cache/blob/9511aeb7d09e57e4bb755330e9caa0b088659833/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/retained-flow.md), blob `5bc4ccee08c6acaa803f5cbf99e37aeb3c784ae7`, read in full: exact nested records, terminal-residual control, and existing multistage response/reconstruction estimates. Only the final-record Gaussian proxy is needed here; no reconstruction theorem is newly claimed.
* [Session 2, collective-response.md](https://github.com/TheorySwampland/ising-model-cache/blob/9511aeb7d09e57e4bb755330e9caa0b088659833/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/collective-response.md), blob `860a5006061c33bcab4a46d65b21549a08e57bec`, read in full: the original-state infrared source convolution estimate (CR13)--(CR14). Its inherited signed conditional response and its new collective pin budgets remain attributed there.
* [Session 2, boundary-load.md](https://github.com/TheorySwampland/ising-model-cache/blob/9511aeb7d09e57e4bb755330e9caa0b088659833/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/boundary-load.md), blob `b758f7a1e91cd4b2ed42f3ef687b1286030559a8`, read in full: the **unconditional** susceptibility/block-variance bounds (BL2), proved in (BL5)--(BL11), with its published Duminil-Copin--Panis, MMS, and infrared inputs explicitly adopted. No endpoint pressure-upper hypothesis is used in this manuscript.
* [Session 2, current-pressure.md](https://github.com/TheorySwampland/ising-model-cache/blob/9511aeb7d09e57e4bb755330e9caa0b088659833/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/current-pressure.md), blob `287cdeff8d9a60ceda9c60463aed7240ba468329`, and [conditional-nonlinearity.md](https://github.com/TheorySwampland/ising-model-cache/blob/9511aeb7d09e57e4bb755330e9caa0b088659833/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-nonlinearity.md), blob `ec5b11e7b26c6daf614a5624d08f26a43ceb6a7b`, both read in full for the latest scope: their current-intersection conclusions and exact pinned-spin nonlinear decomposition are not reproved or counted here.
* [normalization-03.md](normalization-03.md) and [normalization-04.md](normalization-04.md): the already established original positive-source fractional functional, its convexity and covariance Hessian, upper smoothing budget, scalar root interpolation, and law-separation framework. Only the new conditional-predictor extension and its actual quantitative errors are asserted here.
* [symmetry-04.md](symmetry-04.md), read in full: the already proved positive Poisson radius mixture, (B8)--(B12), and its original-law finite-radius production, (B16)--(B19). The new result (T54) inserts the same actual nonlinear record with its explicitly paid error.
* [Session 2, separator-flow.md at `9935bd9`](https://github.com/TheorySwampland/ising-model-cache/blob/9935bd98d1aa26489af94be5e428729115ac0a9b/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/separator-flow.md), blob `b5d2821764066843c69313d64170f3ef64068415`, and [separator-observables.md at the same commit](https://github.com/TheorySwampland/ising-model-cache/blob/9935bd98d1aa26489af94be5e428729115ac0a9b/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/separator-observables.md), blob `828b4a9c50732f035dd4fbbf9b7adcf1dd207b9b`, both read in full: SF9, SF10, SF14--SF19 prove exact local posteriors, the retained Gibbs specification, and local predictors/backward kernels; SF22 already preserves the averaged flow under the enlarged record. SO Sections 6--7 distinguish separator observable deletion and global positive-linear source inheritance from a nonlinear predictor. Section 9.1 above supplies only the new whole-strength/pure-power transfer to that existing exact local construction.

The entropy estimates, whole-strength interpolation bounds, compensated Mellin error, finite-mixture transfer, and their original-scale applications are derived explicitly above. No numerical experiment, formal verification, independent audit, or historical-priority claim is made. Only this new session-1 manuscript was written by this branch.
