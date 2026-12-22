# Finite cooling changes and the ordinary boundary mean

Date: 2026-10-30 (UTC). Baseline: main
dbd7f421b826bcaad5a90c724d0bde2847fcf375.
The complete unit ENTRY was reread after the interrupted publication.
These are exploratory author derivations, not independent review or
a literature-priority claim.

## 1. Result and relation to the pointwise thermal problem

For two ordered arrays of original internal couplings, the change
of the ordinary wired-mass Laplace transform is its ordinary
boundary-mean change, up to an explicit quadratic source error.
The mean change has a spatial upper bound involving the original
endpoint magnetizations. In the critical box, the same boundary-strip
summation as ST15 makes its coefficient small relative to the
free block variance.

The result applies to finite coupling changes, including cooling
internal edges all the way to zero, and every nonnegative screen
strength. It does not differentiate the screened law or assume GHS
at mixed-sign physical fields. It also does not locate the ordinary
starting mean. The companion
[bond-score argument](bond-score-concentration.md) develops a sharper
pointwise thermal estimate and a finite thermal-length comparison
at their stated scopes; the present ordinary-mean endpoint
comparison has a separate proof.

## 2. Original physical laws and an exact centered decomposition

Let \(D\subset\mathbb Z^3\) be finite. Retain every physical
ordinary-plus exterior edge with its original coupling and
multiplicity. Only the internal nonnegative coupling array \(J\)
will vary. Write \(\mu_J^+\) for the spin law and \(\phi_J\)
for its ordinary wired FK law. For \(f\ge0\), set
\[
 F=\sum_{x\in D}f_x\sigma_x,\qquad
 W_f=\sum_{x\in D}f_x{\bf1}_{\{x\leftrightarrow g_+\}},
 \qquad
 m_J=\mu_J^+F=E_{\phi_J}W_f.
 \tag{CM1}
\]
The free covariance reference retains precisely the same internal
couplings:
\[
 b_f^J(y)=\sum_xf_xG_{D,J}^{\rm free}(x,y),\qquad
 V_f^J=\sum_{x,y}f_xf_yG_{D,J}^{\rm free}(x,y).
 \tag{CM2}
\]
All source coefficients remain fixed under the coupling change.

The original-base specialization of CC11--CC12 gives
\[
 E_{\phi_J}e^{s(W_f-m_J)}\le e^{s^2V_f^J/2},
 \qquad s\in\mathbb R.
 \tag{CM3}
\]
At this base it also follows directly from conditional
Edwards--Sokal Jensen and the physical spin-source centered MGF.
The latter uses the inherited DSS covariance bound along the
entire real spin-field line. No derivative of a cluster observable
along that line is taken.

For \(t\ge0\), define
\[
 Q_J^f(t)=E_{\phi_J}e^{-tW_f},\qquad
 e_J(t)=\log Q_J^f(t)+t m_J.
\]
Jensen and CM3 prove the exact decomposition with a paid interval:
\[
 \boxed{\qquad
 \log Q_J^f(t)=-t m_J+e_J(t),\qquad
 0\le e_J(t)\le\frac{t^2}{2}V_f^J .
 \qquad}
 \tag{CM4}
\]
This is about the unchanged ordinary law at each endpoint.
There is no hard-avoidance or selected-record conditioning.

## 3. A finite ordered-coupling comparison

Let \(0\le J^-\le J^+\) coordinatewise on the internal edges,
and put \(\delta_e=J_e^+-J_e^-\). The physical exterior is identical.
Original FK monotonicity gives
\(Q_{J^-}^f(t)\ge Q_{J^+}^f(t)\). Write
\[
 L_{-,+}(t)=\log\frac{Q_{J^-}^f(t)}{Q_{J^+}^f(t)},\qquad
 \Delta m=m_{J^+}-m_{J^-}\ge0.
\]
Subtracting CM4 at the two endpoints gives
\[
 \boxed{
 \begin{gathered}
 L_{-,+}(t)=t\Delta m+e_{J^-}(t)-e_{J^+}(t),\\
 \max\left\{0,t\Delta m-\frac{t^2}{2}V_f^{J^+}\right\}
 \le L_{-,+}(t)
 \le t\Delta m+\frac{t^2}{2}V_f^{J^-}.
 \end{gathered}}
 \tag{CM5}
\]
Thus the quadratic error has no number-of-edges or path-length
factor. This does not imply that it is proportional to the coupling
distance; a separate bound below retains that property when useful.

The remaining mean difference can be bounded using only
ordinary nonnegative-field spin laws. For an internal edge \(e=xy\),
\[
 \begin{aligned}
 0\le\partial_{J_e}m_J
 &=\operatorname{Cov}_{\mu_J^+}(F,\sigma_x\sigma_y)\\
 &=\kappa_{3,\mu_J^+}(F,\sigma_x,\sigma_y)
   +m_x^J\operatorname{Cov}_{\mu_J^+}(F,\sigma_y)
   +m_y^J\operatorname{Cov}_{\mu_J^+}(F,\sigma_x)\\
 &\le m_x^J b_f^J(y)+m_y^J b_f^J(x),
 \qquad m_x^J=\mu_J^+\sigma_x .
 \end{aligned}
 \tag{CM6}
\]
GKS supplies the first sign, GHS bounds the mixed third cumulant
above by zero, and DSS supplies the two free covariance rows.
All fields in this GHS application are the nonnegative ordinary
boundary fields. The formula is valid for repeated source slots
and at zero internal couplings by one-sided finite-graph limits.

Interpolate from \(J^-\) to \(J^+\). Both the plus means and free
rows are bounded above by their \(J^+\) values. Define
\[
 \mathcal A_{-,+}(f)=
 \sum_{e=xy}\delta_e
       [m_x^{J^+}b_f^{J^+}(y)+m_y^{J^+}b_f^{J^+}(x)].
 \tag{CM7}
\]
Then
\[
 \boxed{\qquad
 0\le\Delta m\le\mathcal A_{-,+}(f),\qquad
 0\le L_{-,+}(t)
       \le t\mathcal A_{-,+}(f)+\frac{t^2}{2}V_f^{J^-}.
 \qquad}
 \tag{CM8}
\]
This is a finite change on the original graph, not a comparison
with a box from which physical boundary edges have been removed.

TU4 remains available simultaneously. Consequently a useful
combined estimate is
\[
 \boxed{\qquad
 0\le L_{-,+}(t)\le
 \min\left\{
 2t\sum_{e=xy}\delta_e[b_f^{J^+}(x)+b_f^{J^+}(y)],
 \ t\mathcal A_{-,+}(f)+\frac{t^2}{2}V_f^{J^-}
 \right\}.
 \qquad}
 \tag{CM9}
\]
The first upper bound vanishes with the coupling distance even
when the second endpoint error is too coarse.

## 4. The full critical box

Take \(D=B_{2R}\), \(f={\bf1}_{B_R}\), exterior coupling
\(\beta_c\), and
\[
 0\le J^-\le J^+\le\beta_c,\qquad
 \delta=\max_e(J_e^+-J_e^-).
\]
Let
\[
 V_R=\operatorname{Var}_\mu S_{B_R},\qquad
 \varepsilon_\ell=\langle\sigma_0\rangle_{B_\ell,\beta_c}^+,
 \qquad
 \eta_R(\ell)=\varepsilon_\ell+\frac{\ell+1}{R^{1/3}},
 \quad 1\le\ell\le R/4 .
 \tag{CM10}
\]
Here \(\mu\) is the original infinite-volume critical free state.
The already adopted critical continuity gives
\(\varepsilon_\ell\to0\). ST15's original-model inputs are
\(V_R\ge cR^{13/3}\) and
\(G(x)\le C/(1+|x|_\infty)\).

For clarity, apply the geometric argument directly to CM7.
Outside a strip of width \(\ell\) next to \(\partial B_{2R}\),
the plus means are at most \(\varepsilon_\ell\) by domain and
coupling comparison. A degree count and the fixed-box covariance
comparison give
\[
 \sum_{x\in B_{2R}}b_f^{\beta_c}(x)\le C V_R .
\]
Every site in the strip of width \(\ell+1\) is at distance at least
\(R/2\) from the source for large \(R\). The pointwise infrared
bound and its \(O((\ell+1)R^2)\) sites give
\[
 \sum_{x\ {\rm in\ strip}}b_f^{\beta_c}(x)
       \le C(\ell+1)R^4
       \le C(\ell+1)R^{-1/3}V_R.
\]
The exterior remains physical throughout. Therefore CM8 yields
\[
 \boxed{
 \begin{gathered}
 0\le m_{J^+}-m_{J^-}\le C\delta V_R\eta_R(\ell),\\
 0\le L_{-,+}(t)
       \le C\delta tV_R\eta_R(\ell)+\frac{t^2}{2}V_R,
       \qquad t\ge0 .
 \end{gathered}}
 \tag{CM11}
\]
These bounds cover all internal edges, including those in the
boundary strip and those cooled to zero. There is no assumption
on a decay exponent for \(\varepsilon_\ell\).

Choose \(\ell_R=\lfloor R^{1/6}\rfloor\) and
\(\eta_R=\eta_R(\ell_R)\to0\). For a fixed normalized strength
\(t=\lambda/\sqrt{V_R}\), CM11 reads
\[
 \boxed{\qquad
 0\le L_{-,+}(\lambda/\sqrt{V_R})
 \le C\lambda\delta\sqrt{V_R}\eta_R+\frac{\lambda^2}{2}.
 \qquad}
 \tag{CM12}
\]
For example, coupling changes of size at most
\(a/(\sqrt{V_R}\eta_R)\) have a bound \(Ca\lambda+\lambda^2/2\).
This admissible width is a diverging multiple of \(V_R^{-1/2}\).
The assertion is an upper cost bound, not a positive thermal
effect on that interval or a bound on the critical starting mean.

## 5. What this does not infer from endpoint information

CM5 is an exact endpoint statement. It cannot be differentiated
in a coupling parameter after replacing the endpoint errors by
their common upper bounds. In particular CM11 alone does not
prove a pointwise bound for TF's alternative-connection remainder.
The companion lower-tail bond-score calculation addresses that
different question.

Likewise a bound on the change of the ordinary plus mean does
not determine its starting value. Extending the cooling interval
over which a useful upper cost is known does not supply a
matching lower signal, uniform boundary capture, or a Binder floor.
No scaling-limit normalization or conformal-covariance conclusion
follows from CM12.

The currently proved refinement is a spatially improved finite
cooling envelope with an explicit source-quadratic remainder,
valid without a lower bound on the cooled couplings. It is
compatible with the sharper pointwise companion result wherever
that result's bond-score variance budget is available.

## Sources and adoption

- [screening-concentration-and-cancellation.md](screening-concentration-and-cancellation.md),
  CC11--CC12: centered physical wired-mass convex order and its
  all-real-source subGaussian consequence. Only its ordinary
  plus-base specialization is needed in CM3.
- [thermal-source-comparison.md](thermal-source-comparison.md),
  TU4 and TU23: original finite cooling transport and fixed-box
  covariance comparison. The former is kept as the other
  bound in CM9.
- [screening-transport-potential.md](screening-transport-potential.md),
  ST15: the already paid full-box boundary-strip summation,
  with the reflected lower variance and infrared/MMS inputs
  explicitly confined here to CM10--CM12.
- Finite GKS and GHS with the physical nonnegative boundary
  fields, and the arbitrary-real-field covariance bound of
  [Ding--Song--Sun](https://arxiv.org/html/2107.09243v3),
  Corollary 1.3, at their inherited scopes in CC and TU.
  No mixed-sign GHS statement is used.

Session 6's newly read
[quadratic-thermal-source-control.md](https://github.com/TheorySwampland/ising-model-cache/blob/976572e071455ab92ea5c0dc8cb0996f9274673a/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/quadratic-thermal-source-control.md),
blob c96f7d4840a6acfc7c7f2150628e8cb857963655, was inspected in
full for overlap. Its zero-field positive-pair complete-source
comparison and own-variance-normalized ordered-pair theorem are
different statements; no result from that note is needed above.
All new endpoint and ordinary-mean calculations are supplied here.
