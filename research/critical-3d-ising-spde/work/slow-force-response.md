# A signed lower bound for the slow force

Author derivation, 2026-11-30. On the particular critical integer scales selected in the native-path manuscript, the low-frequency Hermite overlap of the [filtered force](filtered-force.md) is positive and at least of order \(R^{-1/2}\). A real magnetic perturbation of the equilibrium state retains its strictly signed nonlinear response after the field is switched off, at every time up to \(R/\log R\) on those same scales. The static starting amplitude comes from the native-current argument. The transfer to compact probes, error estimates relative to that amplitude, and dynamical consequences are shown below. An \(R\)-independent lower bound remains open.

## Starting amplitude and probe transfer

Use the state, probe \(\varphi\), \(Y=M_R(\varphi)/\sqrt{V_R}\), \(D_R=3-\mathbb E Y^4\), semigroup \(P_t=e^{-tH}\), \(d_R=\langle Y,HY\rangle\), and calibrated force \(F=HP_{t_R}Y/q_R(t_R)\) from the [filter construction](filtered-force.md). The response satisfies \(q_R(t_R)\ge\frac12R^{-1/8}d_R\), with \(\log R\ll t_R\le(\log R)^2\). All expectations refer to the original critical infinite-volume free state unless a field is specified.

The external-to-unit input is PC1 and PC20 of the native-path exploration. On its single unbounded sequence of integer scales, for \(g_R(x)=e^{-|x|^2/(2R^2)}\) and \(\chi_R=\sum_{|z|_\infty\le R}G(z)\), they give
\[
 \chi_R\ge cR^{3/2},\qquad
 \frac{-\kappa_4(\sum g_R\sigma)}{\operatorname{Var}(\sum g_R\sigma)^2}
 \ \ge\ c\,\frac{\chi_R}{R^2 L_R}\ \ge\ c' R^{-1/2},
 \qquad
 L_R=\min\{\log(2+R),\,1+\chi_R^{2/3}/R\}.
 \tag{1}
\]
Their \(\delta_R\) is one half of the normalized fourth deficit. These bounds use the proposed Ising proofs at their recorded scope; the critical-scale current and susceptibility estimates are adopted here. [Native-path floor PC1 and PC20](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-capacity-progress.md) · [Scope of the written audit](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-native-binder-floor.md)

The very same \(R\) work for every fixed nonzero nonnegative smooth compact \(\varphi\). Let \(\mathcal Q(w)=(-\kappa_4(\sum_x w_x\sigma_x))^{1/4}\) on nonnegative summable weights. The signed four-point inequality gives coordinatewise monotonicity of \(\mathcal Q\). The positive-cone Minkowski theorem gives its triangle inequality and translation invariance. Choose a lattice cube of side \(m\asymp_\varphi R\) on which \(\varphi(\cdot/R)\ge c_\varphi>0\); tile the lattice by its translates. For each tile an integer translate of \(\varphi(\cdot/R)\), multiplied by \(c_\varphi^{-1}\sup_{\rm tile} g_R\), dominates \(g_R\) on that tile. Gaussian decay gives a uniformly bounded sum of the multipliers. Apply positivity, Minkowski, and summable truncation to deduce \(\mathcal Q(g_R)\le C_\varphi\mathcal Q(\varphi(\cdot/R))\). In the other direction \(\varphi(x/R)\le C_\varphi g_R(x)\) everywhere. Covariance positivity gives \(V_R\le C_\varphi^2\operatorname{Var}(\sum g_R\sigma)\). Hence
\[
            D_R\ge c_\varphi \frac{\chi_R}{R^2 L_R},
 \qquad D_R\ge c'_\varphi R^{-1/2}
 \tag{2}
\]
on the sequence of (1). [Positive-cone triangle inequality, §7](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md) · [Compact-probe tiling](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

We use \(\chi_{AR}\le C_A\chi_R\) for every fixed \(A>1\). Indeed, a cube of side at least \(4AR\) has block variance at least \(c_A R^3\chi_{AR}\) by counting overlaps. Cover it by a bounded number of translates of a cube of side \(\lfloor R\rfloor\); positivity and the \(L^2\) triangle inequality bound the same variance above by \(C_A R^3\chi_R\). Applying the lower overlap estimate inside the positive cube of \(\varphi\) and this doubling comparison yields \(d_R\le C_\varphi/\chi_R\). In particular \(d_R\le C_\varphi R^{-3/2}\) on (1).

## Relative control of the filtered cubic

Write \(S=\sum a_x^2\) and \(U_t=\sum_x a_x(1-\sigma_xm_x)\delta_xP_tY\) in the notation of the [filter construction](filtered-force.md). Keep the covariance sum \(\chi_{C_\varphi R+4\ell}\le C_\varphi\chi_R\) in its spatial concentration argument, before using \(\chi_R\le CR^2\). For \(\ell\ge A(1+t+\log R)\), \(\ell=o(R)\),
\[
 \|U_t-q_R(t)\|_2
 \le C_\varphi d_R\{\ell^6\sqrt{\chi_R/R^3}+e^{-c\ell}\}.
 \tag{3}
\]
At \(t_R\) take \(\ell\asymp(1+\log R)^2\). Equations (1)–(3) give
\[
 \frac{\|U_{t_R}/q_R(t_R)-1\|_2}{D_R}
 \le C_\varphi(1+\log R)^{12}\frac{R^{5/8}L_R}{\sqrt{\chi_R}}+o(1)
 \le C'_\varphi R^{-1/8}(1+\log R)^{13}.
 \tag{4}
\]
This is the relative estimate required to preserve the independently supplied sign. The all-scale absolute error in the previous note could exceed the floor in (2).

Let \(h_3(y)=y^3-3y\) and choose the previous cutoff \(\omega_R=\max\{2\log R/t_R,\sqrt{d_R}\}\to0\). The trapezoidal jump correction is \(O(\|a\|_\infty^2)=O_\varphi(R^{-3})\), so (4) and the weak Stein identity give
\[
  \langle F-Y,h_3(Y)\rangle=(1+o(1))D_R .
\]
The high-band force norm is \(O_\varphi(R^{-7/8})\). For \(Y\) the same band has norm at most \(\sqrt{d_R/\omega_R}=O_\varphi(R^{-3/4}\sqrt{\log R})\) since \(t_R\le(\log R)^2\). Both are \(o(D_R)\) by (2). The uniform sixth moment therefore proves
\[
 \boxed{
 \big\langle \Pi_{[0,\omega_R)}(F-Y),\,h_3(Y)\big\rangle
       =(1+o(1))D_R\ge c_\varphi R^{-1/2}.
 \ }
 \tag{5}
\]
Here and in (5)–(9), relative asymptotics using \(D_R\) refer to the scales of (1).

## Real-field release and penetration to slower frequencies

Let \(M(h)=\mathbb E e^{hY}\), \(\mu_h=e^{hY}\mu/M(h)\), and \(m(h)=\mathbb E_{\mu_h}Y\). At time zero switch off the external field \(h a_x\) and evolve with the *unperturbed* \(P_t\). The zero-field autocorrelation is \(\rho(t)=\langle Y,P_tY\rangle\). Set
\[
 u_h(y)=\frac{\sinh(hy)/M(h)-hy}{h^3},
 \qquad u_0(y)=h_3(y)/6.
\]
These tests have \(\mathbb E u_h'(Y)=0\) by symmetry. Spin-flip and the oddness of \(P_tY\) give the measured signed response
\[
 \mathcal C_R(t,h)=-\langle P_tY,u_h(Y)\rangle
    =\frac{h\rho(t)-\mathbb E_{\mu_h}P_tY}{h^3}
 \quad (h\ne0).
\]
In particular \(\mathcal C_R(t,0)=-\mathbb E[Y_t h_3(Y_0)]/6\) for the stationary zero-field chain. The Lee–Yang product at positive probe yields
\[
   \frac{D_R}{6(1+h^2/2)}\ \le\ \mathcal C_R(0,h)\
                 \le\ \frac{D_R}{6}.
 \tag{6}
\]
The factor of \(h^3\) and the normalization \(M(h)\) in this definition remove the exactly calibrated linear response at every \(R\). [Lee–Yang comparison CA9](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/cubic-amplitude.md)

Fix \(H_0<\infty\). Uniformly on \(|h|\le H_0\), the positive-probe sub-Gaussian moment bound \(1\le M(h)\le e^{h^2/2}\), Taylor's formula and the bounds on \(\cosh\) give
\[
 |u_h(y)|\le C_{H_0}(1+|y|^3)e^{H_0|y|},\qquad
 |u'_h(y)|\le C_{H_0}(1+y^2)e^{H_0|y|},\qquad
 |u_h'''(y)|\le e^{H_0|y|}.
\]
For example \(u_h'(y)=(\cosh(hy)/M(h)-1)/h^2\) and \(0\le M(h)-1\le C_{H_0}h^2\). The displayed bounds are uniform down to \(h=0\). At each fixed probe the spins have bounded support in \(Y\). Across scales the sub-Gaussian bound gives uniform \(L^p\) estimates on the test, its first derivative and the last exponential for every finite \(p\). A flip changes \(Y\) by at most \(2\|a\|_\infty\). The Dirichlet form \(\mathcal E(f,f)=\mathbb E\sum_x(1-\sigma_xm_x)(\delta_x f)^2\) thus gives \(\mathcal E(u_h(Y),u_h(Y))\le C_{H_0}d_R\).

The spectral bounds \(1-e^{-t\lambda}\le t\lambda\) and \(\mathbf1_{\{\lambda\ge b\}}\le\lambda/b\), applied in the bilinear form by Cauchy–Schwarz, now yield
\[
 |\mathcal C_R(t,h)-\mathcal C_R(0,h)|\le C_{H_0}t d_R,\qquad
 |\langle\Pi_{[b,\infty)}Y,u_h(Y)\rangle|\le C_{H_0}d_R/b .
 \tag{7}
\]
By (2), \(d_R/D_R\le C_\varphi/R\). This gives an independent, signed unequal-time estimate across the entire interval
\[
 \boxed{
 \mathcal C_R(t,h)=\mathcal C_R(0,h)\,[1+O_{\varphi,H_0}(1/\log R)]
  \ \ge\ c_{\varphi,H_0}R^{-1/2},\quad
    0\le t\le R/\log R,\quad |h|\le H_0 .
 \ }
 \tag{8}
\]
Taking \(b=(\log R)/R\) in (7) also gives
\[
  -\langle\Pi_{[0,b)}Y,u_h(Y)\rangle
   =\mathcal C_R(0,h)[1+O_{\varphi,H_0}(1/\log R)] .
 \tag{9}
\]
This sharper cutoff is proved for the mixed spectral pairing of \(Y\). For the pairing involving the *force* the cutoff proved in (5) is \(\omega_R\).

At time \(t_R\), the argument of (4) extends (5) to the \(u_h\) tests. In the exact conditional trapezoidal formula of the [filter note](filtered-force.md) the third-derivative bound on the two endpoint interval is at most \(C_{H_0}\) times \(e^{H_0|y|}\) at either endpoint. Conditional averaging as in that formula therefore bounds the jump error by \(C_{H_0}\|a\|_\infty^2\mathbb E[U_{t_R}e^{H_0|Y|}]/q_R(t_R)=O_{H_0}(\|a\|_\infty^2)\), using (4). Centering the first derivative costs at most \(C_{H_0}\|U_{t_R}/q_R(t_R)-1\|_2\). Hence \(\langle \Pi_{[0,\omega_R)}(F-Y),u_h(Y)\rangle=(1+o(1))\mathcal C_R(0,h)\) uniformly on bounded \(h\).

## An early-time comparison on every scale

Quite separately from (1), every sufficiently large \(R\) admits the following comparison, including scales with unknown Binder amplitude:
\[
 \left|\frac{m(h)-\mathbb E_{\mu_h}P_tY}
              {h[1-\rho(t)]}-1\right|
 \le C_{\varphi,H_0} h^2 R^{-1/16},
 \qquad 0<|h|\le H_0,\quad 0<t\le R^{1/16}.
 \tag{10}
\]
Indeed the conditional trapezoidal estimate used above, without dividing by \(q_R(s)\), gives
\[
 |\langle HP_sY,u_h(Y)\rangle|
 \le C_{H_0}\big[\|U_s-q_R(s)\|_2+\|a\|_\infty^2 q_R(s)\big]
\]
since \(\mathbb E u'_h(Y)=0\) and \(\|U_s\|_2\le q_R(s)+\|U_s-q_R(s)\|_2\). Use (3) with \(\chi_R\le CR^2\) and \(\ell=\lceil A(1+s+\log R)\rceil\). Also \(q_R(s)\ge d_R e^{-s}\) from the positive row kernel and its diagonal no-update event. The loss \(1-\rho(t)=\int_0^t q_R(s)\,ds\) is at least \(d_R(1-e^{-t})\). Integrate the displayed bound on \([0,t]\) and divide by \(1-\rho(t)\). The error is at most \(C_{\varphi,H_0}[R^{-1/2}t(1+t+\log R)^6/(1-e^{-t})+\|a\|_\infty^2]\le C'_{\varphi,H_0}R^{-1/16}\). Substituting the definition of \(u_h\) gives (10).

Thus nonlinear release at early times follows the linear variance loss to relative power accuracy even on scales carrying (2). The nonlinearity seen at late time in (8) includes the already present *initial* magnetic deficit; it cannot be credited to nonlinear relaxation created over a fixed early interval.

The field window may also grow. All constants from the above test estimates can be bounded by \(C\exp(C(1+H_0)^2)\), by absorbing the fixed polynomial factors into \(e^{|Y|}\) and using \(\mathbb E e^{s|Y|}\le2e^{s^2/2}\). Thus for any deterministic \(H_R=o(\sqrt{\log R})\), (10) has error \(h^2 R^{-1/16+o(1)}\) uniformly for \(0<|h|\le H_R\). On the scales of (1), (6) only loses the extra factor \(1+H_R^2/2\). For each fixed \(\epsilon>0\), (7) then yields the relative persistence in (8) and (9) on \(t\le R^{1-\epsilon}\) and for the retained band \([0,b)\), \(b=R^{-1+\epsilon}\), for every such field, with relative error \(R^{-\epsilon+o(1)}\). In (9) this error estimates the removed contribution at frequencies \(\lambda\ge b\).

## Gaussian process with identical linear data

Let \(\mathcal H=L^2_0(\mu;\mathbb R)\). Take an isonormal Gaussian family \(W(v)\), \(v\in\mathcal H\). There is a stationary Gaussian Markov evolution on the family: on a cylinder of finitely many \(v_i\), the transition at \(t\) replaces each \(W(v_i)\) by \(W(P_t v_i)+W'((I-P_t^2)^{1/2}v_i)\), using the same independent family \(W'\) in all coordinates. This preserves the Gaussian law and composes by the semigroup and covariance identities. Its first-chaos restriction is unitarily identical to \(P_t\).

The Gaussian spin-indexed coordinates \(W(\sigma_x)\) reproduce every original two-site, two-time covariance at every separation, and the Gaussian filtered force \(W(F)\) reproduces its full first-chaos spectrum and correlations with every linear spin probe. In particular the relative normalization and high-band suppression in the [filter construction](filtered-force.md) hold exactly at the level of this linear comparison. But \(\widehat Y=W(Y)\) is standard Gaussian and \(u_h(\widehat Y)\), now defined using \(M_G(h)=e^{h^2/2}\), is orthogonal to the entire first chaos. The tilted mean after release is exactly \(h\rho(t)\) at every time, and the analogues of both signed mixed pairings vanish for every spectral cutoff. The comparison preserves the linear data and is an auxiliary Gaussian system; the binary-spin Gibbs specification is additional input in the Ising lower bound.

The sign in (5), (8) and (9) consequently uses information independent of the full linear time spectrum and noise normalization. Its magnitude in this argument is limited by the static native-current floor in (1). The open task is to prove a scale-independent lower bound on the signed slow response on an unbounded sequence.
