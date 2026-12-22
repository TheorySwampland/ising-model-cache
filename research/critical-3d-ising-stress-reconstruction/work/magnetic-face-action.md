# A transversely weighted normal translation on a single magnetic row field

Use the original infinite-plane Markov operator $P$, the normalized sharp row field $S_R(f)=(R/A_R)\sum_y f(y/R)B_y$, and the positive forms $K_a(k)$ from [the sharp-time estimate](sharp-time-energy.md). Here $k$ is a real smooth bounded transverse profile with bounded first derivatives. It may have compact support on a face. The sign convention is that the positive time Hamiltonian is $-\log P/a$. The face calculation concerns its positive sign. At zero spectral value, expressions $P^m\log P$ use the continuous extension for $m>0$.

For $am\ge h>0$, any smooth compactly supported $f$, and any exhaustive order of the row sites, including the translation-covariant priority average constructed in the sharp-time note (by uniformity and passage to that average), the following convergence holds in the original row Hilbert norm:
$$
 \left\|P^m K_a(k) S_R(f)-
       \frac{-P^m\log P}{a}\,S_R(kf)\right\|_2=o(1).
 \tag{1}
$$
All quantities on the two sides live on the same lattice. This includes a velocity varying across the support of the magnetic source. For a sharp patch containing that support with a positive lateral margin, (1) holds with $kf=f$; for a patch separated from it the right hand side is zero. The sharp-patch cases follow directly from the unnormalized leakage estimate in the linked note and positive-form Schwarz. The arbitrary smooth profile calls for a weighted estimate at scales below the size of the source.

## Moving the transverse weight onto the magnetic source

Use the direct sum map $Vf=((2a)^{-1/2}D_x J f)_x$ from the [row-reveal decomposition](plane-energy-measure.md). Then $K_a(k)=V^*kV$, where $k$ multiplies the component at $x$ by $k(x/R)$, and $V^*V=K_a(1)$. Spectral calculus gives $\|P^m V^*\|^2\le C/h$. It suffices first to control
$$
 \|k V S_R(f)-V S_R(kf)\|^2.
$$
For the positive kernel $b_x(y,z)$ in the sharp-time note this squared norm is
$$
 \frac{1}{2\chi_R}\sum_{x,y,z} \overline{f(y/R)} f(z/R)\,
      [k(x/R)-k(y/R)][k(x/R)-k(z/R)] b_x(y,z).
$$
Entrywise positivity, $2|uv|\le |u|^2+|v|^2$, symmetry in $y,z$, and boundedness of $f$ reduce this to
$$
 \frac{C_f}{\chi_R}\sum_{y\in R\,\operatorname{supp}f}
       \sum_{z,x}|k(x/R)-k(y/R)|^2 b_x(y,z).                    \tag{2}
$$

We detail an all-scale bound on the inner sum. For $2\le d\le R$ let $D(d)$ be the supremum over $y$ of $\sum_{|x-y|>d}b_x(y,y)$. The original reflected difference and arbitrary-field covariance domination give
$$
 D(d)\le C\sum_{j\ge0}q(c2^jd)^2
      \le C\min\{d^{-2},\chi_R^2 d^{-6}\log(2R)\}.
$$
Indeed $q(cd)\le C\chi_R/d^3$ by axial monotonicity and the lower comparison on a smaller cube; this bound applies to every later dyadic shell. Beyond radius $R^3$ use infrared and sum a geometric tail of size $O(R^{-6})$. This tail fits the second bound since $d\le R$ and $\chi_R\ge1$. Distances below a fixed lattice constant can be covered by enlarging constants.

For $1\le l\le d/2$ the near/far split of the second leg in the sharp-time note now gives
$$
 L_y(d):=\sum_z\sum_{|x-y|>d}b_x(y,z)
 \le C [l^2 D(d/2)+1/l].
$$
The far-leg estimate uses $\sum_x b_x(y,z)=M(y-z)$ and the summable reflected kernel. Choose $l$ comparable to $\min(d/2,D(d/2)^{-1/3})$, rounded and bounded below by one. This yields
$$
 L_y(d)\le C\,[\chi_R^{2/3}\log^{1/3}(2R)d^{-2}+d^{-1}].
$$
In (2), dyadic shells of radii $d\le R$ have squared velocity difference bounded by $C_k d^2/R^2$; beyond $R$ use the bounded difference and $L_y(R)$. At bounded distances use $\sum_{xz} b_x(y,z)=\sum_z M(z)<\infty$. There are $O_f(R^2)$ choices of $y$. We obtain
$$
 \|k V S_R(f)-V S_R(kf)\|^2
 \le C_{f,k}\left(\chi_R^{-1/3}\log^{4/3}(2R)+R/\chi_R\right)=o(1).
 \tag{3}
$$
The power floor $\chi_R\gtrsim R^{4/3}$ is sufficient. This bound is on the complete assigned forms at the original energy normalization. It transfers to the row norm after applying $P^m V^*$.

Finally the scalar estimate for $(I-P^2)/2+\log P$ after multiplying on one side by $P^m$ is $O(m^{-2})$. The row-field norm satisfies $\|S_R(kf)\|\le C R/\sqrt{\chi_R}$ by the infrared layer sum. Thus the additional error in (1) is at most $C_h/\sqrt{\chi_R}$. In the sharp patch case, the same comparison is used after applying $\|P^m V^*\|$ to the leakage into the complement (or into the separated patch).

## A mixed magnetic Ward test in the original state

Put the marked row at time zero. Let $F$ be a product of a fixed finite number of smooth, normalized magnetic probes supported at times greater than a fixed positive $h$, possibly overlapping each other. Its original conditional row prediction $\psi_F$ has an empty buffer $P^m$, with $m\asymp h/a$ and the pre-buffer norm bounded by conditional Jensen and the magnetic moment envelope. The real pairing $\langle\psi_F,K_a(k)S_R(f)\rangle$ therefore differs by $o(1)$ from the analogous full-plane difference quotient with magnetic test $kf$. For complex tests use conjugation in the first argument. With the positive Hamiltonian convention that quotient is exactly
$$
 \frac{1}{2a}\,\mathbb E\big[S_R(kf)(F-F^{+2})\big],
$$
where $F^{+2}$ moves all future magnetic spin readouts two rows later. To see this, use $V^*V=(I-P^2)/(2a)$ and the stationary row Markov identity for these two extra transfer steps.

On an original bulk magnetic moment subsequence write $m_F(t,u)$ for the distributional bulk moment pinned at $(t,u)$ with the other smooth tests in $F$. It is a smooth function of this marked coordinate. The original smooth extensions $(R^3/A_R)\mathbb E[\sigma_0\prod_j X_a(g_j(\cdot+(t,u)))]$ converge in every fixed local $C^k$ by the bounded derivatives and uniqueness argument in [the sharp-region construction](sharp-region-translation.md). Moving the future tests later shifts their smear arguments backwards, so the quotient above is a Riemann sum of backward differences of the pinned function in the marked time. It follows that
$$
 \lim_a\langle\psi_F,K_a(k)S_R(f)\rangle
   =\int_{\mathbb R^2} k(u) f(u)\,\partial_t m_F(0,u)\,d^2u .
 \tag{4}
$$
No convergence rate or separate unbuffered $L^2$ limit of the row field is used. The normalization in (4) is the same as for the full-plane generator. In particular if a two-point tangent has a strictly decreasing radial covariance away from zero with negative radial derivative there, positive tests with separated times detect a nonzero response. Such contact-free actual subsequences are described in the pinned [plane-trace construction](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/actual-plane-trace.md). No new branch assumption is needed for (1) or (4). The sharp magnetic insertion lies at the tested time face. Formula (4) is thus a localized contact test with a genuinely separated second probe.

## A diverging microscopic buffer and a two-source test with fixed physical buffers

The marked field may also be separated from the cut by $j$ empty lattice steps. In (1) replace $S_R(f)$ by $P^j S_R(f)$ on the left and $S_R(kf)$ by $P^j S_R(kf)$ on the right. In (3) the squared error has at most an extra factor $C(1+j)$. Here are the necessary changes. In a reveal, the coefficient for the row vector $P^j B_y$ is the conditional covariance of $B_x$ with the spin at $y$ on the row $j$ steps later. This follows by conditioning on the entire $B$ row. It is nonnegative, bounded by $Cq(c|x-y|)$ by arbitrary-field domination, and its mean is at most $G(x-y,j)-G(x-y,j+2)$ by the prediction and reflection argument. The total kernel summed over reveals is now $M_j(w)=G(w,2j)-G(w,2j+2)$. For either difference use evenness in time and telescope the second time differences from time zero to $2j+1$. Each costs $Cq(c|w|)/(1+|w|)^2$ uniformly by the pinned native second-difference estimate at the three-dimensional displacement (bounded displacements cost a constant). Thus the diagonal tail bound and the far-leg mass bound before (2) acquire at most a factor $C(1+j)$. Use the same cutoff $l$ as for $j=0$, obtaining this factor once in (3). The last one-sided spectral error remains unchanged since $P^j$ is a contraction. For instance $j=\lfloor R^{1/4}\rfloor$ works at all sufficiently large scales. As $ja\to0$, (4) has the same limit by smoothness of the pinned magnetic correlations. A fixed positive macroscopic displacement of the marked field would require stronger control.

There is also a lower bound when *both* magnetic probes have fixed positive physical buffers. Fix an open bounded patch $B$ and let $\psi_F$ be the prepared future magnetic state as above, with its reflection on the other side. For each real $f\in C_c^\infty(B)$, (4) with the indicator of $B$ gives the limit of the cross term with the sharp-time tester. Positivity and Schwarz yield
$$
 \langle\psi_F,K_a(B)\psi_F\rangle\;
 \langle S_R(f),K_a(B)S_R(f)\rangle
 \ \ge\ |\langle\psi_F,K_a(B)S_R(f)\rangle|^2 .
$$
By positivity the second factor is at most the full-plane energy, whose leading coefficient is $m_*\int f^2/(2s_R)$, $s_R=\chi_R/R^2$. Optimize over the fixed test functions after taking a lower limit. On the same original subsequence this gives
$$
 \liminf_{R\to\infty}
 \frac{\langle\psi_F,K_a(B)\psi_F\rangle}{s_R}
 \ \ge\ \frac{2}{m_*}\int_B |\partial_t m_F(0,u)|^2\,d^2u.
 \tag{5}
$$
For complex states use complex tests and polarization of the sharp-time energy formula. For a single real magnetic profile and its reflection, (5) directly concerns two smooth buffered probes. It gives a constant-order positive signal if the derivative is nonzero and $s_R$ is bounded below. On a sequence with $s_R\to0$, (5) pays the indicated susceptibility factor. In particular the exact one-field charge (4) has not been transferred without loss to the two-buffer diagonal form on that branch.

The extension to the commutator between independent past and future magnetic preparations is proved in [the two-sided calculation](magnetic-face-commutator.md).
