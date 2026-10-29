# Original two-point mass, finite heat certificates, and fixed amplitude

Date: 2026-10-28, America/Los_Angeles. Exploration from main
c2dee357a8aec69ab20467a588e44bd14622b964. The complete unit entry
was read. Other units are read-only. These are author derivations,
without independent review or a literature-priority claim.

Seventh-batch continuation:
[gaussian-correlation-rigidity.md](gaussian-correlation-rigidity.md)
shows that one full mixed Gaussian correlation limit is equivalent
to the radial regular variation considered here. A signed integral
of the same correlation is equivalent to a fixed nonzero radial
amplitude. These limits remain unproved; the finite certificates
and positive-measure arguments below are retained.

## 1. Outcome: an intrinsic radial observable with a finite heat certificate

All actual-model quantities below use the prescribed critical
nearest-neighbor Ising free state on the original lattice. Write
\[
 G(z)=\langle\sigma_0\sigma_z\rangle,\qquad
 C(R)=\sum_{|z|_2\le R}G(z),\qquad
 F(R)=\sum_zG(z)e^{-|z|_2^2/(4R^2)}.
 \tag{RM1}
\]
The cumulative mass uses Euclidean balls. It is not a continuum
radial covariance assumption or a pointwise two-point asymptotic.
The heat sum is \(F(R)=H(1/R)\) in
[gaussian-variance-phase.md](gaussian-variance-phase.md), GP3.

There are actual-model constants \(R_0,K<\infty\) such that, for
every real \(R\ge R_0\) and integer \(m\ge1\),
\[
 \boxed{
 \left|\frac{A_m(R)}{C(R)}-1\right|
 \le K(m^{-1/2}+R^{-1}),}
 \tag{RM2}
\]
where the observable on the left has the finite positive formula
\[
 \begin{split}
 A_m(R)
 &=\sum_zG(z)e^{-m|z|^2/R^2}
            \sum_{k=0}^{m-1}\frac{(m|z|^2/R^2)^k}{k!}\\
 &=\left.
 \sum_{k=0}^{m-1}\frac{t^k}{k!}(-1)^k
       \frac{d^k}{dt^k}\mathscr L(t)\right|_{t=m/R^2},
 \qquad
 \mathscr L(t)=\sum_zG(z)e^{-t|z|^2}.
 \end{split}
 \tag{RM3}
\]
Each summand in the second line is nonnegative. This is a
finite-order heat-derivative certificate for the sharp radial
mass, with a uniform relative error and no variance floor or
pressure exponent premise.

The certificate does not turn the infinite critical state into a
finite free-box state: the correlations in (RM1)--(RM3) remain
those of the original infinite state. Its finite aspect is the
number of heat derivatives. The error tends to zero whenever both
\(m\) and \(R\) tend to infinity; it does not prove convergence of
the radial mass itself.

For a candidate \(q>3/2\), put
\[
 \rho=2q-3,\qquad
 K_\rho=2^\rho\Gamma(1+\rho/2),\qquad
 \psi(x)=e^{-|x|^2/2}.
 \tag{RM4}
\]
A second conclusion is the exact amplitude equivalence
\[
 \boxed{
 \operatorname{Var}\!\left(a^q\sum_x\psi(ax)\sigma_x\right)
       \longrightarrow V_*\in(0,\infty)
 \quad\Longleftrightarrow\quad
 \frac{C(R)}{R^\rho}\longrightarrow
 \frac{V_*}{\pi^{3/2}K_\rho}\in(0,\infty).}
 \tag{RM5}
\]
Both limits are along all real scales. A fixed field multiplier
\(c>0\) multiplies the variance limit by \(c^2\).
No pressure normalization, selected field limit, rotation theorem,
or higher-moment uniqueness enters (RM5).

The Laplace-Tauberian mechanism behind (RM5) is classical. The
new interface here is its direct formulation for the original
lattice mass, together with (RM2), its explicit constants, and
the separation from the pressure amplitude and angular covariance.
The proof below gives the required positive-measure argument.

## 2. Euclidean shells are controlled by interior cube mass

The actual MMS and sliding-scale infrared inputs, in the notation
of QG10 of [fk-entropy-quantitative-gaussian.md](fk-entropy-quantitative-gaussian.md),
give
\[
 \chi_L\le K(L/N)^2\chi_N,\qquad
 G(z)\le \frac{K\chi_N}{N^2|z|_\infty}
       \quad(|z|_\infty\ge N\ge1),
 \tag{RM6}
\]
where
\(\chi_N=\sum_{|z|_\infty\le N}G(z)\).
For the second estimate, MMS first compares \(G(z)\) to the
axis correlation at distance \(|z|_\infty\); summing the latter
over a fixed-fraction cube and using the first estimate gives
the displayed bound. The fixed coupling is absorbed in \(K\).

Fix \(R\ge R_0\), with \(R_0\) large enough below, and choose
\[
 N=\lfloor R/(8\sqrt3)\rfloor.
 \tag{RM7}
\]
The cube of radius \(N\) lies in the Euclidean ball of radius
\(R\), so \(\chi_N\le C(R)\). If \(R/2\le|z|_2\le2R\), then
\(|z|_\infty\ge R/(2\sqrt3)\ge N\). Thus
\[
 G(z)\le K\,C(R)/R^3
       \quad(R/2\le|z|_2\le2R).
 \tag{RM8}
\]
This is a comparison to mass in an interior cube; it does not
infer rotational invariance of \(G\).

The number of lattice points between radii \(R\) and \(vR\),
for \(1/2\le v\le2\), is at most
\[
 K\bigl(|v-1|R^3+R^2\bigr).
 \tag{RM9}
\]
To see this, place a unit cube around each lattice point. The
disjoint cubes lie between radii
\(\min(R,vR)-\sqrt3\) and \(\max(R,vR)+\sqrt3\).
Their total volume is bounded by the difference of the two
ball volumes, which gives (RM9) after enlarging \(R_0,K\).
Using (RM8) yields
\[
 \boxed{
 |C(vR)-C(R)|
 \le K(|v-1|+R^{-1})C(R),\qquad 1/2\le v\le2.}
 \tag{RM10}
\]
The \(R^{-1}\) term retains the possible lattice atom at an exact
radius. It must not be silently removed before taking \(R\to\infty\).

There is also the global upper growth bound
\[
 \boxed{C(vR)\le Kv^2 C(R),\qquad v\ge1,\ R\ge R_0.}
 \tag{RM11}
\]
Indeed \(C(vR)\le\chi_{\lceil vR\rceil}\), whereas the cube in
(RM7) is included in \(C(R)\); apply (RM6). For \(v<1\),
monotonicity gives the simpler \(C(vR)\le C(R)\).

These estimates concern scalar spatial sums of the actual
two-point function. They are weaker than pointwise scale
covariance and do not determine an angular profile.

## 3. Gamma smoothing and the finite-order error

Let \(T_m\) have Gamma density
\[
 \frac{t^{m-1}e^{-t}}{\Gamma(m)}\,dt,\qquad t>0.
 \tag{RM12}
\]
For integer \(m\), integration by parts gives its survival function
\[
 \mathbb P(T_m\ge x)=e^{-x}\sum_{k=0}^{m-1}x^k/k!.
 \tag{RM13}
\]
Positivity and Tonelli therefore identify (RM3) exactly as
\[
 A_m(R)=\mathbb E\,C\!\left(R\sqrt{T_m/m}\right).
 \tag{RM14}
\]
No stochastic property of the Ising state is assigned to \(T_m\):
it is an auxiliary integration variable for the kernel.

Put \(V_m=\sqrt{T_m/m}\). On \(1/2\le V_m\le2\), (RM10) gives
\[
 \frac{|C(RV_m)-C(R)|}{C(R)}
 \le K(|V_m-1|+R^{-1}).
 \tag{RM15}
\]
Since \(\mathbb ET_m=m\) and \(\operatorname{Var}T_m=m\),
\[
 \mathbb E|V_m-1|
 \le\mathbb E|T_m/m-1|\le m^{-1/2}.
 \tag{RM16}
\]
On \(V_m<1/2\), monotonicity bounds the relative difference by
one. On \(V_m>2\), (RM11) bounds it by \(1+KV_m^2\).
The elementary exponential moments
\[
 \mathbb Ee^{-T_m}=2^{-m},\qquad
 \mathbb Ee^{T_m/2}=2^m,\qquad
 \mathbb E[(T_m/m)e^{T_m/2}]=2^{m+1}
 \tag{RM17}
\]
give
\[
 \mathbb P(T_m<m/4)
 +\mathbb E[(1+T_m/m)\mathbf1_{\{T_m>4m\}}]
 \le K e^{-c m}
 \tag{RM18}
\]
for absolute \(c>0,K<\infty\). For example the two exponential
rates can be taken from
\(\log2-1/4>0\) and \(2-\log2>0\).
Combining (RM14)--(RM18) proves (RM2).

If \(\varepsilon_{m,R}=K(m^{-1/2}+R^{-1})<1\), the certificate
can be written as an actual two-sided interval:
\[
 \frac{A_m(R)}{1+\varepsilon_{m,R}}\le C(R)
 \le\frac{A_m(R)}{1-\varepsilon_{m,R}}.
 \tag{RM19}
\]
For a prospective mass amplitude \(A>0\),
\[
 \left|\frac{C(R)}{AR^\rho}-1\right|
 \le
 \frac{\left|A_m(R)/(AR^\rho)-1\right|
                    +\varepsilon_{m,R}}
      {1-\varepsilon_{m,R}}.
 \tag{RM20}
\]
Thus a finite-order heat estimate can be converted into a
sharp-ball estimate with all smoothing costs shown.

The derivatives in (RM3) are literal source observables:
\[
 (-1)^k\mathscr L^{(k)}(t)
 =\sum_z|z|^{2k}e^{-t|z|^2}
                  \langle\sigma_0\sigma_z\rangle
 =\operatorname{Cov}\!\left(
 \sigma_0,\sum_z|z|^{2k}e^{-t|z|^2}\sigma_z\right).
 \tag{RM21}
\]
Absolute Gaussian summability justifies every fixed derivative.
The last expression uses the original zero-field state and a
nonnegative radial source. These are derivatives in the Gaussian
width parameter, not derivatives in temperature or the magnetic
field, and no finite-difference error has been paid for them.

## 4. Positive heat posteriors and the Tauberian equivalence

Define a probability measure on lattice displacements by
\[
 \pi_R(z)=\frac{G(z)e^{-|z|^2/(4R^2)}}{F(R)},\qquad
 U_R(z)=|z|^2/(4R^2).
 \tag{RM22}
\]
Spatial positivity and Fourier positivity already gave GP6:
\[
 1\le F(vR)/F(R)\le v^3,\qquad v\ge1.
 \tag{RM23}
\]
Consequently, for \(0<\theta<1\),
\[
 \mathbb E_{\pi_R}e^{\theta U_R}
 =\frac{F(R/\sqrt{1-\theta})}{F(R)}
 \le(1-\theta)^{-3/2}.
 \tag{RM24}
\]
In particular these posterior variables are tight, with all fixed
moments uniformly integrable.

For each \(\rho>0\), the following are equivalent:

1. \(F\) is regularly varying at infinity with index \(\rho\).
2. Under \(\pi_R\), \(U_R\) converges in law to
   \(\operatorname{Gamma}(\rho/2,1)\).
3. \(\eta_R:=\mathbb E_{\pi_R}U_R\to\rho/2\).
4. \(C\) is regularly varying at infinity with index \(\rho\).

Whenever these conditions hold,
\[
 \boxed{\frac{F(R)}{C(R)}\longrightarrow
               K_\rho=2^\rho\Gamma(1+\rho/2).}
 \tag{RM25}
\]
The actual bound (RM11) implies that any such index is at most
two. No existence of the index is asserted.

### 4.1 Heat ratios and posterior shape

For every \(t\ge0\), the exact identity is
\[
 \mathbb E_{\pi_R}e^{-tU_R}
 =\frac{F(R/\sqrt{1+t})}{F(R)}.
 \tag{RM26}
\]
Regular variation makes the right side tend to
\((1+t)^{-\rho/2}\), the Gamma Laplace transform.
Tightness from (RM24), followed by uniqueness of this transform,
gives statement 2. To justify uniqueness directly, set \(y=e^{-u}\)
on \([0,\infty]\). Equality at all integer \(t\ge0\) identifies
integrals of all polynomials on \([0,1]\); polynomial approximation
identifies the finite measures. Tightness excludes mass at infinity.

Conversely statement 2 and the bounded continuous functions
\(e^{-tu}\) give all ratios in (RM26), hence regular variation
first for factors at most one, and then for all positive factors
by inversion. Uniform integrability in (RM24) shows 2 implies 3.
Finally direct differentiation gives
\[
 \frac{d\log F(R)}{d\log R}=2\eta_R.
 \tag{RM27}
\]
If statement 3 holds, integration over each fixed logarithmic
interval proves statement 1. This proves the first three
equivalences without assuming an amplitude.

### 4.2 Recover the cumulative mass from the posterior

There is an exact cutoff identity
\[
 \frac{C(R)}{F(R)}
 =\mathbb E_{\pi_R}
       \left[e^{U_R}\mathbf1_{\{U_R\le1/4\}}\right].
 \tag{RM28}
\]
The integrand is bounded and has only one discontinuity.
The limiting Gamma law has no atom there, so statement 2 gives
\[
 \lim_{R\to\infty}\frac{C(R)}{F(R)}
 =\frac1{\Gamma(\rho/2)}
    \int_0^{1/4}u^{\rho/2-1}\,du
 =\frac1{2^\rho\Gamma(1+\rho/2)}.
 \tag{RM29}
\]
Hence statement 1 implies statement 4 and (RM25).

For the converse, Stieltjes integration by parts yields
\[
 F(R)=\frac12\int_0^\infty
             u e^{-u^2/4}C(Ru)\,du.
 \tag{RM30}
\]
The atom \(G(0)=1\) is retained: the cumulative function has
\(C(0-)=0\), and the formula includes that atom.
If \(C\) is regularly varying of index \(\rho\), divide by
\(C(R)\). For \(u\le1\), use monotonicity; for \(u\ge1\), use
(RM11). These give an integrable domination independent of
\(R\), so
\[
 \frac{F(R)}{C(R)}
 \longrightarrow\frac12\int_0^\infty
                   u^{\rho+1}e^{-u^2/4}\,du
 =2^\rho\Gamma(1+\rho/2).
 \tag{RM31}
\]
Thus \(F\) has the same regular variation and all four statements
are equivalent. This is the needed Laplace-Tauberian argument
for the original two-point mass.

The same proof gives the amplitude version:
\[
 \boxed{
 C(R)\sim A R^\rho \ell(R)
 \quad\Longleftrightarrow\quad
 F(R)\sim A K_\rho R^\rho\ell(R),}
 \tag{RM32}
\]
for a positive slowly varying \(\ell\), \(A>0\), \(\rho>0\).

## 5. Fixed-power and pressure-normalized amplitudes are separate

Let
\[
 V_G(R)=\operatorname{Var}
          \left(\sum_x e^{-|x|^2/(2R^2)}\sigma_x\right).
\]
The exact Gaussian convolution calculation GP9--GP13 gives
\[
 V_G(R)=\pi^{3/2}R^3F(R)[1+\varepsilon_R],\qquad
 |\varepsilon_R|\le7e^{-\pi^2R^2}\quad(R\ge1).
 \tag{RM33}
\]
For \(a=1/R\), multiply (RM33) by \(a^{2q}\), use
\(\rho=2q-3\), and apply (RM32) with \(\ell=1\).
This proves (RM5), including the exact constant.

In particular, the actual Gaussian variance normalizer
\(\mathfrak b_G(a)=V_G(1/a)^{-1/2}\) satisfies
\[
 C(R)\sim AR^\rho\ell(R)
 \quad\Longleftrightarrow\quad
 \mathfrak b_G(a)\sim
 [\pi^{3/2}K_\rho A]^{-1/2}
 a^{(3+\rho)/2}\ell(1/a)^{-1/2}.
 \tag{RM34}
\]
This is a statement about its actual lattice variance, with no
magnetic-pressure normalization premise.

Now separately suppose that the actual pressure normalizer is
regularly varying,
\[
 b(a)=a^qL(a),\qquad q>3/2,
 \tag{RM35}
\]
and that the pressure-normalized Gaussian variance has a positive
limit \(v_a(1)\to v_1\). V3 is one sufficient package for these
two premises, but is not proved here. Equation (RM33) then gives
\[
 \boxed{
 C(R)\sim
 \frac{v_1}{\pi^{3/2}K_\rho}
 R^\rho L(1/R)^{-2},\qquad \rho=2q-3.}
 \tag{RM36}
\]
Therefore, under exactly those premises,
\[
 \boxed{
 b(a)/a^q\to L_*\in(0,\infty)
 \quad\Longleftrightarrow\quad
 C(R)/R^\rho\to A\in(0,\infty),\qquad
 L_*=\sqrt{\frac{v_1}{\pi^{3/2}K_\rho A}}.}
 \tag{RM37}
\]
This relocates the remaining amplitude obligation to a positive
zero-field spatial mass in the same model. It does not establish
that mass asymptotic, V3, or pressure noncollapse.

The radial mass does not determine the angular covariance.
Session 2's pressure-dilation, Section 5, separately adopts a
rotation/covariance bridge before identifying a radial continuum
density. None of those frozen symmetry inputs is used above.
If an independently justified radial covariance
\(A_{\rm cov}|x|^{-2\Delta}\) is available, then
\(\rho=3-2\Delta\) and its mass in the unit ball is
\(4\pi A_{\rm cov}/\rho\). Substitution into (RM5) gives
\[
 V_*=2^{4-2\Delta}\pi^{5/2}
            \Gamma(3/2-\Delta)A_{\rm cov},
 \tag{RM38}
\]
agreeing with the Gaussian integral in PD23. The implication
cannot be reversed to angular isotropy from ball masses alone.

## 6. Posterior shape does not pay the amplitude primitive

For every candidate \(\rho>0\), (RM27) gives the exact identity
\[
 \log\frac{F(R)}{R^\rho}
 =\log\frac{F(R_0)}{R_0^\rho}
   +\int_{R_0}^{R}(2\eta_r-\rho)\,\frac{dr}{r}.
 \tag{RM39}
\]
Consequently (RM5)'s positive fixed amplitude is equivalent to
convergence of this improper signed integral to a finite real
number. Absolute convergence is sufficient, but is not necessary.
The integrand is the original two-point heat-posterior mean,
not a continuum scaling dimension inserted by assumption.

The four regular-variation statements in Section 4 only force
\(2\eta_R-\rho\to0\). They do not make its logarithmic primitive
converge. Likewise the error in (RM2) can be made summable along
a chosen scale schedule, but that only pays the replacement of
\(C(R)\) by its heat certificate. It does not control the
intrinsic signed drift of \(C(R)/R^\rho\).

Here is a scoped covariance example showing the limitation of
the linear spatial inputs. Choose \(1/2<\alpha<3/4\), and define
\[
 \ell(t)=2+\sin(\log\log(e^e+t)),\qquad
 Z=\int_0^1s^{\alpha-1}\ell(1/s)\,ds,
\]
\[
 \widetilde G(z)=Z^{-1}
 \int_0^1s^{\alpha-1}\ell(1/s)e^{-s|z|^2}\,ds.
 \tag{RM40}
\]
This is not asserted to be an Ising covariance. It is a
nonnegative, normalized, positive-definite lattice covariance:
each Gaussian kernel is positive definite, the mixing weight
is positive, and \(\widetilde G(0)=1\). It is decreasing in the
Euclidean radius.

With \(\widetilde\rho=3-2\alpha\in(3/2,2)\), changing variables
\(u=s|z|^2\) and using \(1\le\ell\le3\) gives
\[
 \widetilde G(z)\sim
 \frac{\Gamma(\alpha)}{Z}|z|^{-2\alpha}\ell(|z|^2),
\qquad
 \widetilde C(R)\sim
 \frac{4\pi\Gamma(\alpha)}{Z\widetilde\rho}
          R^{\widetilde\rho}\ell(R^2).
 \tag{RM41}
\]
For the first limit, the ratio
\(\ell(|z|^2/u)/\ell(|z|^2)\) tends to one at every fixed
\(u>0\), and is bounded by three, so Gamma domination applies.
For the second, use lattice Riemann sums on
\(\varepsilon R\le|z|\le R\). The convergence of the slowly
varying ratio there is uniform; the omitted inner ball has
relative mass at most \(K\varepsilon^{\widetilde\rho}\).
Then let \(\varepsilon\downarrow0\).

The two-sided power bounds imply the growth estimate (RM11),
with exponent two still sufficient. The pointwise radial
monotonicity and shell count give (RM10) as well. Thus the
positivity, heat representation, and cumulative/shell estimates
used in this note hold for this example. Its posterior converges
to \(\operatorname{Gamma}(\widetilde\rho/2,1)\), but
\(\widetilde C(R)/R^{\widetilde\rho}\) has no limit because
\(\ell(R^2)\) oscillates between distinct accumulation values.
The choice \(\widetilde\rho>3/2\) also keeps this example outside
the excluded low-index regime in the companion
[susceptibility-history-records.md](susceptibility-history-records.md).

This example only rules out an inference from the stated linear
spatial inputs to amplitude convergence. It is not a counterexample
to the exact model, and it has not been endowed with its spin
moments, random-current identities or source-pressure inequalities.
Those additional Ising structures remain possible ways to control
the actual primitive in (RM39).

## 7. Source and scope ledger

* [gaussian-variance-phase.md](gaussian-variance-phase.md), GP3--GP13:
  the exact spatial/Fourier heat sum, its scale bounds, and the
  Gaussian convolution correction. These unchanged derivations
  are used as inputs, not rechecked independently.
* [fk-entropy-quantitative-gaussian.md](fk-entropy-quantitative-gaussian.md),
  QG10, at the starting snapshot: the original MMS and
  sliding-scale infrared bounds. Its primary source is
  Aizenman--Duminil-Copin, arXiv:1912.07973v4, Proposition 5.1
  and Theorem 5.6. Only the already stated three-dimensional
  two-point inequalities are used here.
* Session 2, [pressure-dilation.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-dilation.md),
  Sections 5 and 8, read at the starting snapshot, blob
  bc76f3acf0a65e1aeb5bafbab5239ff8e503b251: radial covariance
  identification and the separate pressure-amplitude obligation.
  Its radial continuum
  identification has an extra covariance/rotation input;
  (RM5) does not import it.
* P. Kevei, [Regularly log-periodic functions and some applications](https://arxiv.org/pdf/1709.01996),
  arXiv:1709.01996v1, Theorem 1 and Section 2.2, read directly:
  the general Laplace--Stieltjes Tauberian framework, including
  the constant-periodic-factor case used here. Section 4 gives
  the complete positive-posterior proof needed for this note;
  the classical Tauberian principle is not claimed as a new theorem.
* [pressure-amplitude.md](pressure-amplitude.md) and
  [finite-volume-normalization.md](finite-volume-normalization.md):
  the existing distinction between a signed amplitude primitive
  and a paid representation error. The finite free/plus pressure
  certificate is not substituted for the radial mass estimate.

The Euclidean shell comparison, uniform finite Gamma certificate,
exact original-lattice amplitude constants, and scoped covariance
example are derived above. No full-mesh mass limit, pressure
exponent, fixed amplitude, angular identification, or full field
uniqueness has been established.
