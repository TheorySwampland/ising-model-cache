# Massive spin in the first moments of a local magnetic stress flux

Choose the actual contact-free, window-normalized tangent with \(K(r)\le C r^{-3/2}\), a single coordinate time normal, and strictly positive buffers on both sides of the stress. In the [full magnetic Hilbert space](full-spectral-flux.md) there is a symmetric shrinking original-spin tensor in the vacant slab with the full translation charges and strictly positive normal energy on every nonempty open face patch on nonvacuum states. Its two first moments of normal energy give the **two actual boosts**, and the first moment of the tangential momentum gives the **actual rotation**, on a common dense core in the entire massive subspace. This includes every massive spin and multiplicity. The previous scalar construction could choose its frame to give the true axial rotation. Requiring both boosts with that scalar orbital formula would give zero Pauli–Lubanski scalar; the [separated two-field experiment](separated-pair-spin.md) detects the missing spin in every mass window above the two-field threshold. Here the normal energy remains positive after incorporating spin.

The order of limits is the native limit in a fixed slab, followed by exhaustion of the plane. For first moments on the massive subspace the core consists of smooth momentum packets on compact positive mass windows with finitely many rest spins, and their graph closures as specified below. Such packets are magnetic Hilbert preparations; they may require approximating sequences of ordinary half-space words. The [magnetic domain theorem](magnetic-boost-domain.md) upgrades these first moments to all ordinary buffered magnetic words and identifies the massless part.

## The target in one massive sector

Use flat transverse measure \(d^2k/(2\pi)^2\), absorbing the shell density into the wave function. In the rotationless rest frame with integer spin \(s\), let \(E=(m^2+|k|^2)^{1/2}\). The physical self-adjoint generators are
\[
 J=-i\partial_\varphi+s,\qquad
 K_i=i(E\partial_i+\tfrac12\partial_i E)+B_i,\qquad
 (B_1,B_2)=s(k_2,-k_1)/(E+m).
 \tag{1}
\]
For completeness the scalar orbital part is the pullback of Lorentz action in invariant measure; the half derivative results from changing to flat measure. In the induced massive representation a rotationless boost section trivializes the shell over the plane and leaves constant rest spin in \(J\). Equivalently, the spin connection in (1) is rotationally equivariant, regular at rest and obeys \(\partial_1B_2-\partial_2B_1=-s/E\). This gives \([K_1,K_2]=-iJ\). It has rest-frame rotation character \(s\) and \(EJ-k_2K_1+k_1K_2=ms\). These formulas give the actual representation up to a shell gauge: the massive orbit is homogeneous with little group \(SO(2)\), whose character and multiplicity fix the covariant translation representation. The formula is used separately on spin characters with identity on multiplicity. See also [the rest-frame construction in 2+1 dimensions](https://nair.ccny.cuny.edu/LectureAG.pdf).

Let \(q=k'-k\), \(\bar E=(E+E')/2\), \(P=(1,(k+k')/(E+E'))\) and \(N=(0,-q_2,q_1)\). Both \(P,N\) are perpendicular to \((E'-E,q)\) in signature \((+,-,-)\). Write \(T_0^{\mu\nu}\) for the usual scalar crossed flux kernel of the [slab theorem](full-spectral-flux.md) in Minkowski indices and the above flat measure, before buffers and phases. At equal momenta \(T_0^{00}=E, T_0^{0j}=k_j\). For example
\[
 T_0^{00}=\frac{EE'+k\cdot k'+m^2}{2\sqrt{EE'}},\qquad
 T_0^{0j}=\frac{E k'_j+E' k_j}{2\sqrt{EE'}} .
\]
Choose a fixed length \(\ell>0\) and the unit spinor
\[
 z_m(k)=\left(\sqrt{\frac{E+m}{2E}},\,
                  \frac{k_1+i k_2}{\sqrt{2E(E+m)}}\right).
\]
For \(s>0\) let \(z_s=z_m^{\otimes 2s}\), for \(s<0\) take the conjugate tensor power of degree \(2|s|\), and set \(z_0=1\). Define
\[
 T^{\mu\nu}(k,k')=
      z_s(k)^* z_s(k')\,T_0^{\mu\nu}(k,k')
      -i\,\frac{s m}{2\bar E}(P^\mu N^\nu+N^\mu P^\nu)
                       e^{-\ell^2s^2|q|^2}.                             \tag{2}
\]
The length only affects finite-momentum-transfer measurements. Multiply all terms by
\(e^{-(d+t)E-(d-t)E'+iq\cdot w}\) between cuts at \(\pm d\). In the corresponding Euclidean tensor use \(A_{00}=-T^{00}, A_{0j}=-iT^{0j}, A_{ij}=T^{ij}\) for spatial \(i,j\), with this common multiplier. Both terms are symmetric tensors, have Hermitian Minkowski kernels at the midplane, and obey \((E'-E)T^{0\nu}-q_jT^{j\nu}=0\), hence Euclidean conservation off the sources. On the massless subspace use the previous scalar flux in its rotation-adapted frame, on the one-field subspace keep its scalar mass frame, and on the vacuum set the kernel to zero.

## Estimates and the three moments

The scalar Gram factor is an isometric compression: multiply a wave function by \(z_s(k)\), apply the scalar kernel tensored with identity, and compress back. All buffered operator bounds of the scalar kernel hold uniformly in \(m,s\). The added term has zero \(00\) component. Its flat unsmeared kernel is bounded by \(C/\ell\) uniformly, since \(m\le\bar E\), \(|P|\le2\), and \(|s q|e^{-\ell^2s^2|q|^2}\le C/\ell\). With positive reserve its scalar Hilbert–Schmidt bounds and all fixed spacetime derivative bounds follow by ordinary exponentially damped momentum integration, uniformly on the direct integral with multiplicity identity. Patch energy is the old positive sum of squares applied to \(z_s(k)u(k)\); the damped energy Fourier amplitude is real analytic in the face coordinate. If it vanishes on an open set, Fourier uniqueness gives \(z_s u=0\) and hence \(u=0\). This proves strict positivity on each nonvacuum vector after integration over an open patch. The tangential current contains the extra term displayed in (2).

Translation charges are unchanged in the full strong plane limit. For the Gram term use the isometric compression and the scalar strong limit. Integrating the added term with \(\chi(w/L)\) gives a kernel bounded by \((C/\ell)|\widehat{\chi}_L(q)|\) with bounded convolution norm; on each fixed spin it instead costs \(C|s|\int |q\widehat{\chi}_L(q)|d^2q=O(|s|/L)\). Dominated strong convergence over sectors finishes the argument.

At the midplane a first spatial moment on smooth packets acts by \(i\partial_{k'_j}\) on the kernel times the input, evaluated at \(k'=k\). This follows by integrating the phase against \(w_j\); at finite window one integrates the derivative by parts onto that product before applying the approximate identity. The buffer contributes the sandwich \(e^{-dH}(\cdot)e^{-dH}\), important since the boosts do not commute with \(H\). The scalar moment of \(T_0^{00}\) gives \(i(E\partial_j+\partial_jE/2)\) before this sandwich. The added contribution from its Gram factor is
\[
  i E z_s^*\nabla_k z_s=-sE(1-m/E)\nabla_k\varphi
      =s(k_2,-k_1)/(E+m).
\]
It reproduces the physical boosts. The first moment \(w_1T^{02}-w_2T^{01}\) of the Gram term gives the scalar orbital rotation plus \((k_2 B_1-k_1 B_2)/E=s(1-m/E)\). The added term contributes \(sm/E\): at equal momenta \(N=0\), and \(\partial_{q_1}N^2-\partial_{q_2}N^1=2\). The sum is exactly (1), including the sign of spin.

These moment limits hold in norm on the packet core. On each compact band \(m\ge m_0>0, |s|\le S\) the damped symbol in (2) and its first momentum derivatives are uniformly bounded. Rapid tails of \(\widehat{\chi}_L\) give strong convergence of the approximate identity first on smooth compact packets and uniform bounds from the transverse first Sobolev norm to the Hilbert norm, hence extension to its closure on that band. Spectral cutoffs in mass and spin commute with the actual Lorentz generators. Consequently taking the plane limit in successive invariant bands, then exhausting those bands, also recovers the sandwiched generators on their massive smooth domain; this last assertion keeps the indicated order of limits.

## Native realization and contact

Use the positive-reserve local magnetic polynomial approximation in both cut norms from [the prepared slab construction](yukawa-reflection.md#strong-approximation-on-a-time-slab). Apply it to this single bounded, covariant kernel family on the full magnetic space, with the two cuts and the polynomial footprint shrinking in stages. Reality and spin-flip symmetry can be imposed by averaging with their conjugates, since the true charges transform as the corresponding physical tensor moments; on the real OS form \(H,K_i\) are even and \(P_i,J\) odd under complex conjugation. The normal-energy sign and its strict patch property survive the average.

There is also a version carrying the [occupied-ball Ward contacts](crossing-laboratory-flux.md) on their original source class. In flat shell measure the buffered difference made by cutting (2) on \(|q|\le\epsilon\) tends to zero in operator norm uniformly on the full space. For the scalar Gram term dominate the scalar absolute kernel as in the [conserved improvement](conserved-slab-improvement.md); equivalently perform the cut on the scalar kernel before compression. For the added bounded kernel the squared scalar Hilbert–Schmidt cost is \(O_d(\epsilon^2)\) by direct transverse integration. Away from zero momentum transfer the double-divergence construction of that manuscript applies componentwise to the Euclidean conserved kernel, with its \(O(\epsilon^{-2})\) fixed-stage potential cost. The resulting shrinking symmetric original-spin term has vanishing Euclidean readings on compact strains, while it retains the new buffered kernel. Add the occupied conditional scores of the ball construction. They vanish on the preparations of an empty slab and give the stated genuine unit Ward variation inside their laboratory. This yields the open energy, massive boost and spin moments, and those conditional source contacts from the same tensor. The mass and spin resolutions are made in the Hilbert-space experiments, not in the support of the lattice insertion.
