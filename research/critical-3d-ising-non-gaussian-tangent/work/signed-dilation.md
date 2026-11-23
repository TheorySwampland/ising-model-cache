# Simultaneous dilation of the signed OPE test

SQ controls both test weights on a physical octave. For smooth dilated profiles, the square root of the signed sibling gap is uniformly Lipschitz within that octave in a **single** actual critical Gram space. This transfers a supplied positive gap to a quantitative interval of simultaneous dilations, not through an entire octave without more input.

## 1. Use the same SQ history at both endpoints

Let \(n_j\) be the SQ record history from [SQ9–SQ15](https://github.com/ACACIA0047/ising-model/blob/4883f0d3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md), with \(h_j=q_c(n_j)\). Fix a scaled geometry with a compact near parent window and far window in strictly opposite coordinate half-spaces, and a compact broad outer profile. Take \(R=R_j=\lfloor n_j/K\rfloor\), with one fixed \(K\) sufficiently large for this geometry. For every \(1\le\lambda\le2\) use the scaled windows at \(\lambda R\), with the same \(r/R=\rho>0\) and fixed shapes relative to \(R\). The unions of the near and far supports over the whole octave have all crossed distances between \(cR\) in max norm and \(n_j\) in one norm. Thus MMS and SQ give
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
