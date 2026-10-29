# Complete quasilocal color reduction with a uniform hardening cost

Date: 2026-10-28, America/Los_Angeles. Eighth exploration batch,
starting at main 534333a2609094e7afb9df3a50a9d7817a4a6dd9.
The root guide and unit ENTRY.md were read in full. Other units
remain read-only. These are author derivations, not an independent
review or a literature-priority claim.

## 1. Result and what is genuinely added

Session 8's six-neighbor theorem SN17--SN18 gives a product bound
for connections carried by distinct actual annealed FK clusters.
This note extends its color argument to a complete quasilocal
observable without enumerating its Fourier coefficients or
discarding higher hardening orders.

The relevant consequence concerns the conditional mean of the
exact radial velocity. At the actual critical quartic state,
write \(\tau=1/g\), \(s_x=\operatorname{sign}\phi_x\), and
\(\bar v_{\tau,x}(s)=E[v_\tau(\phi_x)\mid s]\). Let \(P_1\)
be the orthogonal projection onto first-degree cluster colors,
conditional on the actual amplitudes and FK bonds. Then
\[
 \boxed{
 \left\|\sum_xu_x(I-P_1)\bar v_{\tau,x}\right\|_2^2
 \le C\tau^2\log(2+R)\|u\|_2^2}
 \tag{QC1}
\]
when \(u\) is supported in a box of diameter \(CR\). The
constant can be uniform for all sufficiently small softness
at the respective actual critical parameters. The same
bound, with a profile-dependent constant, holds for
\(u_x=f(x/R)\) with a fixed Schwartz \(f\).

The complete conditional mean is retained. Only its first-color
part remains after division by a magnetic standard deviation:
\[
 \frac{\|(I-P_1)\bar v_{\tau,u}\|_2}{\sqrt{V_\phi(u)}}
 \le C\tau
       \sqrt{\frac{\log(2+R)}{\chi_{\rm eff}^\phi(u)}},
 \qquad
 \chi_{\rm eff}^\phi(u)=\frac{V_\phi(u)}{\|u\|_2^2}.
 \tag{QC2}
\]
For the last formula use a nonzero nonnegative reference
profile, or a signed source whose variance appears explicitly.
The estimate does not assert a variance lower bound for
every signed source.

There is an important prior overlap. The raw one-site velocity
\(v_\tau(\phi_x)=s_xv_\tau(|\phi_x|)\) is itself first-color.
Consequently QG16 already gives
\[
 \|(I-P_1)\bar v_{\tau,u}\|_2
 \le C\tau^{-1/2}\|u\|_2.
 \tag{QC3}
\]
Thus fixed-\(g\) vanishing of this sector was already available.
The new content in QC1 is its coefficient \(O(\tau)\), uniform
toward the hard endpoint, in place of a divergent
\(O(\tau^{-1/2})\) coefficient, together with a general
quasilocal theorem. The surviving first-color geometric
marks are not proved scalar.

## 2. Actual joint law and the inherited connection inequality

Use the critical free state of the physical nearest-neighbor
quartic law
\[
 d\mu_g(\phi)\ \propto\
 \exp\left\{\beta_c(g)\sum_{\{x,y\}}\phi_x\phi_y
                    -g\sum_x(\phi_x^2-1)^2\right\}d\phi.
 \tag{QC4}
\]
Its actual amplitude/FK representation has amplitudes
\(r_x=|\phi_x|\), a bond partition, and independent fair
cluster colors \(\varepsilon_C\). Thus
\(\phi_x=r_x\varepsilon_{C(x)}\) and
\(s_x=\varepsilon_{C(x)}\).
All critical clusters are finite; these statements and the
finite-volume passage are paid in QCP and SN.

Write \(G_s(x,y)=E[s_xs_y]\). The inherited distinct-cluster
bound is, for every finite list of pairs,
\[
 \Pr(a_i\leftrightarrow b_i\ \forall i,\
             C(a_1),\ldots,C(a_k)\text{ distinct})
 \le\prod_{i=1}^kG_s(a_i,b_i).
 \tag{QC5}
\]
It holds first in every finite free graph, retaining that
graph's two-point function on the right, and then at the
actual critical free limit. It is not a BK inequality for
arbitrary disjoint increasing events.

At the critical parameters used below,
\[
 G_s(x,y)\le\frac{C}{1+|x-y|_\infty}.
 \tag{QC6}
\]
Uniformity in sufficiently large \(g\) follows from SW8,
\(G_s\le(16/3)G_\phi\), and the uniform physical
infrared/MMS inputs in QB14--QB16: set the smaller
susceptibility radius there to one, whose mass is uniformly
bounded by the local moment bound. The actual critical
couplings stay in a positive compact interval. The new
argument needs only QC5 and QC6, not a critical exponent.

Given the amplitudes and bonds, let \(P_j\) project onto
the degree-\(j\) Walsh characters of the distinct cluster
colors. These are conditional orthogonal projections and
therefore also contractions on the full joint \(L^2\)
space. A globally odd sign observable has only odd degrees.
Define \(P_{\ge k}=\sum_{j\ge k}P_j\).

## 3. A support-size bound without color enumeration

Let \(O_S\) and \(O_T\) be real bounded sign observables
supported in finite nonempty sets \(S,T\). They need not
have positive coefficients. Let \(x+S\) and \(y+T\) be
their translated supports. Then
\[
 \begin{split}
 &\left|E\left[
 (P_{\ge k}O_{S,x})(P_{\ge k}O_{T,y})\right]\right|\\
 &\qquad\le
 \|O_S\|_\infty\|O_T\|_\infty
 \Pr\{\text{at least }k\text{ distinct clusters meet both supports}\}.
 \end{split}
 \tag{QC7}
\]
Indeed conditional color orthogonality makes the covariance
a sum over the same characters appearing in both expansions.
Every such character of degree at least \(k\) uses at least
\(k\) clusters common to the two supports. If there are
fewer, the sum is zero. Otherwise conditional Parseval and
Cauchy--Schwarz bound its absolute value by
\(\|O_S\|_\infty\|O_T\|_\infty\).
There is no factor exponential in the number of sites.

Choose one endpoint in each support from each of \(k\)
common clusters, and apply QC5. The finite-graph version is
the explicit bound
\[
 \begin{split}
 \left|E[
 (P_{\ge k}O_S)(P_{\ge k}O_T)]\right|
 \le{}&\|O_S\|_\infty\|O_T\|_\infty\\
 &{}\times\min\left\{1,
 \sum_{\substack{a_1,\ldots,a_k\in S\\
                  b_1,\ldots,b_k\in T}}
                 \prod_{i=1}^kG_{s,G}(a_i,b_i)\right\}.
 \end{split}
 \tag{QC8}
\]
The endpoint sum deliberately overcounts; repeated endpoint
choices can be retained because every term is nonnegative.
This formula is valid without an infrared bound, with the
original finite free-graph correlations.

For the infinite critical bound, anchor \(S,T\) at the
origin and put \(d_S=\operatorname{diam}_\infty S\).
If \(|x-y|_\infty\ge2(d_S+d_T+1)\), QC6 bounds every
factor in QC8 by \(C/(1+|x-y|_\infty)\). There are at
most \(|S|^k|T|^k\) endpoint choices. At smaller
separations, use QC7's trivial probability bound one.
Both regions give
\[
 \left|E[
 (P_{\ge k}O_{S,x})(P_{\ge k}O_{T,y})]\right|
 \le\frac{C_k\,M_k(S)M_k(T)
                 \|O_S\|_\infty\|O_T\|_\infty}
                {(1+|x-y|_\infty)^k},
 \quad
 M_k(S)=|S|^k(1+d_S)^k.
 \tag{QC9}
\]
For the near region use
\(1+d_S+d_T\le(1+d_S)(1+d_T)\).
This support dependence is polynomial.

## 4. Complete quasilocal sums

Suppose a translation-covariant record has an absolutely
convergent anchored expansion
\[
 O_x=\sum_{S\ni0}O_{S,x},\qquad
 \mathcal N_k(O):=
 \sum_{S\ni0}M_k(S)\|O_S\|_\infty<\infty .
 \tag{QC10}
\]
All supports may be taken finite and connected. A complete
exponentially weighted support norm supplies QC10, since
\(d_S\le|S|-1\) and a fixed exponential absorbs the displayed
polynomial. If \(O\) is odd or even, symmetrize each term to
the same parity; this preserves its support and does not
increase its sup norm.

Apply QC9 to partial sums. Absolute summability and the
\(L^2\) contraction of the conditional color projection
allow passage to the complete record:
\[
 \boxed{
 |E[(P_{\ge k}O)_x(P_{\ge k}O)_y]|
 \le\frac{C_k\mathcal N_k(O)^2}
               {(1+|x-y|_\infty)^k}.}
 \tag{QC11}
\]
The same proof gives the bilinear estimate with
\(\mathcal N_k(O)\mathcal N_k(\widetilde O)\).

For an odd record, \(P_{\ge3}O=O-P_1O\).
For an even record, \(P_{\ge4}O=O-P_0O-P_2O\).
Consequently a source supported in a box of diameter \(CR\)
satisfies
\[
 \begin{aligned}
 \|(I-P_1)O_u\|_2^2
     &\le C\mathcal N_3(O)^2\log(2+R)\|u\|_2^2
                              &&(O\text{ odd}),\\
 \|(I-P_0-P_2)O_u\|_2^2
     &\le C\mathcal N_4(O)^2\|u\|_2^2
                              &&(O\text{ even}).
 \end{aligned}
 \tag{QC12}
\]
These are the three-dimensional sums of \(r^{-3}\) and
\(r^{-4}\), respectively. For a fixed Schwartz profile,
the standard absolute discrete autocorrelation bound
\[
 \sum_x|f(x/R)f((x+z)/R)|
 \le C_{f,M}R^3(1+|z|/R)^{-M}
 \tag{QC13}
\]
gives the same conclusions with a profile-dependent constant.

The even formula retains both its geometry-only part \(P_0O\)
and its two-color part \(P_2O\). Neither is asserted small.
Its higher-color correction is exactly orthogonal to every
physical quadratic observable \(\phi_a\phi_b\), including
repeated sites: conditionally that observable has only
degrees zero and two. This orthogonality does not estimate
the surviving low-color response.

## 5. Application to every order of the conditional velocity

Session 7's complete mean-velocity expansion is
\[
 \bar v_{\tau,x}(s)=
 \frac{\beta_c(g)\sum_{y\sim x}s_y-3s_x}{16}
                        +\mathcal R_{\tau,x}(s),
 \qquad
 \sup_x\sum_{S\ni x}e^{\kappa|S|}
              \|\mathcal R_{\tau,x;S}\|_\infty\le C_\kappa\tau .
 \tag{QC14}
\]
This is QG18--QG19, not a finite hardening truncation.
The displayed linear combination of spins is first-color
exactly. Also
\(\mathcal N_3(\mathcal R_\tau)\le C\tau\), by QC10.
Apply the odd case of QC12 only to the complete remainder:
this proves QC1.

For comparison, the earlier estimate QC3 follows directly
from
\[
 P_{\ge3}\bar v_{\tau,u}
 =P_{\ge3}[\bar v_{\tau,u}-v_{\tau,u}],
 \qquad P_{\ge3}v_{\tau,u}=0,
 \tag{QC15}
\]
and QG16. Both bounds remain available:
\[
 \boxed{
 \|P_{\ge3}\bar v_{\tau,u}\|_2
 \le C\min\{\tau\sqrt{\log(2+R)},\tau^{-1/2}\}\|u\|_2.}
 \tag{QC16}
\]
The two estimates have distinct useful ranges. In particular
the new one is uniform as \(\tau\downarrow0\) and its
coefficient vanishes there. Optimizing their minimum also gives
the uniform, weaker envelope
\(C[\log(2+R)]^{1/6}\|u\|_2\) over
\(0<\tau\le\tau_0\).

At each fixed \(g\), the existing positive-bump physical
susceptibility lower bound gives
\(\chi_{\rm eff}^\phi(f(\cdot/R))\ge c_{g,f}R^{4/3}\).
Thus QC2 is at most
\(C_{g,f}\tau R^{-2/3}\sqrt{\log(2+R)}\).
Uniformity of that particular lower-bound constant in \(g\)
is not needed or asserted here. QC2 itself retains the
actual susceptibility and its uniform numerator estimate.

### 5.1 The exact physical scalar determinant that remains

Let \(u\ge0\), \(X_u=\sum_xu_x\phi_x\), and \(V=EX_u^2>0\).
Write
\[
 P_1\bar v_{\tau,u}=\sum_C a_C(u)\varepsilon_C,\qquad
 X_u=\sum_C M_C^\phi(u)\varepsilon_C,\quad
 M_C^\phi(u)=\sum_{x\in C}u_xr_x.
 \tag{QC17}
\]
Then for every scalar \(c\),
\[
 \boxed{
 E(\bar v_{\tau,u}-cX_u)^2
 =E\sum_C[a_C(u)-cM_C^\phi(u)]^2
                    +\|P_{\ge3}\bar v_{\tau,u}\|_2^2.}
 \tag{QC18}
\]
This is conditional orthogonality, not an assumption of
independent geometry and amplitudes. The optimal coefficient is
\[
 c_u=\frac{E\sum_Ca_C(u)M_C^\phi(u)}{V}.
 \tag{QC19}
\]
QC1 pays the second term of QC18 after magnetic
normalization, with the improved softness coefficient.
Concentration of the first-color geometric ratios, and
a source-independent limit of \(c_u\), remain unproved.

The projection can also be returned to the actual physical
probability space. Set
\[
 \widehat v_x(\phi)=E[P_1\bar v_{\tau,x}\mid\phi],
 \qquad
 h_x^\phi=\bar v_{\tau,x}-\widehat v_x(\phi).
 \tag{QC20}
\]
Then conditional contraction and color orthogonality give
\[
 \|h^\phi_u\|_2\le\|P_{\ge3}\bar v_{\tau,u}\|_2,\qquad
 E[h_x^\phi\phi_y]=E[h_x^\phi s_y]=0 .
 \tag{QC21}
\]
These are actual physical-space observables. They can depend
on whole-cluster information after the bonds are integrated out;
no quasilocal or summed-oscillation bound for the new projected
records is asserted.

## 6. Consequences for source insertions, and the calibration boundary

At the actual critical state, fix a positive reference source
\(w_R\) of scale \(R\), put \(V=EX_{w_R}^2\), and consider
physical sources \(Y=X_u/\sqrt V\), with
\(|u|\le T w_R\). Physical GHS gives a uniform bound on
\(Ee^{2Y}\), while symmetry and Jensen give \(Ee^Y\ge1\).
For another coefficient vector \(z\), write
\(h^\phi_z=\sum_xz_xh_x^\phi\).
Therefore QC21 and Cauchy--Schwarz imply
\[
 \left|E_Y\frac{h^\phi_z}{\sqrt V}\right|
 \le C_T\tau\sqrt{\frac{\log(2+R)}
                              {\chi_{\rm eff}^\phi(w_R)}}
 \qquad (|z|\le w_R).
 \tag{QC22}
\]
Thus the full bounded physical-source insertion of the removed
sector is small; this is not restricted to a finite Taylor jet.
The same argument without conditioning on \(\phi\) applies
to the joint-space higher-color correction.

For normalized polynomial source transport, apply
Cauchy--Schwarz to the higher-color source sum and the
remaining physical factors. The physical GHS moment envelope
and QG26 then show that replacing the velocity insertion by
its complete first-color conditional-mean insertion costs at most
\[
 C_p\left[
 (\chi_{\rm eff}^\phi(w_R))^{-1}
 +\tau\sqrt{\frac{\log(2+R)}
                         {\chi_{\rm eff}^\phi(w_R)}}\right].
 \tag{QC23}
\]
The first term is the inherited conditional radial-noise
cost. The second is the present bound. The replacement
is an equality of expectations up to the stated error;
no new Markov generator or coupling path is being defined
by the projected cluster marks.

The spatial rates in QC1--QC23 use actual critical states.
They do not automatically hold along every finite
pressure-calibrated curve from PH5. The general finite
bound QC8 remains available there, but its actual
three-connection sum still needs control if the parameters
leave a quantitatively paid critical tube. Qualitative
critical selection is insufficient for that substitution.

Nor does this remove the conditional mean's first-color
part or the interaction-score term in PCt19. In particular
the hardening-uniform improvement is not a proof of
fixed-strength scalar matching, an Ising amplitude limit,
or the full conformal-limit proposition.

## 7. Dependencies and provenance

* Session 8,
  [six-neighbor-projection.md](../../critical-3d-ising-conformal-limit-phase-2-session-8/work/six-neighbor-projection.md),
  blob c255f0d752867ccc456dc7a4f3bd4dcdbd72dc7e.
  SN17--SN18 are the actual distinct-cluster product theorem.
  SN24--SN27 prove its earlier application to the specified
  six-neighbor record. The new steps here are the
  Parseval/support bound QC7--QC9, complete quasilocal
  summation, and the improved softness dependence for
  the full conditional mean velocity.
* Session 7,
  [quadratic-response-geometry.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/quadratic-response-geometry.md),
  blob ce5de1e3aac27d18d8bbd767d6c13884c437c8d5.
  QG16, QG18--QG19 and QG26 are the inherited conditional
  noise, complete mean-velocity expansion and polynomial
  contact-cost inputs. The fixed-\(g\) implication QC3
  is explicitly credited to them.
* Session 7,
  [susceptibility-adaptive-window.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/susceptibility-adaptive-window.md),
  blob 08cb07d1388430b3a9c05c7d899d1bcb28107c97, SW7--SW8;
  [quartic-boundary-capture.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/quartic-boundary-capture.md),
  blob a8e149ebb2f755967b6f66a17b592396b695ddf9, QB14--QB16.
  These give the uniform sign/physical comparison and
  actual-critical spatial bounds used in QC6.
* Session 8's
  [moderate-quartic-score-transport.md](../../critical-3d-ising-conformal-limit-phase-2-session-8/work/moderate-quartic-score-transport.md),
  blob b5851dcc10e00e7d122c8177e1565a8d8644a9c0, MS6,
  records the existing fixed-\(g\) positive-bump variance
  lower bound used only for the optional explicit
  \(R^{-2/3}\sqrt{\log R}\) rate.
* [pressure-calibration-contact.md](pressure-calibration-contact.md),
  PCt19--PCt28, retains the exact interaction/mean-velocity
  residual and its relative critical-tube obligation.
  The present actual-critical estimate does not silently
  supply a uniform estimate along those calibrated paths.

No limiting IIC coefficient or critical exponent is imported.
The original fixed model and its normalization requirements
remain unchanged.

## Ninth-batch continuation

[One-source scalar projection](gaussian-scalar-projection.md)
shows that one Gaussian regression experiment suffices for
whole-Schwartz strong matching of the actual critical quartic
field and its own sign marginal. Its exact spectral phase
bounds separate a vanishing projection residual from the signed
drift needed for a fixed scalar. The remaining cluster coefficient
need not be controlled separately for every source shape, but
its one-Gaussian concentration and amplitude are still unproved.
This is not a comparison with the original Ising sign law.
