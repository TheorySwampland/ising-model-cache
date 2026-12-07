# Which local data fix the collision tensor on a general magnetic tangent?

Keep the magnetic field and the window normalization of the [foundation](../input/foundation.md). On **every** convergent magnetic subsequence its two-point law has a contact coefficient \(w\ge 0\) and a regular Yukawa measure \(\eta\) satisfying
\[
 K(r)=\int Y_m(r)\,d\eta(m),\qquad Y_m(r)=e^{-mr}/(4\pi r),\qquad
 \int(1+m^2)^{-1}d\eta(m)<\infty .
\]
See the [general spectral representation](analytic-mass-ward.md). We determine the collision of the canonical mass-diagonal two-source tensor under exactly this bulk mass bound. This gives a candidate test in the measured two-point sector. Its original-spin identification in separated laboratories keeps the hypotheses of [the two-ball construction](two-ball-flux.md).

Take the shrinking smooth real probes \(f_\epsilon,g_\epsilon\) and their product of integrals \(J\) as in [the finite collision theorem](fused-yukawa-tensor.md), centered at \(c\). Write \(D_\epsilon\) for the regular same-mass tensor. The white contribution to a pair Ward reading is exactly
\[
 w\int v\cdot(f_\epsilon\nabla g_\epsilon+g_\epsilon\nabla f_\epsilon)
 =-w\int (\operatorname{div}v)f_\epsilon g_\epsilon .
\]
Thus the known tensor \(-wI f_\epsilon g_\epsilon\) can be accounted for explicitly at each radius, including on overlapping profiles. The statements below concern the remaining \(D_\epsilon\).

## A finite prescription using the second derivatives of the mask

Fix a compact radial bump \(\chi\) equal to one near \(c\). Let \(U_m\) be the positive radial potential of the coincident kernel, centered at \(c\), from [the finite collision formula](fused-yukawa-tensor.md). Define
\[
 U^\chi(\varphi)=\int d\eta(m)\int U_m(x-c)\,[\varphi(x)-\varphi(c)\chi(x)]\,dx,
 \qquad S^\chi_{ij}=(\partial_i\partial_j-\delta_{ij}\Delta)U^\chi .
 \tag{1}
\]
In this formula \(U_m(y)\) uses distance \(|y|\). Its bound \(U_m(y)\le C |y|^{-2}e^{-m|y|}\) makes the subtracted integrals absolutely convergent. On each compact support the integral at fixed mass costs at most \(C/(1+m^2)\), using the first-order zero of the bracket. Changing the bump changes \(U^\chi\) by a finite multiple of \(\delta_c\). In particular (1) gives a symmetric divergence-free distribution on every tangent.

For a compact smooth symmetric test \(h\) write its incompatibility at the center as
\[
 E_{ij}(h)=\varepsilon_{ikl}\varepsilon_{jmn}\partial_k\partial_m h_{ln}(c).
\]
Define the six-dimensional linear family
\[
 Q_E(x)=\tfrac12 |x-c|^2\chi(x)\big[\tfrac12 (\operatorname{tr}E)I-E\big].
\]
Then \(E(Q_E)=E\), by contraction of the alternating symbols. There is a compact velocity \(v\) whose symmetric gradient agrees with \(h-Q_{E(h)}\) through degree two at \(c\). To see this, constants and linear symmetric jets are symmetric gradients of linear and quadratic velocities by the explicit formula in the finite collision theorem. On homogeneous quadratic symmetric masks there are 36 coefficients. Cubic homogeneous vector fields have dimension 30 and inject into these masks, since the kernel of symmetric gradient consists of rigid motions. Their gradients have zero incompatibility by commuting derivatives. The right inverse \(Q_E\) gives the complementary six dimensions. A cutoff equal to one around the center turns the resulting polynomial velocity into the stated \(v\).

At each radius read the true regular pair force \(G_\epsilon(v)=D_\epsilon(e(v))\) and the six numbers comprising the linear functional
\[
 C_\epsilon(E)=D_\epsilon(Q_E)-J S^\chi(Q_E).
\]
Then the full finite answer for **all** compact smooth masks is
\[
 D_\epsilon(h)-G_\epsilon(v)-C_\epsilon(E(h))
       \longrightarrow J S^\chi(h).                                    \tag{2}
\]
The coefficients \(C_\epsilon\) can be evaluated from the measured covariance and the two profiles. For radial probes they reduce to one number multiplying \(\operatorname{tr}E\), by rotations. No positivity, centering of the reference profiles, or gap between them is required. In the plane-integrable case the [first-jet subtraction alone](fused-yukawa-tensor.md) already determines a finite answer, with the unsubtracted locally integrable potential. Equation (2) describes the additional freedom when only the bulk bound is given.

## Estimate at the collision

The absolute masswise estimate for the original two-pole tensor is \(C(1+md)e^{-md}/d\) integrated in the insertion position, at pole distance \(d>0\). For each fixed \(\epsilon\), averaging this in the two compact smooth probes costs \(C_{f,g}\epsilon^{-1}(1+m\epsilon)^{-2}\). Both the smeared tensor and its Ward force are therefore well-defined under the bulk mass bound. The Ward identity follows first for individual distinct poles, then by this bound for tensor tests and the same bound for \(|\nabla Y_m(p-q)|\,|v(p)-v(q)|\) on the force side.

Put \(k=h-Q_{E(h)}-e(v)\). It vanishes to order three at \(c\). On the ball of radius \(2L\epsilon\) containing both supports with a factor-two margin, the absolute reading of \(k\) at one mass costs at most \(C\epsilon^2/(1+m\epsilon)^2\), dominated by \(C/(1+m^2)\) and tending to zero at fixed mass. Between \(2L\epsilon\) and \(\delta\le1\) the cost is bounded by
\[
 C\int_0^\delta r(1+mr)^2e^{-mr}\,dr\le C'/(1+m^2).
\]
This bound tends to zero at fixed mass as \(\delta\downarrow0\). Away from this ball the smeared tensor converges uniformly on compact sets to \(J\int D^m(x;c,c)d\eta(m)\) by exponential mass damping. For \(k\) the latter gives \(J S^\chi(k)\): at fixed mass integrate the second derivatives of \(U_m\) by parts outside radius \(s\), with boundary terms vanishing as \(s\downarrow0\); all second derivatives of \(k\) vanish at \(c\), so the subtraction in (1) disappears. The same bounds allow the mass integration. Finally \(S^\chi(e(v))=0\), proving (2). Any two divergence-free extensions agreeing on these order-three remainders differ by a linear functional of \(E(h)\) alone, because strain realizes the other jets. This counts the ambiguity in the space of such extensions, without asserting six divergent coefficients for a given tangent.

## A sharp test of the plane-integrability threshold

Take identical normalized nonnegative smooth probes and the nonnegative trace mask \(h(x)=|x-c|^2\chi(x)I\) with \(\chi\ge0\). Both its constant and its linear jet vanish. With \(u=Y_m*f_\epsilon\), the negative trace of the smeared kernel is \(|\nabla u|^2+3m^2u^2\) at each mass. Fatou's lemma on the positive product measure in \(m,x\), off \(x=c\), yields
\[
 \liminf_{\epsilon\downarrow0}[-D_\epsilon(h)]\ \ge \int d\eta(m)\int |x-c|^2\chi(x)
       \big(|\nabla Y_m(x-c)|^2+3m^2 Y_m(x-c)^2\big)dx .
\]
For sufficiently large \(m\), integration over \(1/m<|x-c|<2/m\) alone costs at least \(c_0/m\) with \(c_0>0\). Thus if \(\int (1+m)^{-1}d\eta=\infty\), this regular pair reading tends to negative infinity on a mask invisible to the constant and linear Ward subtractions. Conversely that mass integral being finite guarantees the first-jet prescription converges for **every** smooth pair and mask by the finite collision theorem. This is an if-and-only-if criterion for that prescription on the regular kernel. The original model supplies at least one tangent on the finite side. Whether it realizes the divergent side remains open.
