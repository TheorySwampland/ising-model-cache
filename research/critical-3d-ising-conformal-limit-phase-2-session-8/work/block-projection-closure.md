# Static null observables can require growing heatbath correctors

**Date:** 2026-10-28 (America/Los_Angeles). **Status:** author derivation; no independent audit,
numerical certification, or novelty claim.

This note investigates a possible obstruction to closing the fixed-strength
quartic observable problem by uniformly cheap Poisson correctors. It proves
an obstruction under the **actual critical quartic sign marginal**, and also
under the original nearest-neighbor Ising law. A fixed nearest-neighbor
spin difference is null in the static scaling field, but its specific
heatbath Poisson energy grows at least as a positive constant times
\(R^{2/3}\). Consequently it has no exact translation-covariant corrector
with finite summed coordinate oscillation.

The proof also improves the available fixed-\(g\), positive-source sign
susceptibility lower bound from \(R\) to \(R^{4/3}\), by applying the
previous susceptibility interpolation to the physical quartic model
before using the established physical/sign variance comparison.

These results do **not** prove that the conditional predictor certificate
for \(m_0-c_gs_0\) fails, or that its scalar projection exists. The
counterexample is a spatial vector. The actual conditional mean is a
cubic scalar, and its explicitly known spatial correction is second
order. The conclusion is that uniformly bounded specific Poisson energy
cannot characterize the whole static null space; spatial divergences
must remain a separately controlled class.

## 1. Model and inherited inputs

Fix a sufficiently large finite \(g\), set \(\beta_g=\beta_c(g)\), and
use the infinite-volume critical free law
\[
 d\mu_g(\phi)\ \propto\
 \exp\left\{\beta_g\sum_{\langle xy\rangle}\phi_x\phi_y
             -g\sum_x(\phi_x^2-1)^2\right\}\,d\phi .
 \tag{PC1}
\]
Let \(s_x=\operatorname{sign}\phi_x\), and write \(\nu_g\) for its actual
sign marginal. In particular, none of the generated sign interactions
are discarded or replaced by nearest-neighbor couplings.

We use the following prior results.

* [Observable projection by heatbath energy and finite conditional
  blocks](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/observable-projection-energy.md)
  (OP) defines the rate-one heatbath Dirichlet form, the Poisson
  variational energy, and the block certificate. Its complete
  interaction and non-nullness assumptions hold for \(\nu_g\).
* [Quartic transfer](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/quartic-transfer.md),
  QT4 and QT19, gives, for every finitely supported \(w\geq0\),
  \[
   c_g\operatorname{Var}_{\nu_g} S_w
   \leq \operatorname{Var}_{\mu_g} X_w
   \leq C_g\operatorname{Var}_{\nu_g} S_w,\qquad
   S_w=\sum_xw_xs_x,\quad X_w=\sum_xw_x\phi_x .
   \tag{PC2}
  \]
  The constants are independent of the support and scale of \(w\).
* The physical critical state is unique and extremal, as used in
  [quartic boundary capture](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/quartic-boundary-capture.md).
  The primary input is [Gunaratnam--Panagiotis--Panis--Severo,
  Theorems 1.2 and 1.3](https://arxiv.org/html/2211.00319v2).
  Its uniqueness implies tail triviality. In particular the bounded
  sign covariance satisfies
  \[
   G_g(x):=\nu_g(s_0s_x)\longrightarrow0\quad (|x|\longrightarrow\infty).
   \tag{PC3}
  \]
  To see the last implication directly, condition \(s_0\) on all
  physical spins outside a box. Reverse martingale convergence and
  tail triviality give convergence to zero in \(L^1(\mu_g)\). For every
  \(x\) outside that box, \(|\mu_g(s_0s_x)|\) is bounded by this same
  \(L^1\) norm.

The sign law is translation invariant, cubic symmetric, globally
spin-flip symmetric, and associated. All constants below may depend on
this fixed \(g\). No uniformity as \(g\to\infty\) is asserted.

## 2. A stronger actual-sign susceptibility lower bound

Let
\[
 C_g(x)=\mu_g(\phi_0\phi_x),\qquad
 q_g(k)=C_g(ke_1),\qquad
 \chi^\phi_N=\sum_{|x|_\infty\leq N}C_g(x).
\]
The primary input is
[Duminil-Copin--Panis, Theorem 1.3, equation (1.6), and footnote 1](https://arxiv.org/html/2404.05700v2).
Their statements cover the quartic model, including the single-site
potential in PC1. At criticality, in dimension three, they give
\[
 \begin{gathered}
 q_g(|x|_1)\leq C_g(x)\leq q_g(|x|_\infty),\qquad
 q_g(k+1)\leq q_g(k),\qquad
 q_g(k)\leq \frac{C_g'}{k+1},\\
 q_g(n)\geq
 \frac{c_g'}{\chi^\phi_{4n}
       +n\sum_{k=0}^{4n}(k+2)q_g(k)}
 \quad\text{for all sufficiently large }n .
 \tag{PC4}
 \end{gathered}
\]
The on-site value \(q_g(0)\) is finite and strictly positive; it is
absorbed in the model-dependent constants.

The following derivation extends the archived Phase 1
[susceptibility interpolation](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md)
to the physical quartic law. It does not apply MMS directly to the
effective multi-spin sign interaction.

Define
\[
 F_N=\sum_{k=0}^N(k+1)^2q_g(k),\qquad
 H_N=\sum_{k=0}^N(k+2)q_g(k).
\]
Counting the \(\ell^1\) and \(\ell^\infty\) shells in PC4 gives
\[
 F_N\asymp_g\chi^\phi_N,\qquad
 \chi^\phi_N\leq C_gN^2,\qquad
 q_g(N)\leq C_g\frac{\chi^\phi_N}{N^3}.
 \tag{PC5}
\]
Monotonicity also gives, for each fixed \(A\geq1\),
\[
 \chi^\phi_{\lfloor AN\rfloor}\leq C_{g,A}\chi^\phi_N.
 \tag{PC6}
\]
Indeed, the part of \(F_{\lfloor AN\rfloor}\) beyond \(N\) is bounded
by \(q_g(N)\sum_{N<k\leq AN}(k+1)^2\), which PC5 controls by a
constant times \(\chi^\phi_N\).

Splitting \(H_N\) at \(r\), the infrared bound controls the first part
by \(C_gr\), and the second by \(C_g\chi^\phi_N/r\). Optimizing \(r\),
or using the direct \(C_gN\) bound when the optimizer exceeds \(N\),
gives
\[
 H_N\leq C_g\sqrt{\chi^\phi_N}.
\]
Put \(Y=\chi^\phi_{4n}\) in PC4. The last estimate and PC5 imply
\[
 c_gn^3\leq Y^2+nY^{3/2}
          \leq C_gnY^{3/2}.
\]
Thus, after changing constants at finitely many small scales,
\[
 \boxed{c_gN^{4/3}\leq\chi^\phi_N\leq C_gN^2.}
 \tag{PC7}
\]

Choose a fixed smooth nonnegative compactly supported function \(f\)
which is invariant under the cubic group and is at least one on
\([-1,1]^3\). Set
\[
 w_R(x)=f(x/R),\qquad
 V_R=\nu_g(S_{w_R}^2),\qquad
 \chi_{\rm eff}(w_R)=V_R/\|w_R\|_2^2.
 \tag{PC8}
\]
The physical variance of a cube sum is comparable to
\(R^3\chi^\phi_{\lfloor R\rfloor}\): write the variance as the
correlation summed against the overlap volume of two cubes and use
PC6. A contained cube and a containing cube then compare the
smooth-source variance to the same quantity. PC2 therefore gives
\[
 V_R\asymp_{g,f}R^3\chi^\phi_{\lfloor R\rfloor},\qquad
 \|w_R\|_2^2\asymp_f R^3,
\]
and in particular
\[
 \boxed{
 c_{g,f}R^{13/3}\leq V_R\leq C_{g,f}R^5,\qquad
 \chi_{\rm eff}(w_R)\geq c_{g,f}R^{4/3}.}
 \tag{PC9}
\]
The lower bound extends to every fixed nonzero nonnegative smooth
Schwartz source: it is bounded below on some macroscopic cube, and
its squared lattice norm is \(O(R^3)\). The compact symmetric choice
in PC8 will be useful for the obstruction.

This is an improvement of OP7 for the actual fixed-\(g\) sign law.
It remains a bound, not a susceptibility exponent or a scaling
asymptotic.

## 3. Linear-spin witnesses for Poisson energy

For this section let \(\nu\) be a translation-invariant, globally
spin-flip-symmetric sign law with non-null conditional probabilities.
Write
\[
 E_iF=\nu(F\mid s_{\mathbb Z^3\setminus\{i\}}),\quad
 H=\sum_i(I-E_i),\quad
 \mathcal E(F,F)=\sum_i\nu[(F-E_iF)^2],
\]
\[
 \mathfrak P(U)
 =\sup_{F\ {\rm local}}
       \{2\nu(UF)-\mathcal E(F,F)\},\qquad
 \kappa=\nu[1-q_0^2]\in(0,1],\quad q_i=E_is_i .
 \tag{PC10}
\]
The supremum is allowed to be infinite. Taking the closure of the
local Dirichlet domain gives the same variational energy.

For a finitely supported real sequence \(v\),
\[
 \mathcal E(S_v,S_v)=\kappa\|v\|_2^2 .
 \tag{PC11}
\]
This follows because \((I-E_i)S_v=v_i(s_i-q_i)\); no spatial mixing
bound or Poincare inequality is used. Optimizing over linear test
functions gives the useful lower bound
\[
 \boxed{
 \mathfrak P(U)\geq
 \frac1\kappa\sum_y \nu(Us_y)^2 .}
 \tag{PC12}
\]
Here \(U\) is centered. For an infinite sum on the right, take increasing
finite sets of coordinates in the variational problem. Equivalently,
for every finitely supported \(v\),
\[
 \mathfrak P(U)\geq
 \frac{\nu(US_v)^2}{\kappa\|v\|_2^2}.
 \tag{PC13}
\]
These are averaged responses under the physical law \(\nu\). They
are not estimates of suprema over arbitrary boundary configurations.

## 4. A spatial Green-function lower bound

Let
\[
 D_j=s_{e_j}-s_0,\qquad
 U_{j,w}=(D_j)_w=\sum_xw_x(s_{x+e_j}-s_x),
 \qquad j=1,2,3 .
 \tag{PC14}
\]
Assume that \(G(x)=\nu(s_0s_x)\to0\) at infinity, and take a
nonnegative finitely supported \(w\). Define
\[
 V(w)=\nu(S_w^2),\qquad
 \mathsf L=6I-\operatorname{Adj},\qquad
 \mathcal G(w)=\langle w,\mathsf L^{-1}w\rangle_{\ell^2}.
 \tag{PC15}
\]
The last expression is the transient lattice Green quadratic form,
well defined for finite \(w\) in dimension three. It is not an
inverse of the spin heatbath generator.

**Proposition.** One has
\[
 \boxed{
 \sum_{j=1}^3\mathfrak P(U_{j,w})
 \geq \frac{V(w)^2}{\kappa\,\mathcal G(w)}.}
 \tag{PC16}
\]

**Proof using finite, explicit witnesses.**
Let \(B_N\) contain the support of \(w\). Solve the finite Dirichlet
problem
\[
 h_N=0\text{ on }B_N^c,\qquad
 \mathsf L h_N=w\text{ on }B_N .
 \tag{PC17}
\]
Since \(w\geq0\), \(h_N\geq0\). Outside \(B_N\), write
\(b_N=-\mathsf Lh_N\geq0\). The support of \(b_N\) is the exterior
nearest-neighbor boundary, and summing \(\mathsf Lh_N\) over the
whole lattice gives
\[
 \sum_yb_N(y)=\sum_xw_x.
 \tag{PC18}
\]
Set \(g_w(y)=\nu(S_ws_y)=\sum_xw_xG(y-x)\), and use the backward
difference \(\partial_j h(y)=h(y-e_j)-h(y)\). Translation invariance
gives
\[
 \nu(U_{j,w}s_y)=\partial_jg_w(y).
\]
The finite-support test \(S_{\partial_jh_N}\) is admissible in PC13.
Discrete summation by parts gives
\[
 \begin{aligned}
 \sum_j\nu(U_{j,w}S_{\partial_jh_N})
 &=\sum_j\langle\partial_jg_w,\partial_jh_N\rangle\\
 &=\langle g_w,\mathsf Lh_N\rangle
  =V(w)-\sum_yb_N(y)g_w(y).
 \end{aligned}
 \tag{PC19}
\]
The final term tends to zero: PC18 bounds its absolute value by
\(\|w\|_1\sup_{\partial_{\rm ext}B_N}|g_w|\), and \(g_w\to0\).
Also
\[
 \sum_j\|\partial_jh_N\|_2^2
 =\langle w,h_N\rangle
 \uparrow \mathcal G(w).
 \tag{PC20}
\]
Apply PC13 separately for each \(j\), and then weighted
Cauchy--Schwarz to the three resulting inequalities. This yields
\[
 \sum_j\mathfrak P(U_{j,w})
 \geq
 \frac{\bigl(V(w)-\sum_yb_N(y)g_w(y)\bigr)^2}
      {\kappa\sum_j\|\partial_jh_N\|_2^2}.
 \tag{PC21}
\]
Let \(N\to\infty\). If a Poisson energy is infinite, the asserted
inequality already holds. Otherwise the preceding finite-witness
argument proves PC16 without presupposing that
\(\partial_jg_w\in\ell^2\). This also justifies the boundary passage
without assigning a Fourier density to the sign covariance. \(\square\)

For a cubic-symmetric \(\nu\) and a cubic-symmetric \(w\), coordinate
permutations preserve the law and the heatbath form. All three
Poisson energies in PC16 are therefore equal:
\[
 \mathfrak P(U_{j,w})
 \geq \frac{V(w)^2}{3\kappa\,\mathcal G(w)}.
 \tag{PC22}
\]

For \(w_R\) in PC8, the purely spatial Green form satisfies
\[
 \mathcal G(w_R)\asymp_f R^5 .
 \tag{PC23}
\]
For completeness, its Fourier representation is
\[
 \mathcal G(w)
 =\int_{[-\pi,\pi]^3}
   \frac{|\widehat w(k)|^2}
        {2\sum_{j=1}^3(1-\cos k_j)}\,\frac{dk}{(2\pi)^3}.
\]
On \(|k|\leq R^{-1}\), use
\(|\widehat w_R|\leq\|w_R\|_1=O(R^3)\), and integrate
the \(O(|k|^{-2})\) singularity. On the complement the denominator
inverse is \(O(R^2)\), and Parseval gives \(O(R^2\|w_R\|_2^2)\).
Both contributions are \(O(R^5)\). The lower bound follows on a
sufficiently small ball of radius \(c_f/R\), where nonnegativity and
compact support give
\(\operatorname{Re}\widehat w_R(k)\geq\frac12\|w_R\|_1\).

## 5. An actual null observable with divergent specific energy

Apply PC22 to the actual quartic sign law. PC3, PC9, and PC23 give,
for each \(j\),
\[
 \boxed{
 \mathfrak P((D_j)_{w_R})\geq c_{g,f}R^{11/3},\qquad
 \frac{\mathfrak P((D_j)_{w_R})}{\|w_R\|_2^2}
       \geq c_{g,f}R^{2/3}\longrightarrow\infty.}
 \tag{PC24}
\]
The same conclusion holds under the original critical
nearest-neighbor Ising free law: use the original Phase 1
susceptibility bound and its infrared covariance decay. The
observable is a genuine fixed local odd function in both laws.

Its static field projection nevertheless vanishes. Indeed
\[
 (D_j)_{w_R}
 =\sum_y\bigl(w_R(y-e_j)-w_R(y)\bigr)s_y .
 \tag{PC25}
\]
The absolute coefficients are bounded by
\(C_fR^{-1}\mathbf1_{B_{C_fR}}\).
Nonnegative sign correlations, PC2, and the physical susceptibility
doubling PC6 therefore imply
\[
 \begin{aligned}
 \operatorname{Var}_{\nu_g}((D_j)_{w_R})
 &\leq C_fR^{-2}
       \operatorname{Var}_{\nu_g}(S_{\mathbf1_{B_{C_fR}}})\\
 &\leq C_{g,f}R^{-2}V_R.
 \end{aligned}
 \tag{PC26}
\]
Thus its variance-normalized field tends to zero at least as
\(R^{-1}\) in \(L^2\). The same calculation and the inherited
positive-source moment comparison give this convergence in every
fixed \(L^p\). This is the familiar spatial summation-by-parts null
mechanism, already included in
[heatbath observable quotient](heatbath-observable-quotient.md);
the new point here is its incompatible demand on Poisson energy.

In the original NN
[local-odd projection theorem](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/local-odd-projection.md),
this is also the
observable with
\(\lambda_{D_j}=\lambda_{\sigma_{e_j}}-\lambda_{\sigma_0}=0\).
No quartic local-current projection theorem is assumed in PC26.

### Consequence for exact correctors

Suppose a quasilocal record \(F\), in the appropriate generator
domain, satisfies
\[
 HF=D_j,\qquad
 \mathcal A(F)=\sum_i\frac12
     \sup_s|F(s^{i,+})-F(s^{i,-})|<\infty .
 \tag{PC27}
\]
Translation covariance of \(H\) gives
\(H F_{w_R}=(D_j)_{w_R}\). The inherited OP11--OP13 identities imply
\[
 \mathfrak P((D_j)_{w_R})
 =\mathcal E(F_{w_R},F_{w_R})
 \leq \mathcal A(F)^2\|w_R\|_2^2,
\]
contradicting PC24. Therefore no such exact corrector exists.

More quantitatively, any sequence of records \(F_R\) for which the
same translated-corrector identity and oscillation estimate apply at
scale \(R\) must satisfy
\[
 H(F_R)_{w_R}=(D_j)_{w_R}
 \quad\Longrightarrow\quad
 \mathcal A(F_R)\geq c_{g,f}R^{1/3}.
 \tag{PC28}
\]
This does not prohibit approximate correctors with growing cost,
or estimates of the weaker, scale-dependent Poisson energy in OP49.
It rules out a uniform finite-oscillation inverse for this actual
null observable.

## 6. What this changes for the conditional-mean problem

The precise implications are as follows.

**The strong Poisson condition is sufficient but not necessary.**
Bounded specific Poisson energy is a useful way to prove a record
null, but PC24--PC26 show that it does not characterize null
records even in the original NN law, and also not in the actual
quartic sign law. There is no conflict with OP49's weaker
scale-dependent condition. In fact the lower bound PC22, divided by
that condition's denominator, is only
\[
 \frac{V_R^2/(3\kappa\mathcal G(w_R))}
      {\|w_R\|_2^2\chi_{\rm eff}(w_R)^2}
 =\frac{\|w_R\|_2^2}{3\kappa\mathcal G(w_R)}
 \asymp_{g,f}R^{-2}.
 \tag{PC29}
\]
This tends to zero. A lower bound of that size does not decide
whether OP49 itself succeeds.

**The block certificate is a different question.** For the finite
conditional predictor
\[
 Q_{r,c}=T_{B_r}(m_0^{[r]}-cs_0),\qquad
 d_r(c)=\sum_i\frac12\sup_s
     |Q_{r,c}(s^{i,+})-Q_{r,c}(s^{i,-})|,
 \tag{PC30}
\]
the supremum in each summand ranges over all exterior
configurations. The quantities in PC12--PC21 are covariances
averaged under the actual Gibbs law. Neither small physical
responses nor the known original-law odd projection converts these
averages into convergence of PC30. Conversely, PC24 alone does not
show that the block predictor for \(D_j\), or for \(m_0-cs_0\),
has a nonvanishing summed oscillation. Finite conditional Poisson
solutions can grow with the block, so their existence does not
contradict the obstruction.

The improved susceptibility bound PC9 does improve the scale budget
in the existing block argument. The contact part in OP and
[block contact source flow](block-contact-source-flow.md) costs
\[
 |B_r|\rho_R,\qquad
 \rho_R=\frac{\|w_R\|_2^2}{V_R}
       \leq C_{g,f}R^{-4/3}.
 \tag{PC31}
\]
Thus \(r^3=o(R^{4/3})\) is sufficient for that already-paid contact
term. This does not supply the missing convergence of PC30.

**The actual scalar remainder is retained.** Its exact inherited
expansion is
\[
 \begin{aligned}
 m_0-z_gs_0
   &=-\frac{\beta_g}{8g}(\mathsf Ls)_0+r_0,\\
 z_g&=1+\frac{12\beta_g-3}{16g},\qquad
 \mathcal A(r_0)\leq Cg^{-2}.
 \end{aligned}
 \tag{PC32}
\]
The full nonlinear \(r_0\), including every generated higher-order
term, remains in this identity. Its \(O(g^{-2})\) bound is not a
quantity tending to zero with \(R\) at fixed \(g\).

The spatial vector \(D_j\) is excluded by the cubic-scalar symmetry
of PC32. The Laplacian in PC32 has two spatial differences, and
PC24 does not establish an energy obstruction for it. Its
normalized static field can already be removed by twice summing
by parts. The remaining task is to identify a scalar component of
the full cubic-symmetric \(r_0\) and control its residual, either by
the actual block certificate or by a scale-dependent Poisson
construction after retaining the separate spatial null class.

### Concurrent refinement of the scalar frontier

Session 7's
[nonlinear observable correctors, NC18--NC19 and NC42--NC58](https://github.com/TheorySwampland/ising-model-cache/blob/114837a7792bb32c1af6d35c535e0670de4f81aa/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/nonlinear-observable-correctors.md)
sharpens the remaining record in PC32. At the actual critical
\(\beta=\beta_g\), it proves the exact reduction
\[
 m_x=z^{(2)}_{g,\beta}s_x-a_{g,\beta}(\mathsf Ls)_x
      +b_{g,\beta}(\mathsf L^2s)_x
      -d_\beta v^2R_x-c_\beta v^2B_x(s_x-q_x)+e_x^{(3)},
 \qquad v=(8g)^{-1},
 \tag{PC33}
\]
where all displayed coefficients and the even neighbor record \(B_x\)
are explicit in that note, \(d_\beta>0\), and
\(\mathcal A(e_0^{(3)})\leq C_Iv^3\).
The remaining local odd record is
\[
 R_x=\mathfrak r(N_x),\qquad N_x=\sum_{y\sim x}s_y,\qquad
 \mathfrak r(N)=
 \begin{cases}
   \operatorname{sign}N,& |N|=2\text{ or }6,\\
   0,& |N|=0\text{ or }4 .
 \end{cases}
 \tag{PC34}
\]
The contact uses the exact \(q_x\) of the complete sign law.
The complete \(e^{(3)}\) is retained; PC33 is not a truncation of
the probability law.

The concurrent result proves
\(\operatorname{Cov}(R_w,S_w)/V(w)\in[1/32,3]\) for sufficiently
large fixed \(g\) and source susceptibility. NC50 therefore gives
a strictly positive order-\(g^{-2}\) lower bound on
\(\liminf_{r\to\infty}d_r^m(z_{g,\beta}^{(2)})\).
Thus the block certificate does fail for this **specified explicit
second-order scalar**. This is a distinct obstruction from PC24,
and does not establish failure for a correctly renormalized scalar.

NC51 and NC55 isolate the remaining leading best-scalar error through
the susceptibility determinant of \((S_w,R_w)\). Its decay and a
common limit of \(\operatorname{Cov}(R_w,S_w)/V(w)\) remain unproved.
Even those limits would leave the complete \(O(g^{-3})\) record at
fixed \(g\). These sharpen the concrete unresolved scalar frontier;
they neither change the Poisson argument above nor imply failure of
OP49.

This is the precise limitation reached here: an actual counterexample
rules out a uniform cheap heatbath inverse for every static null
record, and PC9 sharpens the fixed-\(g\) scale budget, but the
conditional-mean/sign scalar coefficient and its vanishing predictor
certificate remain unproved.

## 7. Provenance and verification boundary

The OP and QT inputs were read at cache revision
2b4400ed76ca5dc281ce0b6d05c7d4be92691549. The susceptibility argument
was read at the frozen Phase 1 revision
ad44e35149b82033b1705c47aabe30227b469c73. The primary
Duminil-Copin--Panis theorem was checked for its explicit quartic
scope; the extension in Section 2 uses that scope and PC2, not
an assumption that the sign law is nearest-neighbor Ising.

A dependency refresh at revision
114837a7792bb32c1af6d35c535e0670de4f81aa found that the only OP
change was its continuation preface. Its variational definitions,
generator assumptions and bounds used here were unchanged. The
new nonlinear-corrector note was read for the exact reduction and
remaining scalar frontier recorded in PC33--PC34; no independent
audit of that concurrent derivation is claimed.

The new steps are the actual-sign extension PC9, the finite
Green-witness lower bound PC16, and their consequence PC24 for a
statically null actual observable. The argument is analytic. No
finite-box numerical result is used to certify an infinite-volume
critical limit. It proves no pure-power normalization, nonlinear
scalar projection, non-Gaussian limiting law, rotational symmetry,
or conformal covariance.
