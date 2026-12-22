# Complete magnetic-source control by the reference thermal response

Date: 2026-10-29 (America/Los_Angeles). Sixteenth exploration batch.
Starting main: be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1.
The complete unit entry was reread. These are author-level exploratory
derivations, without independent review, formal certification, or a
literature-priority claim. The original conformal-limit problem remains
open.

## 1. Outcome

The missing full-source bound in [TT, Section 8] can be paid by the
actual reference response, without the factor \(\chi(R)/n_0(R)\).
Keep TT's original critical free nearest-neighbor Ising law, its
positive reference \(f_0\), its fixed normalization
\(X_0=\Phi_a(f_0)\), \(\mu X_0^2=1\), and its actual midpoint
thermal score \(N_R\). Put
\[
n_0(R)=\operatorname{Cov}(N_R,X_0^2),\qquad
c=\sqrt{3/2},\qquad
B(M)=e^{M^2/2}\frac{e^{cM^2}-1}{2c}.
\tag{TSC1}
\]
For every complex magnetic source \(H\) with
\(|H|\le M f_0\),
\[
\boxed{\quad
\left|\operatorname{Cov}(N_R,e^{\Phi_a(H)})\right|
 \le B(M)n_0(R).
\quad}
\tag{TSC2}
\]
Every fixed source derivative has the same normalization, with an
explicit Cauchy constant on a slightly larger source compact. The
positive axial score \(A_R\) of TT satisfies the identical inequality
with \(a_0(R)=\operatorname{Cov}(A_R,X_0^2)\) in place of \(n_0(R)\).

Consequently TT's determinant and reciprocal-response precision
criterion extends to complete magnetic generators and all fixed source
derivatives. The canonical coefficient remains
\(\kappa_R^{\rm var}=a_0/n_0\). Neither its convergence nor the
vanishing of the resulting signed determinant is proved.

The new finite ingredient is only the fourth-Ursell case of
Camia--Jiang--Newman [CJN, Theorem 1, equation (7)]. The proof below
uses one ghost spin to convert that theorem into an ordinary
differential inequality. It does not differentiate a Gaussian
upper bound or assume a general differentiated Wick-pairing inequality.

## 2. A finite zero-field theorem

Let \(\nu\) be a zero-field Ising law on a finite graph, with arbitrary
nonnegative pair couplings. Let
\[
X=\sum_x\lambda_x\sigma_x,\quad \lambda_x\ge0,
\qquad
Q=\sum_e q_e\sigma_{e^-}\sigma_{e^+},\quad q_e\ge0.
\tag{TSC3}
\]
An additive constant in \(Q\) has no effect. Edges used by \(Q\)
may be included with zero initial coupling. Set
\[
v=\nu X^2,\quad n=\operatorname{Cov}_\nu(Q,X^2),\quad
M(t)=\nu e^{tX},\quad m(t)=\frac{M'(t)}{M(t)}.
\tag{TSC4}
\]
Then, for \(t\ge0\),
\[
\begin{split}
0\le\operatorname{Cov}_\nu(Q,e^{tX})
&\le n M(t)\int_0^t s M(s)^{\sqrt6}\,ds\\
&\le n B_v(t),\qquad
B_v(t)=e^{vt^2/2}\frac{e^{cvt^2}-1}{2cv}.
\end{split}
\tag{TSC5}
\]
Use the continuous extension \(B_0(t)=t^2/2\) if necessary. In a
finite nondegenerate Ising system, \(v=0\) for this positive source
means \(X=0\), so both sides of the response assertion are zero.
The first inequality in TSC5 retains the actual magnetic generator;
the second is a uniform explicit envelope.

### 2.1 The precise adopted theorem

The case \(k=2\) of [CJN, Theorem 1] states that on every finite
zero-field pair-ferromagnetic graph,
\[
\frac{\partial}{\partial J_{uv}}
u_4(\sigma_{j_1},\sigma_{j_2},\sigma_{j_3},\sigma_{j_4})\le0.
\tag{TSC6}
\]
The theorem explicitly permits repeated labels and nonnegative
couplings. Multilinearity therefore gives TSC6 for nonnegative linear
combinations of the displayed spin labels. Summing the coupling
derivatives with the nonnegative coefficients \(q_e\) gives the
same sign for \(\partial_Q\). Only this finite theorem is adopted;
the source's higher-order and Lee--Yang-zero conclusions are unused.

### 2.2 One ghost spin and the exact differential identity

Define the normalized coupling perturbation and its generator by
\[
d\nu_s=\frac{e^{sQ}}{\nu e^{sQ}}d\nu,\qquad
M_s(t)=\nu_s e^{tX},\qquad
F(t)=\left.\partial_s\log M_s(t)\right|_{s=0}.
\tag{TSC7}
\]
All derivatives here are derivatives of finite sums. A one-sided
ferromagnetic perturbation at a zero coupling has the same derivative
as its analytic extension. Direct differentiation gives
\[
F(t)=\nu_t Q-\nu Q,\qquad
M(t)F(t)=\operatorname{Cov}_\nu(Q,e^{tX}),\qquad
d\nu_t=\frac{e^{tX}}{M(t)}d\nu.
\tag{TSC8}
\]

For each fixed \(t\ge0\), add a spin \(\sigma_g\) with pair
couplings \(J_{gx}=t\lambda_x\). The augmented graph still has
zero external field and only nonnegative pair couplings. Conditional
on \(\sigma_g=+1\), its old spins have law \(\nu_t\).
Conditioning on \(\sigma_g=-1\) and flipping the old spins gives
the same even observables. Thus, writing \(m_j(t)=\nu_t X^j\),
\[
u_4^{\rm aug}(X,X,X,\sigma_g)
 =m_3(t)-3m_2(t)m(t).
\tag{TSC9}
\]
In particular this is an Ursell function of a zero-field augmented
law. It is not a claim that arbitrary fourth cumulants in a nonzero
physical field have coupling-monotone sign.

Using \(\partial_s M_s=M_s\partial_s\log M_s\) in the three
moment quotients gives
\[
\begin{split}
\partial_Q m&=F',\\
\partial_Q m_2&=F''+2mF',\\
\partial_Q m_3&=F'''+3mF''+3m_2F'.
\end{split}
\tag{TSC10}
\]
Apply TSC6 in the augmented graph, keeping its ghost couplings fixed
while taking \(\partial_Q\). The cancellations in TSC10 give
\[
\boxed{\quad F'''(t)-6m(t)^2F'(t)\le0.\quad}
\tag{TSC11}
\]
No source-count expansion or unproved multipoint factorization is
involved in this identity.

### 2.3 A positive comparison function

Put \(u=F'\). Spin-flip symmetry at \(t=0\), and ordinary
coupling differentiation of the variance, give
\[
u(0)=0,\qquad u'(0)=n,\qquad
u''(t)\le6m(t)^2u(t).
\tag{TSC12}
\]
GKS in the physical field \(t\lambda\ge0\) gives
\(u(t)=\operatorname{Cov}_{\nu_t}(Q,X)\ge0\) and
\(m(t)\ge0\). Also \(m'(t)=\operatorname{Var}_{\nu_t}X\ge0\)
directly. Take
\[
w(t)=ntM(t)^{\sqrt6}.
\]
A calculation gives
\[
w''(t)-6m(t)^2w(t)
 =nM(t)^{\sqrt6}\sqrt6\,[2m(t)+tm'(t)]\ge0,\qquad
w(0)=0,\quad w'(0)=n.
\tag{TSC13}
\]
The scalar comparison principle therefore gives \(0\le u\le w\).
For completeness, the difference has zero initial data and a
nonnegative forcing in the equation \(y''-6m^2y=f\); its Volterra
resolvent is nonnegative because the kernel \((t-s)6m(s)^2\) is
nonnegative. This proves the comparison also when \(n=0\).

Since \(F(0)=0\), integration proves the first line of TSC5.
The inherited zero-field Ising Gaussian moment bound,
\[
\nu X^{2j}\le(2j-1)!!\,v^j,\qquad
M(s)\le e^{vs^2/2},
\tag{TSC14}
\]
proves the second line, because \(\sqrt6/2=c\).
Only the original, zero-field source envelope is used in this last
step. No Gaussian moment rule is imposed on a field-tilted law, on a
disagreement field, or on a root-conditioned auxiliary measure.

## 3. Complex sources and all fixed derivatives

Let \(Z=\sum_x h_x\sigma_x\), with complex \(h_x\) and
\(|h_x|\le M\lambda_x\). At the zero-field reference,
GKS gives
\(\operatorname{Cov}_\nu(Q,\sigma_{x_1}\cdots\sigma_{x_j})\ge0\);
odd \(j\) have zero covariance by spin flip. Repetitions cause
no problem. Expanding the entire exponential at fixed finite graph
and taking absolute coefficients therefore yields
\[
\left|\operatorname{Cov}_\nu(Q,e^Z)\right|
 \le\operatorname{Cov}_\nu(Q,e^{MX})
 \le B_v(M)n.
\tag{TSC15}
\]
The inequality is for a zero-field complex generating function. It
does not assign a probability law to a complex magnetic tilt.

For a fixed family \(Z(z)=\sum_{j=1}^p z_jY_j\), where
\(Y_j=\sum_x h_{j,x}\sigma_x\) and
\(|h_{j,x}|\le M_j\lambda_x\), suppose \(|z_j|\le r_j\).
Let \(M=\sum_jr_jM_j\) and choose arbitrary fixed
\(\delta_j>0\). Cauchy's formula gives, for every fixed
multi-index \(\alpha\),
\[
\sup_{|z_j|\le r_j}
\left|\partial_z^\alpha\operatorname{Cov}_\nu(Q,e^{Z(z)})\right|
 \le \alpha!\prod_j\delta_j^{-\alpha_j}
 B_v\!\left(M+\sum_j\delta_jM_j\right)n.
\tag{TSC16}
\]
The constants do not depend on the graph, its volume, or the
number of microscopic magnetic labels.

## 4. Passage to the original critical law and the complete scores

Use TT's objects without changing their geometry:
\[
\begin{split}
N_R&=\sum_{i,x}\rho(a(x+e_i/2))
 [\sigma_x\sigma_{x+e_i}-G(e_i)],\\
A_R&=\frac{\beta_c}{2}\sum_{i,x}\rho(ax)
 [\sigma_{x-e_i}\sigma_{x+e_i}-G(2e_i)],\\
X_0&=b_a\sum_x f_0(ax)\sigma_x,\qquad \mu X_0^2=1.
\end{split}
\tag{TSC17}
\]
Here \(f_0\ge0\) is compact smooth, and \(\rho\) is the
positive Schwartz profile of TT, equal to one near the magnetic
supports. Its bounded logarithmic gradient was needed for TT's
two-sided calibration bracket; the present bound only needs its
nonnegative summable coefficients at each fixed \(R\).

The limit order establishing TSC2 is as follows.

1. Fix \(R\), the finitely many magnetic spins in the compact
   source supports, and a finite truncation of the pair score.
   Apply TSC15 on free finite boxes containing those spins and bonds.
   For \(A_R\), include its axial pairs as zero-coupling edges
   before taking their positive directional derivative.
2. Keep the original infinite-volume normalizer \(b_a\) fixed.
   GKS free-volume monotonicity gives
   \(v_\Lambda=\nu_\Lambda X_0^2\le\mu X_0^2=1\).
   The function \(B_v(M)\) is increasing in \(v\), as is clear
   from its integral form in TSC5. Thus \(B_1(M)=B(M)\) is a
   uniform finite-volume constant.
3. Exhaust the free boxes with the score truncation and all magnetic
   labels fixed. Every tested observable is a bounded local
   observable at this fixed mesh, including its finite-source
   exponential. Covariances and reference responses converge to
   those of the prescribed free critical state.
4. Remove the pair-score truncation at this same fixed \(R\).
   The sum of its positive coefficients is finite, so the score
   converges in \(L^\infty\). All covariances in question converge.
   TSC16 then provides every fixed derivative uniformly in \(R\).

There is no interchange of a continuum limit with a field tilt or
with a growing finite-volume current event. This proves
\[
\begin{split}
|n_R(H)|&\le B(M)n_0,\qquad
n_R(H)=\operatorname{Cov}(N_R,e^{\Phi_a(H)}),\\
|a_R(H)|&\le B(M)a_0,\qquad
a_R(H)=\operatorname{Cov}(A_R,e^{\Phi_a(H)}).
\end{split}
\tag{TSC18}
\]
TT supplies \(n_0\to\infty\), \(a_0\to\infty\), and the
positive bounded bracket for \(a_0/n_0\). The new bound does not
require a power lower bound for either response, a plane-atom
assumption, or a limit for their ratio.

## 5. Complete-source determinants and coefficient precision

For each source define
\[
\begin{split}
\kappa_R^{\rm var}&=a_0/n_0,\\
D_R(H)&=n_0a_R(H)-a_0n_R(H),\\
L_R(k;H)&=\operatorname{Cov}
  (\mathcal T_a^0(\rho I)+kN_R,e^{\Phi_a(H)}).
\end{split}
\tag{TSC19}
\]
Centering the stress changes no covariance, and TT5 gives
\(\mathcal T_a^0(\rho I)-\mu\mathcal T_a^0(\rho I)=-A_R\).
Hence the exact identities are
\[
\boxed{\begin{split}
L_R(\kappa_R^{\rm var};H)&=-D_R(H)/n_0,\\
L_R(k;H)&=-D_R(H)/n_0
 +(k-\kappa_R^{\rm var})n_R(H),\\
\operatorname{Cov}(\mathcal T_a^0(\rho I)+kN_R,X_0^2)
 &=(k-\kappa_R^{\rm var})n_0.
\end{split}}
\tag{TSC20}
\]
In particular TSC18 proves the uniform stability estimate
\[
\sup_{|H|\le Mf_0}
|L_R(k;H)-L_R(\kappa_R^{\rm var};H)|
 \le B(M)n_0|k-\kappa_R^{\rm var}|.
\tag{TSC21}
\]
It includes all fixed source derivatives by TSC16.

For any stated finite collection of source families on fixed
complex compacts, adjoin the reference probe \(X_0^2\).
The following are equivalent:

- One probe-independent coefficient \(k_R\) makes the reference
  response and every complete-source response tend to zero, uniformly
  on the stated compacts.
- \(D_R(H)/n_0\to0\) uniformly on those compacts.
- The canonical coefficient \(\kappa_R^{\rm var}\) makes all
  those responses tend to zero.

The reference equation gives
\(k_R-\kappa_R^{\rm var}=o(1/n_0)\); TSC21 removes its effect
on every other probe, proving necessity. The first identity in
TSC20 proves sufficiency. Replacing vanishing by boundedness gives
the corresponding \(O(1/n_0)\) statement. Thus the complete-source
accuracy scale is still
\[
\begin{array}{c|c}
\text{required reference response}&\text{coefficient accuracy}\\ \hline
o(1)&k_R-\kappa_R^{\rm var}=o(1/n_0)\\
O(1)&k_R-\kappa_R^{\rm var}=O(1/n_0).
\end{array}
\tag{TSC22}
\]
One may replace the separately adjoined reference probe by locally
uniform convergence or boundedness on a complex disk of sources
\(zf_0\): Cauchy's second derivative at zero then gives exactly
that reference condition. Pointwise convergence at one real source
is not this condition. Uniform convergence on slightly larger
compacts gives convergence of every fixed derivative.

### Normalized responses have compact subsequences, not yet a common limit

Define the normalized analytic response functions
\[
\mathfrak A_R(H)=a_R(H)/a_0,\qquad
\mathfrak N_R(H)=n_R(H)/n_0.
\tag{TSC23}
\]
They are locally uniformly bounded by \(B(M)\) on every fixed
finite-dimensional dominated source family. Montel compactness
therefore gives simultaneous analytic subsequential limits there.
Both functions vanish at zero; both have second derivative one
along the reference source \(zf_0\). They are response functions,
not asserted probability generating functions.

The exact remaining cancellation scale is
\[
D_R(H)/n_0=a_0\,[\mathfrak A_R(H)-\mathfrak N_R(H)].
\tag{TSC24}
\]
Different normalized subsequential limits at any source obstruct
bounded canonical response along that subsequence. Equal limits
are insufficient: vanishing response needs their difference to be
\(o(1/a_0)\), uniformly on the source compacts being tested.
Likewise, convergence of each fixed Taylor coefficient without
an appropriate uniform remainder does not by itself prove the
complete-source determinant criterion.

## 6. Own-variance shape responses and the calibrated collar

For a centered even score \(Q\), use TT's actual reference-variance
shape response
\[
\mathscr C_R(Q;H)=\operatorname{Cov}(Q,e^{Z})
 -\frac12\operatorname{Cov}(Q,X_0^2)\,\mu[Ze^Z],\qquad
Z=\Phi_a(H).
\tag{TSC25}
\]
The original Gaussian moment envelope gives
\(|\mu[Ze^Z]|\le M^2e^{M^2/2}\) when \(|H|\le Mf_0\).
Thus TSC18 implies
\[
\begin{split}
|\mathscr C_R(N_R;H)|&\le C_M n_0,\\
|\mathscr C_R(A_R;H)|&\le C_M a_0,\qquad
C_M=B(M)+\tfrac12M^2e^{M^2/2}.
\end{split}
\tag{TSC26}
\]
These bounds again include every fixed source derivative. At the
canonical coefficient the reference subtraction cancels exactly:
\[
\mathscr C_R(\mathcal T_a^0(\rho I)
       +\kappa_R^{\rm var}N_R;H)=-D_R(H)/n_0.
\tag{TSC27}
\]
Consequently \(o(1/n_0)\) coefficient errors are sufficient for
vanishing changes of complete normalized shapes. They are not
automatically necessary for the shape quotient alone: its quadratic
reference response has been removed, and
\(\mathscr C_R(N_R;H)\) could be smaller than \(n_0\).
The necessity assertion in TSC22 concerns the raw reference response
or an equivalent reference condition.

For comparison with the local contact coefficient, take any admitted
QSC/CS collar and use the same bounded coefficient \(k_{R,L}\) in
the complete-source exterior \(E_{R,L}^{\rm cal}(H)\). This may be
the exact contact coefficient or its paid finite-separation
calibration, with its identical value retained in the exterior.
Write \(E_{0;R,L}^{\rm cal}\) for the second derivative of this
exterior along \(H=zf_0\) at zero. CS gives
\[
\begin{split}
L_R(k_{R,L};H)&=E_{R,L}^{\rm cal}(H)+O_M(\delta_R),\\
(k_{R,L}-\kappa_R^{\rm var})n_0
 &=E_{0;R,L}^{\rm cal}+O(\delta_R).
\end{split}
\tag{TSC28}
\]
For the explicit admitted radius, \(\delta_R\le Ce^{-c'T_R}\)
with \(T_R=\log\log\log R\), as in CS/QSC. The second line uses
their paid fixed-source-derivative version. Combining TSC18 and
TSC28 gives the complete-source globally calibrated exterior formula
\[
L_R(\kappa_R^{\rm var};H)
 =E_{R,L}^{\rm cal}(H)
   -E_{0;R,L}^{\rm cal}\,\mathfrak N_R(H)
   +O_M(\delta_R).
\tag{TSC29}
\]
The error and its fixed derivatives have no \(\chi(R)/n_0\)
amplifier. If the local coefficient's actual reference exterior
is \(o(1)\), its response differs from the global calibration by
\(o(1)\) for every dominated complete source; the analogous
bounded statement holds with \(O(1)\).

Neither exterior in TSC29 is shown to vanish. In particular the
finite-separation contact estimate
\(|\widehat\kappa_L-\kappa_L|S_L^{\rm nn}\le Ce^{-c'T_R}\)
still does not imply the accuracy in TSC22 without control of its
effect on the actual reference response. The ratio
\(n_0/S_L^{\rm nn}\) is not bounded here.

## 7. An ordered variance-to-generator comparison

The finite theorem also has a finite-strength consequence. Let two
zero-field finite-graph Ising models satisfy \(J_e\le J'_e\), and
use a single fixed positive magnetic source \(X=\sum\lambda_x\sigma_x\)
and a single fixed normalization at both endpoints. Along the
straight coupling path \(J_s=J+s(J'-J)\), put
\[
Q=\sum_e(J'_e-J_e)\sigma_{e^-}\sigma_{e^+},\qquad
v_s=\nu_sX^2,\qquad v'_s=\operatorname{Cov}_{\nu_s}(Q,X^2)\ge0.
\]
If \(v_1\le V\), TSC15 and the monotonicity of \(B_v(M)\)
give, for every \(Z=\sum h_x\sigma_x\) with
\(|h_x|\le M\lambda_x\),
\[
\boxed{\quad
|\nu_1e^Z-\nu_0e^Z|
 \le\int_0^1 B_{v_s}(M)v'_s\,ds
 \le B_V(M)(v_1-v_0).
\quad}
\tag{TSC30}
\]
All fixed complex-source derivatives obey the corresponding Cauchy
bound. Thus ordered models with a uniformly bounded reference
variance and vanishing variance difference have vanishing
complete-generator difference for every such source family.

The statement passes to free-volume limits whenever the fixed
source endpoints and their variances converge, with the same
uniform bound \(V\). In particular bounded, summable positive
pair perturbations at a fixed mesh can be treated by the truncation
and exhaustion order in Section 4. It does not differentiate an
infinite-volume free energy or require such a derivative to exist.

The common source normalization is essential. The compensated
direction \(A_R-\kappa_R^{\rm var}N_R\) has both positive and
negative pair coefficients, so TSC30 does not turn its vanishing
variance derivative into a vanishing generator derivative. That
signed cancellation is precisely the determinant problem in TSC24.

## 8. Prescribing a finite reference amplitude

Let \(\ell_R=O(1)\) be a prescribed real reference response. The
same exact algebra gives a coefficient with that response:
\[
\boxed{\begin{split}
k_R^{(\ell)}&=\kappa_R^{\rm var}+\frac{\ell_R}{n_0},\\
\operatorname{Cov}(\mathcal T_a^0(\rho I)
          +k_R^{(\ell)}N_R,X_0^2)&=\ell_R,\\
L_R(k_R^{(\ell)};H)
 &=-D_R(H)/n_0+\ell_R\mathfrak N_R(H).
\end{split}}
\tag{TSC31}
\]
Any coefficient attaining the same reference target up to \(o(1)\)
differs from \(k_R^{(\ell)}\) by \(o(1/n_0)\), so TSC21 makes
their complete-source responses agree up to \(o(1)\), including
all fixed derivatives. Different bounded targets have coefficient
difference \((\ell_R-\widetilde\ell_R)/n_0\to0\) and hence the
same possible coefficient limits. Their complete-source responses
nevertheless differ by
\((\ell_R-\widetilde\ell_R)\mathfrak N_R(H)=O_M(1)\), with
reference response exactly \(\ell_R-\widetilde\ell_R\). A
nonzero limiting target difference therefore survives a vanishing
coefficient difference.

CS30 illustrates why a Ward reference target need not be zero.
For its actual dilation-cutoff insertion, under the additional
homogeneous spin-limit and Ward-residual-vanishing assumptions
stated there, its required two-source amplitude at unit reference
variance is \(-2\Delta_\sigma\). The present tensor \(\rho I\)
is not globally the cutoff strain \(\mathcal S_a(v)\); agreement
on the magnetic supports does not pay their outside response.
Using that Ward target for the present probe requires the actual
dilation insertion or a separately negligible difference. Thus
zero-reference variance calibration alone is not a physical Ward
normalization, and TSC31 does not identify either that insertion
or \(\Delta_\sigma\).

## 9. What remains open

The positive nearest-neighbor and axial responses now have complete
magnetic-source bounds at their own reference-response scales. This
removes the full-source domination gap explicitly left in TT34 and
upgrades one-coefficient precision and the collar/global comparison.
The argument supplies no rate or sign for the difference of the
normalized axial and thermal responses. It proves no fixed thermal
matching coefficient, no signed exterior Ward limit, no critical-curve
tangent limit, and no conformal scaling limit.

The more literal proposed inequality bounding every rooted
\(2m\)-spin covariance by pair-covariances times the remaining
Wick pairings has not been established here. Its four-label instance
does follow from TSC6. The ghost differential inequality suffices for
the stated complete-source conclusions, so no general version is
used.

## Sources and adoption boundary

**Concurrent source synchronization.** At the publication refresh
0b35017f27eac97fd89be654ee2716306f672ca7, session 7's
[complete-source thermal calibration](https://github.com/TheorySwampland/ising-model-cache/blob/0b35017f27eac97fd89be654ee2716306f672ca7/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/thermal-entire-calibration.md),
blob 4ca7b05d03204b886052cfa4224f25f3d9f25ec9, was read.
TEC3--TEC10 proves an overlapping response-relative entire-source
envelope and the same reference-including determinant/precision
criterion, using its TMM positive quadratic-source interpolation
and the same published fourth-Ursell theorem. That concurrent
result is credited. The direct ghost-spin derivation here keeps
the actual-generator integral TSC5 and yields the ordered
variance comparison TSC30; it does not use TEC as a premise.
Both approaches leave the signed determinant and exterior
unestimated. TEC13--TEC23's growing moment certificate and finite
Ising limitation are useful subsequent interfaces, not additional
inputs to the present proof.

The further refresh c87b45cd7996e3c28f2086a7e682204387cdc438
also found session 6's concurrent
[quadratic thermal-source control](https://github.com/TheorySwampland/ising-model-cache/blob/c87b45cd7996e3c28f2086a7e682204387cdc438/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/quadratic-thermal-source-control.md),
blob c96f7d4840a6acfc7c7f2150628e8cb857963655.
QT7--QT12 uses the same free-ghost identity and ODE as TSC9--TSC11,
with a GHS-based supersolution; this overlap includes the proof
mechanism, not only the full-source calibration conclusion.
The actual-generator supersolution TSC13 and its integral TSC5
give the refined envelope here without a finite-field GHS step.
QT24--QT27 also treats ordered models with running variance
normalization and a finite free/wired variance certificate.
Those results are compatible with the fixed-normalizer TSC30;
they are credited as concurrent work, not used as premises.
There is no priority claim among these concurrent derivations.

- [CJN]: F. Camia, J. Jiang and C. M. Newman, *Monotonicity of Ursell
  Functions in the Ising Model*, Communications in Mathematical
  Physics (2023), DOI
  [10.1007/s00220-023-04693-x](https://doi.org/10.1007/s00220-023-04693-x).
  Theorem 1, equation (7), was read in the authors'
  [arXiv v2](https://arxiv.org/html/2207.12247v2), dated 7 March 2023.
  Only its finite zero-field fourth-Ursell coupling monotonicity,
  including repeated labels, is adopted.
- [TT]: the exact scores, normalization, diverging reference
  responses, bounded variance coefficient, and determinant identities
  in [thermal-tangent-response.md](thermal-tangent-response.md).
- [CS]: the complete-source collar and its fixed-source-derivative
  remainder in [complete-source-stress-collars.md](complete-source-stress-collars.md).
- [QSC]: the explicit admitted collar radius and error in
  [quantified-stress-collars.md](quantified-stress-collars.md).
- The zero-field GKS and Gaussian magnetic moment bounds are the
  inherited original-spin inputs used in CS and
  [even-core-thermal-envelope.md](even-core-thermal-envelope.md).
  The proof above does not extend them to annealed conditioned or
  disagreement laws.

[CJN]: https://arxiv.org/html/2207.12247v2
[TT]: thermal-tangent-response.md
[CS]: complete-source-stress-collars.md
[QSC]: quantified-stress-collars.md
