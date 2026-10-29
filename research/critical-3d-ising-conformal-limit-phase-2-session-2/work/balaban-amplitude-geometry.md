# A surface-variance budget for the full positive insertion law

Date: 2026-10-28 (America/Los_Angeles). Forward derivation from main
63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d, with this unit unchanged
after 1ea8efde0e28fa41e1b2ce3ea51363e964b1cf6c. The complete ENTRY and
root guide were read. This is a new author derivation, without an
independent audit of the inherited separator mass estimate.

## 1. The stronger amplitude range

BPL proves an exact uncut local action for positive flag weights at
log amplitude of order at most \(n^{-3}\). The volume bound used
there can be improved twice. A raw cube of side comparable to \(n\)
contains only \(O(n^2)\) separator spins and meets only a bounded
number of flag supports. More substantially, an ordinary-pair
variance estimate replaces the diameter of its raw spin alphabet
by the square root of that number in the positive reweighting step.

The resulting sufficient amplitude is
\[
 U_{\rm geo}(n)=\Theta(n^{-1}).
 \tag{BAG1}
\]
It still applies simultaneously at every flag site, with no
insertion-component cutoff, at every retained interior record,
and under arbitrary additional real linear fields and raw pins.
All nonlinear terms remain in the actual normalized measure.

This note also improves the pressure-localization prefactor.
Only a finite exterior shell can affect a finite raw patch.
Counting its separator sites, and using the complete weighted
disagreement estimate before projecting to the target, changes
the earlier \(n^5\) bound to \(n^2\). The full retained-action
norm consequently satisfies
\[
 \|\Phi\|_a\le
 C_{a,\theta,\ell}\,U
       [p_U+p_U^{1-\theta}n^{2\theta}],
 \qquad 2a<\theta\,\log(4/3)/3.
 \tag{BAG2}
\]
Here \(p_U\) is the optional fixed-good-chart rarity bound;
\(p_U=1\) is always permitted. At the new amplitude
\(U=U_{\rm geo}\), any fixed \(\theta<1/2\) gives a vanishing norm
without using rarity. This is an actual complete local action,
not a rare-event moment being identified with an activity series.

Order-one amplitudes on all overlapping supports are still
outside this proof. A finite product example at the end identifies
the unavoidable square-root block cost in a generic bounded-weight
Hamming comparison; it is not a counterexample for the original
Ising flags.

## 2. Fixed object and exact geometric count

Keep the original interior record \(\tau\), its true strong
marginal \(\nu_{\rm int}\), and the ordinary separator
\(\Sigma_m\), \(m=n+1\). The conditional pair kernel
\(\mathcal K^\tau\) has the inherited arbitrary-field covariance
row bound \(\chi=105\), also after every raw pin and vertex deletion.
Its bonds are at most \(\beta_c\). No new mass assertion is assigned
to a hard bad-event posterior.

The original Boolean flag \(b_x\) has support
\[
 F_x=\Gamma_x\subset mx+[0,m]^3,\qquad
 |F_x|\le6n^2,\qquad
 \sup_i\#\{x:i\in F_x\}\le b_0:=8.
 \tag{BAG3}
\]
The actual positive law and its finite insertion pressure are
\[
 \mathcal K_u^\tau(dS)
  =\frac{\exp(\sum_{x\in\Lambda}u_xb_x(S))}
         {\mathcal K^\tau\exp(\sum_{x\in\Lambda}u_xb_x)}
      \mathcal K^\tau(dS),\qquad
 P_\Lambda^\tau(u)
  =\log\mathcal K^\tau\exp\Bigl(\sum_{x\in\Lambda}u_xb_x\Bigr),
 \quad 0\le u_x\le U.
 \tag{BAG4}
\]
Equivalently, \(z_x=e^{u_x}-1\) and the positive expansion is
\(\sum_{I\subset\Lambda}z^I\mathcal K^\tau(b_I)\). All connected
insertion sizes are included.

For the block construction let
\[
 \begin{gathered}
 L=\max\{m,\lceil48\beta_c\chi\rceil\},\quad
 w=2L+1,\quad V=w^3,\quad q_L=\lfloor2L/m\rfloor+1,\\
 J_L=\min\{V,3w^2q_L\},\qquad
 N_L=(q_L+1)^3,\qquad
 N_h=(w+2m)^3-V.
 \end{gathered}
 \tag{BAG5}
\]
Every raw block \(B_c=D\cap[c-L,c+L]^3\), with
\(D\subset\Sigma_m\), contains at most \(J_L\) sites. Indeed in
each coordinate there are at most \(q_L\) multiples of \(m\)
inside an interval of length \(2L\), and the union of the three
families of separator planes has at most \(3q_Lw^2\) sites.

At most \(N_L\) different flag supports can meet the block.
In one coordinate a coarse cube meeting \([c-L,c+L]\) has its
anchor in an interval of length \(2L/m+1\), containing at most
\(\lfloor2L/m\rfloor+2=q_L+1\) integers. Taking the product
proves the count. Raw pins, an irregular finite domain, and
omitting insertion factors can only decrease both counts.

Thus the common nonlinear weight in one block satisfies
\[
 1\le W\le e^A,\qquad A=N_LU,\qquad
 |\log W(\sigma)-\log W(\sigma')|
       \le b_0U\,H(\sigma,\sigma'),
 \tag{BAG6}
\]
where \(H\) is raw Hamming distance. The key point is that
\(N_L=64\) once \(L=m\), rather than a bound proportional to
the number of raw spins.

## 3. An ordinary-pair variance lemma

Put
\[
 C_{\rm pin}=1+6\beta_c\chi.
 \tag{BAG7}
\]
For an ordinary pair law \(\mu\) on \(N\) raw separator spins
and every real function \(f\) with Hamming Lipschitz constant
at most one,
\[
 \boxed{\operatorname{Var}_\mu f\le C_{\rm pin}^2N/4.}
 \tag{BAG8}
\]
The estimate is uniform in all real fields and all ordinary
raw boundary conditions.

To prove it, expose the \(N\) spins in any fixed order and use
the Doob martingale of \(f\). At an exposure step, compare the
two remaining ordinary pair laws after pinning the newly exposed
spin to plus or minus. They are ordered ferromagnetic laws.
The common-uniform monotone heat-bath construction gives a
coupling whose expected number of disagreements equals half
the sum of their magnetization differences. Each changed
neighbor field differs by \(2\beta_c\). Interpolation and the
ordinary covariance row bound give expected Hamming distance
at most \(6\beta_c\chi\) for the remaining spins. Including the
exposed spin itself, the two conditional expectations of \(f\)
differ by at most \(C_{\rm pin}\).

The conditional variance of that martingale increment is at
most \(C_{\rm pin}^2/4\), since its two possible values have
that range. Sum the orthogonal martingale increments to obtain
(BAG8). Every law used in this argument is an ordinary pair
law with raw pins; the nonlinear weight has not been inserted.

If \(\mu_W\) is a normalized positive reweighting with
\(1\le W\le e^A\), then choosing the ordinary mean as a trial
centering constant gives
\[
 \operatorname{Var}_{\mu_W}f
 \le e^A\operatorname{Var}_\mu f
 \le e^AC_{\rm pin}^2N/4.
 \tag{BAG9}
\]
This is a bounded-density comparison, not a covariance theorem
for the weighted law.

## 4. Reweighting a coupling with a variance cost

Let \(\mu,\nu\) be two ordinary pair laws on the same raw block
of \(N\le J_L\) spins. Let \(\pi\) be any coupling and
\(h=\pi H\). Suppose one common weight satisfies
\[
 1\le W\le e^A,\qquad
 |\log W(\sigma)-\log W(\sigma')|\le\ell H(\sigma,\sigma').
 \tag{BAG10}
\]
The following bound improves the alphabet-diameter estimate
used in BPL:
\[
 \boxed{
 W_{1,H}(\mu_W,\nu_W)
 \le e^Ah+
  \frac{C_{\rm pin}\sqrt N}{2}\,
     e^A(1+e^A)\sqrt{A\ell h}.
 }
 \tag{BAG11}
\]
Here \(W_{1,H}\) is finite Hamming transportation distance.
Finite transportation duality identifies it with the supremum
of the expectation difference over Hamming-1-Lipschitz functions.
This is the finite linear-programming primal-dual identity;
no mixing or transport inequality is being assumed.

For the proof let \(Z_\mu=\mu W\), \(Z_\nu=\nu W\), and
\[
 D(\sigma,\sigma')
 =W(\sigma)/Z_\mu-W(\sigma')/Z_\nu.
 \tag{BAG12}
\]
Its \(\pi\)-mean is zero. Moreover
\[
 \begin{split}
 \|W(\sigma)-W(\sigma')\|_{L^2(\pi)}
    &\le e^A\sqrt{A\ell h},\\
 \|D\|_{L^2(\pi)}
    &\le(1+e^A)
             \|W(\sigma)-W(\sigma')\|_{L^2(\pi)}.
 \end{split}
 \tag{BAG13}
\]
The first inequality follows from
\[
 |W(\sigma)-W(\sigma')|
 \le e^A\min\{A,\ell H(\sigma,\sigma')\}
 \quad\hbox{and}\quad
 \min\{A,\ell H\}^2\le A\ell H.
\]
For the second, split \(D\) into the raw weight difference
divided by \(Z_\mu\), and the normalizer difference times
\(W(\sigma')/(Z_\mu Z_\nu)\). Both normalizers are at least
one, \(|Z_\mu-Z_\nu|\) is bounded by the first \(L^2\) norm,
and \(W\le e^A\).

For a 1-Lipschitz \(f\), its expectation difference is
\[
 \pi\!\left[\frac{W(\sigma)}{Z_\mu}
                   (f(\sigma)-f(\sigma'))\right]
       +\pi[f(\sigma')D].
 \tag{BAG14}
\]
The first term has absolute value at most \(e^Ah\). Center the
second by \(\nu f\), apply Cauchy--Schwarz, and use the ordinary
variance (BAG8). Equations (BAG13) prove (BAG11).

There is a second estimate for changing the weight at a fixed
ordinary base law. Suppose \(W_0,W_1\in[1,e^A]\) and
\(\operatorname{osc}\log(W_1/W_0)\le2b_0U\). Interpolate their
logarithms. Every intermediate weight remains in \([1,e^A]\).
For a 1-Lipschitz \(f\), differentiation gives its covariance
with \(g=\log(W_1/W_0)\). Equations (BAG9) and
\(\operatorname{Var}g\le(\operatorname{osc}g)^2/4\) give
\[
 \boxed{
 W_{1,H}(\mu_{W_0},\mu_{W_1})
 \le\frac{C_{\rm pin}\sqrt N}{2}e^{A/2}b_0U.
 }
 \tag{BAG15}
\]
It suffices to integrate the covariance bound and then use the
same finite transport duality. Unlike a total-variation bound
multiplied by \(N\), this costs only \(\sqrt N\).

## 5. The nonlinear block influence

Consider two exterior raw configurations of \(B_c\) differing
at a single spin \(j\notin B_c\). Let \(d_c(j)\) be the number
of ordinary edges from \(j\) into \(B_c\). BPL's ordinary-pair
coupling gives \(h_c^0(j)\le\beta_c\chi d_c(j)\).

First use the same nonlinear weight with the two ordinary
base laws. Apply (BAG11), with \(A=N_LU\), \(\ell=b_0U\),
and \(N\le J_L\). Since \(d_c(j)\) is a nonnegative integer,
\(\sqrt{d_c(j)}\le d_c(j)\). Then change the exterior-dependent
weight at the second base law using (BAG15). At most \(b_0\)
factors contain \(j\), so its required log-oscillation bound
holds. This supplies a coupling with
\[
 h_c(j)\le P_L(U)d_c(j)
       +H_L(U)\mathbf1_{\{0<d_\infty(j,B_c)\le m\}},
 \tag{BAG16}
\]
where
\[
 \begin{split}
 P_L(U)&=e^{N_LU}\beta_c\chi+
    \frac{C_{\rm pin}\sqrt{J_L}}2
       e^{N_LU}(1+e^{N_LU})U\sqrt{N_Lb_0\beta_c\chi},\\
 H_L(U)&=\frac{C_{\rm pin}\sqrt{J_L}}2
                       e^{N_LU/2}b_0U.
 \end{split}
 \tag{BAG17}
\]
The indicator is sufficient because every flag has raw diameter
at most \(m\). The comparison also allows all additional
ordinary raw pins and arbitrary real linear fields.

Update every block \(B_c\) at rate \(1/V\). Each internal
disagreement is erased by exactly \(V\) blocks. Each nearest
neighbor of that spin belongs to exactly \(w^2\) cubes that
exclude the spin; there are at most six such neighbors.
At most \(N_h\) cube centers can meet its \(m\)-neighborhood
while excluding it. Thus the creation rate is at most
\[
 \gamma_L(U)=\frac{6P_L(U)}w+\frac{N_h}{V}H_L(U).
 \tag{BAG18}
\]
The deletion rate is one. This is the same finite block
coupling argument as BPL, with the new transportation costs.

An explicit sufficient choice is
\[
 \begin{split}
 \mathfrak D_L
 &=C_{\rm pin}\sqrt{J_L}\left[
       \frac{18\sqrt{N_Lb_0\beta_c\chi}}w
             +b_0\frac{N_h}{V}\right],\\
 \boxed{\quad
 U_{\rm geo}
   =\min\left\{\frac{\log2}{N_L},\frac1{8\mathfrak D_L}\right\},
 \qquad 0\le U\le U_{\rm geo}.
 \quad}
 \end{split}
 \tag{BAG19}
\]
Indeed \(e^{N_LU}\le2\) and
\[
 \gamma_L(U)
 \le\frac{12\beta_c\chi}{w}+\mathfrak D_LU
 \le\frac18+\frac18=\frac14.
 \tag{BAG20}
\]
The first inequality uses
\(e^{A}(1+e^A)/2\le3\) and \(e^{A/2}/2\le1\).
The second uses \(L\ge48\beta_c\chi\).

For sufficiently large \(n\), \(L=m\), \(N_L=64\),
\(J_L=9w^2\), and \(N_h/V\to7\). Therefore the second branch
in (BAG19) determines the asymptotic, and
\[
 \boxed{
 \lim_{n\to\infty}nU_{\rm geo}(n)
       =\frac1{336b_0C_{\rm pin}}.
 }
 \tag{BAG21}
\]
This establishes the stated inverse-linear amplitude range.
The constants are conservative sufficient bounds.

## 6. Spatial comparison and the complete hidden kernel

Set
\[
 R_*=2L+m,\qquad
 \alpha=\frac{\log(4/3)}{R_*},\qquad
 \kappa=e^{\alpha R_*}\gamma_L(U)\le\frac13.
 \tag{BAG22}
\]
A disagreement created in a block by an exterior disagreement
at \(j\) is at raw distance at most \(R_*\) from \(j\).
Consequently the same drift inequality holds in site weights
\(v_i=e^{\alpha\|i-j\|_\infty}\), with creation factor \(\kappa\).

For clarity, finite raw spin configurations form a product
space. Telescope different exterior records one coordinate at
a time and concatenate the finite weighted transportation
couplings. Run the two actual nonlinear block heat-bath chains
with those update couplings. Their finite state spaces have
strictly positive specifications and their Gibbs laws are
their unique invariant laws. A stationary coupling of the two
chains exists. Taking its weighted disagreement drift proves
the spatial bound; there is no assumed mixing estimate for a
nonlinear or hard-label posterior.

If a differing spin \(j\) lies outside the finite raw domain
\(D\), blocks containing \(j\) are truncated and cannot erase
it. Their forcing must be included. Each neighbor belongs to
\(V\) blocks, and at most \((w+2m)^3\) centers see its
factor neighborhood. The resulting complete comparison is
\[
 \boxed{
 \sum_{i\in D}e^{\alpha\|i-j\|_\infty}
       \Pr(\sigma_i\ne\sigma'_i)
 \le C_b:=
 \frac{e^{\alpha R_*}}{1-\kappa}
       \left[6P_L(U)+
           H_L(U)\frac{(w+2m)^3}{V}\right].
 }
 \tag{BAG23}
\]
For \(L=m\), \(C_b\) is bounded uniformly in \(n\) throughout
the amplitude range. This follows directly from (BAG19):
\(U\sqrt{J_L}\) is bounded, \(N_L=64\), and \(N_h/V\) stays
bounded away from zero.

The same summation over exterior sites as BPL18 implies
uniform boundary locality on any fixed finite target, and
uniqueness of the infinite nonlinear hidden specification.
Every subsequential limit satisfies its finite-range DLR
equations; the uniform boundary estimate identifies all such
limits. At finite \(\Lambda\) this is exactly the tilted law
(BAG4). For an infinite coefficient pattern it defines one
hidden kernel at each fixed retained record, not a unique
state for the original strong retained law.

## 7. A smaller finite-patch error

For the pressure calculation use exactly the BPL plus-boundary
patch
\[
 D_x(k)=\Sigma_m\cap
       \bigl(mx+[-mk,m(k+1)]^3\bigr),\qquad k\ge0.
 \tag{BAG24}
\]
Retain all actual interior fields and all factors meeting the
patch, evaluated at plus exterior raw values. For
\(q_x(\tau;t)=\mathcal K_{tu}^\tau(b_x)\), let \(q_{x,k}\)
be its finite-patch counterpart.

Only exterior separator sites at distance at most \(m\)
from the patch can affect this specification. Cover them
by ownership blocks \(mz+[0,m-1]^3\). The enlarged cube
intersects at most \((2k+4)^3\) such blocks, whereas
\((2k+1)^3\) complete ownership blocks lie in the patch and
contribute no exterior sites. Each ownership block contains
\[
 w_n=m^3-(m-1)^3\le3m^2
\]
separator spins. There are therefore at most
\[
 B_k^{\rm out}
     =w_n[(2k+4)^3-(2k+1)^3]
 \tag{BAG25}
\]
possibly relevant exterior sites. The bound includes the
closed upper face of the patch; overcounting is harmless.
Every exterior site is at distance at least \(mk\) from
the full target \(F_x\).

For one changed exterior site, the weighted sum (BAG23)
already bounds the probability that any target spin differs:
\[
 \Pr(\sigma_{F_x}\ne\sigma'_{F_x})
 \le\sum_{i\in F_x}\Pr(\sigma_i\ne\sigma'_i)
 \le C_b e^{-\alpha d_\infty(j,F_x)}.
\]
An additional factor \(|F_x|\) is unnecessary here. Telescope
the at most \(B_k^{\rm out}\) exterior sites and then average
the actual exterior law. Uniformly over \(0\le t\le1\),
\[
 \boxed{
 |q_x-q_{x,k}|\le d_k^{\rm geo}
 :=\min\{1,C_bB_k^{\rm out}e^{-\alpha mk}\}.
 }
 \tag{BAG26}
\]
In particular, once \(L=m\),
\[
 \alpha m=c_*:=\log(4/3)/3,\qquad
 d_k^{\rm geo}\le
       \min\{1,Cn^2(k+1)^2e^{-c_*k}\}.
 \tag{BAG27}
\]
The constant is uniform over the allowed amplitude range,
retained record and finite insertion window.

## 8. Exact uncut retained action and its norm

Let \(u_x(\tau)\) be a local retained function of radius
\(\ell\), as in BPL19--BPL25. Its support may include the
fixed BPC good-chart indicator. The actual derivative identity
is unchanged:
\[
 P_\Lambda^\tau(u)
   =\sum_{x\in\Lambda}u_x(\tau)
                \int_0^1q_x(\tau;t)\,dt.
 \tag{BAG28}
\]
Use \(p_U=1\) without a chart restriction. If \(u_x=0\)
off the original retained-good set, BIS24 instead gives
\[
 p_U=\min\{1,\delta e^{\eta_{n,r}+2\epsilon_n+27U}\}.
\]
Clip \(q_{x,k}\) to \([0,p_U]\), calling it \(a_{x,k}\).
Define \(\Phi_{x,0}=u_x\int_0^1a_{x,0}\,dt\) and
\(\Phi_{x,k}=u_x\int_0^1(a_{x,k}-a_{x,k-1})\,dt\) for
\(k\ge1\). Their retained supports are contained in
\(N_{k+\ell+2}(x)\), with
\[
 \begin{gathered}
 P_\Lambda^\tau(u)=\sum_{x\in\Lambda}\sum_{k\ge0}\Phi_{x,k}^\tau,
 \qquad
 \|\Phi_{x,0}\|_\infty\le Up_U,\\
 \|\Phi_{x,k}\|_\infty
       \le U\min\{p_U,d_k^{\rm geo}+d_{k-1}^{\rm geo}\}.
 \end{gathered}
 \tag{BAG29}
\]
The telescope is exact. It keeps every generated many-body
term and every finite positive normalization.

For the full diameter-weighted interaction norm,
\[
 \begin{split}
 \|\Phi\|_a\le{}&
   (2\ell+5)^3e^{2a(\ell+2)}Up_U\\
 &+U\sum_{k\ge1}
   (2k+2\ell+5)^3e^{2a(k+\ell+2)}
       \min\{p_U,d_k^{\rm geo}+d_{k-1}^{\rm geo}\}.
 \end{split}
 \tag{BAG30}
\]
It is finite if \(2a<\alpha m\). At fixed \(\ell\), once
\(L=m\), interpolate the minimum with exponent \(0<\theta<1\).
Equation (BAG27) gives (BAG2) whenever \(2a<\theta c_*\);
the summation then has polynomial prefactor
\((k+1)^{3+2\theta}\) and exponential rate \(\theta c_*-2a>0\).

On the balanced threshold \(K_n=\kappa_0\log n+O(1)\),
\(p_U\le n^{-\kappa_0/1024+o(1)}\) at nonzero good amplitudes.
The second term of (BAG2), at the full new amplitude, is
at most
\[
 n^{-1-\kappa_0(1-\theta)/1024+2\theta+o(1)}.
 \tag{BAG31}
\]
Without rarity, take \(p_U=1\) and \(\theta<1/2\).
The action norm then tends to zero at a fixed positive
coarse diameter rate satisfying the displayed condition.

Truncation at radius index \(K\) costs
\[
 \left|P_\Lambda^\tau(u)
       -\sum_{x\in\Lambda}\sum_{k=0}^K\Phi_{x,k}^\tau\right|
 \le U|\Lambda|\min\{p_U,d_K^{\rm geo}\}.
 \tag{BAG32}
\]
This is a deterministic bound on the actual complete retained
weight, uniform in \(\tau\). It can be normalized against
the true \(\nu_{\rm int}\) and any common retained weight.
It does not replace that critical marginal by a product law.

Repeated positive rounds on the same unchanged Boolean flags
aggregate exactly by adding their \(u_x\)'s. Thus (BAG19)
also applies to any number of rounds whose cumulative local
amplitude stays below \(U_{\rm geo}\). For example a
fixed per-round amplitude \(c\,n^{-3}\) permits order \(n^2\)
rounds at this same cell scale, with a sufficiently small
constant determined by (BAG21). This is not an iteration
through changed flags, records, or scales.

## 9. Why a generic block estimate retains a square-root cost

The square-root alphabet factor in (BAG15) cannot be replaced
by a dimension-independent constant using only a bounded
positive factor and the ordinary variance input. Consider
independent spins \(\sigma_1,\ldots,\sigma_N\), let
\(S_N=\sum_i\sigma_i\), and take one exterior spin \(j\).
Use the Boolean factor
\[
 b(\sigma_j,\sigma_1,\ldots,\sigma_N)
       =\mathbf1_{\{\sigma_j=+1,\ S_N>0\}}.
 \tag{BAG33}
\]
For exterior \(j=-1\) the block law is unchanged; for
\(j=+1\) it is weighted by \(e^{U\mathbf1_{\{S_N>0\}}}\).
By symmetry its total-spin mean changes by
\[
 \frac{(e^U-1)\,\mathbb E|S_N|/2}
          {1+(e^U-1)\Pr(S_N>0)}
 \ge \frac{1-e^{-U}}2\,\mathbb E|S_N|.
 \tag{BAG34}
\]
The function \(S_N/2\) is Hamming-1-Lipschitz. Also
\(\mathbb ES_N^2=N\), \(\mathbb ES_N^4\le3N^2\), so
the elementary second-moment bound applied to \(S_N^2\)
gives
\(\Pr(S_N^2\ge N/2)\ge1/12\) and
\(\mathbb E|S_N|\ge\sqrt N/(12\sqrt2)\).
Consequently the two block laws have
\[
 W_{1,H}\ge
       \frac{1-e^{-U}}{48\sqrt2}\sqrt N.
 \tag{BAG35}
\]
Such a factor can be supported on a face-sized set with
\(N=O(n^2)\). This example shows the order \(U\sqrt N\)
cost of a single changed boundary factor in the general
bounded-factor class. It does not establish a failure of
uniqueness at order-one amplitude, and it is not the original
Bałaban score flag. A stronger all-site amplitude theorem
would need additional flag structure, a different metric or
a genuine rarity-weighted block argument.

## 10. A logarithmic physical window without an insertion cutoff

For a microscopic spacing \(a_{\rm lat}\), write
\(T=\log(1/a_{\rm lat})\), choose fixed \(c>0\) and
\(\varepsilon>0\), and take
\[
 n=2^{\lceil\log_2(cT)\rceil},\qquad
 K=\left\lceil\frac{(3+\varepsilon)T}{c_*}\right\rceil,
 \qquad 0\le u_x\le U_{\rm geo}(n).
 \tag{BAG36}
\]
Let \(\Lambda\) consist of cells meeting a fixed bounded
macroscopic window, so \(|\Lambda|=O(a_{\rm lat}^{-3}n^{-3})\).
The coefficient-locality radius \(\ell\) is fixed. No rarity
is needed in this corollary; use \(p_U=1\).

Equations (BAG21), (BAG27) and (BAG32) give
\[
 \begin{split}
 \sup_\tau\left|P_\Lambda^\tau(u)
       -\sum_{x\in\Lambda}\sum_{k=0}^K\Phi_{x,k}^\tau\right|
 &\le C U_{\rm geo}|\Lambda|n^2(K+1)^2e^{-c_*K}\\
 &=O(a_{\rm lat}^{\varepsilon}),\\
 a_{\rm lat}m\,2(K+\ell+2)
 &=O(a_{\rm lat}T^2)\longrightarrow0.
 \end{split}
 \tag{BAG37}
\]
The first line is an error for the entire complete nonlinear
pressure, at every retained record. In the second line the
two powers of \(K=O(T)\) cancel the factor \(n^{-2}\),
because \(n=\Theta(T)\). The third line is the maximal
physical support diameter of the truncated retained action.

Thus the full uncut insertion weight, throughout the new
inverse-linear amplitude range, has a finite-range action
approximation with vanishing whole-window error and physical
range. Normalizing either weight against the same true
retained marginal and any common integrable retained factor
preserves the usual deterministic relative bounds: if the
displayed log error is \(e\), the normalized density ratio
lies between \(e^{-2e}\) and \(e^{2e}\). Neither the strong
retained law nor the full positive insertion model has been
replaced by independent weights.

## Source and remaining scope

* [balaban-positive-locality.md](balaban-positive-locality.md),
  BPL2, BPL11, BPL13--BPL18 and BPL19--BPL29: the original
  support geometry, ordinary-pair boundary coupling, finite
  block drift, and exact pressure telescope.
* [balaban-marked-locality.md](balaban-marked-locality.md),
  ML1: the ordinary-pair covariance envelope, including
  raw pins, arbitrary real fields and deleted graphs.
* [balaban-insertion-stability.md](balaban-insertion-stability.md),
  BIS24: the optional actual positive-law rare first derivative.
* [balaban-posterior-chart.md](balaban-posterior-chart.md),
  BPC3--BPC6: the fixed good-chart construction and exponent.

The raw variance lemma, variance-based coupling transfer,
inverse-linear amplitude condition, exterior-shell count and
improved full interaction norm are derived here. No new
published mass theorem for a nonlinear posterior is imported.
Arbitrary real linear source fields preserve the locality
argument; they do not preserve the unsourced rarity bound
without its separate source budget.

The hidden kernel is controlled uniformly at fixed retained
record. The original strong retained law, critical scale
propagation, nonzero scaling non-Gaussianity and the complete
conformal-limit proposition remain unresolved by this result.

The same batch's
[balaban-core-propagation.md](balaban-core-propagation.md) obtains
a fixed-amplitude uncut action using the original retained-good
chart and an activity-weighted raw-marked representation. It does
not import the arbitrary-raw-boundary uniqueness conclusion proved
here without a rare-chart assumption.
