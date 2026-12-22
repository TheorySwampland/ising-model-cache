# Tuning the magnetic contact independently of separated shear

The same set of microscopic flips can be used to prescribe two different data of a face. One is its equal-time translation contact. The other is the coefficient of its source-free, two-spin point-split response. Previously the normalization of the one-step velocity fixed both at once, leaving a factor $s_R=\chi_R/R^2$ in the exterior response. Here a two-step velocity changes that conclusion **on the original lattice**. All charges below use the original critical coupling and magnetic normalization, without modifying the state.

## Two moments of the original transfer

In the symmetric row representation put
$$
 V^{(j)}_y=(T^j Z_y T^{-j}-T^{-j}Z_yT^j)/2,\qquad
 V_y=V^{(1)}_y,\qquad D_y=V^{(2)}_y-2V_y .
$$
These real skew matrices act within a fixed number of transverse lattice steps of $y$. This follows by conjugation through the diagonal and single-site gates of each original transfer. Their finite spin-matrix formulas stabilize in the interior of the transverse exhaustion. For a translate of such a matrix $O_y$ define
$$
 c(O)=\sum_z\langle[O_y,Z_z]\rangle_\Omega .
$$
Only finitely many offsets enter. This is a native, finite-footprint expectation: with one outgoing transfer step, a local matrix $A$ has scalar representative $(AT)(s,t)/T(s,t)$. Its spin-basis transitions change only a bounded number of spins in the first row, with uniformly bounded ratios of weights. For an even matrix this gives a bounded even spin function. Mean values and ordered matrix elements here always refer to the original row process at fixed mesh.

There are two strictly positive, model-fixed constants
$$
 c(V)=\gamma=2[\coth(2\beta_c)-G(e_0)],\qquad c(D)=m_1>0 .
 \tag{1}
$$
For clarity, in a periodic section with $N$ row sites, $S_Z=\sum_y Z_y$, the vacuum average of $[V^{(j)}_{\rm tot},S_Z]$ divided by $N$ is $N^{-1}\sum_r(r^{-j}-r^j)\|P_r S_Z\Omega\|^2$, with $P_r$ the transfer spectral projection. For $j=2$ minus twice $j=1$ the multiplier is $(r^{-1}-r)(r^{-1}+r-2)$. Thus the second constant is exactly the first moment of the temporal spectral measure in the [native positive spectral-mass proof, (3), (7)–(11)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/rotation-spectral-reserve.md). That input gives a strictly positive lower bound using finite-block flip tests and critical local expectations. Mere nonnegativity would not allow the construction. Critical free-state uniqueness identifies the same local moments in free-section exhaustion. No division by the unknown massless spectral atom is used.

Between sources separated in time from the face, with a distinct spectator at $z$ farther than the gate footprints, $V_y^{(j)} Z_z$ is exactly multiplication by the centered time difference of the spin at offsets $\pm j$, times $\sigma_z/2$ (here “difference” is the unscaled numerator). Choose the normal coordinate $\tau$ increasing toward the right transfer endpoint for this statement. The velocities have first-derivative coefficients $1$ and $2$ at $j=1,2$, respectively, so $D_y$ has coefficient zero. The two rows of data $(c,\text{derivative coefficient})$ for $V,D$ are $(\gamma,1)$ and $(m_1,0)$.

## A localized family and its equal-time contact

For a real number $\lambda_R$ depending only on the scale and original-model data, set
$$
 P_y=\lambda_R V_y+\frac{1-\gamma\lambda_R}{m_1}D_y,\qquad
 J^{\lambda}_{a,i}(k)=
 \frac{1}{2aL}\sum_y k(ay)\,P_y\,(Z_{y+Le_i}-Z_{y-Le_i}).
 \tag{2}
$$
This is real skew, even under global spin reversal and additive in the mask. The two factors commute at large $L$. We allow $|\lambda_R|\le C/s_R$; $s_R$ is bounded above. In particular (2) is not restricted to a uniformly bounded microscopic change of the kinetic factor. Its spin-matrix support is within physical distance $a(L+O(1))$ of the face. By (1), $c(P)=1$ identically.

Take one marked row field $M_f=(R/A_R)\sum_z f(az)Z_z$ and smooth buffered magnetic preparations of any fixed finite orders on either side. Each local even $[V_y^{(j)},Z_{y+d}]$ in its finitely many possible offsets has the bounded two-row representative just described. Apply the [two-crossing estimate](tangential-face.md) to remove this factor in favor of its native mean. Writing $d_R=\chi_R/A_R=\sqrt{s_R/R}$, the total error, for both signs and all offsets, is at most
$$
 C_{F,k,f}\frac{R}{L s_R}\left(\frac1L+d_R\right).
 \tag{3}
$$
Indeed each covariance with a spectator and the bulk preparations costs $O(d_R/L+d_R^2)$, and $(R^3/A_R)d_R=1$. The mean term has the same spatial summation by parts as for the one-step shear, now with $\sum_d c_d(P) f(a(y+d))$ in place of $f(ay)$. In any fixed smooth norm this weighted profile differs from $f$ by $O(a/s_R)$, by finite range, (1) and Taylor's formula. Transferring the transverse difference to the entire profile also controls this error for shrinking $aL$; it uses its first derivative. This proves on each original magnetic moment subsequence
$$
 \langle u,[J^\lambda_{a,i}(k),M_f]v\rangle
 \ \longrightarrow\ \int k(w)f(w)\,\partial_i m_{u,v}(0,w)\,d^2w .
 \tag{4}
$$
For example choose $L=\lfloor R/\log(2+R)\rfloor$. Estimate (3) tends to zero since $R s_R=\chi_R/R\gtrsim R^{1/3}$. More generally a sufficiently slowly shrinking $aL$ works. With fixed $aL\to r>0$ the same computation gives the transverse centered quotient at radius $r$ instead of the derivative. This distinction matters for the exterior test below. All these assertions concern the same matrices on both sides of the commutator.

For a product of smooth **bulk** magnetic fields crossing any tested time slice, the same prescription as in the [crossing-source construction](tangential-face.md) is available. Insert the commutator with the row part of the whole product. For a finite spin transition in $P_y$, expand the difference of the product over that transition. Its linear terms just use the single $[P_y,Z_{y+d}]$. Holding the remaining magnetic factors at the unmodified configuration costs $O(A_R^{-2})$ in each fixed moment norm per transition before multiplying by the kinetic coefficients. There are a bounded number of transitions per site. Their scalar transfer ratios are bounded for each of the two basis matrices. After the full spacetime sum, the error is $O(R/(L s_R\chi_R))$. Omitting the fixed two-row kinetic footprint from the other magnetic sums costs the same. For the remaining terms the two-crossing proof needs only the absolute susceptibility row bound, including for overlapping smooth sources. This gives (3) for the full spacetime mask as well. Summation by parts for smooth masks reproduces the translation Ward contact of the closed-region functional. No convergence of coincident bare stress products is used.

## The exterior response at its physical normalization

Let $B_R(p,q;F)=d_R^{-2}\langle\sigma_p\sigma_q F\rangle$ for a fixed buffered magnetic product $F$. The source-free matrix element of (2) is exactly a linear combination of the first and third time differences of this full native kernel, followed by subtraction of the two spectator placements. The third-difference estimate in [the separated shear proof](shear-correlation.md) bounds the $D$ contribution by
$$
 C_{F,k}\,(1+|\lambda_R|)\,s_R a^2 r^{-7},\qquad r=L/R .
 \tag{5}
$$
Thus the $D$ correction is invisible on all these ordered matrix elements for the logarithmic split, or at any fixed physical split. For the one-step part, with $d^2w$ at the face and in the rightward time convention, the coefficient of its normalized two-marked kernel is $\lambda_R s_R$. In particular take **$\lambda_R=1/s_R$**. At fixed $r$ the full limit on a magnetic moment-convergent subsequence is
$$
 \int k(w)\,
 \frac{\partial_{p^\tau} B(p,p_+(w);F)-
       \partial_{p^\tau} B(p,p_-(w);F)}{2r}\,d^2w,\quad
 p=(0,w),\quad p_\pm(w)=(0,w\pm r e_i).
 \tag{6}
$$
Here $B$ is the continuum magnetic moment with two marked positions off their mutual diagonal. The derivative acts only on the first mark. For this identification test in both marked coordinates first: $X_a(f)=R^{-3}\sum_x f(ax)\sigma_x/d_R$, so the weak limit is fixed by the original magnetic moment subsequence. The separated-transfer estimates in the linked proof give uniform derivatives in either mark on the good displacement neighborhood. Compactness of the difference quotients and uniqueness of the weak limit then give (6) without choosing another magnetic subsequence. Mixed derivatives, when needed, follow either by joint translation to smooth source derivatives or by applying the same pure-direction Sobolev argument on the product of the two neighborhoods. There is no Wick replacement in (6).

On the actual trace subsequence the [two separated near-pair test](shear-correlation.md) is strictly of one sign at every sufficiently small **fixed** $r>0$, for a compact patch and two positive magnetic probes lying on the same time side at fixed distance $h=h(r)>0$. With the present choice, (6) consequently has a strictly positive lower bound in the indicated orientation even if $s_R\to0$. The uncorrected contact-normalized shear on the same probes had size $s_R$. For the comparison the bump functions and the mask are held fixed after choosing $r,h$. This gives an actual order-one exterior test at each such radius. The proof does not supply a positive lower bound uniformly as $r\downarrow0$ with those probes fixed. Formula (6) identifies the physical quantity for which a small-separation estimate is needed.

## Matching a conserved branch

Suppose the same original magnetic subsequence has a contact-free Gaussian Coulomb limit $C(x)=A/|x|$, $A>0$. Choose $\lambda_R=1/(4\pi A s_R)$ in (2). Keep a fixed positive split before taking the magnetic limit. Wick's rule for the limiting *magnetic field*, and the separated differentiated convergence above, give the two ordered placements of $\partial_\tau C(x-y_j)$ and the centered transverse quotient of $C(x-y_l)$, times the Wick moment of the other legs. Their common coefficient is $1/(4\pi A)$. The internal two-mark contraction has zero first temporal derivative on the same row by time reflection. As $r\downarrow0$ at fixed smooth separated probes these are the magnetic matrix elements of
$$
 (4\pi A)^{-1}:\partial_\tau\Phi\,\partial_i\Phi: .
$$
Choose $r(a)\downarrow0$ sufficiently slowly on the given subsequence to retain all these ordered mixed limits. For fixed separated compact test sets and fixed $r$ the uniform magnetic distribution bounds and the differentiated compactness proof permit diagonalization on the order, support and gap exhaustion. Equivalently use compact smooth-test balls with a sufficiently higher derivative bound at each fixed order: the good-cut estimates use only finitely many seminorms at that order, and compactness of higher balls gives uniform convergence at fixed $r$. The restrictions $r(a)\ge 1/\log(2+R)$ and $r(a)R\to\infty$ are compatible with taking these successive tails. Formula (4) still holds on this same family. With only the original velocity, division by $\gamma$ gives coefficient $s_R/\gamma$, and the [positive spectral reserve](shear-correlation.md) can make its separated amplitude strictly too small. The second velocity permits the correct free shear and unit equal-time magnetic action simultaneously, also if the original susceptibility ratio vanishes. This coefficient choice uses the covariance of the tangent. It does not require Gaussianity for (1)–(6).

The companion [normal face](calibrated-normal.md) uses two separated velocities and diagonal spatial gradient terms. For a general magnetic tangent the normalized two-pinned function includes a genuine connected four-point term already at two exterior magnetic sources. Its derivatives as the two marked positions approach each other, including the size of any scalar mixing, are not bounded at Ward scale by the fixed-split theorem.
