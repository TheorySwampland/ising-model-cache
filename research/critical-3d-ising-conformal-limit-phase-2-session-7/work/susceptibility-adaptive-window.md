# Susceptibility-controlled hardening and a bootstrap infrared window

Date: 2026-10-29 (UTC), seventh exploration batch. Status: author
derivations with the inherited inputs identified below; not an independent
review or a claim of literature priority. The original conformal-limit
problem remains open.

The previous homogeneous comparison used the worst-case bound
\(\chi_L\le CL^2\). Retaining the actual truncated susceptibility gives
a stronger theorem. Moreover, the finite comparison can be started from
the lower Ising envelope, whose susceptibility is bounded by the actual
soft model. This permits the **smaller of the two susceptibilities** to
control the comparison. A soft infrared construction can therefore pay
the sharper window using its own tightness, without presupposing an
Ising scaling limit.

## 1. Two reference families and the small parameter

Let \(\mu_g\) denote the actual homogeneous quartic free state at
\(\beta_c(g)\), with potential \(g(\phi^2-1)^2\). Two distinct
ordinary ferromagnetic pair references will be used:

| Label \(B\) | Infinite critical reference | Accuracy index \(j_B\) |
| --- | --- | --- |
| \(I\) | The original NN Ising free state at \(\beta_I\) | \(1\) |
| \(R_g\) | The resolvent pair state of RP8–RP20 at \(\beta_R(g^{-1})\) | \(2\) |

The second family and its finite auxiliary cut are exactly those of
[reflection-positive-pair-family.md](reflection-positive-pair-family.md).
Its labels are latent Ising spins; they are not the signs of its auxiliary
Gaussian variable. Nothing below identifies a fixed \(R_g\) model with
the original Ising scaling limit.

At their respective critical parameters define
\[
 G_g(x)=E_{\mu_g}\phi_0\phi_x,\qquad
 G_B(x)=E_B s_0s_x,\qquad
 \chi_g(r)=\sum_{x\in\Lambda_r}G_g(x),\qquad
 \chi_B(r)=\sum_{x\in\Lambda_r}G_B(x).
 \tag{SW1}
\]
Here \(\Lambda_r=\{x:|x|_\infty\le r\}\), with integer radii unless
otherwise stated. Put
\[
 h_B(r,g)=\min\{\chi_B(r),\chi_g(r)\},\qquad
 \eta_B(r,g)=g^{-j_B}h_B(r,g).
 \tag{SW2}
\]
All constants below are uniform for sufficiently large \(g\), including
when \(B=R_g\) varies with \(g\). The fixed moment order may affect its
eventual hardening threshold. Both susceptibilities have a uniform
positive lower bound, from their on-site variances.

The already established sliding estimates are
\[
 \chi_X(L)\le C(L/r)^2\chi_X(r),\qquad
 X=g,B,\quad L\ge r\ge1.
 \tag{SW3}
\]
For NN Ising and quartic this is QB14, using the published sliding-scale
infrared theorem [ADC, Theorem 5.6] with the normalization and parameter
uniformity paid in QB. For the resolvent family it is the observable-level
extension RP22. Its proof and critical-state prescription remain inputs;
the published NN theorem is not substituted for the long-range assertion.

## 2. A finite comparison that can start on either side

Write \(D_L=\{x:|x|_\infty<L\}\). The finite reference uses the fresh
free NN graph for \(I\), and \(C_{D_L}=(I-qA_{D_L})^{-1}\) for \(R_g\).
At the two actual critical parameters, the preceding FK comparisons
provide ordinary pair laws \(\nu_-\), \(\nu_+\) with matrices
\(K_-\le K_B\le K_+\), such that the soft bond law is also between their
FK laws and
\[
 \max_x\sum_y (K_+-K_-)_{xy}\le Cg^{-j_B}.
 \tag{SW4}
\]
For \(I\), use BC1–BC4 and \(|\beta_c(g)-\beta_I|\le C/g\).
For \(R_g\), use RP19–RP20 and the bounded derivative row sum RP29.
The complete weak-even comparison is used once around an ordinary pair
reference, as in RP; no relative ordering of two non-attractive bond laws
is assumed.

Let \(G_{-,L}\), \(G_{B,L}\), \(G_{+,L}\) be the ordinary finite
pair correlations, and set
\(\chi_{*,L}=\max_x\sum_{y\in D_L}G_{*,L}(x,y)\).
The reference-side bound is immediate:
\[
 \chi_{B,L}\le\chi_B(2L).
 \tag{SW5}
\]
It holds for the auxiliary cut because \(C_{D_L}\le C_\infty\)
entrywise; ordinary GKS bounds its finite correlations by the infinite
critical pair correlations.

### 2.1 The lower envelope is controlled by the physical soft covariance

There is also the bound
\[
 \boxed{\chi_{-,L}\le C\chi_g(2L).}
 \tag{SW6}
\]
This is the step needed to avoid a circular assumption about the
reference variance.

In the exact soft amplitude/FK representation, write
\(\phi_x=r_xs_x\). Conditional on the full bond record \(\omega\),
the cluster signs are independent fair signs, independent of the
conditional radii. Consequently, for all \(x,y\),
\[
 G_{g,L}(x,y)
 =E_\omega\!\left[
   \mathbf1_{\{x\leftrightarrow y\}}
             E[r_xr_y\mid\omega]\right],\qquad
 G^{\rm sign}_{g,L}(x,y)=P(x\leftrightarrow y).
 \tag{SW7}
\]
The uniform one-site lower-tail estimate BO17 says
\(P(r_x<1/2\mid\omega)\le1/8\). A union bound, for arbitrary
\(x,y\), therefore gives
\(E[r_xr_y\mid\omega]\ge3/16\); the diagonal has at least this
lower bound as well. Thus
\[
 G^{\rm sign}_{g,L}(x,y)\le\tfrac{16}{3}G_{g,L}(x,y).
 \tag{SW8}
\]
The lower FK comparison gives \(G_{-,L}\le G^{\rm sign}_{g,L}\).
Physical quartic GKS and free-volume monotonicity give
\(G_{g,L}(x,y)\le G_g(x-y)\). Sum over \(y\in D_L\) to obtain
SW6. No attractiveness assertion for the soft bond marginal is used.

### 2.2 Pay the ordinary interpolation before taking infinite volume

For any ordinary finite pair path starting at \(K_0\), with nonnegative
increment of row norm \(d\), LR9–LR11 give
\[
 \chi_t\le\frac{\chi_0}{1-td\chi_0},\qquad
 V_t(w)\le\frac{V_0(w)}{1-td\chi_0},\qquad w\ge0.
 \tag{SW9}
\]
These are finite-volume estimates and allow intermediate couplings on
either side of an infinite-volume critical point.

If \(\chi_B(2L)\) is the smaller available quantity, start at \(K_B\)
and increase to \(K_+\). Monotonicity controls the lower interval,
or apply the same derivative bound to it with the reference row bound.
If \(\chi_g(2L)\) is smaller, start at \(K_-\), use SW6, and
increase all the way to \(K_+\). In either case, provided
\[
 \epsilon_L:=Cg^{-j_B}
           \min\{\chi_B(2L),\chi_g(2L)\}\le\epsilon_0<1,
 \tag{SW10}
\]
the whole envelope interval has bounded susceptibility and
\[
 V_+(w)-V_-(w)\le C\epsilon_L V_{B,L}(w).
 \tag{SW11}
\]
For example, in the second case SW9 gives
\(V_+\le V_-/(1-\epsilon_L)\), and
\(V_-\le V_{B,L}\le V_+\), proving SW11 directly.

GHS source-pressure response and positive coefficient extraction, as in
BC38a–BC42, bound every fixed normalized mixed source moment by
\(C_k\epsilon_L\). All comparisons use the same positive envelope
\(w\); signed or complex test coefficients are handled by their absolute
values in the moment expansion.

Restoring physical quartic amplitudes costs \(C_k/g\) for fixed
normalized moments, by the radial insertion comparison, and \(C/g\)
in squared normalized Hilbert coupling cost, by BO4 and CN5. Hence the
finite laws satisfy
\[
 \left|\frac{V_{g,L}(w)}{V_{B,L}(w)}-1\right|
 \le C(\epsilon_L+g^{-1}),
 \tag{SW12}
\]
and the analogous fixed mixed moment bound. The four-way FK coupling
with maximal-child coloring pays \(C\epsilon_L\) for the sign
fields. Sampling the original conditional soft amplitudes preserves
the physical marginal.

## 3. The infinite critical comparison

For a positive source \(w\) supported in \(\Lambda_N\), let
\(v_B=V_B(w)\). Let \(2k\) sources satisfy \(|u_i(x)|\le w_x\).

**Theorem SW-A.** For sufficiently large \(g\) and sufficiently small
\(\eta=\eta_B(N,g)\),
\[
 \boxed{
 v_B^{-k}\left|
 E_{\mu_g}\prod_{i=1}^{2k}\sum_xu_i(x)\phi_x
 -E_B\prod_{i=1}^{2k}\sum_xu_i(x)s_x
 \right|
 \le C_k\eta^{1/3}[1+\log(1/\eta)]^{k-1}.}
 \tag{SW13}
\]
In particular,
\[
 \frac{V_g(w)}{V_B(w)}=1+O(\eta^{1/3}),\qquad
 |\mathcal B_g(w)-\mathcal B_B(w)|
 \le C\eta^{1/3}[1+\log(1/\eta)].
 \tag{SW14}
\]
There is a coupling for every finite collection of Hilbert-valued
sources \(h_x\) with \(\|h_x\|\le w_x\), whose squared difference,
divided by \(v_B\), is at most \(C\eta^{1/3}\).

**Proof.** Both actual infinite critical states have the free-box variance
capture bound \(CN/(L-N)\), by QB and, for the reference \(R_g\),
RP26. Their normalized \(2k\)-moment boundary costs are
\(C_k\psi_k(CN/L)\), where
\(\psi_k(t)=t[1+\log(1/t)]^{k-1}\) for small positive \(t\).
SW3 and SW10 imply
\[
 \epsilon_L\le C(L/N)^2\eta.
 \tag{SW15}
\]
The order-two finite estimate and boundary capture first pay the ratio
of the two infinite normalizers, exactly as in HW8. The full moment
and squared coupling errors are then bounded respectively by
\[
 C_k\{\psi_k(CN/L)+(L/N)^2\eta+g^{-1}\},
 \qquad
 C\{N/L+(L/N)^2\eta+g^{-1}\}.
 \tag{SW16}
\]
Choose
\[
 L=\left\lceil N\eta^{-1/3}\right\rceil.
 \tag{SW17}
\]
The boundary and thermal terms are \(O(\eta^{1/3})\). The radial
term is smaller: \(h_B(N,g)\ge c>0\) and \(j_B\le2\) imply
\(g^{-1}\le C\eta^{1/3}\). This proves SW13–SW14 and the coupling.
Odd products vanish by symmetry. No infinite-volume supercritical
susceptibility is inserted in the argument. \(\square\)

Thus the sufficient windows are
\[
 \boxed{
 \min\{\chi_I(N),\chi_g(N)\}=o(g)
 \quad\text{for the original Ising comparison},}
 \tag{SW18}
\]
and
\[
 \boxed{
 \min\{\chi_{R_g}(N),\chi_g(N)\}=o(g^2)
 \quad\text{for the resolvent comparison}.}
 \tag{SW19}
\]
The previous \(N^2/g\to0\) and \(N/g\to0\) conditions follow
by replacing these actual susceptibilities with \(CN^2\).
The improvement does not assume a susceptibility exponent or a rate
of approach to criticality.

## 4. Full Schwartz fields and a quantitative coupling

Fix the usual nonnegative \(f_0\in C_c^\infty\), at least one on
\([-2,2]^3\), and put \(n=\lceil a^{-1}\rceil\),
\[
 v_{B,a}=E_B\left(\sum_xf_0(ax)s_x\right)^2,
 \quad
 \Psi_{B,a}(f)=\frac{\sum_xf(ax)s_x}{\sqrt{v_{B,a}}},
 \quad
 \Psi_{g,a}(f)=\frac{\sum_xf(ax)\phi_x}{\sqrt{v_{B,a}}}.
 \tag{SW20}
\]
Fixed changes of the radius in SW2 change its upper bound by only a
constant, by SW3. Thus \(\eta_B(n,g(a))\to0\) suffices for SW13
on every fixed compact source family.

**Theorem SW-F.** If \(g(a)\to\infty\) and
\(\eta_a=\eta_B(n,g(a))\to0\) on all real meshes, both normalized
field families are tight in \(\mathcal S'(\mathbb R^3)\), every fixed
mixed Schwartz moment difference tends to zero, and they have the same
possible subsequential full-field limits.

There is also a coupling of the two full fields such that, for
\(q\ge7/2\) and
\(\mathcal H_q=\{f:\langle x\rangle^q f\in H^2(\mathbb R^3)\}\),
\[
 \boxed{
 \|\Psi_{g,a}-\Psi_{B,a}\|_{L^2(\mathcal H_q^*)}
       \le C_q\eta_a^{1/6}.}
 \tag{SW21}
\]
This is a coupling of laws, not a claim that the two fields are already
defined on the same original probability space.

Here are the costs in the weighted construction, to specify the
extension of session 8's QF argument. Evaluation in \(\mathcal H_q\)
has norm at most \(C\langle ax\rangle^{-q}\), so use those weights,
divided by \(\sqrt{v_{B,a}}\), as the scalar envelope. First apply
SW14 to the fixed bump to get \(v_{g,a}/v_{B,a}=1+O(\eta_a^{1/3})\).
For either model, positivity, box counting and SW3 give
\[
 v_{X,a}\asymp n^3\chi_X(n),\qquad
 G_X(se_1)\le C\chi_X(n)/(sn^2),\quad s\ge n.
 \tag{SW22}
\]
The constants are uniform in the moving parameters. The first estimate
uses the positive lower part and bounded compact support of \(f_0\).

Take \(L\asymp n\eta_a^{-1/3}\) and truncate the weighted source
at \(N=L/2\). The raw reflected boundary inequality, SW22 and
\(\sum_x\langle ax\rangle^{-q}\le Cn^3\) give squared normalized
boundary cost \(Cn/L\), even though the truncated source extends to
\(L/2\). The finite thermal cost is
\(C(L/n)^2\eta_a\), by SW6–SW15; the radial cost is \(C/g\).
The omitted weighted tail has \(L^2\) norm
\(C(aL)^{3-q}\), by the positive cube-source moment envelope.
All squared costs are at most \(C\eta_a^{1/3}\) when \(q\ge7/2\).
Glue the actual free-box, FK-coloring and amplitude couplings as in
QF, then pass source truncations to their full-field limits. This proves
SW21.

The same cube-source argument gives, uniformly in \(a\),
\[
 \|\Psi_{X,a}(f)\|_p\le C\sqrt p\,P(f),\qquad
 P(f)=\sum_{z\in\mathbb Z^3}\sup_{u\in z+[0,1]^3}|f(u)|,
 \quad X=g,B.
 \tag{SW23}
\]
It yields full-field tightness in a weaker weighted Hilbert space and
all fixed moment uniform integrability. The Gaussian Hilbert-norm
envelope also upgrades SW21 to \(L^p\) convergence for every fixed
\(p<\infty\). For \(p\ge2\), the truncation argument of TM16a gives
the quantitative bound
\[
 \|\Psi_{g,a}-\Psi_{B,a}\|_{L^p(\mathcal H_q^*)}
 \le C_{p,q}\eta_a^{1/(3p)}
          [1+\log(1/\eta_a)]^{1/2-1/p}.
 \tag{SW24}
\]
For \(p\le2\), use SW21. All signed Schwartz moment statements follow
by truncation, SW23 and telescoping products. Tightness plus matching
cylinders identifies the common limits.

## 5. Tightness supplies the susceptibility needed for a sharper power window

Fix \(1/2<\Delta<1\), let
\[
 s=3-2\Delta\in(1,2),\qquad
 \Phi_{g,a}=c\,a^{3-\Delta}\sum_x\phi_x\delta_{ax},\qquad
 \Phi_{B,a}=c\,a^{3-\Delta}\sum_xs_x\delta_{ax},
 \quad c>0.
 \tag{SW25}
\]

**Theorem SW-P.** Suppose \(g(a)\to\infty\),
\[
 \boxed{g(a)^{j_B}a^{3-2\Delta}\longrightarrow\infty,}
 \tag{SW26}
\]
and the \(f_0\) marginal of either field in SW25 is tight. Then both
full-field families are tight, have a coupling whose difference tends
to zero in every fixed \(L^p(\mathcal H_q^*)\), and all their fixed
mixed Schwartz moment differences tend to zero. If either field
converges in law, both converge to the same law and all mixed Schwartz
moments converge to those of that law.

**Proof without a prior comparison assumption.** For either **individual**
model, its positive source satisfies
\(EX^4\le3(EX^2)^2\), by its own GHS inequality. Paley–Zygmund gives
\[
 P\{|X|\ge\sqrt{EX^2/2}\}\ge1/12.
 \tag{SW27}
\]
Therefore tightness of the scaled bump in one model \(X\) forces
\[
 a^{6-2\Delta}v_{X,a}\le C,
 \qquad \chi_X(n)\le Cn^{3-2\Delta}=Cn^s,
 \tag{SW28}
\]
using the elementary lower half of SW22. This step uses no hardening
comparison and no assumption about the other model.

Because SW2 uses the minimum, SW28 and SW26 imply
\[
 \eta_a\le Cn^s/g(a)^{j_B}\longrightarrow0.
 \tag{SW29}
\]
Now SW14 pays the variance ratio. Hence the deterministic common
factor \(d_a=c a^{3-\Delta}\sqrt{v_{B,a}}\) is bounded, even if the
initial tight marginal belonged to the quartic model. Multiply SW21–SW24
by \(d_a\), and use SW23 for all moment bounds. This proves the
assertions and explains the order of the bootstrap. \(\square\)

For the original Ising reference, SW26 is
\[
 \boxed{g(a)a^{3-2\Delta}\to\infty.}
 \tag{SW30}
\]
For the resolvent reference it is
\[
 \boxed{g(a)^2a^{3-2\Delta}\to\infty.}
 \tag{SW31}
\]
These are conditional transfer windows with one-side tightness as an
explicit premise. They do not prove that any proposed \(\Delta\)
has a tight, nonzero, non-Gaussian limit. Since \(3-2\Delta<2\),
SW30 is weaker than the previous sufficient requirement \(a^2g\to\infty\).
Unlike an insertion of a conjectured susceptibility exponent, its use
in a soft infrared construction is justified by that construction's
own law tightness.

More generally, with any common positive deterministic normalization
\(b_a\), tightness of one scaled bump gives
\(\chi_X(n)\le C/(b_a^2n^3)\). The sufficient replacement for SW26
is \(g(a)^{j_B}b_a^2n^3\to\infty\). This observation does not select
or validate a normalization.

## 6. A larger sufficient infrared overlap range for the original model

Keep the **exact** quartic infrared input IO1–IO4: one fixed
\(\Delta\), amplitudes \(c(g)\to c_\infty\in(0,\infty)\), a
candidate field \(\Phi_*\), and the cylinder-law approximation
\[
 d_{\rm BL}(\widehat{\mathsf P}_{a,g}^F,\mathsf P_*^F)
 \le C_F\rho(aL_{\rm IR}(g)),\qquad \rho(r)\to0.
 \tag{SW32}
\]
No such infrared input has been proved for the actual quartic family.

**Corollary SW-IR.** The sufficient onset condition in IO can be enlarged to
\[
 \boxed{L_{\rm IR}(g)=o\!\left(g^{1/(3-2\Delta)}\right).}
 \tag{SW33}
\]
Under this condition, the original critical NN Ising fields with the
fixed normalization \(c_\infty a^{3-\Delta}\) converge on all real
meshes to \(\Phi_*\), in full \(\mathcal S'\) law and every mixed
Schwartz moment. Any already proved target properties of \(\Phi_*\)
then transfer; this corollary supplies none of those infrared properties.

To select the path, put \(R=a^{-1}\), \(s=3-2\Delta\), and
\[
 e(R)=\sup_{g\ge R^s}\frac{L_{\rm IR}(g)}{g^{1/s}},\qquad
 H(R)=\min\{R,e(R)^{-s/2}\},\qquad g(a)=R^sH(R).
 \tag{SW34}
\]
Interpret an inverse of zero as infinity. SW33 implies \(e(R)\to0\)
and \(H(R)\to\infty\). Thus
\[
 g(a)a^s=H(R)\to\infty,
 \qquad aL_{\rm IR}(g(a))\le e(R)H(R)^{1/s}\le\sqrt{e(R)}\to0.
 \tag{SW35}
\]
This uses no continuity or monotonicity of the onset function and covers
every sufficiently small real mesh.

SW32 makes the soft bump tight along this path. The amplitudes \(c(g)\)
are bounded above and below, so SW-P applies with \(c=c_\infty\).
The amplitude replacement has vanishing error by SW23 and
\(c(g)/c_\infty\to1\). The paid full-field tightness and the supplied
cylinder convergence identify \(\Phi_*\); the moment envelopes pay
all mixed moments. In particular, no soft moment-convergence hypothesis
has been added to SW32.

For a hypothetical polynomial infrared error \(C_Fg^\kappa a^\omega\),
a power path \(g=a^{-r}\) is sufficient whenever
\[
 s<r<\omega/\kappa,
 \quad\text{that is,}\quad
 \boxed{\omega>(3-2\Delta)\kappa}
 \quad(\kappa>0).
 \tag{SW36}
\]
For \(\kappa=0\), any \(r>s\) works when \(\omega>0\).
The normalized coupling bound, with the now bounded pure-power factor,
is \(O(a^{(r-s)/6})\). Balancing this with the hypothetical infrared
law error gives
\[
 r=\frac{s+6\omega}{1+6\kappa},\qquad
 \text{error exponent }\frac{\omega-\kappa s}{1+6\kappa},
 \tag{SW37}
\]
plus the separate amplitude error \(|c(g(a))/c_\infty-1|\).
These are sufficient method-dependent estimates, not claimed optimal
thermal or correction-to-scaling exponents.

### 6.1 The initial interval in the exact hardening flow

The two-endpoint finite calibration construction ST53–ST57 is unchanged.
Its moving initial quartic endpoint can now be compared to the original
Ising field whenever
\[
 \chi_I(R)/g_R\longrightarrow0,
 \tag{SW38}
\]
with initial mixed-moment error at most
\(C_k(\chi_I(R)/g_R)^{1/3}[1+\log(g_R/\chi_I(R))]^{k-1}\).
This follows directly from SW13, since its minimum is no larger than
\(\chi_I(R)\). The same bound pays the initial variance ratio by SW14.
The remaining projected response integral still runs from
\(\tau_R=g_R^{-1}\) to the desired fixed softness; its convergence and
the separate scalar amplitude integral are not proved here. Tightness
of a different fixed-strength endpoint alone does not permit replacing
SW38 by an asserted power law for the moving endpoint.

## 7. Scope and dependencies

The new mechanism is the lower-envelope bound SW6, its use on either
side of the finite response estimate, and the tightness bootstrap
SW27–SW29. The original finite susceptibility response and reflected
boundary inequalities are retained inputs, not new claims here.

- [critical-boundary-comparison.md](critical-boundary-comparison.md),
  BC1–BC4 and BC38a–BC42: exact quartic/NN envelopes, actual critical
  displacement and finite normalized source comparison.
- [boundary-observable-transfer.md](boundary-observable-transfer.md),
  BO10–BO17: the amplitude/FK representation and uniform conditional
  radial lower tail used in SW7–SW8. BO4–BO5 and
  [conditional-noise-transfer.md](conditional-noise-transfer.md), CN5,
  pay physical observables and the radial coupling.
- [localized-response.md](localized-response.md), LR9–LR12: ordinary
  finite pair susceptibility and variance interpolation.
- [quartic-boundary-capture.md](quartic-boundary-capture.md), QB4–QB5,
  QB14–QB16 and QB23: both critical boundaries, sliding susceptibility,
  relative pointwise bound and the Hilbert coloring passage. The
  inherited Phase-1 reflected-current inequality remains an author-proof
  dependency with its previously recorded scope.
- [reflection-positive-pair-family.md](reflection-positive-pair-family.md),
  RP19–RP33: all additional inputs specific to the resolvent reference.
- [QF](https://github.com/TheorySwampland/ising-model-cache/blob/339bf7da1f8b61daac12acbd0fdc34834f2660bb/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quantitative-full-law-coupling.md):
  session 8's weighted whole-field construction, previously read in full;
  SW21 retains its construction and displays the new susceptibility costs.
- [fixed-profile-field-limit.md](fixed-profile-field-limit.md), FP-L and
  FP-H: the preceding Paley–Zygmund law-only upgrade. SW-P uses its
  one-model argument **before** hardening comparison, enabled by SW6.
- [infrared-overlap-criterion.md](infrared-overlap-criterion.md), IO1–IO4:
  the exact still-unproved infrared interface. SW33 strengthens only its
  sufficient overlap condition.
- **[ADC]** M. Aizenman and H. Duminil-Copin, *Marginal triviality of the
  scaling limits of critical 4D Ising and phi4 models*,
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Theorem 5.6
  and its NN-model scope in Section 5. The theorem is dimension-general
  for \(d>2\); its four-dimensional Gaussianity conclusions are not used.

The bulk quadratic hardening-response integral, the actual nonlinear
observable projection, fixed-strength universality, and the original
non-Gaussian conformal limit remain unproved. This note neither asserts
an Ising anomalous exponent nor exchanges a fixed-\(g\) infrared limit
with hardening without a common quantitative window.
