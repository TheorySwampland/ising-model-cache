# Cubic correlation mass is a logarithmic plane-spectral energy

Date: 2026-10-29, America/Los_Angeles. Fifteenth exploration batch.
Starting main: `6a41cfee1244e2ca767db896370cc0484056e14f`.
The complete unit entry was read. Other units remain read-only.
These are exploratory author derivations from the specified unchanged
inputs, without independent certification or a literature-priority claim.

## 1. A finite-scale bridge for the original model

Keep the prescribed critical free nearest-neighbor Ising state on
\(\mathbb Z^3\). Write
\[
 G(x)=\mu(\sigma_0\sigma_x),\qquad
 \chi(R)=\sum_{|x|_\infty\le R}G(x),\qquad
 B_{p,R}=\sum_{|x|_\infty\le R}G(x)^p.
 \tag{CS1}
\]
The index \(p\) in this note is a power of the original two-point
function, not a magnetic Binder parameter. Session 9's positive
plane-row measure is retained exactly:
\[
 k(n,z)=\frac{G(n-1,z)-G(n+1,z)}2\ge0,\qquad
 S_n=\sum_{z\in\mathbb Z^2}k(n,z)
      =\int_{[0,1]}t^{n-1}\,d\vartheta(t),\quad n\ge1.
 \tag{CS2}
\]
Here \(\vartheta\) is finite and nonnegative, and \(S_n\) decreases.
Put
\[
 m(\epsilon)=\vartheta([1-\epsilon,1]),\qquad
 s_*=\vartheta(\{1\}).
 \tag{CS3}
\]

The new finite-scale comparison is, for each fixed
\(p\in(3/2,3]\),
\[
 \boxed{\qquad
 B_{p,R}\asymp_p
  1+\sum_{0\le j\le\lfloor\log_2R\rfloor}
                2^{(3-p)j}S_{2^j}^{\,p},\qquad R\ge2.
 \qquad}
 \tag{CS4}
\]
Constants are independent of \(R\). In particular, for integers
\(N\ge4\),
\[
 \boxed{\begin{aligned}
 B_{2,N}&\asymp1+\sum_{n=1}^{N}S_n^2
     \asymp1+\int_{1/N}^{1/2}m(\epsilon)^2
                                      \frac{d\epsilon}{\epsilon^2},\\
 B_{3,N}&\asymp1+\sum_{n=1}^{N}\frac{S_n^3}{n}
     \asymp1+\int_{1/N}^{1/2}m(\epsilon)^3
                                      \frac{d\epsilon}{\epsilon}.
 \end{aligned}}
 \tag{CS5}
\]
These concern the actual original correlations and their actual plane
measure. They are not bounds for an assumed continuum covariance.

The exact cubic summability criterion is therefore
\[
 \boxed{\qquad
 b_3:=\sum_xG(x)^3<\infty
 \quad\Longleftrightarrow\quad
 \int_0^{1/2}m(\epsilon)^3\frac{d\epsilon}{\epsilon}<\infty.
 \qquad}
 \tag{CS6}
\]
It is also equivalent to finiteness of a logarithmic triple spectral
energy given in Section 5. The main new step is to absorb a terminal
plane remainder using the original sliding infrared estimate. This
upgrades the qualitative atom test of PS2 to the norm comparison CS4.

The theorem does **not** prove that either side of CS6 is finite.
It does not determine the atom, the magnetic exponent, or the magnetic
amplitude. The finite-scale comparisons are up to constants, so a
spectral energy is not substituted for the exact unit-white normalizer.

## 2. Adopted spatial and plane inputs

Use the original bounds HR6--HR7:
\[
 G(x)\le\frac{C}{1+|x|_\infty},\qquad
 G(x)\le\frac{C\chi(r)}{r^3}
                 \quad(|x|_\infty=r\ge1),
 \tag{CS7}
\]
\[
 \chi(L)\le C(L/r)^2\chi(r),\qquad
 G(x)\le\frac{C\chi(r)}{r^2|x|_\infty}
                 \quad(|x|_\infty\ge r\ge1).
 \tag{CS8}
\]
All constants concern the fixed original critical state. No exponent
existence or radial regular variation is among these inputs.

Besides CS2, session 9 PS12 supplies
\[
                  S_n\le C\frac{\chi(3n)}{n^2}
                         \le C\frac{\chi(n)}{n^2}.
 \tag{CS9}
\]
The last inequality uses CS8. PS12 first proves its Fourier estimate
below criticality, then uses positivity and Fatou at criticality.
We retain that scope; no critical normal-axis Fourier value or
temperature-limit convergence of the entire spectral measure is used.

The elementary positive telescoping identity from PS13 is
\[
 G(0,z)+G(1,z)
 =2\sum_{m=1}^{M}k(m,z)+G(M,z)+G(M+1,z).
 \tag{CS10}
\]
It follows directly from CS2. Positivity also implies
\(G(n,z)\le G(0,z)+G(1,z)\) for all integer \(n\), since
the two parity subsequences decrease and reflection identifies
positive and negative heights.

These are the only plane/spatial inputs to CS4. The known original
bubble lower bound is used later only for the separate consequence
CS22; it is not needed in the norm bridge.

## 3. Absorbing the terminal planes

Sum CS10 over \(|z|_\infty\le R\), then use it for every
\(|n|\le R\). The first term is at most
\(CR\sum_{m\le M}S_m\). For \(M\ge R\), the second bound in
CS8 gives, at both terminal planes,
\[
 G(M,z)+G(M+1,z)
       \le\frac{C\chi(R)}{R^2M},
                          \qquad |z|_\infty\le R.
\]
There are \(O(R^2)\) transverse sites and \(O(R)\) normal
coordinates. Consequently the finite inequality improves to
\[
 \chi(R)\le CR\sum_{m=1}^{M}S_m
                            +C\frac RM\chi(R),\qquad M\ge R.
 \tag{CS11}
\]
This is the point where the original sliding estimate matters.
The cruder \(CR^3/M\) remainder in PS14 sufficed for atomlessness,
but would lose the scale-dependent norm estimate.

Choose once and for all a sufficiently large integer \(K\), larger
than twice the coefficient of the second term, and put
\(M=\lceil KR\rceil\). Absorb that term into the left side. We get
\[
 \boxed{\qquad
 \frac{\chi(R)}{R^2}
        \le\frac C R\sum_{m=1}^{\lceil KR\rceil}S_m.
 \qquad}
 \tag{CS12}
\]
The multiplier \(K\) is fixed, independent of \(R\) and of how
small \(\chi(R)/R^2\) may become. There is no limiting-order
choice of \(K\) after \(R\to\infty\).

## 4. Dyadic norm comparison

Put
\[
 Q_j=2^{-2j}\chi(2^j),\qquad T_j=S_{2^j},\qquad
 \mathcal A_{p,J}=\sum_{j=0}^{J}2^{(3-p)j}Q_j^p.
 \tag{CS13}
\]
We first compare the spatial \(p\)-mass with \(\mathcal A\).
Let \(b_{p,\ell}\) be the sum of \(G^p\) on
\(2^{\ell-1}<|x|_\infty\le2^\ell\), with the bounded inner
cube included at \(\ell=0\). The MMS bound CS7 gives
\(b_{p,\ell}\le C_p2^{(3-p)\ell}Q_\ell^p\).
Conversely, Hölder on that shell gives
\[
 \sum_{\text{shell }\ell}G
       \le C_p2^{(3-3/p)\ell}b_{p,\ell}^{1/p}.
\]
Therefore, with \(a_p=3-3/p>0\),
\[
 2^{(3-p)j/p}Q_j
 \le C_p\sum_{\ell=0}^{j}
                  2^{-a_p(j-\ell)}b_{p,\ell}^{1/p}.
\]
The kernel is summable. Minkowski followed by summation of its
geometric weights, for finite sequences extended by zero, proves
\[
             1+\mathcal A_{p,J}\asymp_p B_{p,2^J}
                                  \qquad(p>1).
 \tag{CS14}
\]
For \(p=3\), one direction is the already paid HR10; the reverse
uses the pointwise MMS bound as above.

Equation CS9 gives \(T_j\le C Q_j\). Since \(S_m\) decreases,
grouping CS12 into dyadic intervals gives a fixed integer \(k\)
such that
\[
 T_j\le CQ_j,
 \qquad
 Q_j\le C\sum_{\ell=0}^{j+k}2^{\ell-j}T_\ell.
 \tag{CS15}
\]
Enlarging \(k\) once covers the integer rounding in CS12 and
the first interval. Multiply the second inequality by
\(2^{(3-p)j/p}\). With
\(Y_\ell=2^{(3-p)\ell/p}T_\ell\), it becomes
\[
 2^{(3-p)j/p}Q_j
       \le C\sum_{\ell=0}^{j+k}
             2^{-(2-3/p)(j-\ell)}Y_\ell.
\]
The kernel on \(j-\ell\ge-k\) is summable exactly when
\(p>3/2\). Its \(\ell^p\) bound and the first inequality in
CS15 imply
\[
 \mathcal A_{p,J}\asymp_p
                 \sum_{j=0}^{J}2^{(3-p)j}T_j^p,
                       \qquad 3/2<p\le3.
 \tag{CS16}
\]
For precision, the upper convolution initially contains terms
through \(J+k\). Since \(T_j\) decreases, those finitely many
extra terms are at most
\(C_{p,k}2^{(3-p)J}T_J^p\), already present at \(j=J\).
No tail beyond a fixed number of scales is dropped.

Equations CS14 and CS16 prove CS4 at dyadic radii. Monotonicity,
and the same bounded effect of one extra dyadic scale, extend it
to every real radius. The endpoint \(p=3/2\) is not included:
the second convolution kernel would cease to be summable.

## 5. Double resolvents and triple logarithms

For a decreasing nonnegative sequence \(S_n\), dyadic grouping
gives, with \(N\) arbitrary,
\[
 \sum_{n=1}^{N}S_n^2\asymp
       \sum_{j\le\lfloor\log_2N\rfloor}2^jS_{2^j}^2,
 \qquad
 \sum_{n=1}^{N}\frac{S_n^3}{n}\asymp
       \sum_{j\le\lfloor\log_2N\rfloor}S_{2^j}^3.
 \tag{CS17}
\]
For example each full block has length comparable to \(2^j\),
and its harmonic weight is bounded above and below by positive
constants. The two endpoint values of \(S\) squeeze its sum;
reindexing changes at most one scale. This proves the first
comparisons in CS5.

There are exact finite spectral identities behind these sums.
Define, for \(x\in[0,1]\),
\[
 K_{2,N}(x)=\sum_{n=1}^{N}x^{n-1},\qquad
 K_{3,N}(x)=\sum_{n=1}^{N}\frac{x^{n-1}}n.
\]
Tonelli, including any atom at one, gives
\[
 \begin{aligned}
 \sum_{n=1}^{N}S_n^2
   &=\int K_{2,N}(t_1t_2)\,d\vartheta(t_1)d\vartheta(t_2),\\
 \sum_{n=1}^{N}\frac{S_n^3}{n}
   &=\int K_{3,N}(t_1t_2t_3)\,
                       d\vartheta(t_1)d\vartheta(t_2)d\vartheta(t_3).
 \end{aligned}
 \tag{CS18}
\]
As \(N\uparrow\infty\), the kernels increase to
\[
 K_{2,\infty}(x)=\frac1{1-x},\qquad
 K_{3,\infty}(x)=\frac{-\log(1-x)}x.
 \tag{CS19}
\]
The second expression is defined to be one at zero; both are
infinite at one. Thus CS6 is equivalently the finiteness of
\[
 \int\frac{-\log(1-t_1t_2t_3)}{t_1t_2t_3}
                  \,d\vartheta(t_1)d\vartheta(t_2)d\vartheta(t_3).
 \tag{CS20}
\]
These are spectral identities for the time sums. Their comparison
with \(B_{p,R}\) is still up to constants, not equality.

Here is the endpoint-tail form, including the truncation. Uniformly
for \(x\in[0,1]\),
\[
 K_{2,N}(x)\asymp\min\{N,(1-x)^{-1}\},
 \qquad
 K_{3,N}(x)\asymp1+
          \log\min\{N,(1-x)^{-1}\}.
 \tag{CS21}
\]
The first estimate is the geometric sum. For the second, sum
\(1/n\) up to the smaller of \(N\) and \((1-x)^{-1}\).
For \(x\ge1/2\), those powers stay bounded below there, and
the remaining weighted tail is bounded by an exponential integral.
For \(x\le1/2\), the whole sum is bounded between one and two.

For \(r=2,3\),
\[
 m(\epsilon/r)^r
 \le\vartheta^{\otimes r}
       \{1-t_1\cdots t_r\le\epsilon\}
 \le m(\epsilon)^r.
\]
Indeed \(1-\prod_i t_i\) lies between
\(\max_i(1-t_i)\) and \(\sum_i(1-t_i)\).
Apply the layer-cake formula to CS21. A change of variable by the
fixed factor \(r\) in \(\epsilon\) affects only constants.
The short interval introduced below \(1/N\) is controlled by
the interval \([1/N,2/N]\), using monotonicity of \(m\);
the upper bounded interval is paid by \(1+\vartheta([0,1])^r\).
This proves both endpoint integrals in CS5, with constants
uniform in \(N\). The bounded total mass is fixed throughout.

## 6. What this already forces, and what remains possible

The paid original lower bound RO13 is \(B_{2,R}\ge c\log R\).
CS5 therefore imposes the actual spectral constraint
\[
 \int_{1/R}^{1/2}m(\epsilon)^2\frac{d\epsilon}{\epsilon^2}
       \ge c\log R-C,
 \qquad
 \int\frac{d\vartheta(t_1)d\vartheta(t_2)}{1-t_1t_2}=\infty.
 \tag{CS22}
\]
This is a consequence of original Ising geometry, stronger than
merely requiring the support of \(\vartheta\) to reach one.
It is compatible with a finite triple logarithmic energy.

The atom test also acquires an exact cubic formulation:
\[
 \boxed{\qquad
 s_*=0\quad\Longleftrightarrow\quad
                   B_{3,R}=o(\log R).
 \qquad}
 \tag{CS23}
\]
If \(s_*=0\), then \(m(\epsilon)\to0\) as
\(\epsilon\downarrow0\). The logarithmic Cesaro average in
CS5 tends to zero after division by \(\log R\).
If \(s_*>0\), the same formula instead gives
\[
                    c s_*^3\log R\le B_{3,R}\le C\log R
                           \qquad(R\text{ large}).
 \tag{CS24}
\]
The lower bound also follows from PS16 and HR8. Neither CS23
nor CS24 asserts a limit for \(B_{3,R}/\log R\).

For a precise borderline example of the unresolved estimate,
suppose the **actual** endpoint tail were to satisfy the additional
two-sided condition
\[
 m(\epsilon)\asymp[\log(e/\epsilon)]^{-\alpha},
                  \qquad \alpha>0,\quad \epsilon\downarrow0.
 \tag{CS25}
\]
Direct integration in CS5 would give
\[
 \begin{array}{c|c}
 \text{range of }\alpha&\text{cubic consequence}\\ \hline
 0<\alpha<1/3&B_{3,R}\asymp(\log R)^{1-3\alpha}\\
 \alpha=1/3&B_{3,R}\asymp\log\log R\\
 \alpha>1/3&b_3<\infty
 \end{array}
 \qquad
 B_{2,R}\asymp\frac R{(\log R)^{2\alpha}}.
 \tag{CS26}
\]
The endpoint premise is not proved for Ising. The conclusions
are comparisons, not exact amplitudes.

There are genuine finite positive measures with each tail in
CS25 and no atom at one. For instance, on
\(0<\epsilon\le1/2\), prescribe the cumulative tail
\(m(\epsilon)=[\log(e/\epsilon)]^{-\alpha}\); its derivative
\(\alpha/\{\epsilon[\log(e/\epsilon)]^{\alpha+1}\}\) is
positive and integrable. Place any remaining mass at \(t=0\).
Their moments are positive, their support reaches one, and their
double spectral energy diverges with the lower growth in CS22.
Yet their triple energies realize both alternatives in CS26.

This is only a **positive-measure nonimplication**. No such measure
is asserted to arise from an Ising state, or even from a specified
spatial covariance satisfying every Ising constraint. Its role is
to show that moment positivity, atomlessness, and the already paid
double-energy divergence alone cannot be substituted for CS6.

## 7. Consequence for normalization and the remaining target

The existing HR theorem identifies \(b_3<\infty\) exactly with
the existence of a nonzero tight cubic field under the fixed
engineering factor \(R^{-3/2}\). The new criterion therefore
identifies its remaining original-model input with one endpoint
spectral energy, rather than a presumed pointwise exponent.
If that energy is finite, QR35--QR44 additionally give almost-sure
quenched all-real-scale field convergence and summable conditional
normalizer drift for every all-cubic finite label array at its
stated reveal scope. Those field conclusions are adopted, not
proved again here.

If the energy is infinite, HR still gives the canonical white
limit with normalizer \((R^3B_{3,R})^{-1/2}\), while the pure
\(R^{-3/2}\) cubic field is not tight on a nonzero nonnegative
probe. CS5 bounds the running cubic factor through the actual
plane measure, but its comparison constants do not determine
the unit-white amplitude or a ratio limit for a spectral proxy.

### 7.1 A necessary spectral power gate for the full proposition

There is a direct necessary condition for the requested magnetic
normalization. Let \(f\ge0\) be a fixed compact smooth bump,
positive on a cube, and suppose that for some \(c>0\) and
\(\Delta\in(1/2,1)\), its target-power second moments are
bounded through all sufficiently large real radii:
\[
 \sup_{R\ge R_0}
 \mu\left[\left(cR^{-(3-\Delta)}
                  \sum_xf(x/R)\sigma_x\right)^2\right]<\infty.
 \tag{CS27}
\]
An inner-cube restriction of the positive double sum gives
\(\mu(\sum_x f(x/R)\sigma_x)^2\ge c_fR^3\chi(c_fR)\).
Thus CS27, followed by CS8 for a fixed change of radius, implies
\[
 \chi(R)\le CR^{3-2\Delta},\qquad
 G(x)\le C(1+|x|_\infty)^{-2\Delta},\qquad b_3<\infty.
 \tag{CS28}
\]
The second conclusion uses CS7; the last is summability of
\(r^{2-6\Delta}\), since \(\Delta>1/2\).
The upper restriction \(\Delta<1\) is not used in this argument,
so its contrapositive below also applies to every \(\Delta>1/2\).
Only one bounded positive-bump second moment is used. The
argument does not extend PI's separately stated unit-covariance
premise beyond its scope, nor does it require that stronger premise.

The actual plane measure has a stronger necessary bound. For
integers \(n\ge2\),
\(S_n\ge(1-1/n)^{n-1}m(1/n)\ge c m(1/n)\).
Together with CS9 and CS28 this yields, at all small \(\epsilon\),
\[
 \boxed{\qquad
       m(\epsilon)\le C\epsilon^{2\Delta-1}.
 \qquad}
 \tag{CS29}
\]
Integer rounding changes only the constant. Thus the full
proposition requires some positive endpoint power decay, beyond
the finite logarithmic energy in CS6. No such power is proved here.

For clarity, the original spatial and plane inequalities give a
converse at the level of an upper covariance bound. For every fixed
\(0<\eta<1\),
\[
 \boxed{\begin{gathered}
 m(\epsilon)=O(\epsilon^\eta)
 \quad\Longleftrightarrow\quad S_n=O(n^{-\eta})\\
 \Longleftrightarrow\quad \chi(R)=O(R^{2-\eta})
 \quad\Longleftrightarrow\quad
 G(x)=O((1+|x|_\infty)^{-1-\eta}).
 \end{gathered}}
 \tag{CS30}
\]
To prove the first implication, integrate the moment in CS2 by
its upper tails: for \(n\ge2\),
\(S_n=(n-1)\int_0^1 t^{n-2}\vartheta([t,1])\,dt\).
The assumed tail bound and an elementary exponential integral
give \(S_n\le Cn^{-\eta}\). Then CS12 and
\(\sum_{m\le KR}m^{-\eta}\le C_\eta R^{1-\eta}\)
give the susceptibility bound. CS7 gives the pointwise bound.
Conversely, sum that pointwise bound and then use CS9 and the
lower moment estimate preceding CS29. The restriction \(\eta<1\)
is kept in the summation step; there is no assertion at its
endpoint. These equivalences concern upper bounds only, not
pointwise asymptotics, amplitudes or field limits.

### 7.2 Infinite cubic energy would refute the requested moment limit

By the contrapositive of CS27--CS28 and the exact equivalence CS6,
\[
 \boxed{\begin{gathered}
 \int_0^{1/2}m(\epsilon)^3\frac{d\epsilon}{\epsilon}=\infty\\
 \Longrightarrow\quad
 \limsup_{R\to\infty}
 \mu\left[\left(cR^{-(3-\Delta)}
              \sum_xf(x/R)\sigma_x\right)^2\right]=\infty
 \quad\text{for every }c>0,\ \Delta>1/2.
 \end{gathered}}
 \tag{CS31}
\]
Here \(f\) is any fixed nonzero nonnegative compact smooth bump
as above. Bounded intervals of \(R\ge1\) have bounded variances,
so failure of an eventual bound gives the stated limsup.
This would rule out the full proposition's finite second-moment
convergence. It is a stronger conditional original-model obstruction
than a positive atom: an atomless but infinite cubic energy would
also suffice. Divergence of the energy is not established here, so
no refutation has been achieved.

Conversely, finite cubic energy alone does not prove the requested
magnetic normalization. At the scalar-measure level, the examples
CS25 with \(\alpha>1/3\) have finite energy and fail every positive
endpoint power bound CS29. They are not original Ising examples.
Even a proved upper power in CS30 would still not supply a matching
lower asymptotic, fixed amplitude, full law, or conformal covariance.

The specific outstanding estimate is now a bound on the actual
\(m(\epsilon)\) selecting the finite or infinite cubic-energy branch,
with the stronger positive-power requirement retained for the
original target. The adopted sliding, reflection, and positivity
bounds do not select that branch. No additional spatial estimate
proving such a selection was obtained in this batch.

## 8. Sources and author scope

- Own [higher-replica-normalization.md](higher-replica-normalization.md),
  starting blob `b91af39fd73204984dcdcc4ced9e1d5789732522`:
  HR6--HR7 give the precise original spatial and sliding bounds;
  HR8--HR10 give the earlier cubic Hardy estimate. HR3--HR5 and
  HR38 supply only the existing field-normalization consequences
  used in Section 7.
- Session 9,
  [plane-spectral-response.md](../../critical-3d-ising-conformal-limit-phase-2-session-9/work/plane-spectral-response.md),
  blob `7e4d0bcbb9e394661fb6d3b39492c29e14dc20d8`:
  PS1, PS12 and PS13 give the finite positive measure, the
  critical plane-mass upper bound and exact telescoping identity.
  Its stated reflection and subcritical Fourier-MMS inputs are
  adopted at that scope. No convergence of critical Fourier
  values or subcritical spectral measures is added.
- Own [replica-overlap-normalization.md](replica-overlap-normalization.md),
  RO13, and its cited MD3 in
  [mass-record-density.md](mass-record-density.md):
  the original logarithmic bubble lower bound, used only in CS22.
- Own [quenched-replica-normalization.md](quenched-replica-normalization.md),
  starting blob `4b3f4c955adb3d043e9e56ba73211062833f71ad`:
  QR35--QR44 are used only for the already established conditional
  consequence after CS6 is satisfied.

The new work is the absorbed terminal-plane estimate CS11--CS12,
the weighted norm bridge CS14--CS16, and its finite and infinite
spectral-energy consequences. These are analytic derivations.
No simulation, exponent fit, new independent audit, or unstated
spectral-tail premise enters the original-model comparisons.

## Sixteenth-batch continuation: an original spatial tail criterion

[Transverse dipole tail](transverse-dipole-tail.md) proves
\(m(u)\le C D(u)/u\), where \(D\) is the transverse Fourier
defect of the actual positive row \([G(0,z)-G(2,z)]/2\).
A finite first weighted transverse moment, or the weaker cubic
sum of weighted annular row masses, pays the cubic-energy branch.
A fractional row moment or transverse tail power pays a positive
endpoint upper power. The original required row estimates remain
unproved; no magnetic amplitude or spectral branch is selected.
