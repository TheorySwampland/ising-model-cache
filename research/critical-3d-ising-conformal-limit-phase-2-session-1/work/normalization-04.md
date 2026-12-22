# Variance-normalized smoothing and separation by fractional root spectra

Date: 2026-10-27, America/Los_Angeles. Continuation from published session-1 batch `1bc5894` and the read-only main snapshot `49f1c565df74194b36742e46d1d820b2b6409726`.

This manuscript continues [normalization-03.md](normalization-03.md). Its new work is a two-sided covariance-deficit estimate, the resulting upper Hessian and smoothing budgets for the fractional functional, an exact treatment of the variance-normalization term, and a criterion which uses fractional spectra to separate possible limiting laws. The full root `AGENTS.md`, unit `ENTRY.md`, and latest session-1 status were reread. The parallel session-2 status and `pressure-dilation.md` were read at the displayed commit; that unit is not modified.

The complete positive-field Loewner comparison and fourth-root Minkowski are **prior Phase 1 results**, as corrected in [provenance-01.md](provenance-01.md). The Phase 1 pressure Mellin construction for `1<p<2` is also prior. The `2<p<4` functional and its lower Hessian from the preceding local batch are adopted here. None of those theorems is counted again. The short two-replica lower covariance argument below is included as an auxiliary proof, without a historical-priority claim.

The original critical scaling-limit proposition remains open. In particular, a variance-normalized root spectrum is invariant under multiplying the field by a positive constant. It cannot, by itself, fix the amplitude which the original problem requires.

## 1. Objects and the useful new comparison

Start with a zero-field, spin-flip-symmetric, finite pairwise ferromagnetic Ising law. Later, the same formulas pass to the prescribed infinite critical free state. Write

\[
W_w=\sum_iw_i\sigma_i,\quad w_i\geq0,
\qquad Z_z=\sum_i z_i\sigma_i,\quad z_i\in\mathbb R,
\]

\[
G(z,z)=E_0Z_z^2,
\qquad V(w)=G(w,w),
\qquad M_w(t)=E_0e^{tW_w}.
\tag{N1}
\]

Let `C_{tw}` denote the covariance matrix in the **actual** tilted law
`e^{tW_w}d\mu_0/M_w(t)`, including its tilted means. The previously paid comparison gives

\[
C_{tw}\preceq G\qquad(t\geq0).
\tag{N2}
\]

For `2<p<4`, put

\[
q=\frac p2\in(1,2),\quad
c_p=-\frac{\pi}{p\sin(\pi p/2)}>0,
\]

\[
F_p(w)=\frac1{c_p}\int_0^\infty
\left\{\frac{V(w)t^2}{2}-\log M_w(t)\right\}
t^{-p-1}\,dt.
\tag{N3}
\]

The preceding manuscript established its degree-`p` homogeneity and its signed Hessian

\[
D^2F_p(w)[z,z]
=\frac1{c_p}\int_0^\infty t^{1-p}
\{G(z,z)-C_{tw}(z,z)\}\,dt\geq0.
\tag{N4}
\]

The first new estimate is the matching, support-independent upper bound

\[
\boxed{
0\leq D^2F_p(w)[z,z]
\leq A_p V(w)^{q-1}G(z,z),
\qquad A_p=\frac{p}{2\Gamma(p/2)}=\frac q{\Gamma(q)}.
}
\tag{N5}
\]

Both the base source and the signed direction can have arbitrary support. The only source-sign requirement is `w>=0`. No alternating sign of an unintegrated sixth or higher cumulant is being asserted.

This estimate supplies a convex companion to the already convex `F_p`:

\[
\boxed{
J_p(w):=a_p V(w)^q-F_p(w)
\quad\hbox{is convex on the nonnegative source cone},
\qquad a_p=\frac1{2\Gamma(q)}.
}
\tag{N6}
\]

In a translation-invariant law, every probability convolution `g=\pi*f` therefore satisfies the **two-sided** loss budget

\[
\boxed{
0\leq F_p(f)-F_p(g)
\leq a_p\{V(f)^q-V(g)^q\}.
}
\tag{N7}
\]

The variance and the nonlinear functional here concern the same original random field. This is the extra estimate needed to quantify the radial correction; it does not remove that correction's sign.

## 2. A lower covariance bound from two original replicas

The lower estimate requires less structure than (N2). Let `(W,Z)` be any integrable pair with the simultaneous symmetry `(W,Z)=( -W,-Z)` in law, with finite displayed moments and exponential moments. Let `(W',Z')` be an independent copy. The exact two-replica identity is

\[
\operatorname{Var}_{tW}Z
=\frac{E[(Z-Z')^2 e^{t(W+W')}]}
 {2(Ee^{tW})^2}
=\frac{E[(Z-Z')^2\cosh(t(W+W'))]}
 {2(Ee^{tW})^2}.
\tag{N8}
\]

Simultaneous spin flip gives the second equality. Since `cosh>=1` and `E Z=0`, it follows that

\[
\boxed{
\operatorname{Var}_{tW}Z
\geq \frac{E Z^2}{(Ee^{tW})^2}.
}
\tag{N9}
\]

Applying this to every signed linear `Z` gives a matrix inequality. The first inequality below holds even for a signed base field; the last one uses the nonnegative Ising source and its usual sub-Gaussian estimate:

\[
\boxed{
C_{tw}\succeq M_w(t)^{-2}G
\succeq e^{-V(w)t^2}G,
\qquad w\geq0.
}
\tag{N10}
\]

Here `M_w(t)<=exp(V(w)t^2/2)` also follows directly by integrating (N2) twice along the positive ray, starting from `log M_w(0)=(log M_w)'(0)=0`. Equation (N9) itself does not require GHS or pairwise interactions. Combining (N2) and (N10), with `D_t=G-C_{tw}`, yields

\[
\boxed{
0\preceq D_t\preceq
(1-e^{-V(w)t^2})G
\preceq \min\{1,V(w)t^2\}G.
}
\tag{N11}
\]

This is a bound on the complete signed covariance form. It does not rely on an entrywise lower covariance inequality, which would not be enough for the uses below.

### Infinite free-state scope and relative operators

Take `w,z` in `\ell^1(Z^3)`, with `w>=0`, in the specified critical free state. Finite free-box approximation and deterministic source truncation give the same law and the same tilt: `|W_w|<=||w||_1`, and fixed-source moment generating functions converge locally uniformly. Thus (N8)--(N11) pass directly. The covariance upper bound is the previously paid infinite summable passage; no new Gibbs state or effective measure is substituted.

There is also a useful formulation on the Hilbert space

\[
\mathcal H=\overline{\operatorname{span}\{\sigma_i\}}
 ^{L^2(\mu_0)},
\qquad \langle Z_1,Z_2\rangle=E_0 Z_1Z_2.
\]

For the fixed bounded source `W_w`, the tilted covariance extends to a bounded form and defines an operator `K_t` by
`Cov_{tW_w}(Z_1,Z_2)=<Z_1,K_t Z_2>`. Equation (N10) implies

\[
\boxed{
e^{-V(w)t^2}I\preceq K_t\preceq I,
\qquad
I\preceq K_t^{-1}\preceq e^{V(w)t^2}I.
}
\tag{N12}
\]

This is the inverse of a **relative** covariance operator on `\mathcal H`; it is not an inverse of the whole critical lattice covariance matrix. At variance one its constants are uniform in support and mesh. In the separate magnetic inverse route, any established decomposition `K_t^{-1}=I+D_t^{loc}+R_t` into nonnegative operators consequently has `D_t^{loc},R_t <= (e^{t^2}-1)I`. That decomposition is the subject of [magnetic-inverse-02.md](magnetic-inverse-02.md), not proved or counted again here.

## 3. Integrating the upper bound and obtaining a convex companion

Insert (N11) into the accepted Hessian (N4). The integral is elementary:

\[
\begin{aligned}
\int_0^\infty t^{1-p}(1-e^{-Vt^2})\,dt
&=\frac12 V^{q-1}
 \int_0^\infty x^{-q}(1-e^{-x})\,dx\\
&=\frac{\Gamma(2-q)}{2(q-1)}V^{q-1}
=-\frac12\Gamma(1-q)V^{q-1}.
\end{aligned}
\tag{N13}
\]

Integration by parts pays both endpoints because `1<q<2`. The reflection identity
`Gamma(q)Gamma(1-q)=pi/sin(pi q)` gives

\[
\frac{-\Gamma(1-q)}{2c_p}
=\frac{p}{2\Gamma(q)}=A_p,
\]

proving (N5). The same domination justifies the infinite summable-source Hessian: near zero the integrand is at most `V G(z,z)t^{3-p}`, and at infinity at most `G(z,z)t^{1-p}`. These bounds are uniform under the finite-volume and source truncations just described.

For the quadratic form `V(w)=G(w,w)`, direct differentiation gives

\[
D^2(V^q)(w)[z,z]
=2q V^{q-1}G(z,z)
 +4q(q-1)V^{q-2}G(w,z)^2.
\tag{N14}
\]

Since `2q a_p=A_p`, subtracting (N5) from `a_p` times (N14) proves (N6). There is even the explicit residual lower bound

\[
D^2J_p(w)[z,z]
\geq \frac{2q(q-1)}{\Gamma(q)}
 V^{q-2}G(w,z)^2.
\tag{N15}
\]

The formulas extend continuously through the zero source, since `p>2`. They also prove convexity along every positive-source segment in the infinite `\ell^1` setting.

For reference, an elementary fixed-variance scalar bound is slightly sharper than the simple root `\ell^p` bound in the preceding manuscript:

\[
\boxed{
0\leq F_p(w)\leq\gamma_p V(w)^q,
\qquad
\gamma_p=\left(\frac2\pi\right)^p(1-2^{-p})\zeta(p).
}
\tag{N16}
\]

Indeed `u -> cosh(t sqrt(u))` is convex for `u>=0`, as seen from its nonnegative power series. For any symmetric `X` with variance `V`, Jensen gives `E cosh(tX)>=cosh(t sqrt(V))`. Consequently its variance-subtracted pressure is no larger than that of `sqrt(V)` times one symmetric sign. Integrating and using the already recorded one-spin calibration gives (N16). Equality is attained by that single-spin law. This argument is scalar and does not assert any new high-order signed cumulant bound.

## 4. Stability in the actual signed covariance norm

The previous manuscript's estimate used the nonnegative coefficient envelope `|f-g|`. The upper Hessian now permits a comparison using the **actual signed random difference** `W_f-W_g`.

Homogeneity and Hessian positivity give the radial Schur estimate

\[
|DF_p(w)[z]|^2
\leq\frac p{p-1}F_p(w)D^2F_p(w)[z,z].
\tag{N17}
\]

For completeness, Euler differentiation gives
`D^2F_p[w,w]=p(p-1)F_p` and
`D^2F_p[w,z]=(p-1)DF_p[z]`; Cauchy--Schwarz in this positive semidefinite form proves (N17). This is the already available radial Schur step, now combined with the new upper estimate.

At a nonzero source, (N5) and (N17) imply

\[
\left|D\sqrt{F_p}(w)[z]\right|
\leq B_p V(w)^{(p-2)/4}\sqrt{G(z,z)},
\qquad
B_p=\frac{p}{2\sqrt{2(p-1)\Gamma(p/2)}}.
\tag{N18}
\]

Let `f,g>=0` and `V_* = max(V(f),V(g))`. The entire segment between them remains in the positive cone and has variance at most `V_*`. Integrating (N18), and using continuity if an endpoint is zero, proves

\[
\boxed{
\left|\sqrt{F_p(f)}-\sqrt{F_p(g)}\right|
\leq B_p V_*^{(p-2)/4}
 \sqrt{\operatorname{Var}_0(W_f-W_g)}.
}
\tag{N19}
\]

There is no absolute-value envelope around the coefficients on the right. Cancellations already present in the original covariance are retained. In particular, for two positive linear sources with variance one,

\[
\left|\sqrt{F_p(f)}-\sqrt{F_p(g)}\right|
\leq B_p\|W_f-W_g\|_{L^2(\mu_0)}.
\tag{N20}
\]

This pays positive linear block-averaging and smooth-source replacements whenever their true `L^2` error is known. It does **not** automatically apply to a nonlinear retained predictor, or to the separate disagreement/residual law from session 2: those variables need not be positive linear Ising sources and need not retain Lee--Yang structure.

## 5. Finite smoothing and the unavoidable radial term

Assume the original zero-field law is translation invariant. Let `T_e` translate a deterministic source and let `g=\pi*f`, where `\pi` is a probability mass function on translations. Translation invariance gives `F_p(T_e f)=F_p(f)` and `V(T_e f)=V(f)`. Jensen applied separately to `F_p` and `J_p` proves (N7). Finite mixtures suffice for the proof; arbitrary probability mixtures follow by `\ell^1` truncation and continuity.

More generally, for a finite probability mixture of positive sources `f_\omega` with mean `g`, one has

\[
0\leq E_\omega F_p(f_\omega)-F_p(g)
\leq a_p\{E_\omega V(f_\omega)^q-V(g)^q\}.
\tag{N21}
\]

The average of `V^q` in (N21) must not be replaced by the `q`th power of the average variance. A different useful bound follows directly from the Hessian. If `V(f_\omega)<=M`, the integral Taylor formula gives

\[
0\leq E_\omega F_p(f_\omega)-F_p(g)
\leq\frac{A_p}{2}M^{q-1}
 \{E_\omega V(f_\omega)-V(g)\}.
\tag{N22}
\]

Here `E G(f_\omega-g,f_\omega-g)=E V(f_\omega)-V(g)` exactly. All intermediate source variances are at most `M` by convexity of the covariance norm. This version is suitable when an additional center average is present.

For a single translation orbit put

\[
r=\frac{V(g)}{V(f)}\in(0,1],
\qquad S_p(f)=\frac{F_p(f)}{V(f)^q}.
\]

Equation (N7) is equivalently the interval

\[
\boxed{
a_p+r^{-q}\{S_p(f)-a_p\}
\leq S_p(g)\leq r^{-q}S_p(f).
}
\tag{N23}
\]

In particular, asymptotic preservation of variance (`r->1`) preserves every such normalized fractional observable. The loss budget is of first order in `1-r`; it is not only a qualitative continuity assertion.

Neither side of (N23) implies that `S_p` decreases. That missing sign is a genuine obstruction, exhibited in Section 7 below.

## 6. Generator form and an exact variance-clock resolvent

Let a bounded lattice jump generator act on sources:

\[
Lf=\sum_e a_e(T_e f-f),\quad a_e\geq0,
\quad\sum_ea_e<\infty,
\qquad f_\tau=e^{\tau L}f_0\geq0.
\tag{N24}
\]

Write `d_e=T_e f_\tau-f_\tau` and `f_{\tau,e,s}=f_\tau+s d_e`. The variance dissipation is exactly

\[
\mathcal E(\tau):=-\frac d{d\tau}V(f_\tau)
=\sum_ea_e G(d_e,d_e)\geq0.
\tag{N25}
\]

No symmetry of the jump rates is required: `2G(f,T_e f-f)=-G(T_e f-f,T_e f-f)` follows from translation invariance.

The actual fractional production from the preceding batch is

\[
\begin{aligned}
\mathcal P_p(\tau)
:=-\frac d{d\tau}F_p(f_\tau)
={}&\frac1{c_p}\sum_ea_e\int_0^1(1-s)\,ds
\int_0^\infty t^{1-p}\,dt\\
&\quad\times
\{G(d_e,d_e)-C_{t f_{\tau,e,s}}(d_e,d_e)\}.
\end{aligned}
\tag{N26}
\]

Every background in (N26) is nonnegative; every difference direction is allowed to have both signs. The new comparison gives

\[
\boxed{
0\leq\mathcal P_p(\tau)
\leq a_pq V(f_\tau)^{q-1}\mathcal E(\tau)
=\frac{p}{4\Gamma(p/2)}
 V(f_\tau)^{(p-2)/2}\mathcal E(\tau).
}
\tag{N27}
\]

It follows either by differentiating (N7), or directly from (N5), since
`V(f_{\tau,e,s})=V(f_\tau)-s(1-s)G(d_e,d_e)<=V(f_\tau)`.

For the variance-normalized source `\widehat f_\tau=f_\tau/sqrt(V(f_\tau))`, homogeneity gives

\[
\boxed{
\frac d{d\tau}\log S_p(f_\tau)
=-\frac{\mathcal P_p(\tau)}{F_p(f_\tau)}
 +q\frac{\mathcal E(\tau)}{V(f_\tau)}.
}
\tag{N28}
\]

The second term is the real radial correction. In non-logarithmic form, which also remains useful near Gaussianization,

\[
\frac d{d\tau}S_p(f_\tau)
=-\frac{\mathcal P_p(\tau)}{V(f_\tau)^q}
 +qS_p(f_\tau)\frac{\mathcal E(\tau)}{V(f_\tau)}.
\tag{N29}
\]

The new production bound pays its complete interval:

\[
q\{S_p-a_p\}\frac{\mathcal E}{V}
\leq\frac d{d\tau}S_p
\leq qS_p\frac{\mathcal E}{V}.
\tag{N30}
\]

There is also an exact way to retain, rather than discard, the radial term. On intervals with positive variance use the variance clock

\[
u(\tau)=\log\frac{V(f_0)}{V(f_\tau)},
\qquad
j_p(u)=\frac{\mathcal P_p(\tau)}
 {\mathcal E(\tau)V(f_\tau)^{q-1}}.
\tag{N31}
\]

When `\mathcal E=0`, (N27) also gives `\mathcal P_p=0`; such constant-clock intervals contribute nothing and may be removed. Equations (N27)--(N29) become

\[
\frac{dS_p}{du}=qS_p-j_p,
\qquad 0\leq j_p\leq a_pq.
\tag{N32}
\]

For every finite future clock `U>u`, the exact solution is

\[
S_p(u)=e^{-q(U-u)}S_p(U)
 +\int_u^Ue^{-q(v-u)}j_p(v)\,dv.
\tag{N33}
\]

If this smoothing trajectory has `V(f_\tau)->0`, then `u->infinity`. The uniform bound (N16) removes the terminal term and yields

\[
\boxed{
S_p(u)=\int_0^\infty e^{-qv}j_p(u+v)\,dv.
}
\tag{N34}
\]

The hypothesis `V->0` is stated explicitly. A finite torus with a surviving uniform mode need not satisfy it; then (N33), with its terminal term, is the applicable statement. The finite-step and differential budgets do not require this endpoint hypothesis.

Equation (N34) identifies a concrete sufficient input for normalized scale convergence: if the **actual production ratio** `j_p(u)` tends to `j_{p,\infty}`, then

\[
S_p(u)\longrightarrow \frac{j_{p,\infty}}q.
\tag{N35}
\]

A positive limiting ratio gives a non-Gaussian scalar limit whenever the corresponding law convergence is obtained; a zero ratio gives Gaussianization at variance one. More generally, the future exponential averages in (N34), rather than pointwise convergence of `j_p`, are the exact quantities that must converge. Their positivity and boundedness alone do not establish such convergence or a positive floor.

The previously paid root-moment interpolation makes the lower implication quantitative. If `K=-kappa_4(W_{f_tau})`, it gives

\[
\frac{K}{V(f_\tau)^2}
\geq12\left\{2^{2-q}S_p(f_\tau)\right\}^{1/(q-1)}.
\tag{N35a}
\]

Thus a positive lower bound on the actual future average in (N34) would pay a positive standardized fourth defect, without a separate sixth-order tensor estimate. Obtaining such an average lower bound remains an original-model obligation.

This is an original-law identity: `j_p` is the normalized integral of the signed magnetic covariance losses in (N26), divided by the original zero-field variance production. It is not an adjustable running normalization or an effective-measure assumption.

## 7. Both signs occur in an actual five-spin ferromagnetic model

The inability to infer a sign in (N28) is not only algebraic. Take five independent symmetric Ising spins indexed by the cycle `C_5`. This is a finite zero-field pairwise ferromagnetic Ising model with every coupling equal to zero. Its law is invariant under cycle translations. Use the ordinary connected nearest-neighbor smoothing generator

\[
(Lw)_i=w_{i-1}+w_{i+1}-2w_i,
\qquad i\pmod5.
\tag{N36}
\]

Independence and the one-spin factorization give exactly

\[
V(w)=\sum_iw_i^2,
\qquad F_p(w)=\gamma_p\sum_iw_i^p
\qquad(w_i\geq0).
\tag{N37}
\]

For neighboring edges define

\[
E_2=\sum_{i\sim i+1}(w_i-w_{i+1})^2,
\quad
E_p=\sum_{i\sim i+1}
 (w_i^{p-1}-w_{i+1}^{p-1})(w_i-w_{i+1}).
\]

At `\tau=0`, differentiation of (N37) gives

\[
\frac d{d\tau}\log S_p(e^{\tau L}w)
=p\left\{\frac{E_2}{\sum_iw_i^2}
          -\frac{E_p}{\sum_iw_i^p}\right\}.
\tag{N38}
\]

### A strictly positive derivative for every `2<p<4`

Take

\[
w=(h,h,0,l,0),\qquad h>l>0.
\]

Then `E_2=2(h^2+l^2)`, `E_p=2(h^p+l^p)`, and

\[
\left.\frac d{d\tau}\log S_p(e^{\tau L}w)\right|_{\tau=0}
=2p\left\{
\frac{h^2+l^2}{2h^2+l^2}
-\frac{h^p+l^p}{2h^p+l^p}\right\}>0.
\tag{N39}
\]

To see the sign, put `r=l/h` in `(0,1)`. The function `(1+x)/(2+x)` is strictly increasing, and `r^2>r^p`. At the exact choice `h=2,l=1,p=3`, the derivative is `8/51`.

### A strictly negative derivative in the same law and flow

Take instead

\[
\widetilde w=(h,l,0,0,0),\qquad h>l>0.
\]

The same calculation gives

\[
\left.\frac d{d\tau}\log S_p(e^{\tau L}\widetilde w)\right|_{\tau=0}
=\frac{p h l(h^2-l^2)(l^{p-2}-h^{p-2})}
 {(h^2+l^2)(h^p+l^p)}<0.
\tag{N40}
\]

At `h=2,l=1,p=3`, it is `-2/5`.

Thus neither direction of universal variance-normalized smoothing monotonicity holds, even with a connected nearest-neighbor smoothing operator. The spin model, source, and normalization are all explicit. Nonnegative coefficients are within the theorem's scope. If strictly positive coefficients are desired, take a sufficiently small positive smoothing time: the heat kernel on `C_5` makes all coefficients positive, and continuity preserves the strict derivative sign. For each fixed `p`, finite-volume continuity also preserves these signs under sufficiently small positive ferromagnetic couplings; this perturbation observation is not needed for the displayed exact certificates.

These are finite-model obstructions to a universal inference. They do not disprove a sign or a convergence mechanism using the additional spatial structure of the prescribed critical three-dimensional model.

## 8. A normalized root measure which includes a Gaussian component

The next result explains exactly what a convergent family of fractional observables can identify. It uses the accepted scalar Lee--Yang factorization, not a conjectural higher signed Hessian.

Let a centered symmetric Lee--Yang law with variance `V>0` have

\[
M(z)=e^{b z^2}\prod_j(1+\lambda_jz^2),
\quad b\geq0,\quad\lambda_j>0,
\quad b+\sum_j\lambda_j=\frac V2.
\tag{N41}
\]

The bounded fixed-source Ising law has `b=0`; a limit is allowed to have `b>0`. Define

\[
r_j=\frac{2\lambda_j}{V}\in(0,1],
\qquad
\rho=\frac{2b}{V}\delta_0+\sum_jr_j\delta_{r_j}.
\tag{N42}
\]

This is a probability measure on `[0,1]`. It records root mass, rather than assigning equal probability to an infinite collection of roots. Its atom at zero records the Gaussian part.

The normalized fractional observables are precisely its fractional moments:

\[
\boxed{
Q_p:=\left(\frac2V\right)^qF_p
=\sum_jr_j^q
=\int_0^1 r^{q-1}\rho(dr).
}
\tag{N43}
\]

For the standardized random variable `Y=X/sqrt(V)`, the whole real moment generating function is recovered from `\rho` by

\[
\boxed{
\log E e^{tY}=\int_0^1 k_t(r)\rho(dr),
\qquad
k_t(r)=\begin{cases}
\log(1+r t^2/2)/r,&r>0,\\
t^2/2,&r=0.
\end{cases}
}
\tag{N44}
\]

For every fixed real `t`, `k_t` is continuous on `[0,1]`. The Gaussian atom is essential in this formula. Small roots can converge to zero while retaining variance; discarding their limiting mass would give the wrong law.

For `n>=2`, one also has the exact scalar cumulant relation

\[
\kappa_{2n}(Y)
=(-1)^{n-1}\frac{(2n)!}{n2^n}
 \int_0^1 r^{n-1}\rho(dr).
\tag{N45}
\]

This is a scalar identity after factorization. It makes no statement about a signed mixed cumulant tensor.

## 9. Countably many fractional values determine the standardized law

Choose distinct exponents `p_j` in a compact subinterval of `(2,4)` with an accumulation point inside that interval; for example

\[
p_j=3+\frac1{j+2},\qquad j\geq1.
\tag{N46}
\]

**Separation lemma.** Two probability measures `\rho_1,\rho_2` on `[0,1]` with the same values of `\int r^{p_j/2-1}\rho(dr)` for all `j` are equal. Therefore the corresponding variance-one Lee--Yang laws are equal.

To prove it, let `\nu=\rho_1-\rho_2`. The function

\[
H(z)=\int_{(0,1]}r^z\nu(dr)
\]

is analytic on `Re z>0`: on compact subsets, powers of `|log r|` times `r^{Re z}` are bounded. The assumed fractional values give zeros with an accumulation point in that half-plane, so the identity theorem gives `H=0`. In particular all positive integer moments of `\nu` vanish. Its total mass also vanishes. Polynomial approximation on `[0,1]` then gives `\nu=0`. The total-mass condition is what fixes the possible atom at zero.

**Convergence criterion.** For a family of variance-one positive Ising source laws, or their Lee--Yang limits, the following are equivalent:

1. the associated measures `\rho_a` converge weakly on `[0,1]`;
2. every scalar `Q_{p_j}(a)` has a full-family limit;
3. the scalar laws converge, with all moments and their moment generating functions on every compact real strength interval.

For `2 => 1`, compactness of probability measures on `[0,1]` gives subsequential limits, and the separation lemma makes every limit identical. Equation (N44) then gives real moment generating function convergence. The uniform sub-Gaussian bound at variance one gives tightness and uniform exponential-moment control, so all moments pass. Conversely, law convergence with this control gives fractional-functional convergence by the already paid Mellin tails in normalization-03; alternatively one can extract root measures and use (N44) and scalar moment determinacy.

The same argument applies to an unnormalized family when `V_a->V>0`; normalize first. In particular, a possible limiting Gaussian factor causes no ambiguity in this criterion. If one limiting `Q_{p_j}` is zero, the unique root measure is `\delta_0`, and the variance-one law is Gaussian. If one is positive, the limiting law is non-Gaussian.

This criterion uses exponents accumulating in the **interior** of `(2,4)`. It never interchanges the mesh limit with `p` decreasing to `2`.

### A spectral distance controlled by a real `L^2` source difference

For variance-one laws define

\[
d_{\rm frac}(X,Y)
=\sum_{j=1}^\infty2^{-j}
\left|\sqrt{Q_{p_j}(X)}-\sqrt{Q_{p_j}(Y)}\right|.
\tag{N47}
\]

This is a metric on the standardized Lee--Yang laws, by the separation lemma; its convergence is equivalent to the preceding weak convergence. For positive linear sources `X,Y` in the **same original Ising law**, (N20) gives

\[
\boxed{
d_{\rm frac}(X,Y)
\leq C\|X-Y\|_{L^2(\mu_0)},
\quad
C=\sup_j 2^{p_j/4}B_{p_j}<\infty.
}
\tag{N48}
\]

The common original law supplies this quantitative comparison; the abstract separation lemma itself does not require a coupling. This combines an actual signed-source approximation estimate with a complete scalar spectral description.

## 10. Consequences and limits for normalization and tangent uniqueness

The read-only session-2 manuscript [pressure-dilation.md](https://github.com/TheorySwampland/ising-model-cache/blob/49f1c565df74194b36742e46d1d820b2b6409726/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-dilation.md) proves a conditional result from three full-mesh Gaussian variance limits: pressure regular variation, a common exact covariance for every pressure tangent, and nonzero non-Gaussian tangents under its explicitly adopted frozen inputs. Its full-mesh convergence premise remains unproved. That theorem and its dense-dilation-group argument are prior to this note and are not repeated here.

The fractional spectrum supplies a distinct way to formulate the **remaining higher-law uniqueness** obligation once that covariance premise has been paid. Fix a countable family of nonnegative smooth compact tests whose real linear span is dense in the Schwartz test space, and include all finite positive rational combinations of them. If, for each such positive test `f`, all quantities

\[
F_{p_j}(\Phi_a(f))
\tag{N49}
\]

converge along all real meshes, and the same-normalization variances already converge, then the scalar criterion identifies a unique limiting law for every such positive source. Here (N49) means the original finite-mesh source functional, not a replacement random variable.

To obtain joint uniqueness, take finitely many nonnegative tests. Their joint moment generating functions agree for every positive rational combination, hence on the positive coefficient cone by continuity. Uniform exponential-moment bounds make these functions analytic; agreement on an open real cone identifies all mixed moments and the entire finite-dimensional law. The dense family of tests then separates the field distributions. With tightness and moment bounds supplied at that same normalization, every field subsequence has the same limit. This conditional conclusion pays higher-law uniqueness; it does not prove (N49).

The actual productions (N26), and their variance-clock averages (N34) when that clock runs to infinity, now provide a concrete class of original-law quantities whose convergence would pay these fractional inputs. The new Hessian upper bound and (N48) allow legitimate positive linear source approximations to be transferred without estimating their coefficientwise absolute envelopes. They do not transfer Lee--Yang structure to a nonlinear retained predictor.

There is a strict amplitude limitation. Multiplying a source by any positive scalar changes `V` and `F_p` but leaves every `Q_p` and the entire standardized root measure unchanged. Thus even complete knowledge of the normalized spectrum cannot rule out a slowly varying multiplier.

More precisely, suppose at some previously chosen normalization `b(a)=a^\zeta L(a)` a fixed positive test satisfies

\[
F_p\left(b(a)\sum_x f(ax)\sigma_x\right)\longrightarrow F_*>0.
\]

By homogeneity, the functional at the pure-power normalization is exactly

\[
F_p\left(a^\zeta\sum_x f(ax)\sigma_x\right)
=\frac{F_p\left(b(a)\sum_x f(ax)\sigma_x\right)}{L(a)^p}.
\tag{N50}
\]

A finite strictly positive full-mesh limit of this one **unnormalized** fractional observable is therefore equivalent to `L(a)` tending to a finite strictly positive constant, under the displayed `F_*` hypothesis. This is a fractional amplitude witness, parallel to the variance witness already recorded in session 2. It does not supply that witness or a convergent logarithmic amplitude primitive.

The distinction is useful: (N43)--(N49) can identify shape and higher-law uniqueness at a paid variance scale; (N50) isolates the additional scalar amplitude which the original fixed pure-power field needs. Neither step establishes special conformal covariance.

## 11. Interface with the parallel Poisson smoothing route

The simultaneous [symmetry-04.md](symmetry-04.md) develops the positive convolution evolution of the normalized Poisson/Student source as its radius increases. That note owns the Bessel hitting-time representation, the radius generator, and its original-center alias estimates. The present manuscript only supplies the comparison which can be inserted into its already specified source evolution.

In its notation, if a radius step is a positive translation mixture after a deterministic radial factor, (N21) applies exactly to the center-averaged `F_p` and the center-averaged `V^q`. Alternatively, (N22) bounds the loss by

\[
\frac{A_p}{2}\bigl(\sup_z V_a(z,r)\bigr)^{q-1}
\times\hbox{the actual center-averaged variance loss}.
\tag{N51}
\]

The separate note's alias bounds, if adopted with their proved hypotheses, then compare these expressions with the original center. No average of `V^q` is silently replaced by `(average V)^q`, and no sign of the variance-normalized radial correction is inferred. The five-spin certificates show why a new critical-scale estimate is required even after the positive convolution evolution has been obtained.

## 12. What is closed and what remains open

The new complete implications in this note are:

* the signed lower covariance sandwich (N10)--(N12), uniform in support at fixed variance;
* the upper fractional Hessian (N5), convex companion (N6), and finite smoothing budgets (N7), (N21)--(N22);
* stability in the original signed `L^2` source difference, (N19)--(N20);
* the exact variance-normalized drift and variance-clock resolvent, (N28)--(N34), including its endpoint hypothesis;
* explicit actual Ising examples of both normalized smoothing signs, (N39)--(N40);
* a Gaussian-component-aware root measure, the countable fractional separation criterion, and the original-law metric bound (N48).

No universal normalized monotonicity remains to be assumed: it is false. The unresolved task is to estimate the displayed production ratio or its future averages for the actual critical macroscopic sources, and to establish enough full-mesh fractional limits at a paid variance scale. Fixed amplitude still needs an unnormalized witness such as (N50). The general exterior-four-site/high-order signed Hessian question is unchanged and was not rescanned.

These are authors' written derivations in an exploration task, not an independent review or a literature-priority claim. No numerical experiment is required for the two sign certificates; both use exact finite-model formulas. Only this new session-1 manuscript was written by this branch.

## Source record

1. [Frozen Phase 1 fourth-cumulant matrix and field comparison](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md): existing full absolute-field Loewner comparison, fourth projection inequality, and fourth-root Minkowski. These retain their corrected prior provenance.
2. [Frozen Phase 1 pressure Mellin flow](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/pressure-mellin-flow-batch-06.md) and [magnetic root measure](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/magnetic-root-measure-batch-07.md): existing factorization conventions, scalar root information, and the earlier `1<p<2` construction. Their accepted scope is as recorded in normalization-03.
3. [normalization-03.md](normalization-03.md): the adopted `2<p<4` functional, signed lower Hessian, radial Schur inequality, one-spin calibration, exact original-law production, and finite-strength Mellin tails. The new upper bounds and normalized analysis above extend these results.
4. [Session-2 status at the read-only snapshot](https://github.com/TheorySwampland/ising-model-cache/blob/49f1c565df74194b36742e46d1d820b2b6409726/research/critical-3d-ising-conformal-limit-phase-2-session-2/output/status.md) and [pressure-dilation.md](https://github.com/TheorySwampland/ising-model-cache/blob/49f1c565df74194b36742e46d1d820b2b6409726/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-dilation.md), both read in full: the already proved conditional three-scalar variance criterion and its remaining slowly varying amplitude/higher-uniqueness obligations. Its frozen regularity and endpoint inputs are not independently re-certified here.

The two-replica calculation, Gamma integral, convex companion, signed `L^2` stability, variance-clock identity, five-spin examples, and fractional separation argument are proved explicitly in this manuscript; no additional external theorem is imported for them beyond the elementary analytic facts stated in their proofs.
