# Two-sided nonlinear-budget transfer to a positive plane source

Date: 2026-10-27. Forward exploration from main 6dac6b3e2dbe314e1fee6ca8ca0a2b71496d0434. The complete unit ENTRY.md was reread. This new note develops a quadratic offset-averaging mechanism for the positive plane source. It does not re-audit the retained interaction or the conditional source kernels.

## 1. Result and scope

The one-sided relative comparison in retained-interaction-response.md can be made two-sided on an explicitly paid original-model scale window. The new mechanism is a cancellation in a deterministic average of plane offsets: the first variation of the pressure deficit cancels exactly, and its remaining Jensen production is bounded by a genuine variance production.

Let
\[
w_x=b f((x-c)/R),\qquad X=\sum_xw_x\sigma_x,
\qquad Z=\sum_x(\mathcal A_mw)_x\sigma_x,
\tag{PD1}
\]
where \(\mathcal A_m\) is the positive column aggregation onto
\(Q_m=\{x:x_1\in m\mathbb Z\}\), as in RI9. The underlying law is always the prescribed critical free nearest-neighbor Ising state. The amplitude b is arbitrary and positive. Let
\[
V=E X^2,\qquad K=-\kappa_4(X),\qquad B=K/V^2,\qquad
\ell=m/R.
\tag{PD2}
\]

For a fixed nonzero positive profile in the classes specified below, define the paid error
\[
\boxed{
\zeta_{R,m}
=C_f\left\{\frac mR+
                 \frac{m^2}{R^{4/3}B}\right\}.
}
\tag{PD3}
\]

When \(\zeta_{R,m}\) is sufficiently small, the conclusions include
\[
\sup_{t>0}
\left|
\frac{\mathscr H_Z(t)}{\mathscr H_X(t)}-1
\right|
\le C\zeta_{R,m},
\qquad
\mathscr H_Y(t)=\frac{t^2\operatorname{Var}Y}{2}
                       -\log Ee^{tY}.
\tag{PD4}
\]

The same estimate holds after X and Z are divided by their own actual standard deviations. It gives two-sided relative comparison of the fourth defect and every complete \(2<p<4\) pressure-Mellin functional. The scalar covariance deficits have relative error \(O(\sqrt{\zeta_{R,m}})\), uniformly on the whole positive strength axis. A metric for the defect-normalized Lee--Yang root probabilities has error \(O(\zeta_{R,m})\).

Using the explicitly adopted actual Binder growth,
\[
\inf_c R^{3/4}\log(2+R)B_{R,c}\longrightarrow\infty,
\tag{PD5}
\]
the power choice \(m\asymp R^{1-\theta}\) makes these errors vanish whenever
\[
\boxed{\qquad 17/24<\theta<1.\qquad}
\tag{PD6}
\]

An endpoint with a logarithmic gain is also paid:
\[
m\asymp\frac{R^{7/24}}{\sqrt{\log(2+R)}}.
\tag{PD7}
\]

The actual total ordinary-pin budget transfers relatively, and its integrated nonlinear conditional response obeys
\[
\sup_{0<T\le T_0}
\left|
\frac{\mathcal N_{Z/\sqrt{\operatorname{Var}Z}}(T)}
     {\mathcal N_{X/\sqrt V}(T)}-1
\right|
\le C_{f,T_0}
\left\{\sqrt{\zeta_{R,m}}+\frac1{RB}\right\}
\longrightarrow0.
\tag{PD8}
\]

The plane source is observable on the exact local separator-only retained law. All contributing pins for this source lie on its planes. No comparison of its microscopic spatial mark law with the bulk source's mark law is inferred.

Every displayed nonlinear relative conclusion in this note has the additional adopted premises in Section 2. In particular, it is not a consequence of public DSS's entrywise covariance comparison alone. The conclusion still permits \(B\to0\); it does not produce a fixed positive limiting nonlinear response or solve pressure noncollapse.

## 2. Premises and provenance

### 2.1 Inputs already paid in this unit

The following are used without repeating their proofs:

* [retained-interaction-response.md](retained-interaction-response.md), RI9--RI21: the positive plane map, its exact nesting, its divergence flow, and original-law source transfer.
* The same note, RI48--RI51: the positive-core cover using translations that preserve the plane grid, and the comparison of its offset sources.
* [boundary-load.md](boundary-load.md), BL2: the actual lower bound
  \(\operatorname{Var}S_{B_R}\ge cR^{13/3}\), from its stated public reflected-current input.
* [separator-flow.md](separator-flow.md) and [retained-entropy-flow.md](retained-entropy-flow.md): the exact local zero-source separator specification and its product conditional interior law.

The profile assumption for the coefficient estimates is
\[
f\ge0,\quad f\not\equiv0,\quad
|f(u)|+|\nabla f(u)|
\le C_f(1+|u|)^{-\eta},\qquad \eta>3.
\tag{PD9}
\]
It includes the compact, Gaussian, and Poisson profiles used below. Centers are arbitrary real c, amplitudes are arbitrary b, and integer plane-grid alignments may be fixed arbitrarily.

### 2.2 The stronger adopted source comparison

This note additionally adopts the signed positive-field covariance comparison inherited by session-1, with its recorded frozen Phase-1 provenance. Its use here is precisely the following form. For a nonnegative summable coefficient vector q, a signed summable direction d, and \(Y_q=\sum q_i\sigma_i\), let G be the original covariance form and \(C_{tq}\) the covariance form under the actual original tilt \(e^{tY_q}\). Then
\[
\boxed{
0\preceq G-C_{tq}
\preceq
\min\{1,t^2V(q)\}\,G,\qquad
t\ge0,\quad V(q)=E Y_q^2.
}
\tag{PD10}
\]

The exact statement is N11 of session-1's
[normalization-04.md at c0d38e2a](https://github.com/TheorySwampland/ising-model-cache/blob/c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/normalization-04.md).
Its relevant derivation and infinite summable-source scope were read for this application. The upper bound on \(C_{tq}\) is its inherited signed Loewner input. Its lower bound follows from the exact two-replica identity and \(Ee^{tY_q}\le e^{t^2V(q)/2}\). These two premises are kept distinct.

The pressure-deficit sublevel-gauge construction is taken from
[normalization-07.md at c0d38e2a](https://github.com/TheorySwampland/ising-model-cache/blob/c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/normalization-07.md),
RS10--RS22, with its inherited provenance. Those parts were read in the preceding synthesis. Its convexity premise is precisely the lower inequality in (PD10), applied to the source Hessian. Coordinatewise monotonicity follows from ordinary positive-field GHS, and translation invariance from the original state. These properties give the uniform offset comparison in Section 3. No separate fourth-root or fractional Minkowski theorem is required here: the fourth and fractional conclusions will be derived from the whole-strength pressure comparison.

Public Ding--Song--Sun controls covariances entrywise. It does not supply (PD10) for signed d. The Jensen direction below is signed, so substituting entrywise DSS for (PD10) would leave the main proof unpaid.

### 2.3 Actual lower budgets and pin identities

For the asymptotic applications, f is a fixed nonzero nonnegative smooth compact profile, a Gaussian profile, or one of the Poisson profiles in the scope of the cited session-1 transfer. We adopt its actual uniform Binder growth (PD5) and maximal pin-influence bound
\[
\iota_X:=
\frac{\sup_i(EX\sigma_i)^2}{V}
\le C_f/R.
\tag{PD11}
\]
Their scope and frozen-Gaussian provenance are stated in normalization-07, RS35, and
[magnetic-localization-04.md at c0d38e2a](https://github.com/TheorySwampland/ising-model-cache/blob/c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/magnetic-localization-04.md),
PC51--PC55. The relevant pin identities and capture estimates were read for this application.

The nonlinear predictor and noisy-channel theorem of session-1's retained-response-07.md is a separate result. No conditional centering of the present plane-source residual is assumed.

### 2.4 Concurrent whole-axis predictor result

The new [retained-response-08.md at 938e0e7d](https://github.com/TheorySwampland/ising-model-cache/blob/938e0e7dfd1dc2bce65dcb9296a7456289573e51/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-08.md), especially Sections 7--8, was read for this comparison. Its DT66 proves exact mixed-level predictor tensor transport outside terminal-interior collisions. Its DT79--DT83 combine the actual nonlinear predictor with the uniform-fiber source bound to transfer its whole-strength pressure and generalized Mellin budgets, with scale \(D_mS/K\) and the same endpoint \(m=O(R^{7/24}/\sqrt{\log(2+R)})\) as (PD7). The scalar budget and scale conclusions are therefore closely related concurrent progress.

The observable and mechanism differ. That note keeps \(M=E[X\mid\mathcal S_m]\) and uses conditional-projection compensation; it does not assign Lee--Yang roots to M. Here the explicit positive linear plane source Z is controlled through offset Jensen production. Its genuine original-spin source tilt retains scalar Lee--Yang and the ordinary-pin identities, which support Sections 5--7 below, including its defect-normalized root probability. The larger off-cell windows in DT72--DT73 control a specified positive marked sector, not the complete predictor or plane-source budget at those scales. No theorem from retained-response-08 is needed as an additional premise here.

## 3. Offset sources and a quadratic variance production

Let
\[
v^{(r)}=T_{re_1}\mathcal A_mT_{-re_1}w,
\qquad Z_r=\sum_xv_x^{(r)}\sigma_x,
\qquad 0\le r<m.
\tag{PD12}
\]
The target Z is \(Z_0\). Their deterministic coefficient average is
\[
\bar v=\frac1m\sum_{r=0}^{m-1}v^{(r)}
      =\frac1m\sum_{k=0}^{m-1}T_{-ke_1}w,
\qquad \bar Z=Y_{\bar v}.
\tag{PD13}
\]

The second equality is RI50: exactly one offset makes a given site an anchor. All the random variables are functions of the same original spin configuration. No independent-offset model or mixture of source-tilted laws is introduced.

The original flow estimate, applied to every aligned column partition, gives
\[
\max_{0\le r<m}\|Z_r-X\|_2^2
\le C_f b^2m^2R^3.
\tag{PD14}
\]
The positive core of f and BL2 give \(V\ge c_f b^2R^{13/3}\). Thus, for a fixed profile constant,
\[
d_R^2:=
\frac{\max_r\|Z_r-X\|_2^2}{V}
\le C_f m^2R^{-4/3}.
\tag{PD15}
\]

Define the exact variance production
\[
\mathfrak V
=\frac1m\sum_r E(Z_r-\bar Z)^2
=\frac1m\sum_r\operatorname{Var}Z_r
                         -\operatorname{Var}\bar Z.
\tag{PD16}
\]
The Hilbert-space variance identity also gives
\[
\mathfrak V
=\frac1m\sum_r\|Z_r-X\|_2^2-\|\bar Z-X\|_2^2
\le d_R^2V.
\tag{PD17}
\]

This is the cancellation that will pay a quadratic, rather than linear, residual error.

### The small shape comparisons needed around that cancellation

The plane-preserving positive-core cover in RI48--RI49 gives, with
\(\epsilon=C_fm/R<1/4\), the following bounds for both degree-one positive-source gauges used below: the variance norm and each pressure-deficit sublevel gauge N:
\[
(1-\epsilon)N(v^{(0)})
\le N(v^{(r)})\le(1+\epsilon)N(v^{(0)}),
\tag{PD18}
\]
\[
(1-\epsilon)N(w)
\le N(\bar v)\le(1+\epsilon)N(w).
\tag{PD19}
\]

To recall the required point, the cover uses translations in
\(\Gamma_m=m\mathbb Ze_1+\mathbb Ze_2+\mathbb Ze_3\). Those translations commute with \(\mathcal A_m\); unrestricted translations would not justify (PD18). Its constants depend on the fixed profile, not on the gauge, its level, or the magnetic strength.

For the variance gauge, (PD18)--(PD19) and (PD16) imply the sharper comparison
\[
\boxed{
\left|\frac{\operatorname{Var}Z}{V}-1\right|
\le C_f\{\ell+d_R^2\}.
}
\tag{PD20}
\]

Indeed the average variance of the offset sources is within a relative
\(O(\epsilon)\) factor of \(\operatorname{Var}Z\), the variance of \(\bar Z\) is within a relative \(O(\epsilon)\) factor of V, and their exact difference is \(\mathfrak V\le d_R^2V\). This improves the direct square-root-variance triangle estimate, which would be only linear in \(d_R\).

For the pressure-deficit sublevel gauges, the scalar Lee--Yang elasticity used in normalization-07 turns the same statements into
\[
(1-\epsilon)^4\mathscr H_Z(t)
\le\mathscr H_{Z_r}(t)
\le(1+\epsilon)^4\mathscr H_Z(t),
\tag{PD21}
\]
\[
(1-\epsilon)^4\mathscr H_X(t)
\le\mathscr H_{\bar Z}(t)
\le(1+\epsilon)^4\mathscr H_X(t),
\qquad t>0.
\tag{PD22}
\]
These are uniform on the whole strength axis.

## 4. The exact pressure Jensen production

For fixed t define the source functional
\[
\mathcal H_t(q)
=\frac{t^2V(q)}2-\log E e^{tY_q}.
\]
Its Hessian in a signed direction d is exactly
\[
D^2\mathcal H_t(q)[d,d]
=t^2\{G(d,d)-C_{tq}(d,d)\}.
\tag{PD23}
\]

All sources on the segment from \(\bar v\) to any \(v^{(r)}\) are nonnegative. Put
\[
V_*=\max_r\operatorname{Var}Z_r.
\]
The variance along every such segment is at most \(V_*\), by the ordinary \(L^2\) triangle inequality and convexity of a squared norm. Equations (PD10) and (PD23) therefore give
\[
0\le D^2\mathcal H_t(q)[d,d]
\le t^2\min\{1,t^2V_*\}\,G(d,d).
\tag{PD24}
\]

Apply Taylor's integral formula to \(\mathcal H_t(v^{(r)})\) around \(\bar v\), then average over r. The first-order term vanishes exactly because
\(\frac1m\sum_r(v^{(r)}-\bar v)=0\). Thus
\[
\boxed{
0\le
\frac1m\sum_r\mathscr H_{Z_r}(t)-\mathscr H_{\bar Z}(t)
\le
\frac{t^2}{2}\min\{1,t^2V_*\}\,\mathfrak V.
}
\tag{PD25}
\]

This is a quantitative source-averaging identity in the actual model. The field-dependent covariance form and its denominator remain those of the original tilt. No effective pair model is substituted.

### Dividing by the actual non-Gaussian budget

For a positive source Y, its paired Lee--Yang representation is
\[
\mathscr H_Y(t)
=\sum_j\{\lambda_jt^2-\log(1+\lambda_jt^2)\},
\qquad
K_Y=12\sum_j\lambda_j^2,
\qquad
2\sum_j\lambda_j\le V_Y.
\tag{PD26}
\]
A possible Gaussian factor cancels from the deficit. Since
\(x-\log(1+x)\ge x^2/[2(1+x)]\),
\[
\boxed{
\mathscr H_X(t)\ge
\frac{K t^4}{24(1+Vt^2/2)}.
}
\tag{PD27}
\]

The flow bound gives \(V_*\le(1+d_R)^2V\). If \(d_R\le1\), division of (PD25) by (PD27), followed by the elementary bound
\[
\sup_{t>0}
\frac{\min\{1,t^2V_*\}}{t^2}
                    (1+Vt^2/2)\le C V,
\]
shows
\[
0\le
\frac{m^{-1}\sum_r\mathscr H_{Z_r}(t)
                   -\mathscr H_{\bar Z}(t)}
     {\mathscr H_X(t)}
\le C\,\frac{\mathfrak V}{VB}
\le C\,\frac{d_R^2}{B},
\qquad t>0.
\tag{PD28}
\]

Combining this estimate with (PD21)--(PD22) proves
\[
\boxed{
\sup_{t>0}
\left|\frac{\mathscr H_Z(t)}{\mathscr H_X(t)}-1\right|
\le C_f\left\{\ell+\frac{d_R^2}{B}\right\}
\le C\zeta_{R,m}.
}
\tag{PD29}
\]

The lower comparison was already paid by the positive gauges. The new upper comparison is exactly the variance-controlled Jensen production (PD25). A small coefficientwise envelope for the sparse plane source itself is neither available nor used.

## 5. Own variance normalization and complete scalar budgets

Let
\[
U=X/\sqrt V,\qquad
Y=Z/\sqrt{\operatorname{Var}Z}.
\tag{PD30}
\]

The scalar Lee--Yang elasticity satisfies
\[
2\le\frac{t\mathscr H'_X(t)}{\mathscr H_X(t)}\le4.
\]
Together with (PD20), it controls the effect of the change in source scale by \(O_f(\ell+d_R^2)\), uniformly for all \(t>0\). Since a variance-one symmetric source has \(0<B\le2\), this error is at most \(C\zeta_{R,m}\). Thus
\[
\boxed{
\sup_{t>0}
\left|\frac{\mathscr H_Y(t)}{\mathscr H_U(t)}-1\right|
\le C\zeta_{R,m}.
}
\tag{PD31}
\]

Taking \(t\downarrow0\), where
\(\mathscr H(t)=Kt^4/24+O(t^6)\), gives
\[
\left|\frac{K_Y}{K_U}-1\right|\le C\zeta_{R,m}.
\tag{PD32}
\]
The same statement holds before variance normalization.

For every \(2<p<4\), the complete pressure-Mellin functional is a positive multiple of
\[
\int_0^\infty\mathscr H(t)t^{-p-1}\,dt.
\]
Multiplying the pointwise two-sided estimate (PD31) by that positive weight and integrating gives
\[
\boxed{
\left|\frac{F_p(Y)}{F_p(U)}-1\right|
\le C\zeta_{R,m},\qquad 2<p<4.
}
\tag{PD33}
\]
The relative constant is uniform in p because the same pointwise bound is used on the entire integral. No magnetic-strength cutoff or unverified endpoint interchange is needed.

### Scalar covariance deficits require one further estimate

Write
\[
d_U(t)=1-\operatorname{Var}_{tU}(U)=\mathscr H_U''(t)
\]
and similarly for Y. A relative pressure bound cannot simply be differentiated. The scalar Lee--Yang kernels, as derived in normalization-07, RS20, give
\[
\frac{2\mathscr H(t)}{t^2}
\le\mathscr H''(t)\le\frac{12\mathscr H(t)}{t^2},
\qquad
|\mathscr H^{(4)}(t)|\le\frac{48\mathscr H(t)}{t^4}.
\tag{PD34}
\]

At a fixed t, use a centered second difference with step \(qt\),
\(0<q\le1/2\). Equations (PD31), (PD34), and the elasticity bound control the difference of second derivatives by
\[
C\frac{\mathscr H_U(t)}{t^2}
\left\{\frac{\zeta_{R,m}}{q^2}+q^2\right\}.
\]
Choose \(q=\zeta_{R,m}^{1/4}\), adjusting constants in the remaining bounded range of small errors, and divide by the lower bound in (PD34). This proves
\[
\boxed{
\sup_{t>0}\left|\frac{d_Y(t)}{d_U(t)}-1\right|
\le C\sqrt{\zeta_{R,m}}.
}
\tag{PD35}
\]

These are scalar covariance deficits in their two actual source-tilted laws. They are not inverse-covariance actions or a comparison of the complete tilted covariance operators.

## 6. Defect-normalized Lee--Yang root probabilities

For a variance-one positive source Y with paired weights \(\lambda_j\), define
\[
\nu_Y=
\frac{\sum_j\lambda_j^2\delta_{2\lambda_j}}
     {\sum_j\lambda_j^2}.
\tag{PD36}
\]
It is a probability on \([0,1]\), normalized by the fourth defect. A Gaussian factor is absent from its numerator, although weak limits can concentrate at zero.

For \(t>0\), set
\[
\psi_t(r)=\frac8{t^4r^2}
\left\{\frac{rt^2}{2}-\log(1+rt^2/2)\right\},
\qquad \psi_t(0)=1.
\]
Then \(0\le\psi_t\le1\), and the exact identity is
\[
\int\psi_t(r)\nu_Y(dr)
=\frac{24\mathscr H_Y(t)}{K_Yt^4}.
\tag{PD37}
\]

Equations (PD31)--(PD32) imply
\[
\boxed{
\sup_{t>0}
\left|\int\psi_t\,d\nu_Y-\int\psi_t\,d\nu_U\right|
\le C\zeta_{R,m}.
}
\tag{PD38}
\]

In particular, for the probability metric introduced and justified in normalization-07, RS31,
\[
\mathsf d_{\rm def}(\nu,\widetilde\nu)
=\sum_{n\ge1}2^{-n}
\left|\int\psi_{1/(n+1)}\,d(\nu-\widetilde\nu)\right|,
\]
we have
\[
\mathsf d_{\rm def}(\nu_Y,\nu_U)\le C\zeta_{R,m}.
\tag{PD39}
\]
That metric metrizes weak convergence on \([0,1]\). Thus the two defect-normalized scalar root families have the same subsequential weak limits whenever the error tends to zero, even if their unnormalized fourth defects vanish.

This is a root-weight probability on a scalar spectral interval, not a law of spatial source marks.

## 7. Actual ordinary-pin budgets

### 7.1 The sparse source's influence is paid directly

The original profile influence bound (PD11) cannot simply be assigned to the changing sparse profile. Instead, for every lattice site i,
\[
|EZ\sigma_i|
\le |EX\sigma_i|+\|Z-X\|_2.
\]
The ordinary variance triangle inequality therefore gives, when \(d_R<1\),
\[
\boxed{
\sqrt{\iota_Z}
:=\frac{\sup_i|EZ\sigma_i|}
         {\sqrt{\operatorname{Var}Z}}
\le
\frac{\sqrt{\iota_X}+d_R}{1-d_R}.
}
\tag{PD40}
\]

Hence \(\iota_Z\le C_f(R^{-1}+d_R^2)\). Equation (PD32) gives \(B_Z/B=1+O(\zeta_{R,m})\), so
\[
\frac{\iota_Z}{B_Z}
\le C_f\left\{\frac1{RB}+\zeta_{R,m}\right\}.
\tag{PD41}
\]
This is an actual estimate for the amplified sparse coefficients; no smoothness of that coefficient array is assumed.

### 7.2 Total pinned fourth-defect budget

For a positive source \(Y_q=\sum_iq_i\sigma_i\), write
\[
g_i=EY_q\sigma_i,\qquad
S_q=\sum_iq_i g_i^3.
\]
The exact pin identity adopted from magnetic-localization-04 is
\[
K_q=2S_q+P_{{\rm pin},q},\qquad P_{{\rm pin},q}\ge0.
\tag{PD42}
\]
Since \(\sum_iq_i g_i=V_q\),
\[
S_q\le \iota_qV_q^2,\qquad
\frac{2S_q}{K_q}\le\frac{2\iota_q}{B_q}.
\tag{PD43}
\]

Equations (PD11), (PD32), and (PD41)--(PD43) prove, both at the original common amplitude and after own variance normalization,
\[
\boxed{
\frac{P_{{\rm pin},Z}}{P_{{\rm pin},X}}
=1+O_f\left(\zeta_{R,m}+\frac1{RB}\right).
}
\tag{PD44}
\]

The denominator is positive for all sufficiently large scales in the application below. This assertion compares the complete masses, not their locations.

### 7.3 Integrated nonlinear conditional response

For a variance-one positive source \(Y_q\), retain the actual ordinary-spin pin quantities from PC30:
\[
Q_i^Y(t)=
\frac{q_i(1-m_i(t)^2)}2
\left[
\operatorname{Var}_{tY}(Y\mid\sigma_i=-1)
-\operatorname{Var}_{tY}(Y\mid\sigma_i=+1)
\right]\ge0,
\]
\[
\mathcal N_Y(T)=\int_0^T\sum_iQ_i^Y(t)\,dt.
\tag{PD45}
\]

These are the original source-tilted laws and their original single-spin conditionals. Exact moment-record fibers do not enter.

The adopted integrated capture bound PC55 is
\[
0\le1-\frac{\mathcal N_Y(T)}{d_Y(T)}
\le
\frac{(2S_Y/K_Y)(1+T^2/2)^2}
     {1-T^2\iota_Y}.
\tag{PD46}
\]
For any fixed \(T_0\), (PD40) ensures a positive denominator uniformly for \(0<T\le T_0\) at sufficiently large R. Combining (PD35), (PD41), (PD43), and (PD46) proves (PD8).

The plane source weights vanish off \(Q_m\), so only plane sites contribute to its sums in (PD42) and (PD45). No total-variation comparison of the bulk and plane spatial pin-mark laws is claimed. A near equality of their total budgets does not identify their microscopic supports, and no covariance-transported inverse response is substituted for \(\mathcal N_Y\).

## 8. Payment on the actual critical model

For the profiles in Section 2.3, put
\[
g_R=\inf_c R^{3/4}\log(2+R)B_{R,c}.
\]
The adopted original-model input is \(g_R\to\infty\).

For \(m\asymp R^{1-\theta}\), (PD3) gives
\[
\zeta_{R,m}
\le C_fR^{-\theta}
+O_f\left(
\frac{R^{17/12-2\theta}\log(2+R)}{g_R}
\right).
\tag{PD47}
\]
This tends to zero for every \(\theta>17/24\). The constants are uniform in real c, and all amplitudes b cancel.

For the endpoint choice (PD7),
\[
\zeta_{R,m}
\le C_f\left\{
\frac{R^{-17/24}}{\sqrt{\log(2+R)}}+\frac1{g_R}
\right\}\longrightarrow0.
\tag{PD48}
\]
A dyadic integer m can be chosen within fixed multiplicative constants of this expression. Thus the endpoint is paid with an explicit logarithmic gain, without assuming a rate for \(g_R\).

Also,
\[
\frac1{RB}
\le\frac{R^{-1/4}\log(2+R)}{g_R}\longrightarrow0,
\tag{PD49}
\]
which pays the actual pin conclusions.

For an example using a simple pure power, take \(\theta=3/4\), so
\(m\asymp R^{1/4}\). Then
\[
\zeta_{R,m}
=O_f(R^{-3/4})+
o_f(R^{-1/12}\log(2+R)).
\]
All the two-sided nonlinear-budget, covariance-deficit, root-probability, and integrated-pin conclusions therefore hold at this concrete scale.

At pressure normalization \(R=a^{-1}\), the previous source-reconstruction error of the plane source is
\[
\|X_a(f)-\Psi_{a,m}(f)\|_{L^p}
\le C_{p,f}mR^{-3/4}.
\]
At \(\theta=3/4\) it is \(O(a^{1/2})\); the retained-law source tilt and its local zero-source interior reconstruction already have the corresponding original-law entropy control from RI19. The present theorem adds relative nonlinear budgets to that explicit retained source. It does not replace the original normalization or its quantifiers.

## 9. Why the argument advances the previous comparison

The sparse plane aggregation does not satisfy a small absolute coefficientwise envelope around the original bulk source. Its missing coefficients occupy almost the whole bulk. The earlier positive-core argument therefore supplied only a lower bound for its nonlinear budgets.

The new upper bound uses a different quantity: the variance production among all shifted plane sources. Their average is a smooth positive convolution, and their first source variation cancels exactly. The signed covariance-deficit bound pays the remaining second-order Jensen production at every strength. The scalar Lee--Yang lower bound then retains the fourth-defect denominator explicitly until the original Binder growth pays it.

The proof does not assume that offset sources are independent, replace their common spin law by a mixture, differentiate an unproved relative inequality, or compare spatial mark probabilities across different supports. The changing sparse source's influence is bounded directly before invoking the actual pin decomposition.

What remains open is the absolute size of the retained critical nonlinear response. The shared budgets can all tend to zero, while their ratios converge to one and their defect-normalized roots agree. A positive lower floor, a fixed pure-power amplitude with the required full limit, and conformal covariance have not been supplied.

The companion all-record analytic source-counterterm work concerns another mechanism: conditional cumulants and reconstruction errors within fixed finite fibers. This note instead controls the whole-strength response of the actual positive linear source on the interacting retained separator law, under its original marginal.
