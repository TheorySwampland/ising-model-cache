# A growing block-dynamics quotient for complete critical response

Date: 2026-10-29, America/Los_Angeles. Seventeenth exploration batch.
Research snapshot: main
6a41cfee1244e2ca767db896370cc0484056e14f.
The complete unit entry and repository guide were read.
Status: author derivations with the inherited premises stated below;
not independent certification or a literature-priority claim.

## 1. Result and what changes from the preceding quotient

[TQ] removes a slowly growing time interval of the single-site
heatbath from the normalized response of a complete even score.
Unit 7's [BRB] removes a whole-block conditional fluctuation,
without solving a conditional Poisson equation. These operations
are different. This note constructs the actual **overlapping-block
heatbath semigroup**, pays its evolving interaction, and uses
BRB's source-transfer argument on its generator image.

Let \(B_L(x)=x+[-L,L]^3\), \(n_L=|B_L|\), and, on a finite free
graph \(G\), put
\[
 B_{x,G}=B_L(x)\cap G,\qquad
 \mathcal H_{L,G}=\frac1{n_L}\sum_{x\in G}(I-E_{B_{x,G}}),
 \qquad \mathcal P_{t,L,G}=e^{-t\mathcal H_{L,G}} .
 \tag{TBS1}
\]
Every conditional expectation is for the same actual finite sign
law. Each center has rate \(1/n_L\); an interior site is covered
at total rate one, and a graph-boundary site at a rate at most
one. Missing exterior centers are not added, and no graph-boundary
term is discarded.

For an extensive even score \(Q_G\) in a common exponential
interaction ball, define its exact time corrector
\[
 K_{t,L,G}=\int_0^t\mathcal P_{s,L,G}Q_G\,ds,\qquad
 Q_G-\mathcal P_{t,L,G}Q_G
                      =\mathcal H_{L,G}K_{t,L,G}.
 \tag{TBS2}
\]
The new conclusion is a paid normalized-response bound with
both \(L\) and \(t\) growing. Write
\[
 T_R=\log\log\log(e^{e^e}+R),\qquad \ell=L+1.
\]
The sufficient joint budget is
\[
 L_R\longrightarrow\infty,\qquad t_R\longrightarrow\infty,
 \qquad (L_R+1)^4t_R=o(T_R^{1/3}).
 \tag{TBS3}
\]
For example \(L_R=\lfloor T_R^{1/18}\rfloor\) and
\(t_R=T_R^{1/18}\) work. This is a block-radius/time allowance,
not a critical exponent or a proved relaxation rate.

The remaining score is \(\mathcal P_{t_R,L_R,G}Q_G\). It is
neither TQ's single-site evolution nor BRB's sum of one-step
exterior conditional expectations. Its remaining response is
not shown to vanish. The advantage of whole-block updates is
that their exact conditional resampling is available without
an inverse conditional spectral gap; no faster relaxation
than the single-site chain is asserted.

### 1.1 The inherited law and normalized response

Use the original critical nearest-neighbor Ising law, or the
actual complete critical sign family of [TQ, TQ3] and
[MRL, MRL1--MRL2],
\[
 \nu_{\tau,G}
   =\mathcal L_{\mu_{1/\tau,b(\tau),G}}(\operatorname{sign}\phi),
 \quad 0\le\tau\le T,\quad
 \nu_{0,G}=\mu_{\beta_I,G}^{\mathrm f}.
 \tag{TBS4}
\]
The positive \(T\) here is a fixed softness interval and is
different from \(T_R\). The curve \(b\) is the actual Lipschitz
critical curve. Every finite graph carries its complete
finite sign interaction, including its boundary corrections.
The bulk limit, source envelope and local-observable
projection are the ones already adopted by MRL and BRB.

Fix \(\gamma_0>0\) below the common action exponent. The
infinite-volume even score interaction \(\Psi\) is translation
covariant, as required in MRL3, TQ4 and BRB2. Its finite versions
are compatible with that bulk interaction, may include their
actual free-boundary corrections, and need not be translation
covariant at the graph boundary. For the complete log-weight
interaction \(\Phi\) and this score interaction \(\Psi\), assume
\[
 \begin{split}
 \|\Phi\|_{\gamma_0}
  &:=\sup_{\tau,G,y}\sum_{S\ni y}|S|^2
      e^{\gamma_0\operatorname{diam}_\infty S}
                          \|\Phi_{\tau,G,S}\|_\infty\le J,\\
 \|\Psi\|_{\gamma_0}&\le M,\qquad
 Q_{\tau,G}=\sum_S\Psi_{\tau,G,S}.
 \end{split}
 \tag{TBS5}
\]
Increase \(J\) to at least one. Finite versions have the usual
bulk compatibility. The parameter dependence may be Borel;
it need not be differentiable at every \(\tau\).

For Schwartz tests \(f_j\), a nonnegative reference bump
\(f_0\), and complex source parameters \(z_j\), retain
\[
 S_j=\sum_{y\in G}f_j(y/R)\sigma_y,\quad
 W_G=E S_0^2,\quad Y_j=S_j/\sqrt{W_G},\quad
 Z_G=\sum_jz_jY_j.
\]
The exact own-variance-normalized response is
\[
 \mathscr C_{\tau,G}(F;z)
   =\operatorname{Cov}(e^{Z_G},F)
     -\frac{\operatorname{Cov}(S_0^2,F)}{2W_G}
                                          E[Z_Ge^{Z_G}].
 \tag{TBS6}
\]
It is the derivative of the generating function when both
the finite prior and its reference variance are changed by
the same score \(F\). Its variance subtraction is kept
throughout. Real normalized log responses divide TBS6 by
\(E e^{Z_G}\ge1\); complex claims concern entire generating
functions and their fixed derivatives.

We use MRL9--MRL15's finite-window odd projection and BRB7--BRB12's
exact conditional-source and variance identities. Their
critical/current inputs and exploratory status are unchanged.
The evolving block dynamics and its quantitative locality
budget below are derived here.

## 2. Conditional-block propagation with a variable spatial weight

For an observable \(F\), set
\(\delta_yF=\frac12\sup|F(\sigma^{y,+})-F(\sigma^{y,-})|\).
For \(y\notin B\), let
\[
 J_B(y)=\sum_{\substack{S\cap B\ne\varnothing\\y\in S}}
                                      \|\Phi_{G,S}\|_\infty.
 \tag{TBS7}
\]
Changing only the exterior sign at \(y\) changes the conditional
log weight on \(B\) by a function of norm at most \(2J_B(y)\).
Interpolating those two finite conditional weights shows that
their total-variation distance is at most \(C J_B(y)\), capped
at one. This follows directly by differentiating a conditional
expectation of a function bounded by one and bounding its
covariance with the log-weight difference.

Couple two block chains with common clocks. At each clock,
use a maximal coupling of the two conditional laws on the
whole updated block. If their exterior configurations differ
at several sites, changing those sites one at a time bounds
the probability of a failed block coupling by
\(\sum_{y\notin B}C J_B(y){\bf1}_{\{\sigma_y\ne\sigma'_y\}}\).
For each individual site inside that block this also bounds
the probability of a disagreement after the update.

Consequently a disagreement vector is dominated, after
dropping its nonpositive refresh term, by the matrix with
entries
\[
 A^{(L)}_{uy}
 =\frac{C}{n_L}
   \sum_{\substack{x\in G:\ u\in B_{x,G}\\y\notin B_{x,G}}}
                              J_{B_{x,G}}(y).
 \tag{TBS8}
\]
The matrix need not be symmetric. If \(u\in B_{x,G}\) and
an interaction \(S\) in TBS7 meets that block, then
\(|u-y|_\infty\le2L+\operatorname{diam}_\infty S\).
There are at most \(n_L\) eligible centers \(x\). Thus, for
\(0<\lambda\le\gamma_0\),
\[
 \sup_u\sum_y e^{\lambda|u-y|_\infty}A^{(L)}_{uy}
               \le C J n_L e^{2\lambda L}.
 \tag{TBS9}
\]
The factor \(n_L\) counts sites of an updated block and is
not an inverse block gap.

Take
\[
 \lambda_L=\frac{\gamma_0}{16(L+1)},\qquad
 a_L=C_J(L+1)^3.
 \tag{TBS10}
\]
Then the right side of TBS9 is at most \(a_L\), uniformly in
the graph, parameter, record, and block size. The usual finite
linear integral inequality for the coupled clocks and a
telescoping difference of \(F\) give
\[
 \delta_y(\mathcal P_{t,L,G}F)
   \le\sum_u\delta_uF\,(e^{tA^{(L)}})_{uy}.
 \tag{TBS11}
\]
The weighted row norm is submultiplicative, by the triangle
inequality for distance. Its exponential-series bound is
therefore \(e^{a_Lt}\).

The use of \(\lambda_L\) matters. Keeping a fixed exponential
weight would pay \(e^{cL}\) inside the temporal growth rate.
The variable weight retains a polynomial \(L^3\) growth
rate and will be paid by an explicit larger observation
window. No estimate of long-time critical mixing is used.

## 3. A complete interaction for the block-time corrector

Assign the original score to its bounded densities,
\[
 F_{G,x}=\sum_{S\ni x}\frac{\Psi_{G,S}}{|S|}.
\]
They obey
\[
 \|F_{G,x}\|_\infty\le M,\qquad
 \sum_y e^{\lambda_L|y-x|_\infty}\delta_yF_{G,x}\le M.
\]
Let
\[
 k_{t,L,G,x}=\int_0^t\mathcal P_{s,L,G}F_{G,x}\,ds.
\]
The semigroup is Markov and preserves global parity. TBS11
therefore gives
\[
 \|k_{t,L,G,x}\|_\infty\le Mt,\qquad
 \sum_y e^{\lambda_L|y-x|_\infty}
                \delta_y k_{t,L,G,x}\le Mt e^{a_Lt}.
 \tag{TBS12}
\]

Freeze spins outside \(B_d(x)\cap G\) to plus, and average
the resulting cylinder with its global spin reversal.
Denote this even cylinder by \(k^{[d]}_{t,L,G,x}\).
Telescoping the exterior changes gives
\[
 \|k_{t,L,G,x}-k^{[d]}_{t,L,G,x}\|_\infty
                   \le2Mt e^{a_Lt-\lambda_Ld}.
 \tag{TBS13}
\]
Assign the differences \(k^{[d]}-k^{[d-1]}\), starting at
\(k^{[-1]}=0\), to \(B_d(x)\cap G\). In a finite graph this
eventually stabilizes exactly; identical supports are
combined. The sum is \(K_{t,L,G}\), up to optional additive
constants.

Take \(\kappa_L=\lambda_L/4\). A support ball has at most
\(C(d+1)^3\) sites and diameter at most \(2d\). At most
\(C(d+1)^3\) centers can give such a ball containing a
specified site. Hence the resulting complete interaction
\(\Theta_{t,L}\) satisfies
\[
 \begin{split}
 \|\Theta_{t,L}\|_{\kappa_L}
  &\le C Mt e^{a_Lt}
              \sum_{d\ge0}(d+1)^9e^{-\lambda_Ld/2}\\
  &\le C Mt (L+1)^{10}e^{a_Lt}
       =:\mathcal B_{L,t}.
 \end{split}
 \tag{TBS14}
\]
The last inequality follows by comparison with the integral
of \((x+1)^9e^{-\lambda_Lx/2}\); its cost is
\(C\lambda_L^{-10}\).

For each fixed \(L,t\), the weighted finite-time propagation
TBS11 makes a remote change of conditional kernels negligible
in every fixed window. Together with the compatible original
interaction, this proves bulk compatibility of the cylinders
in TBS13. Their summable tail gives a compatible complete
interaction in TBS14. The argument also constructs the
infinite-volume finite-time block dynamics if desired.
It is not a long-time ergodic limit. The infinite-volume block
generator commutes with lattice translations, and the density
assignment, centered cylinder construction and support grouping
are translation covariant. The evolved score and its assigned
interaction therefore preserve translation covariance in the
bulk. Every finite boundary correction is still included.

## 4. Expressing the generator image as a BRB score

A direct substitution of \(K_{t,L,G}\) into BRB's density
formula would leave an extensive quantity at every center.
The support assignment above removes that problem. Define
\[
 a_{x,L,t,G}
   =\frac1{n_L}
       \sum_{\substack{S:\ S\cap B_{x,G}\ne\varnothing}}
                                      \Theta_{t,L,G,S}.
 \tag{TBS15}
\]
Every term disjoint from \(B_{x,G}\) is exterior measurable.
Consequently the following is an exact finite identity:
\[
 \mathcal H_{L,G}K_{t,L,G}
       =\sum_{x\in G}(I-E_{B_{x,G}})a_{x,L,t,G}.
 \tag{TBS16}
\]
All finite supports and missing boundary edges are retained.
No single-site generator or Poisson solution is substituted
for \(I-E_B\).

Write \(\mathcal A(F)=\sum_y\delta_yF\). Counting an interaction
through a site of the block and using TBS14 gives
\[
 \|a_{x,L,t,G}\|_\infty+\mathcal A(a_{x,L,t,G})
                                   \le C\mathcal B_{L,t}.
 \tag{TBS17}
\]
For example, the influence sum costs at most
\[
 \frac1{n_L}\sum_{u\in B_{x,G}}
                   \sum_{S\ni u}|S|\|\Theta_S\|_\infty
          \le\mathcal B_{L,t}.
\]
If in TBS15 one keeps only supports contained in
\(B_{L+m}(x)\), every omitted support has diameter at least
\(m\). The error in the supremum and summed-influence norms
is therefore at most \(C\mathcal B_{L,t}e^{-\kappa_Lm}\).
For a radius less than \(L\), use the zero even approximant.
Since \(\kappa_LL\) is bounded, these statements give BRB2's
locality hypothesis with size \(C\mathcal B_{L,t}\) and
exponent \(\kappa_L\), with constants independent of \(L,t\).

### 4.1 A drift estimate retaining the variable exponent

For \(y\in B_{x,G}\) put
\[
 c_{x,y}=\operatorname{Cov}_{B_{x,G}}
                               (\sigma_y,a_{x,L,t,G}),\qquad
 v_y=\sum_{x:\ y\in B_{x,G}}c_{x,y}.
 \tag{TBS18}
\]
These conditional covariances are exterior measurable, and
\(v_y\) is odd. BRB13's finite conditional-weight interpolation,
with TBS17, gives
\[
 \|v_y\|_\infty\le C\mathcal B_{L,t}n_L,\qquad
 \mathcal A(v_y)\le
                C\mathcal B_{L,t}n_L(1+n_L).
 \tag{TBS19}
\]
Here the complete conditional interaction is used. Its
strength \(J\) is fixed; no conditional mixing is required.

The following explicit tail avoids hiding \(L\)-dependent
constants in a fixed-exponent theorem. Fix \(y\), and for
each center contributing to \(v_y\), keep in its conditional
weight only interactions contained in \(B_{2L+m}(y)\).
Keep in its density TBS15 only supports contained there.
The resulting odd drift \(v_y^{[2L+m]}\) has that support.

The density tail costs \(C\mathcal B_{L,t}e^{-\kappa_Lm}\).
The omitted action terms meeting its block cost
\(C J n_L e^{-\gamma_0m}\). Conditional interpolation thus
bounds each covariance difference in supremum norm by
\(C\mathcal B_{L,t}(1+n_L)e^{-\kappa_Lm}\).
For its summed influence inside \(B_{2L+m}(y)\), use this
supremum bound at each site. Outside that ball the
approximant has zero influence; the original covariance's
influences sum to the density and conditional-action tails,
by the same first-variation estimate as BRB13. Summing over
the at most \(n_L\) centers gives a bound by
\[
 C\mathcal B_{L,t}n_L(1+n_L)(L+m+1)^3
                                         e^{-\kappa_Lm}.
\]
Since \(\kappa_L\) is a fixed positive multiple of \(1/\ell\),
\((\ell+m)^3e^{-\kappa_Lm/2}\le C\ell^3\).
It follows that
\[
 \|v_y-v_y^{[2L+m]}\|_\infty+
       \mathcal A(v_y-v_y^{[2L+m]})
   \le C\mathcal B_{L,t}\ell^9
                                 e^{-c m/\ell}.
 \tag{TBS20}
\]
This proof uses only the supremum error for the finitely
many interior sites. It does not require a higher-derivative
conditional mixing theorem.

The bulk conditional drift is translation covariant by the
preceding construction and the covariance of the actual
specification. Thus one common scalar applies to all its
translated densities; an arbitrary inhomogeneous score ball
is not covered by the scalar cancellation below.
The coefficient functional in MRL10--MRL11 is continuous
in the summed-influence norm. TBS20 therefore defines a
coefficient \(c_{\tau,L,t}\) for this quasilocal odd drift.
It need not converge as \(L,t\) increase. Its absolute
value is bounded by the influence bound in TBS19.

## 5. The joint block/time response bound

Let \(D\ge4(L+1)\) be an observation-window radius. Apply
MRL9 and its near/far summation to the truncated drift in
TBS20, with separation \(R^{1/6}\). The supremum and
coefficient budgets are bounded by
\(C\mathcal B_{L,t}\ell^9\). The resulting field estimate is
\[
 \begin{split}
 &\left\|\frac1{\sqrt{W_R}}\sum_y f_j(y/R)v_y
                         -c_{\tau,L,t}Y_j\right\|_2\\
 &\quad\le C\mathcal B_{L,t}\ell^9S_4(f_j)
       \left\{e^{-cD/\ell}+R^{-1/4}
          +e^{C(D+1)^3}(\log\log R)^{-1/16}\right\}.
 \end{split}
 \tag{TBS21}
\]
The current-window condition is
\(D+1\le c_0(\log R)^{1/4}\), as in MRL9; all schedules
below satisfy it. The tail and its coefficient cost are
paid by TBS20 and the inherited influence/source bound.
The powers and constants are independent of \(L,t,R\).

For completeness, the exact response identities being
used are particularly simple in the new notation. Set
\[
 Q^*_{L,t,G}=\mathcal H_{L,G}K_{t,L,G},\qquad
 V_j=W_G^{-1/2}\sum_yf_j(y/R)v_y,\quad V_z=\sum_jz_jV_j.
\]
BRB7--BRB12 applied to TBS16 give
\[
 \begin{split}
 \operatorname{Cov}(e^{Z_G},Q^*_{L,t,G})
        &=E[e^{Z_G}V_z]+\mathcal E_G,\\
 \frac{\operatorname{Cov}(S_0^2,Q^*_{L,t,G})}{2W_G}
        &=E[Y_0V_0]+\mathcal F_G .
 \end{split}
 \tag{TBS22}
\]
After the graph limit, their contact bounds are
\[
 |\mathcal E_R|+|\mathcal F_R|
                \le C_{z,f}\mathcal B_{L,t}n_L^2/R.
 \tag{TBS23}
\]
The source expansion retains its quadratic conditional
contact; it is not replaced by a formal linear approximation.
The bound requires \(n_LR^{-2}\) bounded, which ensures
bounded source amplitude inside each resampling block.
This again holds for all schedules below.

Insert TBS21 into TBS22. The scalar
\(c_{\tau,L,t}\) cancels in the normalized response TBS6,
because \(E Y_0^2=1\). The Gaussian source envelope pairs
the \(L^2\) residual with \(e^{Z_G}\). Since \(n_L^2\le C\ell^6\)
and \(R^{-1}\le R^{-1/4}\), TBS14 yields the following theorem.

**Theorem TBS-Q.** For every fixed \(R,L,t\) in the stated
window/source regime, the difference of responses has a
thermodynamic limit, and
\[
 \boxed{\begin{split}
 &\left|\lim_{G\uparrow\mathbb Z^3}
   [\mathscr C_{\tau,G}(Q_G;z)
      -\mathscr C_{\tau,G}(\mathcal P_{t,L,G}Q_G;z)]\right|\\
 &\quad\le C_{z,f} M t\,\ell^{19}e^{C_J\ell^3t}
       \left\{e^{-cD/\ell}+R^{-1/4}
            +e^{C(D+1)^3}(\log\log R)^{-1/16}\right\}.
 \end{split}}
 \tag{TBS24}
\]
The powers \(10\) and \(9\) in this displayed sufficient
bound come respectively from the complete interaction
construction and the variable-exponent conditional drift.
No optimization of these harmless polynomial prefactors
is needed for the joint schedule.

The limit is defined by the source-local formulas TBS22,
the compatible local kernels, and their summable source
envelopes, exactly as in BRB18. Neither extensive response
on the first line has to possess a separate pointwise
thermodynamic limit. Constants are uniform in the actual
critical interval and the complete score ball. The result
holds on compact complex source sets and for fixed source
derivatives, by Cauchy's formula on a larger polydisc.
For real sources the exact normalized log-response
difference obeys the same bound.

Choose \(D_R=\lfloor\eta T_R^{1/3}\rfloor\) with sufficiently
small fixed \(\eta>0\). The last term in braces is at most
\(C e^{-c_1T_R}\). Under TBS3,
\[
 C_J\ell_R^3t_R=o(T_R^{1/3}/\ell_R),
 \qquad
 \log(t_R\ell_R^{19})=o(T_R^{1/3}/\ell_R).
\]
The second statement follows from
\(\ell_R^4t_R=o(T_R^{1/3})\) and \(L_R,t_R\to\infty\);
both variables are at most a fixed power of \(T_R\), while
\(T_R^{1/3}/\ell_R\) grows faster than \(\log T_R\).
Thus TBS24 implies
\[
 \left|\lim_G
    [\mathscr C_{\tau,G}(Q_G;z)
       -\mathscr C_{\tau,G}
                    (\mathcal P_{t_R,L_R,G}Q_G;z)]\right|
          \le C_{z,f}M
                       e^{-c'T_R^{1/3}/(L_R+1)}
              \longrightarrow0.
 \tag{TBS25}
\]
In the example \(L_R=\lfloor T_R^{1/18}\rfloor\),
\(t_R=T_R^{1/18}\), this is at most
\(CM e^{-c'T_R^{5/18}}\), after adjusting constants for
bounded \(R\). The theorem is through all real \(R\).
For each fixed \(R\), both \(L_R\) and \(t_R\) are fixed
before taking the ambient graph limit.

## 6. The remaining complete critical response

At almost every \(\tau\), the actual critical hardening
score has the complete finite interaction
\[
 \mathcal A_{\tau,G}
  =\partial_\tau H^{\mathrm{sign}}_{\tau,b(\tau),G}
       +b'(\tau)\partial_\beta
                       H^{\mathrm{sign}}_{\tau,b(\tau),G}.
 \tag{TBS26}
\]
The differentiated complete-action bounds and the Lipschitz
critical path, already used in TQ25 and BRB21, give the
common \(M\) in TBS5. Freeze the actual block generator
at that same \(\tau\). Its dependence on \(\tau\) is Borel.

The new ordered remainder is
\[
 \mathcal J_R^{\mathrm{block}}(z)
   =\lim_{G\uparrow\mathbb Z^3}\int_0^T
       \mathscr C_{\tau,G}
        (\mathcal P^{(\tau)}_{t_R,L_R,G}
                           \mathcal A_{\tau,G};z)\,d\tau.
 \tag{TBS27}
\]
It exists by subtracting the integrable, separately
convergent difference TBS24 from the original ordered
critical response integral supplied by GF and adopted
in TQ26. Its difference from that original integral is
bounded by the right side of TBS25 times \(T\), uniformly
on each fixed source compact and for fixed derivatives.
There is no derivative of a block kernel in this argument:
TBS2 is a frozen score identity at each parameter.

Together with GF's existing physical/sign endpoint
transport, TBS27 gives an equivalent remaining criterion
for the corresponding normalized physical endpoint
comparison. It does not prove that criterion. The
ambient limit stays after parameter integration.

### 6.1 The energy-corrected hardening representative

At the original Ising endpoint, TQ28 records MRL's exact
identity
\[
 A_{\beta_I,G}+hE_G
   =-d_{\beta_I}H^{\mathrm{site}}_G E_G
                     +\mathcal R_{\beta_I,h,G}
                     +\mathrm{constant}.
 \tag{TBS28}
\]
The residual contains its explicit thermal, four-star,
six-star, and free-boundary terms. It has a common
finite-range interaction norm for bounded specified
\(h\). Apply TBS25 to this entire residual, and MRL24
to the separate single-site generator image in TBS28.
This pays
\[
 \mathscr C_G(A_{\beta_I,G}+hE_G;z)
       -\mathscr C_G(
          \mathcal P_{t_R,L_R,G}
                         \mathcal R_{\beta_I,h,G};z)
 \tag{TBS29}
\]
in the graph limit by
\[
 C_{z,f}(1+|h|)
     \{e^{-cT_R^{1/3}}+R^{-1}
                  +e^{-c'T_R^{1/3}/(L_R+1)}\}.
\]
The block semigroup acts on every term of the complete
residual, including its boundary insertion. We have not
identified \(h\) with a nonexistent or unproved \(b'(0)\).
At positive softness use the complete residual
\(\mathcal A_{\tau,G}
  +d_{b(\tau)}H^{\mathrm{site}}_{\tau,G}E_G\)
from TQ's application, with its stated common norm.
Again no derivative of \(d_{b(\tau)}\) is taken.

### 6.2 The precise spectral gate

For a finite graph let
\[
 B_{G,R,z}=e^{Z_G}-Ee^{Z_G}
       -\frac{E[Z_Ge^{Z_G}]}{2W_G}(S_0^2-W_G).
\]
Each block conditional expectation is an orthogonal
projection in \(L^2(\nu_{\tau,G})\). Hence
\(\mathcal H_{L,G}\) is nonnegative and self-adjoint, and
\[
 \mathscr C_{\tau,G}(\mathcal P_{t,L,G}Q_G;z)
   =\langle Q_G-EQ_G,\mathcal P_{t,L,G}B_{G,R,z}\rangle
   =\int_{[0,\infty)}e^{-t\lambda}
                d\nu^{(L)}_{Q_G-EQ_G,B_{G,R,z}}(\lambda).
 \tag{TBS30}
\]
The cross spectral measure is signed or complex. Positivity
of finite conditional probabilities and coverage of every
site make the finite block chain irreducible, so its only
zero eigenfunctions are constants. As in TQ, this yields
decay at fixed graph and fixed block size, but no useful
uniform bound on the extensive cross spectral mass.

There is a simple comparison that also prevents an
unsupported speed claim. Since the block at center \(x\)
contains \(x\), its exterior sigma-field is contained in
the exterior-of-\(x\) sigma-field. Therefore
\(I-E_{B_{x,G}}\succeq I-E_x\) as quadratic forms, and
\[
 \mathcal H_{L,G}\succeq n_L^{-1}H_G^{\mathrm{site}}.
 \tag{TBS31}
\]
This is only the displayed one-sided, block-size-dependent
comparison. A reverse comparison or a scale-independent
improvement would require additional conditional variance
control. Neither is used to prove TBS24.

The new remaining task is to control the ordered response
TBS27, or the low-\(\mathcal H_{L_R}\) cross spectral mass
in TBS30, after actual thermal calibration. BRB's exact
exterior-score formula and TQ's single-site filter remain
alternative representatives, with their own paid errors.
None is silently identified with another.

## 7. Scope and continuation

The result enlarges the directly paid normalized-response
directions to a growing-time evolution with growing
collective resampling blocks. The construction pays the
complete interaction, explicitly assigns its block
generator densities, retains the quadratic source contact,
and uses a variable spatial exponential weight to allow
the joint schedule TBS3. It needs no block Poisson inverse,
conditional spectral gap, or long-time mixing theorem.

Every comparison is in the same actual prior at each
frozen critical parameter. No new critical action or
state is constructed by exponentiating the filtered
score. The theorem does not establish a total-variation
comparison between such exponentiated priors, strict
spatial RG contraction, cross-mesh convergence, or
vanishing of the slow thermal response. The complete
original-Ising conformal-limit target remains open.

## Sources and read scope

- [TQ], read in full: the complete critical family and score
  conventions, finite-time locality construction, normalized
  response, ordered integral, explicit energy-corrected
  residual and distinction from critical mixing.
- [BRB], read in full at the pinned snapshot: exact whole-block
  conditional-source transfer and variance contact, block
  conditional-influence estimates, normalized response,
  actual complete score, and the block-Poisson boundary
  commutator. TBS16 uses its direct conditional covariance
  mechanism; it does not introduce that commutator.
- [MRL], MRL1--MRL16 read for the complete-law scope,
  finite-window odd projection, coefficient continuity,
  source normalization, and the explicit current-window
  dependence. Its generator-response conclusion is used
  only for the already known energy correction in TBS28.
- GF's ordered integral and physical/sign endpoint result,
  and HF's complete derivative norm, are adopted in their
  already read and scoped TQ/BRB applications. They are not
  independently re-audited here.

The coupled-block propagation, variable-weight interaction
construction, support-assigned densities, explicit drift
tail, and joint schedule are derived in this note. No
external critical relaxation theorem or numerical
exponent is assumed.

[TQ]: thermal-response-quotient.md
[BRB]: https://github.com/TheorySwampland/ising-model-cache/blob/6a41cfee1244e2ca767db896370cc0484056e14f/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/block-response-reduction.md
[MRL]: https://github.com/TheorySwampland/ising-model-cache/blob/6a41cfee1244e2ca767db896370cc0484056e14f/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/merger-response-localization.md
