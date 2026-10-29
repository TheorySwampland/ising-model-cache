# Actual critical source experiments and the retained-law comparison

Date: 2026-10-28 (America/Los_Angeles). Fourth direction-8 exploration batch, based
on main 25ae21286e9a5065ea943f6226ae63ccbe300daf. The complete
ENTRY.md and current status were reread. These are author
derivations using the explicit repository inputs below, not an
independent review or a claim of literature priority.

## 1. Outcome

The [quantitative full-law coupling][QF] couples the **actual
homogeneous infinite-volume critical Ising and quartic states**
before a source is selected. This note turns that coupling into
two-way comparison of their entire bounded smooth-source
experiments. At the common pressure normalization, put
\(\tau=a^2g\). On each fixed weighted source ball, the resulting
log-MGF and source-experiment total-variation errors are
\(O(\tau^{-1/6})\). The symmetric relative-entropy errors are
\(\tau^{-1/3+o(1)}\).

The physical quartic source and its own sign source are compared
separately, with a smaller radial error. Combining those estimates
with the previous nonlinear conditional theorem pays the actual
retained-law bracket NF32 by \(O(\tau^{-1/6})\). The two retained
zero-source laws need not agree. The result holds in the quantitative
hardening window \(a^2g\to\infty\), with both models at their own
critical parameters.

The Bayes kernels used here depend on the two actual laws and on
their coupling. They provide no local RG formula or strict
contraction. Full real-mesh uniqueness and O1 remain open.

## 2. Actual laws, one source space, and the quantitative input

Let \(\mu_I\) be the prescribed critical nearest-neighbor Ising
free state, and let \(\mu_g\) be the homogeneous quartic free state
at its own critical coupling \(\beta_c(g)\), with onsite potential
\(g(\phi^2-1)^2\). Their configuration spaces are the standard
Borel spaces \(\{-1,1\}^{\mathbb Z^3}\) and
\(\mathbb R^{\mathbb Z^3}\). Use the same coefficient
\[
 b_a=P_I^{-1}(a^3)\le Ca^{9/4},\qquad
 \Phi_I=b_a\sum_x\sigma_x\delta_{ax},\qquad
 \Phi_g^\phi=b_a\sum_x\phi_x\delta_{ax}.
 \tag{TE1}
\]
No g-dependent field renormalization is inserted. Fix
\[
 \mathcal H=\{f:\langle z\rangle^4f\in H^2(\mathbb R^3)\},
 \quad \|f\|_{\mathcal H}=\|\langle z\rangle^4f\|_{H^2},
 \quad \mathcal E=\mathcal H^*.
 \tag{TE2}
\]
Equivalently, \(\|T\|_{\mathcal E}
=\|\langle z\rangle^{-4}T\|_{H^{-2}}\), and
\(\|\delta_z\|_{\mathcal E}=C_H\langle z\rangle^{-4}\).
Evaluation is taken on the continuous representative of f.
In particular all these lattice sources are summable, and every
bounded Schwartz family is contained in a bounded \(\mathcal H\)
ball.

The companion [QF], QF4--QF5 and its pressure specialization QF33,
supplies one full-configuration coupling
\(\rho_{a,g}(d\sigma,d\phi)\), independent of f, such that for
\(\tau\) sufficiently large
\[
 E_\rho\|\Phi_I-\Phi_g^\phi\|_{\mathcal E}^2
 \le C\tau^{-1/3},\qquad
 E_{\mu_I}e^{c\|\Phi_I\|_{\mathcal E}^2}
 +E_{\mu_g}e^{c\|\Phi_g^\phi\|_{\mathcal E}^2}\le C.
 \tag{TE3}
\]
Its constants are uniform over sufficiently small real meshes.
The same coupling includes the actual own-sign field
\(\Phi_g^s=b_a\sum_x\operatorname{sign}(\phi_x)\delta_{ax}\).

The model-specific work in TE3 is credited to [QF] and its
session-7 inputs: the homogeneous hardening window HW25--HW26,
the actual critical free-box capture QB13/QB16/QB23, and the
Hilbert Gaussian moments TM15. In particular the normalization of
the boundary estimate is performed before division by a truncated
source variance. The resulting physical cutoff is of order
\(\tau^{1/3}\), giving the squared error \(\tau^{-1/3}\).
This note does not rederive that field coupling or substitute a
finite free box for an infinite-volume marginal.

## 3. From a field coupling to entire source experiments

The following elementary implication is used with TE3. Let
\(\rho\) couple two centered random fields U and V in
\(\mathcal E\), and suppose
\[
 E_\rho\|U-V\|_{\mathcal E}^2\le\delta\le1,\qquad
 E e^{c\|U\|_{\mathcal E}^2}+E e^{c\|V\|_{\mathcal E}^2}\le C.
 \tag{TE4}
\]
Only the marginals need be centered; a jointly spin-flip symmetric
coupling is unnecessary. For \(\|f\|_{\mathcal H}\le r\), put
\[
 X=U(f),\quad Y=V(f),\quad D=Y-X,\qquad
 P_f=e^X\rho/Z_X,\quad Q_f=e^Y\rho/Z_Y.
 \tag{TE5}
\]
Here \(P_f,Q_f\) are probability laws on the **same coupled
configuration space**. Centering gives \(Z_X,Z_Y\ge1\).
The source partition functions are finite by TE4.

### 3.1 Log-MGF and TV without a logarithmic loss

For real X,Y,
\[
 |e^X-e^Y|\le |X-Y|(e^X+e^Y).
\]
Cauchy--Schwarz and the marginal Gaussian envelopes give
\(A_f:=E_\rho|e^X-e^Y|\le C_r\sqrt\delta\).
Also \(|Z_X-Z_Y|\le A_f\). Dividing the densities by their
normalizers and using \(Z_X,Z_Y\ge1\) proves
\[
 \boxed{
 |\log Z_X-\log Z_Y|\le C_r\sqrt\delta,
 \qquad \|P_f-Q_f\|_{\rm TV}\le C_r\sqrt\delta.
 }
 \tag{TE6}
\]
For example, the integral of the absolute density difference is
at most \(2A_f/Z_X\); TV is one half of that integral.
The bound is uniform on the whole source ball. No entropy estimate
is needed to obtain this TV rate.

### 3.2 A nearly linear symmetric-KL modulus

Let \(S_t=(1-t)X+tY\) and
\(\psi(t)=\log E_\rho e^{S_t}\). The Gaussian envelopes justify
differentiation under the expectation. With
\(D_{\rm sym}(P,Q)=D(P\|Q)+D(Q\|P)\),
\[
 D_{\rm sym}(P_f,Q_f)
 =\psi'(1)-\psi'(0)
 =\int_0^1\operatorname{Var}_{\rho^{S_t}}(D)\,dt.
 \tag{TE7}
\]
Since \(E S_t=0\), the denominator of the tilted expectation is
at least one. Put \(S=|X|+|Y|\). Then \(|D|\le S\),
\(E D^2\le r^2\delta\), and for constants \(L_r,A_r\)
\(E e^{S^2/L_r^2}\le A_r\). For every \(R\ge0\),
\[
 \begin{aligned}
 \operatorname{Var}_{\rho^{S_t}}(D)
 &\le E[D^2e^S]\\
 &\le r^2\delta e^R+E[S^2e^S;S>R]\\
 &\le r^2\delta e^R+C_r e^{-R^2/(2L_r^2)}.
 \end{aligned}
 \tag{TE8}
\]
The last inequality uses
\(s^2e^s\le C_r e^{s^2/(2L_r^2)}\) and the displayed quadratic
exponential moment. Choose R of order
\(\sqrt{\log(e/\delta)}\), with a constant making the last term
at most \(C_r\delta\). Uniformly over f,
\[
 \boxed{
 D_{\rm sym}(P_f,Q_f)
 \le C_r\delta
        \exp\{C_r\sqrt{\log(e/\delta)}\}.
 }
 \tag{TE9}
\]
At \(\delta=0\) the two tilted laws agree. For every fixed
\(0<\theta<1\), TE9 is at most
\(C_{r,\theta}\delta^{1-\theta}\). The precise modulus records
what is obtained from a small second moment and a fixed Gaussian
tail envelope. A small Gaussian scale for D itself gives the
stronger \(O(\delta)\) bound, as in Section 4 below.

### 3.3 Two source-independent Bayes kernels

Write the two zero-source configuration marginals as \(\mu,\nu\).
Disintegrate the fixed coupling:
\[
 K(x,dy)=\rho(dy\mid x),\qquad
 L(y,dx)=\rho(dx\mid y).
 \tag{TE10}
\]
These kernels exist on the stated standard Borel configuration
spaces and are chosen before f. The two joint tilts in TE5 are
\(P_f=\mu^fK\) and \(Q_f=\nu^fL\), with the joint coordinates
understood. Their projected marginals are respectively
\((\mu^f,\mu^fK)\) and \((\nu^fL,\nu^f)\). Data processing gives
\[
 \begin{aligned}
 \|\mu^fK-\nu^f\|_{\rm TV}
 +\|\nu^fL-\mu^f\|_{\rm TV}
 &\le C_r\sqrt\delta,\\
 D_{\rm sym}(\mu^fK,\nu^f)
 +D_{\rm sym}(\nu^fL,\mu^f)
 &\le C_r\delta e^{C_r\sqrt{\log(e/\delta)}}.
 \end{aligned}
 \tag{TE11}
\]
The constants absorb the two projections. Both orientations of
each relative entropy are obtained from the same two joint laws;
no triangle inequality for KL is invoked.

Thus one pair of kernels compares the entire declared family of
source tilts. There is no assumption of small global microscopic
relative entropy between the original zero-source models. Those
models even live on different spin spaces. The joint tilts in TE5
have a common reference probability, which is what makes TE7 and
data processing applicable. A Bayes kernel is not asserted to have
a finite local description or to be independent of the zero-source
laws.

### 3.4 The actual critical Ising--quartic rate

Apply TE6--TE11 to TE3, using \(\delta=C\tau^{-1/3}\). Write
\(\mu_I^f\) and \(\mu_g^{\phi,f}\) for the actual physical
source tilts defined by TE1. There are kernels
\(K_{a,g},L_{a,g}\), independent of f, such that
\[
 \boxed{
 \begin{aligned}
 \sup_{\|f\|_{\mathcal H}\le r}
 |\log\mu_g e^{\Phi_g^\phi(f)}
       -\log\mu_Ie^{\Phi_I(f)}|
 &\le C_r\tau^{-1/6},\\
 \sup_{\|f\|_{\mathcal H}\le r}
 \bigl[\|\mu_I^fK_{a,g}-\mu_g^{\phi,f}\|_{\rm TV}
       +\|\mu_g^{\phi,f}L_{a,g}-\mu_I^f\|_{\rm TV}\bigr]
 &\le C_r\tau^{-1/6},\\
 \sup_{\|f\|_{\mathcal H}\le r}
 \bigl[D_{\rm sym}(\mu_I^fK_{a,g},\mu_g^{\phi,f})
       +D_{\rm sym}(\mu_g^{\phi,f}L_{a,g},\mu_I^f)\bigr]
 &\le C_r\tau^{-1/3}e^{C_r\sqrt{\log\tau}}.
 \end{aligned}
 }
 \tag{TE12}
\]
All kernels here act on the actual full configurations. The same
kernel pair works for the uncountable source ball, not just a
finite set of tests. The source Gaussian bounds, rather than an
unproved comparison of Fisher and observable norms, justify the
exponential tilts.

There is also a comparison of the actual field observables under
their true source tilts, without applying either decoder. For every
1-Lipschitz \(F:\mathcal E\to\mathbb R\) with \(F(0)=0\), expand
\[
 \begin{split}
 E_{\mu^f}F(U)-E_{\nu^f}F(V)
 &=Z_X^{-1}E[e^X(F(U)-F(V))]\\
 &\quad+E\left[F(V)
       \left(\frac{e^X}{Z_X}-\frac{e^Y}{Z_Y}\right)\right].
 \end{split}
\]
The first term is bounded by \(C_r\sqrt\delta\). In the second,
use \(|F(V)|\le\|V\|_{\mathcal E}\), the same exponential
difference bound, and Cauchy--Schwarz. The remaining polynomial
times exponential moments are uniformly bounded by TE4. The
normalizer term is handled by TE6. Taking the supremum gives
\[
 W_1\!\left(\operatorname{Law}_{\mu_I^f}(\Phi_I),
            \operatorname{Law}_{\mu_g^{\phi,f}}(\Phi_g^\phi)\right)
 \le C_r\tau^{-1/6},\qquad \|f\|_{\mathcal H}\le r,
 \tag{TE12a}
\]
where \(W_1\) uses the \(\mathcal E\) norm. Thus the same rate
also compares the natural field laws throughout the source ball.

## 4. Physical-versus-sign sources have a smaller, paid error

The source in NF32 is a sign source, so TE12 alone does not yet
bound that formula. Couple the actual quartic field to its own
signs by the deterministic map \(s_x=\operatorname{sign}(\phi_x)\).
Put \(r_x=|\phi_x|\) and
\[
 Z=\|\Phi_g^\phi-\Phi_g^s\|_{\mathcal E},\qquad
 u_x=C_Hb_a\langle ax\rangle^{-4},\quad
 W_a=\sum_xu_x\le Cb_a a^{-3},\quad
 \eta_{a,g}=b_a a^{-3}g^{-1/2}.
 \tag{TE13}
\]
The existing uniform radial bound in session 7,
[critical-window.md][CW], Lemma 4.1 and the paragraph after (4.7),
is
\(E e^{g(r_x-1)^2/16}\le1+C_{\rm tail}\).
Since \(Z\le\sum_xu_x|r_x-1|\), convexity of the square and then
of the exponential give
\[
 E e^{gZ^2/(16W_a^2)}\le1+C_{\rm tail}.
 \tag{TE14}
\]
For finite sums this is Jensen with weights \(u_x/W_a\); truncation
and Fatou give the countable statement. No independence of the
radii is required. In particular \(\|Z\|_{\psi_2}\le C\eta_{a,g}\).

The uniform Gaussian norm envelope for the physical field and TE14
give the same envelope for its sign field by Cauchy--Schwarz.
On the pressure window,
\[
 \eta_{a,g}\le Ca^{1/4}\tau^{-1/2}.
 \tag{TE15}
\]
For a source in the fixed ball, the physical/sign difference D
therefore satisfies \((E D^4)^{1/2}\le C_r\eta_{a,g}^2\).
In TE7 use directly
\[
 E[D^2e^{|X|+|Y|}]
 \le(E D^4)^{1/2}
       (E e^{2|X|+2|Y|})^{1/2}
 \le C_r\eta_{a,g}^2.
 \tag{TE16}
\]
Consequently the physical and own-sign log MGFs differ by
\(O_r(\eta_{a,g})\), their two-way source-experiment TV error is
\(O_r(\eta_{a,g})\), and their transported symmetric KL is
\(O_r(\eta_{a,g}^2)\). The forward kernel is the actual sign map;
the reverse kernel is the true zero-source conditional law of the
amplitudes given those signs. Neither kernel is chosen from the
source.

Applying the general lemma to the Ising/sign marginal of the same
triple coupling also gives TE12's rates for the actual soft sign
experiment. This direct application avoids treating relative
entropy as a metric when combining comparisons.

The stronger radial second-moment input [QF], QF6, additionally
gives \(E Z^2\le C/g\) at pressure normalization. TE6 and TE9
then sharpen the physical/sign log-MGF and TV rates to
\(O_r(g^{-1/2})\), with symmetric KL at most
\(C_rg^{-1}e^{C_r\sqrt{\log g}}\). This uses QF6's complete-action
and conditional covariance dependencies. The independent elementary
CW route above remains available and gives the alternative entropy
bound \(C_r\eta_{a,g}^2\). Either set of bounds pays the radial
term in the next section.

## 5. The actual NF32 retained-law bracket is now bounded

Retain one original checkerboard parity. Let \(\nu_I\) be its
actual Ising marginal, \(\nu_g\) its actual soft-sign marginal,
and \(K_g\) the complete soft-sign hidden kernel from the
nonlinear conditional theorem. For \(h_x=b_af(ax)\), its exact
source is
\[
 \Gamma_{g,h}(\eta)
 =h_R\cdot\eta+\log K_{g,\eta}e^{h_I\cdot s_I}.
 \tag{TE17}
\]
The conditional-sector comparison NF31 says that
\(\widehat\mu_g=\nu_IK_g\) has source log MGF within \(C_r/g\)
of \(\mu_I\). Its source space is exactly TE2. The complete
interaction and critical-shift hypotheses used there remain
explicit adopted repository inputs.

Set \(\Lambda_I(f)=\log\mu_Ie^{\Phi_I(f)}\),
\(\Lambda_g^\phi(f)=\log\mu_ge^{\Phi_g^\phi(f)}\), and
\(\Lambda_g^s(f)=\log\mu_ge^{\Phi_g^s(f)}\), with
\(\widehat\Lambda_g\) defined from \(\widehat\mu_g\).
The exact bracket in NF32 is
\[
 \begin{aligned}
 B_{a,g}(f)
 &:={\log\nu_g e^{\Gamma_{g,h}}}
       -{\log\nu_Ie^{\Gamma_{g,h}}}\\
 &=\Lambda_g^s(f)-\widehat\Lambda_g(f)\\
 &=[\Lambda_g^s-\Lambda_g^\phi]
   +[\Lambda_g^\phi-\Lambda_I]
   -[\widehat\Lambda_g-\Lambda_I].
 \end{aligned}
 \tag{TE18}
\]
Each displayed term is now paid, respectively by the radial
comparison, the actual-law source coupling, and NF31. Therefore
\[
 \boxed{
 \sup_{\|f\|_{\mathcal H}\le r}|B_{a,g}(f)|
 \le C_r\{\eta_{a,g}+\tau^{-1/6}+g^{-1}\}
 \le C_r\tau^{-1/6}.
 }
 \tag{TE19}
\]
The last inequality uses \(a\le1\), TE15, and
\(g^{-1}=a^2/\tau\). This is a comparison of the **two actual
retained laws under their common exact source family**. It is not
obtained by replacing \(\nu_g\) by \(\nu_I\), assuming a small
full-law likelihood ratio, or dropping the physical/sign mismatch.

TE19 closes the previously isolated NF32 bracket on the declared
hardening band and source ball. The common nonlinear source family
\(\Gamma_{g,h}\) is part of the statement. The estimate supplies
no global zero-source TV or KL bound for \(\nu_g,\nu_I\), and no
derivative estimate for arbitrary retained-action perturbations.

## 6. Quantifiers and the remaining scale problem

The conclusions are uniform over bounded weighted source balls
and all sufficiently small real a with \(\tau\) sufficiently
large. A prescribed hardening path needs only
\(a^2g(a)\to\infty\). The coupling and both Bayes kernels may
depend on a and g; no consistency across different meshes is used.

Two different critical hardening paths \(g_1(a),g_2(a)\) in this
window are consequently comparable at the same mesh. Composing
the source-independent channel from the first soft experiment to
Ising with the channel from Ising to the second gives TV error
\[
 C_r\{(a^2g_1)^{-1/6}+(a^2g_2)^{-1/6}\}.
 \tag{TE20}
\]
This uses the TV triangle inequality and Markov-kernel contraction.
No corresponding KL triangle inequality is used. It compares
different hardening paths at one physical mesh; it does not compare
the Ising law at two different meshes.

In particular, a fixed finite g lies outside this band as
\(a\downarrow0\). An infrared theorem at fixed g still needs
uniformity along an admissible moving critical path before it can
be combined with TE12. The pressure normalization in TE1 has not
been identified with a fixed target power and amplitude.

The new estimate pays the actual retained-law source difference
that the previous same-retained-law theorem left open. It does not
construct a closed local action class, thermal projection,
nonlinear RG iteration, or strict transverse factor \(\rho<1\).
The exact Bayes kernels encode the full prior critical laws.
No nonzero unique limiting field, fourth-defect lower bound, or
conformal identity is asserted.

## Sources and dependency ledger

- [Quantitative full-law coupling][QF], QF4--QF6 and QF33: the source-independent
  full-state coupling, its sharpened \(\tau^{-1/3}\) squared
  error on TE2, and the uniform Hilbert Gaussian envelopes. These
  are the model-specific inputs to TE12, not consequences of the
  abstract source comparison.
- Session 7 [homogeneous-hardening-window.md][HW], especially
  HW25--HW26; [quartic-boundary-capture.md][QB], QB13/QB16/QB23;
  and [thermal-modulus.md][TM], TM15--TM16a: the exact critical
  free-box interfaces, Hilbert field estimates, and Gaussian
  truncation method behind the adopted coupling. The existing
  quantitative homogeneous window is credited in full.
- Session 7 [critical-window.md][CW], Lemma 4.1 and after (4.7):
  the radial quadratic exponential tail used directly in TE14.
- [Nonlinear fiber comparison][NF], NF30--NF32, and its complete
  conditional-action dependencies: the \(O(g^{-1})\) sector and
  exact identification of the bracket paid in TE18--TE19.
- Exponential tilting, Bayes disintegration, and data processing
  are standard mechanisms, also used in this unit's earlier
  source-experiment notes. TE6--TE11 give their full quantitative
  derivation here. The new application is to the two actual
  homogeneous critical laws with the explicit quantitative band.

[QF]: quantitative-full-law-coupling.md
[HW]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/homogeneous-hardening-window.md
[QB]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/quartic-boundary-capture.md
[TM]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/thermal-modulus.md
[CW]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-window.md
[NF]: nonlinear-fiber-comparison.md
