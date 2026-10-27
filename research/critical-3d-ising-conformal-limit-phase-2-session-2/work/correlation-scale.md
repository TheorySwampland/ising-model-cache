# A logarithmic density of substantial correlation scales

Date: 2026-10-27 (America/Los_Angeles). Exploration from main
49f1c565df74194b36742e46d1d820b2b6409726. The model is the prescribed
infinite-volume free critical nearest-neighbor Ising model on Z^3.
This note develops the published reflected-current inequality used in
[boundary-load.md](boundary-load.md). No critical exponent, pressure
upper power, boundary-entropy hypothesis, or continuum limit is assumed.

## 1. Outcome and source boundary

Put
\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f},
\qquad g(n)=G(ne_1),\qquad
B_R=\sum_{x\in[-R,R]^3\cap\mathbb Z^3}G(x)^2.
\tag{CS1}
\]
Here B_R denotes the truncated bubble; spatial boxes are Lambda_R.

There is c>0 such that
\[
\boxed{B_R\ge c\log R\qquad(R\ge2).}
\tag{CS2}
\]
Moreover, for a sufficiently small fixed delta>0 the set
\[
\mathcal E_\delta
=\{r\ge r_*:r^{3/2}g(\lfloor r\rfloor)\ge\delta\}
\tag{CS3}
\]
has positive lower logarithmic density. A constant y_*>0, obtained below,
can be chosen so that for 0<delta<y_*/2,
\[
\boxed{
\liminf_{T\to\infty}\frac1T
 \int_{r_*}^{r_*e^T}\mathbf1_{\mathcal E_\delta}(r)\frac{dr}{r}
\ge \frac{1/2-\delta/y_*}{2-\delta/y_*}>0.
}
\tag{CS4}
\]
Any density strictly less than 1/4 is obtained by choosing a sufficiently
small positive threshold; a single fixed threshold is not asserted to
attain density 1/4 exactly.

At these radii a macroscopic annulus has susceptibility mass at least
c delta r^(3/2), and a comparable box has spin-sum variance at least
c delta r^(9/2). These are selected-scale assertions. The all-radius
susceptibility bound in boundary-load.md remains chi_R>=c R^(4/3).

The published input is Duminil-Copin--Panis,
*New lower bounds for the (near) critical Ising and phi^4 models' two-point
functions*, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
Theorem 1.3, equation (1.13), and footnote 1 on MMS. Theorem 1.8 and
Remark 1.9 already prove bubble divergence and the weaker quantitative
bound B_(16R)^2>=c log R in dimension three. Equation (CS2) is the
deduction below, not a quotation of the paper's stated rate. No
literature-novelty claim is made.

## 2. Reducing the published inequality to one radial primitive

Define
\[
H_n^{\mathrm d}=\sum_{k=0}^n(k+2)g(k),\qquad
\chi_n=\sum_{x\in\Lambda_n}G(x).
\tag{CS5}
\]
At criticality the cited theorem gives, for all sufficiently large n,
\[
g(n)\ge\frac{c_0}{\chi_{4n}+nH_{4n}^{\mathrm d}}.
\tag{CS6}
\]
The constants absorb the fixed beta_c. Its sharp length is infinite
at beta_c, so no upper scale cutoff is imposed here. MMS gives that g
is nonincreasing and
\[
g(|x|_1)\le G(x)\le g(|x|_\infty).
\tag{CS7}
\]
Counting maximum-norm shells gives
\[
\chi_{4n}\le C\sum_{k=0}^{4n}(k+1)^2g(k)
           \le CnH_{4n}^{\mathrm d}.
\tag{CS8}
\]
For n>=2, monotonicity gives
\[
H_{4n}^{\mathrm d}-H_n^{\mathrm d}\le Cn^2g(n),\qquad
H_n^{\mathrm d}\ge
\sum_{k=\lceil n/2\rceil}^{n}(k+2)g(k)\ge cn^2g(n).
\tag{CS9}
\]
Thus H_(4n)^d<=C H_n^d, and (CS6)--(CS9) prove
\[
\boxed{n\,g(n)\,H_n^{\mathrm d}\ge c_1.}
\tag{CS10}
\]
This reduction requires no assumed power for g and no infrared bound.
The infrared estimate is useful for the different, all-radius
susceptibility deduction in boundary-load.md.

## 3. A continuous interpolation and exact differential identity

For r>=0 set
\[
\gamma(r)=g(\lfloor r\rfloor),\qquad
H(r)=\int_0^r s\gamma(s)\,ds.
\tag{CS11}
\]
The function gamma is nonnegative and nonincreasing. Hence H is
absolutely continuous and
\[
H'(r)=r\gamma(r)\quad\hbox{a.e.},\qquad
H(r)\ge\frac{r^2}{2}\gamma(r).
\tag{CS12}
\]
For integer n>=2,
\[
H(n)=\sum_{k=0}^{n-1}(k+1/2)g(k),\qquad
H(n)\le H_n^{\mathrm d}\le C H(n).
\tag{CS13}
\]
For the upper comparison, the k<n weights have bounded ratio; the
remaining term satisfies
(n+2)g(n)<=C(n-1/2)g(n-1), already present in H(n).
The k=0 terms have positive fixed weights.

For n<=r<n+1, H(r)>=H(n) and gamma(r)=g(n). Equation (CS10) implies
\[
r\gamma(r)H(r)\ge c_2\qquad(r\ge r_0).
\tag{CS14}
\]
Therefore (H^2)'=2HH'>=2c_2 almost everywhere beyond r_0, so, with a
fixed r_*>=2r_0 and a fixed y_*>0,
\[
\boxed{H(r)\ge y_*\sqrt r\qquad(r\ge r_*).}
\tag{CS15}
\]
For example y_* can be chosen as sqrt(c_2), reducing it if necessary.

Introduce logarithmic radius and dimensionless quantities
\[
r=r_*e^t,\qquad
Y(t)=\frac{H(r)}{\sqrt r},\qquad
Z(t)=r^{3/2}\gamma(r).
\tag{CS16}
\]
Almost everywhere,
\[
Y(t)\ge y_*,\qquad
Y'(t)=Z(t)-\tfrac12Y(t),\qquad
0\le\frac{Z(t)}{Y(t)}
=\frac{r^2\gamma(r)}{H(r)}\le2.
\tag{CS17}
\]
These identities constrain scale intermittency without asserting an
asymptotic exponent.

## 4. Logarithmic density of substantial correlations

Fix 0<delta<y_*/2 and put
\[
k_\delta=\tfrac12-\delta/y_*>0,\qquad
E_T=\{t\in[0,T]:Z(t)\ge\delta\}.
\tag{CS18}
\]
For w=log Y, (CS17) gives w'<=3/2 almost everywhere. Outside E_T,
\[
w'(t)=Z(t)/Y(t)-\tfrac12\le-k_\delta.
\tag{CS19}
\]
Integrating and using w(T)>=log y_* yields
\[
\begin{split}
\log y_*-\log Y(0)
&\le w(T)-w(0)\\
&\le\tfrac32|E_T|-k_\delta(T-|E_T|).
\end{split}
\]
Thus
\[
|E_T|\ge
\frac{k_\delta}{3/2+k_\delta}T
-\frac{\log(Y(0)/y_*)}{3/2+k_\delta}.
\tag{CS20}
\]
Since dt=dr/r, this proves (CS4), with a bounded finite-time loss. It
does not assume bounded gaps between successive good radii or regular
variation of g.

The same proof started at any R>=r_* gives
\[
\int_R^{Re^T}\mathbf1_{\mathcal E_\delta}(r)\frac{dr}{r}
\ge\rho_\delta T
-\frac{\log\{H(R)/(y_*\sqrt R)\}}{2-\delta/y_*},
\qquad
\rho_\delta=\frac{1/2-\delta/y_*}{2-\delta/y_*}.
\tag{CS21}
\]
The loss depends on the starting radius. The infrared bound H(R)<=CR
makes it at most C+(log R)/(2(2-delta/y_*)), but does not make it
uniform. No positive fraction in every moving fixed-length logarithmic
window is claimed.

## 5. Logarithmic growth of the actual bubble

Integrate the middle identity in (CS17):
\[
\int_0^T Z(t)\,dt
=Y(T)-Y(0)+\tfrac12\int_0^T Y(t)\,dt
\ge\tfrac{y_*}{2}T-Y(0).
\tag{CS22}
\]
For T>=4Y(0)/y_* the right side is at least y_*T/4. Cauchy--Schwarz in
logarithmic time then gives
\[
\int_0^T Z(t)^2\,dt
\ge\frac1T\left(\int_0^T Z(t)\,dt\right)^2
\ge\frac{y_*^2}{16}T.
\tag{CS23}
\]
The exact change of variables is
\[
\int_0^T Z(t)^2\,dt
=\int_{r_*}^{r_*e^T}r^2\gamma(r)^2\,dr.
\tag{CS24}
\]
For k>=1 the integer l1 shell {x:|x|_1=k} has at least ck^2 vertices,
all in Lambda_k. From (CS7),
\[
B_N\ge c\sum_{k=1}^N k^2g(k)^2
\ge c'\int_{r_*}^{N}r^2\gamma(r)^2\,dr
\tag{CS25}
\]
for sufficiently large integer N. The integral comparison follows
interval by interval from gamma(r)=g(k) on [k,k+1) and comparability of
k^2 and (k+1)^2. Equations (CS23)--(CS25) give B_N>=c log N for large N.
Since B_N>=G(0)^2=1, reducing c handles all N>=2. Integer rounding
gives (CS2) for real R>=2.

Alternatively, (CS20) makes the integral in (CS24) at least
delta^2|E_T|, with the same logarithmic conclusion. No continuum
covariance or frozen tangent theorem is used in either proof.

## 6. Consequences at the substantial scales

Let r belong to E_delta and n=floor r, sufficiently large. Then
\[
g(n)\ge c\delta n^{-3/2}.
\tag{CS26}
\]
There are at least cn^3 vertices with n/2<=|x|_1<=n. They lie in
Lambda_n, have |x|_infinity>=n/6, and their correlations are at least
g(n). Hence
\[
\boxed{
\sum_{\substack{x\in\Lambda_n\\|x|_\infty\ge n/6}}G(x)
\ge c\delta n^{3/2}.
}
\tag{CS27}
\]
The mass occupies a macroscopic annulus, rather than only much shorter
separations. For the block sum, positivity also gives
\[
\operatorname{Var}(S_{\Lambda_{2n}})
\ge|\Lambda_n|\chi_n\ge c\delta n^{9/2}.
\tag{CS28}
\]
For each first label x in Lambda_n and each displacement z in Lambda_n,
the second label x+z is in Lambda_(2n), proving the first inequality.

One can pass from the real set E_delta to whole integer intervals:
if E_delta intersects [n,n+1), then
g(n)>=delta(n+1)^(-3/2). Taking the union of these intervals only
enlarges its logarithmic measure. After the fixed change of radius
R=2r, every such interval gives a uniform lower bound for the
a^(9/4)-normalized spin-sum variance at a comparable mesh a=1/R.
Integer rounding changes constants and an asymptotically negligible
amount of logarithmic measure.

There is no uniform upper variance bound at this pure power here.
Consequently this positive-density variance statement alone does not
give tightness or a nonzero pressure-normalized tangent.

## 7. Pressure selection and the remaining mismatch

[magnetic-scale.md](magnetic-scale.md) supplies a positive lower
logarithmic density for record scales of P(h)/h^p, p>4/3. That result
controls generating functions at pressure normalization. The present
set controls spatial covariance mass at a fixed power threshold.
Two sets with positive lower densities need not intersect; no
intersection theorem follows from these two separate estimates.

Even when chi_R>=cR^(3/2), variance at b_a=P^(-1)(a^3), a=1/R,
contains the factor b_a^2R^(9/2). The actual lower pressure bound gives
only b_a<=Ca^(9/4), with no positive lower bound for this factor.

The special upper pressure hypothesis P(h)<=Ah^(4/3) in
boundary-load.md pays both issues at all radii: it gives the matching
susceptibility upper bound and b_a comparable to a^(9/4); the
reflected-current inequality then supplies the matching lower bound.
That hypothesis remains unproved, and no exponent 4/3 is assigned to
the actual model.

Finally, even (CS2) does not prove non-Gaussianity. Connected
four-point functions require the relevant current-intersection
probabilities, which are not bounded below by the bubble calculation.
The full original conformal-limit proposition remains open.

## Provenance

* Duminil-Copin--Panis, arXiv:2404.05700v2, Theorem 1.3 and footnote 1:
  (CS6)--(CS7), for the actual critical free lattice model.
* [boundary-load.md](boundary-load.md): companion all-radius
  susceptibility estimate and special pressure implication.
* (CS8)--(CS28): direct calculations above, with no new model premise.

These are written exploratory derivations, not independent audits,
proof-assistant certification, or claims of literature novelty.

