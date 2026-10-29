# Finite-volume certificates for the intrinsic pressure normalization

Date: 2026-10-28, America/Los_Angeles. Continuation from main
15b515e7baef229dc48c925aa722bb5cb84227ca. The complete unit entry,
root guide, and direction document were read. Other units are read-only.
These are author derivations, without independent review or a
literature-priority claim.

Attribution refresh: Session 2's local-pressure-response.md was read
at main 97a289a29b8558ba4271c1944680026f6a962950. Its LP6 and LP7
already prove both surface estimates used below. The additions here
are the finite free/plus inverse-normalizer and slope certificates,
and their summable changing-volume implementation.

## 1. Result: finite certificates from the magnetic surface cost

Use the exact nearest-neighbor Ising coupling \(\beta=\beta_I>0\)
and its homogeneous infinite-volume magnetic pressure \(P\), with
\(M(h)=P'(h)\), \(h>0\). For the free cube
\(\Lambda_N=\{0,\ldots,N-1\}^3\), define the **magnetic pressure increment**

\[
 F_N(h)=\frac1{N^3}\log\left\langle e^{hS_{\Lambda_N}}
                                      \right\rangle_{\Lambda_N,0}^{\rm f},
 \qquad m_N(h)=F_N'(h).
 \tag{FV1}
\]

Thus \(m_N\) is the average magnetization of this finite free cube,
not its center magnetization and not a derivative of an infinite
zero-field pressure with respect to temperature.

The input inequalities, already established in Session 2's
[local-pressure-response.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/local-pressure-response.md),
LP6 and LP7 with its following displayed formula, are

\[
 \boxed{
 0\le P(h)-F_N(h)\le\frac{3\beta}{N}M(h)^2,
 \qquad
 0\le M(h)-m_N(h)\le\frac{6\beta}{Nh}M(h)^2.}
 \tag{FV2}
\]

Both compare the actual model to finite boxes at its original
coupling. Session 2's proof obtains the factor \(M(h)^2\) by
cancellation between the field and zero-field surface terms,
and differentiates the bond interpolation directly to retain the
same small parameter for magnetization. Section 2 recalls these
arguments on a tiled torus to fix the normalization and boundary
conventions used in the certificates; neither half of (FV2) is a
new estimate of this note.

These estimates give a finite-model certificate for the actual
running normalizer \(b(a)=P^{-1}(a^3)\). Let

\[
 \widehat b_N(a)=F_N^{-1}(a^3).
 \tag{FV3}
\]

For any finite plus cube \(B_L=[-L,L]^3\), write
\(m_L^+(h)=\langle\sigma_0\rangle_{B_L,h}^+\), and form the entirely
finite quantity

\[
 \zeta_{N,L}(a)
 =\frac{3\beta}{Na^3}
       \left[m_L^+(\widehat b_N(a))\right]^2.
 \tag{FV4}
\]

Then, without a smallness assumption,

\[
 \boxed{
 \frac{\widehat b_N(a)}{1+\zeta_{N,L}(a)}
 \le b(a)\le\widehat b_N(a).}
 \tag{FV5}
\]

There is also a first-derivative certificate. Put

\[
 q(a)=\frac{d\log b(a)}{d\log a}
       =\frac{3P(b(a))}{b(a)M(b(a))},\qquad
 \widehat q_N(a)=
 \frac{3a^3}{\widehat b_N(a)m_N(\widehat b_N(a))}.
 \tag{FV6}
\]

The latter is a derivative at **fixed \(N\)**. The bound is

\[
 \boxed{|q(a)-\widehat q_N(a)|\le18\zeta_{N,L}(a).}
 \tag{FV7}
\]

The normalizer value and its frozen logarithmic slope are therefore
certified using a finite free-cube partition function and one finite
plus-cube magnetization. The number \(\beta_I\) is still the prescribed
critical parameter; this statement does not compute that parameter
or claim an efficient numerical algorithm for these finite models.

Since \(m_L^+\le1\), the explicit schedule
\(N(a)\ge a^{-3-\gamma}\), \(\gamma>0\), makes the errors in
(FV5)--(FV7) \(O(a^\gamma)\). Section 5 constructs a nested integer
schedule whose changes of volume also have a summable cost. This
reduces the intrinsic fixed-amplitude question to a concrete family
of finite critical pressures with an absolutely paid thermodynamic
correction. It does not prove convergence of the remaining finite
pressure drift.

## 2. Recalling the surface estimates on a periodic tiled volume

This section is a rederivation of Session 2's LP5--LP7, with periodic
tiles in place of its free exhaustion. No stronger surface bound is
claimed.

First fix \(N\), and take a torus of side \(KN\), with \(K\ge3\).
Tile it by \(K^3\) translates of \(\Lambda_N\). All internal edges
have coupling \(\beta\). Give the edges between distinct tiles
coupling \(t\beta\), \(0\le t\le1\). There are exactly
\(3K^3N^2\) such edges, counted without orientation, and
\(K^3N^3\) vertices.

Let \(F_{K,N,t}(h)\) be the magnetic pressure per site for this
finite graph. At \(t=0\), the cubes are independent, so
\(F_{K,N,0}(h)=F_N(h)\). At \(t=1\), the model is the ordinary
homogeneous torus. Differentiating the finite partition functions
gives

\[
 \partial_tF_{K,N,t}(h)
 =\frac{\beta}{K^3N^3}\sum_{uv\ {\rm interface}}
   \left[\langle\sigma_u\sigma_v\rangle_{t,h}
                    -\langle\sigma_u\sigma_v\rangle_{t,0}\right].
 \tag{FV8}
\]

GKS gives nonnegativity of every bracket. At the same finite
inhomogeneous ferromagnetic coupling, GHS gives

\[
 0\le
 \langle\sigma_u\sigma_v\rangle_{t,h}
       -\langle\sigma_u\sigma_v\rangle_{t,0}
 \le m_{t,u}(h)m_{t,v}(h).
 \tag{FV9}
\]

For completeness, differentiate the bracket in the homogeneous
field. Its derivative is the sum of the third cumulant and the
derivative of \(m_{t,u}m_{t,v}\); the former is nonpositive.
Integrate from zero, where the two finite-volume means vanish.
This proves (FV9), including vertices near the cut interfaces.

By ferromagnetic coupling monotonicity,
\(m_{t,x}(h)\le M_{KN}^{\rm per}(h)\), the homogeneous torus
magnetization. Integrating (FV8) in \(t\) gives

\[
 0\le F_{KN}^{\rm per}(h)-F_N(h)
 \le\frac{3\beta}{N}\left[M_{KN}^{\rm per}(h)\right]^2.
 \tag{FV10}
\]

At every fixed \(h>0\), the periodic pressure and magnetization
converge to \(P(h)\) and \(M(h)\). The magnetization identification
uses the positive-field state; no thermodynamic derivative at
zero field is taken. Let \(K\to\infty\) to obtain the first part
of (FV2).

### 2.1 The first derivative retains the full small factor

Differentiate the finite-volume magnetization with respect to \(t\).
For \(S=\sum_x\sigma_x\),

\[
 \partial_t m_{K,N,t}(h)
 =\frac{\beta}{K^3N^3}
       \sum_{uv\ {\rm interface}}\operatorname{Cov}_{t,h}
                                            (S,\sigma_u\sigma_v).
 \tag{FV11}
\]

The covariance is nonnegative by GKS. Put
\(\chi_{t,u}(h)=\sum_x\operatorname{Cov}_{t,h}(\sigma_x,\sigma_u)\).
The third-cumulant inequality gives

\[
 \operatorname{Cov}_{t,h}(S,\sigma_u\sigma_v)
 \le m_{t,u}\chi_{t,v}+m_{t,v}\chi_{t,u}.
 \tag{FV12}
\]

The function \(m_{t,u}(h)\) is concave for \(h\ge0\), and
\(m_{t,u}(0)=0\) on this finite graph. Hence
\(\chi_{t,u}=m_{t,u}'(h)\le m_{t,u}(h)/h\). Consequently

\[
 0\le \operatorname{Cov}_{t,h}(S,\sigma_u\sigma_v)
 \le\frac2h m_{t,u}(h)m_{t,v}(h)
 \le\frac2h\left[M_{KN}^{\rm per}(h)\right]^2.
 \tag{FV13}
\]

Integrate (FV11) and then let \(K\to\infty\). This proves the
second part of (FV2). In particular, no differentiation of the
already established real-pressure error was used.

The same proof on one larger free cube tiled by \(k^3\) cubes
shows

\[
 F_{kN}(h)\ge F_N(h),\qquad m_{kN}(h)\ge m_N(h)
 \quad(k\in\mathbb N).
 \tag{FV14}
\]

Here one adds only internal tile interfaces; GKS gives both
monotonicities. Arbitrary unrelated integer side lengths are not
needed in this statement.

## 3. Relative pressure and the inherited capture scale

The finite and infinite magnetic pressures satisfy

\[
 1\le\frac{hP'(h)}{P(h)}\le2,\qquad
 1\le\frac{hF_N'(h)}{F_N(h)}\le2,\qquad 0<M(h)\le1.
 \tag{FV15}
\]

The lower elasticity bound is convexity; the upper is concavity of
the magnetization. In particular \(M(h)\le2P(h)/h\). Dividing (FV2)
by the corresponding infinite quantity gives

\[
 0\le1-\frac{F_N(h)}{P(h)}
 \le\frac{12\beta}{N}\frac{P(h)}{h^2},
 \qquad
 0\le1-\frac{m_N(h)}{M(h)}
 \le\frac{12\beta}{N}\frac{P(h)}{h^2}.
 \tag{FV16}
\]

Thus the sufficient side length is \(N\gg\ell_P(h)^2\), where
\(\ell_P(h)^2=P(h)/h^2\), before any exact pressure exponent is
assumed. Here \(\ell_P\) follows the unit-6 pressure/variance notation;
Session 2's LP8 instead denotes \(M(h)^2/P(h)\) by \(\ell_P(h)\).
Since \(1\le hM/P\le2\), its sufficient length lies between the
present \(\ell_P(h)^2\) and \(4\ell_P(h)^2\). Thus (FV16) retains
the inherited localization scale. One also has the explicit
coarser bound

\[
 \boxed{
 0\le1-\frac{F_N(h)}{P(h)},\
       1-\frac{m_N(h)}{M(h)}
 \le\frac{6\beta}{Nh}.}
 \tag{FV17}
\]

For the pressure bound, use
\(M^2/P\le2M/h\le2/h\); for magnetization use \(M\le1\).
This is better than estimating the magnetic increment by a
field-independent surface free energy and then dividing by a
vanishing \(P(h)\).

At the actual pressure mesh \(P(h)=a^3\), the observation scale
in the field problem is \(a^{-1}\), whereas the sufficient size
in (FV16) is \(a^3/b(a)^2\). The theorem does not assert these
scales are comparable. It therefore does not localize the
thermodynamic pressure into a bounded physical observation box
or prove pressure-family noncollapse.

## 4. A certificate using only finite free and plus observables

For every \(L\ge1\), finite plus-boundary monotonicity gives

\[
 M(h)\le m_L^+(h).
 \tag{FV18}
\]

Indeed, condition the homogeneous infinite positive-field state on
the exterior of \(B_L\); the induced boundary spins are bounded
above by the all-plus boundary. Average the pointwise comparison.
This only uses the actual positive-field Gibbs state and nearest-
neighbor Markov specification.

Take \(h=\widehat b_N(a)\), so \(F_N(h)=a^3\). Equations (FV2)
and (FV18) give

\[
 a^3\le P(h)\le a^3(1+\zeta_{N,L}(a)).
 \tag{FV19}
\]

Convexity and \(P(0)=0\) imply
\(P(h/(1+\zeta))\le P(h)/(1+\zeta)\le a^3\).
Inverting proves (FV5). Equivalently,

\[
 0\le\log\frac{\widehat b_N(a)}{b(a)}
 \le\log(1+\zeta_{N,L}(a))\le\zeta_{N,L}(a).
 \tag{FV20}
\]

The magnetization part of (FV2) gives at the same field

\[
 0\le M(h)-m_N(h)\le2\zeta_{N,L}(a)\frac{a^3}{h}
                              \le2\zeta_{N,L}(a)m_N(h).
 \tag{FV21}
\]

Set \(E(h)=hM(h)/P(h)\), \(E_N(h)=hm_N(h)/F_N(h)\). Combining
(FV19)--(FV21) yields

\[
 \frac{E_N(h)}{1+\zeta}\le E(h)
                              \le(1+2\zeta)E_N(h),
 \qquad |E(h)-E_N(h)|\le4\zeta,
 \tag{FV22}
\]

because \(1\le E_N\le2\). The actual elasticity satisfies
\(\left|dE/d\log h\right|\le2\), as proved in
[pressure-phase-control.md](pressure-phase-control.md), PC4--PC6.
Therefore (FV20) gives

\[
 |E(b(a))-E(h)|\le2\log(1+\zeta)\le2\zeta.
 \tag{FV23}
\]

The map \(E\mapsto3/E\) is 3-Lipschitz on \([1,2]\).
Combining (FV22)--(FV23) proves (FV7).

Every quantity in (FV4), \(h\), and \(E_N(h)\) is a finite-model
observable. The plus cube can be enlarged until its bound improves;
at a fixed \(h>0\), \(m_L^+(h)\to M(h)\). An effectiveness claim
uniform as \(h\to0\) would require an additional bound. Even without
it, \(m_L^+\le1\) supplies the explicit sufficient schedule below.

## 5. One nested finite family with absolutely summable correction

Take \(a_j=2^{-j}\), an integer \(k>3\), and
\(N_j=2^{kj}\). On
\[
 I_j=(a_{j+1},a_j]
\]
use the same free cube \(N_j\), and define
\[
 \widetilde b(a)=\widehat b_{N_j}(a),\qquad
 \widetilde q(a)=\widehat q_{N_j}(a),\qquad a\in I_j.
 \tag{FV24}
\]

Use any finite plus cube in (FV4). Since \(a^3>2^{-3(j+1)}\),

\[
 \sup_{a\in I_j}\zeta_{N_j,L}(a)
 \le24\beta\,2^{-(k-3)j}=:\varepsilon_j,
 \qquad \sum_j\varepsilon_j<\infty.
 \tag{FV25}
\]

It follows that

\[
 \sup_{a\in I_j}\left|\log\frac{\widetilde b(a)}{b(a)}\right|
 \le\varepsilon_j,\qquad
 \int_{I_j}|\widetilde q(a)-q(a)|\,\frac{da}{a}
 \le18(\log2)\varepsilon_j.
 \tag{FV26}
\]

As \(a\) decreases across \(a_j\), the cube is replaced by
\(N_j=2^kN_{j-1}\). Equation (FV14) implies
\(\widehat b_{N_j}(a_j)\le\widehat b_{N_{j-1}}(a_j)\).
The logarithmic jump is nonpositive. Its magnitude is at most
\[
 0\le
 \log\frac{\widehat b_{N_{j-1}}(a_j)}
               {\widehat b_{N_j}(a_j)}
 \le \log\frac{\widehat b_{N_{j-1}}(a_j)}{b(a_j)}
 \le\varepsilon_{j-1}.
 \tag{FV27}
\]

Endpoint conventions for the piecewise function do not change these
one-sided limits. Thus the difference between the distributional
logarithmic derivatives of \(\widetilde b\) and \(b\) is a finite
signed measure near zero: its continuous part is bounded by the
summable integral in (FV26), and its atoms by (FV27).
The jumps must be included; \(\widetilde q\) alone is not the total
derivative of the changing-volume normalizer.

For every candidate \(q_*>0\), the equivalence
\[
 \boxed{
 b(a)/a^{q_*}\to L_*\in(0,\infty)
 \quad\Longleftrightarrow\quad
 \widetilde b(a)/a^{q_*}\to L_*\in(0,\infty)}
 \tag{FV28}
\]
holds on all real meshes, with the same amplitude. Likewise,
regular variation and any established normalization ratio limits
transfer between the two families. These value implications follow
already from (FV26); the finite-total-variation statement shows
that the same replacement is legitimate in signed-primitive
arguments, with its full volume-change correction paid.

### 5.1 The remaining dyadic series is a series of finite observables

At \(a_j\), set \(B_j=\widehat b_{N_j}(a_j)\), and define
\[
 d_j(q_*)=\log B_{j+1}-\log B_j+q_*\log2.
 \tag{FV29}
\]
Every \(B_j\) is obtained from one finite free-cube magnetic
partition function. The series telescopes:
\[
 \sum_{j=j_0}^{n-1}d_j(q_*)
 =\log\frac{B_n}{a_n^{q_*}}
           -\log\frac{B_{j_0}}{a_{j_0}^{q_*}}.
 \tag{FV30}
\]
If \(e_j=\log(B_j/b(a_j))\), then
\[
 d_j(q_*)-
 \left[\log b(a_{j+1})-\log b(a_j)+q_*\log2\right]
 =e_{j+1}-e_j,
\]
and
\[
 \sum_j|e_{j+1}-e_j|\le2\sum_j\varepsilon_j<\infty,\qquad e_j\to0.
 \tag{FV31}
\]

Consequently the actual one-orbit signed series converges if and
only if the finite-observable series (FV29) converges. To obtain
the full-real-mesh amplitude, one must still add the independent
all-scale ratio at 3 from PC28--PC31, or another sufficient phase
condition. The ratio may itself be computed with \(\widetilde b\),
since (FV26) pays its difference from the actual ratio uniformly.
No convergence of (FV29), and no scale-3 ratio limit, is established.

## 6. What this does and does not settle

The surface cancellation for both pressure and magnetization in
(FV2) is prior input from Session 2's LP6--LP7. The additions are
the finite free/plus normalization and slope certificates
(FV5)--(FV7), and the summable changing-volume implementation in
Section 5. These deductions never use a hardening model, a candidate
continuum field, a prescribed critical exponent, or pressure
noncollapse.

The explicit nested schedule removes the thermodynamic-limit error
from the intrinsic normalization problem at an absolutely summable
cost, including its volume-change atoms. It is not an efficient
simulation schedule: even \(k=4\) uses boxes with side \(a^{-4}\),
much larger than the original observation side \(a^{-1}\). Adaptive
use of the finite magnetization in (FV4) can improve the certificate
when actual data or a theorem pays that magnetization.

The unresolved content is now sharply identifiable within this
route: control the signed drift of the finite critical pressures
themselves, not the error in their replacement of \(P\). The boundary
cost for a pressure-sized observation box, V3, existence of a
pressure index, fixed nonzero amplitude, and full field uniqueness
remain unproved. The standard fixed-field thermodynamic limit
cannot be exchanged with the pressure-sized spatial limit merely
because (FV2) is available.

## Source and scope ledger

* Session 2's
  [local-pressure-response.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/local-pressure-response.md),
  read at 97a289a29b8558ba4271c1944680026f6a962950:
  LP6 is exactly the free-cube pressure half of (FV2). LP7 and its
  following displayed formula are exactly the magnetization half,
  including the direct derivative argument. LP3--LP4 extend these
  to actual-state finite sources; that extension is not needed here.
  LP8 and LP30 already identify the sufficient capture scale and
  its failure to pay a fixed physical source. Sections 2--3 above
  recall these prior estimates and their elementary consequences;
  they do not provide a new surface-localization result.
* [pressure-phase-control.md](pressure-phase-control.md), PC2--PC9:
  the actual pressure elasticity, its derivative bound, and the
  fixed-\(N\) inverse formula. PC28--PC31 supply the previously
  proved one-orbit/independent-scale implication mentioned in
  Section 5.1.
* [local-even-response.md](local-even-response.md), LE9:
  the finite ferromagnetic pair source increment, rederived in
  (FV9) with the boundary and interpolation conventions kept explicit.
* [thermal-pressure-window.md](thermal-pressure-window.md), TP4--TP10:
  the finite GKS/GHS response framework. Here the perturbation
  removes a periodic surface set, not a homogeneous temperature.
* Session 4's [pressure-scale.md](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/pressure-scale.md),
  read at the starting snapshot: the ordinary-plus noncollapse
  budget and the warning against exchanging fixed-field and
  pressure-sized thermodynamic limits. Its boundary hypotheses
  are not imported into this theorem.

Only standard finite-graph GKS/GHS, positive-field thermodynamic
passage, and the stated pressure regularity are used. The tiled
interface estimates are recalled with explicit attribution;
the finite free/plus certificates and their summable implementation
are derived in Sections 4--5.
