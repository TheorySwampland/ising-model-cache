# The invariant spin carried by two widely separated magnetic preparations

Use an actual window-normalized critical magnetic tangent with nonzero regular covariance, with its [original moment hierarchy and clustering](../input/foundation.md) and its [positive-energy OS reconstruction](analytic-mass-ward.md#wightman-reconstruction-from-the-native-hierarchy). A white covariance contact is allowed. Fix one time normal, two transverse coordinates. Write \(H,P_1,P_2,J,K_1,K_2\) for the physical self-adjoint energy, momentum, spatial rotation and boosts in \(2+1\) dimensions. Our signs give the spin-zero boost \(iE\partial_{k_i}\) in invariant shell measure and spatial translation of a preparation by \(z\) acts by \(e^{-iz\cdot P}\). Define the commuting translation invariants
\[
 M=(H^2-|P|^2)^{1/2},\qquad W=HJ-P_2K_1+P_1K_2 .
\]
The second is the Pauli–Lubanski scalar. On a massive sector it is mass times rest-frame spin, since at rest it equals \(mJ\). The rotation group acts single-valuedly on the scalar magnetic hierarchy, so the massive spins are integers. These statements concern Poincaré representations of states, with no assumption of scale invariance.

Take two nonzero nonnegative smooth radial magnetic smears, each translated strictly inside the positive half-space; denote their one-field OS vectors by \(u,v\). Form the **ordinary two-field preparation** \(V_L\) by translating the second smear through transverse distance \(L\) in the first coordinate and taking their product. Use the original magnetic limit first, at each fixed \(L\). In this vector, the joint finite spectral measure of
\[
                   (H,P,W/L)
\]
converges weakly as \(L\to\infty\) to the joint law in \(u\otimes v\) of
\[
 \left(H_1+H_2,\ p_1+p_2,\ D\right),\qquad
 D=E_1(p_2)_2-(p_1)_2 E_2 .                                        \tag{1}
\]
Here \(p_i\) is two-dimensional transverse momentum on factor \(i\) and \(E_i\) its energy. The product law uses the actual one-field spectral measures in the given profiles. No asymptotic particle states or isolated mass pole are required.

Consequently, if \(m_*\) is the lower endpoint of the regular magnetic mass measure, **every** bounded open invariant-mass interval \(I\subset(2m_*,\infty)\) of positive length contains arbitrarily high positive and negative massive spins in the original spin-even Hilbert space. More precisely there are \(c>0\), \(E_0<\infty\) and \(b>0\) for which, eventually in \(L\),
\[
  \big\|{\bf1}_{\{M\in I,\ H<E_0,\ \pm W/M>cL\}}V_L\big\|^2\ge b       \tag{2}
\]
for each sign. The total norm tends to \(\|u\|^2\|v\|^2\). Thus even a bounded positive-energy, bounded invariant-mass experiment requires unbounded spin as the source separation grows. This gives a test of any construction purporting to implement rotations and boosts by first moments of local magnetic flux.

## The moment calculation in original magnetic states

Temporarily let \(F,G\) be finite linear combinations of smooth magnetic words supported strictly on the same positive side of the mirror. Let \(I_L(F,G)\) mean the OS vector of their native product after the indicated shift of \(G\). It suffices to use this bilinear notation on the actual word representatives. All Gram products of any fixed list of these expressions converge to the tensor-product Gram products. In the reflected expectation the two copies of the second laboratory shift together, and ordinary spatial clustering applies to the two complete reflected words. This remains true with all differentiated smears and after any fixed common transverse displacement and positive-time propagation on one side. In particular the relevant word norms stay bounded at every fixed derivative order.

On smooth positive-time words each generator acts by differentiating the common spacetime motion of all its smears. For time-plane rotations this uses the local OS rotation: for a small real Euclidean angle the word stays in the positive half-space, the local symmetric rotation there is the real-parameter exponential of the reconstructed boost (with the sign fixed above). Its derivative is obtained by differentiating the compact smooth smears in the OS norm, as follows also by differentiating their reflected Gram matrices. Subsequent derivatives still have strictly positive-time support. This identifies products of Lie generators on these words, including the closure of the central polynomial defining \(W\). For the local symmetric-semigroup formulation and boost convention see [the Euclidean generator construction](https://arxiv.org/abs/2010.10944). Spatial and temporal translations act by the ordinary sum of derivatives on the two groups. Relative transverse translation of the second group contributes \(LP_2^{(2)}\) to \(J\), \(LH_2\) to \(K_1\), and zero to \(K_2\), by conjugating the rigid vector fields. Hence, on representatives,
\[
 W I_L(F,G)= I_L\big((W_{\rm tot}+L D)(F\otimes G)\big).             \tag{3}
\]
On the right \(I_L\) is extended linearly to finite sums and \(W_{\rm tot}\) uses the ordinary sum generators on the two **unshifted** groups. The terms within the second group cancel in the coefficient of \(L\). Equation (3) precedes the use of clustering and does not approximate the interacting four-point function by a product at finite distance.

For every fixed \(n\), expansion of the ordered power of (3) gives
\[
 (W/L)^n V_L=I_L(D^n(F\otimes G))+O_{\mathcal H,n}(L^{-1}).
\]
All lower powers of \(L\) involve only fixed differentiated smears with bounded norms by clustering. Inserting \(e^{-tH-iz\cdot P}\) into the matrix element with \(V_L\) gives the Laplace–Fourier transform of the stated limiting translation measure weighted by \(D^n\). These finite signed translation measures have uniformly bounded total variation by Schwarz and are tight by a higher energy moment and the cone bound. Laplace–Fourier uniqueness therefore gives convergence also against compact continuous translation tests.

For clarity, no global Hamburger determinacy assumption on \(D\) is needed. The positive joint laws are tight by their bounded energy and second \(W/L\) moments. All powers of \(W/L\) are uniformly integrable at each fixed order by the bound at a higher even order. For any nonnegative compact translation test supported in \(H<E_0\), the moments in the last coordinate of every subsequential limit equal the moments of its proposed law. That weighted target has compact support since \(|D|\le 2 E_1 E_2\le E_0^2\). Its moments determine it. Exhausting the energy cutoffs proves (1).

## Positive weight in each window

On a one-field shell of mass \(m\), a radial nonnegative profile at positive time \(s\) has, up to the common normalization, wave function \(e^{-sE}A_f(m)\) in invariant measure \(d^2p/(2E)\), with \(A_f(m)=\int f(y)\sinh(m|y|)/(m|y|)\,dy>0\) for its unshifted radial shape. This follows by radial averaging of the Yukawa kernel. The white part vanishes between strictly separated halves. Thus each mass in the measured support contributes every open transverse momentum set. Choose two masses near \(m_*\) with sum strictly below an interior point of \(I\). At opposite transverse momenta along the second axis the invariant mass of the total is \(\sqrt{|p|^2+m_1^2}+\sqrt{|p|^2+m_2^2}\). Varying \(|p|>0\) reaches that interior point; there \(D\) has nonzero magnitude. Reversing the two momenta reverses its sign. The conditions persist on open neighborhoods of positive product spectral weight, with a common finite energy cutoff. Apply weak lower semicontinuity to those open conditions on the total variables in (1), then divide by the bounded positive total invariant mass. This proves (2), including when the one-field measure consists only of a massless atom. Centering the magnetic word has no effect on these positive-mass projections.

The gap for the stress construction concerns precisely these states: a scalar orbital formula for all rotation and boost generators on the massive fibers would give \(W=0\), contradicting (2). The [local spin-dependent flux](massive-spin-flux.md) supplies the additional moments on resolved massive sectors.
