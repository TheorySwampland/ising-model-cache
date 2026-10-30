# A fixed-height dipole row controls the critical endpoint spectrum

Date: 2026-10-29, America/Los_Angeles. Sixteenth exploration batch.
Starting main: be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1.
The complete unit entry was read. Other units remain read-only.
These are author-level exploratory derivations, without independent
review, formal verification, or a literature-priority claim.

## 1. An original spatial observable bounds the missing spectral tail

Work in the prescribed critical free nearest-neighbor Ising state on
\(\mathbb Z^3\). Retain the actual positive dipole rows and transverse
spectral family constructed in session 9 [TS]:
\[
 G(x)=\mu(\sigma_0\sigma_x),\qquad
 k(n,z)=\frac{G(n-1,z)-G(n+1,z)}2\ge0,
 \quad z\in\mathbb Z^2,
\]
\[
 \mathsf S_n(p)=\sum_z e^{ip\cdot z}k(n,z)
       =\int_{[0,1]}t^{n-1}\,d\vartheta_p(t),
 \qquad
 m(\epsilon)=\vartheta_0([1-\epsilon,1]).
 \tag{TD1}
\]
The measures are positive, have uniformly bounded total masses, and
depend weakly continuously on \(p\in\mathbb T^2\). Each physical row
is in \(\ell^1\). No limiting covariance replaces \(G\).

Use just the row at normal height one. For \(0\le u\le\pi\), set
\[
 D(u)=\mathsf S_1(0)-\mathsf S_1((u,0))
     =\sum_{z\in\mathbb Z^2}(1-\cos(uz_1))k(1,z)\ge0.
 \tag{TD2}
\]
This is an actual difference of two finite plane responses. The new
unconditional inequality is
\[
 \boxed{\qquad
       m(u)\le C\frac{D(u)}u,
                  \qquad 0<u\le\tfrac12.
 \qquad}
 \tag{TD3}
\]
Its proof uses the positive normal resolvent, cubic symmetry and a
positive first-row sum rule. In particular it does not assume a
rate of continuity of \(p\mapsto\vartheta_p\) at its endpoint.

Combining TD3 with the original spatial/spectral bridge CS5 gives
the finite-scale consequence
\[
 \boxed{\quad
 B_{3,R}:=\sum_{|x|_\infty\le R}G(x)^3
 \le C\left[1+\int_{1/R}^{1/2}
                  \left(\frac{D(u)}u\right)^3\frac{du}u\right],
                      \qquad R\ge4.
 \quad}
 \tag{TD4}
\]
Thus suitable transverse tail control on this single fixed-height
row would pay the finite cubic-mass branch. A positive power of its
weighted tail would pay the stronger endpoint power and a matching
upper spatial decay exponent. These new sufficient spatial
conditions are not proved for the actual row here.

## 2. Positive resolvents patch across the coordinate axes

Write \(\omega(v)=2(1-\cos v)\). For \(q\ne0\) modulo \(2\pi\),
define
\[
 F(q,p)=2\int_{[0,1]}
        \frac{d\vartheta_p(t)}{(1-t)^2+t\omega(q)}.
 \tag{TD5}
\]
The integrand is bounded and continuous in \((q,t)\) on every
compact set avoiding \(q=0\). Weak continuity and bounded masses
therefore make \(F\) jointly continuous on that chart.

Here is the identification with the actual Fourier density, keeping
the critical passage explicit. For every finite transverse packet
\(w\), TS6 and Hausdorff moment uniqueness give the measure identity
\[
 d\vartheta_w(t)=\int_{\mathbb T^2}
        |\widehat w(p)|^2\,d\vartheta_p(t)\,\frac{dp}{(2\pi)^2}.
\]
Consequently TS8 identifies its normal density with the packet
integral of TD5. The same density is the packet integral of the
actual almost-everywhere critical density in TS7. Polarization for
finite packets, followed by uniqueness of their transverse Fourier
coefficients, identifies the two densities almost everywhere in
\((q,p)\). This uses the finite-packet construction, not a pointwise
subcritical Fourier limit.

Cubic symmetry identifies the almost-everywhere density under
coordinate permutations. On the overlap \(q\ne0\), \(p_1\ne0\),
both chart functions are continuous, so
\(F(q,(p_1,p_2))=F(p_1,(q,p_2))\) everywhere on that overlap.
The three coordinate charts therefore define a single continuous
version \(\mathcal G\) on \(\mathbb T^3\setminus\{0\}\), satisfying
\[
 \mathcal G(q,p)=F(q,p)\quad(q\ne0),\qquad
 0\le\mathcal G(k)\le
                  \frac{C}{\omega(k_1)+\omega(k_2)+\omega(k_3)}.
 \tag{TD6}
\]
The pointwise bound follows from TS7 on each continuous chart. No
finite value is assigned at the three-dimensional origin.

For a fixed \(p\ne0\), let \(q\downarrow0\). Continuity in a
different nonzero-coordinate chart and monotone convergence in
TD5 give the exact finite identity
\[
 \boxed{\begin{split}
 \mathcal G(0,p)
       &=2\int\frac{d\vartheta_p(t)}{(1-t)^2}<\infty,\\
 2\int\frac{d\vartheta_{(u,0)}(t)}{(1-t)^2}
       &=\mathcal G(0,u,0)=\mathcal G(u,0,0)\\
       &=2\int\frac{d\vartheta_0(t)}{(1-t)^2+t\omega(u)},
                         \qquad 0<u\le\pi.
 \end{split}}
 \tag{TD7}
\]
This is a crossing relation for the actual transverse family. The
inverse-square endpoint moment of every nonzero slice is finite;
its restriction to a coordinate axis is an exact resolvent of the
zero slice. It does not give a finite inverse-square moment at
\(p=0\).

The positive representation also makes \(\mathcal G\) nonincreasing
in the absolute value of each coordinate on \([0,\pi]\), keeping
the other two fixed. At a zero coordinate with another nonzero
coordinate, use the limit in TD7. Write
\(h(q)=\mathcal G(q,0,0)\). It follows that
\[
 0\le\mathcal G(q,u,0)\le\min\{h(q),h(u)\},
                         \qquad q,u>0.
 \tag{TD8}
\]

Finally, for every \(p\), Tonelli applied to TD5 gives
\[
 \boxed{\qquad
 \mathsf S_1(p)
   =\int_{-\pi}^{\pi}\sin^2q\,F(q,p)\,\frac{dq}{2\pi}.
 \qquad}
 \tag{TD9}
\]
Indeed
\(\int\sin^2q\,2[(1-t)^2+t\omega(q)]^{-1}dq/(2\pi)=1\)
for every \(t\in[0,1]\). For \(t<1\), this follows from the
Poisson-kernel Fourier coefficients; at \(t=1\), the integrand
reduces to \(1+\cos q\). Thus even a possible endpoint atom on
the zero slice is retained in the sum rule. The infrared majorant
also makes the integral finite uniformly in \(p\).

## 3. A transverse defect must see the low normal energies

Subtract TD9 at \(p=(u,0)\) from its value at zero. The integrand
is nonnegative by coordinate monotonicity. For \(0<q\le u\),
TD8 permits the sharper bound
\[
 D(u)\ge\frac1\pi\int_{u/4}^{u/2}
                \sin^2q\,[h(q)-h(u)]\,dq.
 \tag{TD10}
\]
Using TD5 on the zero transverse slice, the bracket is
\[
 h(q)-h(u)
 =2\int
   \frac{t[\omega(u)-\omega(q)]}
   {[(1-t)^2+t\omega(q)][(1-t)^2+t\omega(u)]}
                      \,d\vartheta_0(t).
 \tag{TD11}
\]
For \(0<u\le1/2\), \(q\in[u/4,u/2]\), and
\(t\in[1-u,1]\), one has
\[
 t\ge\tfrac12,\qquad (1-t)^2\le u^2,\qquad
 \omega(u)-\omega(q)\ge c u^2,\qquad
 \sin^2q\ge c u^2.
\]
Each denominator in TD11 is at most \(2u^2\). The product of
the bracket's restricted integrand with \(\sin^2q\) is therefore
bounded below by a positive absolute constant. The integration
interval has length \(u/4\). Restriction to that positive spectral
tail proves
\[
                    D(u)\ge c u\,\vartheta_0([1-u,1]),
 \tag{TD12}
\]
which is TD3. Only inequalities with nonnegative integrands have
been used. There is no cancellation estimate or differentiability
assumption for the transverse family.

## 4. Finite-scale tail estimates and sufficient spatial moments

Collapse the unused transverse coordinate, putting
\[
 q_r=\sum_{z_2\in\mathbb Z}
           [k(1,(r,z_2))+k(1,(-r,z_2))],\quad r\ge1,
 \qquad M_\alpha=\sum_{r\ge1}r^\alpha q_r.
 \tag{TD13}
\]
All \(q_r\) are nonnegative and their sum is finite. Moments may
be infinite. The row with \(z_1=0\) does not enter \(D\), and
\(D(u)=\sum_{r\ge1}q_r(1-\cos(ur))\).

For every integer \(L\ge1\), splitting this positive sum and
using \(1-\cos v\le\min(v^2/2,2)\) gives the explicit estimate
\[
 \boxed{\qquad
 m(u)\le C\left[
       u\sum_{r\le L}r^2q_r
          +u^{-1}\sum_{r>L}q_r\right],
                  \qquad 0<u\le\tfrac12.
 \qquad}
 \tag{TD14}
\]
In particular one may choose \(L=\lfloor1/u\rfloor\). This is
a finite-scale inequality with its exterior row tail displayed;
it is not a finite computational certificate without control of
that tail and of the remaining transverse sum in TD13.

The direct sufficient cubic condition is
\[
 \boxed{\quad
 \int_0^{1/2}\left(\frac{D(u)}u\right)^3\frac{du}u<\infty
             \quad\Longrightarrow\quad
 b_3:=\sum_xG(x)^3<\infty.
 \quad}
 \tag{TD15}
\]
This is one-way. Neither CS's converse nor an equivalence between
the physical defect and the endpoint mass has been asserted.

### A fractional moment pays a positive endpoint power

If \(0<\eta\le1\), the elementary bound
\(1-\cos v\le C_\eta|v|^{1+\eta}\) yields
\[
 M_{1+\eta}<\infty
 \quad\Longrightarrow\quad
 D(u)\le C_\eta M_{1+\eta}u^{1+\eta},\qquad
 m(u)\le C_\eta M_{1+\eta}u^\eta.
 \tag{TD16}
\]
For \(0<\eta<1\), the already proved original-kernel implication
CS30 then gives
\[
 \boxed{\quad
 \chi(R)\le C_\eta(1+M_{1+\eta})R^{2-\eta},\qquad
 G(x)\le C_\eta(1+M_{1+\eta})
                            (1+|x|_\infty)^{-1-\eta}.
 \quad}
 \tag{TD17}
\]
In particular the cubic mass is finite. These are upper bounds;
they give no nonzero limiting amplitude, exact exponent or
normalized full-law convergence. The endpoint \(\eta=1\) in
TD16 is not passed through CS30.

There is an unconditional restriction on how strong such a row
moment can be. The inherited original bound
\(\chi(R)\ge cR^{4/3}\), recorded in [MD] and used in TS,
contradicts TD17 for \(2/3<\eta<1\). If a still higher moment
were finite, one of these lower moments would also be finite.
Consequently
\[
 \boxed{\qquad M_\alpha=\infty
                          \quad\text{for every }\alpha>5/3.
 \qquad}
 \tag{TD18}
\]
This selects divergence only for these high weighted moments.
It does not decide the first moment or the small positive powers
that would suffice for the desired spectral improvement.

### The first moment already pays cubic summability

The exact lattice identity
\(\int_{-\pi}^{\pi}(1-\cos(ru))/(1-\cos u)\,du/(2\pi)=r\)
and Tonelli give, including infinite values,
\[
 \boxed{\qquad
 M_1=\int_{-\pi}^{\pi}
                \frac{D(|u|)}{1-\cos u}\,\frac{du}{2\pi}.
 \qquad}
 \tag{TD19}
\]
It follows from TD3, \(1-\cos u\asymp u^2\) near zero, and
\(m(u)\le\vartheta_0([0,1])\le C\), that
\[
 \boxed{\begin{gathered}
 M_1<\infty\quad\Longrightarrow\quad
 \int_0^{1/2}m(u)\frac{du}u\le C M_1<\infty,\\
 \vartheta_0(\{1\})=0,\qquad
              b_3\le C(1+M_1)<\infty.
 \end{gathered}}
 \tag{TD20}
\]
The first integral is a single-measure logarithmic endpoint
moment, stronger than the triple logarithmic energy required by
CS6. Thus the first-moment criterion gives more than atomlessness.
Alternatively, \(D(u)/u\to0\) under \(M_1<\infty\) follows
directly from dominated convergence using
\((1-\cos(ur))/u\le C r\).

The implication is not reversed. In particular an infinite first
row moment is not by itself an obstruction to the requested Ising
normalization. A positive endpoint atom does imply its divergence:
TD12 gives \(D(u)\ge c\vartheta_0(\{1\})u\), and TD19 then
diverges logarithmically.

## 5. A weaker annular condition and its finite-radius remainder

The whole first moment need not be finite for the argument to
pay cubic summability. Define the actual annular row fluxes
\[
 a_j=\sum_{2^j\le r<2^{j+1}}r q_r,
                          \qquad j=0,1,\ldots.
 \tag{TD21}
\]
For \(u\in[2^{-i-1},2^{-i}]\), \(i\ge1\), the same elementary
cosine bound gives
\[
 \frac{D(u)}u
 \le C\sum_{j\ge0}2^{-|i-j|}a_j.
 \tag{TD22}
\]
Indeed a term is \(r q_r\,(1-\cos(ur))/(ur)\), whose factor
after \(r q_r\) is bounded by
\(C\min(ur,(ur)^{-1})\). The series in TD22 is finite at each
fixed \(i\), even when the \(a_j\) are not summable, since its
large-\(j\) part is bounded by \(C2^i\sum_rq_r\).

Let \(J\ge2\) and
\(\tau_J=\sum_{j>J}2^{J-j}a_j\). Split TD22 at \(J\).
The inner part uses the \(\ell^1\) convolution kernel
\(2^{-|i-j|}\); the outer part equals \(2^{i-J}\tau_J\).
Young's inequality on the finite inner range and summation of
the geometric outer term prove
\[
 \boxed{\quad
 B_{3,2^J}\le C\left[1+\sum_{j=0}^J a_j^3+\tau_J^3\right],
 \qquad
 \tau_J\asymp2^J\sum_{r\ge2^{J+1}}q_r.
 \quad}
 \tag{TD23}
\]
The displayed tail cannot simply be dropped from this finite
radius estimate. Distant points of the fixed-height plane still
contribute to the small transverse momentum defect.

On the full half-line, Young's inequality gives the useful weaker
sufficient condition
\[
 \boxed{\qquad
 \sum_{j\ge0}a_j^3<\infty
       \quad\Longrightarrow\quad
                  b_3\le C\left(1+\sum_{j\ge0}a_j^3\right)<\infty.
 \qquad}
 \tag{TD24}
\]
For example, an actual bound \(a_j\le C(1+j)^{-\alpha}\) with
\(\alpha>1/3\) would suffice, even when \(\sum_ja_j\) diverges.
More generally TD23 gives the following upper bounds under that
same actual annular hypothesis:
\[
 \begin{array}{c|c}
 \text{range}&\text{consequence for }B_{3,R}\\ \hline
 0<\alpha<1/3&C[1+(\log R)^{1-3\alpha}]\\
 \alpha=1/3&C[1+\log\log R]\quad(R\ge e^2)\\
 \alpha>1/3&C\text{ uniformly in }R.
 \end{array}
 \tag{TD25}
\]
Only upper bounds are claimed; no divergent branch follows from
an upper annular estimate. The hypothesis has not been established
for the prescribed Ising row.

There is also a useful rate formulation that is weaker than a
finite fractional moment at the same exponent. If
\[
 \sum_{r\ge L}q_r\le C L^{-1-\eta},\qquad L\ge1,
                              \quad 0<\eta<1,
 \tag{TD26}
\]
then \(a_j\le C2^{-\eta j}\). Convolution in TD22 gives
\(D(u)/u\le C_\eta u^\eta\), hence TD16--TD17's endpoint
and spatial power bounds. Thus the missing positive power can
be sought as a tail estimate on one fixed-height original dipole
row. No uniform transverse spectral modulus is inserted.

## 6. A strict off-zero consequence and the unresolved zero slice

TD7 also sharpens TS10 at each fixed nonzero momentum. Its finite
inverse-square integral gives
\[
 \vartheta_p([1-\epsilon,1])=o(\epsilon^2),\qquad
 \mathsf S_n(p)=o(n^{-2}),\qquad p\ne0,
 \tag{TD27}
\]
as \(\epsilon\downarrow0\) and \(n\to\infty\), respectively.
For the first, divide by \(\epsilon^2\) and dominate by the
inverse-square integral restricted to that shrinking tail. For
the second, write the moment against
\((1-t)^{-2}d\vartheta_p\); the factor
\(n^2t^{n-1}(1-t)^2\) is uniformly bounded and converges to
zero for every \(t<1\). Dominated convergence applies. These
statements are not uniform as \(p\to0\).

What is proved without new hypotheses is the critical chart
construction, the crossing and first-row sum rules, TD3 and its
finite-scale spatial consequences, and the high-moment divergence
TD18. None selects finiteness of \(M_1\), the annular series TD24,
the endpoint cubic energy or a positive endpoint power for the
actual model. TS's continuity of the row transform only gives
\(D(u)\to0\); the new inequalities need control relative to \(u\).

If TD15, TD20 or TD24 is eventually paid for the actual row, the
finite-cubic-mass normalization results of HR/QR apply at their
recorded scope, including their fixed cubic replica amplitudes.
If TD26 is paid, it additionally gives a positive upper magnetic
decay exponent. Neither conclusion supplies an exact magnetic
amplitude, the all-scale unit covariance, pressure-normalizer
identification or uniqueness of the full field law. Those parts
of the original proposition remain open.

The new geometric bottleneck is therefore explicit: control the
transverse tail of the positive difference
\([G(0,z)-G(2,z)]/2\) with its cancellation intact. Bounding its
two positive spin terms separately does not pay these weighted
tails. The inspected full-source rooted energy in session 9 RSE
concerns a different tilted graph law; it is not a bound on these
zero-source weighted dipole moments.

## Inputs and provenance

- [TS](../../critical-3d-ising-conformal-limit-phase-2-session-9/work/transverse-spectral-transport.md),
  blob `68841107591e71f97d8f270d5f36066bf07cfb50` at the starting
  snapshot: TS1--TS9, actual positive transverse measures, their
  weak continuity, finite-packet identities and the almost-everywhere
  critical infrared density. Their finite-cylinder/packet limit
  order is retained. No descendant-ratio hypothesis is used.
- [CS](cubic-spectral-mass.md), CS5--CS6 and CS30: the original
  finite/infinite cubic energy bridge and the implication from an
  endpoint upper power to susceptibility and pointwise upper powers.
  Its absorbed terminal-plane constants and fixed-dilation scopes
  are unchanged.
- [MD](mass-record-density.md): the already adopted original
  all-radius bound \(\chi(R)\ge cR^{4/3}\), used only in TD18.
- [HR](higher-replica-normalization.md) and
  [QR](quenched-replica-normalization.md): used only to state the
  previously paid normalization consequence if finite cubic mass
  is obtained. Their conditional hypotheses are not removed here.
- [RSE](../../critical-3d-ising-conformal-limit-phase-2-session-9/work/root-conditioned-source-energy.md),
  blob `86281499d1d92f9927a17ec831df677f547c72c8`, was inspected for
  scope. No estimate for its source-weighted law is adopted as an
  estimate for the spectral family above.

All new chart, crossing, sum-rule, tail and annular-convolution
arguments are supplied here. No new external critical exponent,
unproved Fourier continuity or assumed asymptotic differentiability
is used.
