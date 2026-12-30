# Quantitative localization of homogeneous magnetic response

Date: 2026-10-27. Continuation from main
`9511aeb7d09e57e4bb755330e9caa0b088659833`. The complete root guide
and this unit's ENTRY.md were read. This is forward exploration, with
no independent audit, formal verification, or literature novelty claim.

The main new interface is a two-sided comparison between an actual
finite-source pressure and homogeneous pressure, with a field-dependent
boundary cost. Differentiating the bond interpolation also pays a local
magnetization comparison. With the explicitly adopted signed covariance
input, that first-moment comparison controls the covariance effect of
all remote field coordinates. It gives a quantitative reverse to the
one-sided comparison CR19, at an explicit growing source radius.

The sufficient localization length obtained below remains too large
for a fixed physical source at pressure normalization. No nonzero
pressure tangent, full-mesh covariance limit, or fixed-power conformal
limit is claimed.

## 1. Model, provenance, and separation of inputs

Use exactly the original critical infinite-volume free state mu, with
dimensionless field in the Gibbs exponential. Write

\[
P(h)=p(h)-p(0),\qquad M(h)=P'(h),\qquad
B_L=\{0,\ldots,L-1\}^3,\qquad S_B=\sum_{x\in B}\sigma_x,
\]
\[
F_B(h)=\log E_\mu e^{hS_B}.
\tag{LP1}
\]

Critical uniqueness, M(0+)=0, positive-field uniqueness and finite
susceptibility, and the ordinary GKS/GHS inequalities are the actual-model
inputs already recorded in [source-growth.md](source-growth.md),
[magnetic-scale.md](magnetic-scale.md), and
[collective-response.md](collective-response.md). In particular,

\[
1\le \frac{hM(h)}{P(h)}\le2,\qquad
M'(h)\ge0,\qquad M''(h)\le0.
\tag{LP2}
\]

The actual-state bound F_B(h)<=|B|P(h) is the frozen
[source-audit.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/source-audit.md)
tiling comparison. That note pays a field-independent boundary estimate
when identifying the thermodynamic limit. The field-dependent cost
derived here comes from interpolating the bonds separating tiles.

Sections 2--3 use only the public scalar correlation inequalities.
Section 4 additionally adopts the same Phase 1 signed Loewner comparison
as CR5: increasing a nonnegative field decreases the covariance as a
quadratic form on arbitrary signed spin combinations. This adoption is
not identified with ordinary entrywise GHS. The all-test diagonal
resolvent defect limit used at the end of Section 4 is the separately
paid result MS37, with its named frozen tangent/clustering inputs.

Section 5 uses the exact one-pin identity from CR5. Its algebra and the
scalar regression bounds need only GHS; interpreting each conditional
covariance difference as a positive form retains the signed-comparison
adoption. Session 1's
[magnetic-inverse-02.md](https://github.com/TheorySwampland/ising-model-cache/blob/9511aeb7d09e57e4bb755330e9caa0b088659833/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/magnetic-inverse-02.md)
and
[normalization-04.md](https://github.com/TheorySwampland/ising-model-cache/blob/9511aeb7d09e57e4bb755330e9caa0b088659833/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/normalization-04.md)
were read as explicit, read-only provenance. Their relative-operator
and fractional-response conclusions are not reproved or relabeled here.

## 2. Pressure and magnetization with a magnetic boundary cost

For every integer L>=1 and h>0,

\[
\boxed{
0\le |B_L|P(h)-F_{B_L}(h)
\le 3\beta_c L^2M(h)^2.
}
\tag{LP3}
\]

There is also a first-derivative estimate:

\[
\boxed{
0\le M(h)-\frac{F_{B_L}'(h)}{|B_L|}
\le \frac{6\beta_c M(h)^2}{hL}.
}
\tag{LP4}
\]

These are simultaneous field/volume estimates in the specified infinite
state, not an appeal to a thermodynamic limit without its error.

### Bond interpolation proof

Tile a free box of side NL by N^3 disjoint translates of B_L. Keep every
within-tile coupling at beta_c, and give each bond joining different
tiles coupling s beta_c, 0<=s<=1. There are
3(N-1)N^2 L^2 such bonds. All fields in this finite graph are the same
h>=0. For a cut bond e={x,y}, put

\[
D_e(h,s)=
\langle\sigma_x\sigma_y\rangle_{h,s}
-\langle\sigma_x\sigma_y\rangle_{0,s}.
\]

GKS and GHS give

\[
0\le D_e(h,s)
=C_{h,s}(x,y)-C_{0,s}(x,y)+m_x(h,s)m_y(h,s)
\le m_x(h,s)m_y(h,s)
\le M(h)^2.
\tag{LP5}
\]

Here the zero-field finite graph has zero spin means. The last
inequality follows by adding back the missing ferromagnetic couplings
and then taking a free exhaustion at the same h.

The derivative with respect to s of the field pressure increment is
beta_c times the sum of D_e. Integrating s and dividing by (NL)^3,
then sending N to infinity with h and L fixed, proves

\[
0\le P(h)-\frac{F^{{\rm free}}_{B_L}(h)}{L^3}
\le \frac{3\beta_c M(h)^2}{L}.
\tag{LP6}
\]

Adding the exterior bonds increases a positive-source log partition
ratio by GKS, so F_B(h)>=F_B^free(h). Combining this with the frozen
actual-state upper bound proves (LP3).

For the sharper magnetization statement, differentiate the finite
interpolation with respect to h before taking its thermodynamic limit.
Writing S for the total spin of that finite graph, GHS gives

\[
\begin{aligned}
0\le\partial_h D_e(h,s)
&=\operatorname{Cov}_{h,s}(\sigma_x\sigma_y,S)\\
&=\kappa_{h,s}(\sigma_x,\sigma_y,S)
{}+m_x\,\partial_hm_y+m_y\,\partial_hm_x\\
&\le m_x\,\partial_hm_y+m_y\,\partial_hm_x
\le \frac{2m_xm_y}{h}
\le \frac{2M(h)^2}{h}.
\end{aligned}
\tag{LP7}
\]

The penultimate inequality uses concavity of each m_x(h,s), with
m_x(0,s)=0, hence h partial_h m_x<=m_x. All derivatives in (LP7) are
on a finite ferromagnetic graph. The first sign is ordinary GKS.
Integrating s and taking N to infinity yields

\[
0\le M(h)-\frac{(F_{B_L}^{\rm free})'(h)}{L^3}
\le \frac{6\beta_c M(h)^2}{hL}.
\]

The finite-box free magnetization is at most the magnetization under
the original-state tilt e^(h S_B), which is in turn at most M(h)
sitewise. This proves (LP4). It is stronger than the square-root
relative error obtainable by applying finite differences only to (LP3).

Define two comparable sufficient lengths in lattice units:

\[
\ell_M(h)=\frac{M(h)}h,\qquad
\ell_P(h)=\frac{M(h)^2}{P(h)},\qquad
\ell_M(h)\le\ell_P(h)\le2\ell_M(h).
\tag{LP8}
\]

Thus the relative pressure and mean errors are respectively at most
3 beta_c ell_P/L and 6 beta_c ell_M/L. These are sufficient lengths
proved by this comparison; no assertion is made that they equal the
actual correlation or minimal localization length.

## 3. An exact budget for the influence of the exterior field

For u>=v>=0 let mu_(u,v;B) have field u on B and v on its complement.
For v>0 it is a finite perturbation of the unique homogeneous v state;
at v=0 it is the actual tilt e^(u S_B) of mu. Write C_(u,v;B) for its
connected two-point function. Then

\[
\begin{aligned}
|B|M(u)-F_B'(u)
&=\int_0^u
\sum_{\substack{x\in B\\y\notin B}}
C_{u,v;B}(x,y)\,dv,\\
|B|P(h)-F_B(h)
&=\int_0^hdu\int_0^u dv
\sum_{\substack{x\in B\\y\notin B}}
C_{u,v;B}(x,y).
\end{aligned}
\tag{LP9}
\]

Every summand is nonnegative. Equations (LP3)--(LP4) therefore pay both
the triangular source-strength budget and its fixed-inner-field edge:

\[
\begin{aligned}
\int_0^hdu\int_0^u dv
\sum_{x\in B_L,y\notin B_L}C_{u,v;B_L}(x,y)
&\le 3\beta_c L^2M(h)^2,\\
\int_0^h dv
\sum_{x\in B_L,y\notin B_L}C_{h,v;B_L}(x,y)
&\le \frac{6\beta_c L^2M(h)^2}{h}.
\end{aligned}
\tag{LP10}
\]

To justify the infinite exterior sum, first work with v in
[epsilon,u], epsilon>0. GHS bounds its entries by a homogeneous
positive-field covariance with summable susceptibility, uniformly on
compact subintervals. Finite exterior field changes can then be
differentiated and exhausted, exactly as in CR24. Integrating first
and sending epsilon down to zero is valid by nonnegativity and
critical uniqueness. The endpoint law is the fixed finite tilt of
mu; its local correlations converge by bounded finite-source
reweighting. Finally integrate u and use Tonelli. No susceptibility
bound uniform as v tends to zero is required.

There is a uniform interior version of (LP4). Suppose a finite source set
A contains x+[-L,L]^3. For every y in B_L, the translate B_L-y is
contained in [-L,L]^3. Translation invariance and field monotonicity
therefore imply

\[
m_{h1_A}(x)\ge
\frac1{|B_L|}\sum_{y\in B_L}m_{h1_{B_L}}(y).
\]

Consequently,

\[
\boxed{
0\le M(h)-m_{h1_A}(x)
\le \frac{6\beta_c M(h)^2}{hL}.
}
\tag{LP11}
\]

This bounds the response to switching on every missing exterior
field coordinate, for an individual interior observation point:

\[
\int_0^h\sum_{y\notin A}
C_{h1_A+v1_{A^c}}(x,y)\,dv
=M(h)-m_{h1_A}(x)
\le \frac{6\beta_c M(h)^2}{hL}.
\tag{LP12}
\]

## 4. A reverse covariance comparison and the collective remainder

This section invokes the adopted signed Loewner input. For a
nonnegative field configuration H define

\[
N_i^H=-\partial_{H_i} C_H.
\]

It is a positive semidefinite form on signed spin coefficients, and
its diagonal is the exact identity

\[
N_i^H(x,x)=2m_x(H)C_H(x,i).
\tag{LP13}
\]

Let Z_z=sum_x z_x sigma_x have finite, real signed coefficients.
Following the path H_v=h1_A+v1_(A^c), 0<=v<=h, gives

\[
C_{h1_A}[z,z]-C_h[z,z]
=\int_0^h\sum_{i\notin A}N_i^{H_v}[z,z]\,dv\ge0.
\tag{LP14}
\]

Positive-field summability pays this identity on [epsilon,h];
positivity and critical finite-tilt continuity pay epsilon down to
zero, as for (LP9).

Positive-form Cauchy--Schwarz and m_x(H_v)<=M(h) imply

\[
N_i^{H_v}[z,z]
\le2M(h)\left(\sum_x|z_x|\sqrt{C_{H_v}(x,i)}\right)^2.
\]

Minkowski in L^2 of the variables (v,i), followed by the single-site
identity in (LP12) before estimating its right side, proves

\[
\boxed{
0\le C_{h1_A}[z,z]-C_h[z,z]
\le2M(h)
\left(\sum_x|z_x|
\sqrt{M(h)-m_{h1_A}(x)}\right)^2.
}
\tag{LP15}
\]

This converts the entire remote covariance response into missing
one-point magnetization. If every x in the support of z satisfies
x+[-L,L]^3 subset A, then

\[
\boxed{
0\le C_{h1_A}[z,z]-C_h[z,z]
\le \frac{12\beta_c M(h)^3}{hL}\,\|z\|_1^2.
}
\tag{LP16}
\]

There is no assumed correlation-length exponent or unspecified
positive-field tail in (LP16).

### At pressure normalization

Set b=b(a)=P^(-1)(a^3), and let f be a fixed real smooth compactly
supported test, with support inside [-r_f,r_f]^3. Define

\[
Z_{a,f}=b\sum_x f(ax)\sigma_x,\qquad
A_{a,R}=\{x:|ax|_\infty\le R\},
\]
\[
\lambda_a=a\,\ell_M(b)=\frac{aM(b)}b,\qquad
\frac{a^4}{b^2}\le\lambda_a\le\frac{2a^4}{b^2}.
\tag{LP17}
\]

Taking an integer interior buffer L comparable to (R-r_f)/a in
(LP16), and using b M(b)/a^3 in [1,2], gives, for R-r_f>=2a,

\[
\boxed{
0\le
\operatorname{Var}_{b1_{A_{a,R}}}Z_{a,f}
-\operatorname{Var}_b Z_{a,f}
\le C_f\,\frac{\lambda_a}{R-r_f}.
}
\tag{LP18}
\]

The constant depends on f and beta_c, not on a or R. The same argument
with (LP11) gives an O_f(lambda_a/(R-r_f)) bound for the difference
of the local-source and homogeneous means of Z_(a,f).

Write

\[
\mathcal K_{a,R}(f)=
\operatorname{Var}_0 Z_{a,f}
-\operatorname{Var}_{b1_{A_{a,R}}}Z_{a,f},
\]
\[
\mathcal H_a(f)=
\operatorname{Var}_0 Z_{a,f}-\operatorname{Var}_b Z_{a,f}
=\mathfrak D_a(f)+\mathfrak B_a(f),
\tag{LP19}
\]

where the last two forms are respectively the explicit diagonal
resolvent defect and the positive collective remainder in
magnetic-scale.md. Thus

\[
0\le\mathcal H_a(f)-\mathcal K_{a,R}(f)
\le C_f\frac{\lambda_a}{R-r_f},
\]
\[
-\mathfrak D_a(f)
\le\mathfrak B_a(f)-\mathcal K_{a,R}(f)
\le C_f\frac{\lambda_a}{R-r_f}.
\tag{LP20}
\]

Using the previously paid full-mesh limit mathfrak D_a(f)->0, any
choice R_a/lambda_a->infinity gives

\[
\mathfrak B_a(f)-\mathcal K_{a,R_a}(f)\longrightarrow0.
\tag{LP21}
\]

This identifies the collective remainder with an actual finite-source
total covariance response at an explicit radius. The radius depends
on a and tends to infinity in physical units: from b(a)<=C a^(9/4),
lambda_a>=c a^(-1/2). Thus (LP21) does not identify it with a fixed
continuum compact-source tilt.

The convergence (LP21) also holds for every real Schwartz f, by
cutoff approximation. The positive form mathcal H_a-mathcal K_(a,R)
is dominated by the zero-field covariance, whose pressure-normalized
Schwartz seminorm bounds are uniform. Apply (LP18) to each fixed
compact cutoff, and then send the cutoff radius to infinity.
Positive-form Cauchy--Schwarz gives the corresponding mixed-test
conclusion.

Also, mathcal K is the full response A+Q of CR5. The fixed-source
O(a^(1/2)) regression estimate CR7 is not uniform over these growing
source boxes. No replacement of mathcal K by the local Q budget is
silently made in (LP21).

## 5. Local pin responses that recover homogeneous pressure

There is a complementary scalar consequence at the same paid box
length. Put X=hS_(B_L), f_(L,h)(t)=F_(B_L)(th), and
v_(L,h)=E_mu X^2. For the actual local tilt e^(tX), set

\[
m_i(t)=E_t\sigma_i,\quad
c_i(t)=\operatorname{Cov}_t(X,\sigma_i)=m_i'(t),\quad
\Delta_i(t)=\operatorname{Var}_t(X\mid\sigma_i=-1)
-\operatorname{Var}_t(X\mid\sigma_i=+1).
\]

The inherited one-pin identity is

\[
-f_{L,h}'''(t)=A_{L,h}(t)+Q_{L,h}(t),
\]
\[
A_{L,h}(t)=
\sum_{i\in B_L}h\,\frac{2m_i(t)}{1-m_i(t)^2}c_i(t)^2,
\qquad
Q_{L,h}(t)=
\sum_{i\in B_L}h\,\frac{1-m_i(t)^2}{2}\Delta_i(t).
\tag{LP22}
\]

GHS gives c_i(t)>=0 and c_i(t)<=c_i(0). Hence, for every fixed T,

\[
\begin{aligned}
\int_0^T A_{L,h}(t)\,dt
&\le
\sum_{i\in B_L}h\,c_i(0)
\int_0^T\frac{2m_i(t)m_i'(t)}{1-m_i(t)^2}\,dt\\
&=\sum_{i\in B_L}h\,c_i(0)
\big[-\log(1-m_i(T)^2)\big]\\
&\le \epsilon_h(T)\,v_{L,h},\qquad
\epsilon_h(T)=-\log(1-M(Th)^2)\longrightarrow0.
\end{aligned}
\tag{LP23}
\]

There is no bounded-variance or bound on L in this relative scalar
estimate. More generally it holds for any finite nonnegative source
X=sum w_i sigma_i, with epsilon=-log(1-M(T max_i w_i)^2).
This controls the integrated regression contribution in the source
direction. It is not a relative-operator estimate for arbitrary
test observables, and it does not justify the growing-box substitution
excluded after (LP21).

### A pressure-profile identity away from source strength zero

Define p_h(t)=P(th)/P(h). Equation (LP3) implies

\[
\left|
\frac{f_{L,h}(t)}{L^3P(h)}-p_h(t)
\right|
\le\frac{3\beta_c M(Th)^2}{L P(h)}
\quad(0\le t\le T).
\tag{LP24}
\]

For a smooth real test phi compactly supported in (0,T), three
integrations by parts therefore give

\[
\left|
\frac{\int\phi(t)[A_{L,h}(t)+Q_{L,h}(t)]\,dt}{L^3P(h)}
-\int\phi(t)[-p_h'''(t)]\,dt
\right|
\le
\frac{3\beta_c M(Th)^2}{L P(h)}\,\|\phi'''\|_1.
\tag{LP25}
\]

The regression term separately has a bound which does not involve
v_(L,h). Since t c_i(t)<=m_i(t) by GHS concavity,

\[
A_{L,h}(t)
\le\frac{2M(Th)^2}{t[1-M(Th)^2]}\,f_{L,h}''(t).
\]

It follows that

\[
\frac{\int|\phi(t)|A_{L,h}(t)\,dt}{L^3P(h)}
\le
\frac{2M(Th)^2}{1-M(Th)^2}
\frac{hM(Th)}{P(h)}
\left\|\frac{\phi(t)}t\right\|_\infty.
\tag{LP26}
\]

For fixed T>=1, hM(Th)/P(h)<=2T, so this tends to zero as h tends to
zero, independently of L. Consequently, if

\[
h\downarrow0,\qquad
\frac{L(h)P(h)}{M(h)^2}\longrightarrow\infty,
\tag{LP27}
\]

the normalized actual single-pin response Q_(L,h)(t)dt/(L^3P(h))
and the homogeneous pressure response -p_h'''(t)dt have the same
distributional limits on every compact subset of t>0. Formulae
(LP25)--(LP26) give the error, not just a thermodynamic assertion.
Under the signed comparison these are positive response measures.

No tightness statement at t=0 is included. For example, a limiting
profile p(t)=t has no third derivative on t>0 despite its nonanalytic
even extension at zero. If a pressure-record sequence has p_h(t)<=t^p
for all fixed t>=1 with p<2, and these positive-strength response
measures vanish, then any pressure-profile subsequential limit is
p(t)=t: zero third derivative makes it quadratic plus linear,
and the subquadratic bound excludes the quadratic part. This is a
remaining possible escape to source strength zero, not a claimed
property of the actual pressure.

### A positive integrated budget without a variance premise

One can also retain source strength zero and obtain an actual lower
bound on a sufficiently large box, without asserting tightness of
the response measure there. The exact scalar identity gives

\[
\frac{v_{L,h}T^2}{2}-f_{L,h}(T)
=\frac12\int_0^T(T-t)^2[A_{L,h}(t)+Q_{L,h}(t)]\,dt.
\]

GHS gives v_(L,h)>=2 f_(L,h)(1). Whenever epsilon_h(T)<=1, combining
this fact with (LP3) and (LP23) yields

\[
\boxed{
\begin{aligned}
W_{L,h}(T)
&:=\frac12\int_0^T(T-t)^2Q_{L,h}(t)\,dt\\
&\ge L^3P(h)
\left[
(1-\epsilon_h(T))(1-\delta_{L,h})T^2
-\frac{P(Th)}{P(h)}
\right],\\
\delta_{L,h}&=\frac{3\beta_c M(h)^2}{L P(h)}.
\end{aligned}
}
\tag{LP28}
\]

Choose p in (4/3,2), and take the already constructed pressure-record
fields of magnetic-scale.md, for which P(Th)/P(h)<=T^p whenever
Th<=h_0. If

\[
L\ge12\beta_c\,\ell_P(h),\qquad
\epsilon_h(T)\le\tfrac14,\qquad
T^{p-2}\le\tfrac14,
\]

then (LP28) gives the concrete actual-model lower bound

\[
W_{L,h}(T)\ge\frac14\,L^3P(h)T^2.
\tag{LP29}
\]

The fixed T can be chosen first and h then sent to zero along the
record fields. These record fields already have the positive
logarithmic density established in magnetic-scale.md. The derivation
of (LP28)--(LP29) is scalar GHS and the exact conditional identity;
positivity term by term in Q continues to use the adopted conditional
comparison.

This pays a nonzero finite-source conditional-response budget at the
explicit large box scale, with no assumed lower variance. It does
not pay a pressure-normalized fixed-support variance. At h=b(a),
the physical side of these boxes is of order a ell_P(b), comparable
to lambda_a and therefore diverging. A lower bound for W/(L^3P)
at that scale does not by itself give a lower standardized fourth
cumulant or a nonzero fixed-support continuum field.

## 6. What has and has not been localized

The paid conclusions concern the original Ising state and genuine
finite-source tilts:

* The homogeneous pressure and magnetization are approximated by a
  box source with explicit relative errors O(ell_P/L) and
  O(ell_M/L), using only public GKS/GHS.
* The missing exterior mean response is an exact nonnegative
  integrated covariance budget, with the field-dependent boundary
  costs (LP10)--(LP12).
* With the adopted signed comparison, the entire remote covariance
  response of a signed local observable is bounded by this missing
  mean. Equations (LP18)--(LP21) give an explicit reverse comparison
  to the homogeneous collective remainder.
* On the same sufficiently large spatial scale, actual finite-source
  pin responses recover homogeneous pressure's third response away
  from strength zero, and (LP29) supplies a positive record-scale
  integrated budget without adding a variance lower bound.

To use these results at a fixed pressure-scale physical box, the
current ell_M or ell_P error must be replaced by an estimate paid at
L of order P(h)^(-1/3). Deleting bonds yields no such replacement:
its sufficient length satisfies

\[
\frac{\ell_M(h)}{P(h)^{-1/3}}
=\frac{M(h)P(h)^{1/3}}h,
\qquad
a\ell_M(b(a))\ge c a^{-1/2}.
\tag{LP30}
\]

A sharper spatial comparison would have to retain cancellations or
geometric screening discarded by the bound D_e<=m_xm_y. Alternatively,
an actual smaller missing-magnetization estimate in (LP15) would
directly improve the covariance comparison. Neither estimate is
proved here. The original fixed-power, full-mesh, non-Gaussian
conformal-limit goal remains open.
