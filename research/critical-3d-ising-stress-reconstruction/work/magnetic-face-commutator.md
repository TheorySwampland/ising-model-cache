# The normal face commutator between past and future magnetic states

Take a single magnetic insertion on the time-zero row, transversely smeared by a smooth compactly supported $f$. Write $M_f$ for multiplication on that row by $S_R(f)=(R/A_R)\sum_y f(y/R)\sigma_{0,y}$. The real bounded smooth profile $k$ specifies the normal velocity on the plane. Use the positive additive operator $K_a(k)$ of the [row-reveal construction](sharp-time-energy.md), in the original infinite free critical state. Let $u,v$ be the original row predictions of magnetic preparations in the future and the past, respectively, each separated from this row by a fixed positive physical time. Each preparation can be a product of any fixed finite number of smooth compactly supported bulk magnetic probes; the empty preparation is allowed. Within a preparation the supports can overlap.

For these vectors the following difference tends to zero at the **original Ward normalization**:
$$
 \langle u,[K_a(k),M_f]v\rangle-
 \langle u,[K_a(1),M_{kf}]v\rangle \longrightarrow 0 .            \tag{1}
$$
In particular the vacuum-action estimate in [the one-field calculation](magnetic-face-action.md) extends to a marked magnetic field in between two independently prepared states. A source-free positive time separation above and below the marked row is used in the proof.

## A high-moment estimate for the change across one row

Use the stationary original rows $A$ at time $-a$ and $B$ at time zero. Write $Y_0=\mathbb E[Y(B)\mid A]$ and $\delta Y=Y(B)-Y_0$. The reflected row $B'$ at time $-2a$ is a conditionally independent copy of $B$ given $A$. For the linear row field $s=S_R(f)$, conditional Jensen and Gaussian domination give
$$
 \|\delta s\|_p\le\|s(B)-s(B')\|_p
       \le C_{p,f,\beta_c}\sqrt{R/\chi_R}\qquad (p<\infty).
                                                                    \tag{2}
$$
For the second inequality, on an even periodic box the signed coefficient vector $g$ of the difference has zero sum. Gaussian domination for the nearest-neighbor Ising model bounds its log moment-generating function by $C_{\beta_c} t^2 (g,(-\Delta)^{-1}g)$, for every real $t$. This follows by completing the square in the shifted quadratic nearest-neighbor interaction, using $Z(h)\le Z(0)$. Binary spins correspond to a symmetric two-atom one-site measure and coupling $\beta_c/2$ in the squared-difference Hamiltonian. The inverse Laplacian norm is at most the squared norm of any edge flow with divergence $g$, by orthogonal projection onto gradients. Route the coefficient $R f(y/R)/A_R$ directly along two temporal bonds at each column. The sum of squared flows is at most $C_f(R/A_R)^2 R^2=C_f R/\chi_R$. Integrating the sub-Gaussian tail gives (2). Take the even torus exhaustion at fixed $R$: uniqueness at this critical coupling identifies its limit with the original free state. The same proof holds for $S_R(kf)$. [Gaussian domination, Friedli–Velenik §10.5.3](https://www.mat.uniroma3.it/users/betta/ME440/Velenik_Friedly_Statistical_Mechanics_of_Lattice_Systems.pdf#page=481) · [Critical uniqueness](https://arxiv.org/abs/1311.1937)

## Paying the terms with two changing prepared states

It suffices to consider real row vectors and then use complex linearity and conjugation. First suppose both underlying preparations have sup norm at most $M$ and uniformly bounded original second moments. Write $T_k=\sum_x k(x/R)D_x$ on the two-row probability space for a fixed reveal order. The differences $D_x$ are orthogonal projections, so $T_k$ is self-adjoint, commutes with multipliers measurable on $A$, vanishes on them, and has norm at most $\|k\|_\infty$. For the random-order choice, apply the bounds at the order level and average; the infinite-priority limits follow as in the sharp-time note (or first use the exhaustive approximants). In the following pairings the row vectors are lifted to functions of $B$.

Any prepared $u$ has a buffer of $m\asymp h/a$ transfer steps after reserving a fixed fraction of its physical gap $h>0$. Conditional Jensen bounds the norm before the buffer. Hence
$$
 \|\delta u\|_2^2=\langle u,(I-P^2)u\rangle\le C_h a,
 \qquad \|T_k u\|_2\le C_{h,k}\sqrt a ,
$$
and likewise for $v$, independently of $M$. Also $\|u_0\|_\infty,\|v_0\|_\infty\le M$.

The form of the first commutator, before the factor $(2a)^{-1}$, is exactly
$$
 \mathbb E[(T_k u) s v-s u(T_k v)].
$$
The $s_0$ contribution cancels by commutation with the row-$A$ multiplier. In the remaining expression split $u=u_0+\delta u$ and $v=v_0+\delta v$. The terms containing $v_0$ or $u_0$ become
$$
 \sum_x \mathbb E\big[k(x/R)D_x s\,
             (v_0D_xu-u_0D_xv)\big]
$$
by conditional projection. Subtract the same formula with unit weight and field $s'=S_R(kf)$. Dividing by $2a$ and applying Schwarz bounds this error by $C_h M\|k V s-Vs'\|$, where $V=((2a)^{-1/2}D_xJ)_x$. Estimate (3) of the [one-field calculation](magnetic-face-action.md) makes this at most
$$
 C M\left(\chi_R^{-1/3}\log^{4/3}(2R)+R/\chi_R\right)^{1/2}.
$$

The terms with two changes have the form $\mathbb E[\delta s(\delta v\,T_k u-\delta u\,T_k v)]$. Choose $p>6$ and $1/q=1/2-1/p$. Interpolation between the second moment and the bound $2M$ gives $\|\delta v\|_q\le C a^{1/q}M^{2/p}$, and likewise for $u$. Apply Hölder with (2) and the bound on $T_k u$. After division by $2a$, their absolute contribution is bounded by
$$
 C_{p,h,k,f}\,R^{1/p}M^{2/p}\sqrt{R/\chi_R}.
$$
The identical estimate applies to the unit weight and $s'$. This is where the higher moments of the normal row difference are needed; the ordinary norm of an individual unbuffered row field need not stay bounded.

For the original magnetic products, clip each *preparation before conditioning* at $M=R^{1/50}$. Its second moment stays bounded, and the discarded part has $L^2$ norm $O_D(R^{-D})$ for any fixed $D$ by the actual Ising moment envelope and a sufficiently high fixed moment. Contraction of conditional prediction transfers this bound to row vectors. At a fixed mesh $\|K_a(k)\|\le \|k\|_\infty/(2a)$ and the lattice multiplier $M_f$ has at most polynomial sup norm, so this clipping does not change the limiting commutator. With $p=24$ both displayed errors vanish by $\chi_R\gtrsim R^{4/3}$. This proves (1) without a loss of magnetic normalization or restriction to two-point functions.

## Ward sign and the open face problem

Write the preparations as $F_+,F_-$ with the future on the bra side, and write $m_{F_+F_-}(t,w)$ for the smooth pinned magnetic moment of the other legs. Conditional independence of the two halves at the marked row identifies the unit-weight commutator with the difference of two full original moments divided by $2a$. In the positive term the past preparation is moved two rows earlier; in the negative term the future preparation is moved two rows later. The marked field has transverse profile $kf$ in both. Shift the translations to the smooth bulk smearings. Their finite differences converge to the sum of the derivatives of all the unmarked test profiles. By translation invariance this is the time derivative of the pinned function in its marked coordinate. More explicitly the row sum is a two-dimensional Riemann sum with weight $R/A_R$ on spins and the pinned prefactor $R^3/A_R$; the product of the latter with $R^{-2}$ gives the former. Smooth pinned interpolation and moment convergence, as in the one-field proof, give
$$
 \lim_a\langle u,[K_a(k),M_f]v\rangle
 =\int_{\mathbb R^2} k(w) f(w)\,
              \partial_t m_{F_+F_-}(0,w)\,d^2w .
$$
This is the equal-time normal translation contact for a finite face profile, with other insertions on both sides. Reversing the time orientation reverses the generator convention.

An equal-time commutator leaves all row multiplication terms in the face charge undetermined. Also the reveal construction transmits information through the rest of the row; its commutator control does not localize its kernel as an operator. To obtain a stress tensor one still needs face insertions localized on the original spins, with the correct vacuum correlations and source-free variation as the face moves. In particular moving a nonconstant normal profile through a source-free slab must be balanced by the tangential flux on its sides. The [open-layer identity](open-layer.md) keeps this side contribution in the original weights. The present calculation fixes the contact any such localized representative must have, including when the marked site is between other magnetic preparations.

## Locality of the contact and source-free face motion

There is also a local row-matrix representative of the commutator in (1). In a finite transverse section, the full generator commutator with $M_{kf}$ has the two-step transverse stencil from [the slab calculation](slab-generator.md), with the sign reversed for the positive Hamiltonian. Its error in two original buffers is at most $C_h a^2\|M_{kf}\|$, which vanishes with the stated magnetic normalization. Replacing $K_a(1)$ by the full Hamiltonian in this commutator costs $o(1)$ on the specified magnetic preparations: the one-sided buffered spectral error is $O_h(a)$, and the norm of $M_{kf}$ times a clipped endpoint is at most $C M R/\sqrt{\chi_R}$ in the original row Hilbert space. In particular, for disjoint supports of $k,f$, the commutator in (1) vanishes in the limit on the two-sided magnetic tests. This locates the contact; the same-side matrix elements of a face are additional data. Adding a real row multiplication term linear in $k$ and vanishing for the constant profile leaves the plane normalization and all equal-time magnetic commutators unchanged.

One can test the remaining source-free variation using the same uncut transfer. Put $H=-\log P$, $K=K_a(1)$, and $E=H/a-K$, using buffered functional calculus for the logarithm. Since the positive measure gives $K_a(k)=K^{1/2} C_k K^{1/2}$ with $\|C_k\|\le\|k\|_\infty$ (equivalently use the polar decomposition of $V$), the spectral bound $0\le t-(1-e^{-2t})/2\le t^2$ yields
$$
 \|P^m[E,K_a(k)]P^m\|
 \le 2\|k\|_\infty\,\|P^m E K^{1/2}\|\,\|K^{1/2}P^m\|
 \le C\|k\|_\infty a h^{-3},\qquad am\ge h.
$$
Indeed $K^{1/2}\le (H/a)^{1/2}$, so the first scalar norm costs $O(a h^{-5/2})$ and the second $O(h^{-1/2})$. These expressions also define the bound if the zero spectral value is present by continuous extension after buffering. Consequently the derivative in face time, between fixed prepared states with buffers on both sides, is approximated by $[K,K_a(k)]$ with a vanishing original-state error.

For a fixed reveal order write $K_x=(2a)^{-1}J^*D_xJ$. In a finite section the latter commutator is exactly
$$
 [K,K_a(k)]=\frac12\sum_{x,y}[k(y/R)-k(x/R)] [K_x,K_y].
$$
For the priority average one first forms this expression with both increments at the same order, then averages. The identity holds since the total $K$ is independent of the order. For $x\ne y$, orthogonality gives
$$
 K_xK_y=-(2a)^{-2}J^*D_x(I-JJ^*)D_yJ ,
$$
where $JJ^*$ conditions on the upper row $B$. In infinite volume one may take finite partial sums in the product of the strongly convergent bounded forms at fixed mesh. This retains the original signs and both magnetic endpoint weights. The profile difference measures the variation that must pass through the sides of the face. The terms need not be concentrated on nearby transverse pairs. No Ward-normalized bound suppressing pairs a fixed positive distance apart in this last signed sum is obtained here. Proving such locality, or identifying a local current plus a row multiplication correction with the same response, is the next conservation estimate.
