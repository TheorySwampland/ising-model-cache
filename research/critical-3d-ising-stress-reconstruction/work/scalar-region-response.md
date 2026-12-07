# Longitudinal and screened scalar corrections of the native regional force

Use the critical nearest-neighbor state and window normalization of the [foundation](../input/foundation.md). Write \(g_F\) for the measured native force density against a finite word \(F\) of unchanged smooth volume magnetizations, with Ward sign \(T_F(e(v))=\int g_F\cdot v\), and \(e(v)_{ij}=(\partial_i v_j+\partial_j v_i)/2\). The [one-site force](time-analytic-force.md) gives this density on every magnetically convergent sequence, with the compact-uniform mixed bound even for overlapping sources. Two obstructions concern choices of a **scalar potential** for the missing Ward response. The first forces linear growth for a longitudinal potential. The second excludes any finite signed sum of the screened representatives below in a fixed magnetic reflected norm, even though each representative has the correct divergence and its scalar has exponential spatial decay for every fixed source word. The tests requiring a genuine inter-source force use the actual nonzero regular covariance, in particular on the selected contact-free tangent. They require no Gaussian approximation.

## What the longitudinal integral owes on each line

Take the [horizontal decomposition](horizontal-ward.md) \(v=D e(v)+B(n\cdot v)\), with \(n=(s^2,s,1)\) and \(z\) the third coordinate. On the one-site-force tensor the residual scalar is \(\Lambda_F=B^*g_F\), and \(B(n\cdot R)=R\) on rigid motions. Consider the proposed equation \(\partial_z^2 S_F=\Lambda_F\). For \(\chi\in C_c^\infty(\mathbb R^2)\) write \(S_\chi\) for its transverse pairing. Since \(g_F\) is compactly supported, \(S_\chi\) must be affine on both exterior half-lines as a distribution. Its right slope minus its left slope is
\[
                  \Lambda_F(\chi)=\int g_F\cdot B\chi.
\]
Here and below noncompact tests in \(z\) can first be cut off identically one on a neighborhood of the residual support. Boundedness on both tails requires this line marginal to vanish for every \(\chi\). Decay to zero on both tails also requires \(\Lambda_F(z\chi)=0\), by a second integration. Conversely these two transverse-distribution moment conditions imply that the retarded double integral of a compact residual has no exterior tail on either side.

Both conditions are meaningful at fixed, smooth, separated bulk probes. Put nonnegative small bumps \(f,g\) at separate transverse locations and different heights. Take \(\chi=1\) near the transverse projection of \(f\) and zero near that of \(g\). Then \(B\chi=e_z\) near \(f\) and zero near \(g\). The slope jump is exactly
\[
      \iint f(p)g(q)\,\partial_{p_z}K(p-q)\,dp\,dq\ne0 ,
\]
by the strict radial decrease of a nonzero Yukawa covariance and the height gap. Any homogeneous solution changes both slopes by the same amount. This rules out bounded translates of the potential on at least one exterior half-cylinder for this word. To formulate a covariant variant, take the left inverse for \(B,D\) using *centered* jets of \(n(x+y)\cdot(a+\omega\times y)\) at \(y=0\), with the positive Gram left inverse on the six rigid coefficients. Its coefficients depend only on \(s\); injectivity follows from the same global cubic identity. A \(z\)-translation covariant scalar with finite reflected vacuum bounds in both time orientations would have bounded exterior readings by native reflection Schwarz and magnetic translation contractions. It cannot supply this potential.

The effect persists if the original tensor includes the finite-degree [chamber transport](chamber-strain-transport.md). In (5) of the horizontal construction replace the pairing by \(r_F(B\chi)=G_F(B\chi)-A_F(e(B\chi))\). Take the chosen two chamber exterior paths polygonal. Put the first bump strictly inside its ball with transverse projection off the finitely many projected path segments and choose its small cutoff \(\chi\) disjoint from those segments and the second bump. The force entering the chamber interior Taylor formula is supported in the two bumps; all derivatives of the strain are zero there. The exterior path mask jets also vanish. Hence \(A_F(e(B\chi))=0\), with exactly the same nonzero marginal as before. On this calibration the residual has compact support in the bumps and the paths. This example preserves the native *whole-chamber* translation and rotation charges while still forcing a longitudinal slope in a strictly smaller transverse column.

## A first-order native tensor with a screened scalar equation

Fix any \(\mu>0\) in physical inverse-length units. Put \(n_i(x)=e^{\mu x_i}\), \(b=n\cdot v\). Arbitrarily varying smooth velocities tangent to the level surfaces of \(\sum_i e^{\mu x_i}\) have \(b=0\). Define
\[
 (B_\mu b)_j=\mu^{-2}e^{-\mu x_j}\partial_j^2 b,\qquad
 (D_\mu h)_j=-2\mu^{-1}h_{jj}
 -\mu^{-2}\sum_i e^{\mu(x_i-x_j)}
                   (2\partial_j h_{ij}-\partial_i h_{jj}).
\]
There is no sum on a repeated \(j\) in these definitions. Twice differentiating \(n\cdot v\) in direction \(j\), and substituting \(\partial_j^2v_i=2\partial_j h_{ji}-\partial_i h_{jj}\) for a strain, gives
\[
                   v=D_\mu e(v)+B_\mu b .                                  \tag{1}
\]
In particular \(B_\mu(n\cdot R)=R\) for all rigid motions. The tensor \(T^0_{\mu,a}(h)=G_a(D_{\mu,a}h)\) obtained by centered first differences uses a fixed number of lattice layers. Its mixed limiting distribution has order at most **one** in its mask on each compact for all three-dimensional magnetic words on every magnetic tangent. It gives the unit contact on the two arbitrary pointwise tangent velocity components. The insertion argument and the optional [retuning of a chamber tensor](horizontal-ward.md#keeping-the-regional-flux) use only smooth coefficients and the native force bound. Consequently the same two components may also be adjoined to the independent rigid motions of disjoint chambers under the conditions of that construction.

Order one is needed for reconstruction by a differential operation on just this force. At a point with covector \(n\), choose \(u\ne0\) perpendicular to both \(n\) and \((n\cdot\nabla)n\). The vector \(w_i=\partial_i n\cdot u\) is perpendicular to \(n\), so there is a skew matrix \(A\) with \(An=w\). The affine jet \(v(x)=u,\ \nabla v(x)=A\), in the column-valued convention, obeys both \(n\cdot v=0\) and its differentiated constraint at that point. Project the affine vector field pointwise onto \(\ker n\) and cut off nearby: the value and first jet are unaltered. Its strain vanishes at the point. Concentrate one smooth positive source near this point and a second near a remote point in direction \(u\) outside the velocity support. The unit Ward value tends to a nonzero relative force as the bumps narrow, whereas \(G_F(D_0e(v))\) tends to zero for every smooth order-zero matrix multiplier \(D_0\). This requires only the nonzero regular two-point kernel. It concerns the primitive built from the force alone.

A scalar equation with an isotropic massive inverse is available for (1):
\[
 (\Delta-\mu^2)(n\cdot v)=C_\mu(e(v)),\qquad
 C_\mu(h)=\sum_i e^{\mu x_i}
       \left(2\sum_k\partial_k h_{ki}-\partial_i\operatorname{tr}h+2\mu h_{ii}\right).
\]
The derivatives of the coefficients have been retained. For the force-only starting tensor set \(\Lambda_F=B_\mu^*g_F\). The unique tempered solution in its insertion variable is
\[
 S_F=-Y_\mu*\Lambda_F=-\mu^{-2}\sum_j (\partial_j^2Y_\mu)*
                (e^{-\mu y_j} g_{F,j}(y)),\qquad
 Y_\mu(x)=\frac{e^{-\mu|x|}}{4\pi|x|}.
                                                                        \tag{2}
\]
The inverse Fourier multiplier has no real pole. For fixed compactly smeared magnetic inputs, (2) is exponentially decaying up to powers at spatial infinity. The resulting mixed distributions \(T^{(\mu)}_F(h)=G_F(D_\mu h)+S_F(C_\mu h)\) have the full strain pairing by (1), including for coincident smooth magnetic inputs. This is a continuum response prescription. The exponentials in the mask operators are smooth on tensor compacts; the statement about exponential tails concerns \(S_F\) itself for a fixed compact word.

## Positive-time translations exclude the screened tensor in a reflected norm

Take a radial nonnegative magnetic bump and a disjoint concentric radial shell in the selected nonzero contact-free tangent. For their centered product \(F\), the true force is \(g_F=\nabla h_0\) with \(h_0\) smooth compact radial and
\[
 m_0=\int h_0=-\tfrac13\iint f(p)g(q)|p-q|K'(|p-q|)\,dp\,dq>0.
\]
The magnetic OS vectors of the translated word have scalar spectral weights on the Lorentz mass shells, with shell measure proportional to \(d^2k/E\) and positive-time damping. Clustering removes the origin. These facts and their derivation from the radial exterior autocorrelation of this actual magnetic pair are in [the reflected radial pair](coulomb-vacuum-obstruction.md#a-measured-magnetic-state-with-no-massless-spectral-projection). Use time along the third lattice axis. Keep a compact tensor mask fixed and translate the entire magnetic word by \(\xi=(x_1,x_2,t)\) to its opposite side. At sufficiently large positive \(t\) every transverse translate is certainly outside the mask. The local piece of \(T^{(\mu)}\) is then zero.

After changing \(y\) back to the fixed magnetic coordinates, each of the three terms from (2), paired with \(C_\mu(h)\), is \(e^{-\mu\xi_j}\) times an ordinary solution of \((\Delta_\xi-\mu^2)u=0\) for all transverse positions and all sufficiently large \(t\). This uses only the strict separation, so the interior delta derivatives of \(\partial_j^2Y_\mu\) do not enter. Conjugating the differential equation shows that the entire mixed reading is annihilated on this half-space by
\[
                    \prod_{j=1}^3 (\Delta_\xi+2\mu\partial_{\xi_j}).
                                                                         \tag{3}
\]
For a finite vacuum vector of a tensor mask, its translated pair reading is a Laplace–Fourier transform on the forward cone. The cross measure is absolutely continuous with respect to the spectral measure of the translated magnetic pair. Equation (3) imposes support on the zero set of
\[
 (\lambda+2i\mu k_1)(\lambda+2i\mu k_2)(\lambda-2\mu E),
              \qquad \lambda=E^2-|k|^2 .
\]
Signs of both spatial Fourier variables can be reversed. The support statement follows by extra positive-time damping, time analytic continuation and Fourier uniqueness. At each fixed positive invariant mass the transverse factors have no zero, and the last factor vanishes only on at most a circle of spatial momenta. On the massless shell only two lines and the origin could remain (in fact this centered word already has no massless projection). The zero set has zero measure on every nontrivial shell. The alleged cross measure is therefore zero, and the reading would vanish on the entire half-space. This argument uses the ordinary magnetic OS cone and the spectrum of the **probe**, without translation or Lorentz covariance of the candidate tensor.

To see nonvanishing, take the fixed trace mask \(h=I\phi\) with \(\phi\ge0\) smooth and nonzero. Orient a ray \(\xi=Rd\) with \(d\) a unit vector close to \(-e_1\) but with positive third component, \(-1<d_1<d_2,d_3\). For \(R\to\infty\) the first term of (2) dominates the other two exponentially. Up to the common nonzero normalization and sign, its leading coefficient at order \(R^{-1}e^{-\mu R(1+d_1)}\) is
\[
 d_1^2\left(\int e^{\mu d\cdot x}C_\mu(I\phi)(x)\,dx\right)
       \left(\int e^{-\mu(e_1+d)\cdot y}\partial_1h_0(y)\,dy\right).
\]
This follows from the uniform far-field expansion of \(\partial_1^2Y_\mu(x-Rd-y)\) on the two compact supports. Integration by parts gives the first integral as \(\mu\sum_i(3+d_i)\int e^{\mu(d+e_i)\cdot x}\phi(x)\,dx>0\). The second is \(\mu(1+d_1)\int e^{-\mu(e_1+d)\cdot y}h_0(y)\,dy\), strictly positive when \(d\) is sufficiently close to \(-e_1\) since \(m_0>0\). The fixed mask can be placed strictly on its side of the mirror and all sufficiently distant translates on the opposite side. This proves the contradiction.

For any finite set of distinct positive \(\mu\)'s and nonzero real coefficients, apply the product of (3) over the set. The finite union of shell-null sets is still null. Choose the above ray close enough to \(-e_1\) for all the screens; the slowest exponential comes from the smallest \(\mu\) and its first channel alone. Thus the same obstruction applies to every finite **signed** combination, including all combinations with coefficients summing to one that retain the full unit Ward contacts. Any native interpolants realizing these tested translated-word readings have divergent reflected vacuum norm on the fixed trace mask: a bounded subsequence would provide the excluded functional by native reflection Schwarz, convergence of the finite magnetic Gram matrices and Riesz representation. This rules out these particular scalar inverses in the bounded-reflection construction, while leaving the weak one-insertion route, other scalar completions of regional representatives and more general open-response improvements undecided.

There are actual shrinking spin tensors to which this last exclusion applies on the selected interacting branch. Use the [local magnetic-word interpolation](local-magnetic-word.md) with its countable support-controlled dense profile tuples. Its finite-rank theorem allows any finite centered even table in a small patch. For each finite word define that table using the smooth tensor-position regularization of (2) and the displayed force term at finite quadrature nodes; then remove the regularization by the same slow mesh diagonal. For a fixed smooth word the native force limit is smooth and compact, (2) is smooth after convolution, and every such table and mask quadrature has finite cost. Thus the resulting point-local native tensor realizes this very screened prescription on the dense algebra, including repetitions. A bounded reflected subsequence would extend its vacuum functional to the radial pair and its translates by smooth approximation on the buffered side: use the support-controlled dense basis, continuity of the two-slot target on compact smooth probe families, and convergence of the magnetic reflected Gram norm. The preceding contradiction then forces divergence for these ordinary spin tensors as well. These interpolants do not supply uniform control on all unrestricted magnetic masks.

## Even a continuous signed mixture of bounded screening masses fails

Let \(d\theta(\mu)\) be **any nonzero finite signed measure** supported in \([m,M]\subset(0,\infty)\), and integrate the above response prescriptions on this interval. Mass one retains the unit Ward divergence. Uniform estimates on fixed compacts and words follow directly from (2) for \(m\le\mu\le M\); the dense-source realizations apply to the integrated tables as well. Finite-order polynomial annihilation in (3) is no longer available. The positive-energy requirement on the radial magnetic word still excludes a finite reflected norm on the same trace mask.

Take the spatial Fourier transform \(e^{-ik\cdot w}\) in its transverse shift. At all sufficiently large positive time \(t\) the three terms of the transformed response have time factors \(e^{-tE_j}\), with
\[
 E_1=\sqrt{|k|^2-2i\mu k_1},\qquad
 E_2=\sqrt{|k|^2-2i\mu k_2},\qquad
 E_3=\mu+\sqrt{|k|^2+\mu^2}
\]
and square roots of positive real part. For a transverse channel this is the ordinary Yukawa transform evaluated at \(k-i\mu e_j\), since the magnetic center translation supplies \(e^{-\mu w_j}\). To justify the boundary shift, first use \(k-i(\mu-\epsilon)e_j\). The original tilted differentiated kernel converges as a tempered distribution: \(t\) is beyond both compact supports, and on the growing side of the tilt \(e^{\mu |w_j|}\) is canceled up to a compact-offset constant by the Yukawa radial exponential. The transformed formula converges smoothly on compact subsets of \(k_1>0,k_2<0\), uniformly on the compact screening interval. The time channel has an ordinary real exponential.

For specificity the first amplitude, up to a common nonzero constant, is
\[
 A_1(\mu,k)=\frac{(k_1-i\mu)^2}{2\mu^2 E_1}
 \left[\int C_\mu(I\phi)(x)
   e^{-ik\cdot x_\perp-\mu x_1+E_1 x_3}\,dx\right]
 \left[\int \partial_1 h_0(y)
   e^{ik\cdot y_\perp-E_1 y_3}\,dy\right].
\]
The shift of the compact source coordinates cancels their factor \(e^{-\mu y_1}\). The second bracket is \(-ik_1\) times an integral tending to \(m_0>0\) as \(k\to0\). The first tends to \(\int C_\mu(I\phi)e^{-\mu x_1}=\mu\sum_i(3-\delta_{i1})\int e^{\mu(x_i-x_1)}\phi>0\). The latter is bounded away from zero uniformly on \([m,M]\), and both convergences are uniform there since \(E_1\to0\) uniformly. Thus \(A_1\ne0\) for **every** screening mass at all sufficiently small \(k\) in this open quadrant.

To compare with a putative magnetic vector, reserve a fixed time buffer \(t_0>0\) large enough for the preceding formulas. Its translated cross measure is absolutely continuous with respect to the magnetic scalar shell mixture; its projection to transverse momentum is therefore absolutely continuous with respect to \(d^2k\). More precisely disintegrate the finite, buffered cross measure as \(d^2k\,d\kappa_k(E)\), using its total variation and the same spectral Schwarz domination. For almost every \(k\) in the quadrant its time transforms agree with the displayed sum of three transforms for all positive time increments. First use distributional Fourier equality at countably many rational increments and then continuity. Laplace transforming in the additional real time with parameter \(z>0\) yields
\[
 \int \frac{d\kappa_k(E)}{z+E}
   =\sum_{j=1}^3\int \frac{A_j(\mu,k)e^{-t_0 E_j(\mu,k)}}{z+E_j(\mu,k)}
                    \,d\theta(\mu).
\]
At fixed such \(k\), the negative energies of the first and second terms run on two disjoint simple compact arcs, in opposite nonreal half-planes, each a positive distance from the negative real axis. The third term and the left side have only real spectral support. The complement of the cut negative real half-line and the two arcs is connected (the arcs have disjoint free endpoints and may each be detoured around). The identity theorem extends equality throughout this complement. Locally near the first arc the difference of the Cauchy transforms is locally integrable, by local integrability of \(1/z\) against area and Fubini. It is zero almost everywhere since the arc has zero area. Its distributional \(\partial_{\bar z}\) thus shows that the measure on that arc vanishes, by \(\partial_{\bar z}(1/z)=\pi\delta_0\). The map \(\mu\mapsto-E_1(\mu,k)\) is injective and its amplitude never vanishes on the interval for the small momenta above. Hence \(\theta=0\), a contradiction. The exclusion applies to compact continuous spectra of screening parameters as well as discrete ones. Screenings extending down to zero or to arbitrarily large masses are outside this argument.
