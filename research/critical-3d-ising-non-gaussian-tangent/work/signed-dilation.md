# Simultaneous dilation of the signed OPE test

SQ controls both test weights on a physical octave. For smooth dilated profiles, the square root of the signed sibling gap is uniformly Lipschitz within that octave in a **single** actual critical Gram space. This transfers a supplied positive gap to a quantitative interval of simultaneous dilations, not through an entire octave without more input.

## 1. Use the same SQ history at both endpoints

Let \(n_j\) be the SQ record history from [SQ9–SQ15](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md), with \(h_j=q_c(n_j)\). Fix a scaled geometry with a compact near parent window and far window in strictly opposite coordinate half-spaces, and a compact broad outer profile. Take \(R=R_j=\lfloor n_j/K\rfloor\), with one fixed \(K\) sufficiently large for this geometry. For every \(1\le\lambda\le2\) use the scaled windows at \(\lambda R\), with the same \(r/R=\rho>0\) and fixed shapes relative to \(R\). The unions of the near and far supports over the whole octave have all crossed distances between \(cR\) in max norm and \(n_j\) in one norm. Thus MMS and SQ give
\[
 c h_j\le G_c(x-a)\le C h_j
\tag{1}
\]
for **all** crossed labels in these two support unions, including when they are drawn at different dilations. For each same-window positive unit-mass test with bounded coefficients \(CR^{-3}\) and support in these scaled windows, its variance is \(O(h_j)\) by the SQ shell bound and \(\gtrsim h_j\) by the lower MMS direction if its total mass is bounded below. Constants can depend on the fixed shapes and on \(\rho\). No independent record hypothesis at \(2R\) is used, and no claim is made for an octave extending beyond the given history.

Let \(X_i^\lambda=\sum_x a_i^\lambda(x)\sigma_x\) be two positive near child probes (the argument also applies to a fixed finite number), with parent \(X_{\rm p}^\lambda=\sum_iX_i^\lambda\). Let \(M^\lambda=\sum_a b^\lambda(a)\sigma_a\) be their **common** far readout at that dilation. Choose smooth compact fixed profiles, sampled at \(x/(\lambda R)\) and with density factor \((\lambda R)^{-3}\). Assume the fixed far profile is the square of a nonnegative smooth compact profile. Explicit coefficient normalization to unit mass is optional if each mass already stays between constants. For example, the shapes can be smooth occurrences over subwindows of width \(\rho\) in a parent of width \(2\rho\), with the identical dilation applied to all pieces and the far readout. A parent formed by adding the occurrences is required; independently choosing another smooth parent response at \(2r\) need not give the Haar difference.

For nearby \(\lambda,\mu\) in the octave, ordinary differentiation of the compact sampled profiles gives
\[
 \|a_i^\lambda-a_i^\mu\|_{\ell^1}
  +\|\sqrt{b^\lambda}-\sqrt{b^\mu}\|_{\ell^2}
 \le C|\lambda-\mu|.
\tag{2}
\]
The bounds follow by differentiation inside a common \(O(R^3)\) lattice window, with sup derivative \(O(R^{-3})\) for \(a_i\) and \(O(R^{-3/2})\) for \(\sqrt b\). If normalizing by the sampled coefficient mass, it and its derivative are bounded and the mass is bounded away from zero.

## 2. A common Gram vector at all dilations

For a pair of far labels \(a,b\) in the union of supports, use the actual fixed-label DSS form
\[
 Q_{ab}(U,V)=-\kappa_{4,c}(U,V,\sigma_a,\sigma_b).
\]
Let \(e_x^{ab}\) denote the vector of \(\sigma_x\) in its Hilbert space with inner product \(Q_{ab}/2\). Its norm is \([G_c(x-a)G_c(x-b)]^{1/2}\le C h_j\) by (1) and the exact repeated-spin identity. The Hilbert spaces are fixed before varying \(\lambda\): the original coupling and lattice never change. Their direct sum is indexed by all ordered pairs \(a,b\) in the finite support union. This is the fixed-label construction underlying [the original marked Gram decomposition](ope-even-flow.md#10-what-the-remote-dss-anchor-controls-in-the-signed-band), now used to identify the different dilations, not to compare Gram spaces of different laws.

Put \(F_i^\lambda=\langle X_i^\lambda M^\lambda\rangle_c\asymp h_j\) and \(\omega_i^\lambda=F_i^\lambda/\sum_kF_k^\lambda\). Combining the uniform crossed bound with (2) gives
\[
 |F_i^\lambda-F_i^\mu|\le C h_j|\lambda-\mu|,\qquad
 |\omega_i^\lambda-\omega_i^\mu|\le C|\lambda-\mu|,\qquad
 \left\|a_i^\lambda/F_i^\lambda-a_i^\mu/F_i^\mu\right\|_{\ell^1}
 \le C h_j^{-1}|\lambda-\mu|.
\tag{3}
\]
Indeed (2) bounds the far \(\ell^1\) difference by Cauchy–Schwarz against \(\sqrt{b^\lambda}+\sqrt{b^\mu}\). The \(\omega_i\)'s are uniformly bounded away from zero for the chosen fixed positive child shapes.

The simultaneous signed octave test is
\[
 \Delta(\lambda)=\eta_c(X_{\rm p}^\lambda;M^\lambda)
   -\sum_i\omega_i^\lambda\eta_c(X_i^\lambda;M^\lambda).
\]
For each child pair \(i<k\), simultaneously define the direct-sum vector
\[
 \mathcal Y_{ik}^\lambda
   =\left(
       \sqrt{\omega_i^\lambda\omega_k^\lambda}
        \sqrt{b^\lambda(a)b^\lambda(b)}
        \sum_x \left[\frac{a_i^\lambda(x)}{F_i^\lambda}
                    -\frac{a_k^\lambda(x)}{F_k^\lambda}\right] e_x^{ab}
     \right)_{a,b}.
\]
By the exact same-far Haar relation, after summing over marked labels,
\[
 \Delta(\lambda)=\sum_{i<k}\|\mathcal Y_{ik}^\lambda\|^2 .
\]
In particular the parent response includes same-child terms, and the subtracted child average uses the weights at the **current** dilation.

In each far-label slice, the norm of the inner signed source vector is \(O(1)\) and its change from \(\lambda\) to \(\mu\) is \(O(|\lambda-\mu|)\), uniformly in \(a,b\): simply use (3), the triangle inequality and the \(\|e_x^{ab}\|\le C h_j\) bound. The multiplier over all far labels is the \(\ell^2\) tensor \(\sqrt{b^\lambda}\otimes\sqrt{b^\lambda}\). Its norm is \(O(1)\) and its change in \(\ell^2\) is \(O(|\lambda-\mu|)\) by (2). Hence the complete vector change has norm \(O(|\lambda-\mu|)\). Taking all child pairs in a second finite direct sum and applying reverse triangle gives
\[
 \boxed{\displaystyle
       \big|\sqrt{\Delta(\lambda)}-\sqrt{\Delta(\mu)}\big|
          \le C |\lambda-\mu|,\qquad 1\le\lambda,\mu\le2 ,
       }
\tag{4}
\]
with \(C\) independent of the growing SQ scale. Thus a supplied \(\Delta(\lambda_0)\ge d>0\) yields \(\Delta(\lambda)\ge d/4\) throughout the interval \(|\lambda-\lambda_0|\le\sqrt d/(2C)\) in the octave. This is a simultaneous change of both widths and far depth; within a given \(\lambda\) the physical far readout remains identical for all children and their parent. Ordinary estimates on each unsigned ratio alone would only give a guaranteed interval of order \(d\).

The original test weight does not disappear in that interval: by (1) and the variance bound of §1, \(2(F_i^\lambda)^2/V_c(\lambda R)^2\asymp1\) for all children and the parent. A gap \(d\) then guarantees at least one child with \(1-\eta_c(X_i^\lambda;M^\lambda)\ge d\) at \(\lambda_0\), and a corresponding gap/4 statement with a possibly different child at nearby \(\lambda\). This compares actual contributions with positive outer measure, not just the scale dependence of a ratio.

## 3. What the estimate does not transport

The norm estimate compares signed coefficient vectors **additively**. At fixed \(\rho\), an entire factor of two changes those coefficients by order one in their natural \(\ell^1\) scale, and the active far-label support can change by order one as well. Positivity of each fixed-label DSS slice does imply a multiplicative comparison under pointwise domination of the far weights **for a frozen signed near vector** (sum the nonnegative norms). It does not give domination for the physically dilated signed near vector; the latter changes at leading order, even if a reflection forces its scalar crossed gain to remain zero. The exact Haar sign separates widths at a single common far readout, whereas the annulus identities analyze a coupling change on fixed supports. Neither supplies the additional bound
\(\|\mathcal Y^\lambda-\mathcal Y^\mu\|\lesssim|\lambda-\mu|\|\mathcal Y^\mu\|\)
(or a one-sided integrated version) for spatial dilation. Such a bound, or a positive lower seen in every overlapping profile independently, would be needed to iterate local persistence to the far end without assuming a new gap. No critical exponent, exact scale covariance, or full-octave transfer is concluded.

## 4. A quotient counter-test with actual marked Ising laws

A relative near-coefficient estimate does not follow from the SQ comparison on the chosen geometry, marked DSS positivity, and orthogonality to the common one-leg response, even when all those inputs hold in an actual ferromagnetic Ising law. Here is a finite Ising counter-test to that inference. The graph is **not** the homogeneous nearest-neighbor critical lattice; the purpose is to isolate which argument would require further homogeneous information.

Take two hub spins \(A,B\) coupled with \(\gamma=\mathbb E[AB]\in(0,1)\) fixed. Embed two disjoint sets of near and far labels in macroscopic windows of side proportional to \(R\); the label locations fix the test geometry, not the graph edges. Each label is an Ising leaf attached to either \(A\) or \(B\) by coupling with \(\tanh J_R=\sqrt h\), where \(h=R^{-1}\). Conditional on the hub spins, all leaves are independent, with conditional means \(\sqrt h\) times their assigned hub spin. Thus for **every** distinct crossed label pair the spin correlation is either \(h\) or \(\gamma h\). For any signed near source \(Y\) with coefficients \(y_x\), and any positive common far probe \(M\), set
\[
 u_A=\sqrt h\sum_{x\to A}y_x,\quad u_B=\sqrt h\sum_{x\to B}y_x,\qquad
 v_A=\sqrt h\sum_{a\to A}b_a,\quad v_B=\sqrt h\sum_{a\to B}b_a .
\]
The conditional variances of both sources are constants, since each leaf variance is \(1-h\); the two sources are conditionally independent, since their labels are disjoint. Hence the exact two-point response and fourth cumulant are those of the two hub-linear forms \(u_AA+u_BB\) and \(v_AA+v_BB\). For the fourth cumulant this follows by inserting the constant conditional variances in the centered covariance of the squares; their cross covariance with each other or with the squared conditional means vanishes. The same description gives the actual fixed-pair far DSS forms by taking one far label in each slot. No artificial PSD kernel is prescribed.

Choose the far weights with \(v_A=v_B=v>0\) (they can be two reflected smooth bumps with equal masses). Then \(F(Y)=\mathbb E[YM]=v(1+\gamma)(u_A+u_B)\). On the **orthogonal** hyperplane \(F(Y)=0\), write \(u_A=-u_B=u\). The product of the hub-linear forms \(u(A-B)\) and \(v(A+B)\) vanishes pointwise, and
\[
 Q^{M,M}(Y,Y)
    =-\kappa_4(Y,Y,M,M)= 4 (1-\gamma^2)u^2v^2 .
\tag{5}
\]
The quotient on this hyperplane sees the **difference** in the two branch gains, not the shape inside a branch.

Take two disjoint smooth equal-mass near bumps supported on two plateaux assigned to \(A\), and their difference \(Y\). Its marked DSS norm is zero, even slice by slice, since its conditional mean is zero and its conditional variance is constant. Multiply its coefficients by a smooth positive function \(f(x/R)\) which is one constant on the first plateau and a different constant on the second. All supports can stay in the same near window. Restore one-leg orthogonality by subtracting \([F(fY)/F(H)]H\), where \(H\) is a positive near probe with equal masses in the two branches. The resulting signed vector has opposite nonzero gains in the two branches, and positive norm by (5). Multiplication and normalization thus do not even preserve the null space, let alone induce a bounded operator on the marked DSS quotient. The issue is not a change of far support: \(M\) can be fixed throughout, or smoothly changed in the same profile support with its two masses equal. This also allows the initial two child probes to share a positive background: add the same smooth background to their two equal-mass bumps before applying the common multiplier and re-normalizing separately. For example split that background equally between branches so that both children initially have the same gains, and choose the multiplier identical on the background and different constants on the bump regions. The different new total masses then yield different normalized gains for the unchanged background in branch \(B\).

The same null-to-positive effect can be placed at two exact geometrical dilations \(1\) and \(2\). Choose two small fixed-shape near bump supports whose initial and doubled centers lie in four disjoint near subwindows in the positive half-space; assign both initial subwindows to \(A\), but the doubled first to \(A\) and the doubled second to \(B\). At each dilation make both bumps unit-mass, and let the far profile have two mirror copies, one of each branch, in the opposite half-space, so its branch masses stay equal at both dilations. Normalize each near child by its crossed gain against this same far probe at the chosen dilation. The equal near masses give equal crossed gains and child weights. Its Haar gap is zero initially but strictly positive at the doubled dilation by (5); reversing the branch assignments gives a positive initial Haar gap and zero at the doubled scale. The normalized gaps in the nonzero cases are bounded below independent of \(R\): the raw hub gain of each unit-mass source is of order \(\sqrt h\), the crossed gain is of order \(h\), and the factors of \(h\) cancel in (5) after near normalization. A positive outer profile with coefficients \(O(R^{-3})\) and mass comparable to one has variance comparable to \(h\), because its conditional variance costs \(O(R^{-3})\) and all distinct leaf pairs have correlation between \(\gamma h\) and \(h\). Thus the same physical test-weight condition holds, not just a normalized ratio at intrinsically small weight. The example permits smooth positive far-weight variation and a fixed geometry; the separate multiplier test preserves the near support itself.

This does not refute full-octave transfer for the homogeneous critical lattice. In particular the tested graphs are inhomogeneous and nonlocal, with no claim of a common infinite-volume scaling law, native current geometry, or local critical fusion. They do satisfy the marked positivity and all two-point estimates actually used in §§1–2 on the chosen geometry, including the crossed lower comparison and the physical variance bound. Therefore a relative near transport based only on those marked slice norms, SQ weight and the one scalar orthogonality is not available. An argument on the original critical lattice needs an additional comparison that controls redistribution of the signed near source in the physically relevant marked channels; preserving the scalar one-leg projection alone cannot do it.

The common-support multiplier test concerns arbitrary bounded smooth positive coefficient multipliers. It is distinct from the fixed-shape dilation map \(a_i^\lambda(x)=(\lambda R)^{-3} f_i(x/(\lambda R))\): the latter is a specific motion of the near profiles, including their centers. The last construction tests that actual form of the map on the two-hub models, not on \(\mathbb Z^3\).

Here is a sufficient and falsifiable remaining test on the original model. On a subinterval where the common far support is fixed and the far coefficient family has uniformly bounded logarithmic derivative on it, use
\(\|Y\|_\lambda^2=Q^{M^\lambda,M^\lambda}(Y,Y)/2\). For the physically dilated, individually response-normalized contrast \(Y_\lambda= X_i^\lambda/F_i^\lambda-X_k^\lambda/F_k^\lambda\), a relative near-profile estimate
\[
 \|\partial_\lambda Y_\lambda\|_\lambda\le C\|Y_\lambda\|_\lambda
\tag{6}
\]
uniformly on SQ would suffice. It must include the actual derivative of both response denominators. The direct sum then bounds the change from far weights by \(C\|\mathcal Y_{ik}^\lambda\|\) (differentiate each tensor multiplier with bounded logarithmic derivative), and the weight derivative is also bounded relatively by (3). Thus \(|\partial_\lambda\sqrt{\Delta}|\le C'\sqrt{\Delta}\) wherever positive, giving lower transport by integration on such a subinterval. Equivalently the original-model near test must preserve approximate kernels at a relative rate: a sequence of its prescribed dilation contrasts for which \(\|\partial_\lambda Y_\lambda\|_\lambda/\|Y_\lambda\|_\lambda\) diverges would disprove (6), though not necessarily a one-sided bound. No such sequence, nor a proof of (6), is asserted for the homogeneous critical lattice. For ordinary dilated compact far profiles with moving support, log-dominated far change itself would also require a separate comparison.
