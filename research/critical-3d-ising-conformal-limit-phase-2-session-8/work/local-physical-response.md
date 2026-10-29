# Complete local physical response to a distant pair

Date: 2026-10-29, UTC. Eleventh exploration batch.
Starting main: 89a25c04e947ccdd0e4eee49ca8d233b15c1842e.
Preceding own-unit publication: 581647a3f1438600ed03cb349662f6169a96bf9d.
Status: author derivations with the inherited inputs stated below;
not independently reviewed or formally certified. No literature
priority claim is made.

## 1. The local observable class is completed

Fix the actual critical free nearest-neighbor quartic law \(\mu\)
in dimension three, at \(g>0\), and a finite vertex set W.
Let \(G(x,y)=\mu(\phi_x\phi_y)>0\), with distinct endpoints outside
W, and define the finite **signed** marginal
\[
 \nu_{xy,W}(F)=
       \frac{\mu(\phi_x\phi_y F(\phi_W))}{G(x,y)}.
 \tag{LP1}
\]
Its total mass is one, but it need not be positive on every local
physical-spin event. We keep that distinction throughout.
Write \(\mu_W\) for the ordinary physical marginal.

This note proves three extensions of AS's fixed local quadratic
algebra.

1. Every fixed even local physical monomial has a quantitative
   relative two-point response bound. Repeated source labels are
   retained, and no factorization of a local amplitude is assumed.
2. The complete finite local **magnetic** generating functions,
   at arbitrary fixed complex sources, obey the same bound.
3. The signed measures in LP1 converge to \(\mu_W\) in variation
   norm, uniformly over all pairs with both endpoints remote.
   This compares every bounded local physical observable at once,
   including local sign events and discontinuous amplitude events.

For a finite set U define the cross budget
\[
 \mathcal D_U(x,y)=
       \frac{\sum_{u,v\in U}G(x,u)G(y,v)}{G(x,y)}.
 \tag{LP2}
\]
The companion [UD], UD2, gives
\(\mathcal D_U=O(r^{-\eta})\) for every \(\eta<1/3\), with
\(r=\min(|x|_\infty,|y|_\infty)\), without an aspect-ratio or
angular restriction. This is used only after the local functional
estimates have been proved.

For monomials and compact magnetic-source families the resulting
rate is \(O(r^{-\eta})\). For the full variation norm we prove,
for every fixed \(N>0\),
\[
 \boxed{\quad
 \|\nu_{xy,W}-\mu_W\|_{\rm var}
       \le C_{g,W,N}[\log(2+r)]^{-N}
       \quad(r\ \text{sufficiently large}).
 \quad}
 \tag{LP3}
\]
Here \(\|\lambda\|_{\rm var}=|\lambda|(\mathbb R^W)\); for two
probability measures the usual total-variation distance is half
this norm. LP3 includes the disappearance of the negative part
of the signed marginal, since its mass is one.

This is a local response theorem for the original critical state.
It does not assert local IIC uniqueness, a growing-window estimate,
or stability under an extensive critically calibrated interaction.

## 2. Adopted inputs

[QCP], QCP4--QCP6, gives the multiplicity-correct physical Wick
bound and its first-source pairing inequality. For an even list
A of labeled field occurrences, write \(H_A=\mu(\phi_A)\).
Then, with label 1 distinguished,
\[
 H_A\le \sum_{j\ne1}G(z_1,z_j)H_{A\setminus\{1,j\}}.
 \tag{LP4}
\]
Every occurrence is a separate label, even at repeated physical
vertices. LP4 comes from QCP5's exact source-label switching
probability and a union bound.

The lower comparison \(H_{A+B}\ge H_AH_B\) is the physical
quartic second Griffiths inequality, [GPPS], Proposition 3.18.
The uniform fixed-order local moments are in QCP7--QCP9.
All these statements hold first in finite free graphs and pass
to the actual critical free state.

The physical field has a positive smooth finite-dimensional
density and satisfies local integration by parts for the
quartic Hamiltonian. This follows directly from its finite-volume
density and its DLR conditional density; the required moment
bounds are the preceding inherited input.

The new work below is the two-step pairing estimate, its entire
magnetic-source sum, and a signed local-density regularity argument
that permits variation-norm comparison. A polynomial moment
argument alone would not justify LP3.

## 3. A complete local monomial inequality

Let \(A=(z_1,\ldots,z_{2k})\) be an even list of local occurrences.
Apply LP4 first to the label x in the list \(x,y,A\):
\[
 H_{xyA}\le G(x,y)H_A+
                 \sum_iG(x,z_i)H_{y,A\setminus\{i\}}.
\]
For each term of the sum, apply LP4 again, now to y. Combined
with the second Griffiths inequality, this gives
\[
 \boxed{\quad
 0\le H_{xyA}-G(x,y)H_A
 \le\sum_{i\ne j}
     G(x,z_i)G(y,z_j)H_{A\setminus\{i,j\}}.
 \quad}
 \tag{LP5}
\]
This is a finite-volume identity-based inequality; repeated local
vertices cause no change to the labeled sum.
Its infinite-volume version follows by moment convergence.

For every fixed even local monomial \(\phi_A\), LP5 implies
\[
 0\le \nu_{xy,W}(\phi_A)-\mu(\phi_A)
       \le C_{g,A}\mathcal D_W(x,y).
 \tag{LP6}
\]
Odd monomials have both expectations equal to zero by global
spin-flip symmetry. Hence every fixed local polynomial P satisfies
\[
 |\nu_{xy,W}(P)-\mu(P)|
       \le C_{g,W,P}\mathcal D_W(x,y).
 \tag{LP7}
\]
There is no requirement that P lie in the algebra generated by
onsite squares and nearest-neighbor products.

The same two-step source-label estimate is used in the companion
[multisource note][QM] for derivatives of a general source-current
partition function. The physical marginal extension here is
separate from that positive-current argument.

## 4. Complete finite magnetic sources

For \(h=(h_u)_{u\in W}\in\mathbb C^W\), put
\[
 L_{xy}(h)=\frac{\mu(\phi_x\phi_y e^{\sum_{u\in W}h_u\phi_u})}
                      {G(x,y)},\qquad
 L_0(h)=\mu(e^{\sum_{u\in W}h_u\phi_u}).
 \tag{LP8}
\]
These are entire functions of the finitely many magnetic sources.
For fixed endpoints this follows from quartic confinement.
The bounds below supply endpoint-uniform control.

Let \(h^\#_u=|h_u|\). Sum LP5 over all label lists with the
coefficients of the exponential series. The factor \(n(n-1)\)
from the two distinguished local occurrences cancels the
corresponding factorial. Since every monomial difference in LP5
is nonnegative,
\[
 \boxed{\quad
 |L_{xy}(h)-L_0(h)|
 \le
 \frac{
       (\sum_u|h_u|G(x,u))(\sum_v|h_v|G(y,v))}
      {G(x,y)}
       L_0(h^\#).
 \quad}
 \tag{LP9}
\]
All series are absolutely convergent. Alternatively one may
first sum finite Taylor polynomials and use the Wick envelope
below to pass to the entire series.

The multiplicity-correct Wick bound gives
\[
 L_0(h^\#)
 \le \exp\!\left\{
       \frac12\sum_{u,v\in W}|h_u||h_v|G(u,v)\right\}.
 \tag{LP10}
\]
In particular, for every fixed complex compact K,
\[
 \sup_{h\in K}|L_{xy}(h)-L_0(h)|
          \le C_{g,W,K}\mathcal D_W(x,y).
 \tag{LP11}
\]
Cauchy's formula on a larger compact set gives the same estimate
for every fixed mixed source derivative.

For real h, let
\(d\mu^h=e^{h\cdot\phi_W}d\mu/L_0(h)\).
Since \(\mu(\phi_W)=0\), Jensen gives \(L_0(h)\ge1\), and LP11
therefore yields
\[
 \sup_{h\in K\cap\mathbb R^W}
 \left|\frac{\mu^h(\phi_x\phi_y)}{G(x,y)}-1\right|
       \le C_{g,W,K}\mathcal D_W(x,y).
 \tag{LP12}
\]
These are complete finite magnetic-source experiments at the
original fixed critical law. No new global critical temperature
is assigned to the locally modified state.

Using UD2, LP7 and LP11--LP12 are \(O(r^{-\eta})\) for every
\(\eta<1/3\), uniformly over arbitrary remote endpoint pairs.

## 5. Uniform variation and regularity of the signed local density

### 5.1 A radial/sign domination lemma

Set \(r_v=|\phi_v|\) and \(s_v=\operatorname{sign}\phi_v\).
Let U be finite and keep x,y outside U.
The one-site radial moments are
\[
       M_j=\int |t|^j\rho_g(dt),\qquad M_0=1.
\]
Log-convexity gives
\[
       M_j\le K_g M_{j+1}\quad(j\ge0),
       \qquad K_g=\max(1,M_1^{-1}).
 \tag{LP13}
\]

Fix a subset \(A\subset U\), an integer multiindex \(k\ge0\),
and define \(b_v\) to be the smallest integer at least \(k_v\)
with parity \(\mathbf1_A(v)\). Thus \(b_v-k_v\in\{0,1\}\).
If \(|A|\) is even, expansion of the ferromagnetic pair
interactions gives
\[
 0\le
 \mu\!\left(\phi_x\phi_y s_A\prod_{v\in U}r_v^{k_v}\right)
 \le K_g^{|U|}
        \mu\!\left(\phi_x\phi_y\prod_{v\in U}\phi_v^{b_v}\right).
 \tag{LP14}
\]
To see the comparison explicitly, the sign insertion imposes
current parity
\(\partial n=\{x,y\}\mathbin{\triangle}A\).
At a local vertex v its radial moment is \(M_{d_v(n)+k_v}\).
The physical monomial on the right has the same parity constraint
and moment \(M_{d_v(n)+b_v}\). Apply LP13 to each vertex where
the exponent was increased. All current coefficients are positive.
The source amplitudes at x,y are unchanged.
If \(|A|\) is odd, the expectation on the left is zero.

The same comparison holds with an absolute value when the radial
factor is a measurable function bounded in absolute value by
the displayed radial monomial. In a finite free graph, condition
on all radii: the remaining Ising model is ferromagnetic at zero
field, so every even sign correlation is nonnegative. Take the
absolute value of the radial coefficient before integrating.
Pass to the critical free state through the positive finite-volume
expansion and the uniform local moment bounds. More explicitly,
the signed insertion with \(s_A\), pushed onto the finitely many
local radii, is a positive measure in every free box. Its weak
limit is still positive; the possible sign discontinuities at
zero have zero mass under the smooth physical marginals.
Fixed polynomial envelopes are uniformly integrable. Positivity
and the moment domination therefore extend from continuous radial
tests to bounded measurable tests by the usual measure extension.

Now let F be any measurable function of \(\phi_U\), with
\[
       |F(\phi_U)|\le C\prod_{v\in U}(1+|\phi_v|)^K
 \tag{LP15}
\]
for a fixed K. For each radial vector, use its finite Walsh
expansion on \(\{\pm1\}^U\):
\[
 F(r_Us_U)=\sum_{A\subset U}f_A(r_U)s_A,\qquad
       |f_A(r_U)|\le C\prod_{v\in U}(1+r_v)^K.
\]
Expand this polynomial envelope and apply LP14 term by term.
For each resulting physical monomial, LP5 and the fixed local
moment bounds give
\[
 \boxed{\quad
 \left|\frac{\mu(\phi_x\phi_yF(\phi_U))}{G(x,y)}\right|
       \le C_{g,U,K,C}\,[1+\mathcal D_U(x,y)] .
 \quad}
 \tag{LP16}
\]
The constant is uniform over all measurable F obeying LP15.
No positivity of the signed marginal LP1 has been assumed.
For K=0, duality already gives a uniform variation-norm bound
when \(\mathcal D_U\) is bounded.

### 5.2 All fixed weighted local derivatives

Let \(U=W\cup\{v:\operatorname{dist}(v,W)=1\}\), keep x,y outside
U, and let \(f_{xy,W}\) be the Lebesgue density of LP1.
It exists by the local DLR density and integrability of
\(\phi_x\phi_y\); \(f_{0,W}\) denotes the ordinary marginal density.

For a multiindex alpha in the W variables, differentiating the
local Boltzmann density produces a polynomial
\(P_\alpha(\phi_U)\). Its degree and coefficients depend on
alpha,g,beta,W, and not on the endpoints or total volume:
\[
 \partial^\alpha e^{-H}
            =P_\alpha(\phi_U)e^{-H}.
 \tag{LP17}
\]
For example, the first derivative uses
\[
       -\partial_{\phi_v}H
       =-4g\phi_v(\phi_v^2-1)+\beta\sum_{z\sim v}\phi_z.
\]
Repeated derivatives do not enlarge U, since only the variables
in W are differentiated.

Local integration by parts and marginalization identify, in
the distributional sense,
\[
 \int F(z)\,\partial^\alpha f_{xy,W}(z)\,dz
       =\frac{\mu(\phi_x\phi_yP_\alpha(\phi_U)F(\phi_W))}
                    {G(x,y)}.
 \tag{LP18}
\]
The signs in LP18 agree with LP17: derivatives have been transferred
to the density. They can also be checked by starting with a smooth
compactly supported F and integrating by parts on both sides.

Apply LP16 to the right side, allowing
\(|F(z)|\le(1+|z|)^p\). The polynomial \(P_\alpha\) only increases
the fixed envelope exponent. Duality yields
\[
 \boxed{\quad
 \int_{\mathbb R^W}(1+|z|)^p
          |\partial^\alpha f_{xy,W}(z)|\,dz
       \le C_{g,W,p,\alpha}[1+\mathcal D_U(x,y)] .
 \quad}
 \tag{LP19}
\]
One can first read LP19 as a bound on distributional derivative
measures. Applying the argument to one more derivative in every
coordinate gives local Sobolev regularity and hence the density
derivatives in LP19. Equivalently, take smooth local mollifications,
use LP18--LP19 uniformly, and pass to the limit. The ordinary
density has the same fixed weighted-derivative bounds without
the cross-budget factor.

For completeness, finite-volume derivation and passage give the
same conclusion. For each fixed pair x,y the finite-volume
cross budgets converge to LP2, while all local moment constants
are volume independent. Local integration by parts passes under
those moment bounds. No uniform rate in the thermodynamic limit
is needed or asserted.

## 6. From entire sources to variation norm

Put
\[
       h_{xy}=f_{xy,W}-f_{0,W},\qquad m=|W|,\qquad
       \delta=\mathcal D_U(x,y).
\]
Assume \(0<\delta\le1/2\). LP19 bounds every fixed weighted
\(L^1\) derivative of \(h_{xy}\), uniformly in x,y.
With the convention
\(\widehat h(t)=\int e^{it\cdot z}h(z)\,dz\), LP9--LP10 give
\[
       |\widehat h_{xy}(t)|
          \le C_{g,W}\delta\,|t|^2e^{C_{g,W}|t|^2}.
 \tag{LP20}
\]
Repeated integration by parts and LP19 also give, for every
fixed integer k,
\[
       |\widehat h_{xy}(t)|
          \le C_{g,W,k}(1+|t|)^{-k}.
 \tag{LP21}
\]
All these estimates concern a signed density; positivity is
unnecessary for Fourier inversion.

Take \(T\ge2\). Splitting Fourier inversion at radius T gives,
for \(k>m\),
\[
       \|h_{xy}\|_\infty
       \le C_{g,W,k}
          \left[\delta T^{m+2}e^{C_{g,W}T^2}
                       +T^{m-k}\right].
 \tag{LP22}
\]
Split physical space at the same radius. The p-th weighted
\(L^1\) bound in LP19 gives
\[
       \|h_{xy}\|_1
       \le C_{g,W,p,k}
          \left[\delta T^{2m+2}e^{C_{g,W}T^2}
                       +T^{2m-k}+T^{-p}\right].
 \tag{LP23}
\]
Choose \(T^2=c\log(1/\delta)\), with a fixed small c so that
\(C_{g,W}c<1/2\), and absorb the bounded range of delta into
the constants. For any prescribed \(N>0\), choose
\(p\ge2N\) and \(k\ge2m+2N+1\). Then
\[
 \boxed{\quad
 \|\nu_{xy,W}-\mu_W\|_{\rm var}
       \le C_{g,W,N}
          [\log(e+1/\mathcal D_U(x,y))]^{-N},
       \qquad \mathcal D_U(x,y)\le\tfrac12 .
 \quad}
 \tag{LP24}
\]
If the budget is zero, LP20 gives zero Fourier transform and the
two measures agree. For the actual finite endpoints its terms
are positive, so this convention is only a limiting convenience.

Combining LP24 with UD2 proves LP3. For example, one can fix
any single exponent \(0<\eta<1/3\) in UD2; then
\(\log(1/\mathcal D_U)\ge \eta\log r-O(1)\).
The variation estimate is uniform over all bounded measurable
functions of the full local physical field.

The power rates in LP7 and LP11 do not imply a power rate for
LP24 by this proof. The Fourier argument uses every fixed
derivative order with its own constant. It yields every fixed
inverse-logarithmic power, not a uniform analytic bound in that
derivative order.

## 7. Complete bounded local defects

Let B be any real measurable function of \(\phi_W\), with
\(\|B\|_\infty\le M\), and define the specified finite local change
\[
       d\mu^B=\frac{e^B}{\mu(e^B)}\,d\mu,\qquad
       G^B(x,y)=\mu^B(\phi_x\phi_y).
 \tag{LP25}
\]
No parity assumption on B is needed; the original state is
spin-flip symmetric, so only its even contribution enters
the two-point insertion.
The exact ratio is
\[
       \frac{G^B(x,y)}{G(x,y)}
                =\frac{\nu_{xy,W}(e^B)}{\mu_W(e^B)}.
\]
Since \(e^{-M}\le\mu_W(e^B)\) and \(e^B\le e^M\),
\[
 \boxed{\quad
 \sup_{\|B\|_\infty\le M}
 \left|\frac{G^B(x,y)}{G(x,y)}-1\right|
       \le e^{2M}\|\nu_{xy,W}-\mu_W\|_{\rm var}.
 \quad}
 \tag{LP26}
\]
This is an infinite-dimensional family of bounded local defects,
with a uniform bound. It includes arbitrary local sign interactions
and bounded, nonsmooth amplitude interactions.

There is also a complete local experiment statement. Let
\[
 \nu^B_{xy,W}(F)
       =\frac{\mu^B(\phi_x\phi_yF)}{\mu^B(\phi_x\phi_y)}
       =\frac{\nu_{xy,W}(Fe^B)}{\nu_{xy,W}(e^B)} .
\]
For r sufficiently large the denominator is positive, uniformly
over \(\|B\|_\infty\le M\), by LP26. Elementary normalization gives
\[
 \sup_{\|B\|_\infty\le M}
       \|\nu^B_{xy,W}-\mu^B_W\|_{\rm var}
       \le C_M\|\nu_{xy,W}-\mu_W\|_{\rm var}.
 \tag{LP27}
\]
Thus the normalized distant-pair functional approaches the
actual locally tilted marginal uniformly over the complete
bounded family, with the rate in LP3.

Finite magnetic sources are unbounded local weights, but have the
stronger separate estimate LP12. Finite local quadratic defects
retain AS/UD's weighted-current theorem and its power rates.
LP26 is not used to infer either of those unbounded families.

## 8. Scope, ownership, and continuation

The previous AS note explicitly left arbitrary bounded physical
events outside its quadratic algebra. LP3 and LP24 pay that
extension by controlling the signed marginal itself. The steps
needed are the actual multiplicity-correct pairing bound,
radial/sign domination, and all fixed local density derivatives.
We never identify \(\phi_x\phi_y/G(x,y)\) with a positive density
on the full physical probability space.

The physical monomial inequality LP5 was also identified by the
multisource contributor when deriving its coupling-response
bound. The lead developed the entire magnetic-source and signed
local-density completion here. Both notes retain the inherited
QCP/GPPS sources. No independent audit of the unchanged current
construction or critical-state theorem was performed.

All statements keep W fixed. Smoothness in the finitely many
local spin values is distinct from spatial smoothness of a
continuum correlation function. This note supplies neither a
growing-support critical norm nor a magnetic scaling exponent.
It does not identify the complete amplitude mark with a scalar,
concentrate the splitting density, compare two original Ising
meshes, or prove non-Gaussianity or conformal covariance.

The completed local response theorem can now be used with arbitrary
bounded local physical probes, while UD and the multisource note
address positive current/amplitude/FK records. Their different
source measures and normalizations must remain explicit.

[QCP]: quartic-current-projection.md
[GPPS]: https://arxiv.org/html/2211.00319v2
[AS]: annular-source-decoupling.md
[UD]: unrestricted-source-decoupling.md
[QM]: quartic-multisource-comparison.md
