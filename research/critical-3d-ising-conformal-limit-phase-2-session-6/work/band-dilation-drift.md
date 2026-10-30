# A band of Gaussian dilations detects unsmoothed absolute drift

Date: 2026-10-29, America/Los_Angeles. Fourteenth exploration batch.
Starting main: 72fac8dfd3ce22046613bbb7708529c565556f4f.
The complete unit entry was read. Other units remain read-only.
These are exploratory author derivations, without independent review,
formal certification, or a literature-priority claim.

## 1. An exact criterion using a band of actual correlations

Keep the prescribed original critical free nearest-neighbor Ising state.
Use the Gaussian probes and heat mass of GC:
\[
 M_R=\sum_xe^{-|x|^2/(2R^2)}\sigma_x,\qquad
 F(R)=\sum_zG(z)e^{-|z|^2/(4R^2)},\qquad
 g(t)=\log F(e^t).
 \tag{BD1}
\]
The adopted positive spatial/Fourier representations give
\(0\le g'\le3\). All quantities below are formed from this same
fixed state, not from an assumed limiting covariance.

Fix \(0<\beta_0<\beta_1<\infty\) and a nonnegative smooth density
\(\vartheta\in C_c^\infty((\beta_0,\beta_1))\) with integral one.
Write \(d\nu(\beta)=\vartheta(\beta)d\beta\). For a candidate
\(\rho\in[3/2,2]\), define
\[
 \mathcal R_\beta(t)
 =\operatorname{Corr}(M_{e^t},M_{e^{t+\beta}}),\qquad
 e_{\rho,\beta}(t)
 =\log\mathcal R_\beta(t)
                  +\frac{3-\rho}{2}\log\cosh\beta,
 \tag{BD2}
\]
\[
 \mathcal E_\rho(T)
 =\int d\nu(\beta)\int_T^\infty
       \bigl(|e_{\rho,\beta}(t)|
                     +|\partial_t e_{\rho,\beta}(t)|\bigr)\,dt.
 \tag{BD3}
\]
The main conclusion is the equivalence
\[
 \boxed{\quad
 \int_0^\infty|g'(t)-\rho|\,dt<\infty
       \quad\Longleftrightarrow\quad
                  \mathcal E_\rho(0)<\infty .
 \quad}
 \tag{BD4}
\]
In particular the right side pays the actual, unsmoothed absolute
normalization drift. It is stronger than a statement about one
fixed smoothing of that drift.

There are also constants \(C,c>0\), depending only on the fixed
dilation band and density, and an explicitly summable theta-error
tail \(\Theta(T)\), such that, under either finite condition in (BD4),
\[
 \boxed{\quad
 \int_T^\infty|g'(t)-\rho|\,dt
 \le C[\mathcal E_\rho(T/4)+\Theta(T/4)]
       +Ce^{-cT}[1+\mathcal E_\rho(0)],
 \quad T\ge4(\beta_1+1).
 \quad}
 \tag{BD5}
\]
One may take
\(\Theta(T)\le C(1+e^{mT})e^{-c_0e^{2T}}\) for suitable fixed
positive constants. Unlike GD's fixed smoothing followed by
\(\sigma\downarrow0\), (BD5) has no worsening smoothing parameter.
The main new mechanism is an elliptic normal operator obtained
by averaging over the dilation band.

The original-model premise \(\mathcal E_\rho(0)<\infty\) is not
proved here. Section 7 replaces it by an equivalent nonnegative
series of terminating finite positive-probe certificates.
The theorem does not identify \(\rho\), prove pressure-variance
noncollapse, or select the original full field law.

## 2. The exact lattice identity on a compact dilation band

Set
\[
 a(\beta)=\frac12\log\frac{1+e^{2\beta}}2
         =\frac{\beta+\log\cosh\beta}{2},\qquad
 d(\beta)=a(\beta)-\frac\beta2
                         =\frac12\log\cosh\beta>0.
 \tag{BD6}
\]
Completion of the Gaussian square and its Poisson sum are
exactly GC5--GC10 with \(r=e^\beta\). They give
\[
 e_{\rho,\beta}(t)
 =(\mathcal L_\beta u)(t)+\zeta_\beta(t),\qquad
 u(t)=g(t)-\rho t,
 \tag{BD7}
\]
\[
 \mathcal L_\beta f(t)
 =f(t+a(\beta))-\tfrac12f(t)-\tfrac12f(t+\beta),
\]
\[
 \mathcal K_\beta f(t)
 =\int_0^{a(\beta)}f(t+s)\,ds
                          -\tfrac12\int_0^\beta f(t+s)\,ds.
 \tag{BD8}
\]
Thus \(\mathcal L_\beta u=\mathcal K_\beta u'\). The correlation
constant in (BD2) is exact: the Gaussian prefactor is
\((\cosh\beta)^{-3/2}\), while the linear part \(\rho t\)
contributes \(\rho d(\beta)\).

The lattice correction in (BD7) is retained. Uniformly over
\(\beta\in[\beta_0,\beta_1]\), its first several derivatives
obey
\[
 |\partial_t^j\partial_\beta^\ell\zeta_\beta(t)|
       \le C_{j,\ell}(1+e^{m_{j,\ell}t})
                               e^{-c_0e^{2t}},
                 \qquad t\ge0.
 \tag{BD9}
\]
Here only finitely many fixed orders are used. This is the
compact-parameter version of FG's differentiated GC theta estimate:
each theta term has a uniformly positive coefficient multiplying
\(e^{2t}|k|^2\); differentiating its possible fractional center
also inserts fixed powers of \(k\) and of the displacement.
After the outer positive sum, the displacement powers are bounded
by the same heat-posterior moments used in FG9. The band is fixed,
so all radius ratios stay in a compact positive interval.
No derivative of an unknown spatial asymptotic is taken.

The same posterior bounds give uniform boundedness of \(g''\)
and of any other fixed derivative needed below. Consequently
\[
 |e_{\rho,\beta}|+|\partial_t e_{\rho,\beta}|
 +|\partial_t^2 e_{\rho,\beta}|
 +|\partial_\beta e_{\rho,\beta}|
 +|\partial_\beta\partial_t e_{\rho,\beta}|
                         \le C_\nu,\qquad t\ge0.
 \tag{BD10}
\]
The bound is uniform also in the candidate
\(\rho\in[3/2,2]\). The first two terms already follow from
\(0\le g'\le3\); the second and mixed derivatives use the
fixed heat-posterior moment estimates.

## 3. The normal operator removes the small denominators

Use the Fourier convention
\(\widehat f(\xi)=\int e^{-it\xi}f(t)\,dt\).
The convolution kernel of \(\mathcal K_\beta\) is
\[
 k_\beta
 =\mathbf1_{[-a(\beta),0]}
                   -\tfrac12\mathbf1_{[-\beta,0]}.
 \tag{BD11}
\]
It has mass \(d(\beta)\), \(L^1\) norm \(\beta/2\), and support
in \([-\beta,0]\). Its distributional derivative is the
three-atom measure
\[
 \ell_\beta=Dk_\beta
 =\delta_{-a(\beta)}-\tfrac12\delta_0-\tfrac12\delta_{-\beta},
 \qquad \|\ell_\beta\|_{\rm TV}\le2.
 \tag{BD12}
\]
Convolution by \(\ell_\beta\) is \(\mathcal L_\beta\).
For real kernels, a star means reflection, so that
\(k_\beta^*(x)=k_\beta(-x)\) and
\(Dk_\beta^*=-\ell_\beta^*\).

The multipliers are
\[
 \lambda_\beta(\xi)
 =e^{ia(\beta)\xi}-\tfrac12-\tfrac12e^{i\beta\xi},
 \qquad
 m_\beta(\xi)=\frac{\lambda_\beta(\xi)}{i\xi},
 \qquad m_\beta(0)=d(\beta).
 \tag{BD13}
\]
Define the compactly supported integrable kernel and finite measure
\[
 A=\int k_\beta^**k_\beta\,d\nu(\beta),\qquad
 B=\int \ell_\beta^**\ell_\beta\,d\nu(\beta),\qquad
 S=A+B=(I-D^2)A.
 \tag{BD14}
\]
Their real multipliers satisfy
\[
 \widehat A(\xi)=\int|m_\beta(\xi)|^2\,d\nu(\beta),\qquad
 s(\xi):=\widehat S(\xi)
             =(1+\xi^2)\int|m_\beta(\xi)|^2\,d\nu(\beta).
 \tag{BD15}
\]

First, \(s(\xi)>0\) at every real frequency. At zero this follows
from \(d(\beta)>0\). At \(\xi\ne0\), vanishing of the nonnegative
integral would force \(\lambda_\beta(\xi)=0\) on an open interval
where \(\vartheta>0\). Equality in
\[
 |e^{ia(\beta)\xi}|=\tfrac12|1+e^{i\beta\xi}|\le1
\]
then forces \(e^{i\beta\xi}=1\) throughout that interval, which is
impossible for a nonzero frequency. No irrationality property
of any single pair of dilation shifts is used.

Second, expand
\[
 |\lambda_\beta(\xi)|^2
 =\frac32-\cos(a(\beta)\xi)
      -\cos((\beta-a(\beta))\xi)+\frac12\cos(\beta\xi).
 \tag{BD16}
\]
All three phase maps are smooth and strictly increasing on
the fixed band:
\[
 a'(\beta)=\frac{e^{2\beta}}{1+e^{2\beta}}>0,\qquad
 (\beta-a(\beta))'=\frac1{1+e^{2\beta}}>0.
 \tag{BD17}
\]
Their derivatives are bounded away from zero there. The pushforwards
of the smooth compactly supported density by these maps are again
smooth compactly supported densities. Hence
\[
 B=\frac32\delta_0+b(t)\,dt,\qquad b\in C_c^\infty(\mathbb R),
 \qquad
 \widehat B(\xi)=\frac32+O_N((1+|\xi|)^{-N})
 \tag{BD18}
\]
for every fixed \(N\); the same is true after any fixed number
of frequency derivatives. Since
\(\widehat B(\xi)=\xi^2\widehat A(\xi)\), it follows that
\[
 s(\xi)=\frac32+\frac{3}{2\xi^2}
                         +O_N(|\xi|^{-N}),\qquad |\xi|\ge2.
 \tag{BD19}
\]
In particular
\[
 \boxed{\qquad
 0<c_\nu\le s(\xi)\le C_\nu<\infty,\qquad \xi\in\mathbb R.
 \qquad}
 \tag{BD20}
\]
The constants concern explicit one-dimensional band kernels.
For example, integration by parts bounds the high-frequency
remainder in (BD18), and a finite subdivision of the remaining
compact frequency interval bounds its positive minimum.
This requires no unknown critical parameter or arithmetic
small-denominator constant.

## 4. The inverse is a finite measure with exponential tails

We give the inversion directly, without importing a general
Wiener theorem. Since \(A\in L^1\) and all kernels above have
support in \([-\beta_1,\beta_1]\),
\[
 S=\frac32\delta_0+h(t)\,dt,\qquad
 h=A+b\in L^1,\qquad
 \operatorname{supp}h\subset[-\beta_1,\beta_1].
 \tag{BD21}
\]
Its multiplier \(s(z)\) is entire. Put
\[
 H_1=1+\int |t|e^{|t|}|h(t)|\,dt,\qquad
 \eta_0=\min\{1/2,c_\nu/(4H_1)\}>0.
 \tag{BD22}
\]
The derivative of \(s(\xi+i\eta)\) is bounded by \(H_1\)
when \(|\eta|\le1\). Thus (BD20) implies
\[
                   |s(\xi+i\eta)|\ge c_\nu/2,
                \qquad |\eta|\le\eta_0,\quad \xi\in\mathbb R.
 \tag{BD23}
\]
The integration by parts used in (BD18) is uniform in that
strip. The identity
\[
 s(z)=\frac{1+z^2}{z^2}\widehat B(z)
\]
away from zero, with its removable value at zero, therefore
gives
\[
 r^\wedge(z):=\frac1{s(z)}-\frac23
                    =O_\nu((1+|\Re z|)^{-2}),
                   \qquad |\Im z|\le\eta_0.
 \tag{BD24}
\]
The function in (BD24) is analytic on the strip and integrable
on each horizontal line, with a uniform integral bound.
Define
\[
 r(t)=\frac1{2\pi}\int_\mathbb R e^{it\xi}r^\wedge(\xi)\,d\xi.
 \tag{BD25}
\]
For \(t>0\), shift the contour to \(\Im z=\eta_0/2\);
for \(t<0\), shift to \(\Im z=-\eta_0/2\). The vertical
sides vanish by the quadratic decay in (BD24). Hence
\[
 |r(t)|\le C_\nu e^{-\eta_0|t|/2},\qquad
 \mathscr R=\frac23\delta_0+r(t)\,dt,\qquad
                         \mathscr R*S=\delta_0.
 \tag{BD26}
\]
Indeed the Fourier transform of the displayed convolution is
\(s/s=1\); uniqueness follows, for example, by convolving the
finite measure with a Gaussian approximate identity and using
ordinary Fourier inversion. The inverse measure need not be
positive. Its finite total variation and its exponential tail
are what is used.

This is stronger than a fixed-smoothed inverse of the
single-ratio operator. The band normal operator has no nearly
resonant real frequencies and retains a common zero-free strip.

## 5. Reconstruction of the actual unsmoothed drift

Choose a fixed smooth cutoff \(\chi\), zero on
\((-\infty,0]\), one on \([1,\infty)\), and taking values in
\([0,1]\). Set
\[
 w=\chi u',\qquad Q_\beta=\mathcal K_\beta w,\qquad
 Q_\beta'=\mathcal L_\beta w.
 \tag{BD27}
\]
The last equality is exact and does not require an integrability
assumption on \(u''\). The functions vanish on
\((-\infty,-\beta_1]\). For \(t\ge1\),
\[
 Q_\beta(t)=e_{\rho,\beta}(t)-\zeta_\beta(t),\qquad
 Q_\beta'(t)=\partial_t e_{\rho,\beta}(t)-\zeta_\beta'(t).
 \tag{BD28}
\]
On the fixed remaining interval they have uniformly bounded
norms, since \(|u'|\le3\). Thus if \(\mathcal E_\rho(0)<\infty\),
\[
 \int d\nu(\beta)
       \bigl(\|Q_\beta\|_1+\|Q_\beta'\|_1\bigr)
                         \le C_\nu[1+\mathcal E_\rho(0)].
 \tag{BD29}
\]

Define the integrable reconstruction input
\[
 Z=\int\left[k_\beta^**Q_\beta
                         +\ell_\beta^**Q_\beta'\right]d\nu(\beta).
 \tag{BD30}
\]
By (BD11)--(BD12),
\[
 \|Z\|_1
 \le\int\left[\frac\beta2\|Q_\beta\|_1
                                  +2\|Q_\beta'\|_1\right]d\nu(\beta).
 \tag{BD31}
\]
On the other hand, (BD27) shows exactly that \(Z=S*w\).
Convolution with (BD26) gives
\[
 \boxed{\qquad
 w=\mathscr R*Z,\qquad
 \|w\|_1\le\|\mathscr R\|_{\rm TV}\|Z\|_1
                  \le C_\nu[1+\mathcal E_\rho(0)].
 \qquad}
 \tag{BD32}
\]
Associativity is legitimate before knowing \(w\in L^1\):
\(w\) is bounded and both \(\mathscr R,S\) are finite measures,
so the relevant double integrals are absolutely bounded.
This proves sufficiency in (BD4), including the fixed initial
interval where \(w\) differs from \(u'\).

Conversely, if \(u'\in L^1(0,\infty)\), (BD7)--(BD8) and
\(\partial_t(\mathcal K_\beta u')=\mathcal L_\beta u'\)
give immediately
\[
 \mathcal E_\rho(T)
 \le(\beta_1/2+2)\int_T^\infty|u'(t)|\,dt+\Theta(T),
                              \qquad T\ge0.
 \tag{BD33}
\]
All shifts are nonnegative, so no earlier tail is required.
This proves necessity and the exact equivalence.

For the quantitative tail, the kernels \(k_\beta^*\) and
\(\ell_\beta^*\) are supported in \([0,\beta_1]\). Therefore
\[
 \int_{T/2}^\infty|Z(s)|\,ds
          \le C_\nu[\mathcal E_\rho(T/4)+\Theta(T/4)],
                       \qquad T\ge4(\beta_1+1).
 \tag{BD34}
\]
Split \(\mathscr R*Z\) into inputs \(s\ge T/2\) and \(s<T/2\).
The first part uses the total variation of \(\mathscr R\).
For the second, \(t-s\ge T/2\) on \(t\ge T\), so the atom
does not contribute and (BD26) gives an exponentially small
tail. Combining with (BD29)--(BD31) proves (BD5).

## 6. Fixed amplitudes and the inverse Gaussian normalizer

Under (BD4), \(u(t)\) has a finite limit \(u_\infty\).
Writing \(A_F=e^{u_\infty}\), (BD5) yields
\[
 \left|\log\frac{F(e^T)}{A_Fe^{\rho T}}\right|
 \le C[\mathcal E_\rho(T/4)+\Theta(T/4)]
                  +Ce^{-cT}[1+\mathcal E_\rho(0)].
 \tag{BD35}
\]
This is a modulus for the actual unsmoothed amplitude. An
effective bound on the band-error tail produces an effective
modulus without choosing a smoothing width. For example, a
bound \(\mathcal E_\rho(T)\le Ce^{-\gamma T}\) gives a positive
power error in the physical radius \(R=e^T\), with the exponent
loss from \(T/4\) displayed rather than suppressed.

The exact Gaussian completion is
\[
 V_R=\mu M_R^2=\pi^{3/2}R^3F(R)e^{\upsilon(\log R)},\qquad
 b_R=V_R^{-1/2},
 \tag{BD36}
\]
where \(\upsilon,\upsilon'\) have the summable superexponential
theta bounds already used in GD21. Consequently
\[
 b_R R^{(3+\rho)/2}\longrightarrow
                      \pi^{-3/4}A_F^{-1/2},
\]
\[
 \int_T^\infty
  \left|\frac{d}{dt}\log b_{e^t}+\frac{3+\rho}{2}\right|dt
 \le\frac12\int_T^\infty|g'(t)-\rho|dt
                                  +\frac12\int_T^\infty|\upsilon'(t)|dt.
 \tag{BD37}
\]
The logarithmic amplitude error has the same upper bound.
This is the inverse Gaussian variance normalizer. Identifying
it with the pressure normalizer still requires the separate
positive radius-one variance limit from the original task.

The positive-mass Tauberian passage in RM/GC also converts
the fixed heat amplitude to a fixed radial mass amplitude.
No angular covariance or higher-law uniqueness is added.

## 7. An equivalent series of finite positive-probe certificates

The derivative in (BD3) need not be measured by a signed
test function or a differentiated Gibbs expectation. It can
be certified by two nearby positive Gaussian correlations.

Put, for \(k\ge1\),
\[
 t_k=k^{1/3},\quad d_k=t_{k+1}-t_k,\quad
 s_k=(t_k+t_{k+1})/2,\quad h_k=d_k/8,
\]
\[
 n_k=\left\lceil\frac{\beta_1-\beta_0}{d_k}\right\rceil,\quad
 \Delta_k=(\beta_1-\beta_0)/n_k,\quad
 \beta_{k,j}=\beta_0+(j-\tfrac12)\Delta_k,\quad1\le j\le n_k.
 \tag{BD38}
\]
At the three logarithmic radii \(s_k,s_k-h_k,s_k+h_k\)
and each \(\beta_{k,j}\), use FG's finite source truncation
and free/wired variance-gap stopping rule to obtain positive
finite correlations with
\[
 |\log\widehat{\mathcal R}_{k,j}^{\,0}
                  -\log\mathcal R_{\beta_{k,j}}(s_k)|\le\delta_k,
\]
\[
 |\log\widehat{\mathcal R}_{k,j}^{\,\pm}
             -\log\mathcal R_{\beta_{k,j}}(s_k\pm h_k)|\le\delta_k,
 \qquad \delta_k=d_k^2/100.
 \tag{BD39}
\]
Here is why the same construction applies uniformly to this
fixed dilation band. The two positive probes have ratio
\(r=e^\beta\in[e^{\beta_0},e^{\beta_1}]\), and the larger
one dominates the smaller coefficientwise, as in FG27.
The exact variance completion and \(F(rR)/F(R)\le r^3\)
give \(V_{rR}/V_R\le C_\nu r^6\); hence their correlation
is bounded below by \(c_\nu>0\). Gaussian tails therefore
have a uniformly controlled logarithmic cost. A source cutoff
radius \(C_\nu R\sqrt{\log(1/\delta_k)}\) pays half of (BD39).
The same positive-envelope gap test as FG25 pays the other
half and terminates for each finite support by the adopted
critical plus/free equality. Nothing here supplies a common
bound on its ambient box size.

Define the two finite numbers
\[
 A_{k,j}=\log\widehat{\mathcal R}_{k,j}^{\,0}
                  +\frac{3-\rho}{2}\log\cosh\beta_{k,j},\qquad
 B_{k,j}=\frac{\log\widehat{\mathcal R}_{k,j}^{\,+}
                   -\log\widehat{\mathcal R}_{k,j}^{\,-}}{2h_k},
 \tag{BD40}
\]
and the nonnegative summand
\[
 \mathcal S_k=d_k\Delta_k\sum_{j=1}^{n_k}
        \vartheta(\beta_{k,j})(|A_{k,j}|+|B_{k,j}|).
 \tag{BD41}
\]
The constant candidate exponent cancels from the difference
quotient. By (BD10) and the centered-difference estimate,
\[
 |A_{k,j}-e_{\rho,\beta_{k,j}}(s_k)|\le\delta_k,\qquad
 |B_{k,j}-\partial_te_{\rho,\beta_{k,j}}(s_k)|
             \le C_\nu h_k+\delta_k/h_k\le C_\nu d_k.
 \tag{BD42}
\]
The function
\(\vartheta(\beta)(|e_{\rho,\beta}(t)|
                    +|\partial_te_{\rho,\beta}(t)|)\)
is uniformly Lipschitz in both variables, including its
possible corners at zeros. Midpoint quadrature in \(t,\beta\),
followed by (BD42), has total error \(C_\nu d_k^2\) on
the \(k\)-th time interval. Since
\(d_k\asymp k^{-2/3}\), for every \(M\ge K\ge1\),
\[
 \left|
 \int d\nu(\beta)\int_{t_K}^{t_{M+1}}
       (|e_{\rho,\beta}|+|\partial_t e_{\rho,\beta}|)\,dt
                         -\sum_{k=K}^M\mathcal S_k
 \right|\le C_\nu K^{-1/3}.
 \tag{BD43}
\]
It follows that
\[
 \boxed{\quad
 \int_0^\infty|g'(t)-\rho|\,dt<\infty
    \quad\Longleftrightarrow\quad
                  \sum_{k=1}^\infty\mathcal S_k<\infty .
 \quad}
 \tag{BD44}
\]
When finite, the band-error tails and these series tails
differ by at most \(C_\nu K^{-1/3}\). They can therefore be
inserted into (BD5) and (BD35), allowing for the adjacent
grid interval at a cost \(C_\nu d_k\).

Up to physical radius \(R\), the schedule uses
\(O((\log R)^3)\) time levels and
\(n_k=O(k^{2/3})\) dilation points at the \(k\)-th level.
Thus the number of terminating correlation certificates is
\(O((\log R)^5)\), including the two finite-difference endpoints.
This count does not bound partition-sum complexity or the
unknown ambient radii. No such finite computations have been
performed, and no independent numerical enclosure of the
critical coupling or arithmetic errors is supplied.

## 8. Scope and sources

The new step is the band normal operator and its exponentially
decaying inverse, which turn first-derivative correlation data
into an exact criterion for unsmoothed absolute drift.
It is an analytic improvement of the observation criterion;
it does not prove that the original critical Ising observations
satisfy that criterion.

The single-ratio obstruction in GD is unaffected. Its fixed
positive Gaussian covariance has an integrable defect and defect
derivative at the chosen ratio, but infinite absolute drift.
By (BD4), it necessarily fails the integrated criterion on
every nondegenerate smooth dilation band. Thus the added band
information is essential to the present conclusion. It has
not been inferred from one ratio by continuity.

The following unchanged inputs are adopted at the starting
snapshot, without a new independent audit:

* [Gaussian correlation rigidity](gaussian-correlation-rigidity.md),
  GC5--GC14: actual Gaussian convolution, retained theta error,
  and the positive spatial/Fourier heat bounds.
* [Finite Gaussian correlation certificates](finite-gaussian-correlation-certificates.md),
  FG9--FG14 and FG17--FG28: uniform heat-posterior derivatives,
  positive-source truncation, and the terminating free/wired
  variance-gap certificate. Its critical-state continuity
  input is used only at fixed finite source support.
* [Gaussian renewal and drift](gaussian-renewal-drift.md),
  GD1--GD5 and GD21: the single-ratio operator, the exact
  Gaussian-normalizer completion and the distinction between
  signed amplitude convergence and absolute drift.
  GD28--GD53 supplies the previously proved different-model
  obstruction used only for the comparison of scopes above.
* [Radial mass normalization](radial-mass-normalization.md):
  the already adopted positive-mass heat/radial Tauberian passage.

All new operator, inverse-kernel, cutoff, tail and quadrature
arguments are given above. No external Diophantine theorem,
unproved critical differentiability, new Gibbs comparison,
or asserted original-model exponent is used.

## Sixteenth-batch continuation: finite increments without error derivatives

[Band scale reconstruction](band-scale-reconstruction.md) uses this
note's inverse measure to reconstruct \(u(t+s)-u(t)\) directly
from a band of correlation values. It gives linear finite-window
scale-ratio bounds with exponential collar loss, and a fixed-amplitude
tail modulus under absolute band-error integrability alone. No measured
scale derivative or smoothing parameter is needed for those conclusions.
The stronger absolute unsmoothed-drift equivalence here is unchanged.
Both actual correlation premises remain open.
