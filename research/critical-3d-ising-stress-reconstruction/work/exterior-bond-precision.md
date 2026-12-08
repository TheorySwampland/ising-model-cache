# Measuring the inverse magnetic covariance with two native Ising boundaries

Consider an actual nonzero [window-normalized magnetic tangent](../input/foundation.md).
Write its covariance multiplier as
\[
 c(k^2)=c_{\rm w}+\int_{[0,\infty)}\frac{d\eta(m)}{k^2+m^2},
 \qquad q(s)=1/c(s).
\]
All limits below are taken on its magnetic subsequence. No conformal hypothesis,
Gaussian hypothesis or pure power is needed for the two-source experiment.
The short-range input is conditional independence of two finite, disconnected
sets of sites given their exterior spins. It converts a continuum regression
error into a measurement of the original Gibbs conditional means at their two
separate boundaries. Its traceless second derivative distinguishes every
non-affine inverse covariance from a pure white or one-mass covariance. This
addresses the [short-range transport question](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/short-range-transport.zh.md).

## A native measurement at positive separation

Let \(U,V\) be two open balls with separated closures, \(D=U\cup V\) and
\(E=\mathbb R^3\setminus\overline D\). Let \(F_a,G_a\) be the original
normalized linear magnetic smears of \(f,g\) supported in \(U,V\).
Condition on the spins outside the two discretized balls, and call the
conditional means \(M_a,N_a\). Each mean is computable by the finite-volume
Gibbs sum with the spins on the adjacent one-site exterior layer of its
own ball held fixed. Since there is no bond from one ball to the other,
\[
       \langle M_aN_a\rangle=\langle F_aG_a\rangle .                   \tag{1}
\]
This identity involves all boundary spins of both balls. It holds at every
mesh for which the balls are bond-separated.

Exhaust the closed *linear* magnetic space of \(E\) by finite lists of smooth
compactly supported exterior tests, taking their projections in the measured
tangent covariance. Call the resulting predictors \(P_jF,P_jG\) and use
their fixed coefficients on the corresponding original smears
\(P_{j,a}F,P_{j,a}G\). For fixed \(j\), the latter depend only on the
exterior for all sufficiently small mesh. From (1) and the projection
property of conditional expectation,
\[
 \lim_{j\to\infty}\lim_{a\to0}
  \langle (M_a-P_{j,a}F)(N_a-P_{j,a}G)\rangle
   =\langle (1-P_E)F,(1-P_E)G\rangle =: S_D(f,g).                      \tag{2}
\]
For a Gaussian tangent \(P_EF=\mathbb E[F\mid X|_E]\), including arbitrary
measurable functions of the entire exterior continuum field. At fixed stage
(2) uses only ordinary magnetic moment convergence. This ordering of limits
avoids assuming that microscopic conditional laws converge when their
conditioning data are replaced by continuum measurements.

## The coupling left after exterior magnetic regression

The [reciprocal Stieltjes formula](null-set-magnetic-pin.md#an-inverse-to-the-measured-propagator)
gives \(q(s)=a_0+b_0s+\int_{(0,\infty)}s/(s+t)\,d\nu(t)\), with
\(\int(1+t)^{-1}d\nu(t)<\infty\). The off-diagonal kernel of the
precision \(Q=q(-\nabla^2)\) is \(-J(|x-y|)\), where
\[
          J(R)=\frac{1}{4\pi R}
             \int_{(0,\infty)}t\,e^{-\sqrt t R}\,d\nu(t).              \tag{3}
\]
The local constant and Laplacian terms have no off-diagonal kernel.
Formula (3) follows by testing \(s/(s+t)=1-t/(s+t)\) on separated
supports. All derivatives converge locally uniformly for \(R>0\).

Write \(Q_D\) for the form restriction of \(Q\) to energy-space
functions supported in \(\overline D\), and \(G_D=Q_D^{-1}\) on
\(L^2(D)\). Then \(S_D(f,g)=\langle f,G_Dg\rangle\). Indeed under
the covariance-to-potential isometry \(X(h)\mapsto Ch\), its target has
squared norm \(\int q(|k|^2)|\hat u(k)|^2\,dk/(2\pi)^3\). Orthogonality
to all exterior smears means exactly that the potential vanishes on \(E\).
The Riesz equation on this subspace gives the stated inverse. To see that
the inverse is bounded, the covariance restricted to any fixed bounded box
is bounded on \(L^2\), by local integrability of the nonnegative regular
kernel and the finite white contact. Duality gives
\(\|u\|_{L^2(D)}^2\le\|1_D C1_D\|\,\|u\|_Q^2\) on the supported
subspace, also by first testing against smooth functions on a slightly
larger box. In particular the inverse bound is uniform over smaller
balls in a fixed box.

For separated balls the supported subspace splits, as a vector space, into
the two supported spaces. One justification is to cut the supported
potential by smooth separators. In addition to the local terms the energy
form has jump part
\(\tfrac12\int J(|x-y|)|u(x)-u(y)|^2dx\,dy\). This follows from the
Yukawa resolvent formula first for a finite measure on a compact mass
interval and then by monotone limits of the forms.
\(\int (1\wedge |z|^2)J(|z|)dz<\infty\), since the Yukawa density of
total mass one at parameter \(t\) has second moment \(6/t\).
Smooth bounded cutoffs preserve this energy on compactly supported
\(L^2\) functions, including the gradient term if present. Consequently
the two-ball block form is
\[
          Q_D=\begin{pmatrix}Q_U&-K\\-K^*&Q_V\end{pmatrix},
          \qquad K(x,y)=J(|x-y|),\quad x\in U,\ y\in V.                \tag{4}
\]
This is a restriction of the whole-space precision. In the pure-power case
it is the restricted fractional Laplacian familiar from the
[fractional Gaussian field domain decomposition](https://arxiv.org/abs/1407.5598).

There is also a fixed-window consequence of (4). For any nonzero
nonnegative smooth source in each ball, \(S_D(f,g)>0\) if
\(\nu\ne0\), and it vanishes if \(\nu=0\). In fact the one-crossing
lower bound is
\[
 S_D(f,g)\ge \inf_{U\times V}J(|x-y|)
       \left(\int_U G_U f\right)\left(\int_V G_V g\right)>0
       \qquad(\nu\ne0).
\]
The one-ball inverse preserves positivity: replacing a real potential by
its absolute value decreases the energy and increases its pairing with
a nonnegative source in the variational problem. Its response to a
nonzero source cannot vanish. The operator
\(B=G_U^{1/2}K G_V^{1/2}\) is compact because the separated kernel is
bounded. The positive two-ball form implies \(\|B\|\le1\);
a unit singular vector, mapped on each side by the corresponding inverse
square root of the precision, would make a nonzero vector of zero two-ball
energy, contradicting coercivity. Thus \(\|B\|<1\) even for fixed large
balls. The inverse block series converges in the energy representation,
and every odd-crossing contribution in the original variables is
nonnegative by positivity preservation. The one-crossing contribution
proves the bound.

Consequently on any actual Ising tangent even one such zero reading
fixes all magnetic moments. Indeed \(\nu=0\) gives an affine precision,
hence at most one covariance mass. The [finite-mass rigidity
theorem](finite-spectrum-rigidity.md) proves Wick's law on this same
original subsequence. Its [native stress construction](native-contact-stress.md)
then gives the full one-insertion Ward contacts. In particular every
non-Gaussian actual tangent has a strictly positive reading in (2) for
*every* pair of nonzero nonnegative interior sources. This implication
uses no assumption about an endpoint power law.

## Shrinking the balls measures the kernel and its shear

Fix centers \(x_0,y_0\) at separation \(R>0\) and shrink both ball
radii to \(\epsilon\). In each ball take a smooth nonnegative radial
approximate identity of integral one, compactly supported within its
concentric half-ball. Write these as \(h_U,h_V\). They may independently
be replaced by fixed derivatives with respect to their centers. Use magnetic
sources \(f= (Qh_U)|_U\), \(g=(Qh_V)|_V\), zero off their respective
balls. They belong to \(L^2\) since \(q(s)\le C(1+s)\) at large \(s\).
Implement the restriction by smooth compact approximants inside each ball
at fixed \(\epsilon\), then take their \(L^2\) limits in (2). All
covariances involved are continuous in that norm at fixed ball. In (4)
these sources satisfy \(G_U f=h_U, G_Vg=h_V\) by the form identity.

With undifferentiated bumps the resulting native reading is
\[
                 \lim_{\epsilon\downarrow0} S_D(f,g)=J(R).             \tag{5}
\]
With derivatives in the centers the limit is the corresponding derivative
of \(J(|x_0-y_0|)\). Here the differentiations specify the input bumps;
the domains and the projection in each experiment are held fixed while
inserting these sources.

To prove (5), expand the two-ball inverse about its diagonal part. For
\(\epsilon<R/4\) sufficiently small, \(\|K\|\le C_R\epsilon^3\)
and the one-ball inverse norms are uniformly bounded, so the Neumann
series converges. Its one-crossing term is \(\langle h_U,K h_V\rangle\).
In a term with three crossings, the endpoint norms are
\(\|K^* h_U\|_2+\|K h_V\|_2\le C_R\epsilon^{3/2}\). This holds
also for differentiated bumps by integrating by parts on the smooth
separated kernel. The middle crossing costs \(O_R(\epsilon^3)\), so
all terms beyond the first sum to \(O_R(\epsilon^6)\) at any fixed
derivative orders. Convolution of the smooth separated kernel with the
two approximate identities now gives the asserted limits.

For separation along \(e_3\), use one first-derivative bump per ball in
the same direction and subtract the transverse \(e_1\) pair reading
from the longitudinal \(e_3\) pair reading. The result is
\[
      -\left[J''(R)-J'(R)/R\right]
       =-\frac1{4\pi}\int t e^{-\sqrt t R}
          \left(\frac tR+\frac{3\sqrt t}{R^2}+\frac3{R^3}\right)d\nu(t).   \tag{6}
\]
Thus zero in **one such traceless experiment at one positive distance**
forces \(\nu=0\). Its magnetic covariance is then pure white, or a single
Yukawa pole, including Coulomb, up to normalization. In particular, if
at a fixed separation the longitudinal and transverse microscopic
boundary-mean errors are both negligible for these tests, the same
classification follows. This applies to the covariance of a non-Gaussian
tangent as well when the errors use linear exterior regression.
Knowing (5) at all separations determines the full nonlocal precision
measure by uniqueness of the Laplace transform.

## The Gaussian endpoint and an even magnetic experiment

If \(C(x)=A|x|^{-p}\) with \(1<p<3\) and no white contact, set
\(s=(3-p)/2\), \(q_0=3+2s=6-p\) and
\(a_p=A2^{3-p}\pi^{3/2}\Gamma((3-p)/2)/\Gamma(p/2)\) for forward
transform \(e^{-ik\cdot x}\). Then
\[
 J(R)=\gamma R^{-q_0},\qquad
 \gamma=\frac{4^s\Gamma(3/2+s)}{a_p\pi^{3/2}|\Gamma(-s)|}.
\]
For example the coefficient follows by integrating the heat kernel in
\(a_p^{-1}s\int_0^\infty (1-e^{t\nabla^2})t^{-1-s}dt/\Gamma(1-s)\).
The shear difference (6) is \(-\gamma q_0(q_0+2) R^{-q_0-2}\).
At the pure-power endpoint \(p=3/2\) the power is \(R^{-13/2}\).

There is also a native *even* shear observable in the Gaussian case. On
each ball use both transverse first-derivative tests, in directions 1 and 2.
Subtract their exterior magnetic predictors before multiplying and center
the product by its continuum mean. Measure its native conditional mean
given the exterior spins. It can be evaluated by one finite-volume Gibbs
sum using the adjacent boundary and the two exterior predictor values.
For a fixed finite predictor list the two conditional products still
factor between balls as in (1); moments through order four pass to the
tangent. On exhausting the list the residual Gaussian variables are
jointly independent of the entire exterior continuum field. Their
centered shear product therefore has zero projection on every continuum
exterior observation, including nonlinear observations. The same
orthogonality of the native conditional means holds in the iterated
limit against bounded continuous exterior cylinder observations, by
the conditional identity; bounded cylinders generate the limiting
exterior field. This statement concerns cross readings, without assuming
a strong native limit of the boundary functions.

By Wick contraction the cross reading of these two native conditional
means tends, after shrinking the balls, to
\[
                         [J'(R)/R]^2 .                                  \tag{7}
\]
Indeed (5) gives a transverse covariance matrix
\(-[J'(R)/R]I_2\), so precisely one of the two crossed contractions
survives. For \(p=3/2\), (7) is \((9\gamma/2)^2R^{-13}\). All these
experiments take the mesh limit before the balls shrink; their individual
variances may grow. The norm needed to turn a transported boundary shear
into a finite, dimension-three stress remains open. The exponent
\(p_*\) defined by a lattice liminf alone gives neither a pure-power
covariance nor Gaussian magnetic moments.

## Positive density of scales at the lattice endpoint

The nearest-neighbor [plane-deletion bound, Eq. (1)](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)
sharpens the fixed-window test on the actual model. In the critical free
state it gives, for the box susceptibility \(\chi_W\),
\(\chi_w/\chi_W\le C(w/W)^{1+\delta}\) for \(1\le w\le W\) and some
\(\delta>0\). Only this first bound of that manuscript is needed. For a
nonzero smooth radially decreasing window \(\varphi\ge0\), positive on a
neighborhood of zero and compactly supported, set
\[
       V_W=\operatorname{Var}\left(\sum_z\varphi(z/W)\sigma_z\right).
\]
Then \(V_W\asymp W^3\chi_W\). This follows by counting translates in
the window and using fixed-ratio comparability of \(\chi\), which itself
follows from the axial two-point comparison and monotonicity; for the
lower bound use pairs in the strictly positive part of the window.
For example one can choose \(\varphi\) equal to one on a ball containing
\([-2,2]^3\). Consequently on every actual tangent \(X\),
\[
 \operatorname{Var}X(\varphi(\cdot/L))/
       \operatorname{Var}X(\varphi) \ge c L^{4+\delta},\qquad L\ge1.
\]
Indeed take the mesh limit at each fixed \(L\) in \(V_{LW}/V_W\).
A white covariance or a single strictly massive pole gives only
\(O(L^3)\) by integrability. Thus the *only* zero of the positive
two-ball reading among actual nearest-neighbor tangents is the Coulomb
Gaussian law. This conclusion uses the stated plane-deletion bound
in addition to the algebraic classification after (4).

Assume now \(p_*>1\), including the candidate endpoint. There is a set
of positive **lower density in dyadic indices** with the following
property. On every magnetic tangent taken along its scales, the same
two prescribed nonzero nonnegative interior smears in the same two
disjoint balls have \(S_D(f,g)\ge s_0>0\). In particular the lower
bound survives exhaustion of *all* exterior linear magnetic predictors.
For a Gaussian tangent it survives inclusion of the entire exterior
magnetic sigma-field. Neither a power form nor Gaussianity is assumed
to select the scales.

To see this, fix \(1<q<p_*\). The axial liminf and the lattice
two-point comparison give \(V_W\le C_q W^{6-q}\) (choose \(q<3\)).
Write \(d_j=\log_2(V_{2^{j+1}}/V_{2^j})\ge0\) by monotonicity of
the window weights and nonnegativity of correlations. For
\(0<\zeta<q-1\) put \(I=\{j:d_j\le5-\zeta\}\).
Telescoping the upper bound gives
\[
 \liminf_{n\to\infty}\frac{|I\cap[0,n)|}{n}
       \ge 1-\frac{6-q}{5-\zeta}>0 .
\]
Every limiting tangent along \(I\) has a doubled-window variance ratio
at most \(2^{5-\zeta}\). The Coulomb ratio equals \(2^5\).
The family of such limits is compact by magnetic subsequential
compactness and is disjoint from the Coulomb law. Changing from the
prescribed reference window to \(\varphi\) in this ratio does not change
the subsequence or the normalization of any conditional-mean measurement.

For clarity the lower bound on this compact family is uniform *after*
the infinite regression in (2). Nonzero window normalization bounds
\(c(1)\) above and away from zero, since
\[
 c(1)\min(1,1/s)\le c(s)\le c(1)\max(1,1/s).
\]
The same bounds hold uniformly for any fixed ordinary normalization
window by Fourier integration (a sharp box also lies in the covariance
norm). Weak limits of the magnetic covariances therefore give
pointwise convergence of \(c(s)\) for \(s>0\): compactify squared
mass \(t\) to \([0,\infty]\), weight its measure by \((1+t)^{-1}\)
and put the white contact at infinity. Weak compactness of these finite
measures and uniqueness of their Stieltjes multiplier give the claim
(the uniform Fourier majorant also identifies each limit on test
functions). The inverse measures
\(a_0\delta_0+b_0\delta_\infty+(1+t)^{-1}d\nu(t)\) likewise have
bounded mass \(q(1)\) and are uniquely determined by integrating
\(s(1+t)/(s+t)\). The integrand of (3) against this last finite measure
extends continuously to zero at both endpoints. Thus \(J(r)\) is
continuous on the tangent family at every fixed \(r>0\).
Its minimum at the maximum distance between the two balls is positive,
since zero would give an affine precision and hence the excluded
Coulomb law. Finally \(\int_U G_U f\) has a uniform positive lower
bound: test the variational inverse on a fixed smooth nonnegative bump
\(v\) with \(\langle f,v\rangle>0\). Its precision energy is bounded by
a constant times \(\|v\|_{H^1}^2\), and
\(\|f\|_\infty\int G_U f\ge\langle f,G_U f\rangle
\ge\langle f,v\rangle^2/\|v\|_Q^2\).
Apply this on both balls in the one-crossing lower bound.
The density assertion refers to limits along the selected dyadic scales,
with the regression limits in the order in (2); no uniform convergence
in the number of microscopic predictor coefficients is used.
