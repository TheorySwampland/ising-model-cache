# Quantitative FK entropy, cluster mass, and Gaussian approximation

Date: 2026-10-29 UTC. Continuation from main
15b515e7baef229dc48c925aa722bb5cb84227ca. The complete unit entry and
root guide were read. Other units are read-only. These are author
derivations, without independent review or a literature-novelty claim.

**Sixth-batch continuation.** [fk-entropy-response-coercivity.md](fk-entropy-response-coercivity.md)
uses an isolated-edge conditional variance/KL lower bound to pay the
mesh-resolution regime in this note. It gives
\(\mathbb ED_a\le C(\operatorname{Var}B_a)^{2/413}\) and
\(\mathbb ED_a\le C\mathcal H_a^{2/415}\) without an additive
mesh term, and connects the result to actual magnetic and iid-pin
response clocks. The spatial proof and original bounds below
remain inputs with their stated scope.

## 1. Main result and normalization scope

All spins and ordinary FK clusters in this note belong to the specified
infinite-volume critical nearest-neighbor Ising free state on
\(\mathbb Z^3\). Fix a nonnegative \(f_0\in C_c^\infty(\mathbb R^3)\)
that is at least one on \([-2,2]^3\), and put

\[
 V_a^0=\mathbb E\left(\sum_xf_0(ax)\sigma_x\right)^2.
 \tag{QG1}
\]

Let \(c_a>0\) be any deterministic normalization satisfying

\[
 c_a^2 V_a^0\le K^2
 \tag{QG2}
\]

for all sufficiently small real meshes, with one finite \(K\). Define

\[
 X_a(h)=c_a\sum_xh(ax)\sigma_x,\quad
 m_{a,C}(h)=c_a\sum_{x\in C}h(ax),\quad
 B_a(h)=\sum_Cm_{a,C}(h)^2,\quad
 D_a(h)=\sum_Cm_{a,C}(h)^4 .
 \tag{QG3}
\]

For \(h\ge0\), let \(\mathcal H_{a,h}(t)\) denote the relative entropy
of the ordinary FK bond law under the spin source \(tX_a(h)\), relative
to its zero-source law. This is the same FK entropy as in
[fk-source-entropy-tangents.md](fk-source-entropy-tangents.md), with
the normalization \(c_a\) in place of \(b(a)\).

Fix one **nonzero** \(f\ge0\) in \(C_c^\infty\), and fix \(t_*>0\).
There are constants \(C,a_0>0\), depending on these fixed data and
\(K,f_0\), such that for \(0<a<a_0\),

\[
 \boxed{
 \mathbb E D_a(f)
 \le C\left[\operatorname{Var}B_a(f)+a^2\right]^{1/59}.}
 \tag{QG4}
\]

In particular,

\[
 \boxed{
 \mathbb E D_a(f)
 \le C\left[\mathcal H_{a,f}(t_*)^{1/3}+a^2\right]^{1/59},
 \qquad
 \mathcal H_{a,f}(t_*)\le C[\mathbb E D_a(f)]^{1/2}.}
 \tag{QG5}
\]

The exponent is deliberately coarse and is not claimed optimal.
It comes from an explicit finite translation grid, not from a
compactness-only modulus.

Consequently the following statements are equivalent along any mesh
sequence tending to zero:

* \(\mathcal H_{a,f}(t_*)\to0\);
* \(\operatorname{Var}B_a(f)\to0\);
* \(\mathbb E D_a(f)\to0\);
* \(\max_Cm_{a,C}(f)\to0\) in probability.

Furthermore, vanishing for this one source propagates to every fixed
Schwartz source, and forces every subsequential field limit to be a
centered Gaussian field. Covariance convergence is still needed to
identify one particular Gaussian law.

These conclusions require no pressure regular variation or exponent.
The new input that removes the spatial-average hypothesis of
[fk-entropy-spatial-rigidity.md](fk-entropy-spatial-rigidity.md) is
the actual relative covariance decay proved in session 7, from MMS
monotonicity and the sliding-scale infrared inequality. The proof below
also replaces that earlier note's mass-spectrum compactness argument by
a quantitative way to detect a cluster mass crossing a gap.

The theorem does not assert that a Gaussian field limit has vanishing
FK entropy. Random cluster masses can have geometric fluctuations
whose fourth-moment contribution cancels the color deficit. Nor does
it prove that the entropy vanishes, or stays positive, in the actual
variance-normalized family.

## 2. Uniform moment bounds for every bounded variance normalization

For a function \(h\) on \(\mathbb R^3\), use the seminorm

\[
 \mathcal P(h)=\sum_{z\in\mathbb Z^3}
                    \sup_{u\in z+[0,1]^3}|h(u)|.
 \tag{QG6}
\]

It is finite and continuous on Schwartz space. The elementary cube
covering argument in session 7's FP35 gives

\[
 \|X_a(h)\|_p\le C_pK\mathcal P(h)
 \quad(p<\infty).
 \tag{QG7}
\]

Here is the scope needed below. For sufficiently small \(a\), the
lattice points of any physical unit cube fit inside an integer
translate of the region where \(f_0(a\,\cdot)\ge1\). Translation
invariance and positivity of two-point correlations bound that cube's
source variance by \(V_a^0\). Minkowski then gives the variance bound
for a nonnegative \(h\). GHS gives Gaussian moment domination for
that positive source. Signed even moments are bounded by replacing
the coefficients by their absolute values, since zero-field spin
monomials are nonnegative. These steps prove (QG7); general finite
\(p\) follows by increasing to an even integer.

The same argument applies to any nonnegative \(h\) with finite
\(\mathcal P(h)\), by monotone source truncation. In particular it
applies to the fixed integrable polynomial envelope

\[
 g(z)=(1+|z|^2)^{-2}.
 \tag{QG8}
\]

At each fixed mesh its total sampled mass is finite. There is no
need to pretend that this envelope is Schwartz.

Conditional fair cluster coloring gives
\(\mathbb E[X_a(h)^2\mid\omega]=B_a(h)\), and Jensen gives

\[
 \mathbb E B_a(h)^r\le\mathbb E|X_a(h)|^{2r}\le C_{r,h,K},
 \qquad h\ge0.
 \tag{QG9}
\]

We will use these uniform bounds for \(f\), for a fixed compact
envelope of its derivatives, and for \(g\). All fixed exponential
source moments are uniformly bounded as well, by positive-source
GHS and the variance bound.

## 3. Spatial averaging has variance \(O(R^{-1})\)

This is where the actual spatial input enters. Write
\(\chi_N=\sum_{|z|_\infty\le N}G(0,z)\) and
\(\gamma(N)=G(0,Ne_1)\). The original-model MMS and sliding-scale
infrared inequalities imply

\[
 \chi_L\le C(L/N)^2\chi_N,\qquad
 \gamma(L)\le C\chi_L/L^3
            \le C\chi_N/(LN^2),\quad L\ge N\ge1.
 \tag{QG10}
\]

The fixed critical coupling is absorbed in \(C\). The second bound
also follows directly from MMS by summing over a cube of radius a
fixed fraction of \(L\). The denominator in (QG1) obeys

\[
 V_a^0\ge cN^3\chi_N,\qquad N=\lfloor1/a\rfloor,
 \tag{QG11}
\]

because the plateau of \(f_0\) contains \(cN^3\) starting points
together with all their displacements of size at most \(N\).

For \(f_y(z)=f(z-y)\), sampled masses are uniformly \(O(N^3)\) at
all physical translations \(y\). If \(|y-z|_\infty\) is larger
than a fixed multiple of the support radius of \(f\), every pair
of sites in the two translated supports is separated by at least
\(cN|y-z|_\infty\). Equations (QG10)--(QG11), MMS, and (QG2)
therefore give

\[
 0\le\operatorname{Cov}(X_a(f_y),X_a(f_z))
          \le\frac{C}{|y-z|_\infty}.
\]

For bounded separations use Cauchy--Schwarz and (QG7). Enlarging
the constant gives the uniform form

\[
 \boxed{
 0\le\operatorname{Cov}(X_a(f_y),X_a(f_z))
 \le\frac{C}{1+|y-z|_\infty}
 \quad\text{for all }y,z\in\mathbb R^3.}
 \tag{QG12}
\]

This is session 7's FP43 with the bounded conversion factor (QG2).
The bound is uniform in the physical translations, not merely for
one fixed displacement before the mesh limit.

Fix a nonnegative smooth probability density \(\rho\) supported in
\([-1,1]^3\), put \(\rho_R(y)=R^{-3}\rho(y/R)\), and define
\(\bar f_R=f*\rho_R\). Fubini and (QG12) yield

\[
 \boxed{
 \mathbb E B_a(\bar f_R)
 =\operatorname{Var}X_a(\bar f_R)\le C/R,\qquad R\ge2.}
 \tag{QG13}
\]

Indeed the double integral of
\((1+|y-z|_\infty)^{-1}\) against
\(\rho_R(y)\rho_R(z)\) is at most \(C/R\); the diagonal singularity
after rescaling is integrable in dimension three. Both \(a\) and
\(R\) may vary in this inequality. No order-of-limits hypothesis is
being supplied by hand.

## 4. A mass bump inherits the small variance of \(B_a(f)\)

Suppose \(q:[0,\infty)\to\mathbb R\) is twice continuously
differentiable with \(q(0)=q'(0)=0\) and
\(\|q''\|_\infty\le L_q\). For one cluster merger with nonnegative
source masses \(m,n\),

\[
 q(m+n)-q(m)-q(n)
       =\int_0^m\int_0^n q''(u+v)\,dv\,du .
 \tag{QG14}
\]

Hence the absolute change of
\(F_q(h)=\sum_Cq(m_{a,C}(h))\) is at most
\((L_q/2)\Delta B_a(h)\). Both
\((L_q/2)B_a(h)+F_q(h)\) and
\((L_q/2)B_a(h)-F_q(h)\) are increasing FK observables.
FKG therefore gives

\[
 \boxed{
 \operatorname{Var}F_q(h)
 \le \frac{L_q^2}{4}\operatorname{Var}B_a(h).}
 \tag{QG15}
\]

Convexity of \(q\) is not required. This allows a nonnegative
bump supported away from zero, rather than only the convex
cluster powers used in the earlier note. The observables can
first be used on finite graphs and then passed to the actual
infinite-volume FK law; (QG9) gives the necessary bounds.

Write
\[
 v=\operatorname{Var}B_a(f),\qquad \delta=v+a^2 .
 \tag{QG16}
\]

For any physical translate \(y\), choose a lattice translation
\(k\in\mathbb Z^3\) with \(|y-ak|\le Ca\). Smoothness and compact
support give a fixed nonnegative compact profile \(h\) such that,
after translating \(h\) by \(ak\),

\[
 |f_y-f_{ak}|\le Ca h_{ak},\qquad
 f_y+f_{ak}\le C h_{ak}.
 \tag{QG17}
\]

Clusterwise difference-of-squares and (QG9) imply

\[
 \|B_a(f_y)-B_a(f_{ak})\|_2\le Ca,\qquad
 \operatorname{Var}B_a(f_y)\le C(v+a^2).
 \tag{QG18}
\]

All constants are uniform in \(y\): after the exact lattice
translation, only a displacement of size \(Ca\) remains.
The laws at \(f_{ak}\) and at \(f\) are identical.

The curvature bound on \(q\) also gives
\[
 |q(m)-q(n)|\le (L_q/2)|m-n|(m+n).
\]
Consequently
\[
 |\mathbb E F_q(f_y)-\mathbb E F_q(f)|\le Ca L_q.
 \tag{QG19}
\]

This controls the mean at every point of the translation grid
used next, including grids whose diameter grows as \(v\) decreases.

## 5. Choose a deterministic mass gap with low expected occupancy

Fix \(0<s\le1\). Choose a constant \(C_0\ge1\) bounding
\(\mathbb E B_a(f)\) for the entire family, and set

\[
 N_s=\left\lceil16C_0/s^2\right\rceil,\qquad
 \ell=s/N_s.
 \tag{QG20}
\]

Partition \([s,2s]\) into \(N_s\) intervals of length \(\ell\).
In each interval choose a nonnegative smooth bump \(q_j\), at most
one, equal to one on its middle third, and supported in the
interior of that interval. The bumps can be chosen with
\(\|q_j''\|_\infty\le C\ell^{-2}\). Their supports are disjoint, so

\[
 \sum_jF_{q_j}(f)
 \le\#\{C:m_{a,C}(f)\ge s\}
 \le B_a(f)/s^2.
 \tag{QG21}
\]

For at least one index \(j\),
\(\mathbb E F_{q_j}(f)\le1/16\). Choose such an index
deterministically, breaking ties by the least index. The choice may
depend on the mesh and normalization; the estimates below are uniform.
Write \(q=q_j\), let \(\theta\in[s,2s]\) be the center of its interval,
and note

\[
 c s^3\le\ell\le C s^3,\qquad
 \|q''\|_\infty\le C\ell^{-2}.
 \tag{QG22}
\]

By (QG18)--(QG19), provided \(a\le c\ell^2\),

\[
 \mathbb E F_q(f_y)\le1/8,\qquad
 \operatorname{Var}F_q(f_y)\le C\ell^{-4}\delta
 \quad(y\in\mathbb R^3).
 \tag{QG23}
\]

Chebyshev consequently gives

\[
 \mathbb P(F_q(f_y)\ge1/2)\le C\ell^{-4}\delta .
 \tag{QG24}
\]

The small expected occupancy alone would not suffice after summing
over a large grid. The variance estimate is what makes (QG24) tend
to zero.

## 6. A translation grid detects any large cluster crossing the gap

Take \(R\ge2\), \(L\ge1\), and the envelope \(g\) from (QG8).
For \(|y|_\infty\le R+1\), compact support and smoothness of \(f\)
give the pointwise bound

\[
 |\nabla f(z-y)|\le C R^4g(z).
\]

For every fixed bond configuration and cluster,

\[
 |\nabla_y m_{a,C}(f_y)|
 \le C R^4m_{a,C}(g)\le C R^4\sqrt{B_a(g)}.
 \tag{QG25}
\]

The source sums are differentiable on this bounded translation cube:
only finitely many lattice sites can enter the translated compact
support, and the right side bounds the derivative independently
of the cluster.

On the event \(B_a(g)\le L\), the cluster mass functions are
therefore \(C R^4\sqrt L\)-Lipschitz. Choose a grid covering
\([-R,R]^3\), with nearest-grid distance at most

\[
 d=\frac{\ell}{C R^4\sqrt L},
 \tag{QG26}
\]

where \(C\) is large enough that the change of every mass over
that distance is at most \(\ell/12\). Grid points may be placed
in \([-R-1,R+1]^3\). Their number is at most

\[
 C R^{15}L^{3/2}\ell^{-3}.
 \tag{QG27}
\]

Let the bad event be the union of \(B_a(g)>L\) and the events
\(F_q(f_y)\ge1/2\) at grid points. Equations (QG9), (QG24), and
(QG27) give, for any fixed integer \(m\ge1\),

\[
 \boxed{
 \mathbb P(\mathrm{bad})
 \le C R^{15}L^{3/2}s^{-21}\delta+C_mL^{-m}.}
 \tag{QG28}
\]

Suppose the bad event does not occur. If some cluster mass
\(m_{a,C}(f_y)\) crossed the value \(\theta\) along a continuous
path inside \([-R,R]^3\), it would equal \(\theta\) at some point.
At a nearest grid point its value would lie in the middle third
of the selected interval, and hence \(q(m)=1\). This would force
\(F_q(f_y)\ge1\), a contradiction. Thus every cluster with
\(m_{a,C}(f)\ge2s\) at the origin satisfies

\[
 m_{a,C}(f_y)\ge s
 \quad\text{throughout }[-R,R]^3
 \quad\text{on the good event}.
 \tag{QG29}
\]

This is the quantitative replacement for the earlier argument
that a continuous cluster convolution in a fixed countable
spectrum must be constant.

Average with \(\rho_R\). For every cluster in (QG29),
\(m_{a,C}(\bar f_R)\ge s\). On the good event,
\(m_{a,C}(f)\le C_f\sqrt L\), since \(f\le C_fg\).
Separating clusters below and above \(2s\) consequently gives

\[
 D_a(f)
 \le4s^2B_a(f)+\frac{C_fL^2}{s^2}B_a(\bar f_R)
 \quad\text{on the good event}.
 \tag{QG30}
\]

For the large clusters, use
\(m_{a,C}(f)^4\le C_fL^2\) and
\(m_{a,C}(\bar f_R)^2\ge s^2\). This deliberately coarse
comparison counts each large cluster through its averaged mass.

Since \(D_a(f)^2\le B_a(f)^4\), the bad-event expectation is
bounded by \(C\sqrt{\mathbb P(\mathrm{bad})}\). Use (QG9),
(QG13), and (QG28) in (QG30) to obtain the finite-scale inequality

\[
 \boxed{
 \mathbb E D_a(f)
 \le C\left[
 s^2+\frac{L^2}{s^2R}
 +\left(R^{15}L^{3/2}s^{-21}\delta+L^{-m}\right)^{1/2}
 \right],}
 \tag{QG31}
\]

valid for \(R\ge2,L\ge1,0<s\le1\), and \(a\le cs^6\).
The constants retain the fixed source and variance-normalization
bound. No mesh limit has been taken in this inequality.

## 7. Optimization and the entropy modulus

Set \(m=4\), \(L=s^{-1}\), and \(R=s^{-6}\). For small \(s\),
the second term in (QG31) is \(s^2\), and

\[
 R^{15}L^{3/2}s^{-21}\delta
   =s^{-225/2}\delta\le s^{-114}\delta .
\]

Thus

\[
 \mathbb E D_a(f)\le C\left[s^2+s^{-57}\sqrt\delta\right].
 \tag{QG32}
\]

Choose \(s=\delta^{1/118}\) when \(\delta\) is sufficiently small.
The required condition \(a\le cs^6\) is then automatic:
\(a\le\sqrt\delta\), and
\(\sqrt\delta/s^6=\delta^{53/118}\to0\). Both terms in (QG32)
are \(\delta^{1/59}\). When \(\delta\) is not small, the uniform
moment bound absorbs the estimate into a larger constant. This
proves (QG4).

The entropy/concentration argument in ST23--ST24 used only the
actual FK merger order and bounded fixed source moments. These
are supplied here by (QG7)--(QG9). For fixed \(t_*>0\), it gives

\[
 \operatorname{Var}B_a(f)\le C\mathcal H_{a,f}(t_*)^{1/3}.
 \tag{QG33}
\]

At large entropy the same form follows by increasing \(C\), using
the uniform variance bound. At entropy zero it follows directly
from the truncated inequality ST23. Substitution proves the first
bound in (QG5).

Conversely, the zero-field fourth-moment identity and the GHS
fourth-cumulant sign give

\[
 0\le\operatorname{Var}B_a(f)
      \le\frac23\mathbb E D_a(f).
 \tag{QG34}
\]

The forward entropy bound ST19--ST20 is
\(\mathcal H_{a,f}(t_*)\le C\sqrt{\operatorname{Var}B_a(f)}\)
under the uniform source bounds. This proves the second inequality
in (QG5). Finally,

\[
 \max_Cm_{a,C}(f)^4\le D_a(f)
 \le\max_Cm_{a,C}(f)^2 B_a(f)\le B_a(f)^2,
 \tag{QG35}
\]

and (QG9) proves the largest-cluster equivalence claimed in Section 1.

## 8. One source controls every Schwartz source

There is an exact fixed-mesh propagation bound. Because \(f\) is
continuous, nonnegative and nonzero, there are a ball and a constant
\(c>0\) on which \(f\ge c\). Partition physical space into cubes
small enough to fit, with room to spare, inside that ball.
For every sufficiently small \(a\), choose one **lattice** translate
\(f_{ak_z}\) whose positive ball contains cube \(z\). The mesh
rounding error is smaller than the spare room.

For \(h\ge0\), set the coefficient \(w_z\) equal to \(c^{-1}\)
times its supremum on that cube. Then

\[
 h\le\sum_z w_z f_{ak_z},\qquad
 \sum_z w_z\le C_f\mathcal P(h).
 \tag{QG36}
\]

The final bound uses equivalence of the fixed-cube supremum sums.
Minkowski in the cluster \(\ell^4\) norm, followed by Minkowski
in \(L^4\) of the FK law, gives

\[
 \begin{split}
 [\mathbb E D_a(h)]^{1/4}
 &\le\sum_z w_z[\mathbb E D_a(f_{ak_z})]^{1/4}\\
 &=\left(\sum_z w_z\right)[\mathbb E D_a(f)]^{1/4}.
 \end{split}
\]

The equality is exact lattice translation invariance. Positive
truncation justifies the countable sum. Therefore

\[
 \boxed{
 \mathbb E D_a(h)
 \le C_f\mathcal P(h)^4\,\mathbb E D_a(f).}
 \tag{QG37}
\]

There is no additional mesh-phase error in this step. It applies
to \(|h|\) for every real Schwartz test, and more generally to
every source with finite \(\mathcal P\).

The previously proved signed Gaussian approximation ST32 now
yields, for a fixed finite real Schwartz family \(h_1,\ldots,h_k\),
its actual covariance matrix \(\Sigma_a\), and \(u\in\mathbb R^k\),

\[
 \boxed{
 \left|\mathbb E e^{i\sum_j u_jX_a(h_j)}
             -e^{-u^{\mathsf T}\Sigma_a u/2}\right|
 \le C_f\left(\sum_j|u_j|\mathcal P(h_j)\right)^4
       [\operatorname{Var}B_a(f)+a^2]^{1/59}.}
 \tag{QG38}
\]

The same right side with
\([\mathcal H_{a,f}(t_*)^{1/3}+a^2]^{1/59}\) is valid.
For example, apply ST32 to the single source
\(\sum_j u_jh_j\), with its positive absolute envelope, and then
use (QG37).

Consequently, if one source entropy vanishes along a mesh sequence,
every finite source family is asymptotically Gaussian with its own
actual covariance. Uniform Schwartz moments provide tightness in
the usual negative oscillator space. Along a subsequence on which
the field law converges, second moments converge as well, and
(QG38) identifies the whole limit as a Gaussian random
distribution. It does not identify or select the covariance.

In the other direction, a non-Gaussian field limit must retain an
entropy cost at **every** nonzero compact positive source. More
quantitatively, suppose some fixed \(h,t\) has a Gaussian
characteristic-function gap

\[
 \liminf_a
 \left|\mathbb E e^{itX_a(h)}
       -e^{-t^2\operatorname{Var}X_a(h)/2}\right|\ge d>0
 \tag{QG39}
\]

along the sequence under consideration. Equation (QG38) and (QG33)
imply, after adjusting fixed constants,

\[
 \boxed{
 \liminf_a\mathcal H_{a,f}(t_*)\ge c_{f,h,t,t_*,K}\,d^{177}>0.}
 \tag{QG40}
\]

A non-Gaussian subsequential field supplies such a witness \(h,t\).
The exponent \(177=3\cdot59\) is a consequence of the coarse
explicit bounds, not a proposed critical exponent.

## 9. Which normalizations are included

* **Original variance normalization:** \(c_a=(V_a^0)^{-1/2}\)
  satisfies (QG2) with \(K=1\). This family has variance one at
  \(f_0\), but its possible limits may still be Gaussian or
  non-Gaussian; (QG4) decides neither alternative by itself.
* **Pressure normalization:** \(c_a=b(a)=P^{-1}(a^3)\) satisfies
  (QG2) by the actual arbitrary-source pressure bound. No
  regular variation, pressure exponent, fixed amplitude, or
  pressure-variance lower bound is required. Equations
  (QG4)--(QG40) therefore apply directly to this unit's running
  normalization.
* **A proposed fixed pure power:** if the original field family
  at that normalization is tight, then (QG2) follows. Indeed
  \(E X_a(f_0)^4\le3(E X_a(f_0)^2)^2\), and Paley--Zygmund gives
  probability at least \(1/12\) above half the second-moment
  scale. An unbounded second-moment scale would contradict
  tightness of that scalar coordinate. This is also the
  law-only normalization observation recorded in session 7's
  FP-H.

Pressure regular variation with \(1<p<2\) still supplies the extra
subquadratic Laplace bound used in ER6 to rule out a **nonzero**
Gaussian pressure tangent. The new result does not manufacture
that missing scalar input. It does, however, make the spatial
part of that argument unconditional and quantitative, so it can
also be combined with finite pressure-growth records.

The equivalence between small entropy and small individual cluster
mass is stronger than the statement that entropy detects
conditional-covariance fluctuations. Its additional content is
spatial: a persistent source mass would have to cross a low-occupancy
mass gap somewhere among many translations, or survive in a large
spatial average. Equations (QG24) and (QG13) rule out those two
possibilities quantitatively.

The theorem supplies no convergence of scale ratios, positive
pressure variance, non-Gaussian witness, fixed amplitude, or
conformal covariance. In particular, Gaussian field convergence
alone is not used as a converse to entropy vanishing.

## 10. Sources and scope

* Session 7, [fixed-profile-field-limit.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/fixed-profile-field-limit.md),
  FP31, FP35, FP42--FP46 and FP-H, at the starting snapshot,
  blob a321d9e4c091b8ef2d1bf0f96cb050c45f1a044c: the original
  variance normalization, uniform Schwartz bounds and relative
  separated-source covariance decay. The inhomogeneous soft
  profile is not used here.
* M. Aizenman and H. Duminil-Copin,
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
  Proposition 5.1 and Theorem 5.6, read directly: MMS monotonicity
  and sliding-scale infrared regularity for nearest-neighbor
  ferromagnets in \(d>2\). Only their three-dimensional
  two-point scope is used; no four-dimensional Gaussian theorem
  is imported.
* [fk-source-entropy-tangents.md](fk-source-entropy-tangents.md),
  ST19--ST26 and ST30--ST34: the actual FK entropy bounds,
  fourth-moment balance, signed Gaussian approximation and
  largest-mass criterion. Their proofs require uniform source
  moments, verified for (QG2) in Section 2.
* [fk-entropy-spatial-rigidity.md](fk-entropy-spatial-rigidity.md),
  ER14--ER16: the source translation comparison, rederived in
  (QG17)--(QG19) uniformly over the translations needed here.
  Its compactness and deterministic-spectrum argument is
  replaced, rather than assumed, in Sections 4--7.

The smooth mass-gap selector, its FK variance estimate, the
translation-grid argument and the explicit power in (QG4) are
derived in full above. No new limit law, mixing rate for a
changing FK tilt, or unproved continuum cluster representation
is used.
