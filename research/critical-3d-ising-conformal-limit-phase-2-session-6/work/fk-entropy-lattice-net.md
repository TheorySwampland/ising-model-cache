# FK entropy from an exact lattice net, and growing pin likelihoods

Date: 2026-10-28, America/Los_Angeles. Seventh exploration batch,
starting from main bf302bbe86c31ecef94fc7b8ae8ce0ceb0f332eb.
The root guide and unit ENTRY.md were read in full. Other units are
read-only. These are author derivations, not independent verification
or a claim of literature priority.

## 1. New quantitative result and its scope

Use the original critical nearest-neighbor Ising free state, its
ordinary zero-field FK law, and precisely the normalization of QG2:
\[
 V_a^0=\operatorname{Var}\sum_x f_0(ax)\sigma_x,\qquad
 c_a^2V_a^0\le K^2,
 \quad
 X_a(h)=c_a\sum_xh(ax)\sigma_x .
 \tag{EN1}
\]
Here the fixed nonnegative compact smooth \(f_0\) is at least one
on \([-2,2]^3\). Fix a nonzero nonnegative
\(f\in C_c^\infty\) and a source amplitude \(t_*>0\). Write
\[
 m_C(h)=c_a\sum_{x\in C}h(ax),\quad
 B(h)=\sum_Cm_C(h)^2,\quad D(h)=\sum_Cm_C(h)^4,
 \quad
 \delta=\operatorname{Var}B(f),\quad
 H=\mathcal H_{a,f}(t_*).
 \tag{EN2}
\]
The entropy is that of the ordinary FK marginal with the actual
spin source \(t_*X_a(f)\), relative to the original bond law.
Set \(\Lambda(x)=\log(e+x^{-1})\), \(x>0\), with the products
below defined as zero at \(x=0\).

For all sufficiently small real meshes, there is a constant
depending only on the fixed data such that
\[
 \boxed{
 \mathbb ED(f)\le C\delta^{2/35}\Lambda(\delta)^{19/35},
 \qquad
 \delta\le C H\Lambda(H)^2,
 \qquad
 \mathbb ED(f)\le C H^{2/35}\Lambda(H)^{23/35}.}
 \tag{EN3}
\]
There is no additive mesh term. These are coarse quantitative
moduli, not critical exponents. They improve EC3 using two new
steps: a translation net consisting entirely of exact lattice
translates, and exponential tails for local derivative envelopes.
The earlier isolated-edge variance floor pays the resolution
required by this new net.

The logarithmic entropy comparison applies to every finite
ferromagnetic FK model with a bounded positive-source variance.
The spatial estimate uses the original critical three-dimensional
covariance bound QG12--QG13 and translation invariance. It is not
asserted for arbitrary pinned or deleted graphs.

At variance one, put
\[
 \epsilon(H)=H^{2/35}\Lambda(H)^{23/35}.
 \tag{EN4}
\]
The existing magnetic and original iid-pin comparisons then give
\[
 \Pr(\Theta_a\le t)\le Ct^2\epsilon(H),\qquad
 E\mathcal K_n
 \le C((n+1)/W)^2\epsilon(H)+C\eta_a+e^{-c(n+1)}.
 \tag{EN5}
\]
Section 7 also gives a whole-path Gaussian expression for original
hard-pin formation probabilities on a growing, explicitly paid
window. No positive fixed-time response, entropy limit, pressure
noncollapse, or fixed amplitude is proved.

## 2. Exponential tails of a conditional FK variance

For every fixed nonnegative compact profile \(h\), the cube
comparison in QG7 gives
\(\operatorname{Var}X_a(h)\le V_h<\infty\), uniformly in the
meshes under consideration. Positive-source GHS implies
\[
 E e^{uX_a(h)}\le e^{V_hu^2/2},\qquad u\in\mathbb R.
 \tag{EN6}
\]
Since \(B(h)=E[X_a(h)^2\mid\omega]\), conditional Jensen and
a standard normal \(Z\), independent of everything else, give
\[
 \begin{split}
 E e^{\theta B(h)}
 &\le E e^{\theta X_a(h)^2}
   =E_Z E e^{\sqrt{2\theta}ZX_a(h)}\\
 &\le E_Z e^{\theta V_h Z^2}
   =(1-2\theta V_h)^{-1/2},
 \qquad 0\le\theta<(2V_h)^{-1}.
 \end{split}
 \tag{EN7}
\]
Thus there are fixed \(c_h,C_h>0\) such that
\[
 \Pr(B(h)>L)\le C_he^{-c_hL}.
 \tag{EN8}
\]
No exponential quadratic-mass premise has been added: it follows
from the same ordinary positive-source GHS bound already in use.
The statements are unchanged by exact lattice translation of \(h\).

We will also use an event-dependent tail estimate. If an event
\(A\) has probability \(p\le1\), then
\[
 E[B(h)^2\mathbf1_A]\le
 C_h p\,[\log(e/p)]^2 .
 \tag{EN9}
\]
There is no independence condition on \(A\). Indeed, split at
\(r=2c_h^{-1}\log(e/p)\). The part below \(r\) is at most
\(r^2p\). Integration of (EN8) bounds the part above \(r\) by
\(C_h(r^2+r+1)e^{-c_hr}\), which is absorbed in the same
right side. The case \(p=0\) is immediate.

## 3. Entropy controls variance with only a squared logarithm

The inherited truncated-covariance estimate ST23 says that, for
\(B=B(f)\), \(B_L=\min(B,L)\), and
\[
 c(t,L)=\frac{\tanh^2(t\sqrt L)}{4L},
 \tag{EN10}
\]
one has
\[
 \operatorname{Var}B
 \le4c(t,L)^{-2}e^{2F_a(t)}\mathcal H_{a,f}(t)
       +2E(B-L)_+^2,\qquad
 F_a(t)=\log E e^{tX_a(f)} .
 \tag{EN11}
\]
Its inputs are FK association and the exact merger increment
\(\Delta V_t=\log[1+\tanh(tm)\tanh(tn)]\). It is used here
without changing either bond law.

Equation (EN8) gives
\[
 E(B-L)_+^2
 =\int_0^\infty2u\Pr(B>L+u)\,du
 \le Ce^{-cL}.
 \tag{EN12}
\]
For \(L\ge\max(1,t_*^{-2})\),
\(c(t_*,L)^{-2}\le C_{t_*}L^2\), while (EN6) uniformly
bounds \(F_a(t_*)\). Thus
\[
 \delta\le C L^2H+Ce^{-cL}.
 \tag{EN13}
\]
For \(0<H\le1\), take
\(L=\max(1,t_*^{-2},2c^{-1}\log(e/H))\).
This proves the middle inequality of (EN3). Bounded variance
moments absorb \(H>1\). When \(H=0\), let \(L\to\infty\).
Unlike the earlier use of a third moment in ST23, this step
pays the tail exponentially and retains a nearly linear modulus.

## 4. A lattice translation net with local derivative envelopes

The next finite inequality is the main new spatial step. Under
(EN1), for \(R\ge2\), \(L\ge1\), \(0<s\le1\), and
\[
                         a\le c s^3L^{-1/2},
 \tag{EN14}
\]
there is a bad event with probability at most
\[
 p_0=C R^3L^{3/2}s^{-21}\delta+C R^3e^{-cL}.
 \tag{EN15}
\]
On its complement,
\[
 D(f)\le4s^2B(f)+\frac{CL^2}{s^2}B(\bar f_R),
 \qquad \bar f_R=f*\rho_R .
 \tag{EN16}
\]
Here \(\rho_R\) is the fixed nonnegative compact averaging
kernel from QG13. Its original-model bound is
\[
                     E B(\bar f_R)\le C/R.
 \tag{EN17}
\]

### 4.1 Keep the inherited deterministic mass gap

Use the mass-bump construction QG14--QG22. Divide \([s,2s]\)
into \(N_s\asymp s^{-2}\) intervals of length
\(\ell=s/N_s\asymp s^3\). In each interval put a nonnegative
smooth bump at most one, equal to one on its middle third.
Because their supports are disjoint and \(EB(f)\) is bounded,
one bump \(q\) can be selected deterministically with
\[
 E F_q(f)\le1/16,\qquad
 F_q(h)=\sum_Cq(m_C(h)),\qquad
 \|q''\|_\infty\le C\ell^{-2}.
 \tag{EN18}
\]
For every exact lattice translate \(y\in a\mathbb Z^3\),
translation invariance and the inherited FK merger bound QG15
give
\[
 E F_q(f_y)=E F_q(f),\qquad
 \operatorname{Var}F_q(f_y)\le C\ell^{-4}\delta,
 \quad f_y(z)=f(z-y).
 \tag{EN19}
\]
Consequently
\(\Pr(F_q(f_y)\ge1/2)\le C\ell^{-4}\delta\).
No variance estimate at an arbitrary nonlattice phase is needed.

### 4.2 Pay derivatives locally, rather than with a growing global envelope

Choose one fixed nonnegative smooth compact \(h\) satisfying
\[
 f(z-v)+|\nabla f(z-v)|\le h(z)
       \quad(|v|_\infty\le2).
 \tag{EN20}
\]
Cover \([-R-2,R+2]^3\) by physical unit cubes, and for each
cube choose an exact lattice point within \(Ca\) of its lower
corner. The number of such points \(z_j\) is at most \(CR^3\).
For \(a\) small, every translation \(y\) in a cube differs from
its \(z_j\) by at most two in supremum norm. With a harmless
fixed enlargement of \(h\), (EN20) holds for these differences.

On the event
\[
                  \max_j B(h_{z_j})\le L,
 \tag{EN21}
\]
every cluster mass \(y\mapsto m_C(f_y)\) has gradient at most
\(C\sqrt L\) throughout the translation cube. Indeed,
\[
 |\nabla_y m_C(f_y)|
 \le C m_C(h_{z_j})\le C\sqrt{B(h_{z_j})}\le C\sqrt L.
 \tag{EN22}
\]
The bound also gives \(m_C(f)\le C\sqrt L\).
The failure probability of (EN21) is at most \(CR^3e^{-cL}\)
by (EN8) and the union bound. The local envelopes need not be
independent.

### 4.3 Use an exact lattice net, then the continuous cluster mass

Set \(d=c\ell/\sqrt L\). When \(a\le c'd\), an integer multiple
of the lattice pitch produces a net of exact lattice translates
whose nearest-point distance is at most \(d\), with at most
\[
                       C R^3L^{3/2}\ell^{-3}
 \tag{EN23}
\]
points. A small enlargement of the translation cube includes
all these points. Condition (EN14) guarantees this construction.
Taking the union of the envelope failure and
\(\{F_q(f_y)\ge1/2\}\) over this net gives (EN15).

Let \(\theta\in[s,2s]\) be the center of the selected gap.
If a cluster mass crossed \(\theta\) along a continuous path
in \([-R,R]^3\), at the crossing it would equal \(\theta\).
On (EN21), its mass at a nearest net point differs by at most
\(\ell/12\), after fixing the constant in \(d\).
It is then in the middle third of the gap, so \(q(m)=1\),
contradicting the good event. Thus every cluster with
\(m_C(f)\ge2s\) has \(m_C(f_y)\ge s\) throughout that cube.

Averaging against \(\rho_R\) gives
\(m_C(\bar f_R)\ge s\) for each such cluster. Its fourth mass
at the origin is at most \(CL^2\), by (EN21). Count these
clusters through \(B(\bar f_R)/s^2\). The remaining clusters
contribute at most \(4s^2B(f)\). This proves (EN16).

This replaces the previous global derivative estimate
\(CR^4\sqrt{B(g)}\) and its \(R^{15}\) net count by the
locally paid \(C\sqrt L\) estimate and \(R^3\) count.
It also removes the \(a^2\) variance cost from nonlattice
translation phases. It does not discard that cost from
the old proof: the new net and (EN14) replace that step.

## 5. Optimize the finite inequality and pay lattice resolution

Let \(p\) be the actual bad-event probability. Since
\(D(f)\le B(f)^2\), (EN9), (EN16), and (EN17) imply
\[
 ED(f)\le C\left[
  s^2+\frac{L^2}{s^2R}
       +p\log^2(e/p)\right],\qquad p\le\min(1,p_0).
 \tag{EN24}
\]
If an upper bound for \(p\) is sufficiently small, it may be
substituted into the last term because \(x\log^2(e/x)\) is
increasing near zero; otherwise the uniform moment bound
is available.

First use the reference normalization
\(c_a^0=(V_a^0)^{-1/2}\), and write \(\delta_0\) for its
conditional-variance fluctuation. For \(0<\delta_0\ll1\), choose
\[
 L=A\log(e/\delta_0),\qquad
 s=(\delta_0L^{19/2})^{1/35},\qquad
 R=2L^2s^{-4},
 \tag{EN25}
\]
with a sufficiently large fixed \(A\). These obey the required
ranges at small \(\delta_0\). The first term in (EN15) is
\[
 CR^3L^{3/2}s^{-21}\delta_0
       =C\delta_0L^{15/2}s^{-33}
       =Cs^2/L^2.
 \tag{EN26}
\]
The envelope term is \(CL^6s^{-12}e^{-cL}\).
Taking \(cA>1\), and increasing \(A\) if needed, makes it at
most \(Cs^2/L^2\). Indeed this reduces to
\(L^8e^{-cL}\le Cs^{14}\), and
\(s^{14}=\delta_0^{2/5}L^{19/5}\).
Also \(\log(eL^2/s^2)\le CL\). Thus the last term in
(EN24) is at most \(Cs^2\), and the middle term equals \(s^2/2\).
It follows that
\[
                    ED_0(f)\le
 C\delta_0^{2/35}\Lambda(\delta_0)^{19/35}.
 \tag{EN27}
\]

The resolution condition is substantive. In (EN25), it becomes
\[
                  a\le
 c\delta_0^{3/35}L^{11/35}.
 \tag{EN28}
\]
The already proved isolated-edge conditional-variance floor EC20 is
\[
                         \delta_0\ge c_fa^7.
 \tag{EN29}
\]
It implies that the ratio of the left side of (EN28) to the
right side is at most \(Ca^{2/5}L^{-11/35}\), which tends
to zero. This pays the exact lattice-net resolution uniformly
at sufficiently small meshes. It uses the ordinary FK matching
argument and infrared upper bound from EC, without a new
macroscopic entropy or cluster assumption.

For \(\delta_0\) bounded away from zero, the uniform fourth
moment bound absorbs (EN27). At general (EN1), put
\(\lambda_a=c_a/c_a^0\le K\). Then
\[
 D=\lambda_a^4D_0,\qquad
 \delta=\lambda_a^4\delta_0.
 \tag{EN30}
\]
For \(0<\lambda_a\le1\), \(\Lambda(\delta_0)\le\Lambda(\delta)\)
and \(\lambda_a^{4(1-2/35)}\le1\); for \(1<\lambda_a\le K\),
the same comparison holds with a constant depending on \(K\).
This proves the first inequality of (EN3), even for arbitrarily
small positive normalizations. Combining it with (EN13) and the
eventual monotonicity of
\(x^{2/35}\Lambda(x)^{19/35}\) proves the final inequality
of (EN3). The extra squared logarithm contributes \(4/35\)
to its logarithmic exponent.

## 6. Consequences for fields, pressure records and actual response

The source-covering and signed-characteristic-function estimates
QG36--QG38 and ST32 give, for any fixed finite Schwartz family,
its actual covariance matrix \(\Sigma_a\), and real \(u_j\),
\[
 \left|E e^{i\sum_j u_jX_a(g_j)}
        -e^{-u^{\mathsf T}\Sigma_a u/2}\right|
 \le C\left(\sum_j|u_j|\mathcal P(g_j)\right)^4
                                     \epsilon(H).
 \tag{EN31}
\]
The same one compact positive source supplies \(H\). As before,
covariance convergence is needed to select a Gaussian field.
Gaussian field convergence alone is not a converse for entropy.

For the variance-one selected source, the exact FK fourth-moment
balance gives its Binder deficit
\(\mathfrak B_a\le2ED(f)\).
Insert (EN3) into the inherited all-time Lee--Yang bound
\(1-F_a''(t)\le t^2\mathfrak B_a/2\), and into EC37's
ordinary iid-prefix comparison. This proves (EN5), with the
same true conditional Ising nonlinear weights and denominators.
For example, if \(H_a\to0\), response escapes every time
\[
 t_a=o\!\left(
 H_a^{-1/35}\Lambda(H_a)^{-23/70}\right).
 \tag{EN32}
\]
The corresponding count statement uses \((n_a+1)/W_a\)
in place of \(t_a\), with \(n_a\to\infty\). It includes any
random prefix bounded by \(n_a\) under the original iid law.

On the actual fixed-\(p\) pressure records RN3, set
\(r_p=(2-p)/(4-p)>0\). The inherited RN12 gives
\[
 v_a(f)\le C H_a^{2r_p/35}\Lambda(H_a)^{23r_p/35},
 \qquad
 H_a\ge
 \frac{c\,v_a(f)^{35/(2r_p)}}
      {[\log(e+v_a(f)^{-1})]^{23/2}} .
 \tag{EN33}
\]
The inversion follows by substituting
\(h=c v^{35/(2r_p)}\Lambda(v)^{-23/2}\) into the first
monotone modulus and choosing \(c\) small.
For the same compact boundary plateau and ordinary plus load
\(u_r\) as RN21--RN22, their \(v_a\ge c(1+u_r)^{-2}\) gives
\[
 H_a\ge
 \frac{c(1+u_r)^{-35(4-p)/(2-p)}}
      {[\log(e+u_r)]^{23/2}} .
 \tag{EN34}
\]
The boundary upper bound and positive pressure variance are still
unproved; this is a sharper finite conversion if those observables
are controlled.

## 7. A whole ordinary pin path has a growing Gaussian likelihood window

Use the original variance-one compact positive source and notation
\[
 X=\sum_iw_i\sigma_i,\quad W=\sum_iw_i,\quad
 c_i=\mu(X\sigma_i),\quad M=\max_i c_i,\quad
 \mathfrak b=\sum_{ij}w_iw_jG(i,j)^2 .
 \tag{EN35}
\]
Let independent Poisson visits have rates \(w_i\), with visited
set \(A_t\), and define the actual hard-pin formation logarithm
\[
 \mathcal L(t)=
 \log[2^{|A_t|}\mu(\sigma_{A_t}=+)].
 \tag{EN36}
\]
Only the visits are independent. The probability in (EN36)
is the original interacting Ising probability.

Session 3's PC1, adopted with its exact set/count distinction, is
\[
 E\sup_{t\le T}|\mathcal L(t)-F_a(t)|
 \le3\sqrt{\mathcal E_T}+\mathcal E_T,\qquad
 \mathcal E_T=T^3M+T^2\mathfrak b.
 \tag{EN37}
\]
Its reverse path entropy, compensated-process proof and repeated-visit
correction are existing results, not attributed to this note.
The inherited Lee--Yang lower bound and positive-source Gaussian
upper bound give, for all real \(t\),
\[
 0\le t^2/2-F_a(t)\le\mathfrak B_a t^4/24.
 \tag{EN38}
\]
Consequently the new entropy modulus supplies
\[
 \boxed{
 E\sup_{0\le t\le T}|\mathcal L(t)-t^2/2|
 \le C T^4\epsilon(H)+3\sqrt{\mathcal E_T}+\mathcal E_T.}
 \tag{EN39}
\]
If \(H_a\to0\), this tends to zero on every growing horizon
satisfying
\[
 T_a^4\epsilon(H_a)\to0,\qquad
 T_a^3M_a+T_a^2\mathfrak b_a\to0.
 \tag{EN40}
\]
In particular, the entire relative formation probability
\(2^{|A_t|}\mu(\sigma_{A_t}=+)e^{-t^2/2}\) tends uniformly
to one in probability on this horizon. The conclusion concerns
one ordinary independent visit path and the exact Ising
formation probability. It does not independently normalize
the spins, remove the formation probability from a rare
conditioning, or reach the known almost-full response prefix.

## 8. Sources, exact adoption, and remaining gap

* [fk-entropy-quantitative-gaussian.md](fk-entropy-quantitative-gaussian.md),
  blob 82251e97615a2a36743bc3c391430e45fc55370b at the starting
  snapshot: QG7's source variance comparison; QG12--QG13's actual
  relative covariance and spatial-average bound; QG14--QG22's
  merger curvature and deterministic mass gap; QG36--QG38's
  exact translate source covering. Those inputs are retained.
  Sections 4--5 replace its nonlattice-phase estimate and global
  derivative envelope; they do not infer a new bound merely by
  dropping \(a^2\) from QG16.
* [fk-entropy-response-coercivity.md](fk-entropy-response-coercivity.md),
  blob 34a39244a6bfbb3aed3d4fd28bae1beb9e361451:
  the actual matching variance floor EC20, fourth-moment balance,
  magnetic clock and original iid-prefix transfer EC29--EC39.
  The isolated-edge argument is an inherited input.
* [fk-source-entropy-tangents.md](fk-source-entropy-tangents.md),
  blob 9eabb4c118e2aa9c5cd3cc3199cb6688600198a7:
  ST20--ST23's truncated-covariance entropy comparison and ST32's
  signed Gaussian estimate. Section 3 here changes the tail
  estimate, preserving the exact FK tilt.
* [entropy-record-normalization.md](entropy-record-normalization.md),
  blob 987b80e37e4daec5ebb100df88dc2dba33a678e5:
  the finite pressure-record and boundary premises RN3,
  RN12 and RN21--RN22, with session 4's original pressure--Binder
  input credited there.
* Session 3,
  [pin-complement-scale.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-complement-scale.md),
  blob b97ed9c8972cbc72b98e83f78a745e52eafdd878:
  PC1 and PC7--PC20, read with their proofs, give the reverse
  entropy and whole ordinary-path formation-logarithm comparison
  used in Section 7. The same unit's new pin-synergy-scale.md
  and current-deletion-flow.md were consulted to keep growth-time
  capture, signed conditional fourth cumulants and sequential
  deletion distinct from fixed-time response.

The improvement is an actual original-model entropy modulus and
its precisely scoped path consequences. It does not prove that
the entropy tends to zero or remains macroscopically positive.
No regular variation, fixed amplitude, non-Gaussianity, full-law
uniqueness or conformal conclusion is supplied by this estimate.

## Eighth-batch continuation

[Formation clocks and entropy](formation-clock-entropy.md) combines
the present entropy modulus with session 4's exact iid curvature
stopping law and session 3's reverse count-path entropy. It derives
an exact magnetic-clock identity and a one-prefix stopping/Binder
comparison with algebraic critical-source errors. On the branch
\(H_R\to0\), an adaptive sampling law forcing positive early stopping
must spend diverging relative entropy, including changed initial
query marks. Neither ordinary early capture nor entropy decay is
inferred from this conditional obstruction.
