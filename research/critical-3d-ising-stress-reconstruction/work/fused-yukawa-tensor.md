# The finite collision tensor for arbitrary two-source profiles

Use the actual contact-free window-normalized selector and its measured regular magnetic covariance \(K=\int Y_m\,d\eta(m)\), \(Y_m(x)=e^{-m|x|}/(4\pi |x|)\). The plane integrability from [the foundation](../input/foundation.md) implies
\[
 \int (1+m)^{-1}d\eta(m)<\infty .                                      \tag{1}
\]
Indeed the covariance integral on the unit disk of a plane is proportional to \(\int (1-e^{-m})/m\,d\eta(m)\), with integrand one at zero. The following computation concerns the same-mass two-source kernel \(D^m\) of [the two-ball theorem](two-ball-flux.md). Its native realizations there retain their original placement conditions.

Fix \(c\in\mathbb R^3\). Take any real \(f,g\in C_c^\infty(\mathbb R^3)\) and set \(f_\epsilon(p)=\epsilon^{-3} f((p-c)/\epsilon)\), with the same convention for \(g_\epsilon\). The profiles may overlap, may change sign, and may have different shapes and nonzero first moments. Put \(J=(\int f)(\int g)\) and use \(D_\epsilon\) for the tensor obtained by smearing \(D^m(x;p,q)\) in these positions and integrating \(d\eta(m)\). The following limit holds without a diverging normalization.

For a compact smooth symmetric mask \(h\), set \(H_{ij}=h_{ij}(c)\), \(H_{ij,k}=\partial_k h_{ij}(c)\). Choose a compact velocity \(v_h\) equal near \(c\) to the quadratic polynomial
\[
 (v_h)_j(c+y)=H_{ij}y_i+
             \tfrac12(H_{ij,k}+H_{kj,i}-H_{ik,j})y_i y_k .                \tag{2}
\]
The symmetric gradient \(e(v_h)\) has exactly the constant and linear Taylor terms of \(h\). The actual magnetic force reading is
\[
 G_\epsilon(v_h)=\iint f_\epsilon(p)g_\epsilon(q)
        \nabla K(p-q)\cdot[v_h(p)-v_h(q)]\,dp\,dq .
\]
For small \(\epsilon\) this involves just the two force moments in (2) and is independent of the chosen cutoff. Then
\[
 \boxed{\displaystyle
 D_\epsilon(h)-G_\epsilon(v_h)\ \longrightarrow J\,\big[(\partial_i\partial_j-\delta_{ij}\Delta)U_\eta\big](h_{ij}),\qquad
 U_\eta(x)=\int_0^\infty Y_l(x-c)\,\beta(l)\,dl,\quad
 \beta(l)=\frac1{16\pi}\int_{[0,l/2]}
                    (1+4m^2/l^2)\,d\eta(m).}                              \tag{3}
\]
Repeated tensor indices are summed; the last density is needed only at \(l>0\). Thus masks away from the collision need no subtraction, the finite term is independent of the shapes, and zero-total-mass input in either slot leaves zero finite term. The constant and linear counterterms come from the unchanged magnetic pair. In particular the anisotropic contact matrix tested by constant \(H\) is the true matrix integral of \((p-q)\otimes\nabla K(p-q)\). The [radial leading pressure](squeezed-radial-pair.md) is its isotropic case.

## Passage through overlapping magnetic positions

Write \(u=Y_m(x-p), v=Y_m(x-q)\), and
\[
 D^m_{ij}=\partial_i u\partial_j v+\partial_j u\partial_i v
         -\delta_{ij}(\nabla u\cdot\nabla v+m^2uv).
\]
At \(p\ne q\), its divergence is the negative of the endpoint force. Its total variation is bounded by \(C e^{-mr}(1+mr)/r\) at \(r=|p-q|\), as shown in [the absolute kernel estimate](squeezed-radial-pair.md). Both sides can be integrated through overlapping profiles. In particular \(-rK'(r)\) is locally integrable, either directly from (1) or from its positive Yukawa integral. Smearing the distributional identity first at each mass and then integrating proves \(D_\epsilon(e(v_h))=G_\epsilon(v_h)\).

Set \(k=h-e(v_h)\), with \(|k(x)|\le C_h|x-c|^2\) near \(c\). Suppose both reference supports lie in the ball of radius \(L\). On \(|x-c|\le 2L\epsilon\), the absolute integral of the smeared \(D^m:k\) is bounded by
\[
 C\epsilon^2\iint |f_\epsilon(p)g_\epsilon(q)|\frac{e^{-mr}(1+mr)}{r}dpdq
 \le C'\frac{\epsilon}{(1+m\epsilon)^2}.                                \tag{4}
\]
The relative-position density from the absolute profiles is at most \(C\epsilon^{-3}\) and vanishes at \(r>2L\epsilon\). After scaling, the remaining radial integral is bounded by \(C\int_0^{2L}t(1+m\epsilon t)e^{-m\epsilon t}dt\). The bound in (4) tends to zero at fixed mass and is at most \(C/(1+m)\) for \(0<\epsilon\le1\).

On \(2L\epsilon<|x-c|=s<\delta\), both pole distances exceed \(s/2\). Pointwise the absolute smeared kernel is at most \(C s^{-4}(1+ms)^2e^{-ms}\), so its integral against \(k\) is at most \(C_h\int_0^\delta(1+ms)^2e^{-ms}ds\). This is bounded by \(C/(1+m)\) for \(\delta\le1\), and tends to zero at each fixed mass as \(\delta\downarrow0\). Equation (1) gives uniform integrability after the mass integral. On compacts a positive distance from \(c\), ordinary dominated convergence gives the limit \(J\int D^m(x;c,c)d\eta(m)\) uniformly. Thus on the twice-vanishing remainder the full limit is the ordinary integral of this coincident kernel times \(k\).

There is a quantitative form on the actual non-Gaussian branch with the [selector bound](compatible-box-charge.md) \(K(s)\le C s^{-3/2}\) for small \(s\). On each bounded compact \(C^2\) mask family the error in (3) is \(O_{f,g}(\sqrt\epsilon)\), with the fixed compact and norm bound included in the constant. Indeed the covariance bound implies \(\eta([0,M])\le C(1+\sqrt M)\) by evaluating at \(s=1/M\). Hence the mass integral of (4) costs \(O(\sqrt\epsilon)\), by summing dyadic mass intervals above \(1/\epsilon\). The twice-vanishing coincident integral over \(s\le2L\epsilon\) has the same bound since \(\int (1+ms)^k e^{-ms/2}d\eta(m)\le C_k s^{-1/2}\) for \(s\le1\). At \(2L\epsilon<s\le1\), compare the two kernels by differentiating either pole along its segment to \(c\); the derivative is at most \(C s^{-5}(1+ms)^3 e^{-ms}\). The integrated difference times \(k\) costs at most \(C\epsilon\int_{2L\epsilon}^1s^{-3/2}ds\). On the remaining compact it costs \(O(\epsilon)\) by fixed-distance exponential damping. All estimates are uniform for the specified masks, using one common cutoff in (2).

## The uniquely extended tensor and its positive scalar potential

At \(r=|x-c|>0\), the radial eigenvalue of the coincident tensor is
\[
 (Y_m')^2-m^2Y_m^2=\frac{e^{-2mr}}{16\pi^2}
                              \left(\frac{2m}{r^3}+\frac1{r^4}\right).
\]
For the tensor \((\partial_i\partial_j-\delta_{ij}\Delta)U_m\) the radial eigenvalue is \(-2U_m'/r\). Taking
\[
 U_m(r)=\frac1{32\pi^2}\int_r^\infty
               e^{-2ms}(2m/s^2+1/s^3)ds
       =\frac1{16\pi}\int_{2m}^\infty(1+4m^2/l^2)Y_l(r)dl               \tag{5}
\]
matches this eigenvalue. Both tensors are radial and divergence free away from the center. The tangential eigenvalue of either is its radial eigenvalue plus \(r/2\) times the radial derivative of that eigenvalue, hence they agree. For the second equality in (5), expand the integrand of the first integral as \(\tfrac12\int_{2m}^\infty(l^2-4m^2)e^{-ls}dl\); integrate in \(s\), then by parts in \(l\). The formula includes \(m=0\). The bound \(U_m(r)\le C r^{-2}e^{-mr}\) and (1) give a locally integrable scalar potential after mass integration. Tonelli gives exactly the density in (3).

For each fixed mass the distributional second derivatives of \(U_m\) agree on every twice-vanishing \(k\) with the ordinary integral matched above: integration by parts on \(r>\delta\) leaves boundary terms of order \(O_m(\delta)\) since \(k=O(r^2),\ \nabla k=O(r)\). Integrate this identity in mass using the preceding absolute bounds on both sides. The distributional tensor kills \(e(v_h)\) by exact divergence freedom, proving (3). It is the unique symmetric divergence-free extension with these values on masks vanishing through first order at \(c\). A difference would be a point contact depending just on the constant and linear mask coefficients. Every such jet is the jet of a symmetric gradient by (2), on which a divergence-free distribution vanishes. Thus (3) fixes the finite response on all masks, including which point contacts the Ward subtraction selects.

## A spectral requirement on the actual fused magnetic sector

First, for a **fixed** centered product of two nonnegative nonzero radial smooth profiles \(f,g\) about their common center, there is an exact test without taking a collision limit. Put \(A_f(m)=\int f(y)\sinh(m|y|)/(m|y|)dy\), with the continuous value at zero; define \(A_g,A_\phi\) in the same way. Outside the source ball \(Y_m*f=A_f(m)Y_m\) by the radial averaging formula, including derivatives. Thus the entire exterior tensor (5) is multiplied at each mass by \(A_f(m)A_g(m)\). Replace \(d\eta(m)\) in \(\beta(l)\) by \(A_f(m)A_g(m)d\eta(m)\) and denote the result by \(\beta_{f,g}(l)\). A fixed nonnegative nonzero radial trace mask \(I\phi\) has exterior cross density
\[
               a_{f,g}(l)=-2l^2 A_\phi(l)\beta_{f,g}(l)
\]
in the \(Y_l\) convention. All integrals converge at separations greater than the sum of the support radii: the extra form factors cost at most the corresponding exponential buffers. For a finite reflected trace vector the **actual** pair mass measure \(d\rho_{f,g}\) from [the radial-pair theorem](coulomb-vacuum-obstruction.md) must dominate Lebesgue measure on the full open half-line above \(2\inf\operatorname{supp}\eta\), since every form factor is positive there. More precisely, let the tensor center be at distance \(s_T\) from the mirror, larger than its radius, and place the magnetic center with its own strict buffer. Existence of a representing vector on this fixed pair's translation span is equivalent to \(a_{f,g}(l)dl=b(l)d\rho_{f,g}(l)\) with \(\int e^{-2s_Tl}|b(l)|^2d\rho_{f,g}(l)<\infty\). This follows from shell disintegration and transform uniqueness as in [the single-pair Gram test](spherical-screen-spectrum.md): the transverse integral of \(e^{-2s_T E}d^2p/(2E)\) is \(\pi e^{-2s_Tl}/(2s_T)\). It applies in particular to the disjoint ball and shell used in the radial-pair theorem.

Take \(f,g\) nonnegative radial with integral one, supported in a ball and a disjoint concentric shell before contraction. Place the pair center a fixed distance \(s\) on the magnetic side of an OS mirror. The actual centered two-spin states are uniformly bounded by the [crossed Lebowitz estimate](squeezed-radial-pair.md); take a weakly convergent subsequence with limit \(V_s\). For a fixed nonzero, nonnegative compact radial trace mask \(I\phi\) strictly buffered on the other side, suppose its finite reflected tensor vector produces the canonical exterior pair readings, also under all further positive-time and transverse translations of the source. Bounded translation operators preserve weak convergence. Its translated matrix element against \(V_s\) must therefore have the radial exterior function in (3). Taking the trace gives \(-2\Delta U_\eta\) there. Smearing around the tensor center replaces each \(Y_l\) by \(A_\phi(l)Y_l\), where \(A_\phi(l)=\int\phi(x)\sinh(l|x|)/(l|x|)dx>0\), by radial Yukawa averaging. The scalar cross density is exactly
\[
                    -2l^2 A_\phi(l)\beta(l)\,dl .                         \tag{6}
\]
It has strictly negative density for every \(l>2\inf\operatorname{supp}\eta\). For large fixed center separation all the spectral integrals converge after the physical exponential damping. The Fourier transform in the two transverse translations and Laplace uniqueness in the extra time therefore fix the cross measure in every bounded mass interval, with the usual shell measure \(d^2p/(2\sqrt{l^2+|p|^2})\) and the positive common buffer factor. This is the same uniqueness argument as in [the radial spectral test](spherical-screen-spectrum.md). The cross measure of two Hilbert vectors is absolutely continuous with respect to the projection-valued spectral measure evaluated in either vector, by Schwarz. Projecting to the invariant mass variable shows that **every** such native weak limit \(V_s\) must have mass measure dominating Lebesgue measure on the entire open interval \((2\inf\operatorname{supp}\eta,\infty)\). Equivalently its absolutely continuous part must have positive density almost everywhere there. In particular a weakly null radial shrinking family, or one limiting native sector missing a positive-Lebesgue-measure set above threshold, excludes the canonical exterior readings for that single trace vector. This requirement concerns a genuine bounded family of magnetic states of the interacting selector; its fulfillment by their Gram limits remains open.
