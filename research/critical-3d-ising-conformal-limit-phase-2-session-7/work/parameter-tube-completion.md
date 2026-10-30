# Parameter tubes and spatially nonuniform completion hardening

**Seventeenth-batch continuation.** [RLT](radial-locality-transport.md) pays localized oscillations of the full bounded-field radial action and keeps unbounded physical exterior amplitudes in a separate surface-cost insertion. The resulting complete-density and source-sensitive comparisons replace the radial volume cost by a covariance quadratic bulk cost plus a surface hardness sum; homogeneous fixed-local buffers may grow like \(g^\theta\), \(\theta<1/2\), and the full-field cutoff becomes \(g\gtrsim L_n^2\min(\sqrt{L_n},n)/\eta_n\). The original Ising boundary modulus and the stated all-state scope remain explicit.

Date: 2026-10-29, America/Los_Angeles. Sixteenth exploration batch.
Starting main: 6a41cfee1244e2ca767db896370cc0484056e14f.
The complete [ENTRY.md](../ENTRY.md) was read.
Status: author derivations extending the retained SCB/SCH/UCH
inputs; not independent review, formal certification or a
priority claim.

The completion comparison can tolerate explicitly bounded
temperature errors and spatially varying hardness and quadrature
order. Exact critical tuning of the completion is not assumed
below. The new thermal cost is a quadratic form in the critical
Ising covariance, rather than the absolute sum of all edge
errors. A second coupling retains the individual source through
a bilinear covariance form.

The additional published input is Ding--Song--Sun's covariance
domination for arbitrary, possibly mixed-sign, external fields.
A heatbath sandwich converts that inequality into concentration
for a nonlinear bounded-difference tilt. This also keeps the
physical exterior fields untruncated. The radial integral itself
is retained exactly, with its previously paid linear-volume cost.

## 1. Models, state class and radial inputs

At site \(x\), take the symmetrization of the positive radial
Gaussian quadrature \(Q_{g_x,N_x}\) used in
[UCH](uniform-completion-hardening.md), with \(g_x\ge g_0\) and
\(1\le N_x<\infty\). Hard sites have prior
\(\tfrac12(\delta_{-1}+\delta_1)\) and \(g_x=\infty\).
Write
\[
 \tau_x=g_x^{-1},\qquad \phi_x=s_x(1+u_x),\qquad
 0\le J_{xy}\le B\quad(x\sim y).
\]
There is no physical external field. The interaction is
\(\sum_{\langle xy\rangle}J_{xy}\phi_x\phi_y\).

For the all-Gibbs-state statement, require that the union of the
site alphabets be bounded for each system:
\(\sup_x\max\operatorname{supp}Q_{g_x,N_x}<\infty\).
The bound need not be uniform in a sequence of systems, and none
of the constants below depends on that bound. Every Gibbs state
of such a system is allowed, with no translation or spin-flip
symmetry assumption. This includes homogeneous finite-order
completions, and genuinely varying orders whenever their
combined supports remain bounded.

The same conclusions include free-boundary accumulation states
of the actual continuous priors, or mixed discrete/continuous
priors, obtained from finite free volumes. More generally they
apply to any DLR state for which the two uniform bounds below
are supplied. They are **not** an all-state theorem for an
unbounded family of site alphabets or for arbitrary untempered
continuous Gibbs states.

The retained one-site bounds and the CH24 checkerboard argument
extend to the varying even priors and bounded couplings:
\[
 \begin{gathered}
 E_\nu\exp\!\left(b\sum_{x\in A}\phi_x^4\right)
                      \le e^{C|A|}\quad(A\ \text{finite}),\\
 E_\nu e^{c g_xu_x^2}\le C\quad(g_x<\infty),\qquad
 u_x=0\quad(g_x=\infty).
 \end{gathered}
 \tag{PTC1}
\]
Here and below constants may depend on the fixed coupling bound
\(B\), but not on the site orders, the state, or the volume.

For the first bound, CH21 supplies the uniform prior quartic
moment. CH24 uses only that moment, evenness, bounded
nearest-neighbor couplings and finiteness of its weighted
exponential expectation before dividing by its square root.
The bounded union of alphabets supplies precisely that
finiteness. In finite continuous free volumes it follows from
quartic confinement; Fatou passes the bound to free limits.
For the second bound, repeat UCH4 with the site's own \(g_x\)
and local field \(\sum_yJ_{xy}\phi_y\). Its factor
\(\exp(C|h|/g_x+h^2/g_x)\) is paid by the first bound on the
finitely many neighbors. This argument does not use a critical
coupling or a completion correlation inequality.

Without bounded combined support, the initial weighted
exponential expectation in the infinite-volume checkerboard
argument need not already be finite. Truncating it does not
justify the original division automatically. A temperedness or
moment theorem addressing that issue is an additional premise.

## 2. A nonlinear concentration consequence of arbitrary-field domination

Let \(\mu_h\) be ordinary ferromagnetic Ising on a finite graph,
with fixed nonnegative edge couplings and an arbitrary real
field \(h\). Write \(G_0(x,y)=E_{\mu_0}\sigma_x\sigma_y\).
Ding--Song--Sun, Corollary 1.3, gives
\[
 0\le\operatorname{Cov}_{\mu_h}(\sigma_x,\sigma_y)
                       \le G_0(x,y).
 \tag{PTC2}
\]
The lower bound is FKG. The arbitrary-sign qualification on
\(h\) is essential here: the completion exterior need not have
a common sign.

Let \(F\) be any real function on the spin space, and suppose
\[
 \frac12\sup_{\sigma_{x^c}}
       |F(+,\sigma_{x^c})-F(-,\sigma_{x^c})|\le a_x,
 \qquad a_x\ge0.
\]
For \(t\ge0\), put
\(\mu_t=e^{tF}\mu_h/\mu_he^{tF}\).
Its single-site conditional field differs from the corresponding
field of \(\mu_h\) by a number in \([-ta_x,ta_x]\). Consequently
there is a joint coupling with
\[
 \sigma^{h-ta}\le\sigma^t,\sigma^h\le\sigma^{h+ta}.
 \tag{PTC3}
\]
The tilted law need not be attractive. To construct the coupling,
run all four finite single-site heatbath chains with common
clocks and uniform random numbers. Ferromagnetic monotonicity
of the two bounding Ising kernels, together with the displayed
conditional-field bounds, preserves each outer-to-middle
ordering. Take a stationary subsequential joint limit; the four
marginals have their specified finite Gibbs laws.

Set \(K(a)=\sum_{x,y}a_xG_0(x,y)a_y\). By PTC3,
\[
 \begin{split}
 |E_{\mu_t}F-E_{\mu_h}F|
 &\le\sum_xa_x\bigl(m_x(h+ta)-m_x(h-ta)\bigr)\\
 &=\int_{-t}^{t}\sum_{x,y}a_xa_y
              \operatorname{Cov}_{\mu_{h+sa}}(\sigma_x,\sigma_y)\,ds\\
 &\le2tK(a).
 \end{split}
\]
Integration of the logarithmic moment generating function, and
the same argument for \(-F\), prove
\[
 \boxed{\log E_{\mu_h}e^{t(F-E_{\mu_h}F)}
                       \le t^2K(a),\qquad t\in\mathbb R.}
 \tag{PTC4}
\]
This proof bounds a nonlinear tilt through two ordinary Ising
laws; it does not apply PTC2 to the tilted law itself.

For \(r_F=e^F/E_{\mu_h}e^F\), Jensen and PTC4 imply
\[
 \|r_F\|_q\le e^{qK(a)}\quad(q\ge1),\qquad
 \|r_F-1\|_2^2\le e^{4K(a)}-1.
 \tag{PTC5}
\]
In particular the last norm is at most \(C\sqrt{K(a)}\)
when \(K(a)\le1\), uniformly in all fields \(h\).

For a box \(D=\Lambda_L\), let
\[
 \begin{gathered}
 \delta J_e=J_e-\beta_I,\qquad
 F_D(s)=\sum_{e=xy\subset D}\delta J_e s_xs_y,\\
 a_x=\sum_{\substack{e\subset D\\e\ni x}}|\delta J_e|,
 \qquad
 \mathcal E_D^2=\sum_{x,y\in D}a_xG_I(x,y)a_y .
 \end{gathered}
 \tag{PTC6}
\]
The half-oscillation of \(F_D\) is at most \(a_x\).
The finite free critical covariance is bounded entrywise by
\(G_I\), so \(\mathcal E_D\) bounds the density error in PTC5.
No sign restriction is imposed on \(\delta J_e\).

If \(|\delta J_e|\le\epsilon\), the ordinary Ising infrared
variance bound gives
\[
 \mathcal E_D
 \le6\epsilon\sqrt{V_I(\mathbf1_D)}
 \le C\epsilon(1+L)^{5/2}.
 \tag{PTC7}
\]
This replaces the deterministic log-density cost
\(C\epsilon L^3\). It is a sufficient finite-observation
tube, not an identification of the physical temperature
crossover exponent.

## 3. Keeping the complete radial density

Fix the exterior physical record \(\psi=\phi_{D^c}\), and put
\(h_x=\sum_{y\notin D,\ y\sim x}J_{xy}\psi_y\).
Only the outer layer carries \(h\).
Let \(\pi_D^h\) be ordinary Ising in \(D\) at internal coupling
\(\beta_I\), with that same field. Exact integration gives the
conditional completion sign law proportional to
\[
 \begin{split}
 &\pi_D^h(s)\exp\{F_D(s)+R_D(s;h)\},\\
 R_D(s;h)
 &=\log E_{\otimes_{x\in D}Q_{g_x,N_x}}
    \exp\!\left\{\sum_{x\in D}b_x(s,h)u_x+
      \sum_{e=xy\subset D}J_e s_xs_yu_xu_y\right\},\\
 b_x(s,h)&=\sum_{\substack{y\in D\\y\sim x}}J_{xy}s_xs_y+h_xs_x .
 \end{split}
 \tag{PTC8}
\]
Hard-site radial variables are identically zero.
The formula contains the whole radial action.

Since
\(\left|\sum_{e\subset D}J_es_xs_yu_xu_y\right|
 \le3B\sum_{x\in D}u_x^2\),
the varying-site version of SCH3 gives
\[
 \sup_s|R_D(s;h)|\le
 A_D(\psi):=C\sum_{x\in D}\tau_x(1+h_x^2),\qquad
 \alpha_D:=\sum_{x\in D}\tau_x .
 \tag{PTC9}
\]
Set \(A_D=0\) if \(\alpha_D=0\).

For \(\alpha_D\le1\) and a sufficiently large fixed \(g_0\),
PTC1 pays the physical exterior:
\[
 E_\nu e^{8A_D}\le C,\qquad
 E_\nu[A_D^2e^{4A_D}]\le C\alpha_D^2.
 \tag{PTC10}
\]
Indeed \(h_x^2\le C\sum_{y\notin D,\ y\sim x}\psi_y^2\).
The coefficient of \(u_y^2\) after this substitution is
\(k_y=C\sum_{x\in D,\ x\sim y}\tau_x\), with
\(\sum_yk_y\le C\alpha_D\).
Using \((1+u_y)^2\le2+2u_y^2\), write
\(A_D\le C\alpha_D(1+U)\), where \(U\) is a normalized
nonnegative weighted average of the exterior \(u_y^2\).
Jensen and PTC1 give \(Ee^{c g_0U}\le C\), without any
independence premise. Increasing \(g_0\) pays PTC10.
There is no truncation of exterior amplitudes.

Retain the exterior in the reference measure
\(\Pi(d\psi,ds)=\nu(d\psi)\pi_D^{h(\psi)}(ds)\), and define
\[
 r_\psi(s)=
 \frac{\exp\{F_D(s)+R_D(s;h(\psi))\}}
      {\pi_D^{h(\psi)}\exp\{F_D+R_D\}} .
\]
If \(\mathcal E_D\le1\) and \(\alpha_D\le1\), then
\[
 \boxed{\|r-1\|_{L^2(\Pi)}
                 \le C(\alpha_D+\mathcal E_D).}
 \tag{PTC11}
\]
To see this, first use \(r_F=e^{F_D}/\pi_D^he^{F_D}\).
Pointwise,
\(e^{-2A_D}\le r/r_F\le e^{2A_D}\), whence
\(\|r-r_F\|_{L^2(\pi_D^h)}
 \le2A_De^{2A_D}\|r_F\|_2\).
PTC5 bounds \(\|r_F\|_2\le e^{2\mathcal E_D^2}\)
uniformly in \(\psi\), and PTC10 pays its exterior average.
The other difference is bounded by PTC5.

The old \(\alpha_D\) cost has not been replaced by a quadratic
hardness form. Such an improvement would require localized
half-oscillation bounds on the **integrated** \(R_D(s;h)\).
PTC9 bounds its supremum only. It does not supply those
localized bounds, especially with unbounded physical exterior
fields. PTC4 identifies a useful next lemma if such bounds can
be proved; it does not pay them.

## 4. Source transport and a sharper source-dependent thermal route

Let \(q_x\) be real and supported in
\(\Lambda_K\subset D^-=\Lambda_{L-1}\), and set
\[
 \begin{gathered}
 w_x=|q_x|,\qquad
 V_I(w)=\sum_{x,y}w_xG_I(x,y)w_y,\\
 B_D(w)=\sum_xw_xE_{D^-,\beta_I}^{+}\sigma_x,\qquad
 \rho_q=\sum_x|q_x|\sqrt{\tau_x},\\
 \sqrt{V_I(w)}\le B_q,\qquad
 B_D(w)\le\epsilon_b B_q,\qquad 0\le\epsilon_b\le1,\\
 \Theta_p(\epsilon)=
   \epsilon^{1/p}[\log(e/\epsilon)]^{(p-1)/(2p)},
 \qquad\Theta_p(0)=0 .
 \end{gathered}
 \tag{PTC12}
\]
Here \(B_q>0\) is a chosen source scale, not a coupling.
SCB7--SCB9 give the boundary transport and a Gaussian
envelope for every mixture of \(\pi_D^h\) on this support.

Using a conditional maximal coupling for PTC11, then the
SCB boundary coupling, and finally restoring the radii,
gives one configuration coupling with \(\mu_I\) such that
\[
 \boxed{\left\|\sum_xq_x(\phi_x-\sigma_x)\right\|_p
 \le C_p\left\{
 B_q\left[(\alpha_D+\mathcal E_D)^{1/p}
                    +\Theta_p(\epsilon_b)\right]+\rho_q\right\}.}
 \tag{PTC13}
\]
Assume \(\alpha_D+\mathcal E_D\le1\).
The spin part of this coupling is chosen before the coefficients,
so the estimate holds simultaneously for all supported lists
satisfying the stated inequalities.

For clarity, the mismatch \(p\)-moment in the maximal coupling
is bounded by
\[
 2^{p-1}\int |r-1|
             \left|\sum_xq_xs_x\right|^p\,d\Pi
 \le C_p(\alpha_D+\mathcal E_D)B_q^p .
\]
This uses the Gaussian reference-source moments and
Cauchy--Schwarz, not an unweighted mismatch probability times
a maximum source size. PTC1 and the triangle inequality in
Gaussian Orlicz norm pay the last term in PTC13.
The same \(L^2\) density estimate also gives
\[
 \left\|\sum_xq_x\phi_x\right\|_{\psi_2}
       +\left\|\sum_xq_x\sigma_x\right\|_{\psi_2}
                         \le C(B_q+\rho_q).
 \tag{PTC14}
\]

There is a second route which can be better for a particular
source. Put
\(\mathcal U_D(w)=\sum_{x,y\in D}w_xG_I(x,y)a_y\).
Let \(\pi_{D,J}^h\) be the Ising law with the actual internal
couplings \(J\), before the radial correction.
Couple it and \(\pi_D^h\) between
\(\pi_D^{h-a}\) and \(\pi_D^{h+a}\) by the same heatbath
construction as PTC3. If their two outer configurations are
\(\sigma^-\le\sigma^+\), define
\(T_w^J=\tfrac12\sum_xw_x(\sigma_x^+-\sigma_x^-)\).
PTC2, integrated along \(h+ta\), gives
\[
 \boxed{
 E T_w^J\le\mathcal U_D(w),\qquad
 E e^{tT_w^J}\le
       \exp\{t\mathcal U_D(w)+t^2V_I(w)/2\},\quad t\ge0.}
 \tag{PTC15}
\]
Both statements hold conditionally on every physical exterior.

For the second assertion, PTC2 integrated along an arbitrary
linear source gives the centered Gaussian moment generating
bound for each of \(\sum w_x\sigma_x^\pm\).
Cauchy--Schwarz applied to their difference gives the centered
Gaussian bound for \(T_w^J\), regardless of their dependence.
The first assertion bounds its conditional mean.
This is also a common coupling for all nonnegative weights.

If \(\mathcal U_D(w)\le\epsilon_t B_q\), \(0\le\epsilon_t\le1\),
the SCB tail integration therefore gives an alternative bound
\[
 \boxed{\left\|\sum_xq_x(\phi_x-\sigma_x)\right\|_p
 \le C_p\left\{
 B_q\left[\alpha_D^{1/p}+\Theta_p(\epsilon_t)
                       +\Theta_p(\epsilon_b)\right]+\rho_q\right\}.}
 \tag{PTC16}
\]
Only \(\alpha_D\le1\) is required here; smallness of the global
\(\mathcal E_D\) is unnecessary.
Indeed compare the radial density first with \(\pi_{D,J}^h\).
Its \(L^2\) error is \(C\alpha_D\) by PTC9--PTC10.
PTC15 and the reference SCB envelope give the required Gaussian
moments of this actual-coupling Ising source, uniformly when
\(\epsilon_t\le1\). Then perform the thermal sandwich and the
boundary coupling. PTC14 holds for this route as well.

The covariance matrix is positive semidefinite, so
\(\mathcal U_D(w)\le\sqrt{V_I(w)}\mathcal E_D\).
Thus PTC16 can retain strong source-location information even
when perturbations away from the source make the global
quadratic cost large. PTC13 has no thermal logarithmic factor.
These are two available couplings, not a claim that a single
coupling simultaneously realizes their pointwise minimum for
every source.

No one-sided temperature simplification has been inserted.
A below-critical coupling can be treated by these bounds, and
errors above \(\beta_I\) are explicitly paid. Discarding the
positive coupling errors, or replacing the quadratic cost by
an unproved susceptibility of the perturbed model, would remove
the control that makes the arbitrary-state comparison valid.

## 5. A uniform spatial tube gives full-field and entire-source transport

Use the normalization, \(P(f)\), \(S_4(f)\), Hermite spaces and
reference variance \(v_{I,a}\) from SCB17--SCB24. Set
\(n=\lceil1/a\rceil\), \(H_n=\eta_n^{-1}\),
\(K_n=\lceil4nH_n\rceil\), where
\(0<\eta_n\le e^{-1}\) and \(\eta_n\to0\).
Choose \(L_n>K_n+1\) using only the original Ising boundary
function:
\[
 \begin{gathered}
 m_I^+(L_n-K_n-1)\le\eta_n/(C_0n),\\
 \sup_{z\in\mathbb Z^3}\alpha_{z+\Lambda_{L_n}}
                         \le c_0\eta_n,\qquad
 \sup_{z\in\mathbb Z^3}\mathcal E_{z+\Lambda_{L_n}}
                         \le c_0\eta_n .
 \end{gathered}
 \tag{PTC17}
\]
Here the quadratic form in each translated box uses its actual
edge errors and the translated critical Ising kernel.
The environment and the state may both depend on \(n\).

For a cut-off Schwartz source,
\(q_x=v_{I,a}^{-1/2}f(ax)\zeta(ax/H_n)\), SCB18 gives
\(V_I(|q|)^{1/2}\le CP(f)\) and
\(B_D(|q|)\le C\eta_nP(f)\).
There is also the elementary bound
\(\sum_xq_x^2\le Cn^{-1}S_4(f)^2\), since
\(v_{I,a}\ge cn^4\).
Cauchy--Schwarz therefore yields
\(\rho_q\le C\sqrt{\eta_n/n}\,S_4(f)\).
The same estimates for arbitrary bounded coefficients on
translated radius-\(n\) cubes give a common Gaussian cube
envelope. Translation invariance of the environment or state
is not needed; the translated budgets in PTC17 replace it.

Repeating the unchanged cube-tail and Hermite summations of
SCB, with \(q=\max(p,2)\), proves
\[
 \boxed{
 \begin{gathered}
 \|\Psi_{\nu,a}-\Psi_{I,a}\|_{L^p(H_{-5})}
                           \le C_p\Theta_q(\eta_n),\\
 E_\nu e^{\|\Psi_{\nu,a}\|_{-19/4}^2/A^2}
       +E_{\mu_I}e^{\|\Psi_{I,a}\|_{-19/4}^2/A^2}\le4,\\
 \sup_{\|z\|_1\le H}
 |E_\nu e^{z\cdot Y_{\nu,a}}-E_{\mu_I}e^{z\cdot Y_{I,a}}|
       \le C_{\mathbf f}H\Theta_2(\eta_n)e^{C_{\mathbf f}H^2}.
 \end{gathered}}
 \tag{PTC18}
\]
The source vectors use any fixed finite list of Schwartz tests.
All fixed mixed moments and entire-source derivatives follow
as in SCB25. The extra radial term
\(\sqrt{\eta_n/n}\) is absorbed by \(\Theta_q(\eta_n)\)
for \(q\ge2\). For a single \(L^1\) source the direct estimate
is \(C[\eta_n+\sqrt{\eta_n/n}]S_4(f)\); the sharper SCB22
\(O(\eta_n)\) mean is not asserted for this general spatial
budget.

For a homogeneous completion with an imperfectly specified
coupling, suppose
\(|J-\beta_c^{[N]}(g)|\le\epsilon_n\).
The retained critical displacement is \(O(g^{-1})\), so a
concrete sufficient version of PTC17 is
\[
 \boxed{
 g\ge C|\Lambda_{L_n}|/\eta_n,\qquad
 \epsilon_n\le c\,\eta_n(1+L_n)^{-5/2},
 \qquad g\ge g_0.}
 \tag{PTC19}
\]
Indeed \(\alpha_D=|D|/g\), while
\(\mathcal E_D\le C L_n^{5/2}(g^{-1}+\epsilon_n)\).
Every Gibbs state at this potentially mistuned coupling is
included for each finite quadrature order. The designated
continuous free-state version is included on the previously
stated scope. This is a robust diagonal comparison, not
universality at a fixed nonzero temperature error.

## 6. A smaller universal entire-source band on the admissible exponent range

[IHS8](infrared-hardening-selection.md) already proves that
a full-scale tight pure-power limit for the original fixed
Ising model must have \(1/2<\Delta\le3/4\).
Use this necessary restriction to select one smaller error
schedule, without assuming the existence or tightness of
any proposed limit:
\[
 t_n=\sqrt n\,\ell(n),\qquad
 \ell(n)\uparrow\infty,\qquad
 \eta_n=e^{-t_n}.
 \tag{PTC20}
\]
For example \(\ell(n)=\log\log(e^e+n)\) suffices.

For every fixed \(c>0\) and \(1/2<\Delta\le3/4\), let
\(\Phi_{\nu,a}=ca^{3-\Delta}\sum_x\phi_x\delta_{ax}\),
and define \(\Phi_{I,a}\) similarly.
The unchanged infrared bound gives
\(d_a=ca^{3-\Delta}\sqrt{v_{I,a}}
 \le C_c n^{\Delta-1/2}\), so \(d_a^2\le C_c\sqrt n=o(t_n)\).
Consequently PTC18 yields
\[
 \begin{gathered}
 \|\Phi_{\nu,a}-\Phi_{I,a}\|_{L^p(H_{-5})}
                 \le C_{p,c} n^{\Delta-1/2}\Theta_q(e^{-t_n})
                    \longrightarrow0,\qquad q=\max(p,2),\\
 \sup_{\|z\|_1\le H}
 |E_\nu e^{z\cdot\Phi_{\nu,a}(\mathbf f)}
       -E_{\mu_I}e^{z\cdot\Phi_{I,a}(\mathbf f)}|
 \le C_{\mathbf f,H}d_a e^{-t_n/2}(1+t_n)^{1/4}
                                e^{C_{\mathbf f,H}d_a^2}
                    \longrightarrow0 .
 \end{gathered}
 \tag{PTC21}
\]
Every fixed source derivative follows on a larger polydisc.
The same schedule works for every fixed amplitude, exponent in
this range, moment order, finite completion order and allowed
state. It does not claim uniformity over unbounded amplitudes
or source radii depending on \(n\).

If the separate, still-unproved boundary hypothesis
\(m_I^+(r)\le C_\kappa(1+r)^{-\kappa}\) is supplied, choose
\(L_n=K_n+2+\lceil(C_\kappa C_0n/\eta_n)^{1/\kappa}\rceil\).
Then a sufficient homogeneous hardness/tuning window is
\[
 \boxed{
 g\ge\exp\{C_\kappa\sqrt n\,\ell(n)\},\qquad
 \epsilon_n\le\exp\{-C'_\kappa\sqrt n\,\ell(n)\}.}
 \tag{PTC22}
\]
Constants can be increased to pay PTC19 for all \(n\).
Without that boundary power, PTC17's inverse-boundary selection
is the unconditional statement.

This improves SCB's exponential-in-\(n\) entire-source band on
every exponent still eligible for the fixed-model target.
It does not restrict arbitrary diagonal families at exponents
above \(3/4\), and SCB's original schedule remains available
on the larger formal interval \(1/2<\Delta<1\).
The optimization constructs neither an infrared limit nor
its non-Gaussianity, amplitude or conformal covariance.

## 7. Sources and remaining work

- J. Ding, J. Song and R. Sun,
  [*A New Correlation Inequality for Ising Models with External
  Fields*, arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3).
  The primary PDF was opened directly. Corollary 1.3,
  equation (1.4), is exactly the arbitrary-field covariance
  domination in PTC2. Theorem 1.1 has the stronger finite
  field-difference statement. PTC3--PTC5 and their thermal
  applications above are the present author derivations.
- [SCB](source-weighted-completion-boundary.md), read in full:
  the boundary weighted-disagreement theorem, source Gaussian
  envelopes, and unchanged cube/Hermite/entire-source operations.
- [SCH](static-completion-hardening.md), read in full:
  SCH2--SCH10's complete radial integral and prior exponential
  estimates. The present spatial extension keeps those exact
  integrals rather than a finite-order action expansion.
- [UCH](uniform-completion-hardening.md), through UCH11, and
  [CH](completion-compactified-hardness.md), CH21--CH28:
  the radial concentration and the precise all-state
  checkerboard finiteness condition.
- [IH](inhomogeneous-hardening.md), its model and spatial
  comparison sections: the already established continuous-free
  weighted-potential result is distinct from the present
  arbitrary-state finite-alphabet parameter tube. It is not
  being re-proved or relabeled.
- [IHS](infrared-hardening-selection.md), IHS8:
  the retained fixed-model necessary exponent restriction.

The new paid results are the arbitrary-field nonlinear
concentration lemma, the quadratic complete-density tube,
the source-sensitive thermal sandwich, and their spatial
all-state and optimized entire-source consequences.
The unresolved improvements are localized oscillation control
for the integrated radial correction, a broader state theorem
for unbounded sitewise alphabets, and an effective original
Ising boundary rate. Fixed-hardness universality and the actual
critical homogeneous infrared construction remain open.

