# A sharp thermal bracket, adaptive collars, and variance-level tangents

Date: 2026-10-29 (America/Los_Angeles). Fifteenth exploration batch.
Starting main: 6a41cfee1244e2ca767db896370cc0484056e14f.
The complete unit entry was read. These are author-level exploratory
derivations, without independent review, formal certification, or a
literature-priority claim. The original conformal-limit problem remains
open.

## 1. What is obtained

Write \(\beta=\beta_c\) and
\[
\kappa_*=\beta\coth(2\beta).
\tag{TT1}
\]
The finite two-edge response inequality in session 6 [CT6]
gives a concrete upper endpoint for the thermal coefficient in
the original model. It yields three new conclusions.

First, the contact coefficient of [TR] obeys
\[
\kappa_L=\Theta_L/S_L^{\rm nn}
 \le\kappa_*\frac{S_{L+1}^{\rm nn}}{S_L^{\rm nn}}.
\tag{TT2}
\]
Since \(S_L^{\rm nn}\) increases and is at most quadratic,
overshoots of any fixed multiple \((1+\epsilon)\kappa_*\)
are confined to \(O_\epsilon(\log M)\) integer radii up to
\(M\). One can select collars within \(O((\log M)^2)\) of a
prescribed large radius \(M\) for which
\(\limsup\kappa_L\le\kappa_*\). The selection can use the
finite-separation contact calibration already paid in QSC.
Its complete collar radius and error are preserved.

Second, a positive smooth spatial profile admits an exact
finite-scale magnetic-variance calibration. Its coefficient
\(\kappa_R^{\rm var}\) lies in a fixed positive interval,
with
\[
\limsup_{R\to\infty}\kappa_R^{\rm var}\le\kappa_*.
\tag{TT3}
\]
Every fixed coefficient strictly above \(\kappa_*\)
overcompensates the bare trace: its response to each fixed
nonzero real reference magnetic source tends to positive
infinity. This complements TR's negative-infinite bare
response.

Third, one coefficient cancels a family of two-source probes
if and only if explicit response determinants vanish at their
stated scale. Any successful coefficient is unique to the
reciprocal thermal-response scale. The comparison with the
local collar coefficient keeps the calibrated exterior
exactly. None of these results proves convergence of either
coefficient, a critical-surface tangent, or Ward cancellation.

## 2. The finite positive-response cone and its actual grids

The adopted [CT6, CT2] assertion is the following finite-graph
inequality. If \(y\sim x\sim z\), both indicated couplings
are at least \(a>0\), all pair couplings and magnetic fields
are nonnegative, and \(F\) is a spin monomial, then
\[
\operatorname{Cov}(F,\sigma_y\sigma_z)
 \le\coth(2a)\{
  \operatorname{Cov}(F,\sigma_x\sigma_y)
 +\operatorname{Cov}(F,\sigma_x\sigma_z)\}.
\tag{TT4}
\]
It holds for nonnegative linear combinations of monomials.
The source proves it before averaging the agreement/disagreement
partition of two independent replicas. The internal color edge
has coupling \(2a\); its exact edge-removal inequality supplies
the factor \(\coth(2a)\). We adopt that finite theorem, including
its free-boundary scope. The source's critical-curve conclusions
and softened-model conclusions are not used.

Exhaust finite free graphs at the original \(\beta\), with
the tested spins fixed. Thus TT4 is available for the
prescribed state \(\mu\). Let \(a=R^{-1}\), and take a
nonnegative smooth profile \(\rho\). Define centered scores
\[
\begin{split}
A_R&=\frac{\beta}{2}\sum_{i,x}\rho(ax)
       [\sigma_{x-e_i}\sigma_{x+e_i}-G(2e_i)]
       =-\{\mathcal T_a^0(\rho I)-\mu\mathcal T_a^0(\rho I)\},\\
N_R&=\sum_{i,x}\rho(a(x+e_i/2))
       [\sigma_x\sigma_{x+e_i}-G(e_i)]
       =\mathcal H_a(3\rho),\\
\overline N_R&=\sum_{i,x}
       \frac{\rho(ax)+\rho(a(x+e_i))}{2}
       [\sigma_x\sigma_{x+e_i}-G(e_i)].
\end{split}
\tag{TT5}
\]
The second score uses TR's actual bond midpoint. The third
uses the average of the two endpoint profile values.
For compact or Schwartz \(\rho\), all three are bounded
random variables at each fixed mesh: their coefficient
sums are finite.

Apply TT4 at the center of each axial pair and multiply by
its nonnegative profile. Reindexing the two path edges gives
the exact positive-cone inequality
\[
0\le\operatorname{Cov}(A_R,F)
 \le\kappa_*\operatorname{Cov}(\overline N_R,F).
\tag{TT6}
\]
There is no profile replacement in TT6. The right side
contains exactly one half of the sum of the two endpoint
values on each nearest-neighbor bond.

The cone is the cone of nonnegative monomial coefficients;
it is not the set of all pointwise nonnegative functions.
For \(X=\Phi_a(f)\) with \(f\ge0\), it contains \(X^{2m}\).
It also controls \(e^{tX}\), every real \(t\), because the
odd powers have zero covariance with these even scores and
the remaining coefficients are nonnegative. The original
Gaussian source envelope justifies the series.

For a fixed compact complex magnetic-source family
\(Z=\sum_jz_j\Phi_a(f_j)\), the midpoint difference has the
paid bound
\[
\left|\operatorname{Cov}(\overline N_R-N_R,e^Z)\right|
 \le C_{z,f,\rho}\frac{\chi(R)}{R^2}.
\tag{TT7}
\]
It includes every fixed source derivative. Indeed the profile
coefficient in the difference is
\[
\tfrac12[\rho(u-ae_i/2)+\rho(u+ae_i/2)]-\rho(u)
   =O(a^2)
\]
with a fixed Schwartz derivative envelope. The original
coefficientwise local-even source estimate EC, followed by
M0, costs \(Cb_a^2R^3a^2\chi(R)^2\le C\chi(R)/R^2\).
This is the same second-profile-difference budget as TR16.
It is bounded without an additional assumption. By PS2 the
displayed upper budget tends to zero exactly when the plane
atom is zero. This does not assert necessity of that condition
for the particular response itself; the atom's sign is undecided.

## 3. A sharp contact bracket at almost every integer radius

Apply TT4 with local path \(0,e_1,2e_1\), test
\(F=\sigma_z\sigma_y\), and then take the existing
far-spin limit. Translation covariance of the local
coefficient, including the fixed-shift ratio for \(G\),
gives for every \(z\)
\[
c_{2e_1}(z)\le\coth(2\beta)
                  [c_{e_1}(z)+c_{e_1}(z-e_1)].
\tag{TT8}
\]
Repeated magnetic labels are covered by the finite theorem;
there is no excluded fixed core in this upper bound.

Put \(S_L=S_L^{\rm nn}\). Both \(K_{2e_1}(L)\) and
\(K_{2e_1}(L)-e_1\) lie in \(K_{e_1}(L+1)\). Positivity
therefore proves
\[
S_{2e_1}(L)\le2\coth(2\beta)S_{L+1},
\qquad
0<S_0=2[1-G(e_1)]\le S_L\le C(L+2)^2,
\tag{TT9}
\]
and hence TT2. The upper growth bound follows from the
inherited \(c_d(z)\le G(z)+G(z-d)\) and infrared bound.
The divergence \(S_L\to\infty\) is AC1.

Let \(q_L=S_{L+1}/S_L\ge1\). For \(M\ge1\) and
\(\epsilon>0\), telescoping the logarithms gives
\[
\begin{split}
\#\{0\le L\le M:q_L>1+\epsilon\}
 &\le\frac{\log(S_{M+1}/S_0)}{\log(1+\epsilon)}
 \le\frac{C+2\log(M+3)}{\log(1+\epsilon)},\\
\#\{0\le L\le M:\kappa_L>(1+\epsilon)\kappa_*\}
 &\le\frac{C+2\log(M+3)}{\log(1+\epsilon)}.
\end{split}
\tag{TT10}
\]
This does not claim a pointwise limit of \(q_L\) or of
\(\kappa_L\). In particular sparse spikes are not excluded.

Set \(\epsilon_M=1/\log(M+3)\) and select
\[
\ell(M)=\max\{0\le L\le M:q_L\le1+\epsilon_M\}.
\tag{TT11}
\]
For large \(M\) this set is nonempty. TT10 shows
\[
M-\ell(M)\le C(\log(M+3))^2,\qquad
\kappa_{\ell(M)}\le(1+\epsilon_M)\kappa_*.
\tag{TT12}
\]
The first estimate follows because an interval of more
than the total number of bad radii cannot consist entirely
of bad radii. Thus the selected radius tends to infinity
and its ratio to \(M\) tends to one.

### Selection using finite source separation

Take QSC's
\(T_R=\log\log\log R\), choose a sufficiently small
fixed \(\epsilon_*>0\), and let
\[
M_R=\lfloor\epsilon_*T_R^{1/3}\rfloor-1,
\qquad y_R=\lceil R^{1/4}\rceil e_1.
\tag{TT13}
\]
Only sufficiently large \(R\) is relevant. The decrement
leaves the extra collar \(M_R+1\) inside the same admitted
window. QSC12--QSC18, with the individual bounded-record
GOP7 input, give uniformly for \(0\le L\le M_R+1\)
\[
|\widehat S_{L,y_R}-S_L|
 +|\widehat\Theta_{L,y_R}-\Theta_L|
 \le Ce^{-cT_R}.
\tag{TT14}
\]
The maximum over smaller collars introduces no new
probability union bound: each absolute sum has at most
the number of sites in the largest admitted collar.

All denominators \(\widehat S_{L,y_R}\) are positive for
large \(R\), uniformly in this interval, because \(S_L\ge S_0\).
Define
\[
\widehat\ell_R
 =\max\left\{0\le L\le M_R:
 \frac{\widehat S_{L+1,y_R}}{\widehat S_{L,y_R}}
              \le1+2\epsilon_{M_R}\right\}.
\tag{TT15}
\]
Every radius with \(q_L\le1+\epsilon_{M_R}\) qualifies
eventually. Conversely a selected radius satisfies
\(q_L\le1+3\epsilon_{M_R}\) eventually: solve the ratio
identity with the two absolute errors in TT14 and use
\(S_L\ge S_0\). Therefore
\[
\begin{gathered}
\widehat\ell_R=M_R-O((\log(M_R+3))^2),\qquad
\widehat\ell_R\longrightarrow\infty,\\
\limsup_{R\to\infty}\kappa_{\widehat\ell_R}\le\kappa_*,
\qquad
\limsup_{R\to\infty}
  \widehat\kappa_{\widehat\ell_R,y_R}\le\kappa_*.
\end{gathered}
\tag{TT16}
\]
AC/TR supply a common positive lower bound for both
coefficients at these radii. The complete collar error
remains \(Ce^{-cT_R}\), since QSC14 is uniform below
the admitted cap. This applies to either the limiting
contact ratio or its calibrated version, with the
identical coefficient kept in its exterior.

The rule uses finitely separated source expectations in
the original infinite-volume state. It is not a finite
simulation-volume accuracy statement. The adaptive choice
is deterministic; it is not selected from a random spin
configuration. It gives a sharper coefficient bracket
without proving its convergence or its global adequacy.

## 4. A positive global variance coefficient in the actual trace geometry

For the remaining sections choose
\(f_0\in C_c^\infty\), \(f_0\ge0\), nonzero and positive
on an open set containing all additional compact source
supports to be considered. Normalize
\[
b_a=\left[\mu\left(\sum_xf_0(ax)\sigma_x\right)^2\right]^{-1/2},
\qquad X_0=\Phi_a(f_0),\qquad \mu X_0^2=1.
\tag{TT17}
\]
Choose \(\rho\) smooth, positive everywhere, Schwartz,
equal to one on a neighborhood of \(\operatorname{supp}f_0\)
and all additional source supports, and
\(\|\nabla\log\rho\|_\infty<\infty\). Such profiles exist:
smooth a function which is zero on a large ball and grows
linearly outside a larger ball, then exponentiate its negative.
The positive tail is useful for comparing a fixed microscopic
shift of the energy location. It does not change the spin law.

The use of this Schwartz tensor profile is justified directly.
At a fixed mesh, the score sums are absolutely bounded by
their summable coefficients. Smooth compact cutoffs of \(\rho\)
have uniformly bounded weighted derivative seminorms.
The CT/QSC error estimates depend only on those seminorms.
One may first apply their compact-profile identities and
then remove that cutoff at each fixed mesh by dominated
convergence. No continuum cutoff limit is interchanged.

For the scores in TT5, write
\[
a_0(R)=\operatorname{Cov}(A_R,X_0^2),\qquad
n_0(R)=\operatorname{Cov}(N_R,X_0^2),\qquad
\overline n_0(R)=\operatorname{Cov}(\overline N_R,X_0^2).
\tag{TT18}
\]
All are nonnegative. TR's bare response divergence and
positivity imply \(a_0(R)\to\infty\): retain a compact
nonnegative profile below a fixed multiple of \(\rho\)
which equals one on the source support. TT6--TT7 imply
\[
a_0\le\kappa_*\overline n_0,\qquad
|\overline n_0-n_0|\le C\chi(R)/R^2,
\qquad n_0(R)\longrightarrow\infty.
\tag{TT19}
\]

There is also a uniform reverse comparison, with a paid
source-contact term:
\[
n_0(R)\le C a_0(R)+C.
\tag{TT20}
\]
Here is the proof, including the near-root terms. Use AC10
with fixed shapes \(e_i\) and \(2e_i\), translated to a
nearest-neighbor bond rooted at \(r\). If both magnetic
labels \(z,w\) lie outside \(r+B_K\), it compares
\[
\operatorname{Cov}(\sigma_r\sigma_{r+e_i},\sigma_z\sigma_w)
 \le C\operatorname{Cov}
            (\sigma_r\sigma_{r+2e_i},\sigma_z\sigma_w).
\]
The bounded logarithmic gradient gives
\(\rho(a(r+e_i/2))\le C_\rho\rho(a(r+e_i))\),
uniformly in \(r\) and \(R\ge1\). The compared right
side is therefore a fixed multiple of the actual
axial score response.

For an excluded label, say \(z\in r+B_K\), the original
two-cross-pair bound is
\[
0\le\operatorname{Cov}
  (\sigma_r\sigma_{r+e_i},\sigma_z\sigma_w)
 \le G(z-r)G(w-r-e_i)+G(w-r)G(z-r-e_i).
\]
Bound the two nearby Green factors by one. The sum over
the fixed set of \(z\)'s is bounded, the sum over \(w\)
costs \(C\chi(R)\), and there are \(O(R^3)\) possible
root locations near the compact source support. The
complete excluded contribution is at most
\(Cb_a^2R^3\chi(R)\le C\). The case of \(w\) near the
root is identical. This proves TT20 after summing the
three orientations. AC10 is applied to ordinary spin
covariances after free-volume exhaustion; no global
current event is moved through a limit.

Define the actual midpoint variance coefficient
\[
\boxed{\quad
\kappa_R^{\rm var}=\frac{a_0(R)}{n_0(R)},\qquad
0<c\le\kappa_R^{\rm var}
 \le\kappa_*+
           C\frac{\chi(R)}{R^2n_0(R)}
\quad(R\ \hbox{large}).
\quad}
\tag{TT21}
\]
The lower bound uses TT20 and \(n_0\to\infty\).
The upper bound uses TT19. The existing thermal envelope
also gives \(n_0(R)\le C\chi(R)\); no matching lower
growth power is asserted.

The endpoint-averaged version \(a_0/\overline n_0\)
has the exact upper bound \(\kappa_*\), and differs
from TT21 by at most
\[
C\frac{\chi(R)}{R^2n_0(R)}.
\tag{TT22}
\]
If PS2's zero-atom condition holds, this is
\(o(1/n_0)\). Under M0 alone it is only \(O(1/n_0)\);
the exact profile must be retained when a vanishing
response is required.

### Overcompensation has an opposite divergent sign

For each fixed real \(t\ne0\), GKS gives
\(\operatorname{Cov}(N_R,e^{tX_0})
 \ge(t^2/2)n_0(R)\to\infty\).
Combine TT6 and TT7. Every fixed \(\kappa>\kappa_*\)
satisfies
\[
\begin{split}
\operatorname{Cov}(
 \mathcal T_a^0(\rho I)+\kappa N_R,e^{tX_0})
&\ge(\kappa-\kappa_*)
          \operatorname{Cov}(N_R,e^{tX_0})
       -C_{t,\rho}\chi(R)/R^2\\
&\longrightarrow+\infty.
\end{split}
\tag{TT23}
\]
For \(\kappa=0\), TR gives negative infinity. The
positive-cone bound does not decide the sign or size
inside the coefficient interval. The value \(\kappa_*\)
is an upper endpoint inherited from a sharp finite-system
inequality; it is not claimed optimal for the specific
critical three-dimensional state.

## 5. The coefficient is a genuine finite-scale level tangent

At each fixed \(R\), the centered scores \(A_R,N_R\)
are bounded. Define the exactly normalized local
perturbation
\[
d\mu_{R;q,s}
 =\frac{e^{qA_R+sN_R}}{\mu e^{qA_R+sN_R}}\,d\mu.
\tag{TT24}
\]
Near \((q,s)=(0,0)\), its reference variance is real
analytic; spin-flip symmetry keeps the mean zero.
Its derivatives there are \(a_0,n_0>0\).
The implicit-function theorem therefore gives an
analytic local curve \(s_R(q)\) with
\[
\mu_{R;q,s_R(q)}X_0^2=1,\qquad
s_R(0)=0,\qquad s_R'(0)=-\kappa_R^{\rm var}.
\tag{TT25}
\]
The neighborhood may depend on \(R\). For sufficiently
small \(q\ge0\), this also has nonnegative axial and
nearest-neighbor couplings: the latter stay positive
because their base coupling is \(\beta\).

This is a localized variance-level tangent for the
original law, with an absolutely summable spatial
perturbation at each fixed mesh. It is not a homogeneous
critical-curve derivative, a uniform finite-strength
comparison, or a limit of such derivatives. The limit
orders in session 6's CT22 and CT34 are therefore not
identified with TT25.

## 6. A determinant criterion for one coefficient to serve many probes

Let \(f_i,g_i\) be any fixed real compact smooth source
tests with
\[
|f_i|\le M_i f_0,\qquad |g_i|\le M_i f_0,
\qquad F_i=\Phi_a(f_i)\Phi_a(g_i),
\quad F_0=X_0^2.
\]
For a finite family this is arranged by the choice of
\(f_0\); a uniform family must retain a common \(M_i\)
bound and source support. Put
\[
a_i=\operatorname{Cov}(A_R,F_i),\qquad
n_i=\operatorname{Cov}(N_R,F_i),\qquad
D_i=a_i n_0-a_0 n_i.
\tag{TT26}
\]
The pair-energy covariance kernels are nonnegative.
Taking absolute source coefficients therefore gives
\[
|a_i|\le M_i^2a_0,\qquad |n_i|\le M_i^2n_0.
\tag{TT27}
\]
Signed source tests are allowed in this comparison.

For any scalar \(k\), define the actual trace response
\(\mathcal L_i(k)=
 \operatorname{Cov}(\mathcal T_a^0(\rho I)+kN_R,F_i)\).
There are exact identities
\[
\boxed{\begin{split}
\mathcal L_i(\kappa_R^{\rm var})&=-D_i/n_0,\\
\mathcal L_i(k)&=-D_i/n_0+
                      (k-\kappa_R^{\rm var})n_i,\\
\mathcal L_0(k)&=(k-\kappa_R^{\rm var})n_0.
\end{split}}
\tag{TT28}
\]
Consequently the following statements are equivalent:

1. One coefficient \(k_R\), independent of the probe,
   makes every \(\mathcal L_i(k_R)\) tend to zero,
   including the reference \(i=0\).
2. Every \(D_i/n_0\) tends to zero.
3. The canonical coefficient \(\kappa_R^{\rm var}\)
   makes every response tend to zero.

To prove necessity, the reference equation in TT28
gives \(k_R-\kappa_R^{\rm var}=o(1/n_0)\).
TT27 then makes its effect on every other probe \(o(1)\).
Sufficiency is the first identity in TT28.
Replacing every \(o(1)\) by \(O(1)\) gives the analogous
bounded-response equivalence. In particular
\[
\begin{array}{c|c}
\text{required reference response}&
       \text{allowed coefficient difference}\\ \hline
o(1)&k_R-\kappa_R^{\rm var}=o(1/n_0)\\
O(1)&k_R-\kappa_R^{\rm var}=O(1/n_0).
\end{array}
\tag{TT29}
\]
For a whole uniform test family, use uniform determinant
bounds as well as the common domination in TT27.

The determinants are an exact remaining shape condition,
not known to vanish. The reduction prevents a coefficient
chosen separately for each source from being mistaken
for a single thermal direction. It also states the
precision at which an asymptotically successful
coefficient is unique.

## 7. What the local collar coefficient must still accomplish

At any QSC-admitted collar \(L_R\), including TT15's
adaptive choice, write the two-source exterior for the
reference experiment as
\[
E^{\rm cal}_0(R,L_R)
 =\mathcal E_{a,L_R}(\rho I;f_0,f_0)
       +\kappa_{L_R}\mathcal E^{\rm H}_{a,L_R}
                                      (3\rho;f_0,f_0).
\]
The tensor profile is one on the reference support,
so its magnetic contact is exactly six. TR/QSC give
\[
\begin{split}
a_0&=6\Theta_{L_R}
       -\mathcal E_{a,L_R}(\rho I;f_0,f_0)+O(\delta_R),\\
n_0&=6S_{L_R}^{\rm nn}
       +\mathcal E^{\rm H}_{a,L_R}(3\rho;f_0,f_0)
          +O(\delta_R),\qquad \delta_R\le Ce^{-cT_R}.
\end{split}
\tag{TT30}
\]
In particular \(n_0\ge6S_{L_R}^{\rm nn}-C\delta_R\),
because the thermal exterior is nonnegative in this
positive-source experiment. Subtract the two equations:
\[
\boxed{\quad
\kappa_R^{\rm var}-\kappa_{L_R}
 =-\frac{E^{\rm cal}_0(R,L_R)}{n_0(R)}
             +O(\delta_R/n_0(R)).
\quad}
\tag{TT31}
\]
Thus boundedness of this reference exterior is
equivalent to agreement of the local and global
coefficients to \(O(1/n_0)\); vanishing requires
\(o(1/n_0)\). Even their mere convergence to the same
number would not pay this necessary precision.

Together, TT28 and TT31 separate two explicit
remaining quantities: the reference exterior and the
response determinants for the other probes. Neither is
estimated here. If the reference exterior is bounded,
the two coefficients have the same subsequential
limits, but no existence of a limit is supplied.

The finite-separation coefficient obeys only the
already paid weighted estimate
\(|\widehat\kappa-\kappa_L|S_L^{\rm nn}\le Ce^{-cT_R}\).
Its effect on the complete reference response is
therefore bounded by
\[
Ce^{-cT_R}\frac{n_0(R)}{S_L^{\rm nn}}.
\tag{TT32}
\]
The ratio is at least a positive constant and has no
proved suitable upper bound. The adaptive selection in
TT15 does not repair this amplification issue. As in TR,
each finitely calibrated observable must be compared
with the exterior carrying its identical coefficient.

## 8. Relation to normalized shape response and the remaining gap

For a complete finite magnetic source \(Z\), write
\[
\mathscr C_R(Q;Z)=
 \operatorname{Cov}(Q,e^Z)
 -\tfrac12\operatorname{Cov}(Q,X_0^2)\,\mu[Ze^Z].
\tag{TT33}
\]
This is the exact own-reference-variance normalized
response used in session 8 [TQ], specialized to the
present bounded spatial scores. No temporal quotient
theorem is needed for this algebraic identity.
At the variance coefficient,
\[
\begin{split}
\mathscr C_R(A_R;Z)
 -\kappa_R^{\rm var}\mathscr C_R(N_R;Z)
 &=\operatorname{Cov}
           (A_R-\kappa_R^{\rm var}N_R,e^Z)\\
 &=\frac{n_0\operatorname{Cov}(A_R,e^Z)
          -a_0\operatorname{Cov}(N_R,e^Z)}{n_0}.
\end{split}
\tag{TT34}
\]
The normalization term cancels because the reference
variance derivative is exactly zero. Each individual
normalized response already has zero quadratic
coefficient for \(Z=zX_0\), regardless of \(Q\).
Accordingly, a normalized shape estimate alone does
not determine the variance tangent in TT25.

TT34 is an exact complete-source determinant identity.
The automatic domination TT27 was proved for two-source
probes. Extending its coefficient-stability implication
to a whole complex source compact additionally needs
a bound on
\(\operatorname{Cov}(N_R,e^Z)/n_0(R)\), or a direct
estimate of the complete-source determinant. The
ordinary thermal envelope is only \(C\chi(R)\);
divergence of \(n_0\) gives no such uniform ratio bound.
No fixed-amplitude source theorem is inferred from TT28.

The new usable results are the explicit upper
coefficient bracket, a finite-separation rule selecting
large collars within that bracket, a genuine localized
variance-level tangent, and the reciprocal-response
determinant criterion. The signed exterior, coefficient
limits, unrestricted source cancellation, conservation,
and the original non-Gaussian conformal-limit proposition
remain open.

## Sources and exact adoption scope

- [CT6], session 6, critical-tangent-geometry, blob
  7ee2690b190a215ce97112de7c67ecceaf141515 at the starting
  snapshot: the complete note was read. Only its finite
  two-edge theorem CT2, proved in CT6--CT12, is adopted
  for TT4. Its finite variance-calibration and actual
  critical-curve limit orders are explicitly distinguished
  from the localized tangent here.
- [AC], AC1--AC10: nonsummability, two-sided fixed-pair
  contact comparison, and the finite outside-core spin
  covariance comparison used in TT20. The inherited
  local surgery is not independently reconstructed.
- [TR], TR1--TR20 and TR22--TR27: bare divergence,
  bounded response budgets, actual thermal midpoint,
  and complete two-source collar decomposition.
- [QSC], QSC12--QSC20: adopted original-Ising GOP7,
  uniform per-record error, full collar budget, and
  finite-separation axial/NN calibration. Its pin
  remains fda7cbce9b472820753016f19dd642be9f3b9b9c.
- [EC] and [PS]: the original thermal source envelope
  and the plane-atom susceptibility criterion for the
  separate midpoint-difference budget.
- [TQ], session 8, blob 21eb7aa076bc42319d803cbeb8b9e6bf991c7ab5
  at the starting snapshot, was read in full. Its
  normalized response definition motivates TT33.
  Its translation-covariant complete-interaction
  temporal theorem is not applied to the present
  mesh-dependent localized trace scores without
  its own required hypotheses.

[CT6]: https://github.com/TheorySwampland/ising-model-cache/blob/6a41cfee1244e2ca767db896370cc0484056e14f/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/critical-tangent-geometry.md
[TQ]: https://github.com/TheorySwampland/ising-model-cache/blob/6a41cfee1244e2ca767db896370cc0484056e14f/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/thermal-response-quotient.md
[AC]: axial-contact-response.md
[TR]: trace-contact-renormalization.md
[QSC]: quantified-stress-collars.md
[EC]: even-core-thermal-envelope.md
[PS]: plane-spectral-response.md

## Sixteenth-batch continuation: complete-source calibration

[Thermal source calibration](thermal-source-calibration.md),
TSC2--TSC18, closes the full-source domination gap left after TT34:
for \(|H|\le Mf_0\),
\(|\operatorname{Cov}(N_R,e^{\Phi_a(H)})|\le B(M)n_0\),
with every fixed complex-source derivative controlled at the same
reference-response scale. The proof uses the finite fourth-Ursell
coupling monotonicity of Camia--Jiang--Newman, a ghost-spin identity,
and the original zero-field magnetic envelope, with the finite-volume
and summable-score limits explicitly ordered.

TSC19--TSC24 extends the raw determinant criterion and reciprocal
precision \(o(1/n_0)\) to complete sources when the reference variance
probe is included; a normalized shape quotient alone does not give
that necessity. TSC28--TSC29 gives the stable canonical exterior
\(E^{\rm cal}(H)-E_0^{\rm cal}n_R(H)/n_0+O_M(\delta_R)\),
including all fixed derivatives and without a \(\chi(R)/n_0\)
amplifier. Signed determinant cancellation, convergence of the
coefficient, and the exterior Ward limit remain open.
