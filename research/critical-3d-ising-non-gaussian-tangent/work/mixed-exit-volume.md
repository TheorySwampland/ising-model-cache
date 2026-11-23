# Volume weight for a radius-mixed exit square

The auxiliary exit square in [the common-Green comparison](common-green-response.md) can be included in the original Binder sum if the exit buffer radius is independently randomized in the two factors. The comparison is for the squared norm of the **mixed exit vector**, not the mean squared norm of individual-radius exit vectors.

Fix \(r=\rho R\) with sufficiently small fixed \(\rho>0\), and use exactly the original critical SQ window and smooth fixed far \(M_R\). Center each inner cell at a deterministic lattice point \(c\) and let \(\mu_c\) be its uniform near law, supported at max distance at most \(r\) from \(c\). Independently of the starting point, choose \(b\) uniformly from the integers in \([2r,3r]\) and exit the open cube \(\|x-c\|_\infty<b\). Denote the mixed exit laws by \(\nu_c\) for the actual deterministic \(F\)-walk and \(\nu_c^0\) for simple walk. Every buffer and exit support is inside the near SQ window and the positive envelope plateau. Here and below one may round integer widths without changing the bounds.

## The simple-walk volume bound

For a given \(b\), any exit atom \(z\) has \(\|z-c\|_\infty=b\). For a coordinate \(i\) reaching its signed face, let \(T\) be the first hitting time of \(z_i\) by the \(i\)-th coordinate of continuous-time simple walk (rate 1 per oriented edge). The embedded chain is the required discrete simple walk. The event of first cube exit at \(z\) along that face implies both transverse coordinates are exactly at their \(z\)-coordinates at time \(T\). The coordinate processes are independent. Their one-dimensional Fourier bound \(\sup_a p_t(a)\le C(1+t)^{-1/2}\) gives
\[
 \Pr_x(\text{first exit at }z\text{ along face }i)\le C E_d[(1+T)^{-1}],
 \qquad d=|z_i-x_i|\ge r .
\]
This argument drops the condition of avoiding the other faces, so is an upper bound, not an assertion about the conditional cube exit law. The bounded solution to the one-dimensional discounted first-hit equation gives the Laplace transform
\[
 E_d[e^{-uT}]=\exp[-d\,\operatorname{arcosh}(1+u/2)] .
\]
Indeed the geometric bounded solution at distance \(d\) has adjacent-root sum \(2+u\) and boundary value one at distance zero. Integrating against \(e^{-u}\,\mathrm du\) gives \(E_d[(1+T)^{-1}]\le C d^{-2}\): for \(u\le1\) the exponent is at most \(-c d\sqrt u\), and for \(u\ge1\) at most \(-cd\). Summing over at most six faces gives a bound \(Cr^{-2}\) for the exit atom at fixed \(b\) and every permitted \(x\). Each \(z\) belongs to the exit shell of at most one \(b\). Therefore
\[
 \boxed{\|\nu_c^0\|_\infty\le Cr^{-3}.}
\tag{1}
\]
The probability kernels \(\nu_c^0\) are translations of one fixed template.

## Transfer to the original Binder weight

Use the same \(v_x,K_{xy}\) as in the common-Green comparison and set
\(U_c=\sum_x\mu_c(x)v_x\), \(V_c=\sum_z\nu_c(z)v_z\), and \(V_c^0=\sum_z\nu_c^0(z)v_z\). The actual norm \(\|V_c\|^2\) draws **two independent** random radii, starts, and exit walks, conditioned on the deterministic center. The fixed-square common-radius construction instead keeps every same-face pair on a surface and is not bounded by (1).

For each allowed radius and start, the [exact stopped path likelihood](stopped-walk-tilt.md) obeys \(\mathcal L\le C e^{C\tau/R^2}\) under simple walk, with \(\tau\) the cube exit time. Its second moment is uniformly bounded at small fixed \(\rho\), since all radii are \(O(r)\) and the exit time has a geometric tail in \(Cr^2\) blocks. The two independent path likelihoods have uniformly bounded product in \(L^2\), also after mixing radii, starts and centers. Since \(K\in[0,1]\), Cauchy–Schwarz gives
\[
 \overline{\|V_c\|^2}\le
       C\big(\overline{\|V_c^0\|^2}\big)^{1/2}.
\tag{2}
\]
Here the bar averages \(\asymp R^3\) translates whose deterministic windows fit the SQ envelope. This comparison has no additive \(O(\rho^2)\) error. By (1) and translation,
\[
 \frac1{|\mathcal C|}\sum_c\nu_c^0(y)\nu_c^0(z)
 \le |\mathcal C|^{-1}\|\nu_0^0\|_\infty\sum_c\nu_0^0(z-c)
 \le C R^{-3}r^{-3}.
\tag{3}
\]
The same coefficient bound holds for \(\mu_c^{\otimes2}\). Expanding \(K\) in the two physical far marks and using \(F_yF_z\asymp h_R^2\), nonnegativity of original fourth deficits, and the fixed outer variance \(\asymp h_R\), both volume arrays give \(B_R(g)\ge c\rho^3\) times their averaged Gram norm squared, as in [the entry–exit proof](common-green-response.md#a-weaker-target-for-binder-alone-needs-no-sign).

In particular, if \(\overline{\|U_c-V_c\|^2}\ge\delta>0\) on unbounded SQ scales, then at least one of \(\overline{\|U_c\|^2}\) and \(\overline{\|V_c\|^2}\) is at least \(\delta/4\). Equations (2)–(3) give the original Binder floor \(c\rho^3\min(\delta,\delta^2)\). A positive lower for \(\overline{\|U_c-V_c\|}\) implies the same criterion with its squared lower by Jensen. No sign of the common-Green projection is needed, and no magnitude lower is proved here. This addresses the physical weight of a genuine signed near-minus-exit test; it does not force a nonzero Fourier band or compare two changing far readouts.
