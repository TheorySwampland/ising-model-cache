# Plane spectral mass, susceptibility, and averaged dipole response

Date: 2026-10-29 (America/Los_Angeles). Fourteenth exploration batch.
Starting repository snapshot: `72fac8dfd3ce22046613bbb7708529c565556f4f`.
The unit entry was reread in full. These are author-level exploratory
derivations, without independent review, formal verification, or a
claim of literature priority. The original conformal-limit problem
remains open.

## 1. Main conclusions and their scope

Use the original critical free nearest-neighbor Ising state on
\(\mathbb Z^3\), and select the first coordinate as the normal
direction. The positive plane-row kernel and its finite measure
from [RB](reflected-current-boundary.md) are

\[
k(n,z)=\frac{G(n-1,z)-G(n+1,z)}2,\qquad
S_n=\sum_{z\in\mathbb Z^2}k(n,z)
   =\int_{[0,1]}t^{n-1}\,d\vartheta(t),\quad n\ge1.
\tag{PS1}
\]

Write \(s_*=\vartheta(\{1\})=\lim_n S_n\), and
\(\chi(R)=\sum_{|x|_\infty\le R}G(x)\). Then

\[
\boxed{s_*=0\quad\Longleftrightarrow\quad
 \chi(R)=o(R^2)\quad\Longleftrightarrow\quad
 B(R):=\sum_{|x|_\infty\le R}G(x)^2=o(R).}
\tag{PS2}
\]

This is an equivalence for the prescribed lattice model. Neither
side is proved to hold. A positive atom instead forces
\(c s_*R^2\le\chi(R)\le CR^2\), and therefore makes the second
moment at every target normalization \(R^{-(3-\Delta)}\),
\(\Delta>1/2\), diverge. Thus positivity of this particular atom
would refute the original joint proposition through its moment
requirement. It would not by itself prove a Gaussian limit.

There are also two new plane-response facts. Every fixed local
reflection-odd polynomial has absolutely summable covariance along
the reflection plane. Its correlation with an entire distant spin
plane admits a signed density \(h_O\in L^2(\vartheta)\). If
\(s_*>0\), the dipole-weighted plane average of its ratio to
\(k\) converges automatically, with a modulus in terms of
\(S_n-s_*\). In the atomless case the remaining condition is an
endpoint property of \(h_O\); it is not supplied by the spectral
representation. None of these statements gives the pointwise
normal-height limit RB19 or a complete magnetic-source theorem.

## 2. A subcritical spectral estimate with a valid critical passage

The only additional public input in this section is the
nearest-neighbor Fourier-MMS comparison of Aizenman and
Duminil-Copin [ADC], Proposition 4.7 and Corollary 4.8 of the
June 2020 author version. Those statements apply in every
dimension \(d\ge1\) at \(\beta<\beta_c\); the paper's
four-dimensional triviality theorem is not used.

Work first at \(\beta<\beta_c\), where correlations are summable,
and write \(G_\beta\), \(\chi_\beta\), \(k_\beta\) and
\(S_{n,\beta}\). The latter kernel is nonnegative by the same
finite reflection argument as DP8--DP9. Define

\[
C_\beta(n)=\sum_{z\in\mathbb Z^2}G_\beta(n,z),\qquad
F_\beta(q)=\widehat G_\beta(q,0,0),\qquad
\widehat G_\beta(p)=\sum_x e^{ip\cdot x}G_\beta(x).
\tag{PS3}
\]

To obtain the plane spectral measure, first use a finite transverse
average \(w_m=|Q_m|^{-1/2}\mathbf1_{Q_m}\) as in RB11.
Its plane correlation has a positive transfer measure. Let the
free transverse cylinders exhaust the lattice for each fixed
\(m\), then let \(m\to\infty\). Subcritical summability bounds
the masses by \(C_\beta(0)<\infty\). The autocorrelation weights
increase to one, so the moments converge to \(C_\beta(n)\).
Thus there is a finite positive measure \(\rho_\beta\) with

\[
C_\beta(n)=\int t^{|n|}\,d\rho_\beta(t),\qquad
d\vartheta_\beta(t)=\frac{1-t^2}{2}\,d\rho_\beta(t),\qquad
S_{n,\beta}=\int t^{n-1}\,d\vartheta_\beta(t).
\tag{PS4}
\]

There is no atom of \(\rho_\beta\) at one, by subcritical decay.
Summing its absolutely convergent normal Fourier series gives

\[
F_\beta(q)=2\int_{[0,1]}
 \frac{d\vartheta_\beta(t)}
 {(1-t)^2+2t(1-\cos q)},\qquad 0<q\le\pi.
\tag{PS5}
\]

For every integer \(n\ge1\),

\[
t^{n-1}\bigl[(1-t)^2+2t(1-\cos(1/n))\bigr]
 \le\frac5{n^2},\qquad 0\le t\le1.
\tag{PS6}
\]

Indeed \(t^{n-1}(1-t)^2\le4/(n+1)^2\) and
\(2(1-\cos(1/n))\le n^{-2}\). Hence

\[
S_{n,\beta}\le\frac5{2n^2}F_\beta(1/n).
\tag{PS7}
\]

The cited Fourier-MMS statements say that \(F_\beta\) decreases
on \([0,\pi]\) and, for \(|p_i|\le\pi/2\),

\[
\widehat G_\beta(p)
 \ge F_\beta(|p|_1)-C/\beta.
\tag{PS8}
\]

We apply them only for \(\beta\in[\beta_c/2,\beta_c)\), so the
additive constant is uniform. Put
\(\widetilde\chi_\beta(R)=\sum_x
e^{-|x|_2^2/(2R^2)}G_\beta(x)\). Poisson summation writes it as
the integral of \(\widehat G_\beta\ge0\) against the positive
periodized Gaussian kernel

\[
\frac{(2\pi)^{3/2}R^3}{(2\pi)^3}
  \sum_{m\in\mathbb Z^3}
             e^{-R^2|p+2\pi m|_2^2/2}.
\tag{PS9}
\]

On the cube \(|p_i|\le1/(3R)\), that kernel is at least
\(cR^3\), and PS8 is at least \(F_\beta(1/R)-C\).
Its integral over the cube therefore proves

\[
F_\beta(1/R)\le C\widetilde\chi_\beta(R)+C.
\tag{PS10}
\]

The spatial MMS comparison, [ADC, Proposition 4.2], gives
\(G_\beta(x)\le G_\beta(y)\) whenever
\(|x|_\infty\ge3|y|_\infty\). For \(|x|_\infty>3R\),
average this over \(|y|_\infty\le R\) to obtain
\(G_\beta(x)\le\chi_\beta(R)/(2R+1)^3\). The Gaussian tail
has total weight at most \(CR^3\). The inner part is bounded by
\(\chi_\beta(3R)\). Thus

\[
\widetilde\chi_\beta(R)\le C\chi_\beta(3R),\qquad
F_\beta(1/n)\le C\chi_\beta(3n),\qquad
S_{n,\beta}\le C\frac{\chi_\beta(3n)}{n^2}.
\tag{PS11}
\]

Now let \(\beta\uparrow\beta_c\), at fixed integer \(n\).
The free-state correlations converge at each fixed displacement;
this also follows directly by interchanging the two increasing
suprema over finite free boxes and \(\beta<\beta_c\) for the
two-point function. Therefore \(k_\beta(n,z)\to k(n,z)\).
Use its nonnegativity and **Fatou's inequality**, rather than
interchanging the temperature limit with the complete plane sum:

\[
\boxed{
S_n\le\liminf_{\beta\uparrow\beta_c}S_{n,\beta}
       \le C\frac{\chi(3n)}{n^2}.}
\tag{PS12}
\]

In particular \(\chi(R)=o(R^2)\) implies \(s_*=0\).
This proof uses no critical Fourier value on the normal axis and
does not claim convergence of the subcritical plane spectral
measures to \(\vartheta\).

## 3. A converse from normal telescoping

The converse needs only the positive critical kernel PS1 and the
inherited pointwise bound \(G(x)\le C/(1+|x|_\infty)\).
For fixed \(z\) and integer \(M\ge1\), exact telescoping gives

\[
G(0,z)+G(1,z)
 =2\sum_{m=1}^{M}k(m,z)+G(M,z)+G(M+1,z).
\tag{PS13}
\]

Nonnegativity of \(k\) makes each of the even and odd normal
subsequences of \(G\) decrease. Consequently
\(G(n,z)\le G(0,z)+G(1,z)\) for every integer \(n\).
Sum PS13 over \(|z|_\infty\le R\), then over the normal
coordinates \(|n|\le R\). The two final planes cost at most
\(CR^2/M\). This proves the finite estimate

\[
\boxed{
\chi(R)\le C R\sum_{m=1}^{M}S_m+C\frac{R^3}{M},
                         \qquad R,M\ge1.}
\tag{PS14}
\]

Set \(M=\lceil KR\rceil\) for fixed \(K\ge1\), and use
Cesàro convergence of \(S_m\) to \(s_*\). Then

\[
\limsup_{R\to\infty}\frac{\chi(R)}{R^2}
                         \le C(Ks_*+K^{-1}).
\tag{PS15}
\]

If \(s_*=0\), send \(K\to\infty\) after this limit. Together
with PS12 this proves PS2. For a positive atom, PS12 and
\(S_n\ge s_*\) instead imply

\[
c s_*R^2\le\chi(R)\le CR^2\qquad(R\ge R_0).
\tag{PS16}
\]

The upper bound is the original infrared estimate. To verify the
last equivalence in PS2, Cauchy--Schwarz gives
\(\chi(R)^2\le(2R+1)^3B(R)\). Conversely, the pointwise infrared
bound and summation by parts give

\[
B(R)\le C\left\{\frac{\chi(R)}{R+1}
       +\sum_{j=0}^{R-1}\frac{\chi(j)}{(j+1)(j+2)}\right\}.
\tag{PS16a}
\]

If \(\chi(j)=o(j^2)\), the last sum is \(o(R)\) by Cesàro
averaging. This proves the bubble criterion in PS2. For a positive
atom the same Cauchy--Schwarz inequality instead gives
\(c s_*^2R\le B(R)\le CR\). All statements extend through
real radii by taking integer parts. No power-law ansatz or
continuum rotation symmetry appears in this argument.

The existing [coefficientwise thermal envelope](even-core-thermal-envelope.md),
EC13--EC18, bounds the covariance of any fixed bounded local-even
observable by a finite positive sum of translates of \(G^2\).
Therefore PS2 gives, for each such observable \(F\) and compact
smooth \(h\),

\[
s_*=0\quad\Longrightarrow\quad
\left\|R^{-2}\sum_xh(x/R)(F_x-\mu F)\right\|_2^2
              \le C_{F,h}\frac{1+B(C_{F,h}R)}R\longrightarrow0.
\tag{PS16b}
\]

In particular \(\chi_\tau(R)=o(R)\) for the actual trace.
The uniform local-even Laplace bound used in TC28--TC29 then
pays all fixed moments and the stated joint source comparisons;
M0 is needed when magnetic sources are included. This supplies
a sufficient route to the trace deficit and TC26's mean-source
comparison. It does not identify the root-collision condition
with either side of PS2, or assert a converse from the trace
deficit to the bubble deficit.

## 4. What the atom decides about magnetic normalization

Define the field at the Gaussian engineering normalization by

\[
\Phi_R^{\rm G}(f)=R^{-5/2}\sum_xf(x/R)\sigma_x.
\tag{PS17}
\]

If \(s_*=0\), this field tends to zero in every fixed mixed
moment on Schwartz tests. For compact tests, the variance is at
most \(C_fR^{-2}\chi(C_fR)\), which vanishes by PS2. For a
Schwartz test, the lattice autocorrelation bound gives, for any
fixed sufficiently large \(N\),

\[
\mu[\Phi_R^{\rm G}(|f|)^2]
 \le C_{f,N}R^{-2}\sum_hG(h)(1+|h|/R)^{-N}.
\tag{PS18}
\]

Split at \(|h|\le KR\). The inner sum vanishes after division
by \(R^2\) at each fixed \(K\), while dyadic summation with
\(\chi(L)\le CL^2\) bounds the outer sum by \(CK^{2-N}\).
This proves the Schwartz assertion in \(L^2\). The inherited
Ising Gaussian moment envelope with absolute test profiles then
pays every fixed moment. It also gives, for finitely many fixed
Schwartz tests, locally uniformly for complex \(z_i\),

\[
\mu\exp\!\left\{\sum_i z_i\Phi_R^{\rm G}(f_i)\right\}
                       \longrightarrow1,
\tag{PS19}
\]

including all fixed derivatives. Thus zero atom removes the
magnetic field at this normalization. It does not establish a
positive anomalous exponent: a logarithmic susceptibility deficit,
for example, is not excluded by PS2.

Conversely, let \(\rho\ge0\) be a fixed smooth compact bump
bounded below on a nonempty box. Translation positivity and a
double sum over an inner box give

\[
\mu\left[\left(\sum_x\rho(x/R)\sigma_x\right)^2\right]
 \ge c_\rho R^3\chi(c_\rho R)
 \ge c_\rho' s_*R^5\qquad\text{if }s_*>0.
\tag{PS20}
\]

For every fixed \(c>0\) and \(\Delta>1/2\), the target-power
field therefore satisfies

\[
\mu\left[\left(cR^{-(3-\Delta)}
              \sum_x\rho(x/R)\sigma_x\right)^2\right]
                  \ge c_\rho''c^2s_*R^{2\Delta-1}\to\infty.
\tag{PS21}
\]

This contradicts the target's finite second-moment convergence
if the positive-atom alternative holds. At normalization PS17,
PS16 and the moment envelope instead give bounded, nonvanishing
bump variances and bounded higher moments. They do not determine
Wick factorization, the fourth cumulant, a full scaling limit,
or a decomposition into independent Gaussian and interacting
fields. A spectral atom in PS1 is a two-point response datum,
not such a decomposition theorem.

## 5. Reflection-odd observables have finite plane covariance mass

Let \(O\) be a fixed real local spin polynomial satisfying
\(O\circ\theta=-O\), where \(\theta(n,z)=(-n,z)\). Choose
a reflection-invariant support \(W\subset\{|n|\le r\}\),
\(r\ge1\), and write \(W_+=W\cap\{n>0\}\). Let \(L_O\)
be the sum of absolute Walsh coefficients as in DP5.
Reflection makes \(\mu O=0\). For a transverse translate
\(\tau_zO\), folding both observables as in DP3--DP7 gives

\[
|\mu(O\tau_zO)|
 \le L_O^2\sum_{x,y\in W_+}K(x,y+(0,z)),
\quad
K(x,y)=\tfrac12\{G(y-x)-G(y-\theta x)\}.
\tag{PS22}
\]

Here is the color argument for this extension. Conditional on
the disagreement set and the other spins, both observables are
odd polynomials in the disagreement colors, with coefficient
sums at most \(L_O\). If two odd marked sets have nonzero
color expectation, at least one disagreement cluster contains
a mark from each set. The union bound over those two marks
dominates that expectation by their two-point connections.
After averaging the conditioning, these are exactly \(K(x,y)\).
Overlapping marked sets cause no exception: a shared vertex
is already a connection.

For positive integer heights \(a=x_1\), \(b=y_1\), the full
transverse sum telescopes to

\[
\sum_z K(x,y+(0,z))
 =\sum_{j=0}^{\min(a,b)-1}S_{|a-b|+1+2j}.
\tag{PS23}
\]

This identity is taken first in finite partial sums of the
nonnegative kernel, and then by monotone convergence. Hence

\[
\boxed{
\sum_z|\mu(O\tau_zO)|\le A_O,
\quad
A_O:=L_O^2\sum_{x,y\in W_+}
       \sum_{j=0}^{\min(x_1,y_1)-1}S_{|x_1-y_1|+1+2j}
\le L_O^2|W_+|^2 rS_1<\infty.}
\tag{PS24}
\]

In particular the plane averages
\(O_m=|Q_m|^{-1/2}\sum_{z\in Q_m}\tau_zO\)
satisfy \(\mu O_m^2\le A_O\), uniformly in \(m\).
This is a variance bound, not a central limit theorem for those
averages.

## 6. A signed spectral density for the complete plane response

For \(n\ge1\), define

\[
T_n(O)=\sum_z\mu(O\sigma_{(n,z)}).
\tag{PS25}
\]

DP1 and PS1 make this sum absolutely convergent and give
\(|T_n(O)|\le C_OS_n\). There is a real
\(h_O\in L^2(\vartheta)\) such that

\[
\boxed{
T_n(O)=\int_{[0,1]}t^{n-r}h_O(t)\,d\vartheta(t),\quad n\ge r,
\qquad \|h_O\|_{L^2(\vartheta)}^2\le rA_O.}
\tag{PS26}
\]

**Finite-cylinder proof.** Retain a finite transverse cylinder
containing the support of \(O_m\), and take its stationary
infinite longitudinal limit. The layer process is a reversible
Markov chain with positive self-adjoint transfer operator \(P\)
on \(L^2(\pi)\), with spectrum in \([0,1]\). Let
\(a_m=E[O_m\mid\text{layer }r]\). Reversing the path
between layers \(-r\) and \(r\) changes the sign of \(O_m\).
For every real layer function \(f\),

\[
2\langle a_m,f\rangle
 =E[O_m(f(X_r)-f(X_{-r}))],\qquad
|\langle a_m,f\rangle|^2
 \le\frac{E O_m^2}{2}
       \langle f,(1-P^{2r})f\rangle.
\tag{PS27}
\]

The Riesz representation in the range of \((1-P^{2r})^{1/2}\)
therefore supplies \(u_m\) with
\(a_m=(1-P^{2r})^{1/2}u_m\) and
\(\|u_m\|^2\le E O_m^2/2\). If \(X(w_m)\) is the weighted
spin layer, the Markov property gives, for \(n\ge r\),

\[
E[O_mX_n(w_m)]
 =\langle u_m,P^{n-r}(1-P^{2r})^{1/2}X(w_m)\rangle
 =\int t^{n-r}\,d\nu_m(t),
\tag{PS28}
\]

where \(\nu_m\) is the corresponding signed cross-spectral
measure. For a continuous function \(f\), Cauchy--Schwarz gives

\[
\begin{split}
\left|\int f\,d\nu_m\right|^2
&\le\frac{E O_m^2}{2}
             \int |f(t)|^2(1-t^{2r})\,d\rho_{w_m}(t)\\
&\le r E O_m^2\int |f(t)|^2\,d\vartheta_m(t),
\qquad
d\vartheta_m=(1-t^2)d\rho_{w_m}/2.
\end{split}
\tag{PS29}
\]

For clarity, all the measures and expectations in this finite
calculation refer to the same transverse cylinder.

**Order of limits.** First exhaust the transverse cylinders at
fixed \(m\). The moments in PS28 converge because they are
correlations of finitely supported spin polynomials. Their
variance and spectral-mass bounds converge to the original
free-state bounds; PS24 is used only after this first limit.
The signed measures have uniformly bounded variation along
that limit by PS29, so compactness and the Hausdorff moments
identify their limiting measures.

Next send \(m\to\infty\). Translation invariance gives
\(E[O_mX_n(w_m)]=\sum_z a_m(z)\mu(O\sigma_{(n,z)})\).
DP1's absolute plane bound makes its limit \(T_n(O)\).
The positive measures \(\vartheta_m\) converge by the moments
RB12 to \(\vartheta\), and the signed measures again have
bounded variation, by PS24 and PS29. Every limiting signed
measure \(\nu_O\) consequently satisfies

\[
\left|\int f\,d\nu_O\right|^2
                 \le rA_O\int|f|^2\,d\vartheta.
\tag{PS30}
\]

It suffices first to pass this inequality for polynomials;
density extends it to continuous functions and then to
\(L^2(\vartheta)\). Riesz representation yields
\(d\nu_O=h_Od\vartheta\) with the norm in PS26.
All moments are fixed by PS25, so the signed measure is unique.
This completes the proof. \(\square\)

## 7. What is proved about averaged relative pinning

Critical susceptibility divergence in RB16 implies that the
support of \(\vartheta\) reaches one. Its normalized moment
measures

\[
d\Pi_n(t)=\frac{t^{n-1}}{S_n}\,d\vartheta(t)
\tag{PS31}
\]

therefore converge weakly to \(\delta_1\). Indeed, mass on
\([0,1-\delta]\) is exponentially negligible compared with
the positive mass on any fixed closer interval
\([1-\delta/2,1]\). In particular,

\[
\boxed{\frac{S_{n+k}}{S_n}\longrightarrow1
                   \quad\text{for every fixed integer }k.}
\tag{PS32}
\]

For negative \(k\), take sufficiently large \(n\) and invert
the corresponding positive-shift relation. This is stability
of complete plane-row masses. It is not a pointwise ratio
statement for individual transverse endpoints.

The dipole-weighted plane average of the correlation ratio is

\[
\overline\rho_O(n)
 :=\frac{T_n(O)}{S_n}
 =\frac{\sum_z k(n,z)
              [\mu(O\sigma_{(n,z)})/k(n,z)]}{S_n}.
\tag{PS33}
\]

If \(s_*>0\), the atom defines \(d_O=h_O(1)\). PS26 gives
the explicit estimate

\[
\begin{split}
|\overline\rho_O(n)-d_O|
\le\frac{1}{S_n}\bigl\{
 &\sqrt{rA_O}\,
      \sqrt{S_{2n-2r+1}-s_*}\\
 &+|d_O|(S_n-s_*)\bigr\}\longrightarrow0.
\end{split}
\tag{PS34}
\]

The coefficient is bounded by the DP1 constant, and is
independent of enlarging the normal support radius \(r\).
This conclusion requires neither a pointwise pinning limit
nor uniformity in the transverse coordinate.

When \(s_*=0\), PS26 does not supply the endpoint value of
\(h_O\). One explicit sufficient **averaged spectral** input is
the existence of \(d_O\in\mathbb R\) such that

\[
\frac{\displaystyle\int_{[u,1]}|h_O(t)-d_O|^2
                                     \,d\vartheta(t)}
     {\vartheta([u,1])}\longrightarrow0
                  \qquad(u\uparrow1).
\tag{PS35}
\]

The denominators are positive because the support reaches one.
To see that PS35 suffices for PS33, compare the two tail measures
\(|h_O-d_O|^2d\vartheta\) and \(d\vartheta\) above a fixed
\(u<1\), then integrate the increasing weight \(t^{n-r}\)
by its level sets. Their weighted tail ratio is as small as
the supremum of the tail ratios in PS35. The part below \(u\)
is exponentially negligible relative to the positive mass on
an interval closer to one, using \(h_O\in L^2(\vartheta)\).
Cauchy--Schwarz proves convergence of the weighted first
moment of \(h_O\) to \(d_O\); PS32 removes the fixed shift
between powers \(n-r\) and \(n-1\).

PS35 remains unproved for the actual vector. It is a condition
on one finite spectral measure and its \(L^2\) density, rather
than a uniform condition on all endpoints. Its conclusion is
also weaker: an unweighted complete transverse plane has
been averaged. Replacing that plane average by arbitrary
smooth transverse profiles at the macroscopic scale still
requires a separate estimate. In particular PS34--PS35 do
not prove DP27, RB19, or the full descendant relation.

## 8. Consequences for the remaining stress estimates

PS2 exactly identifies when explicit remainders bounded by
\(C\chi(R)/R^2\), such as the two-source Wick term CW15,
vanish through all scales. It also identifies a necessary
condition for the requested exponent range. There is no
deduction of \(s_*=0\) from the mere absence of a spectral
atom in each finite transverse approximation; RB's possible
concentration at one remains a real issue.

PS24--PS26 supply a bounded plane covariance space for the
reflection-odd sector and a controlled signed spectral
density for its one-spin plane response. They do not estimate
the signed retained tensor residual, collision-conditioned
four-current quantities, or the higher magnetic hierarchy.
The geometry, model, free-state prescription, and all original
Schwartz, OS, and Möbius requirements are unchanged.

## Inputs and provenance

- [RB](reflected-current-boundary.md), RB1--RB16: the finite
  positive plane measure, gradient infrared input, positive
  transfer construction, and critical susceptibility identity.
- [DP](rooted-dipole-response.md), DP3--DP9 and DP1: exact
  reflection folding, disagreement colors, and one-spin
  positive dipole domination. PS22 is the two-local-observable
  application whose color proof is given here.
- [ADC]: Michael Aizenman and Hugo Duminil-Copin,
  *Marginal triviality of the scaling limits of critical 4D
  Ising and \(\varphi^4_4\) models*, June 18, 2020 author
  version, Proposition 4.2, Proposition 4.7 and Corollary 4.8.
  Only their stated all-dimensional nearest-neighbor
  monotonicity inequalities are adopted, at subcritical
  temperature before the explicit Fatou passage PS12.

[ADC]: https://www.ihes.fr/~duminil/publi/20194dising.pdf

## Fifteenth-batch continuation: transverse spectra and profile transport

[Transverse spectral transport](transverse-spectral-transport.md),
TS3--TS11, extends the present zero-momentum measure to a weakly
continuous positive family \(\vartheta_p\), with
\(\mathsf S_n(p)\le C/[1+n^2\omega_\perp(p)]\).
Every nonzero transverse momentum has zero endpoint atom; the
sign of the \(p=0\) atom in PS2 remains unresolved. TS19--TS21
also give complex \(L^2(\vartheta_p)\) response densities and
bounds for actual transverse packets. The critical signed-row
limits use absolute summability in the original critical law.

TS22--TS28 supplies the previously missing sufficient bridge
from a spectral endpoint condition to smooth transverse tests:
a uniform small-momentum tail-\(L^2\) condition gives the
one-spin descendant, with band-limited error
\(C[\epsilon(\delta)+\delta^{-2}/\chi(R)]\), followed by
Schwartz approximation. Uniformity in small \(p\) is an
additional hypothesis, still unproved. Separately TS15--TS17
removes entire thin normal cylinders and weakens the geometric
ratio condition to simultaneous escape in normal height and
transverse distance. These are one-spin results and criteria;
they do not establish a full magnetic-source theorem.
