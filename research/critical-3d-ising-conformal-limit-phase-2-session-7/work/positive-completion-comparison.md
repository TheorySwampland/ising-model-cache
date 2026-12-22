# A magnetic coupling and entropy comparison for positive completions

**Ninth-batch continuation.** [conditional-completion-transport.md](conditional-completion-transport.md) now carries the entropy window to the exact physical completion at fixed hardness. The conditional source identity cancels \(\Delta(s,0)\), pays the full mean displacement in its oscillation norm, and retains every conditional cumulant. Thus the physical finite comparison costs \(\epsilon\sqrt{V_{g,D}(\mathbf1)}\), with \(\epsilon=(A/g)^N\), and the full-field theorem needs \(n^{5/2}\epsilon\to0\) without an added hardening limit. The finite pressure-root improvement and the separate one-sided infinite threshold theorem are linked there.

**Eighth-batch continuation.** [uniform-quadrature-completion.md](uniform-quadrature-completion.md) makes the complete-action error \(C(A/g)^N\) with constants and threshold independent of \(N\). The entropy and pressure comparisons below therefore hold uniformly in the quadrature order. Its UQ-F theorem also compares the **physical** finite-amplitude field with the actual critical quartic field at fixed hardness, using a logarithmically growing alphabet. [thermal-completion-response.md](thermal-completion-response.md) proves a direct actual-quartic pressure response and constructs finite physical-pressure calibration roots within \(C(A/g)^N/h\), with the complete thermal/source error paid. These roots are not the completion's own infinite-volume critical temperature.

Date: 2026-10-29. Seventh exploration batch.

The positive finite-amplitude completions in
[reflection-positive-completion.md](reflection-positive-completion.md)
admit a stronger comparison than the absolute log-density estimate
RC21. On a finite free graph, at the **same physical coupling** as the
quartic model, their entire retained-sign laws satisfy

\[
 D(\mu_Q\Vert\nu_g)+D(\nu_g\Vert\mu_Q)
       \le C_Ng^{-2N}\operatorname{Var}_{\mu_g}
                          \left(\sum_{x\in V}\phi_x\right),
 \qquad
 \|\mu_Q-\nu_g\|_{\rm TV}
       \le C_Ng^{-N}\sqrt{\operatorname{Var}_{\mu_g}
                          \left(\sum_{x\in V}\phi_x\right)}.
 \tag{PC1}
\]

Here \(\nu_g\) is the exact quartic sign marginal and \(\mu_Q\)
the exact sign marginal of the positive \(N\)-amplitude completion.
No attractiveness of a constructed bond representation is assumed.
The reference **spin law** is proved attractive below, and magnetic
field tilts preserve that property.

At the actual quartic critical coupling, in a three-dimensional free
box of radius \(L\), the resulting bound is

\[
 \boxed{\quad\|\mu_Q-\nu_g\|_{\rm TV}
       \le \min\{1,C_NL^{5/2}/g^N\}.\quad}
 \tag{PC2}
\]

It has no additional condition such as \(\chi_L/g^2\ll1\).
The sharper version retains the actual total-spin variance in PC1.
This is a finite-volume, common-coupling result; it does not identify
the infinite-volume critical temperature of the completion to order
\(g^{-N}\).

## 1. Setup and the actual sign lattice condition

Let \(G=(V,E)\) be a finite free graph of maximum degree at most
\(D\), with each present coupling in \([j,B]\), where \(j>0\).
Disconnected graphs and isolated vertices are allowed. For large
\(g\), write \(\mu_g\) for the zero-field quartic law and
\(\nu_g\) for its sign marginal. The positive-amplitude law RC3
uses the same \(J\) and has sign marginal \(\mu_Q\). All sign
records have positive weight, and both sign laws are globally
spin-flip symmetric.

The scalar Gibbs measure, for either radial prior, satisfies the
FKG lattice condition. Indeed, its density relative to the product
one-site measures is
\(\exp(\sum_{xy}J_{xy}\phi_x\phi_y)\), and each ferromagnetic
pair term is supermodular on the product order. Restricting any
coordinates to their positive or negative intervals merely truncates
their one-site measures and preserves this condition. The FKG
inequality therefore remains valid after fixing any collection of
signs [FKG]. For continuous variables it follows by finite ordered
discretization and integration; the quartic tails justify the limit.

This proves the stronger lattice condition for the sign marginal,
not just its unconditional association. To see this explicitly, fix
distinct sites \(x,y\) and the signs \(\eta\) at all other sites.
In the resulting truncated scalar model, the two increasing
indicators \(\mathbf1_{\phi_x>0}\) and
\(\mathbf1_{\phi_y>0}\) have nonnegative covariance. If
\(p_{ab}\) denotes the conditional probability of signs \(a,b\),
this says

\[
 p_{++}p_{--}\ge p_{+-}p_{-+}.
 \tag{PC3}
\]

These are every elementary two-coordinate lattice inequality on the
Boolean cube. Positivity of the probabilities makes PC3 equivalent
to increasing single-site conditional odds, hence to the MTP2/FKG
lattice condition for the sign law. Adding arbitrary sign fields
\(h_xs_x\) does not change those two-coordinate differences. Thus
all sign-field tilts of \(\nu_g\), and of \(\mu_Q\), are attractive.

## 2. A valid all-order magnetic sandwich

The following finite-state argument is more general than the
quadrature application. Let \(\nu\) be a strictly positive symmetric
attractive law on \(\{-1,1\}^{V}\), let \(\mu\) be another strictly
positive law, and write

\[
 \frac{d\mu}{d\nu}(s)=\frac{e^{\Delta(s)}}{\nu(e^\Delta)},
 \qquad
 \delta_x=\frac12\sup_\eta
           |\Delta(+_x,\eta)-\Delta(-_x,\eta)|.
 \tag{PC4}
\]

For a field \(h\), let \(\nu^h\) and \(\mu^h\) be the normalized
tilts by \(e^{\sum_xh_xs_x}\). Half the single-site log odds of
\(\mu^h\) differs from that of \(\nu^h\) by at most \(\delta_x\).
Consequently

\[
 \boxed{\qquad
 \nu^{h-\delta}\preceq\mu^h\preceq\nu^{h+\delta}.
 \qquad}
 \tag{PC5}
\]

Here \(\preceq\) is stochastic order on the signs. A direct proof
also constructs the coupling needed below. Run random-site
heatbath chains for the lower, middle, and upper laws using the same
site and uniform random number at each update. The lower and upper
kernels are increasing in the remaining signs because \(\nu\) is
attractive. Their same-record odds bounds therefore imply the needed
kernel inequalities whenever the three configurations are ordered.
The order is preserved at each update. A stationary coupling exists
on the finite product space, and each marginal is its specified
Gibbs law. This is the heatbath form of Holley's comparison [H].

Only the reference \(\nu\) needs to be attractive in this argument.
One may put both \(\mu\) and \(\nu\) between the same envelopes
\(\nu^{-\delta}\) and \(\nu^{+\delta}\), using four chains. Write
their coupled configurations as \(s^\mu,s^\nu,s^-,s^+\). Then

\[
 s^-\le s^\mu,s^\nu\le s^+,
 \qquad
 \mathbb P(s_x^\mu\ne s_x^\nu)
 \le\frac12\mathbb E(s_x^+-s_x^-)
 =\mathbb E_{\nu^\delta}s_x.
 \tag{PC6}
\]

The last equality uses the symmetry of \(\nu\), so that
\(\nu^{-\delta}\) is the global spin flip of \(\nu^\delta\).
The right side is nonnegative by attractiveness and
\(\delta_x\ge0\).

For the completion, RC6 supplies a real complete action difference
\(\Delta=\sum_S\Delta_S\), with either orientation of its sign.
Its normalization constant is irrelevant to PC4, and

\[
 \delta_x\le\sum_{S\ni x}\|\Delta_S\|_\infty
                   \le C_Ng^{-N}.
 \tag{PC7}
\]

This proves an all-order magnetic comparison using actual positive
models. It is not a conditional-odds argument between two
non-attractive bond laws.

## 3. A zero-field sub-Gaussian bound without sign GHS

Write

\[
 X_w=\sum_xw_x\phi_x,\qquad
 S_w=\sum_xw_xs_x,\qquad
 V_g(w)=\operatorname{Var}_{\mu_g}(X_w).
\]

For every \(w\ge0\), BO4 has a coefficient independent of the
even moment order. Conditional Jensen therefore gives, simultaneously
for all integers \(p\ge1\),

\[
 (1-C/g)\|S_w\|_{2p}
 \le\|\mathbb E[X_w\mid s]\|_{2p}
 \le\|X_w\|_{2p}.
 \tag{PC8}
\]

Sum the even-moment inequalities in the cosh series. Symmetry removes
the odd moments, and the quartic GHS generating-function bound QT16
gives

\[
 \boxed{\quad
 \log\mathbb E_{\nu_g}e^{tS_w}
       \le\frac K2t^2 V_g(w),\qquad t\in\mathbb R,
 \quad K=(1-C/g)^{-2}\le4
 \quad}
 \tag{PC9}
\]

after increasing the fixed hardening threshold. This uses no GHS
inequality for \(\nu_g\) or \(\mu_Q\). The lower bound \(j\) on
present couplings is used through BO4's volume-uniform,
moment-order-independent constant.

For signed \(w\), the same bound holds with \(V_g(|w|)\): the
convex comparison QT10 bounds every even moment of \(S_w\) by the
corresponding moment of \(S_{|w|}\).

## 4. Symmetric relative entropy and total variation

Let \(\nu=\nu_g\), and retain the site-dependent errors \(\delta_x\)
of PC4. Put

\[
 F(t)=\log\mathbb E_\nu e^{tS_\delta},
 \qquad v_\delta=V_g(\delta)
       =\sum_{x,y}\delta_x\delta_y\langle\phi_x\phi_y\rangle_{\mu_g}.
 \tag{PC10}
\]

By PC9, \(0\le F(t)\le Kt^2v_\delta/2\). Convexity gives

\[
 \sum_x\delta_x\mathbb E_{\nu^\delta}s_x
       =F'(1)\le F(2)-F(1)\le2K v_\delta.
 \tag{PC11}
\]

The symmetric relative entropy has the exact identity

\[
 D(\mu\Vert\nu)+D(\nu\Vert\mu)
       =\mathbb E_\mu\Delta-\mathbb E_\nu\Delta.
 \tag{PC12}
\]

Changing one coordinate changes \(\Delta\) by at most
\(2\delta_x\). Apply the coupling PC6 and telescope over its
disagreeing coordinates. It follows that

\[
 \begin{split}
 D(\mu\Vert\nu)+D(\nu\Vert\mu)
 &\le\mathbb E|\Delta(s^\mu)-\Delta(s^\nu)|\\
 &\le2\sum_x\delta_x\mathbb P(s_x^\mu\ne s_x^\nu)\\
 &\le2F'(1)\le4K v_\delta.
 \end{split}
 \tag{PC13}
\]

With total variation defined as the supremum over events, Pinsker's
inequality then yields

\[
 \boxed{\qquad
 D(\mu\Vert\nu)+D(\nu\Vert\mu)\le4K V_g(\delta),
 \qquad
 \|\mu-\nu\|_{\rm TV}\le
            \min\{1,\sqrt{2K V_g(\delta)}\}.
 \qquad}
 \tag{PC14}
\]

This controls the entire finite sign configuration, so every
deterministic field projection inherits the same total-variation
bound, independently of its normalization or number of coordinates.
The two physical measures, one continuous and one finite-alphabet,
remain mutually singular; PC14 concerns their signs.

For the quadrature completion, the physical two-point function is
nonnegative. Thus PC7 implies
\(V_g(\delta)\le C_N^2g^{-2N}V_g(\mathbf1_V)\), proving PC1.
The site-dependent quadratic form in PC14 is useful if the local
approximation errors are nonuniform; replacing it by a volume bound
is optional.

At \(\beta=\beta_c(g)\), on a free cubic box \(D_L\), GKS and the
uniform critical infrared estimate give

\[
 V_{g,D_L}(\mathbf1_{D_L})
 \le |D_L|\,\chi_g(2L)
 \le C L^3\chi_g(L)
 \le C L^5.
 \tag{PC15}
\]

The sliding-scale and infrared constants are those of QB14–QB16.
Equations PC14–PC15 prove PC2. More precisely, the sufficient finite
window is

\[
 g^{-N}L^{3/2}\sqrt{\chi_g(L)}\longrightarrow0,
 \tag{PC16}
\]

or the still sharper variance condition in PC1. No comparison with a
nearby critical pair susceptibility is needed.

## 5. Source coupling, uniform integrability, and Binder transfer

The same magnetic envelopes give a useful unbounded-observable
estimate. Their relative entropy with respect to the zero-field
reference obeys

\[
 D(\nu_g^\delta\Vert\nu_g)
       =F'(1)-F(1)\le2K v_\delta.
 \tag{PC17}
\]

Apply the entropy variational inequality and PC9 to \(S_w\),
\(w\ge0\). For every \(a>0\),

\[
 a\,\mathbb E_{\nu_g^\delta}S_w
 \le D(\nu_g^\delta\Vert\nu_g)+\frac K2a^2V_g(w).
\]

Optimizing over \(a\) and using PC6 gives a coupling with

\[
 \boxed{
 \mathbb E|S_w^\mu-S_w^\nu|
       \le4K\sqrt{V_g(w)V_g(\delta)}.}
 \tag{PC18}
\]

For a signed \(w\), replace \(V_g(w)\) on the right by
\(V_g(|w|)\). For finitely many sources \(|h_i|\le w\), dividing
by \(\sqrt{V_g(w)}\) gives a vector Wasserstein-1 bound
\(C_m\sqrt{v_\delta}\). This is a source comparison in addition
to the stronger bounded-observable consequence of full-law total
variation.

Uniform integrability of normalized moments can also be paid.
For \(w\ge0\) and \(t\ge0\), stochastic order, PC9, and
\(\nu_g(e^{S_\delta})\ge1\) give

\[
 \begin{split}
 \mathbb E_\mu e^{tS_w}
 &\le\mathbb E_{\nu_g^\delta}e^{tS_w}\\
 &\le\exp\left\{\frac K2V_g(tw+\delta)\right\}
 \le\exp\{Kt^2V_g(w)+K v_\delta\}.
 \end{split}
 \tag{PC19}
\]

For negative \(t\), use the lower envelope and flip the reference
signs. For the actual completion, symmetry and association extend
PC19 to signed sources with their positive-envelope variance, by
the even-moment comparison QT10. Thus if \(v_\delta\le1\),
all these normalized sources have uniformly Gaussian tails under
both laws.

Let \(\epsilon=\|\mu_Q-\nu_g\|_{\rm TV}\le1/2\). For a fixed
product of \(k\) sources \(|h_i|\le w\), Gaussian-tail truncation at
radius \(C\sqrt{1+\log(1/\epsilon)}\), followed by the total-variation
bound on the truncated product, yields

\[
 \left|
 \mathbb E_{\mu_Q}\prod_{i=1}^k\frac{S_{h_i}}{\sqrt{V_g(w)}}
 -\mathbb E_{\nu_g}\prod_{i=1}^k\frac{S_{h_i}}{\sqrt{V_g(w)}}
 \right|
 \le C_k\epsilon[1+\log(1/\epsilon)]^{k/2}.
 \tag{PC20}
\]

The value at \(\epsilon=0\) is interpreted as zero. Odd total
moments vanish. No completion GHS inequality is used.

For example, for \(w\ge0\), BO5–BO6 and PC20 imply, when
\(g^{-1}+\epsilon[1+\log(1/\epsilon)]\) is sufficiently small,

\[
 \left|\mathcal B_{\mu_Q}(S_w)-\mathcal B_{\mu_g}(X_w)\right|
 \le C\left\{g^{-1}
       +\epsilon[1+\log(1/\epsilon)]^2\right\}.
 \tag{PC21}
\]

The denominators are bounded below relative to \(V_g(w)\) by BO5
and the second-moment case of PC20. This transfers any already
established finite-source Binder defect in the stated window; it
creates no positive lower Binder bound.

## 6. Physical-pressure comparison at every fixed order

There is also a comparison for **physical**, rather than sign,
sources. It uses the bounded-source derivative part of RC6 and the
positivity of the original scalar model. The completion is not
assumed to satisfy GHS.

For a homogeneous physical source \(h\), let \(\nu_h\) and
\(\mu_h\) be the soft and completion sign marginals, and let
\(m_x^g(s;h)\), \(m_x^Q(s;h)\) be their conditional physical
means. Fix a bounded source interval with some extra margin. RC6
and RC20 give, uniformly in sign records, sites, and volume,

\[
 \left|L_x^Q(\eta;h)-L_x^g(\eta;h)\right|\le d_N,
 \qquad
 |m_x^Q(s;h)-m_x^g(s;h)|\le d'_N,
 \quad d_N+d'_N\le C_Ng^{-N},
 \tag{PC22}
\]

where \(L_x\) denotes half the single-site sign log odds.

For clarity, the monotonicity needed here is in the physical
variables \(\phi\), restricted to their sign intervals; the signed
radial interactions are not being declared ferromagnetic. FKG
under those interval restrictions implies that every
\(m_y^g(s;h)\) increases when one sign in \(s\) is changed from
minus to plus. The same conditional mean increases with the
physical source \(h\). The uniform local conditional-mean expansion
gives

\[
 \mathbb E_{\mu_{g,h}}[|\phi_x|\mid s]=1+O(g^{-1})\ge c_0,
 \qquad c_0=\tfrac12
 \tag{PC23}
\]

for sufficiently large \(g\). This is the bounded-source version
of the expansion recorded in RC26.

Differentiate the soft sign odds with respect to the homogeneous
physical field:

\[
 \partial_hL_x^g(\eta;h)
 =\frac12\sum_y
       [m_y^g(+_x,\eta;h)-m_y^g(-_x,\eta;h)]
 \ge c_0.
 \tag{PC24}
\]

All summands are nonnegative by the preceding conditional FKG
argument. The \(y=x\) term is at least \(c_0\) by PC23.
Let \(e_N=d_N/c_0\). Applying the attractive heatbath comparison to
PC22–PC24 yields the **physical-field-shift sign sandwich**

\[
 \nu_{h-e_N}\preceq\mu_h\preceq\nu_{h+e_N}.
 \tag{PC25}
\]

Conditional means are increasing both in the sign record and in
\(h\). Average PC22 under these stochastic comparisons to obtain,
for the per-site physical magnetizations,

\[
 M_g(h-e_N)-d'_N
       \le M_Q(h)\le M_g(h+e_N)+d'_N.
 \tag{PC26}
\]

No comparison of the continuous and finite-alphabet physical
configurations in their usual order is asserted.

Define normalized physical pressures on this same finite graph by

\[
 \mathcal P_g(h)=|V|^{-1}\log\mathbb E_{\mu_g}e^{h\sum_x\phi_x},
 \qquad
 \mathcal P_Q(h)=|V|^{-1}\log\mathbb E_{\mu_Q^{\rm physical}}
                                        e^{h\sum_x\phi_x}.
\]

Integrating PC26 from zero to \(h\ge0\), and using the evenness
of \(\mathcal P_g\), proves

\[
 \boxed{
 \mathcal P_g(h-e_N)-\mathcal P_g(e_N)-d'_Nh
 \le\mathcal P_Q(h)
 \le\mathcal P_g(h+e_N)-\mathcal P_g(e_N)+d'_Nh.}
 \tag{PC27}
\]

This is uniform in volume. For small fixed \(h_0>0\),
\(\mathcal P_g(h)\ge c h^2\) on \(0\le h\le h_0\), uniformly
in large \(g\) and volume. One way to see the lower bound is to use
FKG to bound the product of \(e^{h\phi_x}\) below by its marginal
products, then use GKS to compare each zero-field marginal even
moment with its uncoupled one-site moment. The reference one-site
variance stays bounded below as \(g\to\infty\).

Physical quartic GHS makes \(M_g(h)\) nonnegative and concave on
\(h\ge0\), with \(M_g(0)=0\). Hence
\(M_g(h)\le2\mathcal P_g(h)/h\), and
\(M_g(h+e)\le(1+e/h)M_g(h)\). Convexity also gives
\(\mathcal P_g(e)\le(e/h)\mathcal P_g(h)\) for \(e\le h\).
Use these inequalities in PC27. For \(2e_N\le h\le h_0\),

\[
 \boxed{\qquad
 \left|\frac{\mathcal P_Q(h)}{\mathcal P_g(h)}-1\right|
       \le \frac{C_N}{g^N h}.
 \qquad}
 \tag{PC28}
\]

The sufficient physical-source window is therefore
\(g^Nh\to\infty\). It does not require a volume condition, a
susceptibility bound, or GHS for the completion. The finite-volume
inequality passes to thermodynamic pressure limits whenever those
are taken. It compares both models at the same \(\beta\), including
\(\beta_c(g)\), and does not move the completion to its own critical
temperature.

For completeness, for a homogeneous source on the signs alone,
PC5 gives the exact simpler bracket

\[
 P_{\nu_g}(h-d)-P_{\nu_g}(d)
 \le P_{\mu_Q}(h)
 \le P_{\nu_g}(h+d)-P_{\nu_g}(d),
 \qquad d=\max_x\delta_x.
 \tag{PC29}
\]

Here all pressures are normalized sign-source pressures. PC29 by
itself gives a relative bound involving the reference pressure's
doubling ratio; PC28 instead uses the already proved **physical**
GHS inequality to pay that step.

## 7. Finite positive completions of the actual critical fields

The entropy estimate can be combined with the quartic model's own
free-boundary capture, without a boundary theorem for the completion
and without using its critical temperature.

Let \(w\ge0\) be supported in \(\Lambda_n\), \(w\not\equiv0\),
and take finitely many real sources \(|h_i|\le w\), \(1\le i\le m\).
Write

\[
 V_\infty(w)=\operatorname{Var}_{\mu_{g,\beta_c(g)}^\infty}(X_w).
\]

The comparison variables are

\[
 Z_i=\frac{\sum_xh_i(x)\phi_x}{\sqrt{V_\infty(w)}}
       \quad\text{in the infinite critical quartic state},
 \qquad
 Y_i=\frac{\sum_xh_i(x)s_x}{\sqrt{V_\infty(w)}}
       \quad\text{in the completion on }D_L,
 \tag{PC30}
\]

where the completion is evaluated at \(\beta=\beta_c(g)\) and
\(L\ge2n\). For the bounded-Lipschitz metric on \(\mathbb R^m\),

\[
 \boxed{
 d_{\rm BL}(\mathcal L(Z),\mathcal L(Y))
 \le C_{m,N}\left[
       \sqrt{\frac{n}{L-n}}+g^{-1/2}
       +g^{-N}\sqrt{V_{g,D_L}(\mathbf1_{D_L})}\right].}
 \tag{PC31}
\]

Here is a derivation of the boundary-law step, so that PC31 is not
being inferred solely from a variance estimate. In a monotone FK
coupling of a finite Ising graph and an induced free subgraph, the
lower source partition refines the upper one. In an upper cluster,
let the lower-cluster envelope masses be \(a_i\ge0\), with
\(A=\sum_i a_i\). Give the lower clusters independent Rademacher
colors \(\xi_i\), choose an index \(I\) with probability \(a_i/A\),
and give the upper cluster color \(\xi_I\). Upper colors on distinct
clusters are still independent and uniform.

For any source dominated by the envelope, its lower-cluster masses
\(b_i\) obey \(|b_i|\le a_i\). Conditional on \(I=j\), the variance
of the difference between its upper and lower colored sums is

\[
 \left(\sum_{i\ne j}b_i\right)^2+\sum_{i\ne j}b_i^2
 \le (A-a_j)^2+\sum_{i\ne j}a_i^2.
\]

Averaging over \(j\) gives exactly the envelope variance gap
\(A^2-\sum_i a_i^2\). Summing clusters and source coordinates yields
a coupling with mean squared Euclidean difference at most \(m\)
times the variance deficit of the envelope. Griffiths–Simon
approximation at fixed physical volume passes this finite Ising
statement to the quartic model, just as in QB11–QB12. Subsequential
coupling limits preserve the quadratic cost bound by lower
semicontinuity. Taking the large torus limit and using QB3 therefore
gives the first term of PC31.

For the second term, use the same finite quartic sample and its signs.
BO4 and the conditional variance bound SM2 give, for \(|h_i|\le w\),

\[
 \mathbb E_{D_L}|X_{h_i}-S_{h_i}|^2
 \le Cg^{-1}V_{g,D_L}(w)
 \le Cg^{-1}V_\infty(w).
 \tag{PC32}
\]

The mean part costs \(O(g^{-2})V_{g,D_L}(w)\); the centered
amplitude part costs \(O(g^{-1})\|h_i\|_2^2\), and BO5 compares
the latter with the stated variance. Thus no conditional-noise claim
for the completion is needed. Finally apply PC14 to the entire
finite sign law, and then to its projection PC30. The triangle
inequality proves PC31.

### Optimizing the explicit observation window

Using PC15 in PC31, put
\(e=n^{5/2}/g^N\). When \(e\ll1\), choose

\[
 L\asymp n e^{-1/3}.
 \tag{PC33}
\]

Then \(L/n\to\infty\), and the boundary term and whole-sign-law
term balance. The resulting explicit estimate is

\[
 \boxed{
 d_{\rm BL}(\mathcal L(Z),\mathcal L(Y))
       \le C_{m,N}\left[g^{-1/2}
              +\left(\frac{n^{5/2}}{g^N}\right)^{1/6}\right].}
 \tag{PC34}
\]

This optimization concerns the proved bounds, not an assertion that
their exponents are sharp. The sufficient window is

\[
 g(a)^N a^{5/2}\longrightarrow\infty,
 \qquad n\asymp a^{-1}.
 \tag{PC35}
\]

For any prescribed \(\varepsilon>0\), choosing a fixed integer
\(N>5/(2\varepsilon)\) permits \(g(a)=a^{-\varepsilon}\).
The number \(2N\) of physical spin values remains fixed; its positive
nodes and weights depend on \(g(a)\), and its entire untruncated
finite model remains exactly reflection positive.

The actual variance version of PC31 may allow a larger window than
PC35. In particular one may choose the outer box using
\(g^{-N}\sqrt{V_{g,D_L}(\mathbf1_{D_L})}\), rather than replacing
that variance by \(CL^5\).

All fixed mixed moments in PC30 converge in this window as well:
use QB5 for the boundary step, BO4 and CN5 for the physical-to-sign
step at each fixed moment order, and PC19–PC20 for the completion.
Every deterministic projection of the finite sign field, including
a random distribution, inherits the full total-variation estimate.

### Full normalized Schwartz fields

The same bounds give a full-field conclusion relative to the
**infinite** critical quartic field. Fix a nonnegative
\(f_0\in C_c^\infty(\mathbb R^3)\), with \(f_0\ge1\) on
\([-2,2]^3\), and use its actual infinite quartic variance

\[
 \begin{split}
 v_a&=\mathbb E_{\mu_{g(a),\beta_c(g(a))}^\infty}
                 \left(\sum_xf_0(ax)\phi_x\right)^2,\\
 \Psi_{g,a}(f)&=v_a^{-1/2}\sum_{x\in\mathbb Z^3}f(ax)\phi_x,\\
 \Psi_{Q,a}(f)&=v_a^{-1/2}\sum_{x\in D_{L(a)}}f(ax)s_x.
 \end{split}
 \tag{PC36}
\]

Thus the completion signs are extended by zero outside their finite
free box. The completion uses the same \(\beta_c(g(a))\) as the
quartic field. Choose \(n=\lceil a^{-1}\rceil\), assume PC35,
and choose \(L(a)\) by PC33.

**Corollary PC-F.** These two field families are tight in
\(\mathcal S'(\mathbb R^3)\), their fixed mixed Schwartz moments
differ by \(o(1)\), and they have the same possible subsequential
full-field limits. More precisely, on any real-mesh sequence along
which either field converges in law, the other converges to the same
law, and all fixed mixed Schwartz moments converge to those of that
law. Every such limit has variance one at \(f_0\). No uniqueness
or non-Gaussianity of these possible limits is asserted.

Here are the bounds paying tightness and the unbounded spatial
tails. Let

\[
 P(f)=\sum_{z\in\mathbb Z^3}
             \sup_{u\in z+[0,1]^3}|f(u)|.
\]

For any physical unit cube, its lattice points fit in an integer
translate of the region where \(f_0(a\,\cdot)\ge1\), for all
sufficiently small real \(a\). Translation invariance and positivity
of the infinite physical covariance bound that cube's physical
variance by \(v_a\). The same bound holds for the finite quartic
source restricted to its intersection with \(D_{L(a)}\), by GKS
volume comparison. This includes cubes meeting the free boundary;
translation invariance of the completion is not needed.

For the completion, PC19 therefore bounds every such positive cube
source by a Gaussian moment envelope with variance parameter
\(C v_a\), provided \(v_\delta\le1\). This proviso holds for the
chosen boxes: PC15 and PC33 give
\(v_\delta\le C_Ng^{-2N}L^5
       \le C_N(n^{5/2}/g^N)^{1/3}\to0\).
The physical quartic model has its own GHS Gaussian envelope.
Signed sources are controlled by their absolute coefficients as
in PC19. Minkowski's inequality over the physical cubes now gives,
for both \(X=g,Q\),

\[
 \boxed{\quad
 \|\Psi_{X,a}(f)\|_p\le C\sqrt p\,P(f),
 \qquad p\ge1,
 \quad}
 \tag{PC37}
\]

uniformly at small \(a\). In particular the physical infinite sum
in PC36 converges in every fixed \(L^p\) for Schwartz \(f\).
For a smooth compact cutoff \(\zeta_M\uparrow1\),
\(P((1-\zeta_M)f)\to0\). PC37 therefore makes all fixed
Schwartz-source and mixed-moment tail errors uniformly small.

For completeness, apply the cube/Hermite implementation in
[homogeneous-hardening-window.md](homogeneous-hardening-window.md),
HW17–HW19, to PC37. For the normalized Hermite basis
\(e_\alpha\), \(\alpha\in\mathbb N^3\),
\(P(e_\alpha)\le C(1+|\alpha|)^3\). Consequently

\[
 \sup_{a,\,X\in\{g,Q\}}
 \mathbb E\sum_{\alpha\in\mathbb N^3}
       (1+|\alpha|)^{-10}
               |\Psi_{X,a}(e_\alpha)|^2<\infty.
 \tag{PC38}
\]

Indeed the shell \(|\alpha|=k\) has \(O((k+1)^2)\) indices,
and the resulting series is bounded by
\(C\sum_k(k+1)^{-2}\). The embedding from this
\(\mathscr H_{-5}\) space to \(\mathscr H_{-6}\) is compact,
so PC38 proves tightness in a fixed separable Hilbert space and
hence in \(\mathcal S'\).

For compactly supported tests, a common positive compact envelope
has variance at most \(C v_a\), again by the cube estimate.
PC31–PC35 and their fixed-moment version thus give matching
compact cylinders with the common normalization PC36. PC37 passes
these statements to Schwartz tests and gives uniform integrability
of every fixed mixed moment. Tightness and matching cylinders then
prove Corollary PC-F. Finally
\(\mathbb E\Psi_{g,a}(f_0)^2=1\) exactly, and moment agreement
and uniform integrability pass this variance to both limiting laws.
This argument uses the actual infinite quartic field as reference;
it does not assume beforehand that a finite-sign field has a limit.

## 8. What this resolves and what it cannot order

The reference sign law's attractiveness is a real structural gain
from the positive scalar representation. It permits magnetic
envelopes, a common coupling, and the quadratic entropy estimate,
even though a separately constructed FK density need not be
attractive. There is no use of invalid same-record odds ordering
between two such bond densities.

There is a simple obstruction to interpreting the magnetic
sandwich as zero-field stochastic temperature comparison. If two
globally spin-flip symmetric laws on a finite sign cube are
stochastically ordered, an ordered coupling has
\(\mathbb E(s_x^+-s_x^-)=0\) at every site. Every coordinate
difference is nonnegative, so the coupled configurations agree
almost surely and the two laws are identical. Thus distinct
zero-field laws cannot be ordered in this sense, even for ordinary
Ising models at two different temperatures. Temperature correlation
comparisons require a different order or representation.

The completed models in PC30–PC38 are finite free boxes at the
**actual quartic critical coupling**. No statement puts their
infinite-volume versions at their own critical point to order
\(g^{-N}\). The known \(O(g^{-2})\) critical matching through pair
envelopes remains the available infinite-volume result. Neither
PC14 nor PC28 supplies a higher-order thermal projection. Corollary
PC-F gives common nonzero variance-normalized subsequential fields;
it does not identify a prescribed fixed-power normalization, a
non-Gaussian lower bound, or conformal covariance. Its completion
field consists of retained signs, not the completion's physical
amplitudes.

## Sources and dependencies

**Concurrent scope.** At publication we read the opening CP1–CP13 of
session 8's [changing-law odd projection](https://github.com/TheorySwampland/ising-model-cache/blob/2b4400ed76ca5dc281ce0b6d05c7d4be92691549/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/changing-law-odd-projection.md).
Its inherited MD argument uses the same four-way magnetic-envelope
mechanism around the original NN pair law and transports its odd
projection in a magnetic-response window. That mechanism is not claimed
as new here. The present note proves attractiveness of the actual
quartic sign reference, its symmetric relative-entropy bound, the
physical-source shift, and the finite positive-completion consequences.
The concurrent projection theorem is not an input to PC1–PC38.

- [FKG] C. M. Fortuin, P. W. Kasteleyn and J. Ginibre,
  *Correlation inequalities on some partially ordered sets*,
  Communications in Mathematical Physics **22** (1971), 89–103,
  [doi:10.1007/BF01651330](https://doi.org/10.1007/BF01651330).
  PC3 gives the additional conditional argument needed for sign
  MTP2, rather than inferring it merely from association.
- [H] Richard Holley, *Remarks on the FKG inequalities*,
  Communications in Mathematical Physics **36** (1974), 227–231,
  [doi:10.1007/BF01645980](https://doi.org/10.1007/BF01645980).
  Section 2 records the finite heatbath coupling directly.
- [reflection-positive-completion.md](reflection-positive-completion.md),
  RC5–RC6: complete local action error for positive quadrature.
- [boundary-observable-transfer.md](boundary-observable-transfer.md),
  BO4 and BO27, and [quartic-transfer.md](quartic-transfer.md), QT16:
  moment-order-independent observable comparison and physical GHS.
- [quartic-boundary-capture.md](quartic-boundary-capture.md),
  QB3, QB5, and QB11–QB16: the free-boundary and uniform critical
  susceptibility bounds used in PC15 and PC31.
- [conditional-noise-transfer.md](conditional-noise-transfer.md), CN5,
  and [source-matching.md](source-matching.md), SM2: the already
  proved soft conditional-noise estimates used only to compare the
  actual quartic field with its own signs.
- [homogeneous-hardening-window.md](homogeneous-hardening-window.md),
  HW14–HW19: the cube-source and weighted Hermite implementation
  used in PC37–PC38 with the present common quartic normalization.

The magnetic coupling, entropy improvement, physical-pressure
comparison, and finite-completion window are author derivations
recorded with their assumptions. They are not claims of independent
certification or literature novelty.
