# The odd observable projection under changing actual laws

Date: 2026-10-28 (America/Los_Angeles). Sixth direction-8 exploration
batch, from main c2dee357a8aec69ab20467a588e44bd14622b964.
The complete ENTRY.md was reread. These are author derivations using
the explicitly inherited inputs below, not an independent audit or
a claim of literature priority.

## 1. Result and the law distinction

Session 9's [quasilocal odd matching][QM] already extends the
original nearest-neighbor critical Ising projection to the
summed-oscillation completion of local odd records. It also proves
uniform matching on compact observable families and entire source
matching under that **original law**. Its application to a changed
conditional kernel keeps the original retained prior. None of those
statements is claimed as new here.

This note transports that projection under actual changes of the
full microscopic law. The competing laws can have signed multispin
interactions, lack association, fail translation invariance, and
belong to different Gibbs phases. The cost is the all-record
conditional-defect window proved in [MD]. A single coupling works
for the whole observable family. The resulting comparison includes
the competing laws' Gaussian envelopes, their nonlinear source
experiments, and a projected complete hardening remainder.

Let \(\mu_0\) be the specified critical nearest-neighbor Ising law on
\(\mathbb Z^3\), with coupling \(\beta_I\), covariance \(G\), and
\[
 M(h)=E_{\mu_h}\sigma_0,\qquad h\ge0,
 \tag{CP1}
\]
where \(\mu_h\) is the same pair model in homogeneous field h.
Critical continuity, uniqueness, and the all-real-field covariance
comparison used below are the paid inputs of MD2--MD8.

For each real mesh \(a>0\), let \(\nu_a\) be any Gibbs law whose
single-spin conditional half-log odds satisfy
\[
 \left|\ell_{a,x}(\eta)
        -\beta_I\sum_{y\sim x}\eta_y\right|\le\epsilon_a
 \quad\hbox{for every site and every exterior record}.
 \tag{CP2}
\]
Use the positive specification versions stipulated in MD3. A
complete perturbation with
\(\sup_x\sum_{S\ni x}\|\Phi_{a,S}\|_\infty\le\epsilon_a\)
qualifies. A bound only on typical records does not imply CP2.

Choose \(f_0\ge0\), compact smooth and at least one on
\([-2,2]^3\), and set
\[
 \begin{split}
 v_a&=E_{\mu_0}\left(\sum_x f_0(ax)\sigma_x\right)^2,&
 d_a&=c_a\sqrt{v_a},\\
 \rho_a&=c_a^2a^{-3},&
 \omega_a&=c_a a^{-3}M(\epsilon_a).
 \end{split}
 \tag{CP3}
\]
Here \(c_a>0\) is a common deterministic normalization. Throughout,
assume \(d_a\le D<\infty\), \(\rho_a\to0\), and \(\omega_a\to0\).
Both original variance normalization and pressure normalization
meet the first two conditions. At pressure normalization,
MD18--MD20 identify the third as
\[
 \omega_a\asymp\frac{M(\epsilon_a)}{M(b_a)},
 \qquad b_a=P_I^{-1}(a^3).
 \tag{CP4}
\]
No magnetic exponent is inserted, and
\(\epsilon_a/b_a\to0\) is not substituted for CP4.

For an odd continuous quasilocal record O, write
\[
 \delta_uO=\tfrac12\sup_\sigma
       |O(\sigma^{u,+})-O(\sigma^{u,-})|,
 \qquad \mathcal A(O)=\sum_u\delta_uO<\infty.
 \tag{CP5}
\]
Oddness makes \(\mathcal A\) a norm on this space. QM defines its
continuous linear projection \(\lambda_O\), with
\[
 \lambda_{\sigma_u}=1,\qquad
 |\lambda_O|\le\mathcal A(O).
 \tag{CP6}
\]
Let \(\mathcal K\) be any precompact family for this norm; its
closure is taken in the same odd quasilocal completion. In particular
\(A_*=\sup_{O\in\mathcal K}\mathcal A(O)<\infty\).

Use the fixed weighted source space
\[
 \mathcal H=\{f:\langle z\rangle^4f\in H^2(\mathbb R^3)\},
 \qquad \mathcal E=\mathcal H^*.
 \tag{CP7}
\]
For a spin configuration \(\zeta\), define
\[
 \mathcal O_a^O(\zeta)
   =c_a\sum_xO(\tau_x\zeta)\delta_{ax},
 \qquad
 \Phi_a(\zeta)=c_a\sum_x\zeta_x\delta_{ax}.
 \tag{CP8}
\]
All sums first converge absolutely at fixed a for bounded O, and
the estimates below give their Hilbert-valued moment bounds.

**Theorem CP-A.** Under CP2--CP7, for every finite \(p\ge1\),
\[
 \boxed{\sup_{O\in\mathcal K}
 \|\mathcal O_a^O-\lambda_O\Phi_a\|_{L^p(\nu_a;\mathcal E)}
 \longrightarrow0.}
 \tag{CP9}
\]
There is also a coupling of the two actual full configurations,
independent of O and of the source, such that
\[
 \sup_{O\in\mathcal K}
 \|\mathcal O_a^O(\zeta)-\lambda_O\Phi_a(\sigma)\|_{L^p(\mathcal E)}
 \longrightarrow0,
 \quad \zeta\sim\nu_a,\quad \sigma\sim\mu_0 .
 \tag{CP10}
\]
The supremum is outside the \(L^p\) norm. An expected supremum
over an arbitrary compact class would require an additional
entropy argument and is not asserted.

The scalar in these statements is the **original-law** \(\lambda_O\).
They do not define the fixed-strength projection of a different
critical model. The window is allowed to shrink with the mesh.

## 2. One coupling controls every summable-oscillation record

MD5--MD7 construct a four-way coupling with
\[
 \sigma^-\le\zeta\le\sigma^+,\qquad
 \sigma^-\le\sigma\le\sigma^+,
 \quad \sigma^\pm\sim\mu_{\pm\epsilon_a},\quad\sigma\sim\mu_0.
 \tag{CP11}
\]
This construction uses comparison of the one-site probabilities
with the two ferromagnetic envelopes. It does not require
monotonicity of the competing specification.

The telescoping bound for a quasilocal O is
\[
 |O(\tau_x\zeta)-O(\tau_x\sigma)|
 \le\sum_u\delta_uO\,
                   (\sigma^+_{x+u}-\sigma^-_{x+u}).
 \tag{CP12}
\]
It follows by finite-coordinate changes and continuity; every
coordinate disagreement costs \(2\delta_uO\), and the corresponding
envelope difference is two.

Put \(u_x=C_{\mathcal H}c_a\langle ax\rangle^{-4}\). Since
\(\|\delta_{ax}\|_{\mathcal E}
=C_{\mathcal H}\langle ax\rangle^{-4}\), CP12 gives
\[
 \begin{split}
 D_O&:=\|\mathcal O_a^O(\zeta)
                 -\mathcal O_a^O(\sigma)\|_{\mathcal E}
       \le Z_O:=\sum_yv_y(\sigma_y^+-\sigma_y^-),\\
 v_y&=\sum_xu_x\,\delta_{y-x}O,\qquad
 \sum_yv_y=\mathcal A(O)\sum_xu_x,\\
 E D_O&\le E Z_O
       =2M(\epsilon_a)\mathcal A(O)\sum_xu_x
       \le C\mathcal A(O)\omega_a .
 \end{split}
 \tag{CP13}
\]
No spatial moment of the oscillation profile is needed. In
particular the constant does not grow with the location of a
finite support.

For a nonnegative sequence v, the all-field comparison on the
**reference pair model** gives
\[
 E_{\mu_{\pm\epsilon_a}}
 \exp\{t(\sigma_v-E\sigma_v)\}
 \le \exp\{\tfrac12t^2V_0(v)\},
 \qquad V_0(v)=\sum_{y,z}v_yG(y-z)v_z .
 \tag{CP14}
\]
To see the all-real-t assertion, integrate the second derivative
of the log partition function along the field profile
\(\pm\epsilon_a+t v\). Nonnegative coefficients v permit the
entrywise covariance upper bound; arbitrary signs are not
silently inserted into a Loewner comparison.

Translation invariance of the reference covariance, Minkowski
in \(L^2(\mu_0)\), and the unit-cube envelope give
\[
 V_0(v)^{1/2}\le\mathcal A(O)V_0(u)^{1/2}
                   \le C\mathcal A(O)d_a .
 \tag{CP15}
\]
Cauchy--Schwarz in the coupled law therefore yields
\[
 E e^{t(Z_O-EZ_O)}
 \le e^{2t^2V_0(v)},\qquad
 \|Z_O\|_p\le C\mathcal A(O)(\omega_a+\sqrt p\,d_a).
 \tag{CP16}
\]
This is an envelope with a small mean, not a small Gaussian
variance. That distinction accounts for the interpolation
modulus below.

The inherited odd convex-moment comparison under \(\mu_0\) also
has a Hilbert-valued form:
\[
 \|\mathcal O_a^O(\sigma)\|_{L^p(\mathcal E)}
 \le C\sqrt p\,\mathcal A(O)d_a,\qquad p\ge2.
 \tag{CP17}
\]
Here are the dimension details. For finitely many Hilbert
coordinates, apply the scalar comparison to each coordinate of
\(\sum_xh_xO_x\). Its spin envelope has coefficient
\(\sum_x|\langle h_x,e_j\rangle|\delta_{y-x}O\).
Summing the coordinate variance proxies and using
\[
 \sum_j|\langle h_x,e_j\rangle
             \langle h_y,e_j\rangle|
 \le\|h_x\|\|h_y\|
\]
bounds the total by \(\mathcal A(O)^2V_0(u)\). Each pair of
translated u-profiles has covariance at most \(V_0(u)\), by
Cauchy--Schwarz and stationarity. Minkowski for the sum of
squared coordinates supplies the factor \(C\sqrt p\).
Finite-coordinate approximation proves CP17.

Combining CP13, CP16, and CP17 proves the actual-law envelope
\[
 \boxed{
 \|\mathcal O_a^O(\zeta)\|_{L^p(\mathcal E)}
 \le C\mathcal A(O)\{\sqrt p\,d_a+\omega_a\},\qquad p\ge2.}
 \tag{CP18}
\]
The competing law has acquired this bound through the coupling.
No association or spin-flip symmetry of \(\nu_a\) was assumed.

For bounded \(d_a+\omega_a\) and \(0<\omega\le1\), define
\[
 \vartheta_p(\omega)
 =\omega^{1/p}
       [\log(e/\omega)]^{(p-1)/(2p)} .
 \tag{CP19}
\]
Truncate \(D_O\) at
\(C\mathcal A(O)\sqrt{\log(e/\omega_a)}\). On the lower event,
use its first moment CP13; on the upper event, use CP16.
Increasing the truncation constant absorbs the Gaussian tail.
This proves
\[
 \boxed{
 \|D_O\|_p\le C_p\mathcal A(O)\vartheta_p(\omega_a).
 }
 \tag{CP20}
\]
At \(\omega_a=0\), take the right side to be zero. The same
coupling CP11 works for all O simultaneously.

## 3. Paying the original-law projection in the fixed Hilbert space

The coefficient and scalar projection are inherited from QM.
For clarity, the needed full-field extension is recorded here.

For a fixed local odd O, set
\(R_x=O_x-\lambda_O\sigma_x\). The Phase-1 current insertion
argument, adopted by QM, gives
\[
 |E_{\mu_0}R_0R_z|\le C_OG(z),\qquad
 e_O(R):=\sup_{|z|_\infty>R}
       \frac{|E_{\mu_0}R_0R_z|}{G(z)}\longrightarrow0.
 \tag{CP21}
\]
This uses Panis's nearest-neighbor current mixing and local
current IIC theorem, through the bounded parity-insertion
derivation in [LO]. No extension to the quartic sign action
is being assumed.

Expand the squared Hilbert norm, bound each Gram factor by
\(u_xu_y\), and split \(y-x\) at radius R. The far pairs cost
\(C d_a^2e_O(R)\). Each fixed near offset costs at most
\(C_Oc_a^2a^{-3}\), by Cauchy--Schwarz in the sampled weights.
Thus
\[
 \|\mathcal O_a^O-\lambda_O\Phi_a\|_{L^2(\mu_0;\mathcal E)}^2
 \le C d_a^2e_O(R)+C_O\rho_a(1+R)^3 .
 \tag{CP22}
\]
First fix R and take \(a\downarrow0\); then take \(R\to\infty\).
The moment envelope CP17 upgrades the result to every finite p.

Local odd records are dense in the \(\mathcal A\) completion.
Both CP17 and \(|\lambda_O|\le\mathcal A(O)\) control a change
of record by its \(\mathcal A\) distance. A finite net of the
precompact family therefore proves
\[
 \eta_{\mathcal K,p}(a):=
 \sup_{O\in\mathcal K}
 \|\mathcal O_a^O-\lambda_O\Phi_a\|_{L^p(\mu_0;\mathcal E)}
 \longrightarrow0 .
 \tag{CP23}
\]
This supplies no rate for current mixing. Boundedness of
\(\mathcal A(O)\) alone cannot replace precompactness, as QM's
drifting-translate example already shows.

Apply CP20 to \(O-\lambda_O\sigma_0\), whose oscillation norm
is at most \(2\mathcal A(O)\), and use CP23. The quantitative
form of CP9 is
\[
 \boxed{
 \sup_{O\in\mathcal K}
 \|\mathcal O_a^O-\lambda_O\Phi_a\|_{L^p(\nu_a;\mathcal E)}
 \le\eta_{\mathcal K,p}(a)
            +C_pA_*\vartheta_p(\omega_a).
 }
 \tag{CP24}
\]
Applying CP20 to O itself proves CP10 with the same bound,
up to its constant. This pays the change of the actual prior,
which the original-law projection by itself does not pay.

## 4. Entire composite-source experiments

The bounds also apply to any finite source list
\[
 X=\sum_{j=1}^n t_j\mathcal O_a^{O_j}(f_j),\qquad
 Y=\Phi_a\!\left(\sum_{j=1}^nt_j\lambda_{O_j}f_j\right),
 \quad
 O_j\in\mathcal K,\qquad
 \sum_j|t_j|\|f_j\|_{\mathcal H}\le r .
 \tag{CP25}
\]
The constants do not grow with n. Both X and Y are evaluated
under the actual \(\nu_a\) for the first statement below.
Define their normalized exponential tilts of that same law.

Let \(u_a=\eta_{\mathcal K,1}(a)+\omega_a\), and, for small
positive u, write
\[
 \mathfrak r_C(u)=u\,e^{C\sqrt{\log(e/u)}} ,
 \qquad \mathfrak r_C(0)=0.
 \tag{CP26}
\]
CP24 and Minkowski give \(E_{\nu_a}|X-Y|\le C_ru_a\).
CP18 gives Gaussian moment envelopes for X and Y, uniformly
over CP25. Their means need not be zero, but are bounded;
hence Jensen bounds every interpolating normalizer away from
zero uniformly.

If \(S=|X|+|Y|\), then \(|X-Y|\le S\). For every fixed integer
k and fixed r, splitting at \(C\sqrt{\log(e/u_a)}\) gives
\[
 E_{\nu_a}\bigl[|X-Y|S^ke^{rS}\bigr]
 \le C_{r,k}\mathfrak r_{C_{r,k}}(u_a).
 \tag{CP27}
\]
The upper tail is paid by the Gaussian envelope, and the lower
part by the first moment. Polynomial logarithms are absorbed
in the exponential shown in CP26.

The exponential difference inequality proves the log-MGF and
TV assertions below. For symmetric relative entropy, integrate
the tilted variance of \(X-Y\) along \((1-t)X+tY\), as in TE7,
and use \((X-Y)^2\le|X-Y|S\). Thus
\[
 \boxed{
 \begin{split}
 |\log\nu_ae^X-\log\nu_ae^Y|
       &\le C_r\mathfrak r_{C_r}(u_a),\\
 \|\nu_a^X-\nu_a^Y\|_{\rm TV}
       +D_{\rm sym}(\nu_a^X,\nu_a^Y)
       &\le C_r\mathfrak r_{C_r}(u_a).
 \end{split}}
 \tag{CP28}
\]
An additional useful bound is
\(D_{\rm sym}\le C_r[\eta_{\mathcal K,4}(a)
+\vartheta_4(\omega_a)]^2\), by Cauchy--Schwarz and CP24.
Neither bound is advertised as optimal.

All mixed polynomial moments converge by telescoping and
CP18/CP24. Complex source coefficients with the same absolute
budget in CP25 give convergence of the entire Laplace
functions on bounded sets; probability and entropy statements
are restricted to real sources.

There is a cross-law version. On the fixed coupling CP11, use
X on \(\zeta\sim\nu_a\) and Y on \(\sigma\sim\mu_0\).
The same proof gives CP28 for the two joint tilted laws.
Disintegrating CP11 supplies two source-independent Bayes
kernels between the actual full configurations. Data processing
therefore gives the same TV and symmetric-KL bound in both
transport directions. This uses the two true priors, not a
common-prior replacement.

For a measurable retained record T under \(\nu_a\), the exact
retained sources are
\[
 \Gamma_X(T)=\log E_{\nu_a}[e^X\mid T],
 \qquad
 \Gamma_Y(T)=\log E_{\nu_a}[e^Y\mid T].
 \tag{CP29}
\]
Projection of CP28 gives the same bound between these two
exact retained experiments with their actual retained prior.
A reverse reconstruction from T needs a separate conditional
source-loss estimate, such as GP or BC; CP29 does not assume
that hidden-source fluctuations are zero.

The all-law cross-model window cannot be improved just by
allowing composite observables: taking
\(\mathcal K=\{\sigma_0\}\) recovers MD's sharp magnetic
counterexample. This does not claim necessity of the window
for an even critical subclass, or for same-law CP9 alone.

## 5. A projected complete nonlinear hardening remainder

For the actual homogeneous quartic model at its own critical
coupling \(\beta_g=\beta_c(g)\), let \(\nu_g\) be its exact
sign marginal and
\[
 m_{g,0}(s)=E_{\mu_g}[\phi_0\mid s].
\]
SM1 and the complete differentiated action bounds, also used
in OP58, give the exact decomposition
\[
 \begin{split}
 m_{g,0}
  &=s_0+\frac1g L_{\beta_g,0}+\frac1{g^2}U_g,\\
 L_{\beta,0}
  &=\frac{-3s_0+2\beta\sum_{|e|_1=1}s_e}{16}.
 \end{split}
 \tag{CP30}
\]
Here \(U_g\) is the **entire** remainder, defined by this identity.
The Cauchy estimates on the complete source expansion give
constants \(C,\alpha>0\), uniform for large g, with
\[
 \|U_g\|_\infty\le C,\qquad
 \sum_xe^{\alpha|x|_\infty}\delta_xU_g\le C .
 \tag{CP31}
\]
The mean and the remainder are odd. Fair-outside truncation
has \(\mathcal A\)-error at most
\(C(1+R)^3e^{-\alpha R}\). On each finite spin alphabet the
truncated family is bounded and finite dimensional. Consequently
\(\{U_g:g\ge g_0\}\) is \(\mathcal A\)-precompact.

The complete critical sign action, including its true critical
shift, obeys CP2 with \(\epsilon_g=C_0/g\). Choose any
\(g=g(a)\to\infty\) for which
\[
 c_a a^{-3}M(C_0/g(a))\longrightarrow0 .
 \tag{CP32}
\]
At pressure normalization this is exactly the MD response
criterion \(M(C_0/g(a))/M(b_a)\to0\). It is a sufficient window,
not a claimed improvement of QF's explicit \(a^2g\to\infty\)
spin-field comparison.

Define the well-specified original-IIC calibration
\[
 \boxed{
 \widehat c_g=\lambda_{m_{g,0}}
   =1+\frac{12\beta_g-3}{16g}
                   +\frac{\lambda_{U_g}}{g^2},
 \qquad |\lambda_{U_g}|\le C .}
 \tag{CP33}
\]
This number includes all nonlinear odd terms of the exact mean.
It is not asserted to be the fixed-g quartic magnetic coefficient.

The new information beyond the known \(O(g^{-2})\) remainder
bound is its projected, **rescaled** vanishing under the actual
moving sign law:
\[
 \boxed{
 \left\|g(a)^2\!\left[
 \mathcal M_{a,g}-\Phi_{a,g}^{s}
       -g(a)^{-1}\mathcal L_{a,\beta_g}
       -g(a)^{-2}\lambda_{U_g}\Phi_{a,g}^{s}
 \right]\right\|_{L^p(\nu_g;\mathcal E)}
 \longrightarrow0 .}
 \tag{CP34}
\]
Here \(\mathcal M,\mathcal L,\Phi^s\) are the fields of
\(m_{g,0},L_{\beta_g,0},s_0\) with the common coefficient \(c_a\).
Indeed the expression in brackets, multiplied by \(g^2\), is
exactly \(\mathcal O_a^{U_g}-\lambda_{U_g}\Phi_a^s\);
CP24 applies to the compact family CP31. It also gives the
entire source comparison for this rescaled remainder, as in
CP25--CP28.

The first-order spatial filter in CP34 matters. With
\(\mathsf L=6I-\operatorname{Adj}\), CP30 can equivalently be
written
\[
 m_{g,0}-\widehat c_gs_0
 =-\frac{\beta_g}{8g}(\mathsf Ls)_0
        +\frac1{g^2}(U_g-\lambda_{U_g}s_0).
 \tag{CP35}
\]
For a fixed Schwartz test f, summation by parts and the linear
actual-law envelope give
\[
 \begin{split}
 \|\mathcal M_{a,g}(f)-\widehat c_g\Phi_{a,g}^s(f)\|_p
 \le{}& C_{p,f}(d_a+\omega_a)\frac{a^2}{g}\\
 &+\frac{\eta_{\mathcal U,p}(a)
                 +C_p\vartheta_p(\omega_a)}{g^2},
 \qquad \mathcal U=\{U_g:g\ge g_0\}.
 \end{split}
 \tag{CP36}
\]
The sampled test Laplacian has weighted \(H^2\) norm
\(O_f(a^2)\); Schwartz derivatives of order four suffice.
The same bound holds in the dual of
\(\{f:\langle z\rangle^4f\in H^4\}\), using the
dimension argument of CP17 for the second differences of
evaluation vectors.

One cannot omit the Laplacian from the **\(g^2\)-rescaled**
statement without separately paying \(g a^2\). Nor can one
replace the conditional mean by the physical spin in CP34:
the conditional amplitude noise has a different fluctuation
scale. The established SM/QF noise estimate remains separate.
CP34 is an observable-remainder theorem, not a second-order
physical-field universality assertion.

## 6. Limits of the result and continuation

The projection on the original critical law is inherited.
The additional result is that it survives a specified change
of the actual prior, uniformly on compact families, even when
the competing specifications are not attractive. The same
construction controls entire nonlinear source experiments and
the complete scaled hardening remainder.

The proof pays the law change with the magnetic sandwich.
A small norm of an even perturbation alone does not establish
CP32; the separate even-law comparison in
[even-critical-stability.md](even-critical-stability.md) has
its own thermal and phase costs. Its spin-field coupling is
not automatically a coupling of arbitrary nonlinear local
records.

At fixed finite g, CP32 does not hold as \(a\downarrow0\).
Thus neither CP33 nor the original-IIC theorem closes OP's
fixed-g physical/sign projection test. A uniform current
projection for the actual quartic model, a proven finite-block
certificate, or another paid mechanism is still required.

This note supplies no scale-uniform evolution of the retained
strong interaction, no strict transverse contraction O1, and
no Cauchy estimate comparing the original model at different
meshes. The pure-power normalization, macroscopic non-Gaussian
floor, full real-mesh uniqueness, and conformal target remain open.

## Dependencies

- [MD](magnetic-defect-window.md), MD3--MD17 and MD18--MD26:
  four-way all-record sandwich, reference all-field comparison,
  actual-law envelopes, and magnetic-response window.
- [QM]: original-law odd quasilocal completion, compact-family
  projection, masks, parity, and entire sources. Read at the
  sixth-batch snapshot named above.
- [LO]: the fixed-local original-law coefficient and its bounded
  current-parity insertion proof. The primary current inputs are
  [Panis, arXiv:2406.15243v2, Theorems 2.5 and 3.1](https://arxiv.org/html/2406.15243v2).
- [QF](quantitative-full-law-coupling.md), QF10--QF13:
  the weighted Hilbert evaluation and original variance envelope.
- [TE](true-law-source-experiments.md), TE7--TE11:
  joint-tilt entropy identity and two-way Bayes data processing.
- [SM]: complete differentiated hardening expansion; [OP]:
  the actual fixed-g projection problem and the first-order
  coefficient constraint. These fixed-g certificates remain
  logically distinct from CP32--CP36.
- [GP](growing-period-transport.md) and
  [BC](block-contact-source-flow.md): separately paid conditional
  source losses when a reverse record reconstruction is needed.

[QM]: ../../critical-3d-ising-conformal-limit-phase-2-session-9/work/quasilocal-odd-matching.md
[LO]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/local-odd-projection.md
[MD]: magnetic-defect-window.md
[SM]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/source-matching.md
[OP]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/observable-projection-energy.md

