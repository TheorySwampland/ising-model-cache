# Thermal attenuation for the same native source

This note keeps the actual source pair, or the same positive source coefficients,
through the temperature comparison needed by the vacuum-compensator test.
It proves a uniform ratio bound and native mass lower tail in every fixed
separated SQ source sector. It does not prove the target mass scale at bounded
SQ height. All auxiliary temperatures are comparison parameters; the native
record being estimated is sampled at the exact critical coupling.

Write \(q(k)=G_c(ke_1)\), \(t_c=\tanh\beta_c\), and
\(\beta(u)=\operatorname{arctanh}(e^{-u}t_c)\). Fix \(u_*>0\) so that
\(\beta(u)\ge\beta_c/2\) for \(0\le u\le u_*\). Along the inherited SQ
sequence, \(c\le R^{3/2}h_R\le C\sqrt R\); its past envelope and infrared
bound are used below. For two nonnegative source arrays define
\(V_\beta(f,g)=\sum_{a,c}f(a)g(c)G_\beta(a,c)\).

## Ratio

There is a direct same-source consequence of the existing NMT
susceptibility estimate. It needs no bounded-height assumption and no
pigeonhole transfer between source sectors. Write
\[
 A_R=R^{3/2}h_R,\qquad
 \mathscr L_R=1+\log_+\frac{R}{A_R^2}.
 \tag{SA1}
\]
Consider any of the fixed separated \(a,c\) sectors inside the SQ margins,
with \(|a-c|_\infty\asymp R\) and \(G_c(a,c)\asymp h_R\). Constants below are
uniform in those actual marks.

For a fixed small Gaussian width \(s=\delta R\), let
\(\lambda_s=\sum_z e^{-|z|_2^2/(2s^2)}G_c(z)\),
\(\mathcal B_s=\sum_z e^{-|z|_2^2/(4s^2)}G_c(z)^2\), and rename NMT's
\(\lambda_s/s^2\) as \(\kappa_s\), to keep it distinct from the SQ \(h_R\).
The SQ envelope and monotonicity past its outer margin give
\[
 \lambda_s\asymp R^3h_R,\qquad
 \kappa_s\asymp Rh_R,\qquad
 \mathcal B_s\le C A_R^2\mathscr L_R.
 \tag{SA2}
\]
For the last bound combine the infrared bound \(q(k)\le C/(1+k)\) with
\(q(k)\le C A_R/(1+k)^{3/2}\) inside the SQ history. Their crossover is
\(k+1\asymp A_R^2\). The square-kernel shell sum below the crossover is
\(O(A_R^2)\), and between the crossover and \(O(R)\) it is
\(O(A_R^2\log_+(R/A_R^2))\). If the crossover exceeds the integration range,
the infrared sum is already \(O(A_R^2)\). Beyond the history, axial
monotonicity gives \(G_c(z)\le Ch_R\), and the Gaussian tail contributes
\(O(R^3h_R^2)=O(A_R^2)\). The positive lower bound on \(A_R\) absorbs the
diagonal. The two bounds on \(\lambda_s\) follow by the same unsquared shell
sum and the lower MMS bound within the SQ margin.

NMT17 at this Gaussian scale states
\[
 \chi_{\beta(u)}\le C
    \left[\frac{\mathcal B_s}{u}+\frac{\kappa_s^3}{u^2}\right]
 \le C\left[\frac{A_R^2\mathscr L_R}{u}
             +\frac{R^3h_R^3}{u^2}\right],
 \qquad 0<u\le u_*.
 \tag{SA3}
\]
For any subcritical temperature, the lower MMS comparison shows
\(G_\beta(z)\ge q_\beta(r)\) whenever \(|z|_1\le r\). Summing the cube of
radius \(\lfloor r/3\rfloor\) therefore gives
\(q_\beta(r)\le C\chi_\beta/(1+r)^3\). The upper MMS comparison at the actual
source displacement and its critical lower denominator imply
\[
 \boxed{\quad
 \frac{G_{\beta(u)}(a,c)}{G_c(a,c)}
 \le \min\left\{1,
   C\left[\frac{h_R\mathscr L_R}{u}
                 +\left(\frac{h_R}{u}\right)^2\right]\right\}.
 \quad}
 \tag{SA4}
\]
The same bound holds for
\(V_{\beta(u)}(f,g)/V_c(f,g)\) with the **same** nonnegative deterministic
coefficients supported in these two sectors, simply by multiplying the
pointwise inequality by \(f(a)g(c)G_c(a,c)\) and summing.

In particular, at exactly the handoff temperature \(u=Lh_R\log R\),
\[
 \frac{G_{\beta(u)}(a,c)}{G_c(a,c)}
 \le C\left[\frac1L+\frac1{L^2(\log R)^2}\right],
 \tag{SA5}
\]
since \(\mathscr L_R\le C\log R\). A large fixed \(L\) pays any prescribed
fixed attenuation. The more precise choice \(u=Lh_R\mathscr L_R\) gives
\(C/L+C/(L^2\mathscr L_R^2)\). The constants do not depend on the four-source
sample or on a native record.

## Native mass

Termwise NMT18, followed by the same fixed-mark free exhaustion as in
[ope-current.md, (65)](ope-current.md), gives
\(E_{Q_c^{ac}}e^{-u|\xi|}\le G_{\beta(u)}(a,c)/G_c(a,c)\).
For \(n\ge1\), choose \(u=u_*/n\). On \(N=|S|\le n\), degree at most six
gives \(|\xi|\le3n\), so the Laplace factor is at least \(e^{-3u_*}\).
Consequently
\[
 \boxed{\quad
 Q_c^{ac}(N\le n)
 \le\min\{1,
       C[h_Rn\mathscr L_R+(h_Rn)^2]\}.
 \quad}
 \tag{SA6}
\]
When \(n<1\) the event is empty. This bound is uniform in each selected
separated source pair; it is not only a full Gaussian-mixture statement.
It pays the mass scale \((h_R\mathscr L_R)^{-1}\), which is still
\((h_R\log R)^{-1}\) at bounded SQ height. It does not provide the target
\(h_R^{-1}\) mass there. Spatial containment remains a separate original-law
input. In particular, (SA5) and the infinite-exterior obstruction in [native-vacuum-exterior.md](native-vacuum-exterior.md) are consistent:
the latter concerns rare records and says nothing about their conditional
mass in the small-record event.


## Critical weight and fixed subcritical temperature

The critical input is the actual SQ history and its positive height, which
enter both the same-source denominator and the local bubble bound. The
auxiliary \(\beta(u_R)\uparrow\beta_c\) is used only for comparison. All
record probabilities in (SA6) remain at \(\beta_c\).

For a fixed \(\beta<\beta_c\), let \(m_\beta>0\) be its axial spin mass.
The transfer-measure argument already written in
[ope-current.md, (65)](ope-current.md) gives, in the same separated sector,
\[
 \frac{G_\beta(a,c)}{G_c(a,c)}\le C e^{-cRm_\beta}.
 \tag{SA7}
\]
Indeed extract the mass over half the axial separation, and bound the
remaining subcritical factor by the critical value at that half-distance,
which is \(O(h_R)\) on this SQ sector. Thus the same source coefficients lose
their physical two-point weight when \(R\gg m_\beta^{-1}\). Normalizing a
rare subcritical source pair to a probability law would remove this factor;
that conditioned law cannot be substituted for the original critical
four-source weight. Every free-volume limit above is taken at fixed
\(R,a,c,u\) before the selected scales grow.

## Source

The fixed handoff and predecessor are at cache commit
`c3f98ecdc7c8d8f1f8ff120f3a071af3ae135024`. The SQ inputs and single-native-arm
scope are those used in [ope-current.md, (59)–(65)](ope-current.md). The exact
native attenuation identity is NMT18 as quoted in the predecessor. Its
original `ising-model` ref `4883f0d3` returned a connector 404 in this session;
the directly read upstream version is
[`36e3c9e22d37d20ee714ba5ce6797b92056a3e5d`](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/native-mass-lower-tail-and-short-range-energy.md),
blob `5ad7e458f64370f09736db1a2f332cbbea56b368`.
The NMT susceptibility estimate is inherited. The fixed-pair transfer through
MMS and the resulting uniform separated-source bounds are derived above.
No near-critical exponent or positive Coulomb amplitude is assumed.
