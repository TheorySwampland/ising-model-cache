# Zoom-consistent normalization and its Gaussian Ward response

The susceptibility at the splitting radius provides an intrinsic normalization for the cubic construction. It yields an exact zoom law before taking limits. On a single-mass Gaussian tangent one can calculate the full two-source shear and all single-insertion magnetic moments for this very flux. All-scale applicability of this normalization to the interacting tangent remains open.

## Fix the units at the splitting radius

Use the notation of [running-shear.md](running-shear.md). Set, at microscopic radius $b$,
$$
q_b=\lambda b^2/\chi_b,\qquad
\alpha_b=(q_b-q)/\lambda_D,\qquad
S_b=P_*+\alpha_b\Delta D .
$$
Here $\lambda$ is a fixed scalar, $q$ and $\lambda_D\ne0$ are the previously determined linear coefficients; the score is $S_bd_{b,\nu}/\bar w_*$. Its quadratic flux and quartic residual are the very same lattice polynomials at each magnetic cutoff when $b$ is held fixed. For $r=\ell R$, $f_\ell(z)=f(z/\ell)$ and $h_\ell(z)=h(z/\ell)$, $X_R(f_\ell)=(A_r/A_R)X_r(f)$, and $R\nabla_{\rm lat}h_\ell(x/R)=\ell^{-1}r\nabla_{\rm lat}h(x/r)$. Thus the closed flux at the two cutoffs rescales by precisely $(A_r/A_R)^n/\ell$, including the lattice difference of $h$. This holds for every $n$ and does not use a limiting estimate.

More generally an amplified main kernel with prefactor $B(R,b)$ acquires the extra dimensionless zoom factor $(\chi_r/\chi_R)B(R,b)/B(r,b)$ compared with the contact units. The identity of these units for all $r,R$ at fixed $b$ requires $B(R,b)=\chi_R c(b)$. Choosing $B(b,b)=1$ gives $B(R,b)=\chi_R/\chi_b$ and the displayed $q_b$. For a power law $M(\ell)\sim\ell^\gamma$ this is the susceptibility degree $\gamma=3-2\Delta_\sigma$ if a magnetic scaling dimension exists. A prescription $(R/b)^s$ leaves the factor $M(\ell)/\ell^s$; for $s<\gamma$ it loses any nonzero limiting contact on an inner-scale family with independently bounded amplified insertions at common $b$. Reflection proves the relevant bound at $s=1$; it should not be extrapolated to $s>1$ without further input.

The magnetic contact proof remains available: $|\alpha_b|/b^2=O(1/\chi_b+b^{-2})$ after shifting its Laplacian, and $|\alpha_b|/R^2=o(1)$ when $1\ll b\ll R$. For example $b=R^a$ with $6/7<a<1$ makes all the earlier contact errors vanish and gives $O(\chi_R/b^3+\chi_R/(b\chi_b))=o(1)$ for the short-range quadratic flux and an additional $b^{-1}$ gain for the twice-Laplacian flux. These estimates include arbitrary fixed magnetic orders and general smooth tensor tests. For the remaining *exact* discrete Green flux this choice does not establish boundedness from the reflection estimate $O(b/R)$: the desired angular scale is now $\chi_b/\chi_R$. An approximate midpoint formula obtained by dropping $O((b/R)^2)$ terms may also lose a finite part at this normalization.

## Diagonal evaluation on an actual Gaussian tangent

Assume along a magnetic moment subsequence that the field is Gaussian with displacement covariance
$$
K=C_0\delta_0+\int_{[0,\infty)}Y_m\,\eta(dm),\qquad
Y_m(z)=e^{-m|z|}/(4\pi|z|).
$$
Take the original susceptibility window $Q$ with limiting unit mass $K(Q)=1$ (the centered unit-radius box for box susceptibility), set $M(\rho)=K(\rho Q)$ and $I_Q=\int_Q(4\pi|z|)^{-1}dz$. Assume its boundary continuity at positive scales, as follows from this representation. Write $U_f=K*f$. At fixed $0<\rho<1$, $b=\lfloor\rho R\rfloor$ gives $\chi_b/\chi_R\to M(\rho)$. Then
$$
\tau=\lim_{\rho\downarrow0}\rho^2/M(\rho)=
 \begin{cases}
  (I_Q c_K)^{-1}, & C_0=0,\ 0<c_K=\eta([0,\infty))<\infty,\\
  0,& C_0>0\text{ or }\eta([0,\infty))=\infty .
 \end{cases}
$$
Indeed the Yukawa part after division by $\rho^2$ is $\int\eta(dm)\int_Q e^{-m\rho |z|}/(4\pi |z|)dz$; use monotone convergence.

Choose $b/R\downarrow0$ sufficiently slowly by diagonalization of the fixed-$\rho$ limits. This is a choice of scale on the stated tangent, common to all tests of every fixed magnetic order. To see precisely what is transported, at two-source order set $\delta_R=-\kappa_4(X_R(\varphi)^4)$ for a nonnegative smooth cutoff dominating the two windows and equal to at least one around the strain region and shell. Shift the lattice Laplacian in $R q_b\sum h(\Delta\sigma)d_b$ to $h d_b$. The new per-pair coefficient is bounded by $C R|q_b|(b^{-6}+R^{-1}b^{-5}+R^{-2}b^{-4})$. The sitewise Ising four-point cumulant has a fixed nonpositive sign. The absolute sum against two smeared legs and the compact pair weights is bounded by $C A_R^2\delta_R$. Therefore the connected contribution to the **exact tested divergence** of the main flux is at most
$$
 C (R/b)^4(\chi_R/\chi_b)\delta_R .
$$
This tends to zero at every fixed $\rho$ under the Gaussian tangent hypothesis. No rate of convergence to a Gaussian is used. At fixed $\rho$ an analogous bilocal argument works at every order and for each tensor component. Centered pairs with a smooth compact weight in both positions are tested by convergence of the original magnetic moments: uniformly approximate the weight by finite sums of products of single-slot tests, and bound the error by the pairing envelope. Smooth weights with a uniform approximation error tending to zero give the same result. Consequently the limiting separated-in-slot Wick contractions are just the two-slot Gaussian cross assignments, times all pairings among the other external legs. Divergence, general components, the original magnetic moments and the ratio $\chi_b/\chi_R$ can be included in a single diagonal choice.

Here are details to ensure this diagonalization gives distributions for arbitrary smooth tests, not only limits on a countable set. For each support size and each magnetic order, the compact family of test tuples with bounded sufficiently many derivatives is totally bounded in a lower $C^k$ norm. At fixed $\rho$ the lattice bounds for replacing a test by a $C^k$ approximation have finite constants depending on $\rho$, including those from differentiating the smooth bilocal weight. Fixed-$\rho$ convergence is therefore uniform on such a family by finite nets. At successive $\rho\downarrow0$, require uniform convergence for increasing support sizes and magnetic orders on these families; the limiting Gaussian estimates below are uniform in the corresponding higher seminorms. Also require $b\ge R^{9/10}$ by taking $R$ large enough at each fixed $\rho$. The short-range and twice-Laplacian fluxes then vanish by the preceding power bounds. This gives one local-radius choice independent of the eventual individual sources and tensor tests. It gives no rate at the predetermined choice $b=R^{3/4}$.

For $U=U_f,V=U_g$, the mean-subtracted two-spin contribution of the discrete divergence has limit
$$
-\frac{\lambda\tau}{\bar w_*}\sum_\nu\int h_\nu
       [(\Delta U)\partial_\nu V+(\Delta V)\partial_\nu U] .
\tag{1}
$$
Indeed $\langle\Delta\sigma_x F\rangle/u_R=R^{-2}(\Delta U+o(1))$ and $\langle d_{b,x}G\rangle/u_R=-R^{-1}[(j_\rho*\partial_\nu V)+o(1)]$ at fixed $\rho$, using shifts of the smooth external weights and $j_\rho(z)=\rho^{-3}j(z/\rho)$. The aggregate coefficient after the Ward sum is $q_b\chi_R/R^2\to\lambda\rho^2/M(\rho)$. The smooth convolutions converge to the derivatives as $\rho\downarrow0$. Higher orders in (1) are obtained by summing over any two external legs with all Gaussian pairings among the others. For $\tau=0$ this leaves zero for every divergence.

## General tensor and local improvement

Choose bond paths for the odd kernel $\Delta k_b(v)$ tracking the straight segment: order successive half-integer coordinate crossings of the line from $x$ to $x+v$, breaking ties symmetrically. The path stays within a bounded lattice distance of the segment, with monotone steps in each coordinate. Against a smooth tensor component $g$, its $i$th oriented path sum divided by $b$ converges uniformly at fixed $\rho$ to $t_i\int_0^1 g(z+s\rho t)ds$, $z=x/R, t=v/b$. For instance, crossings in coordinate $i$ occur at evenly spaced parameters with mesh $1/|v_i|$, giving a uniform $O(1/b+1/R)$ after division by $b$ on the fixed shell. Thus the finite-$\rho$ pair kernels are uniform perturbations of smooth compact bilocal kernels as used above. For the local Green term $\sigma_{x+e_i}d_x-\sigma_xd_{x+e_i}$ shift its first endpoint before passing to the limit to avoid a large separately estimated summand.

The limiting two-leg mixed tensor in these representatives is
$$
\frac{\lambda\tau}{\bar w_*}\left[
 -\partial_i U\partial_\nu V-\partial_i V\partial_\nu U
 +\delta_{i\nu}\nabla U\cdot\nabla V
 +\tfrac13(\partial_i\partial_\nu-\delta_{i\nu}\Delta)(UV)
\right] .
\tag{2}
$$
For the calculation set $A_{ab}=U\partial_{ab}V+V\partial_{ab}U$ and $C_{ab}=\partial_aU\partial_bV+\partial_aV\partial_bU$. The local Green term contributes $A_{i\nu}-C_{i\nu}$ in the units of (2). Before the small-$\rho$ limit the path term, after the factor $\lambda/(2\bar w_*M(\rho))$, has integrand
$$
 t_i\partial_\nu\Delta j(t)
 \int_0^1 g(z+s\rho t)ds
 \big[U(z)V(z+\rho t)+V(z)U(z+\rho t)\big].
$$
The constant and linear terms of its Taylor expansion integrate to zero. The quadratic moment of the kernel is
$-2(\delta_{i\nu}\delta_{ab}+\delta_{a\nu}\delta_{ib}+\delta_{b\nu}\delta_{ia})$ by integration by parts and $\int j=1$. Transferring the derivatives of $g$ onto $U,V$, its contribution is $-2F_{i\nu}-\delta_{i\nu}\operatorname{tr}F$ with $F_{ab}=A_{ab}/3-C_{ab}/6$. The cubic Taylor error costs $O(\rho^3/M(\rho))=o(1)$. Adding both pieces gives (2), a symmetric local mixed tensor with an explicit conserved improvement. The divergence of that improvement is zero, and the divergence of (2) recovers (1). On the Gaussian tangent (2) and the external Wick pairings define all single-insertion magnetic Schwinger distributions; this calculation does not give a two-stress norm for the microscopic sequence.

## Which Gaussian covariance can match the solenoidal Ward identity?

In the finite $c_K$, zero-contact case fix $\lambda=-\bar w_* I_Q$. If $K=c_KY_m$ then $-\Delta U=c_K f-m^2U$. Formula (1) has the desired Ward value for every solenoidal $h$. For $m=0$ it gives the complete translation identity for every compact $h$ including overlapping smooth probes and at every fixed magnetic order. The earlier [Coulomb-tangent construction](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/coulomb-lattice-stress-contact.md) uses a different magnetic composite; (1)–(2) test this specific conditional cubic score, its native flux and the residual in the same law. At $m>0$ the uncorrected divergence differs by $+(m^2/c_K)\partial_\nu(UV)$; a scalar counterterm with mixed value $-(m^2/c_K)\delta_{i\nu}UV$ restores general $h$. It can be made from the same centered point-split shell pairs with coefficient $-m^2\delta_{i\nu}/(2c_K\chi_R)$ per anchor, using the Gaussian two-leg limit at fixed $\rho$ and the same diagonal. If the local score is kept fixed, move the corresponding scalar divergence into its breaking term. The mass in this correction is the mass of the specified tangent.

Conversely in the finite-total-mass case, agreement of (1) on every two-source solenoidal test requires a single Yukawa mass. In Fourier variables put $d(s)=1/\widehat K(\sqrt{s})-s/c_K$ for $s>0$. For a pair of noncollinear momenta $k,p$, the difference of the two functionals has transverse projection proportional to
$$
\Pi_{(k+p)^\perp}\big[k\,d(|p|^2)+p\,d(|k|^2)\big]
   =[d(|p|^2)-d(|k|^2)]\Pi_{(k+p)^\perp}k.
$$
To localize take smooth magnetic wave packets on compact nonzero momentum balls where $\widehat K$ is smooth and positive, and a transverse test supported near the negative of their sum. These Schwartz tests follow from compact-source testing by cutoff convergence in the Schwartz topology; for a solenoidal test away from zero frequency take a Schwartz curl potential first and cut off that potential before taking its curl. Polynomially bounded Fourier kernels away from zero and the locally integrable bound $\widehat K(k)\le c_K/|k|^2$ justify the limits. Arbitrary radii can be realized by nonparallel $k,p$, hence $d$ is constant. Positivity for every $s>0$ forces $\widehat K(s^{1/2})=c_K/(s+m^2)$ with $m^2\ge0$. A genuine finite-mass mixture therefore fails some smooth compact solenoidal test for this candidate. For a tangent with an infinite spectral mass or a contact atom, $\tau=0$ leaves the complete nonzero relative-translation demand in the residual whenever the covariance has a nonzero off-diagonal Yukawa part.
