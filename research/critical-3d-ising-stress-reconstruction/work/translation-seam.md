# A finite spatial translation seam and the missing strip momentum

A full transverse translation in a time cut transports all later magnetic probes. It is an exact symmetry of the native row transfer. Restrict this same translation to a rectangular face by cyclically shifting each finite segment inside the face. The restricted permutation is a unitary on the row and admits an original two-row spin insertion. On separated native magnetic preparations **every nontrivial power** has exponentially small matrix elements in the length of the transverse seam. For two complementary strips the global translation survives in their *joint* momentum distribution. This gives a quantitative gluing test using the spatial translation itself.

## The native seam

Use the symmetric row-transfer representation at $\beta_c$. In a finite section let $\Omega>0$ be the normalized Perron vector, $\pi=\Omega^2$, and let $U_I$ permute the row-spin basis. In each row of a rectangle $I$ it advances the segment of length $L$ by one lattice position along a fixed transverse direction, cyclically closing the segment. Outside $I$ it fixes every spin. Choose the sign of $U_I$ to agree with the whole-plane source translation under consideration. The matrix is supported on $I$, although a spin at the end of a finite segment jumps to its other end. For the strip version use a transverse circle of length $L$ in this direction; $I$ is then a union of full circles at consecutive values of the other transverse coordinate. Assume there is at least one interface with an unshifted neighboring row of sites.

If $T$ is the symmetric transfer, inserting $U_I^j T$ amounts to multiplying the original two-row measure by its entrywise ratio to $T$. It reassigns the lower-wall spins in the bonds touching $I$. Thus the implementation has actual Euclidean spin support on the two walls above $I$ and their fixed-width lateral rim; internal end-jump bonds can be long, but their endpoints stay within this support. There is no normalization by the small overlap of a patch-shifted vacuum. For the whole periodic plane the corresponding $U$ commutes with $T$ and fixes $\Omega$, and the insertion is precisely the unperturbed relative translation of magnetic readouts on the two sides. Unlike the full-plane unitary, a patch unitary need not fix $\Omega$.

## Uniform distinction of a shifted and an unshifted row

For all $1\le j<L$, in the infinite free row or a finite-width stationary cylinder periodic in the shift direction,
$$
 \sum_s\sqrt{\pi(s)(U_I^j\pi)(s)}\le C e^{-cL}.                  \tag{1}
$$
For a finite rectangle in the infinite row the affinity can equivalently be bounded on its finite set of measured seam pairs, avoiding any need for a row probability density relative to counting measure. Constants use $\beta_c$ but not the shift power. Take $L$ large enough to contain the fixed shielding neighborhoods below. For a finite rectangle first use transverse-cylinder exhaustion in the shift direction; with the segment in the interior the comparison passes to the infinite free state. A seam in the other transverse direction can have free sides.

Here are the two ingredients of (1).

1. On the long lateral edge of $I$, write $x,z$ for the native nearest-neighbor pair with $x$ inside $I$ and $z$ just outside. Applying $U_I^{\pm j}$ moves $x$ to $x'$ on its segment, leaves $z$ fixed, and $x'\ne x$. The uniform difference
$$
 \mathbb E[\sigma_x\sigma_z]-\mathbb E[\sigma_{x'}\sigma_z]\ge d_\beta>0             \tag{2}
$$
is a nearest-neighbor conditional covariance. Reflect in the transverse coordinate plane halfway between $x$ and $x'$. The point $z$ has the same shift coordinate as $x$; both lie on the same open side. Condition on the reflection separator. The two sides are conditionally independent reflected copies, so the left side of (2) is the expectation of $\operatorname{Cov}(\sigma_x,\sigma_z\mid\text{separator})$. For a periodic coordinate the reflection has a second cut on the other side of the circle. For a bond cut introduce one reflected auxiliary spin on each crossing bond, with coupling $J$ fixed by $\cosh(2J)=e^{2\beta_c}$; summing that spin reproduces the original bond up to a constant. The pair $x,z$ retains its direct bond. Delete this one bond under the conditioning; FKG under pins gives pair odds ratio at least one, and restoration multiplies it by $e^{4\beta_c}$. The four probabilities have a positive uniform lower bound by finite energy, also with the auxiliary pins. This yields the required uniform strictly positive covariance. Reflection can be performed in finite normal cylinders before the stationary limit. In the full infinite model the same result follows by symmetric free exhaustion. The argument permits a segment wrap since the reflection exchanging $x$ and $x'$ need not preserve the *patch*, only the original model.

2. Choose a fixed microscopic shield radius $r$ so large that $4m_+(r)<d_\beta/4$, where $m_+(r)\to0$ is the critical plus-boundary magnetization used in [the cut-spectrum estimate](full-cut-spectrum.md). Greedily choose $K\ge c_r L$ candidate pairs along the edge such that endpoints belonging to distinct selected pairs are well separated in the native layout, and also are well separated in the layout after the shift. In either layout each endpoint excludes only $O(r)$ candidate positions along each of the two lines; the cyclic reassignment is a bijection, so the bound is uniform in $j$. Condition on outcomes of earlier selected pairs. In either layout the conditional product mean for the next pair differs from its unconditioned value by at most $4m_+(r)$. Indeed shield the union of radius-$r$ cubes around its two endpoints, which can overlap or be far apart. Earlier pins are outside. Monotone coupling between extreme boundary conditions makes the plus/minus disagreement probability at either endpoint at most $m_+(r)$, by conditioning again on its own cube boundary. Free lateral edges can only reduce the plus extremum as in the cut-spectrum estimate. The difference of the product expectations costs at most twice the sum of these disagreements. Thus (2) leaves a uniform drift gap even after the successive reveals. To allow nonconstant reference means one can subtract for each pair the midpoint of its two **unconditioned** means. The resulting empirical average has predictable mean bounded uniformly above zero under the native law and below zero under its shifted image.

Azuma's inequality gives a single event whose complement under the native law, and whose probability under the shifted law, are both at most $e^{-cK}$. Splitting the affinity at this event gives (1). The constants here are independent of any additional normalization or choice of probe.

## All separated magnetic preparations and joint gluing

For $\psi_F=\Omega F$ and $\psi_G=\Omega G$, Hölder with exponents $p,p,p/(p-2)$ gives
$$
 |\langle\psi_F,U_I^j\psi_G\rangle|
 \le \|F\|_{L^p(\pi)}\|G\|_{L^p(\pi)}
       \left(\sum_s\sqrt{\pi(s)(U_I^j\pi)(s)}\right)^{1-2/p},
 \qquad p>2.                                                      \tag{3}
$$
Native endpoint predictions of any fixed finite product of normalized smooth buffered magnetic fields obey such bounds by conditional Jensen and the original moment envelope (uniform in the exhaustion, or after taking the native local limit at fixed mesh). The statement holds also when two-row implementation uses one fewer buffer step. Thus $(U_I-U_I^{-1})/(2a)$ has exponentially small true mixed response for a fixed macroscopic rectangular face with $L\asymp 1/a$, including both same-side and opposite-side preparations. More generally any function of $U_I$ whose nonconstant Fourier coefficients have subexponential total absolute weight has, on those states, just its constant Fourier coefficient up to exponentially small error if the growth exponent is $o(L)$. This suppression concerns an **open localized face on separated tests**, beyond its contact with a row spin.

For the periodic transverse section partition the entire plane into two nonempty strips $I,C$ with a common seam and use odd $L$. Their unitaries commute and $U=U_I U_C$ is the global shift. Let $\Pi_b^D$ be the spectral projection of $U_D$ onto $e^{2\pi i b/L}$; omit the superscript for $U$. Then
$$
 \langle\psi_F,\Pi_b^I\Pi_d^C\psi_G\rangle
    =L^{-1}\langle\psi_F,\Pi_{b+d}\psi_G\rangle+O(e^{-c_p L})
                                                                    \tag{4}
$$
uniformly over $b,d$ and the indicated preparations on bounded $L^p$ balls. Expand the projections via characters. A joint term $U_I^jU_C^k$ is $U_I^{j-k}U^k$. Global translations preserve the $L^p$ preparation norm. All $j\ne k$ terms are therefore exponentially small by (3); summing with weights $L^{-2}$ preserves the error. The diagonal $j=k$ gives exactly the displayed global projection divided by $L$. The vacuum is one example: there is a uniform relative momentum up to exponentially small error, subject to total momentum zero. This is a statement about matrix elements as well as probabilities.

Write $P_D=\operatorname{Arg}(U_D)/a$ and $P_{\rm all}=\operatorname{Arg}(U)/a$, with the symmetric branch, for these Hermitian momenta. The two patch momenta each have vanishing constant Fourier coefficient and exponentially small magnetic matrix elements up to polynomial factors in $L,a^{-1}$. In a sector of total signed index $m\in[-(L-1)/2,(L-1)/2]$, there are exactly $|m|$ choices of the relative index for which the two signed patch indices sum to $m-\operatorname{sgn}(m)L$ instead of $m$. Consequently
$$
 P_{\rm all}-P_I-P_C=(2\pi/a)\operatorname{sgn}(m)\,{\bf1}_{\rm wrap}
 \quad\text{in the total-$m$ sector}.                            \tag{5}
$$
By (4) the wrapping projection carries the fraction $|m|/L$ of the total-sector matrix element, up to $O(|m|e^{-c_p L})$ before Ward normalization. In this precise sense the global generator lost by additive patch logarithms is carried by the joint wrapping sector. No independent correction supported just on either strip and built as a bounded function of its translation can recover it.

For smooth preparations a full translation by one step has exactly the known translated-source centered difference. Its Hermitian version $(U-U^{-1})/(2ia)$ approximates $P_{\rm all}$ with $O(a^2)$ error on such states: on the unit circle $|\operatorname{Arg} z-\operatorname{Im}z|\le C|1-z|^3$, and $\|(U-I)^3\psi_G\|\le C a^3$ follows by translating the original smooth source factors, discrete differentiation and the moment envelope. Take transverse exhaustion at each mesh and then the chosen magnetic subsequence for the native whole-plane response. Whenever that response is nonzero, the single-strip results, the joint gluing identity and the original normalization cannot all be reproduced by a sum of the two separately regularized shift generators.

The result identifies the cost of imposing a **complete lattice displacement** abruptly across an open face. It leaves infinitesimal local bond deformations and other edge counterterms available. Formula (5) itself lives on both strips and supplies no local density for the winding correction.

## Rim repair, the vacuum ratio and the remaining even response

There is an exact local rule for sliding the twist in time. With $T=D K D$ up to its Perron scalar, $K$ is a product of identical vertical factors, so commutes with every site permutation. Hence
$$
 U_I T U_I^{-1}=G_I T G_I,\qquad G_I=(U_I D U_I^{-1})D^{-1}.
$$
For the one-step cyclic strip on the transverse circle, $\log G_I$ is the difference of transverse bond sums on the common rims, each of bounded microscopic range. Its finite-segment version has the additional end-wrap bonds. Iterating across successive time steps places multiplicative factors on the intervening rim sheet and moves the twist to the final cut. This identity alone retains the suppressed matrix element at that cut.

Even the optimal bounded correction on a fixed-width rim fails. In the periodic strip example fix $w$ independent of $L$, with both strips wide enough to have an unaffected row of sites on each side more than $w$ steps from the shared rims. Choose the two observed spins in each native test pair on those two protected rows, at equal shift coordinate and transverse separation $d=2w+O(1)$. They lie outside the repair region. The unconditioned gap (2) is now at least $d_{\beta,w}>0$. Indeed the covariance after reflecting in the shift coordinate is for a pair connected by a length-$d$ straight path within the same half. Condition further on the spins off this path. The remaining path is a ferromagnetic chain of fixed length in uniformly bounded fields. Its endpoint covariance is uniformly positive: the conditional slope of each successive binary spin in its predecessor, after summing the suffix, is strictly positive by positive coupling, with a positive minimum on the compact field range. Removing this extra conditioning preserves the lower bound since the endpoint conditional means are increasing in the additional fixed spins and their distribution is associated. The width-$w$ version of the shielding, packing and martingale argument now separates the two *protected-spin* laws by $C_w e^{-c_w L}$, in both event probabilities and affinity. For a finite rectangle take the candidate pairs along the central portion of a straight lateral boundary away from its short end rims; a positive fraction suffices. The full-power uniform comparison is immediate for the periodic strips.

* For a stationary stochastic update (input and output row laws both $\pi$), suppose success requires exactly the prescribed shifted output on all protected spins, allowing arbitrary correlated resampling on the rim and configuration-dependent acceptance. The protected output subprobability on successes is dominated by the original protected law by stationarity, and by the unconditioned shifted protected law since each successful input has the specified output there. Its mass is therefore at most their pointwise minimum summed over protected spins, bounded by $C_w e^{-c_w L}$. No Markov locality of the update on the rim is needed.
* For any row matrix $B$ acting only in that rim, including correlated nondiagonal corrections, decompose the overlap $\langle \psi_F,B U_I^j\psi_G\rangle$ with the commuting protected-spin test projection $E$ from the proof. The native prepared state has exponentially small norm on $I-E$, and the shifted prepared state has exponentially small norm on $E$, by Hölder for $p>2$. Thus the absolute overlap is bounded by $C_{w,p}\|B\| e^{-c_{w,p}L}\|F\|_p\|G\|_p$. The same conclusion holds for an operator inserted before the permutation when its transformed support is confined to the stated rims. In particular optimizing the rim matrix over the entire operator-norm unit ball cannot pay the loss. By diagonal choice one can even let the protected distance $w=w(L)$ grow sufficiently slowly while the probability bounds still vanish faster than any fixed inverse power of $L$. No claim is made for an arbitrary prescribed diverging width.

The unconstrained positive vacuum correction illustrates what is still possible. In a finite section write $\tau$ for the patch shift and take $(U_I \psi)(s)=\psi(\tau^{-1}s)$. Then
$$
 V_I=M_{\Omega(s)/\Omega(\tau^{-1}s)}\,U_I,\qquad
 V_I(\Omega G)(s)=\Omega(s)G(\tau^{-1}s).
$$
This fixes $\Omega$, realizes the patch shift exactly on row magnetic readouts even on a vacuum leg, and preserves the group multiplication law. Its multiplier is a square-root Radon–Nikodym ratio for the *entire interacting row*. The rim estimates show what a bounded, localized, vacuum-preserving realization of this deterministic interior action would cost. For a diagonal correction $M_b$ based on a chosen rim sigma-field $\mathcal R$ with $\|b\|_{L^2(\pi)}\le1$, the exact maximum vacuum overlap is
$$
 \left\|\mathbb E_\pi\!\left[\left.
             \sqrt{(\tau_*\pi)/\pi}\ \right|\mathcal R\right]\right\|_2.
$$
Indeed the overlap is the $L^2(\pi)$ pairing with this conditional expectation. Ordinary $L^2$ size of a correcting multiplier can differ greatly from its uniform row operator norm. The bounded-rim exclusion does not estimate this last maximum for arbitrarily large multipliers, or preserve magnetic data merely by matching the vacuum overlap.

For two equal complementary periodic strips, exchanged by a transverse reflection, the full-row correction has a useful calibration identity on genuinely separated magnetic preparations. Let $\psi_F,\psi_G$ be even under that reflection and let $U\psi_G=e^{i\theta}\psi_G$. Such fixed-momentum tests are obtainable by translating magnetic probes on the circle and Fourier summing their preparations. The original vacuum is invariant under the reflection and $U$, so reflection exchanges $V_I$ and $V_C$, while $V_C=U V_I^{-1}$ and $U$ commutes with $V_I$. Exactly,
$$
 \frac{\langle\psi_F,(V_I-V_I^{-1})\psi_G\rangle}{2a}
 =\frac{e^{i\theta}-1}{2a}\,
             \langle\psi_F,V_I^{-1}\psi_G\rangle .                \tag{6}
$$
At fixed physical momentum $\theta/a$, the right side would give half the full derivative if the *zeroth-order* shifted mixed matrix element approached $\langle\psi_F,\psi_G\rangle$. No $o(a)$ comparison would be needed in this symmetric test. For a row readout with a smooth profile which vanishes near the patch edge, composition acts by the corresponding translated profile exactly. For a general preparation $G=P^m G_0$ with a fixed positive physical buffer, applying the partial shift after the native conditional prediction is not the same as translating $G_0$ in its own slab. The full-row vacuum ratio by itself does not prove the zeroth-order comparison or a local limit of $V_I$.
