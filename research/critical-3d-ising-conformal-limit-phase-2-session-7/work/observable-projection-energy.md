# Observable projection by heatbath energy and finite conditional blocks

**Fourteenth-batch continuation.** [MRL](merger-response-localization.md) extends the heatbath method from odd-observable field nullity to the normalized shape response of an extensive even score \(H_\tau K_\tau\). Its exact source-gradient identity and contact transfer the score to a projected odd drift, while the actual critical path and the residual's thermal and variance-normalization terms are retained. This does not assume a bounded critical Poisson inverse.

**Eighth-batch continuation.** [nonlinear-projection-geometry.md](nonlinear-projection-geometry.md), NG9 and NG42–NG43, pays all FK color sectors of degree at least three for bounded odd local observables, and for quasilocal observables approximable in the summed oscillation norm. The remaining first-color sector is an actual cluster-weighted coefficient; NG29 and NG41 give exact variance identities for the NC determinant and the entire physical/sign regression. Neither the one-cluster concentration nor a common scalar coefficient is supplied. [bulk-response-quotient.md](bulk-response-quotient.md) independently pays the complete conditional amplitude correction through endpoint terms and identifies the full conditional-mean drift that still needs projection.

**Seventh-batch continuation.** [nonlinear-observable-correctors.md](nonlinear-observable-correctors.md) reduces the complete second-order conditional mean to an explicit scalar, spatial Laplacians, a paid heatbath contact and one bounded six-neighbor record, with an \(O(g^{-3})\) remainder. The local correction is optimal in the summed oscillation norm. The residual has strictly positive magnetic response, so the displayed second-order scalar cannot be the final field factor. Its remaining non-scalar content is isolated by one explicit susceptibility determinant; neither that determinant's decay nor the full certificate below has been proved.

**Date:** 2026-10-29. **Status:** author derivations, with the inherited
effective-action and source-moment results stated below as inputs. No
independent audit or numerical certification is claimed.

This note gives quantitative tests for the fixed-strength observable
problem isolated in [fixed-hardening-observables.md](fixed-hardening-observables.md).
It works under the **actual sign marginal** of the quartic model. It
does not replace that marginal by nearest-neighbor Ising.

The main new fact is a finite-block heatbath contact estimate with cost
proportional to the block volume, followed by a finite conditional
predictor test that selects a scalar coefficient automatically. A
finite-halo linear program evaluates the test with an explicit tail
error. A complementary Poisson-energy test has a finite Gram-matrix
form and an exact lower bound for a surviving spin component. These
tests distinguish genuine null observables from a high-degree Walsh
record that still contains the magnetic field.

For the actual quartic conditional mean, the convergence of these
certificates remains unproved. The note proves what such convergence
would imply, including full-field and all-moment equivalence at the
actual sign variance normalization, and identifies what is already
computable at each finite scale.

## 1. Model, normalization and paid inputs

Fix one sufficiently large finite \(g\), and put
\(\beta=\beta_c(g)\). Let \(\mu_g\) be the homogeneous critical quartic
free law and \(\nu_g\) its sign marginal:
\[
 d\mu_g(\phi)\ \propto
 \exp\left\{\beta\sum_{\langle xy\rangle}\phi_x\phi_y
              -g\sum_x(\phi_x^2-1)^2\right\}\,d\phi,
 \qquad
 s_x=\operatorname{sign}\phi_x,\qquad
 m_x(s)=E_{\mu_g}[\phi_x\mid s].
 \tag{OP1}
\]
The infinite-volume notation denotes the free thermodynamic limit,
whose existence and required uniqueness/limit passages are paid in
[quartic-boundary-capture.md](quartic-boundary-capture.md).

The abstract arguments below use a translation-invariant, globally
spin-flip-symmetric sign Gibbs law \(\nu\), with a complete interaction
\(\Phi=(\Phi_S)\) such that, for some \(\lambda>0\),
\[
 J_\lambda
 =\sup_i\sum_{S\ni i}|S|e^{\lambda\operatorname{diam}_\infty S}
                   \|\Phi_S\|_\infty<\infty.
 \tag{OP2}
\]
Additive constants in the interaction are irrelevant. The potential
may contain signed even interactions of arbitrary order. All of them
are retained. Association is assumed where explicitly used; it holds
for \(\nu_g\) because signs are increasing functions of the
ferromagnetic physical spins. Association is not inferred from the
signs of the generated interaction coefficients.

For an odd bounded quasilocal record \(A\), write
\[
 \delta_i A=\frac12\sup_s
       |A(s^{i,+})-A(s^{i,-})|,
 \qquad
 \mathcal A(A)=\sum_i\delta_i A,
 \qquad
 A_x=A\circ\tau_x,\qquad A_w=\sum_xw_xA_x .
 \tag{OP3}
\]
Translations are chosen so that \(s_{0,x}=s_x\). All weighted formulas
first hold for finitely supported weights. Summable Schwartz weights
follow by the displayed bounds. For \(w\ge0\), set
\[
 S_w=\sum_xw_xs_x,\qquad
 V(w)=E_\nu S_w^2,\qquad
 \chi_{\mathrm{eff}}(w)=\frac{V(w)}{\|w\|_2^2}.
 \tag{OP4}
\]
This is the susceptibility actually seen by the source. In
particular, \(V\) in this note is the variance under \(\nu_g\), not the
variance under the original critical Ising law.

Three inputs from preceding notes will be used without repeating
their proofs.

1. The association convex comparison
   [quartic-transfer.md](quartic-transfer.md), QT9--QT15, gives
   \[
    \|A_w\|_p\le\mathcal A(A)\|S_{|w|}\|_p,\qquad p\ge1 .
    \tag{OP5}
   \]
   Oddness and global sign symmetry are part of this assertion.
2. The same note, QT3--QT4 and QT17--QT20, gives, at one fixed
   sufficiently large \(g\), independently of the chosen moment
   order,
   \[
    \|S_w\|_p\le C_g\sqrt p\,\sqrt{V(w)},\qquad
        w\ge0,\quad p\ge2 .
    \tag{OP6}
   \]
   Its physical/sign variance comparison also holds for every
   nonnegative source. These estimates do not require an unproved
   GHS inequality for the effective multi-spin sign interaction.
3. The complete action and differentiated expansion in
   [local-effective-action.md](local-effective-action.md) and
   [source-matching.md](source-matching.md) give OP2 and exponentially
   summable oscillations of \(m_0\). The complete remainder has
   \(\mathcal A\)-norm \(O(g^{-2})\); it is not zero.

For later use, these inputs and the published critical lower bound
give a concrete growth estimate. If \(f\ge0\) is a nonzero Schwartz
function and \(w_R(x)=f(x/R)\), then, for all sufficiently large real
\(R\),
\[
 \boxed{\chi_{\mathrm{eff}}(w_R)\ge c_{g,f}R.}
 \tag{OP7}
\]
Indeed the critical quartic two-point function has the lower bound
\(G_\phi(x)\ge b_g(1+|x|)^{-2}\) in three dimensions, by equation
(1.7) of [Duminil-Copin--Panis](https://arxiv.org/html/2404.05700v2).
There is a small macroscopic cube on which \(f\) is bounded below.
Pairs of lattice points in that cube give physical source variance
at least \(cR^4\). QT19 transfers that lower bound to \(V(w_R)\),
whereas \(\|w_R\|_2^2\le CR^3\). No assumed critical exponent enters
OP7, and its constant may depend on the fixed \(g\).

## 2. Exact heatbath energy and local generator images

Let
\[
 E_iF=E_\nu[F\mid s_{\mathbb Z^3\setminus\{i\}}],
 \qquad P_i=I-E_i,\qquad H=\sum_iP_i .
 \tag{OP8}
\]
Thus \(-H\) is the rate-one single-site heatbath generator. Initially
apply \(H\) only to local functions, so the sum in OP8 is finite.
Conditional expectations are orthogonal projections, and therefore
\[
 \mathcal E(F,U)
   :=\sum_iE_\nu[(P_iF)(P_iU)]
    =E_\nu[(HF)U]=E_\nu[F(HU)] .
 \tag{OP9}
\]
The form extends to its local-core closure. For local \(F\), its
integration-by-parts identity extends to \(U\) in that form domain;
an expression \(HU\) is used only when \(U\) is also in the operator
domain. The bounded quasilocal functions used below have summable
oscillations and can be approximated in the form by local records.
No positive infinite-volume spectral gap is being assumed.

Write \(q_i=E_is_i\) and
\(D_iF=(F(s^{i,+})-F(s^{i,-}))/2\). The two-point conditional law
gives the exact identities
\[
 P_iF=(s_i-q_i)D_iF,\qquad
 \mathcal E(F,F)
   =\sum_iE_\nu[(1-q_i^2)(D_iF)^2].
 \tag{OP10}
\]
In particular, convolution and Young's inequality give
\[
 \boxed{\mathcal E(F_w,F_w)
             \le\mathcal A(F)^2\|w\|_2^2.}
 \tag{OP11}
\]
This estimate holds for signed weights as well.

For centered \(U\), define the extended Poisson-energy norm by
\[
 \mathfrak P(U)
  =\sup_F\{\,2E_\nu[UF]-\mathcal E(F,F)\,\}\in[0,\infty],
 \tag{OP12}
\]
with the supremum over the local form core and its completion.
If \(U\) also belongs to the form domain, optimizing over \(F=tU\)
shows
\[
 (E_\nu U^2)^2\le\mathcal E(U,U)\mathfrak P(U).
 \qquad
 \mathfrak P(HF)=\mathcal E(F,F).
 \tag{OP13}
\]
The second assertion follows from OP9 and completion of the square
in the form. Possible form-kernel functions cause no problem for
this identity. A general \(U\) can have infinite Poisson energy.
These are static variational identities; no dynamical central limit
theorem or ergodicity hypothesis is being imported.

### 2.1 A quantitative local-generator contact bound

Define the symmetric influence majorant
\[
 k_{ij}=\sum_{S\ni i,j}\|\Phi_S\|_\infty\quad(i\ne j),
 \qquad
 J_*=\sup_i\sum_{j\ne i}k_{ij}\le J_\lambda .
 \tag{OP14}
\]
The conditional mean is a hyperbolic tangent of the half-log odds,
so \(\delta_iq_j\le k_{ij}\). For \(i\ne j\),
\[
 \delta_i(E_jF)\le\delta_iF+k_{ij}\delta_jF,\qquad
 \delta_j(E_jF)=0.
 \tag{OP15}
\]
The first inequality follows by separating the change in the two
values of \(F\) from the change in the conditional probability.

**Theorem OP-G.** Let \(F\) be odd and local, supported on a nonempty
finite set \(K\). Put \(n=|K|\) and \(K_F=2n-1+J_*\). Then
\[
 \mathcal A(HF)\le K_F\mathcal A(F),\qquad
 \boxed{E_\nu[(HF)_w^2]\le
                K_F\mathcal A(F)^2\|w\|_2^2.}
 \tag{OP16}
\]
Moreover,
\[
 \sum_y|\operatorname{Cov}_\nu(HF,(HF)_y)|
       \le4K_F\mathcal A(F)^2 .
 \tag{OP17}
\]
Neither estimate uses association.

For the first bound, sum OP15 over \(i\), then over \(j\in K\):
the \(nF\) contribution gives \(n\mathcal A(F)\), the conditional
expectations give at most
\((n-1+J_*)\mathcal A(F)\). For the variance, use OP9, form
Cauchy--Schwarz and OP11:
\[
 E_\nu[(HF)_w^2]
   =\mathcal E(F_w,(HF)_w)
   \le\mathcal A(F)\mathcal A(HF)\|w\|_2^2.
 \tag{OP18}
\]
For the absolute covariance row, OP9 gives
\[
 |\operatorname{Cov}(HF,(HF)_y)|
   \le4\sum_{i\in K}\delta_iF\,\delta_i(HF)_y.
\]
Summing translates yields OP17. This is a contact estimate even
when \(HF\) has an exponentially decaying tail through the complete
conditional probabilities.

### 2.2 Correctors with an explicit susceptibility cost

Suppose there is an exact decomposition
\[
 A-cs_0=HF+r,
 \tag{OP19}
\]
where \(F\) is odd and local, and \(r\) is odd with finite
\(\mathcal A(r)\). Association, OP5 and OP16 give, for \(w\ge0\),
\[
 \boxed{\frac{\|A_w-cS_w\|_2}{\sqrt{V(w)}}
     \le\frac{\sqrt{K_F}\mathcal A(F)}
                   {\sqrt{\chi_{\mathrm{eff}}(w)}}
          +\mathcal A(r).}
 \tag{OP20}
\]
The normalization pays the actual low-frequency susceptibility,
not a volume bound or an unspecified critical exponent.

There is a sharper magnetic-response identity:
\[
 |\operatorname{Cov}((HF)_w,S_w)|
   =|\mathcal E(F_w,S_w)|
   \le\mathcal A(F)\|w\|_2^2 .
 \tag{OP21}
\]
Indeed OP10 reduces the left side to a sum bounded by
\(\sum_i|w_i|\delta_iF_w\), and Young's inequality finishes.
Consequently
\[
 \left|\frac{\operatorname{Cov}(A_w,S_w)}{V(w)}-c\right|
   \le\frac{\mathcal A(F)}{\chi_{\mathrm{eff}}(w)}
            +\mathcal A(r).
 \tag{OP22}
\]

## 3. A block score costs its volume, without a relaxation estimate

Let \(B_r=\{x:|x|_\infty\le r\}\), \(r\) a nonnegative integer, and
let \(T_B=E_\nu[\cdot\mid s_{B^c}]\). If \(A\) is bounded, supported
in \(B_r\), and \(\|A\|_\infty\le M\), put
\[
 N^{(r)}=A-T_{B_r}A,\qquad
 N_x^{(r)}=A_x-T_{B_r+x}A_x .
 \tag{OP23}
\]
The record \(A\) need not be odd for the following contact bound.

**Theorem OP-B.** Under OP2, there is a constant
\(C_{\lambda,J_\lambda}<\infty\), independent of \(r,A\) and the
long-distance correlations of the Gibbs law, such that
\[
 \boxed{\sum_y
       |\operatorname{Cov}_\nu(N^{(r)},N_y^{(r)})|
       \le C_{\lambda,J_\lambda}M^2(1+r)^3,}
 \qquad
 \|N_w^{(r)}\|_2
       \le C_{\lambda,J_\lambda}M(1+r)^{3/2}\|w\|_2 .
 \tag{OP24}
\]
There is no association or Dobrushin-smallness assumption in this
theorem. In particular, the bound remains useful at a critical
point with divergent susceptibility.

### 3.1 Boundary sensitivity and proof of the contact row

If \(i\notin B\), interpolation between the two conditional
Hamiltonians with the exterior spin \(s_i\) flipped gives
\[
 \delta_i(T_BA)
  \le2M\sum_{\substack{S\ni i\\S\cap B\ne\varnothing}}
                    \|\Phi_S\|_\infty
  \le2M\sum_{j\in B}k_{ij}.
 \tag{OP25}
\]
For \(i\in B\) the oscillation is zero. To justify the constant,
the change in the conditional Hamiltonian has norm at most twice
the displayed interaction sum. Differentiating its bounded
expectation gives a covariance, bounded by the product of the
two oscillations divided by four. The stated constant is a safe
upper bound. No covariance-decay estimate is used in this step.

For \(|y|_\infty\le3r+2\), use
\(|N^{(r)}|\le2M\). These \(O((1+r)^3)\) terms contribute at most
\(C M^2(1+r)^3\).

For \(|y|_\infty>3r+2\), the record \(A_y\) is measurable outside
\(B_r\), while \(T_{B_r}N^{(r)}=0\). Thus
\[
 \operatorname{Cov}(N^{(r)},N_y^{(r)})
   =-E_\nu[N^{(r)}T_{B_r+y}A_y]
   =-E_\nu\!\left[
       N^{(r)}(I-T_{B_r})T_{B_r+y}A_y\right].
 \tag{OP26}
\]
For every bounded \(F\),
\(\|(I-T_B)F\|_\infty\le2\sum_{i\in B}\delta_iF\).
OP25 therefore yields
\[
 |\operatorname{Cov}(N^{(r)},N_y^{(r)})|
  \le C M^2\sum_{\substack{i\in B_r\\j\in B_r+y}}k_{ij}.
 \tag{OP27}
\]
The translation-invariant kernel in OP14 obeys
\(\sum_{|z|_\infty>r}k_{0z}\le J_\lambda e^{-\lambda r}\).
Counting how many translates contain each \(j\) gives
\[
 \sum_{|y|_\infty>3r+2}
     \sum_{\substack{i\in B_r\\j\in B_r+y}}k_{ij}
    \le |B_r|^2J_\lambda e^{-\lambda r}
    \le C_{\lambda,J_\lambda}(1+r)^3 .
 \tag{OP28}
\]
Together these estimates prove the covariance row in OP24.
Convolution of its absolute values with \(w\) proves the variance
bound. Notice the separation of mechanisms: conditional
orthogonality pays far-separated blocks; interaction locality pays
the remaining dependence on their exterior spins.

For a positive macroscopic source this becomes
\[
 \frac{\|N_w^{(r)}\|_2}{\sqrt{V(w)}}
   \le\frac{C_{\lambda,J_\lambda}M(1+r)^{3/2}}
                   {\sqrt{\chi_{\mathrm{eff}}(w)}} .
 \tag{OP29}
\]
This is stronger than bounding a conditional Poisson inverse by its
worst spectral gap, as the next comparison makes explicit.

### 3.2 The conditional Poisson problem and an explicit gap bound

Fix a finite block \(B\) and exterior configuration \(\eta\).
The conditional finite-state law is \(\pi_B^\eta\); its single-site
operator is \(H_B^\eta=\sum_{i\in B}(I-E_i^\eta)\).
Every single-site conditional probability is strictly positive.
Consequently \(H_B^\eta\) is invertible on the mean-zero subspace,
and
\[
 H_B^\eta F
      =U-\pi_B^\eta U,\qquad \pi_B^\eta F=0,
 \qquad
 \inf_F\pi_B^\eta[(U-H_B^\eta F)^2]
      =(\pi_B^\eta U)^2.
 \tag{OP30}
\]
The minimizer is the finite conditional Poisson solution. The last
identity is just the orthogonal decomposition into constants and
the mean-zero range. It explains the role of the boundary
predictor: after all interior Poisson correctors have been removed,
the exact residual is \(\pi_B^\eta U\).

There is a rough but fully explicit uniform conditional gap.
Set
\[
 J_0=\sup_i\sum_{S\ni i}\|\Phi_S\|_\infty,\qquad
 p_0=(1+e^{2J_0})^{-1}.
 \tag{OP31}
\]
For every exterior \(\eta\), the conditional probabilities lie
between \(p_0\) and \(1-p_0\), and
\(\max\pi_B^\eta/\min\pi_B^\eta\le e^{2|B|J_0}\). Comparison with
the independent fair-sign heatbath form, whose gap is one, yields
\[
 \operatorname{Var}_{\pi_B^\eta}F
   \le\gamma_B^{-1}
      \sum_{i\in B}\pi_B^\eta[(P_iF)^2],
 \qquad
 \gamma_B=4p_0(1-p_0)e^{-2|B|J_0}.
 \tag{OP32}
\]
For completeness, if \(r_{\min},r_{\max}\) are the minimum and
maximum density relative to fair signs, then
\[
 \mathcal E_{\pi_B^\eta}(F,F)
  \ge4p_0(1-p_0)r_{\min}\mathcal E_{\rm fair}(F,F),
 \qquad
 \operatorname{Var}_{\pi_B^\eta}F
  \le r_{\max}\operatorname{Var}_{\rm fair}F.
 \tag{OP33}
\]
Their ratio proves OP32.

Conditional Cauchy--Schwarz, OP32 and the fact that a site belongs
to exactly \(|B_r|\) translates of \(B_r\) imply
\[
 \boxed{\mathfrak P(N_w^{(r)})
       \le M^2|B_r|\gamma_{B_r}^{-1}\|w\|_2^2.}
 \tag{OP34}
\]
Indeed
\[
 |E_\nu[N_x^{(r)}F]|
  \le M\gamma_{B_r}^{-1/2}
        \left(\sum_{i\in B_r+x}E_\nu[(P_iF)^2]\right)^{1/2}.
\]
Sum with \(|w_x|\) and apply Cauchy--Schwarz in \(x\); optimizing
OP12 gives OP34. This proves finite specific Poisson energy for
each fixed block score. Its exponential block-size cost is real
for this crude argument. OP24 obtains the polynomial static
contact budget directly and needs no estimate of a critical
relaxation time.

## 4. A finite-block scalar test with automatic coefficient selection

Assume that \(A\) is odd and bounded with exponentially summable
oscillations. Let \(A^{[r]}\) be its auxiliary average over
independent fair signs outside \(B_{\lfloor r/2\rfloor}\).
This operation defines a local record; it does not change the
physical probability law. It preserves oddness and
\(\|A^{[r]}\|_\infty\le\|A\|_\infty\). Put
\[
 \epsilon_r=\mathcal A(A-A^{[r]}),\qquad
 Q_{r,c}=T_{B_r}(A^{[r]}-cs_0),\qquad
 d_r(c)=\mathcal A(Q_{r,c}).
 \tag{OP35}
\]
The elementary fair-average truncation bound gives
\[
 \epsilon_r
 \le(2|B_{\lfloor r/2\rfloor}|+1)
        \sum_{i\notin B_{\lfloor r/2\rfloor}}\delta_iA
 \le C_A(1+r)^3e^{-\lambda_A r/2}
\]
when \(\sum_i e^{\lambda_A|i|_\infty}\delta_iA<\infty\).
The same device is recorded in session 9's
[quasilocal-odd-matching.md](https://github.com/TheorySwampland/ising-model-cache/blob/add195702d91f7dae77a9241d1560ee972a30d28/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/quasilocal-odd-matching.md),
QM10. That note's magnetic projection is under the original
Ising law; no projection theorem from it is transferred to
\(\nu_g\) here.

There is the exact identity
\[
 A-cs_0
  =(A-A^{[r]})
   +(I-T_{B_r})(A^{[r]}-cs_0)+Q_{r,c}.
 \tag{OP36}
\]
The middle term has OP24's contact estimate. The first and last
terms are odd and satisfy OP5. Consequently
\[
 \boxed{\frac{\|A_w-cS_w\|_2}{\sqrt{V(w)}}
   \le\epsilon_r+d_r(c)
     +\frac{C_{\lambda,J_\lambda}
                  (\|A\|_\infty+|c|)(1+r)^{3/2}}
                  {\sqrt{\chi_{\mathrm{eff}}(w)}} ,
       \qquad w\ge0.}
 \tag{OP37}
\]
This proves a quantitative projection criterion in terms of
finite conditional distributions and the actual source
susceptibility.

### 4.1 The coefficient need not be supplied in advance

**Theorem OP-P.** Suppose there are radii \(r_n\to\infty\) and real
numbers \(c_n\) such that
\[
 e_n:=\epsilon_{r_n}+d_{r_n}(c_n)\longrightarrow0.
 \tag{OP38}
\]
Suppose also that some positive source family has
\(\chi_{\mathrm{eff}}(w_R)\to\infty\). Then the coefficients
converge automatically to a unique number \(c_A\), and
\[
 |c_n-c_m|\le e_n+e_m,\qquad
 |c_n-c_A|\le e_n,\qquad |c_A|\le\mathcal A(A).
 \tag{OP39}
\]
No a priori boundedness of the sequence is needed. For every
positive source \(w\),
\[
 \frac{\|A_w-c_AS_w\|_2}{\sqrt{V(w)}}
 \le2e_n+
   \frac{C_{\lambda,J_\lambda}
        (\|A\|_\infty+\sup_m|c_m|)(1+r_n)^{3/2}}
        {\sqrt{\chi_{\mathrm{eff}}(w)}} .
 \tag{OP40}
\]

To prove OP39, subtract the two exact decompositions OP36, apply
OP37 at fixed \(n,m\), and let the source radius tend to infinity.
The two contact terms vanish; division by \(\sqrt{V(w_R)}\)
leaves \(|c_n-c_m|\le e_n+e_m\). This proves convergence and the
first two bounds. OP5 bounds
\(\|A_{w_R}\|_2/\sqrt{V(w_R)}\) by \(\mathcal A(A)\); first let
the source radius grow and then \(n\to\infty\) to get the third.
Adding \(|c_n-c_A|\) to OP37 proves OP40. Uniqueness follows
because a nonzero multiple of \(S_w\) cannot have vanishing
relative \(L^2\) norm.

For the actual fixed-\(g\) model, OP7 turns the simultaneous
block/source condition into
\[
 \boxed{e_{r(R)}\longrightarrow0,\qquad r(R)^3=o(R).}
 \tag{OP41}
\]
For example, if a certified defect is \(O(r^{-\zeta})\),
\(\zeta>0\), choose \(r\) of order \(R^{1/(3+2\zeta)}\). OP40
then gives relative \(L^2\) error
\(O(R^{-\zeta/(3+2\zeta)})\). A merely qualitative sequence of
certificates still proves convergence on **all real source
scales**: first fix its index, take the source scale to infinity,
and then take the index to infinity. No subsequence of lattice
spacings is needed for that argument.

### 4.2 A finite halo and an explicit linear program

The boundary predictor in OP35 is an infinite-exterior function,
but it has a finite, quantitatively controlled approximation.
For \(L\ge2r+2\), retain only interactions with \(S\subset B_L\)
in the conditional Hamiltonian on \(B_r\), and define
\[
 \widehat Q_{r,L,c}(\eta)
  =\pi_{B_r}^{\,\eta,\ {\rm cut}\ L}(A^{[r]}-cs_0),
 \qquad
       \eta\in\{-1,1\}^{B_L\setminus B_r}.
 \tag{OP42}
\]
This is a finite partition-function ratio and is affine in \(c\).
For \(|c|\le C_0\), put \(M_0=\|A\|_\infty+C_0\). The omitted
conditional Hamiltonian has norm at most
\[
 \sum_{\substack{S\cap B_r\ne\varnothing\\S\not\subset B_L}}
             \|\Phi_S\|_\infty
       \le |B_r|J_\lambda e^{-\lambda(L-r)} .
 \tag{OP43}
\]
Interpolation of bounded expectations therefore bounds
\(\|Q_{r,c}-\widehat Q_{r,L,c}\|_\infty\) by
\(C M_0|B_r|J_\lambda e^{-\lambda(L-r)}\).
For the exterior oscillations, use OP25 and sum \(i\notin B_L\).
Inside the halo, convert the preceding uniform error into at
most \(|B_L|\) coordinate oscillations. Thus
\[
 \boxed{\mathcal A(Q_{r,c}-\widehat Q_{r,L,c})
   \le C_{\lambda,J_\lambda}M_0|B_r|(1+L)^3
                    e^{-\lambda(L-r)}.}
 \tag{OP44}
\]
This argument keeps the complete interaction and uses only its
controlled tail. With \(L=2r+2\), the right side is
\(O(M_0(1+r)^6e^{-\lambda r})\).

The finite quantity \(\mathcal A(\widehat Q_{r,L,c})\) can be
minimized by a linear program. Its variables are \(c\) and
\(t_i\), \(i\in B_L\setminus B_r\):
\[
 \begin{gathered}
  \text{minimize }\sum_i t_i,\qquad
  -C_0\le c\le C_0,\quad t_i\ge0,\\
  t_i\ge\pm\frac12\left[
    \widehat Q_{r,L,c}(\eta^{i,+})
       -\widehat Q_{r,L,c}(\eta^{i,-})\right]
       \quad\hbox{for every }i,\eta .
 \end{gathered}
 \tag{OP45}
\]
Every constraint is affine in \(c\). At the optimum the sum of
the \(t_i\)'s is exactly the sum of the coordinate half-oscillations.
If \(\widehat d_{r,L}\) is a certified upper bound furnished by
a feasible solution, then
\[
 e_r\le\epsilon_r+\widehat d_{r,L}
       +C_{\lambda,J_\lambda}M_0|B_r|(1+L)^3
                       e^{-\lambda(L-r)} .
 \tag{OP46}
\]
Hence the finite optimization, together with the explicit halo
error, is a sufficient scalar-projection certificate.

This is a finite variational characterization, not an efficiency
claim. It enumerates exponentially many spin configurations.
The retained interaction coefficients must themselves be supplied
with error bounds, for example by the convergent connected-record
construction. A numerical assertion at \(\beta_c(g)\) also needs a
certified enclosure of that parameter. **No such numerical
certificate, and no decay of OP45's optimum for \(A=m_0\), has
been established in this note.**

### 4.3 Exact examples and a non-deletion obstruction

The exact one-site conditional mean is already in the spin class.
For every \(B\ni0\), the tower property gives
\[
 T_B(q_0-s_0)=0,\qquad q_0=E_0s_0 .
 \tag{OP47}
\]
Likewise \(T_BHF=0\) whenever \(B\) contains the support of local
\(F\). Fixed block scores are annihilated by every larger
conditional block. These are examples of solved conditional
predictor tests, not conjectural magnetic projections.

The finite truncations used in OP35 preserve these examples in
the limit. If \(R=A-A^{[r]}\), separating its direct exterior
dependence from conditional-Hamiltonian variation gives
\[
 \mathcal A(T_BR)
       \le\mathcal A(R)+C|B|J_*\|R\|_\infty.
\]
The exponential tails of \(q_0\), \(HF\), or a fixed block score
make this error tend to zero. Thus their respective coefficients
\(1,0,0\) are genuinely certified by the finite-halo scheme.

There is also an exact obstruction to declaring every exterior
predictor small:
\[
 \boxed{\mathcal A(T_Bs_0)\ge1
       \quad\hbox{for every fixed finite }B\ni0,}
 \tag{OP48}
\]
whenever the positive source susceptibility diverges. Indeed
\(s_0-T_Bs_0\) is a contact block score, so its normalized
smeared \(L^2\) norm tends to zero. The normalized norm of
\((T_Bs_0)_w\) therefore tends to one, whereas OP5 bounds it
above by \(\mathcal A(T_Bs_0)\). The same finite-block contact
proof works for any fixed finite \(B\).

In particular, pointwise small boundary magnetization is not
enough for this certificate: many small boundary sensitivities
can retain the entire spin mode. A claimed \(c=0\) certificate
for the spin itself would contradict OP48.

## 5. A complementary Poisson-energy test and its magnetic obstruction

The block criterion has a strong uniform boundary norm. There is
also a law-weighted sufficient test, expressed directly in
the Poisson energy of the residual. Let
\(U_w=A_w-cS_w\). OP11 and OP13 imply
\[
 \boxed{\frac{\operatorname{Var}_\nu U_w}{V(w)}
 \le(\mathcal A(A)+|c|)
       \left\{\frac{\mathfrak P(U_w)}
         {\|w\|_2^2\chi_{\mathrm{eff}}(w)^2}\right\}^{1/2}.}
 \tag{OP49}
\]
Thus
\(\mathfrak P(U_w)=o(\|w\|_2^2\chi_{\mathrm{eff}}(w)^2)\)
is sufficient for relative \(L^2\) field nullity. A uniformly
bounded specific Poisson energy
\(\mathfrak P(U_w)/\|w\|_2^2\) yields normalized \(L^2\) error
of order \(\chi_{\mathrm{eff}}(w)^{-1/2}\).

This is a criterion, not an assertion that the nonlinear quartic
residual has the required Poisson energy. OP34 verifies finite
specific energy for fixed block scores; OP13 does the same for
generator images. The direct block theorem has a better
block-size dependence than that particular inverse-gap bound.

### 5.1 Exact finite-dimensional minimization

For any strictly positive, spin-flip-symmetric law \(\pi\) on a
finite torus, let \(H_\pi\) be its heatbath operator. On odd
functions it is positive definite, and
\[
 \mathfrak P_\pi(U)=\langle U,H_\pi^{-1}U\rangle_\pi .
 \tag{OP50}
\]
Fix a source \(w\) with \(S_w\ne0\). The three finite quantities
\[
 P_{AA}=\langle A_w,H_\pi^{-1}A_w\rangle_\pi,\quad
 P_{AS}=\langle A_w,H_\pi^{-1}S_w\rangle_\pi,\quad
 P_{SS}=\langle S_w,H_\pi^{-1}S_w\rangle_\pi
 \tag{OP51}
\]
determine the exact best scalar in this metric:
\[
 c_\pi^{\rm P}=\frac{P_{AS}}{P_{SS}},\qquad
 \inf_c\mathfrak P_\pi(A_w-cS_w)
      =P_{AA}-\frac{P_{AS}^2}{P_{SS}}\ge0 .
 \tag{OP52}
\]
This is a finite Gram-matrix Schur complement. The matrix and
right-hand sides are determined by the finite actual sign law;
one can compute them by a linear solve without sampling a
long heatbath trajectory. It is not generally the same scalar as
\(\operatorname{Cov}(A_w,S_w)/V(w)\).

Small OP52 relative to
\(\|w\|_2^2\chi_{\mathrm{eff}}(w)^2\), with bounded selected
coefficients, gives a small static field error by OP49. To
obtain one fixed scalar on all macroscopic scales, coefficient
convergence must also be established; boundedness alone only
permits subsequence selection. Theorem OP-P supplies such
convergence for its stronger block certificate.

A finite periodic computation alone cannot certify an
infinite-volume bound. One needs bounds uniform in the ambient
torus before taking its thermodynamic limit. This passage is
direct for a certified bound: the inequality
\[
 |E_\pi[UF]|\le K^{1/2}\mathcal E_\pi(F,F)^{1/2}
\]
passes to every local test \(F\) along the actual-law limit;
then the supremum OP12 gives \(\mathfrak P_\nu(U)\le K\).
Quasilocal records are handled by the paid uniform tails. For
the actual critical quartic family, the uniqueness and moment
passage already in the boundary-capture note identify that
thermodynamic limit. No such uniform Poisson estimate for
\(m_0-cs_0\) is proved here.

### 5.2 A surviving spin mode has a forced energy cost

Testing OP12 with \(tS_w\), rather than \(tU_w\), gives
\[
 \mathfrak P(U)\ge
   \frac{\operatorname{Cov}(U,S_w)^2}
                   {\mathcal E(S_w,S_w)},\qquad
 \mathcal E(S_w,S_w)
      =\sum_iw_i^2E_\nu(1-q_i^2)\le\|w\|_2^2 .
 \tag{OP53}
\]
In particular,
\[
 \boxed{\mathfrak P(S_w)
       \ge\|w\|_2^2\chi_{\mathrm{eff}}(w)^2.}
 \tag{OP54}
\]
The same conclusion holds for the finite law. This lower bound
explains the square of susceptibility in OP49: a magnetic
component cannot be assigned uniformly bounded specific
Poisson energy.

For example, if a translated corrector satisfies
\((HF)_w=S_w\) exactly, OP11, OP13 and OP54 force
\[
 \mathcal A(F)\ge\chi_{\mathrm{eff}}(w).
 \qquad
 \operatorname{gap}(H_\pi)
       \le\frac{1}{\chi_{\mathrm{eff},\pi}(w)} .
 \tag{OP55}
\]
The gap inequality follows separately from the Rayleigh quotient
of \(S_w\). These are quantitative obstructions to obtaining a
uniformly cheap magnetic inverse by simply solving larger
finite Poisson equations.

There is also a static version. For every fixed local odd \(F\),
diverging source susceptibility and OP16 imply
\[
 \boxed{\mathcal A(s_0-HF)\ge1.}
 \tag{OP56}
\]
Otherwise OP5 would contradict the fact that \(S_w-(HF)_w\)
has normalized \(L^2\) norm tending to one.

The finite Poisson scalar becomes insensitive to a fixed local
generator correction at the magnetic scale:
\[
 c_\pi^{\rm P}(A+HF)-c_\pi^{\rm P}(A)
   =\frac{\operatorname{Cov}_\pi(F_w,S_w)}{P_{SS}},
 \qquad
 \left|c_\pi^{\rm P}(A+HF)-c_\pi^{\rm P}(A)\right|
       \le\frac{\mathcal A(F)}
                         {\chi_{\mathrm{eff},\pi}(w)} .
 \tag{OP57}
\]
Here the inequality uses association and OP5 for \(\pi\).
The identity follows by canceling \(H_\pi\) with its inverse;
OP54 and
\(|\operatorname{Cov}(F_w,S_w)|\le\mathcal A(F)V(w)\)
give the bound. Thus the finite optimization has an explicit
stability estimate under the exact local null directions.

The Poisson/Dirichlet dual viewpoint is classical; see
[Kipnis--Varadhan, Theorem 3.1, condition (3.7)](https://www.numdam.org/article/AST_1985__132__65_0.pdf).
Every static identity needed here was derived above. In
particular, their temporal central limit theorem is not an
input to OP49--OP57.

## 6. Conditional fixed-\(g\) physical/sign field equivalence

The preceding theorems apply to \(A=m_0\), because its complete
quasilocal construction supplies the oscillation assumptions.
Suppose, additionally, that the certificates OP38 converge for
this record. Then Theorem OP-P constructs a unique scalar
\(c_g\). Its first-order value is already constrained:
\[
 \boxed{\left|c_g-
      \left(1+\frac{12\beta_c(g)-3}{16g}\right)\right|
                 \le Cg^{-2}.}
 \tag{OP58}
\]

To prove this, QT12 gives
\[
 m_x=z_gs_x-\frac{\beta_c(g)}{8g}(\mathsf Ls)_x+r_x,
 \qquad
 z_g=1+\frac{12\beta_c(g)-3}{16g},\quad
 \mathsf L=6I-\operatorname{Adj},\quad
 \mathcal A(r_0)\le Cg^{-2}.
\]
For \(w_R(x)=f(x/R)\), \(f\ge0\) smooth Schwartz, summation by
parts bounds the Laplacian term deterministically by
\(C_fg^{-1}R\). OP7 and \(\|w_R\|_2^2\asymp R^3\) give
\(\sqrt{V(w_R)}\ge c_{g,f}R^2\), so this term vanishes at
the relative normalization. OP5 bounds the complete
remainder by \(Cg^{-2}\sqrt{V(w_R)}\). Compare with the
assumed scalar limit and let \(R\to\infty\) to get OP58.
In particular \(c_g>0\) for sufficiently large \(g\).

This argument does not discard the nonlinear remainder.
It only says where a scalar supplied by a successful
certificate must lie. The actual value can contain a
nonzero magnetic contribution from higher odd Walsh
records, as FH30--FH36 already demonstrate.

### 6.1 Common actual-sign normalization and all Schwartz moments

Choose \(f_0\ge0\) compact smooth, at least one on
\([-2,2]^3\), and use
\[
 v_{g,R}=E_{\nu_g}\left(\sum_xf_0(x/R)s_x\right)^2,\qquad
 \Psi_R^A(f)=v_{g,R}^{-1/2}\sum_xf(x/R)A_x .
\]
For a Schwartz function \(f\), let
\[
 P(f)=\sum_{z\in\mathbb Z^3}
          \sup_{u\in z+[0,1]^3}|f(u)|.
\]
Association, translation invariance and the nonnegative
covariance of the signs compare the variance of each
macroscopic unit-cube sum with \(v_{g,R}\). Applying OP5--OP6
cube by cube yields
\[
 \|\Psi_R^A(f)\|_p
       \le C_g\sqrt p\,\mathcal A(A)P(f),
 \qquad p\ge2,\quad R\ge1 .
 \tag{OP59}
\]
For the physical field, the analogous estimate follows
from the physical GHS moment bound and QT19. The function
\(P\) is a continuous Schwartz seminorm. None of these
uniform moment estimates assumes a scaling limit.

For each fixed \(f\), OP36--OP40 prove
\(\|\Psi_R^{m-c_gs}(f)\|_2\to0\). For signed \(f\), use
the positive envelope \(|f|\) for the \(\mathcal A\)-controlled
terms and the signed-weight version of OP24 for the block
score. The cube estimate just used pays every envelope
by the common variance \(v_{g,R}\). At a fixed certificate
radius, the block contact term tends to zero because
\(v_{g,R}\ge b_{g,f_0}R^4\); then take the certificate error to
zero. OP59 supplies arbitrarily high uniformly bounded
moments, so interpolation upgrades convergence to every
fixed \(L^p\). Hölder's inequality gives all mixed Schwartz
moment comparisons.

### 6.2 Full-field convergence on the original coupling

Let \(e_\ell\), \(\ell\in\mathbb N^3\), be the Hermite basis and
use the Hilbert norms from the preceding full-field notes:
\[
 \|T\|_{\mathscr H_{-s}}^2
    =\sum_\ell(1+|\ell|)^{-2s}|T(e_\ell)|^2 .
\]
Their elementary estimate \(P(e_\ell)\le C(1+|\ell|)^3\)
and the \(O((n+1)^2)\) multiplicity at level \(n\) make the
sum of the OP59 squared bounds finite for \(s=5\).
For \(p\ge2\), Minkowski in \(L^{p/2}\), coordinatewise
convergence and dominated summation give
\[
 \boxed{
 \left\|v_{g,R}^{-1/2}
       \sum_x(m_x-c_gs_x)\delta_{x/R}
       \right\|_{L^p(\mathscr H_{-5})}
       \longrightarrow0
       \quad(1\le p<\infty).}
 \tag{OP60}
\]
For smaller \(p\), use the \(p=2\) conclusion. The
distributions and Hermite expansions agree in \(\mathcal S'\)
by the continuous Schwartz moment bounds. Since \(m\)
is a function of the actual signs, this is convergence on
the original common probability space; no new coupling
or finite-dimensional law selection is involved.

The conditional physical noise is already a contact field.
QT21--QT22, or the differentiated conditional amplitude
expansion used in FH, gives at every fixed \(g\) and moment
order \(p\)
\[
 \left\|\sum_xw_x(\phi_x-m_x)\right\|_p
       \le C_{g,p}\|w\|_2 .
\]
Thus its normalized scalar error is \(O_{g,p,f}(R^{-1/2})\)
using OP7; the same uniform Hermite domination handles
the full field. Under the certificate hypothesis,
\[
 \boxed{
 \left\|v_{g,R}^{-1/2}
       \sum_x(\phi_x-c_gs_x)\delta_{x/R}
       \right\|_{L^p(\mathscr H_{-5})}
       \longrightarrow0
       \quad(1\le p<\infty).}
 \tag{OP61}
\]
Uniform \(\mathscr H_{-5}\) moments give tightness in
\(\mathscr H_{-6}\), hence in \(\mathcal S'\). Every
subsequential field law of the physical model is therefore
the corresponding law of \(c_g\) times its own sign field,
with all mixed Schwartz moments. This statement is
conditional only on OP38 beyond the explicitly paid
fixed-\(g\) inputs.

At a fixed-power normalization
\(cR^{\Delta-3}\sum_x(\cdot)_x\delta_{x/R}\), multiply
OP61 by the deterministic factor
\(d_R=cR^{\Delta-3}\sqrt{v_{g,R}}\). The same
Paley--Zygmund argument as FP-L/FP-H in
[fixed-profile-field-limit.md](fixed-profile-field-limit.md)
shows that tightness of either the physical or sign family
forces \(d_R\) to be bounded: the reference bump has
normalized second moment bounded below and fourth
moment bounded above. Therefore, under the certificate
hypothesis, convergence in law of either fixed-power
family transfers to the other, after the scalar \(c_g\),
with all mixed Schwartz moments. This conclusion does
not impose a separate moment-convergence premise.

## 7. Relation to concurrent observable work and the remaining step

The contemporaneous session 8
[heatbath-observable-quotient.md](https://github.com/TheorySwampland/ising-model-cache/blob/3834f4e5dcebec5918a7cbb658a7b5bc925a9268/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/heatbath-observable-quotient.md)
was read through HO21 during this batch. HO7--HO13 already
give a broader nonlinear-source and sub-Gaussian estimate
for fields \(B_x(s)(s_x-q_x(s))\), with \(B_x\) independent
of \(s_x\) and explicit row/column oscillation budgets.
Since \(P_iF=(s_i-q_i)D_iF\), local generator images are
included in that exact null family. Section 2 supplies the
Dirichlet formulation and susceptibility bookkeeping
needed here; it is not a claim of a separate discovery of
those contact directions. That note also makes clear that
this linear null class is not an algebra ideal.

The additions here are the polynomial-in-volume block
score estimate OP24, its exact conditional Poisson
interpretation, automatic scalar selection OP39, the
finite-halo linear program OP45--OP46, and the
susceptibility-squared magnetic cost OP54. The uniform
boundary certificate is stronger than merely declaring
that a projection should exist. It has exact solved
examples, a finite error-controlled optimization, a
quantitative macroscopic window, and explicit
obstructions to false certificates.

There is also a solved conversion for a separate proxy
family in this unit's
[reflection-positive-pair-family.md](reflection-positive-pair-family.md),
RP35--RP37: its Gaussian-mixture physical field is an
explicit resolvent smoothing of a **latent retained Ising
label**, plus independent contact Gaussian noise. That
label is not the sitewise sign of the Gaussian physical
field. The linear resolvent identity pays its physical/
retained-label conversion at fixed coupling. It does
not prove the nonlinear certificate for the actual
quartic conditional mean.

For the model OP1, the precise remaining tasks are now:

- Prove convergence of the finite-block residual
  \(d_r(c_r)\), with the complete interaction retained,
  or establish the alternative uniform Poisson-energy
  condition OP49 with a common scalar.
- If that succeeds, compare the **actual critical sign
  marginal** with the original nearest-neighbor critical
  Ising model. OP61 by itself does not solve that separate
  interaction/universality problem.
- Establish the required nonzero homogeneous continuum
  field and its full conformal properties. None is
  supplied by the contact quotient or a finite spectral
  computation.

No large-Walsh-degree deletion, critical spectral-gap
assumption, or replacement of \(\nu_g\) by the original
Ising law is made. The complete target proposition
remains open.

## Sources and provenance

- The unit's complete [ENTRY.md](../ENTRY.md) was reread on
  resumption. The model-specific inputs are the existing
  local-action, source-matching, quartic-transfer,
  boundary-capture and fixed-hardening notes linked above.
- H. Duminil-Copin and R. Panis,
  [New lower bounds for the (near) critical Ising and
  \(\varphi^4\) models' two-point functions](https://arxiv.org/html/2404.05700v2),
  equation (1.7), supplies the fixed-model \(r^{-2}\)
  critical lower bound used in OP7. An unproved
  exponent or a uniform-in-\(g\) version is not used.
- C. Kipnis and S. R. S. Varadhan,
  [Central limit theorems for additive functionals of
  reversible Markov chains and applications](https://www.numdam.org/article/AST_1985__132__65_0.pdf),
  Astérisque 132 (1985), 65--70, Theorem 3.1 and (3.7),
  is primary background for the Dirichlet-dual viewpoint.
  The present estimates are proved directly and do not
  invoke its temporal limit theorem.
- Session 9's quasilocal-odd-matching note was read at
  commit add195702d91f7dae77a9241d1560ee972a30d28;
  its source-law restriction is retained. Session 8's
  heatbath-observable-quotient note was read at commit
  3834f4e5dcebec5918a7cbb658a7b5bc925a9268; the
  overlapping one-site contact results are credited
  in Section 7.

The derivations above supply a finite certificate formulation;
no numerical certificate for the quartic projection is claimed.



