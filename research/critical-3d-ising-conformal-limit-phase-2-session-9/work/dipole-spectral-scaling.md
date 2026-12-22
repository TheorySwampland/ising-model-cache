# Dipole spectral scaling and weak spectral cancellation

Date: 2026-10-29 (America/Los_Angeles). Sixteenth exploration batch.
Starting main: `be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1`.
The unit entry was reread in full. These are author-level exploratory
derivations, without independent review, formal verification, or a
claim of literature priority. The original conformal-limit problem
remains open.

## 1. Advances and the remaining coefficient

All objects below belong to the original critical free, zero-field,
nearest-neighbor hard-spin Ising state. There are three advances.

1. The susceptibility-normalized positive joint transverse/transfer
   measures are compact, with uniform normal-energy bounds. This gives
   a quantitative statement before any bulk scaling limit is assumed:
   a fixed reflected root of normal height \(a\) has \(a\) times the
   unit-root response to a smooth transverse packet, with error
   \(O(R^{-1})\) at macroscopic normal heights.
2. A merely distributional two-point profile determines the entire
   limiting positive joint spectral measure. For a radial power
   profile, the measure is explicit and is supported on
   \(\lambda\ge|\xi|\). Normal-height derivatives of smooth transverse
   packets converge locally uniformly. No differentiated or
   quantitative bulk error is assumed.
3. A new sufficient descendant criterion uses weak cancellation of
   complex signed joint measures weighted by \((1+\lambda)^{-2}\).
   The normal energy is compactified at infinity, so a possible
   contact contribution is retained. The reflected source difference
   pays this weight exactly. The criterion allows cancellations that
   TS23's uniform tail-\(L^2\) trace excludes.

The radial bulk profile and the new signed cancellation criterion are
not proved for the actual Ising model/vector. In particular the
positive two-point spectral limit alone does not determine the local
odd-vector coefficient. All descendant conclusions here concern one
external spin, not a complete magnetic exponential.

## 2. Normalization and positive joint compactness

Retain [TS]'s notation
\[
 k(n,z)=\frac{G(n-1,z)-G(n+1,z)}2,\qquad
 \mathsf S_n(p)=\sum_z e^{ip\cdot z}k(n,z)
              =\int_{[0,1]}t^{n-1}\,d\vartheta_p(t).
\]
Thus \(k\ge0\), \(0\le\mathsf S_n(p)\le S_n:=\mathsf S_n(0)\),
and [PS12] gives
\[
 S_n\le C\frac{\chi(3n)}{n^2}.
\]
Let
\[
 \mathfrak a_R=\frac{R^2}{\chi(R)},\qquad
 \mathcal G_R=\frac1{\chi(R)}\sum_{x\in\mathbb Z^3}
                                      G(x)\delta_{x/R}.
 \tag{DSS1}
\]
Spatial MMS, already adopted in [PS] and [DP], implies
\[
 \chi(LR)\le C(1+L)^3\chi(R),\qquad L\ge1.
 \tag{DSS2}
\]
For completeness, for \(|x|_\infty>R\), average the MMS inequality
\(G(x)\le G(y)\) over \(|y|_\infty\le R/3\). This bounds \(G(x)\)
by \(C\chi(R)/R^3\). Summing an outer cube proves DSS2; small
integer radii are absorbed in the constant. Consequently
\(\mathcal G_R\) are uniformly bounded positive tempered measures.

Use \(\xi=Rp\) and \(\lambda=-R\log t\). Define
\[
 \boxed{
 d\Theta_R(\xi,\lambda)
 =\mathfrak a_R\,\mathbf1_{\{\xi\in R[-\pi,\pi]^2\}}
   \frac{d\xi}{(2\pi)^2}
   (-R\log)_*\bigl(\mathbf1_{\{t>0\}}d\vartheta_{\xi/R}(t)\bigr).
 }
 \tag{DSS3}
\]
The discarded \(t=0\) mass contributes only to the first dipole
row. Finite normal rows are treated explicitly below, not passed
through this change of variables.

For every \(L\ge0\), uniformly in allowed \(\xi\) and \(R\ge1\),
\[
 \boxed{
 \mathfrak a_R\vartheta_{\xi/R}
             \{t>0:-R\log t\le L\}\le C(1+L)^2.
 }
 \tag{DSS4}
\]
Indeed, if \(R/(1+L)\ge1\), choose
\(n=\lceil R/(1+L)\rceil\). On the indicated set,
\(t^{n-1}\ge e^{-1}\). Its mass is at most \(eS_n\), and PS12
and DSS2 give DSS4. If \(R/(1+L)<1\), use
\(\mathfrak a_RS_1\le CR^2\le C(1+L)^2\).

In particular, for any bounded measurable \(K\subset\mathbb R^2\),
\[
 \Theta_R(K\times[0,L])\le C|K|(1+L)^2,\qquad
 \int_{K\times[0,\infty)}\lambda^m e^{-a\lambda}\,d\Theta_R
                   \le C_{K,m,a},\quad a>0.
 \tag{DSS5}
\]
Here and below Lebesgue factors can be absorbed in constants.
These are joint, normalized bounds, stronger for compactness
purposes than applying TS10 and then multiplying by the possibly
divergent \(\mathfrak a_R\). They imply subsequential vague
compactness of positive \(\Theta_R\), polynomial growth, and
uniform exponentially weighted energy tails. Every limit has a
transverse Lebesgue disintegration; DSS4 excludes concentration
onto a single \(\xi\) slice in this joint normalization.

For \(\psi\in C_c^\infty(\mathbb R^2)\), put
\[
 \check\psi(z)=\int e^{i\xi\cdot z}\psi(\xi)\frac{d\xi}{(2\pi)^2},
 \qquad
 F_R(s,\psi)=\int e^{-s\lambda}\psi(\xi)\,d\Theta_R,
 \quad s>0.
 \tag{DSS6}
\]
For \(R\) large enough to contain the support of \(\psi\), and
\(n\ge2\),
\[
 F_R((n-1)/R,\psi)
  =\mathfrak a_R\sum_z\check\psi(z/R)k(n,z).
 \tag{DSS7}
\]
DSS5 bounds every \(\partial_s^mF_R\) uniformly on compact
subintervals of \(s>0\). This is a conclusion about smooth
transverse packets. It does not assert pointwise convergence
at a specified transverse momentum or lattice endpoint.

### A uniform source-weighted positive mass bound

There is also the stronger integrated bound
\[
 \boxed{
 \int_{\{|\xi|\le K\}}\frac{d\Theta_R}{(1+\lambda)^2}
                                      \le C_K.
 }
 \tag{DSS8}
\]
Choose \(a\in C_c^\infty\), \(a\ge0\), \(a\ge1\) on the specified
\(\xi\) ball, with \(\check a=q\ge0\); as in TS26 one can take
\(a=b*b\) with \(b\) real, even, nonnegative, and sufficiently
wide. Let \(H(s)=se^{-s}\). The exact series
\[
 \frac1R\sum_{n\ge1}H(n/R)e^{-(n-1)\lambda/R}
 =\frac{e^{-1/R}}{R^2(1-e^{-(1+\lambda)/R})^2}
 \ge\frac{e^{-1}}{(1+\lambda)^2}
\]
and positivity reduce DSS8 to
\[
 \frac R{\chi(R)}
       \sum_{n\ge1}H(n/R)\sum_zq(z/R)k(n,z)\le C.
\]
This is DP23/TS26's exact normal summation by parts and weighted
susceptibility budget. The \(t=0\) term of the series, if added,
is nonnegative and harmless. DSS8 alone does not imply that its
weighted mass is tight as \(\lambda\to\infty\).

## 3. A fixed reflected root has a universal smooth-packet coefficient

Fix \(x=(a,b)\in\mathbb Z_{>0}\times\mathbb Z^2\), and write the
positive reflected kernel from DP9 as
\[
 K(x,(n,z))
 =\tfrac12\{G(n-a,z-b)-G(n+a,z-b)\}.
\]
For \(n\ge a\), exact telescoping gives
\[
 K(x,(n,z))
       =\sum_{j=0}^{a-1}k(n-a+1+2j,z-b).
 \tag{DSS9}
\]
Fix \(0<s_0<s_1<\infty\) and a smooth compact Fourier packet
\(\psi\). Then
\[
 \boxed{
 \sup_{\substack{n\in\mathbb Z\\s_0\le n/R\le s_1}}
 \left|\mathfrak a_R\sum_z\check\psi(z/R)
             \{K(x,(n,z))-a\,k(n,z)\}\right|
                                      \le\frac{C_{x,\psi,s_0,s_1}}R .
 }
 \tag{DSS10}
\]
To prove it, Fourier transform DSS9. Its \(j\)-th summand is
\[
 F_R\bigl((n-a+2j)/R,\ e^{i\xi\cdot b/R}\psi(\xi)\bigr).
\]
Compare with \(F_R((n-1)/R,\psi)\). The normal arguments differ
by \(O_x(R^{-1})\); the transverse multiplier differs from one
by \(O_{b,\psi}(R^{-1})\). DSS5 bounds the required first normal
derivative and the zeroth moment, uniformly on \(s\ge s_0/2\).
Sum the \(a\) errors.

No bulk-profile, endpoint-density, or ratio-limit hypothesis is
used in DSS10. A ratio tends to \(a\) whenever the chosen packet's
normalized unit-root response has a nonzero limiting denominator.
There is no claim about a ratio with a possibly vanishing packet
denominator or about individual transverse lattice points.

This narrows the folded pinning problem DP31: microscopic root
locations have the universal height coefficient in these
macroscopic packet experiments. The bounded conditional cluster
mark in DP31 still has to be controlled; DSS10 does not average
that random mark or turn it into a constant.

## 4. A distributional bulk profile determines the spectral limit

Assume along a specified sequence \(R\to\infty\) that
\[
                 \mathcal G_R\longrightarrow C
                           \quad\hbox{in }\mathcal S'(\mathbb R^3).
 \tag{DSS11}
\]
No rate, differentiability, radiality, or pure-power normalization
is part of this assumption. The limit is positive and even in the
normal coordinate. There is a unique positive joint measure
\(\Theta_C\) such that
\[
 \Theta_R\longrightarrow\Theta_C\quad\hbox{vaguely},\qquad
 F_R(\,\cdot\,,\psi)\longrightarrow
 F_C(\,\cdot\,,\psi):=\int e^{-s\lambda}\psi(\xi)\,d\Theta_C
                   \quad\hbox{in }C^\infty_{\rm loc}((0,\infty)).
 \tag{DSS12}
\]
The conclusion is along the same sequence as DSS11.

Here is the identification and uniqueness proof. Define the positive
half-space measures
\[
 \mathcal K_R=\frac R{\chi(R)}
       \sum_{n\ge1,z}k(n,z)\delta_{(n/R,z/R)}.
 \tag{DSS13}
\]
If \(F\) is a smooth Schwartz function odd in its normal coordinate,
exact reindexing gives
\[
 \left\langle\mathcal K_R,F|_{\{s>0\}}\right\rangle
  =\frac12\langle\mathcal G_R,D_{1,R}F\rangle,\qquad
 D_{1,R}F(x)=\frac R2
       \{F(x+e_1/R)-F(x-e_1/R)\}.
 \tag{DSS14}
\]
Its sums are absolutely bounded after the odd source difference,
by DP23. Taylor's theorem and DSS2 give the explicit error
\[
 \boxed{
 \left|
 \langle\mathcal K_R,F|_+\rangle
             -\tfrac12\langle C,\partial_1F\rangle
 \right|
 \le \tfrac12|\langle\mathcal G_R-C,\partial_1F\rangle|
                      +C R^{-2}\mathfrak p_N(F).
 }
 \tag{DSS15}
\]
Here \(\mathfrak p_N\) is a fixed sufficiently strong Schwartz
seminorm. The qualitative bulk error is not multiplied by \(R\).

For \(H\in C_c^\infty((0,\infty))\), apply DSS14 to the odd
extension of \(H(s)\check\psi(z)\). By DSS7,
\[
 \langle\mathcal K_R,H\check\psi\rangle
   =\frac1R\sum_{n\ge1}H(n/R)F_R((n-1)/R,\psi).
\]
The first-row issue is absent for large \(R\). DSS5 pays the
\(O(R^{-1})\) Riemann error. Consequently every subsequential
limit \(\Theta\) from DSS5 has Laplace transform determined by
\[
 \int_0^\infty H(s)
       \int e^{-s\lambda}\psi(\xi)\,d\Theta\,ds
   =\frac12\left\langle C,\,
        \partial_1\bigl[H_{\rm odd}(s)\check\psi(z)\bigr]\right\rangle.
 \tag{DSS16}
\]
Laplace uniqueness makes \(\Theta\) unique: after an exponential
weight, the measures in \(\lambda\) are finite, and their
values at \(s=s_*+k\), \(k=0,1,\ldots\), determine their
Hausdorff moments under \(t=e^{-\lambda}\). Apply this to every
compact transverse test \(\psi\). Exponential tails in DSS5 then
permit \(\lambda^m e^{-s\lambda}\) as tests, uniformly for \(s\)
in compact subsets of \((0,\infty)\). This proves DSS12.

If \(C\) is a function smooth off the origin, DSS16 says simply
\[
 \int e^{-s\lambda}\psi(\xi)\,d\Theta_C
     =\int_{\mathbb R^2}
                    \check\psi(z)\{-\partial_s C(s,z)\}\,dz,
                         \qquad s>0.
 \tag{DSS17}
\]
The distributional formula DSS16 remains the definition when the
right-hand side cannot be interpreted pointwise. A bulk contact
term supported on the normal plane need not be visible at
\(s>0\); DSS15, in contrast, retains it for odd smooth sources.

For the actual enhanced dipole experiment, take
\(F_U(x)=f(U+x)-f(U+\theta x)\), and use evenness of \(C\).
DSS15 gives a source error tending to zero uniformly for \(U\)
in compact sets, while DP23/DSS2 and Schwartz tails pay the
remaining root sum. Thus, for all bounded masks,
\[
 \mathscr B_R^\eta(D_1\sigma_0;g,f)
  -M_R R^{-3}\sum_u\eta_{R,u}g(u/R)
               \langle C,\partial_1f(u/R+\cdot)\rangle\longrightarrow0,
 \qquad M_R=b_R^2R^3\chi(R)\le C_M.
 \tag{DSS18}
\]
This is a controlled Abelian transfer of the bulk profile to the
reference descendant. No limit of \(M_R\), or of an arbitrary
mask, is required for the displayed comparison.

## 5. Radial power profiles give a sharp continuum spectral cone

Specialize DSS11 to the additional, unproved profile
\[
                 C(x)=A|x|^{-\alpha},\qquad A>0,\quad0<\alpha<3.
 \tag{DSS19}
\]
The resulting positive dipole profile is
\[
 -\partial_sC(s,z)
          =A\alpha\,s(s^2+|z|^2)^{-(\alpha+2)/2}.
\]
Its transverse Fourier transform is continuous, and its value at
\(\xi=0\) is \(2\pi A s^{1-\alpha}\). Positivity of \(\Theta_C\)
makes every nonnegative transverse Fourier average of this
transform nonincreasing in \(s\). Approximation to a point and
continuity extend that monotonicity to \(\xi=0\). Therefore
\[
                              \alpha\ge1.
 \tag{DSS20}
\]
This argument does not take a pointwise \(\xi=0\) limit of the
lattice measures.

For \(1<\alpha<3\), put
\[
 \gamma=\frac{3-\alpha}{2}\in(0,1),\qquad
 c_\alpha=
 2^{3-\alpha}\pi^{3/2}
             \frac{\Gamma((3-\alpha)/2)}{\Gamma(\alpha/2)}.
\]
Then DSS12's unique joint measure is
\[
 \boxed{
 d\Theta_C(\xi,\lambda)=
 \frac{d\xi}{(2\pi)^2}\,
 A c_\alpha\frac{\sin(\pi\gamma)}{\pi}\,
 \lambda(\lambda^2-|\xi|^2)^{-\gamma}
                    \mathbf1_{\{\lambda>|\xi|\}}\,d\lambda .
 }
 \tag{DSS21}
\]
At the endpoint \(\alpha=1\),
\[
 \boxed{
 d\Theta_C(\xi,\lambda)
                  =\frac{d\xi}{(2\pi)^2}\,2\pi A\,
                                         \delta_{|\xi|}(d\lambda).
 }
 \tag{DSS22}
\]

To verify the constants and support, the Gaussian integral for
\(|x|^{-\alpha}\) gives
\(\widehat C(q,\xi)=Ac_\alpha(q^2+|\xi|^2)^{-\gamma}\), with
Fourier convention \(\widehat C(k)=\int e^{-ik\cdot x}C(x)\,dx\).
The beta integral and gamma reflection identity give
\[
 x^{-\gamma}
   =\frac{\sin(\pi\gamma)}{\pi}
         \int_0^\infty\frac{v^{-\gamma}}{x+v}\,dv,
                              \qquad0<\gamma<1,\quad x>0.
\]
These elementary identities are recorded in [DLMF].
Substitute \(v=\lambda^2-|\xi|^2\). The result is precisely
\[
 \widehat C(q,\xi)
      =2\int\frac{d\vartheta^C_\xi(\lambda)}{q^2+\lambda^2},
\]
where \(d\vartheta^C_\xi\) is the energy measure in DSS21.
For \(|\xi|>0\), inverse normal Fourier transformation and one
normal derivative give DSS17. Continuity of the dipole transform
and joint local integrability determine the remaining slice.
When \(\alpha=1\), the same calculation starts from
\(4\pi A/(q^2+|\xi|^2)\) and gives DSS22 directly.

Thus a radial power bulk profile forces spectral mass on or above
the sharp cone \(\lambda=|\xi|\). For \(\alpha>1\) it has a
positive continuum density above the cone; for \(\alpha=1\) it
is concentrated on the boundary. This is a two-point transfer
statement, not a theorem about a Gaussian/interacting
decomposition, a reconstructed energy spectrum for all
observables, or Lorentz covariance of a full theory.

If DSS19 holds through all scales, it also forces
\[
 \frac{\chi(cR)}{\chi(R)}\longrightarrow c^{3-\alpha}
                                     \quad\hbox{for each }c>0.
 \tag{DSS23}
\]
Compare \(\mathcal G_{cR}\) and \(\mathcal G_R\) on a positive
compact test and use the homogeneity of \(C\). The inherited
\(cR^{4/3}\le\chi(R)\le CR^2\) then gives
\(1\le\alpha\le5/3\): iterating the ratio for \(c=2\) rules out
an index outside \([4/3,2]\). A subsequential DSS19 alone does
not give DSS23. Even DSS23 permits a slowly varying factor and
does not establish the problem's fixed pure-power normalization.

## 6. A weaker, rate-free signed spectral criterion

Fix a real local reflection-odd \(O\), with normal support radius
\(r\ge1\), and a proposed real coefficient \(d\). Retain the
complex TS19 densities; at nonzero transverse momentum they are
not assumed real. Put
\[
 q_{d,p}(t)=h_{O,p}(t)-d\,t^{r-1},
\]
\[
 \begin{split}
 d\Gamma_{R,d}(\xi,\lambda)
 &=\mathfrak a_R\,\mathbf1_{\{\xi\in R[-\pi,\pi]^2\}}
       \frac{d\xi}{(2\pi)^2}
       (-R\log)_*\bigl(\mathbf1_{\{t>0\}}
                          q_{d,\xi/R}(t)d\vartheta_{\xi/R}(t)\bigr),\\
 d\Lambda_{R,d}(\xi,\lambda)
 &=\frac{d\Gamma_{R,d}(\xi,\lambda)}{(1+\lambda)^2}.
 \end{split}
 \tag{DSS24}
\]
View these as complex measures on
\(\mathbb R^2\times[0,\infty]\), giving them zero mass at the
added point \(\lambda=\infty\) at every finite \(R\).

The new sufficient hypothesis is
\[
 \boxed{\begin{gathered}
 \sup_R|\Lambda_{R,d}|
       (\{|\xi|\le K\}\times[0,\infty])=:M_K<\infty
                    \quad\hbox{for every finite }K,\\
 \int a(\xi,\lambda)\,d\Lambda_{R,d}\longrightarrow0
 \quad\hbox{for every continuous }a
 \hbox{ compactly supported in }\xi
 \hbox{ and continuous at }\lambda=\infty .
 \end{gathered}}
 \tag{DSS25}
\]
Continuity at infinity is joint with the compact transverse
variable. This is weak cancellation of first moments in the
actual joint scaling window. It imposes no fixed-\(p\) endpoint
trace, no supremum over spectral tails, and no rate. Bounded
variation is retained explicitly because signed/complex weak
limits cannot be handled by positive-measure Fatou arguments.

TS19's \(L^2\) bound does not prove DSS25. It does, however, pay
the genuinely microscopic energy region:
\[
 \boxed{
 |\Lambda_{R,d}|
   (\{|\xi|\le K,\ \lambda\ge\delta R\})
       \le \frac{C_{O,d,K}}{\delta^2\chi(R)},
                 \quad 0<\delta\le1,\quad\delta R\ge1 .
 }
 \tag{DSS26}
\]
Indeed
\(\int|q_{d,p}|\,d\vartheta_p
 \le\sqrt{rA_O^{\rm abs}S_1}+|d|S_1\) uniformly in \(p\).
Multiply by \(\mathfrak a_R(1+\delta R)^{-2}\).
This proof uses the actual critical complex spectral densities;
no signed critical Fourier limit is taken anew.

## 7. The reflected source pays precisely the weight in DSS24

First let \(f\) be Schwartz with
\(\widehat f_\perp(s,\xi)\) supported in \(|\xi|\le K\).
For \(U=u/R\), put
\[
 B_U(v,\xi)=
     \widehat f_\perp(U_1+v,\xi)
       -\widehat f_\perp(U_1-v,\xi),\qquad v\ge0.
\]
Reflection pairing is kept before estimation. For \(n\ge r+1\),
the exact Fourier row and TS19 give the spectral factor
\(e^{-(n-r)\lambda/R}\). Define
\[
 W_{R,U}(\xi,\lambda)
       =\frac1R\sum_{m\ge1}
               B_U((m+r)/R,\xi)e^{-m\lambda/R},
 \qquad
 W_U(\xi,\lambda)=\int_0^\infty B_U(v,\xi)e^{-v\lambda}\,dv.
 \tag{DSS27}
\]
Fourier inversion is exact for the band-limited source once its
support lies in the rescaled Brillouin zone. All finite critical
rows are absolutely summable, by DP1.

Since \(B_U(0,\xi)=0\), the functions
\[
 A_{R,U}=(1+\lambda)^2W_{R,U},\qquad
 A_U=(1+\lambda)^2W_U
\]
are uniformly bounded by a fixed polynomial in \(1+|U|\).
Moreover \(A_U\) is continuous on the compactified energy line,
with
\[
                     A_U(\xi,\infty)
                       =2\partial_1\widehat f_\perp(U_1,\xi).
 \tag{DSS28}
\]
This limit is the possible normal contact term; it has not been
discarded by testing only finite \(\lambda\).

Here are bounds that pay the discrete-to-continuous step. For
fixed \(L\), uniformly on bounded \(U\),
\[
 \sup_{0\le\lambda\le L}|A_{R,U}-A_U|
                              \le C_{L,U_0,f,r}/R.
\]
For \(1\le L\le\lambda\le\delta R\), \(0<\delta\le1\),
\[
 \sup_{|U|\le U_0}|A_{R,U}-A_U|
                         \le C_{U_0,f,r}(L^{-1}+\delta).
 \tag{DSS29}
\]
The first estimate is the ordinary Riemann bound at fixed energy.
For the second write
\(B_U(v,\xi)=c_U(\xi)v+O_{U_0,f}(v^2)\), where
\(c_U=2\partial_1\widehat f_\perp(U_1,\xi)\), and put
\(q=e^{-\lambda/R}\). The linear part of \(W_{R,U}\) is exactly
\[
 \frac{c_U}{R^2}
       \left\{\frac{q}{(1-q)^2}
                     +r\frac{q}{1-q}\right\}.
\]
Multiplication by \((1+\lambda)^2\) differs from \(c_U\) by
\(O(L^{-1}+\delta)\); the summed quadratic remainder is
\(O(L^{-1}+R^{-1})\). The continuous Laplace integral differs
from \(c_U\), after the same multiplication, by \(O(L^{-1})\).
For \(\lambda\le1\), Schwartz decay bounds the complete sum.
For \(\lambda\ge1\), the bounds \(B_U(v,\xi)=O_U(v)\) and the
two displayed geometric series bound \(A_{R,U}\) uniformly at
every energy, including \(\lambda\gg R\).

For the rescaled half-space response, these identities give
\[
 \frac R{\chi(R)}
  \sum_{n\ge1,z}
       [f(U+(n,z)/R)-f(U+(-n,z)/R)]
                  \{\mu(O\sigma_{(n,z)})-d\,k(n,z)\}
 =
 \int e^{i\xi\cdot U_\perp}A_{R,U}\,d\Lambda_{R,d}
                         +O_{O,d,f,U}(\chi(R)^{-1}).
 \tag{DSS30}
\]
The finitely many \(n\le r\) rows, including a possible \(t=0\)
cross mass in row \(r\), have this stated error: their source
difference is \(O(n/R)\), and DP1 bounds their total row mass.
No infinite-energy mass from those rows is silently retained.

Under DSS25, weak convergence against the continuous compactified
test \(e^{i\xi\cdot U_\perp}A_U\) tends to zero uniformly for
\(|U|\le U_0\). The family of these tests is compact in the
continuous-function norm, and \(M_K\) bounds the measures.
Let this uniform weak error be \(\varepsilon_R(U_0)\to0\).
DSS26--DSS29 give the explicit inner-source error
\[
 \boxed{
 \sup_{|U|\le U_0}|\text{left side of DSS30}|
 \le \varepsilon_R(U_0)
   +C_{U_0,f,r}M_K\{L^{-1}+\delta+C_{L,U_0}/R\}
   +\frac{C_{O,d,K,U_0}}{\delta^2\chi(R)}.
 }
 \tag{DSS31}
\]
The harmless finite-row term is absorbed in the last term.
There is no factor \(R\) multiplying \(\varepsilon_R\).
Take \(R\to\infty\) at fixed \(L,\delta,U_0\), then
\(L\to\infty\) and \(\delta\downarrow0\).

For the enhanced pairing, multiply DSS30 by
\(M_R R^{-3}\eta_{R,u}g(u/R)\) and sum \(u\). On a bounded
\(U\) set use DSS31. The polynomial \(U\) bound for \(A_{R,U}\),
DSS25, and the Schwartz decay of \(g\) give an arbitrarily small
uniform root tail. This proves, for all bounded masks,
\[
 \boxed{
 \mathscr B_R^\eta(O;g,f)
       -d\,\mathscr B_R^\eta(D_1\sigma_0;g,f)\longrightarrow0.
 }
 \tag{DSS32}
\]
Transversely band-limited Schwartz functions are dense in
Schwartz space. DP2 is uniform in fixed bounded sets of the
needed seminorms, so approximation extends DSS32 to all fixed
Schwartz \(f,g\). No bulk-profile premise was used in
DSS24--DSS32.

For the checkerboard mask, the already paid DP29--DP30
reindexing and parity fraction consequently yield
\[
 \mathscr B_R^I(O;g,f)
    =-\frac d2\,\mu[\Phi_R(\partial_1g)\Phi_R(f)]+o(1).
 \tag{DSS33}
\]
This uses the existing parity argument, not a new condition on
the mask or a differentiated qualitative matching error.

## 8. Comparison with TS23, and what remains unproved

TS23 is sufficient for the strictly stronger conclusion
\[
 |\Lambda_{R,d}|(\{|\xi|\le K\}\times[0,\infty])
 \le C_K\epsilon_O(\delta;d)
                +\frac{C_{K,O,d}}{\delta^2\chi(R)}
 \quad\hbox{for sufficiently large }R\ge K/\delta.
 \tag{DSS34}
\]
On \(t\ge1-\delta\), use the TS22 tail inequalities and
layer-cake integration of the increasing weight
\((1-R\log t)^{-2}\), followed by Cauchy--Schwarz.
The resulting first-moment bound is
\(\epsilon_O(\delta;d)\) times DSS8's positive weighted mass.
On \(t<1-\delta\), the weight is at most
\(C(\delta R)^{-2}\), and the uniform total variation bound
used in DSS26 applies. Thus TS23 implies total-variation
convergence to zero in DSS25. DSS25 itself permits weak
cancellation instead.

The distinction is real at the level of positive spectral
families, and is not merely different notation for an endpoint
trace. For \(1<\alpha<3\), use the homogeneous positive measure
in DSS21 and the abstract residual family
\[
 d\Gamma_R^{\rm toy}
           =\mathbf1_{\{\lambda\le R\}}
                         \sin(R/\lambda)\,d\Theta_C.
 \tag{DSS35}
\]
After weighting by \((1+\lambda)^{-2}\), these measures have
uniformly finite mass on compact \(\xi\) sets and tight energy
tails. They converge weakly to zero by oscillatory cancellation
on compact intervals away from zero and integrability at the
remaining ends. Equivalently, before rescaling this is the
fixed bounded energy multiplier \(h(E)-d=\sin(1/E)\) on
\(0<E\le1\), with \(E=\lambda/R\). At transverse momentum zero,
the positive energy density is proportional to \(E^{\alpha-2}\);
its endpoint average of \(\sin^2(1/E)\) tends to \(1/2\), so
no tail-\(L^2\) trace exists. This is a comparison example in
the spectral class, not a construction of a local Ising
observable or an asserted failure of TS23 for the actual vector.

Under a nonzero radial bulk profile, DSS21--DSS22 make the
positive reference spectral limit nonzero. At most one real
\(d\) can satisfy DSS25: subtract two such criteria and test
the nonzero weighted positive spectral limit at finite energy.
DP1 then gives \(|d|\le C_O\), by testing DSS30 against a
nonnegative odd source on the positive half-space and using
the nonzero dipole profile. Neither argument supplies existence
of this \(d\).

The unconditional gains are DSS4--DSS10: normalized joint
compactness, the source-weighted positive mass bound, and
microscopic reflected-root rigidity for smooth transverse
packets. DSS11 is an explicit bulk-profile input to the Abelian
and spectral-cone conclusions. DSS25 is a separate, weaker
spectral cancellation input for the actual odd observable.
It is not implied here by the bulk two-point profile, TS19's
bounded unscaled \(L^2\) norm, or ordinary remote-spin endpoint
response laws. Its bounded-variation and cancellation assertions
remain open for the stress vector.

The sign of the zero-momentum atom, arbitrary pointwise dipole
ratios, complete magnetic-source descendants, and the signed
tensor/thermal Ward cancellation remain unresolved. No
session-8 endpoint law has been substituted for the reflected
critical spectral measures used here.

## Inputs and provenance

- [TS](transverse-spectral-transport.md), TS3, TS19, TS26:
  positive transverse spectral family, actual critical complex
  response densities, and the weighted positive source budget.
  The finite-cylinder/finite-packet critical limit order is
  inherited intact; all new rescalings begin after that limit.
- [PS](plane-spectral-response.md), PS12: the susceptibility
  bound for full plane masses, proved with its explicit
  subcritical comparison and positive Fatou passage.
- [DP](rooted-dipole-response.md), DP1, DP9, DP18--DP25,
  DP29--DP31: original-law dipole domination, reflected roots,
  M0 and Schwartz budgets, parity comparison, and the
  unestimated conditional cluster mark.
- [DLMF](https://dlmf.nist.gov/5.12.E3), Euler beta integral,
  together with the
  [gamma reflection identity](https://dlmf.nist.gov/5.5.E3).
  These primary reference formulas were read for the explicit
  Stieltjes calculation in DSS21. All model-specific conclusions
  and limit arguments are derived above from the unit's stated
  inputs.

At publication refresh c87b45cd7996e3c28f2086a7e682204387cdc438,
the relevant interfaces of session 6's
[transverse dipole tail](https://github.com/TheorySwampland/ising-model-cache/blob/c87b45cd7996e3c28f2086a7e682204387cdc438/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/transverse-dipole-tail.md)
(blob b997393dd6f7d5b8a555a4f92aa25ebdd63c570a) and
[band-scale reconstruction](https://github.com/TheorySwampland/ising-model-cache/blob/c87b45cd7996e3c28f2086a7e682204387cdc438/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/band-scale-reconstruction.md)
(blob 4119e8feeffce3b15104058eb832a5d775d545b9) were inspected.
TD27's improved screening is for fixed nonzero transverse
momentum and supplies no uniform bound in the moving window
\(p=\xi/R\). Its positive tail conditions do not control the
marked signed measure in DSS25. The scale-reconstruction
interfaces retain actual dilation-band error hypotheses; they
do not supply DSS11's spatial profile or remove DSS23's slowly
varying caveat without their extra integrable error input.
These are synchronized concurrent sources, not adopted premises.

[TS]: transverse-spectral-transport.md
[PS12]: plane-spectral-response.md
[PS]: plane-spectral-response.md
[DP]: rooted-dipole-response.md
[DLMF]: https://dlmf.nist.gov/5.12.E3

