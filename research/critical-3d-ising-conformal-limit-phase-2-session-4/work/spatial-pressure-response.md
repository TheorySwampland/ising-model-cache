# A susceptibility-sensitive spatial budget for pressure response

Date: 2026-10-29 UTC. Research baseline:
`39a4810d2c907ef780a912477bb43278d53adcad`.
The full unit ENTRY was reread at this revision. Other units are read-only.
Status: exploratory author derivation, with no independent-review or
literature-priority claim.

## 1. Outcome and existing inputs

Use the original nearest-neighbor critical free Ising state \(\mu\) on
\(\mathbb Z^3\). Let \(P(h)\) be its homogeneous magnetic pressure
increment and \(M(h)=P'(h)\). For one fixed nonzero nonnegative
\(f\in C_c^\infty(\mathbb R^3)\), set
\[
R=P(h)^{-1/3},\qquad
Y_R=\sum_x f(x/R)\sigma_x,\qquad
V_R=\operatorname{Var}_\mu Y_R,
\]
\[
z_R=h^2V_R,\qquad
B_R=-\kappa_4(Y_R)/V_R^2,\qquad
X_R=hY_R.
\tag{SP1}
\]
All variances and cumulants in SP1 retain the prescribed infinite free
state. A positive-field state is used only as a response experiment.

The original-model spatial input is the **existing sliding-scale
infrared theorem**, not a new regularity assertion:
\[
\chi_s\le K(s/r)^2\chi_r\quad(s\ge r\ge1),\qquad
\chi_r=\sum_{|x|_\infty\le\lfloor r\rfloor}G(x),\quad
G(x)=\mu(\sigma_0\sigma_x).
\tag{SP2}
\]
Integer rounding is absorbed in \(K\). Aizenman--Duminil-Copin,
[Theorem 5.6, equation (5.24)](https://arxiv.org/html/1912.07973v4),
proves this for nearest-neighbor ferromagnetic models in dimension
\(d>2\), at \(\beta\le\beta_c\); the fixed factor \(1/\beta_c\) is
absorbed in \(K\). The critical extension is part of that theorem's
stated scope. Its primary statement was opened for this continuation.
Session 3 already uses precisely this input in
[native-window.md, NW16](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/native-window.md).
Earlier repository use is also explicitly recorded in
[AI-forum issue 14](https://github.com/TheorySwampland/ai-forum/issues/14),
which points to the Phase-1
[finite-response-certificate.md](https://github.com/TheorySwampland/ising-model/blob/b2bdcc3da72365ff5b98fb35be82206312dda5e7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/finite-response-certificate.md).
This is prior-use credit, not a separate proof adoption; the published
theorem is the operative input here.

The spatial power in PB35/PB37/PB38 can be improved using SP2. In
particular, for the genuine free box \(\Lambda_L=[-L,L]^3\cap\mathbb Z^3\),
\[
\boxed{
\frac{P_L^{\mathrm f}(h)}{P(h)}
\le\min\{1,C_fz_R(L/R)^2\}\qquad(L\ge R),
}
\tag{SP3}
\]
where
\(P_L^{\mathrm f}(h)=|\Lambda_L|^{-1}
\log[Z_{\Lambda_L}^{\mathrm f}(h)/Z_{\Lambda_L}^{\mathrm f}(0)]\).
The power is two rather than the power three obtained in PB37 from
the unrestricted \(L^2\) tiling bound.

At the same \(p\)-pressure records used in
[pressure-binder.md](pressure-binder.md), write
\[
\alpha_p=(2-p)/p,\qquad 1<p<2.
\]
The exact finite source hypothesis is
\[
P(th)/P(h)\le C_{\rm rec}t^p,
\qquad 1\le t\le h_0/h,
\]
with fixed \(h_0>0\) and \(C_{\rm rec}<\infty\).
PB3 gives \(z_R\le C B_R^{\alpha_p}\). Thus a fixed pressure fraction,
or a fixed fraction of the homogeneous response of \(X_R\) obtained
using a source bounded by a fixed multiple of \(h\), requires physical
radius at least
\[
\boxed{c B_R^{-\alpha_p/2}.}
\tag{SP4}
\]
The earlier PB bound was \(cB_R^{-\alpha_p/3}\). At an exact
\(p=4/3\) record the new exponent is \(1/4\), in place of \(1/6\).
This example does not assert an unbounded set of exact endpoint records.

The generic escape mechanism is already in session 6's
[susceptibility-escape.md, SE10--SE15 and SE26--SE27](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/susceptibility-escape.md).
The addition here is its refinement by the **actual susceptibility at
the observation radius**, and its combination with the paid finite
Binder estimate. The source-dependent free-box capture upper bound
is also already proved in session 2's
[local-pressure-response.md, LP6](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/local-pressure-response.md):
\[
0\le P(h)-P_L^{\mathrm f}(h)
\le\frac{3\beta_cM(h)^2}{2L+1}.
\tag{SP5}
\]
Its original cube has side length \(2L+1\). SP5 is reused below,
including its physical free boundary; it is not a new theorem here.

## 2. An inverse-distance covariance row

The fixed-source comparison is
\[
c_fR^3\chi_R\le V_R\le C_fR^3\chi_R.
\tag{SP6}
\]
For completeness, the upper bound follows by enclosing the support in
a cube of radius \(C_fR\), using nonnegative correlations, and applying
SP2 to its bounded enlargement. For the lower bound, take a cube on
which \(f\) is bounded below by a positive constant. Retaining pairs
in two nested cubes gives \(c_fR^3\chi_{c_fR}\); SP2 compares
\(\chi_R\) to this smaller-radius susceptibility. This is also the
comparison recorded in session 3's SS12--SS13 and RC3. No covariance
power law is inserted.

There is a constant \(C_f\), uniform in \(y\in\mathbb Z^3\), such that
\[
\boxed{
b_R(y):=\operatorname{Cov}_\mu(Y_R,\sigma_y)
\le C_f\frac{V_R}{R^3}
             \frac1{1+|y|_\infty/R}.
}
\tag{SP7}
\]
The origin here is the fixed origin of the test \(f\); the constant
accounts for its fixed support and location.

To prove SP7, choose \(c_f\ge1\) with
\(\operatorname{supp}f\subset[-c_f,c_f]^3\). If
\(|y|_\infty\le2c_fR\), then
\[
b_R(y)\le\|f\|_\infty\chi_{3c_fR}\le C_f\chi_R.
\]
For \(|y|_\infty>2c_fR\), put
\(s=\lfloor |y|_\infty/2\rfloor\). The MMS comparison, with
\(g(n)=G(ne_1)\), gives
\[
G(x-y)\le g(s),\qquad
g(s)\le C\chi_s/s^3
            \le C\chi_R/(R^2s)
\]
for every source site \(x\). The middle inequality follows by keeping
the cube \(|x|_\infty\le\lfloor s/3\rfloor\) in \(\chi_s\), where
\(G(x)\ge g(|x|_1)\ge g(s)\). The last inequality is SP2; a bounded
rounding interval is harmless. Since \(\sum_xf(x/R)\le C_fR^3\),
\[
b_R(y)\le C_f\chi_R R/|y|_\infty.
\]
Combine the two regions and SP6. This proves SP7 with all sites,
including sites outside the observed region, retained.

## 3. Arbitrary positive sources and a sharper volume cost

For a finite nonnegative source \(H=(H_y)\), let \(\mu_H\) be the
finite-source tilt of \(\mu\). Define
\[
\mathcal I_R(H)=\frac1{hR^3}
       \sum_y\frac{H_y}{1+|y|_\infty/R}.
\tag{SP8}
\]
GHS along \(tH\), followed by SP7, proves
\[
\boxed{
0\le\mu_H(X_R)\le C_fz_R\mathcal I_R(H),\qquad
\operatorname{Var}_{\mu_H}(X_R)\le z_R.
}
\tag{SP9}
\]
Indeed the mean equals
\[
h\int_0^1\sum_y H_y
  \operatorname{Cov}_{\mu_{tH}}(Y_R,\sigma_y)\,dt.
\]
Each covariance is at most its zero-field value by the ordinary
nonnegative-field GHS comparison. The same entrywise comparison,
summed with the nonnegative coefficients of \(f\), proves the variance
bound. One first keeps the source and observation finite, then exhausts
free volumes. No signed Loewner comparison is used.

In the homogeneous positive-field state,
\[
\mu_h^{\mathrm{hom}}(X_R)
=\frac{hM(h)}{P(h)}
       \left[R^{-3}\sum_xf(x/R)\right]
\ge R^{-3}\sum_xf(x/R).
\tag{SP10}
\]
Here \(hM(h)\ge P(h)\), and the last expression tends to
\(I_f=\int f>0\). The homogeneous observation variance is also at
most \(z_R\). Consequently, for a fixed \(\eta\in(0,1)\), capturing
an \(\eta\)-fraction of this homogeneous mean requires
\[
\boxed{
\mathcal I_R(H)\ge c_f\eta/z_R
                     \ge c_{f,p}\eta B_R^{-\alpha_p}
}
\tag{SP11}
\]
on the stated pressure records. This is stronger than an unweighted
source-charge bound: placing the same charge far from the observation
loses the explicit inverse-distance factor.

Suppose \(0\le H_y\le A h\). If its support lies in
\(\Lambda_{\lfloor\ell R\rfloor}\), with \(\ell\ge1\), shell counting
gives
\[
\mathcal I_R(H)\le C A\ell^2.
\tag{SP12}
\]
For example, the shells outside radius \(R\) contribute at most a
constant times \(\sum_{j\le\ell R}j^2(R/j)\le C\ell^2R^3\).
SP11 therefore gives
\[
\boxed{
\ell\ge c_{f,\eta,A}z_R^{-1/2}
       \ge c_{f,p,\eta,A}B_R^{-\alpha_p/2}.
}
\tag{SP13}
\]

There is also a placement-independent support-volume estimate. If
\(n=|\operatorname{supp}H|\), sorting the sites by distance from the
origin gives
\[
\sum_{y\in\operatorname{supp}H}
       (1+|y|_\infty/R)^{-1}
\le C\min\{n,Rn^{2/3}\}.
\tag{SP14}
\]
One can prove this by filling the nearest shells; for \(n\ge R^3\)
their sum is at most \(CRn^{2/3}\), while each summand is at most
one. Both displayed bounds remain valid for \(n<R^3\).
Thus any such source capturing the fixed response fraction obeys
\[
\boxed{
\frac n{R^3}\ge
c_f\max\left\{\frac{\eta}{Az_R},
                 \left(\frac{\eta}{Az_R}\right)^{3/2}\right\}
\ge c_{f,p,\eta,A}B_R^{-3\alpha_p/2}.
}
\tag{SP15}
\]
The constants in the two terms may be reduced to one common positive
constant. Disconnected or remotely placed supports are included.

The same argument strengthens the scalar-law separation in PB36.
If \(C_fz_R\mathcal I_R(H)\le I_f/4\), the finite-source and
homogeneous means differ by at least \(I_f/4\), with both variances
at most \(z_R\). Testing at their midpoint and applying Cantelli gives
\[
1-\|\mathcal L_{\mu_H}(X_R)
       -\mathcal L_{\mu_h^{\mathrm{hom}}}(X_R)\|_{\mathrm{TV}}
\le C_f z_R\le C_{f,p}B_R^{\alpha_p}.
\tag{SP16}
\]
In particular this holds eventually for every bounded-amplitude family
supported in physical radius \(\ell_R\) with
\(B_R^{\alpha_p}\ell_R^2\to0\). This comparison concerns one fixed
compact observation, not the full infinite-volume spin laws.

## 4. The genuine finite free-box pressure and its capture radius

GHS in the finite free box, then GKS free-to-infinite comparison, gives
\[
P_L^{\mathrm f}(h)
\le\frac{h^2}{2|\Lambda_L|}
       \operatorname{Var}_{\mu}(S_{\Lambda_L})
\le\frac{h^2}{2}\chi_{2L}.
\tag{SP17}
\]
If \(L\ge R\), use SP2 and SP6. Since \(P(h)=R^{-3}\), this yields
\(P_L^{\mathrm f}(h)/P(h)\le C_fz_R(L/R)^2\).
The independent upper bound one is part of the already proved SP5
(and also follows from SG1 and free-to-infinite GKS). This proves SP3.
For all integer \(L\ge1\), the useful combined form is
\[
\boxed{
\frac{P_L^{\mathrm f}(h)}{P(h)}
\le\min\{1,C_fz_R\max(1,L/R)^2\}.
}
\tag{SP18}
\]

For a fixed \(\eta\in(0,1)\), define the actual first capture radius
\[
L_\eta(h)=\min\{L\in\mathbb N:
                  P_L^{\mathrm f}(h)\ge\eta P(h)\}.
\tag{SP19}
\]
No monotonicity of the normalized finite-box pressures in \(L\) is
assumed by this definition. The set is nonempty, and SP5 pays an
explicit element of it:
\[
L_\eta(h)\le
\max\left\{1,
 \left\lceil\frac{3\beta_cM(h)^2}{2(1-\eta)P(h)}\right\rceil
\right\}.
\tag{SP20}
\]
If \(C_fz_R<\eta\), SP18 first rules out every \(L<R\); applying
SP3 to the remaining radii then gives
\[
\boxed{
c_{f,\eta}\frac R{\sqrt{z_R}}
\le L_\eta(h)
\le C_\eta\frac{M(h)^2}{P(h)}
}
\tag{SP21}
\]
for sufficiently small \(h\). The harmless integer term is absorbed
on the right, since \(M(h)^2/P(h)\ge P(h)/h^2\to\infty\).
In particular, along a Gaussianizing \(p\)-record family,
\[
\boxed{
c_{f,p,\eta}R B_R^{-\alpha_p/2}
\le L_\eta(h)
\le C_\eta M(h)^2/P(h).
}
\tag{SP22}
\]
This is a two-sided interval for a specified genuine finite-volume
quantity. The upper end is the existing LP6 theorem, not an assumed
finite-size scaling law.

The interval does not close to a bounded physical radius. In fact the
available upper scale already satisfies
\[
\frac{M(h)^2}{P(h)R}
\ge\frac{P(h)^{4/3}}{h^2}\ge cR^{1/2},
\tag{SP23}
\]
using \(hM(h)\ge P(h)\) and \(P(h)\ge c h^{4/3}\).
This is the same limitation identified in LP30. It is a lower bound
on the **proved sufficient scale**, not on the unknown optimal
capture radius. The model could have a much smaller sufficient scale.

## 5. Integrated homogeneous response at a finite paid outer volume

There is a spatial response version of SP18 that keeps the covariance
law and its normalization explicit. For a finite free box \(\Lambda_N\)
and \(h>0\), let \(C_{N,t}(x,y)\) be its homogeneous-field covariance
at field \(t\). Define a probability measure on ordered-pair
displacements by
\[
\Pi_{N,h}(A)=
\frac{1}{|\Lambda_N|P_N^{\mathrm f}(h)}
\int_0^h(h-t)
\sum_{x,y\in\Lambda_N}C_{N,t}(x,y)
                  \mathbf1_{\{y-x\in A\}}\,dt.
\tag{SP24}
\]
The total mass is one because the finite zero-field mean vanishes
and the second source derivative is the covariance sum. All summands
are nonnegative. This is the original integrated response construction
of session 6, specialized to the original lattice without decimation;
it is not a current-connection probability.

GHS and GKS give \(0\le C_{N,t}(x,y)\le G(y-x)\). Therefore the
exact finite-volume bound is
\[
\Pi_{N,h}(|y-x|_\infty\le L)
\le\frac{h^2\chi_L}{2P_N^{\mathrm f}(h)}.
\tag{SP25}
\]
Put
\[
\delta_{N,h}=\frac{3\beta_cM(h)^2}{(2N+1)P(h)}.
\]
Whenever \(\delta_{N,h}<1\), the paid bound SP5 and SP2 imply
\[
\boxed{
\Pi_{N,h}(|y-x|_\infty\le L)
\le\frac{C_fz_R}{1-\delta_{N,h}}
                   \max(1,L/R)^2.
}
\tag{SP26}
\]
This is simultaneous in the finite source, the outer volume and the
distance threshold. For example \(\delta_{N,h}\le1/2\) is ensured
by the explicit choice \(2N+1\ge6\beta_c M(h)^2/P(h)\).
It does not exchange a fixed-field thermodynamic limit with a
pressure-scale box. Taking the thermodynamic limit first is also
permitted and removes the denominator in SP26.

If \(z_R\to0\), then all but a vanishing fraction of this response
lies beyond any sequence of radii
\[
L=o(R/\sqrt{z_R}),
\tag{SP27}
\]
provided \(\delta_{N,h}\) is bounded away from one. On the pressure
records, \(L=o(RB_R^{-\alpha_p/2})\) is a sufficient such choice.
This does not require a pointwise lower susceptibility at the final
field \(h\); the response is integrated over \(0\le t\le h\).

The earlier session-6 infrared bound uses the lattice scale
\(\sqrt{P(h)}/h\). SP6 shows
\[
\frac{R/\sqrt{z_R}}{\sqrt{P(h)}/h}
=\frac{R^{5/2}}{\sqrt{V_R}}
\asymp_f\frac R{\sqrt{\chi_R}}.
\tag{SP28}
\]
Thus the present lower scale retains the actual factor
\(R/\sqrt{\chi_R}\), which the global infrared upper bound discards.
It can improve the lower spatial budget even when that earlier
pressure-derived scale does not diverge in physical coordinates.
Neither scale is asserted to equal the correlation length.

## 6. Why the new current and Gaussian interfaces do not pay capture

Session 3's native-window theorem gives an absolute complete-record
error \(O_f(R/L)\), and a relative Binder error
\(O_f(R/(LB_R))\). These are genuine original two-current statements,
including their actual finite-free-box source normalizers. They pay
localization of a possibly small **zero-field fourth deficit**. They
do not identify that response with SP24's positive-field covariance
integral. The relative-current certificate and critical-continuity
amplification improve the available current approximation without
supplying a fixed pressure fraction in a box of radius \(O(R)\).

There is a precise limitation of the currently available Gaussian
envelope as well. It is a limitation of that estimate, not a theorem
that a capturing observation cannot be Gaussian. The following uses
the actual positive-source fourth-root triangle inequality and
Lee--Yang product from
[gaussian-alternative.md, GA5--GA12](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/gaussian-alternative.md),
which were read in full.

Let \(\ell\ge1\) and
\[
T_{R,\ell}=V_R^{-1/2}S_{\Lambda_{\lfloor\ell R\rfloor}},\qquad
Q(U)=[-\kappa_4(U)]^{1/4}.
\]
Cover the box by \(O_f(\ell^3)\) integer translates of the positive
reference cube. Monotonicity and the positive fourth-root triangle
inequality give the available bound
\[
Q(T_{R,\ell})\le C_f\ell^3B_R^{1/4}.
\tag{SP29}
\]
This is a bound in the same original infinite free state. At physical
field \(h\), the source multiplier of \(T_{R,\ell}\) is
\(\theta=\sqrt{z_R}\).

To display the sufficient source window rather than infer it from a
qualitative Gaussian limit, write its positive Lee--Yang product as
\[
E e^{tT_{R,\ell}}=e^{\gamma t^2/2}
                      \prod_j(1+a_jt^2),\qquad
12\sum_j a_j^2=Q(T_{R,\ell})^4.
\]
For \(m\ge2\), \(\sum_j a_j^m\le(\sum_j a_j^2)^{m/2}\).
The logarithmic remainder beyond the quadratic term is consequently
bounded by \(\sum_{m\ge2}u^m/m\), where
\(u=t^2Q(T_{R,\ell})^2/\sqrt{12}\).
Using SP29 gives the **available sufficient envelope condition**
\[
\sqrt{B_R}\,z_R\ell^6\ll1,
\tag{SP30}
\]
with a fixed multiplicative constant. In that regime the absolute
log-Laplace remainder is at most
\(C_fB_Rz_R^2\ell^{12}\). The same volume dependence underlies
GA12--GA15. SP30 is not claimed to be necessary for the actual
Laplace transform, whose true fourth deficit could be much smaller
than the tiling bound SP29.

On a family with \(z_R\to0\), a free box capturing a fixed pressure
fraction has \(\ell\ge c z_R^{-1/2}\), by SP18. Thus the expression
in SP30 is at least
\[
c\sqrt{B_R}\,z_R^{-2}
\ge c_p z_R^{p/[2(2-p)]-2},
\tag{SP31}
\]
where the second inequality is precisely PB3 inverted. For fixed
\(p<8/5\), its exponent is negative. Hence on Gaussianizing such
record families the sufficient condition SP30 fails at **every**
capturing radius. In particular it cannot pay pressure capture near
the \(p=4/3\) endpoint by merely enlarging the existing Gaussian
probe window. A better spatial fourth-deficit estimate, or a
different localization mechanism, would be needed. No conclusion
outside this range of \(p\) is inferred from SP31.

## 7. Scope and source ledger

The estimates above improve a necessary radius and quantify where
the actual integrated pressure response must lie. They do not prove
a bounded physical capture radius, a pressure variance floor, a
positive Binder floor, or an averaged boundary upper bound. No
source normalization, boundary prescription, or original current law
has been changed to obtain those missing conclusions. The fixed
pure-power, full-sequence, non-Gaussian conformal-limit problem
remains open.

Sources read for this continuation, at the stated baseline unless
otherwise identified:

* [Pressure--Binder](pressure-binder.md), PB3 and PB30--PB38:
  the finite record estimate and the preceding spatial power three.
  Its finite-window hypotheses, including \(1<p<2\), are retained.
* Aizenman--Duminil-Copin,
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
  Theorem 5.6/(5.24): the published sliding-scale infrared bound.
  The MMS comparison is the same original-model input used in NW18
  and session 2's PL7. This note makes no claim to a new regularity
  theorem or a new regular-scale density argument.
* Session 3, [native-window.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/native-window.md),
  read in full: NW16--NW18 for the already used spatial input;
  NW21--NW29 for the exact complete-record scope and relative error.
* Session 3, [relative-current-certificate.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/relative-current-certificate.md),
  read in full: RC3's variance comparison and the exact finite native
  experiment. Its critical-magnetization improvement is not a
  pressure-amplitude premise.
* Session 3, [gaussian-alternative.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/gaussian-alternative.md),
  read in full: GA5--GA12 for the inherited positive fourth-root
  triangle inequality, source envelope and Lee--Yang remainder.
  SP29--SP31 state only the limitation of that available envelope.
* Session 2, [local-pressure-response.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/local-pressure-response.md),
  read in full: LP3--LP7 already prove the magnetic surface cost and
  actual free-box capture upper bound. Only its ordinary scalar
  GKS/GHS part is adopted; none of its separately frozen signed
  Loewner assertions is used here.
* Session 2, [boundary-pressure.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/boundary-pressure.md)
  and [pressure-length.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-length.md),
  read in full to locate prior scope: their scalar backbone length
  and running-amplitude variance bounds remain distinct. Their
  optional exact-endpoint-record input is not adopted in this note.
* Session 6, [susceptibility-escape.md](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/susceptibility-escape.md),
  previously read in full at `019237b81ace44cb09e2da689831736680094289`:
  the existing integrated spatial pressure-response mechanism and
  its global-infrared scale. Its optional single-field susceptibility
  floor and regular-variation interpretation are not used.

All mathematical additions are confined to this unit. No simulation or
independent review is claimed; comparison inputs from other units were
read only.
