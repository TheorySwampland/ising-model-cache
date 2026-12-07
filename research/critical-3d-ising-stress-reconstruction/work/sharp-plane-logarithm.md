# Sharp magnetic energy of the true plane Hamiltonian

Take the surface-smear magnetic selector of [regional deformations](regional-deformation-bracket.md), with native positive row transfer \(P\) normalized at its Perron value. Use \(R=1/a\), the exact single-window coefficient \(b\), row trace \(S_R(f)=bR\sum_y f(y/R)Z_y\), and write \(\epsilon=bR^2\), \(s_a=a/\epsilon^2\) as in [the dipole contact](plane-dipole-contact.md). The sharp-time fields converge in all finite moments on this selector. For any real row polynomials \(F(S_f),G(S_g)\), set
\[
 \mathcal D(F,G)=\sum_{i,j}\left(\int_{\mathbb R^2} f_i g_j\right)
      \mathbb E[\partial_i F(\varphi_f)\partial_j G(\varphi_g)].
\]
The **true** unbuffered plane generator has the following finite UV limit in the original spin state:
\[
 \lim_a s_a\langle F(S_f),(-\log P/a) G(S_g)\rangle
          = c_H\,\mathcal D(F,G),\qquad 0<m_*/2\le c_H<\infty .
 \tag{1}
\]
The exact coefficient \(c_H\) depends only on original two-point correlations. It need not be identified with the coefficient \(m_*/2\) of the one-step generator. This result resolves the large transfer energies missed by an estimate with positive buffers on both sides. More generally every continuous spectral multiplier divided by \(1-\lambda^2\) that grows at most as a fixed inverse power of \(\lambda\) and has a finite continuous limit at 1 has the corresponding limiting reading, as specified below.

## The finite time spans determine a positive measure

For positive integers \(k\), let
\[
 M_k(z)=G(0,z)-G(2k,z),\qquad m_k=\sum_z M_k(z),\qquad m_0=0 .
\]
Condition on the middle row \(A\) and compare rows at distances \(\pm k\). Their spin differences are conditionally centered and associated, with mean conditional covariance \(2M_k(z)\ge0\) exactly as in the [one-step proof](plane-dipole-contact.md). They also give \(\sum_z M_k(z)\le C k\): sum the differences over a planar square with unit coefficients. Gaussian domination for the flow through the \(2k\) vertical bonds per column bounds the variance by \(Ck\) times the square's area. After division by area and exhaustion the nonnegative covariance gives the estimate. For fixed \(k\) the block proof of the conditional plane central limit depends only on association, summability, ergodicity and boundedness of the underlying spins. It applies at this span, with \(m_*\) replaced by \(m_k\), including convergence of the conditional second moments in every finite \(L^p\).

Reversibility yields
\[
 \langle F,(I-P^{2k})G\rangle
 =\tfrac12\mathbb E[(F(B_k)-F(B_{-k}))(G(B_k)-G(B_{-k}))],
\]
where the row fields are at the indicated rows. Taylor expand both differences about their middle-row fields. Each trace increment costs \(O_{p,k}(\epsilon)\) in \(L^p\), by the same Gaussian-domination flow. The second-order Taylor remainders cost \(O_{F,k}(\epsilon^2)\) by uniform sharp field moments. The conditional covariance limit just obtained gives
\[
          \epsilon^{-2}\langle F,(I-P^{2k})G\rangle\longrightarrow m_k\mathcal D(F,G).
 \tag{2}
\]
Define the finite signed spectral measures on \([0,1]\)
\[
 \nu^{F,G}_a(d\lambda)=\epsilon^{-2}(1-\lambda^2)
                                \langle F,E_P(d\lambda)G\rangle .
\]
Their variations are bounded by polarization or positive-measure Schwarz using (2) at \(k=1\). Normalize one nonzero real linear trace to have \(\int f^2=1\). The corresponding positive measures converge weakly to one measure \(\nu\), of mass \(m_1=m_*\), determined by
\[
                 \int\lambda^{2j}\,d\nu=m_{j+1}-m_j,\qquad j\ge0 .
\]
Indeed (2) gives convergence of these moments and polynomials in \(\lambda^2\) are uniformly dense on \([0,1]\). The same calculation now gives \(\nu_a^{F,G}\Rightarrow\mathcal D(F,G)\nu\) for every pair of row polynomials. It remains to show that \(-\log\lambda/(1-\lambda^2)\) can be integrated through zero uniformly in the mesh.

## Uniform inverse moments from finite propagation under conjugation

First use a stationary cylinder with finite transverse section containing all old sites and their finite neighborhoods, and its symmetric transfer, still denoted \(P\). Its spectrum lies in \((0,1]\) and its Perron vector is \(\Omega\). A diagonal row multiplier represents the vector obtained by applying it to \(\Omega\). For an integer \(l>0\) set \(\alpha(X)=P^{-l}XP^l\). Each \(\alpha(Z_y)\) has norm bounded by a constant depending on \(l\) and is supported on a bounded lattice neighborhood of \(y\) of radius \(O(l)\). Indeed transfer conjugations comprise two layers of commuting bounded diagonal nearest-neighbor gates and one layer of invertible one-spin gates. At a fixed number of steps only gates meeting the growing local footprint survive. The constants and support do not depend on the transverse section. This use of inverse transfer at a single primitive spin introduces no extensive cut.

Let \(X_i=S_R(f_i)\) denote the diagonal row matrices and \(Y_i=\alpha(X_i)\). Within each species all the matrices commute. Any nested commutator of \(d\ge2\) primitive smears involving both species has operator norm at most
\[
                         C_{d,l,\mathbf f}\epsilon^2 (bR)^{d-2}.            \tag{3}
\]
After expanding the sums over the \(d\) sites, a nonzero term must have connected overlap graph of its bounded local footprints. This follows by induction from the outer bracket between two subexpressions. With \(O(R^2)\) choices of the first site, the remaining choices are bounded in number by a constant depending on \(d,l\); every coincident choice is included. Each term costs \(C_l^d(bR)^d\) times a commutator constant. This proves (3).

For every fixed real word \(W\) in the row smears, and every fixed integer \(s>0\), one has
\[
       0\le\langle W\Omega,(P^{-s}-P^s)W\Omega\rangle\le C_{W,s}\epsilon^2 .
 \tag{4}
\]
Use induction on word degree, *simultaneously for all fixed exponents*. At degree zero it holds since \(P\Omega=\Omega\). At lesser degrees the induction implies uniform bounds on \(\|P^{-s}W_{<}\Omega\|\) by applying (4) at \(2s\), using the ordinary row moment bound for the forward term. At degree \(n\) the middle of (4) is exactly
\[
                 \langle\Omega,[W,\alpha(W)]\Omega\rangle,\qquad l=s .
\]
This is because \(W\) is real diagonal and the adjoint transfer of the conjugated product against the left vacuum supplies \(P^s\). Expand the commutator of the two products by Leibniz. Every term already has a mixed bracket. Reorder all surviving bare \(X\)'s to the left, all bare \(Y\)'s to the right, keeping mixed brackets in the middle. Each swap uses \(AB=BA+[A,B]\); a new bracket either vanishes between commuting pure variables or is again a mixed nested commutator. The process terminates by degree in the number of factors and then by inversion count of the three groups. Every term has at least one mixed bracket, absorbing at least one variable of each species, so each bare outer word has degree at most \(n-1\). The product of the middle norms is bounded by \(C\epsilon^2\) by (3), since both \(bR\) and \(\epsilon\) are bounded. On the left use the uniform ordinary moment bound on the lower-degree \(X\) word. On the right a bare \(Y\) word applied to the vacuum equals \(P^{-s}W_{<}\Omega\), already covered by the lower-degree induction. Positivity gives the lower bound. This proves (4), also for finite linear combinations by Schwarz in the positive form.

All bounds can be made uniform in the finite section: even magnetic moments with absolute test envelopes are at most their infinite-free counterparts by free cylinder exhaustion and Griffiths inequalities. At fixed mesh and compact spin supports, all nonnegative integer transfer moments have their unique infinite-free limits, so the finite-section spectral measures converge weakly there to the ordinary infinite-row measures. Truncate the nonnegative continuous extended multiplier \(\lambda^{-s}-\lambda^s\) at a finite height, then apply monotone convergence. Thus (4) survives in infinite volume and puts the row polynomial vectors in the domains of every fixed inverse power there. In particular
\[
        \int_{(0,1]}\lambda^{-s}\,d\nu^{F,F}_a\le C_{F,s}
\]
for any fixed \(s\), by comparing \((1-\lambda^2)\lambda^{-s}\) with \(\lambda^{-l}-\lambda^l\) for a sufficiently large integer \(l\). There is no zero atom for these states. Schwarz transfers the weighted variation control to cross measures. This original-state estimate pays the full energy tail rather than discarding it with a time buffer.

## The logarithmic coefficient and its realization by finite layers

Higher inverse moments now give uniform integrability of every multiplier specified after (1), applied to the measures \(\nu^{F,G}_a\) (the multiplier tested on \(\nu_a\) is the original one divided by \(1-\lambda^2\)). This proves (1) with
\[
 c_H=\int_{(0,1]}\frac{-\log\lambda}{1-\lambda^2}\,d\nu(\lambda),\qquad
 \left.\frac{-\log\lambda}{1-\lambda^2}\right|_{\lambda=1}=\tfrac12 .
\]
There is a positive-term computation entirely in the unchanged lattice two-point function:
\[
 c_H=\frac12\sum_{n\ge1}\frac1n
                \sum_{k=1}^n(-1)^{k+1}\binom nk\,m_k .
\]
In fact the inner value is \(\int(1-\lambda^2)^{n-1}\,d\nu\ge0\), by the moment relations or the binomial identity for \((1-\lambda^2)^n\). The series follows from the logarithm expansion. Its tail past \(n=L\) is \(O_j(L^{-j})\) for each fixed integer \(j\): bound \((1-\lambda^2)^{n-1}\le C_j n^{-j}\lambda^{-2j}\) for \(n\ge2\) and integrate the finite inverse moment. This also gives \(c_H\ge m_*/2\). Neither a time continuum approximation nor a measured critical exponent enters the coefficient.

The term indexed by a fixed \(k\) is measurable on two native rows at separation \(2k\), with the middle-row conditioning used only in the proof. Consequently the plane coefficient and the sharp magnetic strain form can be reconstructed by taking limits of finite-layer measurements in shrinking physical thickness; at each stage first fix the number of microscopic layers. For example the local double-commutator charge of [the dipole contact](plane-dipole-contact.md#two-commutators-and-a-strictly-local-face-comparison) uses the same derivative contraction and has coefficient \(c_{\rm flip}\); the Dirichlet form of the true Hamiltonian has the precisely measured coefficient \(c_H\) in (1). The latter is a sharp-row form, not a new operator-valued local density of \(-\log P/a\) on all bulk magnetic states. The Ward-scale finite part and its lateral flux remain to be reconstructed.

## The exact Hamiltonian at the original Ward scale on spatially separated sharp preparations

There is an unscaled consequence, including a strictly nonzero separated force derivative. Suppose the smooth transverse supports making up the word \(F\) and those making up \(G\) are separated from each other in one transverse coordinate \(w\), with a fixed positive projection gap. Each group may have any internal coincidences. For every fixed positive integer \(p\), for the **exact** Hamiltonian \(H_a=-\log P/a\) with no transfer buffer on either external state,
\[
 \langle F,H_a^p G\rangle
   =\left\langle F,\left(\frac{1-P^2}{2a}\right)^p G\right\rangle
         +O_{p,F,G}(a)
   \ \longrightarrow\ (-1)^p\left.\frac{d^p}{dt^p}
                \mathbb E[F(\varphi(0))G(\varphi(t))]\right|_{t=0}.
 \tag{5}
\]
The time reflection makes the odd limit zero; at \(p=1\) the whole left side is \(O(a)\). For two linear nonnegative nonzero sharp probes with disjoint compact supports, subdivide their masks into finitely many pairs of small patches separately ordered along either of the two transverse coordinates. At \(p=2\) the right side becomes the strictly negative number
\[
             \int f(u)g(v)\frac{K'(|u-v|)}{|u-v|}\,du\,dv .
\]
Strict negativity uses the nonzero regular Yukawa mixture. The time-second-difference value was previously visible in the [shrinking-buffer patch measurement](pair-locality.md). Formula (5) tests the actual logarithm and its powers directly on the unshifted sharp preparations.

For the estimates let \(M_R(z)\) be the *ordinary* expectation when the entire \(G\) group has been translated by the lattice vector \(z\), with \(F\) fixed. Write \(e\) for the normal time and \(E=\tau_{2e}\). For nonnegative temporal shifts, \(M_R(je)=\langle F,P^j G\rangle\), and \(M_R(-je)=M_R(je)\) for these real sharp row words. On a whole small physical neighborhood of the transverse-separation configuration and for each fixed \(j\),
\[
                        |(1-E)^j M_R|\le C_{j,F,G}a^j.                 \tag{6}
\]
Choose the sign of \(w\) consistently with the transverse ordering, using the opposite diagonal time direction as necessary. Write \(E=DV\), with \(D=\tau_{2(e+w)}\), \(V=\tau_{-2w}\). A full step in the face-diagonal direction \(e+w\) has positive-transfer representation as in [the positive-repeat difference calculation](pair-locality.md#the-second-time-difference-at-lateral-separation); the two groups have projected gap \(cR\) there. Even if a shift is toward the cut instead of away, extract its integer power on the available gap and retain half the gap. A \(k\)th forward difference in that diagonal costs \((C k/R)^k\) for \(k\ll R\), from \(\sup_{0\le\lambda\le1}\lambda^{cR}(1-\lambda)^k\); using two steps changes \(C\). The undifferentiated reflected state norms are bounded by the ordinary row-word \(L^2\) norms. Expand \(1-E=(1-D)+D(1-V)\). The \(l\) transverse differences in each term of its \(j\)th power translate all the smooth transverse profiles of \(G\) on the same row. Dividing them by \(a^l\) gives a bounded row preparation in all fixed moment norms: use the ordinary translation integral remainder of order \(l\) for the product of profiles, or differentiate each smooth magnetic smear by the product rule. Its supports retain the diagonal gap. The remaining \(j-l\) diagonal differences pay \(a^{j-l}\). This proves (6) without any mesh-scale differentiability assumption on an individual spin correlation.

On a fixed compact interval of relative normal times in this neighborhood, the values \(M_R\) converge to the two sharp-word tangent moments, also along varying lattice shifts converging to a fixed physical shift: the moving planar measures obey the uniform surface bound and weak-convergence hypotheses of the [native surface theorem](regional-deformation-bracket.md#native-surface-smears). Equivalently first smooth the rows in the normal direction with uniformly vanishing moment error. Estimate (6) through order \(p+1\) then identifies the limits of the divided order-\(p\) differences with the ordinary derivative of this limiting function. For instance interpolate the divided differences linearly on the mesh of step \(2a\); (6) gives local equicontinuity and boundedness at each order, and discrete integration by parts identifies each uniform cluster limit with the distributional derivative. This also proves the required differentiability. The \(p=1\) rate follows from the centered second difference at zero using time reflection.

For uniformity at high difference order do not differentiate the smooth tests many times. Instead let \(A=\tau_{w+e}\) and \(B=\tau_{w-e}\), so \(E=AB^{-1}\). Factor
\[
          (1-E)^j=B^{-j}\big[(1-A)-(1-B)\big]^j .
\]
In each binomial term retain the larger of its two pure good-direction differences, of order at least \(j/2\). Expand the smaller difference in translated group configurations at coefficient cost at most \(2^j\). For all these translations of \(O(j)\) lattice steps the projected gap persists in the retained direction when \(j\ll R\). The same positive-transfer bound applies to every resulting matrix element, with uniform norm of the translated words; no joint spectral representation for the two diagonal transfers is used. Consequently
\[
                  |(1-E)^j M_R(0)|\le C_{F,G}4^j(C j/R)^{j/2}.       \tag{7}
\]
Both (6) and (7) measure ordinary magnetic moments; direction changes only use the actual coordinate-diagonal reflection positivity.

Expand \((-\log\lambda)^p=2^{-p}\sum_{j\ge p} c_{j,p}(1-\lambda^2)^j\) by multiplying the \(p\) scalar log series, so \(c_{p,p}=1\), \(0\le c_{j,p}\le C_p j^{p}\). Truncate at \(n=\lfloor R^{1/4}\rfloor\). In the original matrix element, before division by \(a^p\), the absolute tail costs \(C_{p,q}\epsilon^2 n^{-q}\) for any fixed \(q\), by the higher inverse moments following (4) applied to \(\nu_a^{F,G}\) and the bound on \((1-\lambda^2)^{j-1}\) above. Take \(q\) large enough to make this \(O(a^{p+1})\). For the retained terms \(p<j<J\) use (6), with fixed \(J\) chosen large compared with \(p\). For \(J\le j\le n\), (7) gives \(C_{F,G}(C'R^{-3/8})^j\); the sum with the polynomial coefficients is \(O(a^{p+1})\) on increasing \(J\) if necessary. This gives the error asserted in (5). At zero transverse separation these cancellations need not hold and the positive sharp contact in (1) remains. Reconstructing a local tensor from the whole-plane Hamiltonian at the ordinary normalization still requires its spatial allocation and its scalar and shear mixing.
