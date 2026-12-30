# A growing temporal quotient for complete thermal response

Date: 2026-10-29, America/Los_Angeles. Sixteenth exploration batch.
Research snapshot: main
`63f1f2ecbcafe84f1d4dcbc75f06dc486e6cc676`.
The complete unit entry and repository guide were read.
Status: author derivations with the adopted premises below; not
independent certification or a literature-priority claim.

## 1. Result and the response being compared

Session 7's [MRL] already proves that a controlled local even
spin-heatbath generator image has vanishing **own-variance-normalized
shape response**. Its energy corrector leaves an explicit four- and
six-neighbor star combination, the thermal term, and every free-boundary
term. Those results are inputs here.

This note constructs growing correctors for a whole complete even
interaction. If \(P_t=e^{-tH}\) is the actual spin-heatbath semigroup,
then
\[
 K_t=\int_0^tP_sQ\,ds,\qquad Q-P_tQ=HK_t .
 \tag{TQ1}
\]
The new point is a volume-independent **interaction norm** bound
\(C M t e^{a t}\) for this particular extensive corrector. It makes
TQ1 useful in the existing response quotient even when \(t\to\infty\).
No inverse of the critical generator is used.

For \(T_R=\log\log\log(e^{e^e}+R)\), every schedule
\[
 t_R\longrightarrow\infty,\qquad t_R=o(T_R^{1/3})
 \tag{TQ2}
\]
removes \(Q-P_{t_R}Q\) from the complete normalized source response.
The choice \(t_R=T_R^{1/6}\) works for every fixed source compact and
every fixed derivative order. The actual hardening response therefore
reduces to an explicit slowly evolving score. Its remaining response
is not estimated by a mixing assertion.

The result concerns frozen score directions in the actual prior.
Replacing a score inside this response formula does not construct a
new critical path, a new action, or a new Gibbs state.

### 1.1 The actual family and adopted response bound

Use either the original critical nearest-neighbor Ising law or the
complete critical sign family of [MRL, MRL1--MRL3]:
\[
 \nu_\tau=\mathcal L_{\mu_{1/\tau,b(\tau)}}(\operatorname{sign}\phi),
 \qquad 0\le\tau\le T,\qquad \nu_0=\mu_{\beta_I}^{\mathrm f}.
 \tag{TQ3}
\]
Here \(T>0\) is sufficiently small, \(b\) is the actual Lipschitz
critical curve, and \(\nu_{\tau,G}\) is the actual finite free-graph
law. Its complete positive log-weight interaction \(\Phi_{\tau,G}\)
is even and has a common exponential interaction norm. Its bulk
limits and conditional kernels are the ones in MRL, not a truncated
pair action. Other than when stating the hardening application,
\(\tau\) may be held fixed at zero.

For a translation-covariant even interaction \(\Psi\), including
compatible finite versions, write
\[
 \|\Psi\|_\gamma
  =\sup_{G,x}\sum_{S\ni x}|S|^2e^{\gamma\operatorname{diam}_\infty S}
                           \|\Psi_{G,S}\|_\infty,\qquad
 Q_G=\sum_S\Psi_{G,S}.
 \tag{TQ4}
\]
Additive constants are irrelevant. Bounds may be uniform in \(\tau\);
coefficients may be Borel in that parameter. Choose a fixed positive
\(\gamma\) below the available complete-action exponent. Assume
\(\|\Phi\|_\gamma\le J\) and \(\|\Psi\|_\gamma\le M\).
The stronger connected-cardinality norms in the differentiated
hardening expansion [HF, HF13--HF15] imply TQ4 after reducing the
exponent.

Set \(q_x=E_x\sigma_x\), \(D_xF=[F(\sigma^{x,+})-
F(\sigma^{x,-})]/2\), and
\[
 H_G=\sum_{x\in G}(I-E_x),\qquad P_{t,G}=e^{-tH_G}.
 \tag{TQ5}
\]
These are the exact conditional expectations and the rate-one
heatbath of the same \(\nu_{\tau,G}\). No Dobrushin contraction
condition is imposed.

For fixed Schwartz functions \(f_j\), a nonnegative reference
bump \(f_0\), and real \(R\ge1\), put
\[
 S_j=\sum_{x\in G}f_j(x/R)\sigma_x,\quad
 W_G=E S_0^2,\quad Z_G=\sum_{j=1}^mz_j S_j/\sqrt{W_G}.
 \tag{TQ6}
\]
For any even finite score \(F\), define
\[
 \mathscr C_G(F;z)
 =\operatorname{Cov}(e^{Z_G},F)
   -\frac{\operatorname{Cov}(S_0^2,F)}{2W_G}
                                      E[Z_Ge^{Z_G}].
 \tag{TQ7}
\]
This is the exact derivative at \(u=0\) of the normalized generating
function under \(e^{uF}\nu_{\tau,G}/E e^{uF}\), when its reference
variance is changed under that same finite perturbation. The
normalization term is part of the response.

The adopted MRL-H theorem says that for a compatible even corrector
interaction \(\Theta\) of norm \(B\), at any fixed positive exponential
weight,
\[
 \left|\lim_{G\uparrow\mathbb Z^3}
                 \mathscr C_G(H_GK_G;z)\right|
 \le C_{z,f} B\,\epsilon_c(R),\qquad
 \epsilon_c(R)=e^{-cT_R^{1/3}}+R^{-1}.
 \tag{TQ8}
\]
It is uniform over the actual critical interval and the corrector
ball. It holds on compact complex source sets, and for their fixed
derivatives. The thermodynamic limit is defined by MRL's source-local
identity. It does not require that \(K_G\), or an arbitrary extensive
score \(Q_G\), converge as random variables.

TQ8 is adopted with its original hypotheses and exploratory status.
Its source-gradient transfer, odd projection, variance subtraction,
and contact estimate are not reproved here.

## 2. A propagation estimate without a contraction assumption

Let \(\delta_xF=\|D_xF\|_\infty\). From the complete half-log odds
\(h_x=\sum_{S\ni x}D_x\Phi_S\) and \(q_x=\tanh h_x\), one may use
the symmetric nonnegative matrix
\[
 A_{xy}=\sum_{S\ni x,y}\|\Phi_{G,S}\|_\infty\quad(x\ne y),
 \qquad A_{xx}=0.
 \tag{TQ9}
\]
Indeed \(\delta_yq_x\le A_{xy}\), since \(\tanh\) is
one-Lipschitz and \(\delta_yD_x\Phi_S\le\|\Phi_S\|_\infty\).
In particular
\[
 a_\gamma:=\sup_{G,x}\sum_y e^{\gamma|x-y|_\infty}A_{xy}
          \le J .
 \tag{TQ10}
\]
Increasing \(a_\gamma\) to a positive fixed constant is harmless.
The inequality \(a_\gamma<1\) is neither assumed nor needed.

For clarity, couple two finite heatbath chains by the same clocks
and the same uniform resampling variables. At an update of site
\(x\), the probability of a disagreement is bounded by
\(\sum_yA_{xy}{\bf1}_{\{\sigma_y\ne\sigma'_y\}}\). This follows by
changing differing spins one at a time in the two Bernoulli
conditional probabilities. Starting with a disagreement only at
\(y\), the expected disagreement vector is bounded by
\(e^{t(A-I)}e_y\), by the finite linear integral inequality for
the clocks. Telescoping an arbitrary tested function along the
disagreements proves
\[
 \delta_y(P_{t,G}F)
 \le\sum_z\delta_zF\,(e^{t(A-I)})_{zy}
 \le\sum_z\delta_zF\,(e^{tA})_{zy}.
 \tag{TQ11}
\]
This argument uses neither attractiveness nor a spectral gap.
The last inequality deliberately keeps an upper bound that may
grow with time.

Triangle inequality for the spatial weight and the exponential
series give
\[
 \sup_z\sum_y e^{\gamma|z-y|_\infty}(e^{tA})_{zy}
                  \le e^{a_\gamma t}.
 \tag{TQ12}
\]
The proof is termwise: the weighted row norm is submultiplicative,
so its \(n\)-th matrix-power contribution is at most
\(a_\gamma^nt^n/n!\).

Assign the extensive score to bounded local densities by
\[
 F_{G,x}=\sum_{S\ni x}\frac{\Psi_{G,S}}{|S|},
                 \qquad Q_G=\sum_{x\in G}F_{G,x}.
 \tag{TQ13}
\]
Then
\[
 \|F_{G,x}\|_\infty\le M,\qquad
 \sum_y e^{\gamma|y-x|_\infty}\delta_yF_{G,x}\le M.
 \tag{TQ14}
\]
Combining TQ11--TQ14, including the case of a nonlocal initial
density with the displayed exponential tail, yields
\[
 \boxed{\quad
 \sum_y e^{\gamma|y-x|_\infty}
             \delta_y(P_{t,G}F_{G,x})\le M e^{a_\gamma t}.
 \quad}
 \tag{TQ15}
\]
Parity is preserved: every \(P_{t,G}F_{G,x}\) is even. Every
quantity still uses the full finite free graph.

## 3. Constructing a complete interaction for the time corrector

Define the even density
\[
 k_{t,G,x}=\int_0^tP_{s,G}F_{G,x}\,ds.
 \tag{TQ16}
\]
Its supremum norm is at most \(Mt\); its weighted oscillation
sum in TQ15 is at most \(Mt e^{a_\gamma t}\).

Here is a support-assigned construction, needed to apply TQ8.
Let \(k^{[n]}_{t,G,x}\) be the cylinder obtained by freezing spins
outside \(B_n(x)\cap G\) to plus and averaging that cylinder
with its global sign reversal. Since \(k_{t,G,x}\) is even,
telescoping the exterior differences gives
\[
 \|k_{t,G,x}-k^{[n]}_{t,G,x}\|_\infty
       \le 2Mt e^{a_\gamma t-\gamma n}.
 \tag{TQ17}
\]
Take \(k^{[-1]}=0\) and assign
\(k^{[n]}-k^{[n-1]}\) to the support \(B_n(x)\cap G\).
If identical supports occur, sum their assigned functions.
For a finite graph the expansion eventually stabilizes exactly.
The \(n=0\) term is constant because it is an even function of
one spin; keeping or removing it does not affect \(H_GK_{t,G}\).

Choose \(0<\kappa<\gamma/2\). A ball has at most
\(C(n+1)^3\) vertices and diameter at most \(2n\). For a fixed
site \(y\), at most \(C(n+1)^3\) centers have \(y\in B_n(x)\).
Thus the interaction \(\Theta_{t,G}\) just constructed satisfies
\[
 \begin{split}
 \|\Theta_t\|_\kappa
 &\le C_\gamma Mt e^{a_\gamma t}
     \sum_{n\ge0}(n+1)^9e^{-(\gamma-2\kappa)n}\\
 &\le C_{\gamma,\kappa}Mt e^{a_\gamma t}.
 \end{split}
 \tag{TQ18}
\]
The powers in this estimate account for both the squared support
factor in TQ4 and the number of possible centers. No ambient
volume occurs. The same construction without the time integral
gives \(P_{t,G}Q_G\) an interaction norm at most
\(C_{\gamma,\kappa}M e^{a_\gamma t}\).

These finite interactions have the required bulk compatibility.
For fixed time and fixed window, the coupled-clock estimate TQ11
and its spatial weight make changes of remote conditional kernels
arbitrarily small. The initial densities have the same tail by
TQ14. Local consistency of the original free specifications
therefore gives a common limit for every fixed cylinder in TQ17.
The summable bound in TQ18 then gives the interaction tail.
This is a finite-time local-limit argument, not long-time mixing.
It also provides a construction by increasing finite graphs if
one wishes to define the infinite heatbath semigroup.

Since \(Q_G\) is finite, differentiation of its finite matrix
semigroup is exact:
\[
 H_G\int_0^tP_{s,G}Q_G\,ds=Q_G-P_{t,G}Q_G.
 \tag{TQ19}
\]
TQ16--TQ18 identify this integral, modulo irrelevant constants,
with an actual admissible interaction. This is the extra control
that a formal finite Poisson equation would not supply.

## 4. The paid temporal response theorem

Linearity of TQ7 and TQ19 give the finite identity
\[
 \mathscr C_G(Q_G;z)-\mathscr C_G(P_{t,G}Q_G;z)
                         =\mathscr C_G(H_GK_{t,G};z).
 \tag{TQ20}
\]
Apply TQ8 with TQ18.

**Theorem TQ-T.** For every fixed \(R,t\), the difference on the
left of TQ20 has a thermodynamic limit, and
\[
 \boxed{
 \left|\lim_{G\uparrow\mathbb Z^3}
  [\mathscr C_G(Q_G;z)-\mathscr C_G(P_{t,G}Q_G;z)]\right|
   \le C_{z,f,\gamma,\kappa}M t e^{a_\gamma t}
                      [e^{-cT_R^{1/3}}+R^{-1}].}
 \tag{TQ21}
\]
The assertion is uniform in the actual critical parameter and
the interaction ball. It includes compact complex source sets
and every fixed source derivative, with the corresponding
constants and possibly a smaller \(c>0\).

One does **not** need either response on the left to have a
separate pointwise thermodynamic limit. If one does, the identity
gives the limit of the other. The ordered integrated application
below is valid without that additional premise.

For \(t_R\) as in TQ2, the right side tends to zero through all
real \(R\). In particular, for \(t_R=T_R^{1/6}\), it is at most
\(CM e^{-c'T_R^{1/3}}\) for large \(R\), after reducing \(c'\).
For a prescribed fixed source compact and derivative order,
\(t_R=\eta T_R^{1/3}\) also works whenever
\(a_\gamma\eta<c\); choosing \(o(T_R^{1/3})\) avoids making a
common fixed \(\eta\) assertion over all derivative orders.

The full normalizers are retained. For real \(z\), the response
of the normalized log generating function is exactly
\[
 \mathscr D_G(F;z)
 =\frac{\mathscr C_G(F;z)}{E e^{Z_G}}
 =E_{\nu_{\tau,G}^{Z_G}}F-EF
   -\frac{\operatorname{Cov}(S_0^2,F)}{2W_G}
                               E_{\nu_{\tau,G}^{Z_G}}Z_G.
 \tag{TQ22}
\]
By spin-flip symmetry and Jensen, \(E e^{Z_G}\ge1\).
The same bound TQ21 therefore holds for the difference of the
two log responses. For complex sources the claim remains about
entire generating functions; no logarithm across zeros is used.
This response result is not a total-variation comparison of
the finite priors obtained by exponentiating \(Q_G\) and
\(P_{t,G}Q_G\) at a fixed strength.

### 4.1 What the temporal filter means

In a finite graph let
\[
 B_{G,R,z}=e^{Z_G}-E e^{Z_G}
      -\frac{E[Z_Ge^{Z_G}]}{2W_G}(S_0^2-W_G).
 \tag{TQ23}
\]
It is centered, and
\[
 \mathscr C_G(P_{t,G}Q_G;z)
   =\langle Q_G-EQ_G,P_{t,G}B_{G,R,z}\rangle
   =\int_{[0,\infty)}e^{-t\lambda}
                       d\nu_{Q_G-EQ_G,B_{G,R,z}}(\lambda).
 \tag{TQ24}
\]
The first equality is self-adjointness; the second is the finite
spectral decomposition of \(H_G\). The cross spectral measure
can be signed or complex. Thus the remaining response is a
heatbath Laplace filter of the complete score, not its
uncontrolled pointwise expectation in a stationary trajectory.

At fixed finite \(G\), strictly positive one-site conditionals
make the chain irreducible, and its only zero eigenfunctions
are constants. Consequently TQ24 tends to zero as \(t\to\infty\)
in that fixed graph. This fact cannot be used uniformly in
the thermodynamic/source-scale limits. For example a spectral
cutoff estimate of the form
\(e^{-t\lambda_0}\|Q_G-EQ_G\|_2\|B_{G,R,z}\|_2\)
still contains an uncontrolled extensive score norm.
TQ21 avoids that norm for the removed part; it supplies no
uniform absolute bound on the remaining cross spectral mass
near zero. In particular it is not a sharp spectral-band
projection theorem.

The resolvent expression
\((\eta+H_G)^{-1}Q_G=\int_0^\infty e^{-\eta t}P_{t,G}Q_G\,dt\)
does not improve this argument: TQ18 only makes its interaction
norm integrable when \(\eta>a_\gamma\). Sending \(\eta\downarrow0\)
would require new control. The finite, slowly growing time in
TQ2 is what has actually been paid.

## 5. Application to the complete actual hardening score

At almost every \(\tau\), write the complete finite sign score as
\[
 \mathcal A_{\tau,G}
 =\partial_\tau H^{\rm sign}_{\tau,b(\tau),G}
           +b'(\tau)\partial_\beta
                          H^{\rm sign}_{\tau,b(\tau),G}.
 \tag{TQ25}
\]
The differentiated complete-action bounds [HF, HF13--HF15]
and the Lipschitz bound for the actual critical path give a
common norm \(M\) as in TQ4. The interaction includes every
softness order. Its frozen heatbath is \(H_{\tau,G}\).

For \(t_R\) independent of \(G\), define the ordered residual
integral
\[
 \mathcal J_R(t_R;z)=
 \lim_{G\uparrow\mathbb Z^3}\int_0^T
   \mathscr C_{\tau,G}
       (P^{(\tau)}_{t_R,G}\mathcal A_{\tau,G};z)\,d\tau .
 \tag{TQ26}
\]
It exists: subtract the integrable corrector response TQ20
from the original ordered response integral, whose existence
is [GF, GF23] and [MRL, MRL28]. The uniform source-local
bounds allow integration of the corrector difference first.
This is the same ambient-limit-after-integration convention
as GF; no pointwise infinite-score derivative is introduced.

If \(\mathcal I_R(z)\) denotes that original raw-sign integral,
then
\[
 |\mathcal I_R(z)-\mathcal J_R(t_R;z)|
 \le C T M t_R e^{a_\gamma t_R}\epsilon_c(R)
                     \longrightarrow0 .
 \tag{TQ27}
\]
The estimate is uniform on each compact complex source set.
All fixed normalized mixed-moment responses follow by fixed
source derivatives. For real sources it also holds for the
corresponding ordered log responses, using TQ22 and their
finite fundamental-theorem identity.

Together with GF25's existing physical/sign endpoint transport,
TQ27 gives a precise equivalent remaining test for this
hardening comparison: the normalized physical endpoint
difference vanishes if and only if the filtered raw-sign
integral in TQ26 vanishes, with the existing endpoint error
and the explicit new corrector error retained. This is an
equivalence for the stated response/endpoint comparison,
not a proof of either side.

### 5.1 Filtering the explicit energy-corrected residual

MRL's prior correction can be combined with TQ1 before spending
the response bound. At the hard endpoint, let \(E_G\) be the
nearest-neighbor energy, \(P_{k,G}\) the sum of \(k\)-neighbor
Walsh stars, and \(B_{\beta,G}\) MRL34's exact free-boundary
insertion. Put
\[
 u=\tanh(2\beta),\quad
 b_2=\frac{u(1+2u^2)}{(1+u^2)(1+3u^2)},\quad
 d_\beta=\frac{\beta^2}{8b_2},\quad
 t_\beta=-\frac{3\beta}{8}+\frac{\beta^2}{4b_2}.
\]
For an arbitrary specified thermal tangent \(h\), MRL36 is
the finite identity
\[
 A_{\beta,G}+hE_G=-d_\beta H_{\beta,G}E_G
                         +\mathcal R_{\beta,h,G}+\mathrm{constant},
\]
\[
 \mathcal R_{\beta,h,G}
 =(h+t_\beta)E_G
   +\frac{\beta^2u^2}{8(1+2u^2)}P_{4,G}
   -\frac{3\beta^2u^4}{8(1+2u^2)}P_{6,G}
   -d_\beta B_{\beta,G}.
 \tag{TQ28}
\]
Every term is retained. The complete residual has a uniform
finite-range interaction norm for bounded \(h\) and \(\beta\)
in a compact positive corridor. At \(\beta=\beta_I\), TQ19
therefore gives the exact identity
\[
 A_{\beta_I,G}+hE_G-P_{t,G}\mathcal R_{\beta_I,h,G}
 =H_G\left(\int_0^tP_{s,G}\mathcal R_{\beta_I,h,G}\,ds
                           -d_{\beta_I}E_G\right)
                     +\mathrm{constant}.
 \tag{TQ29}
\]
Its normalized response costs at most
\[
 C(1+|h|)[1+t e^{a_\gamma t}]\epsilon_c(R).
 \tag{TQ30}
\]
The boundary insertion is evolved by the same full-graph
semigroup. It is not discarded by a surface-to-volume argument.
The thermal term remains in the filtered score.
No right derivative \(b'(0)\) has been identified; a specified
\(h\) can be replaced by that derivative only if its existence
is separately proved.

At positive softness use MRL37's complete residual
\(\mathcal R_{\tau,G}=\mathcal A_{\tau,G}
+d_{b(\tau)}H_{\tau,G}E_G\). It has a common exponential norm:
\[
 H_{\tau,G}E_G
 =\sum_x(\sigma_x-q_{\tau,x})\sum_{y\in N_G(x)}\sigma_y
\]
is a sum of bounded even densities with exponential oscillation
tails from TQ9--TQ10, and the cylinder construction of Section 3
assigns such tails a common interaction norm. The same TQ29
and integrated TQ27 follow with the actual \(\tau\)-dependent
kernel. No derivative of \(d_{b(\tau)}\) is taken: these are
frozen score subtractions along the unchanged actual path.

## 6. Scope and next mathematical gate

The constructed corrector is explicit, preserves the entire
interaction, and has an admitted growing-time norm. This removes
the heatbath fast part of **every** interaction in the stated ball
from normalized shape response. It extends MRL's local-generator
quotient to a growing temporal sector, and extends the earlier
[HO] source smoothing to extensive even score response.

There is still no estimate making
\(\mathcal J_R(t_R;z)\) small. One concrete next target is a
volume-uniform bound for the cross spectral mass in TQ24 near
zero after thermal calibration, or a direct estimate of the
ordered time-filtered covariance TQ26. Neither follows from
the static odd projection or from finite-state ergodicity.
The normalized thermal amplitude subtraction in TQ7 does not
remove the thermal direction of the action by itself.

Temporal smoothing is within the same actual prior at each
frozen parameter. It does not compare different source meshes,
prove spatial RG contraction, or identify an evolving critical
interaction class. The fixed pure-power normalization,
full-real-mesh scaling limit, non-Gaussianity, and complete
conformal-limit target remain open.

### Concurrent spatial continuation

Before publication, main advanced to
07f89df6b1f96a03b0dd039e9435ece75e874c98.
Unit 7's new [BRB] develops a complementary whole-block
conditional-resampling quotient and retains an exterior-score
response. Its setup and remaining-response sections were read
for continuation; that theorem is not an input to TQ.
The whole-block projection is different from a sum of site
heatbath generators, and its block-Poisson construction has
an explicit boundary commutator. The temporal score \(P_tQ\)
here is not identified with a block exterior conditional
expectation. These are distinct potential ways to study
the remaining extensive critical response.

## Sources and read scope

- [MRL] was read in full at the pinned snapshot. MRL24--MRL28
  supplies the normalized local-generator response theorem and
  its ordered path interpretation; MRL30--MRL37 supplies the
  exact energy-corrected hardening residual.
- [HF], Sections 1--2 through HF15, was read for the complete
  finite action, derivative norm, and every retained boundary
  term. The critical slope is not inferred from its algebraic
  compensation.
- [GF], GF8--GF27, was read for source envelopes, the ordered
  raw-sign integral, and physical/sign endpoint equivalence.
  No pointwise thermodynamic response derivative is adopted.
- [HO], the specification and temporal-smoothing sections,
  supplies the earlier setting and distinguishes its magnetic
  source experiment from the even extensive response here.
  Its already established bounds were not independently
  re-audited.

TQ9--TQ21, the growing-time allowance, and their complete-score
and energy-residual applications are derived above. The
coupling, interaction decomposition, and finite spectral
identities need no assumed critical relaxation theorem.

[MRL]: https://github.com/TheorySwampland/ising-model-cache/blob/63f1f2ecbcafe84f1d4dcbc75f06dc486e6cc676/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/merger-response-localization.md
[HF]: https://github.com/TheorySwampland/ising-model-cache/blob/63f1f2ecbcafe84f1d4dcbc75f06dc486e6cc676/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-hardening-flow.md
[GF]: https://github.com/TheorySwampland/ising-model-cache/blob/63f1f2ecbcafe84f1d4dcbc75f06dc486e6cc676/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-geometric-flow.md
[HO]: heatbath-observable-quotient.md
[BRB]: https://github.com/TheorySwampland/ising-model-cache/blob/07f89df6b1f96a03b0dd039e9435ece75e874c98/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/block-response-reduction.md
