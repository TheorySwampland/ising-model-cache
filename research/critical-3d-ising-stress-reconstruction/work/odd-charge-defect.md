# A six-magnet test for the stress charge without odd-scalar simplicity

Assume a contact-free actual magnetic tangent with \(K(x)=A|x|^{-2\Delta}\), \(1/2<\Delta<3/2\), the unitary conformal radial magnetic theory and the bounded spherical two-magnet translation measurement of [radial translation primary](radial-translation-primary.md). Let \(J\) be the coupled dimension-three primary with the unit two-source translation normalization, realized by the [scalar-subtracted lattice quadrupole](scalar-subtracted-quadrupole.md). The conclusions below concern this particular normalized tensor. No spectral simplicity assumption on the odd magnetic sector is made.

In the unit radial Hilbert space use \(\|\Phi(0)\|^2=A\). Fix any \(0<r<1\) and define the three odd vectors
\[
 q_\nu=-\int_{|x|=r}n_i J_{i\nu}(x)\Phi(0)\,dS_x,\qquad
 {\cal E}=\frac{1}{6\Delta A}\sum_{\nu=1}^3\|q_\nu\|^2-1 .                \tag{1}
\]
All these readings are on separated insertions. The quantity \({\cal E}\) is nonnegative, independent of \(r\), and equal to
\(\sum_\nu\|q_\nu-\partial_\nu\Phi(0)\|^2/(6\Delta A)\).
It can be measured by the original spins with two quadratic insertions and two single magnets, taking first the lattice and then the splitting limit, or a common slow diagonal. The squared norm pairs the fixed shell and its Kelvin image. The magnet at infinity in this notation can be moved to a finite point by a fixed conformal change of coordinates applied to the continuum magnetic probes before their lattice lift.

The following conditions are equivalent:

* \({\cal E}=0\).
* The unit relative translation charge of this primary on **four** distinct external magnets is correct when the velocity equals a fixed constant around one pin and vanishes around the other three, for all exterior triples and polarizations.
* Its native quadratic tensor, with the local scalar trace contact, gives the full translation Ward distribution on every finite ordinary magnetic word, including all simultaneous collisions.

Thus a *single reflected six-magnet equality*, or the relative-translation part of the fourth-order Ward test, suffices throughout \(1/2<\Delta<3/2\). Neither equality has been established for every actual conformal tangent. Below dimension one (1) measures only mixing with other scalar primaries. At and above one it also tests a possible vector-primary contribution.

## Which odd states the charge can see

At a fixed positive clearance, adjoining a separated scalar magnet is bounded between strictly nested radial balls by the [buffered point estimate](buffered-point-stress.md). Therefore the vectors in (1) exist, have the indicated native approximants, and belong to the closed span of three-field states. Indeed the strong quadratic approximation to \(J\) on a small observing ball stays strong after adjoining the central magnet, uniformly on the compact shell by rotations and nesting; integration and smooth quadrature preserve convergence. Conservation gives radius independence in the empty annulus. Scaling gives energy \(\Delta+1\) and rotation gives spin one. Pairing against one exterior magnet gives the unit two-source derivative, hence the projection onto the three first derivative states of \(\Phi\) is exactly \(\partial_\nu\Phi\). Their Gram matrix is \(2\Delta A\,\delta_{\mu\nu}\) by the conformal algebra. This proves the positive formula for (1).

The four-source test annihilates \(q_\nu-\partial_\nu\Phi\) on the Kelvin images of all exterior magnetic triples. It also annihilates it on all one-field preparations by the two-source normalization. The derivative state is in the closed one-field span by difference quotients. The orthogonality therefore forces the vector itself to be zero. Conversely a vanishing vector gives every buffered constant-translation charge by radial pairing. This test only uses finite, separated shells and ordinary magnetic states.

The same flux calculation identifies the local trace term, even when \(\Delta\ge1\). The scalar dilation flux \(-\int n_i x_j J_{ij}(x)\Phi(0)dS_x\) is radius independent by traceless conservation. Write it as \(\Delta\Psi\). It is an odd scalar of dimension \(\Delta\), necessarily primary at this dimension by unitarity. In the scalar channel of \(J\Phi\), conservation of the scalar–scalar–tensor three-point function kills every primary except dimension \(\Delta\), as in [the collision proof](radial-magnetic-collision.md#the-odd-radial-product). Pairing against any such scalar \(S\), the leading quadrupole coefficient is \(-3\Delta A_{\Psi S}/(8\pi)\) by this dilation integral. The constant translation integral of the next order in the same three-point function gives the two-point derivative of \(\Psi\) with \(S\), by the [two-pin traction calculation](radial-translation-primary.md#normalization-and-the-distribution-at-two-external-magnets). Thus the projection of \(q_\nu\) onto the full scalar-derivative subspace is \(\partial_\nu\Psi\). The only other allowed spin-one states at energy \(\Delta+1<5/2\) are spin-one primaries of that dimension. Consequently \({\cal E}=0\) implies \(\Psi=\Phi\) and excludes this additional vector. The affine part of a general velocity around a pin then gives \(+(\Delta/3)\operatorname{div}v\) times the ordinary moment in the inward-boundary integral. Only the leading scalar couples at this order; after its subtraction the radial spectrum has gap at least \(\min(1,2-\Delta)>0\) above \(\Delta\). The lattice scalar trace contact cancels exactly that affine term.

## Extending the collision estimates up to \(\Delta<3/2\)

The Ising pairing inequality gives a useful independent spectral bound. On the entire odd magnetic radial sector,
\[
                                  D_{\rm rad}\ \ge\ \Delta .
\]
For an odd magnetic point word \(F\) strictly inside a radial sphere, with its points distinct, consider \(\|\lambda^{D_{\rm rad}}F\|^2\) for \(0<\lambda\ll1\). A reflected pairing has at least one cross edge between the odd word and its reflected copy. After dilation and Kelvin factors an internal edge on either copy has fixed covariance, whereas a cross edge costs \(O_F(\lambda^{2\Delta})\): its dimensionless denominator tends to one and each endpoint contributes \(\lambda^\Delta\). Therefore the norm squared is \(O_F(\lambda^{2\Delta})\). The argument also works for compactly smeared words by the integrable internal pair majorants, including overlapping slots, and by linearity for finite sums. The spectral theorem excludes any projection below \(\Delta\) on this dense odd subspace. Positivity extends the bound to its closure. It applies in particular to a signed angular integral of the even lattice-limit quadrupole times a single magnetic pin.

This removes the restriction \(\Delta<1\) in the small-annulus estimate for the [six-magnet criterion](scalar-subtracted-quadrupole.md#a-six-magnet-sufficient-condition-for-the-complete-native-ward-distribution). The required buffered six-point bound there follows from time summability and inversion for every \(\Delta>1/2\) by [buffered point stress](buffered-point-stress.md#putting-both-scalar-magnets-between-the-two-quadrupoles). Use \(d_i=\min(1,\min_{j\ne i}|p_i-p_j|)\) and an isolated shell \(s\lesssim|x-p_i|\lesssim 2s\ll d_i\) outside the splitting core. At the observing radius \(8s\), the shell smeared with the difference of the tensor mask from its value at \(p_i\) costs \(C s^{1-\Delta}\|\nabla_x h\|_\infty\). Transfer this **odd** state to the \(d_i/4\) sphere. The just-proved spectral bound improves the cost to \(C s\,d_i^{-\Delta}\|\nabla_x h\|_\infty\), summable for the whole stated dimension range. The constant-mask shell is spin two and gains \((s/d_i)^{5/2-\Delta}\) on top of \(C d_i^{-\Delta}\). For the innermost ball \(s=O(r)\) the three-mark reflected integral has the same bounds at scale \(r\) by pairing domination, and the same odd-sector transfer applies. Pair with the remaining exterior magnets using their reflected estimate \(C_n\prod_{j\ne i}d_j^{-\Delta}\). In the outer region the integrated bound stays \(C_n(1+\sum_i|\log d_i|)\prod_i d_i^{-\Delta}\), integrable for \(2\Delta<3\) by the nearest-neighbor graph estimate. Regions where the stress and two pins lie within the splitting scale have total absolute reading \(O_n(r^{3-2\Delta})\). These latter two estimates already use only \(2\Delta<3\). Thus the same explicit native estimator converges to the principal-value distribution on all joint tests; its conditional-spin trace contact converges to the sum of pinned ordinary moments under the same contact-free majorant.

For the Ward divergence at multiple diagonals one need not take absolute values of *individual* pinned derivatives. Off the diagonals the buffered charges and affine flux give the usual distributional identity. Multiply it by \(\chi_\epsilon(\mathbf p)=\prod_{i<j}\chi(|p_i-p_j|/\epsilon)\), with \(\chi=0\) below one and one above two. In the divergence test let \(v_i\) denote the joint vector test evaluated at stress coordinate \(p_i\), all magnetic coordinates held fixed. Terms from differentiating a given pair cutoff combine as \(m(\mathbf p)(v_i-v_j)\cdot\nabla_{p_i}\chi(|p_i-p_j|/\epsilon)\) times the other cutoffs. Since \(|v_i-v_j|\le C|p_i-p_j|\), their integral tends to zero by the integrability of the ordinary moment and shrinking support. The remaining terms pass to the distributional derivatives of \(m\) by dominated convergence. The left-hand principal-value estimates involve only mask derivatives in the stress coordinate, so they are uniform under this purely magnetic cutoff. This proves the full Ward identity and completes the equivalence.

## Why the pair calibration alone can miss odd mixing

For an algebraic comparison, take two independent identical copies of a simple-odd conformal magnetic theory in the above range below one, each with its own coupled conserved primary. Observe \(X=a\Phi_1+b\Phi_2\) with \(a,b>0\). The copywise quadrupole components project with weights \(a^2,b^2\). The mixed two-copy product cannot contribute a spin-two state at three: its first spin-two level has energy \(2\Delta+2>3\). The pure-copy magnetic projections have equal norm by the copy symmetry. Thus the canonical projected \(J\), normalized on the *observed* two-point function, acts on \(X\) by the derivative of
\[
 \Psi_X=\frac{a^2+b^2}{a^4+b^4}(a^3\Phi_1+b^3\Phi_2),\qquad
 {\cal E}_X=\frac{a^2b^2(a^2-b^2)^2}{(a^4+b^4)^2}.
\]
It passes the two-magnet normalization for every choice of weights. Equal weights give zero defect despite the ambient degeneracy. Unequal weights give a positive defect for this quadrupole; the tensor translating both copies with unit coefficient is a different combination. This tensor-product calculation concerns possible mixing in the conformal reconstruction and makes no assertion that the product is a tangent of the nearest-neighbor Ising model.

## A criterion using only unnormalized magnetic readings

One can start with the conformal magnetic hypotheses alone and use the [four-point atom test](axial-quadrupole-atom.md) to supply the normalized primary. In its notation let \(p_0\) be the even quadrupole's endpoint weight for a unit traceless polarization, \(b_\Delta=2^{3-2\Delta}(2/15)\), and \(\lambda=-3\Delta A/(8\pi)\). For \(p_0>0\), use the **unnormalized** strong quadrupole limit \(S\) in the shell integrals defining \(q^{(0)}_\nu\), and set \(G=\sum_\nu\|q^{(0)}_\nu\|^2\). Strong convergence after adding the separated central pin ensures these reflected six-magnet readings exist on the same tangent. Since the normalized \(J=(b_\Delta\lambda/p_0)S\), the two magnetic measurements obey
\[
                  b_\Delta^2\lambda^2 G\ \ge\ 6\Delta A\,p_0^2 .
\]
Equality is exactly the criterion in (1). Together \(p_0>0\) and equality characterize the full Ward action of this particular magnetic pair-primary construction, without an independently postulated stress measurement or odd-scalar simplicity. The first condition distinguishes an atom from accumulation at the unitarity threshold; the second fixes the charge on the odd field rather than just its one-magnet projection. They have not been proved for the critical lattice tangent.

## Size of a failed charge test

Rotational covariance gives \(\|q_\nu-\partial_\nu\Phi\|^2=2\Delta A\,{\cal E}\) for each unit component. Thus on a shell of physical observing radius \(b\), the error of its relative unit translation on any buffered exterior preparation of reflected norm one is at most \(b^{-(\Delta+1)}\sqrt{2\Delta A\,{\cal E}}\). The supremum over the full exterior radial unit ball attains this norm.

Below dimension one there is also an error formula *through* the magnetic collisions. Put \(\eta=\Psi-\Phi\); it is an odd scalar primary combination with \(\|\eta\|^2=A{\cal E}\). The native tensor here includes the usual trace contact built from \(\Phi\). On a product of smooth ordinary magnets its reading minus the unit Ward target is
\[
 -\sum_i\left\langle
  \eta\!\left(v\cdot\nabla f_i+(1-\Delta/3)(\operatorname{div}v)f_i\right)
  \prod_{j\ne i}\Phi(f_j)\right\rangle .
\]
Indeed the punctured charge gives \(v\cdot\nabla_i m_i^\eta\) in the difference and the uncanceled affine flux is \(+(\Delta/3)(\operatorname{div}v)m_i^\eta\). The mixed primary is defined by its radial pairings; the derivative integrability estimate for \(\Delta<1\) in [the simultaneous collision proof](radial-magnetic-collision.md) justifies integration by parts. The small-annulus estimates for the native principal value use the six-point bound, irrespective of the value of the defect. This identifies what the measured tensor does even when the six-point equality fails.

The mixed term also defines an entire functional of compact smooth sources. For a fixed distinguished \(\eta(p)\), choose its nearest ordinary pin at distance \(d\) and observe on the \(d/4\) sphere. Its state costs \(C\sqrt{A{\cal E}}\,d^{-\Delta}\); the single fixed exterior pin and the others integrated outside this distance cost at most \(C^n\sqrt{(2n-1)!!}(1+d^{-\Delta})\) by the reflected integrated estimate in [the finite-source proof](entire-magnetic-ward.md). Integrate \(d\) on a bounded box and sum over the nearest-pin choices. The order-one reading with no spectators vanishes by parity. Thus at a real or complex source \(J\) the exact unnormalized response error is
\[
 -\left\langle\eta\!\left(v\cdot\nabla J+
            (1-\Delta/3)(\operatorname{div}v)J\right)e^{X(J)}\right\rangle .
\]
It is bounded by a constant times \(\sqrt{\mathcal E}\) uniformly on bounded sets of sources, velocities and their first derivatives on a fixed compact box. This estimate for a nonzero measured error does not assume that the lattice tangent takes any particular value of \({\cal E}\).
