# Normal flux on separated slabs and its local commutator stencil

Fix a lattice coordinate as the normal and take the translation in that same coordinate. On separated slabs the exact closed-collar data have a common, additive representative as transfer matrix elements. Its bound costs one inverse *physical* gap even for bounded lattice-dependent probes with arbitrary variation inside each slab. A centered one-step rewire differs from this representative by order $a^2$ in the same testing norm. This constructs the normal flux integrated over a full transverse section. A transverse cut has a perimeter bound and a strictly localized representative of its infinitesimal variation between buffered states. Its finite variation in the original state remains open.

## Transfer representation

Start on an infinite cylinder with finite transverse section, using the stationary zero-field nearest-neighbor Ising state at the specified critical coupling. Take free lateral edges and center an increasing sequence of square sections at the origin. Write the symmetric row transfer divided by its largest eigenvalue as
$$
 T=D K D /\lambda_0,\qquad
 D(s)=\exp\left({\beta_c\over2}\sum_{\langle i,j\rangle_\perp}s_i s_j\right),
 \qquad K(s,t)=\prod_i e^{\beta_c s_i t_i}.
$$
Every one-site matrix in $K$ is strictly positive definite. Hence $0<T\le I$ and its normalized positive Perron vector $\Omega$ has eigenvalue one. The row process is the reversible Markov chain with transition $P(s,t)=T(s,t)\Omega(t)/\Omega(s)$ and marginal $\Omega^2$. Multiplication by $\Omega$ identifies its $L^2$ space with the symmetric transfer space.

Consider $k$ ordered slabs, with a bounded observable $F_j$ depending on spins between the first and last row of slab $j$, endpoints included. Their kernel $K_j$ is the transfer between these rows with $F_j$ inserted (a multiplication operator for one row). For any endpoint vectors its matrix element is an endpoint pairing in the stationary path measure with insertion $F_j$. Cauchy–Schwarz therefore gives $\|K_j\|\le\|F_j\|_\infty$. Using the integer distance $m_j$ in row steps from the last row of slab $j$ to the first of slab $j+1$,
$$
 M=\mathbb E\prod_j F_j =
 \langle\Omega,K_1T^{m_1}K_2\cdots T^{m_{k-1}}K_k\Omega\rangle .
$$
In particular the estimate is independent of transverse area and slab thickness. Positive displacement below moves a *probe support* one row forward. Moving the argument of a test function forward moves its support backward and reverses all first derivative signs.

## A common additive insertion

Let $s_j\in\{0,1\}$ record whether the whole probe is transported, and let $h>0$ with $a m_j\ge h$ in every intervening gap. Set $d_j=s_{j+1}-s_j$. Define $M_s(t)$ from the preceding product by replacing $m_j$ with $m_j+d_jt/a$. A common translation of every probe has no effect, consistently with stationarity. At $t=\pm a$, $M_s(t)$ is **exactly** the expectation with the selected probes moved $\pm1$ lattice steps. When the probes are buffered for a native closed rewire implementing the indicated split, its signed response is accordingly $W_s=(M_s(a)-M_s(-a))/(2a)$, with the support-shift sign just specified.

For any gap and real $m>0$, functional calculus gives
$$
 \|T^m(\log T)^r\|\le (r/(em))^r\quad(r\ge1),\qquad \|T^m\|\le1 .
$$
Consequently for $a\le h/2$, $r\ge1$ and $|t|\le h/2$,
$$
 |M_s^{(r)}(t)|\le C_{k,r}h^{-r}\prod_j\|F_j\|_\infty .
$$
Indeed every differentiated gap contributes $r_j$ powers of $(d_j/a)\log T$ where it retains at least $h/(2a)$ transfer steps. Sum the finitely many Leibniz terms with $\sum_j r_j=r$.

Put $L_s=M_s'(0)$. It is the sum over gaps of the *same* insertion $a^{-1}\log T$ alongside $T^{m_j}$, with coefficient $d_j$. Thus it is linear in the mask, cancels internal boundaries identically and vanishes on the full mask. Taylor's integral remainder gives
$$
 |L_s|\le C_k h^{-1}\prod_j\|F_j\|_\infty,\qquad
 |W_s-L_s|\le C_k a^2h^{-3}\prod_j\|F_j\|_\infty .
$$
For disjoint masks this bounds the exact-rewire gluing defect by three such errors. For $k=2$ with both masks occupied separately, the defect is identically zero even at finite mesh by joint translation invariance. The estimate applies to every fixed number of ordered rough probes, including microscopic functions that need not be rescaled magnetic insertions. It bounds multilinear product tests and does not bound the standard deviation of the boundary likelihood with respect to the original spin law. For magnetic products whose lattice supremum grows, the rough-probe bound does not by itself imply a small error; smooth translated-source estimates still apply in their own normalization. In the two-slab case the endpoint vectors can be bounded instead by the stationary $L^2$ norms of their probes via conditional Jensen. The same improvement applies at the two outer endpoints of a longer chain.

## A transverse-local implementation of the commutator

For any planar matrix $A$ in finite section (including nondiagonal local observables) put
$$
 D_a(A)={TAT^{-1}-T^{-1}AT\over2a}.
$$
If the starting footprint is $X$, each conjugation by $D^{\pm1}$ enlarges it by at most one nearest-neighbor step: all diagonal factors commute, so those initially disjoint from the footprint can be canceled before conjugating. Conjugation by $K^{\pm1}$, a product of single-site matrices, preserves the footprint. Both terms of $D_a(A)$ are thus supported on the two-step enlargement of $X$. Their scalar Perron factors cancel. For fixed local footprint the stencil stabilizes as the transverse section grows around it.

The true generator has the following *sandwiched* estimate in operator norm, for $am\ge h\ge2a$:
$$
 \left\|T^m\big([a^{-1}\log T,A]-D_a(A)\big)T^m\right\|
   \le C a^2h^{-3}\|A\| .
$$
Differentiate $B(t)=T^{m+t/a}A T^{m-t/a}$. Its derivative at zero gives the sandwiched commutator, and its centered difference at $t=\pm a$ gives the sandwiched stencil. Each term of the third derivative is bounded by $C h^{-3}\|A\|$ in the whole interval by the same spectral estimate on the two sides. This identifies a local representative of the *action* of uniform normal translation on a planar insertion between separated states. Neither $\log T$ as an unsandwiched observable nor a regional charge density is produced by the stencil.

## A transverse patch and its common seam

In a finite transverse section let $A,B$ be adjacent disjoint patches with free lateral edges, and $N$ the number of nearest-neighbor edges joining them. Write $M_C$ for the **unnormalized** row transfer of patch $C$ and set $M_0=M_A\otimes M_B$. Define
$$
 V=\beta_c\sum_{\langle i,j\rangle:\ i\in A,\ j\in B} Z_i Z_j,
 \qquad M_s=e^{sV/2} M_0 e^{sV/2},\qquad 0\le s\le1 ,
$$
so $M_1=M_{A\cup B}$. Here $Z_i$ multiplies by the spin on the cut row. With the diagonal factor of $M_0$ denoted by $D_0$ and the common product of vertical single-site matrices by $K$, compare $D_0 e^{V/2} K e^{V/2}D_0$ to $D_0 K D_0$. The ratios of their quadratic forms lie between $e^{-c_\beta N}$ and $e^{c_\beta N}$: the operator norms of $K^{1/2}e^{\pm V/2}K^{-1/2}$ are at most a product of $N$ constants, each the norm of a two-site conjugated bond factor. Operator monotonicity of the logarithm yields
$$
 \|\log M_1-(\log M_A)\otimes I-I\otimes (\log M_B)\|\le c_\beta N .
$$
Perron normalization costs at most the same extra scalar bound. This controls the finite cut in operator norm. In the Ward normalization the cost for fixed physical perimeter of an ordinary patch is $O(a^{-2})$. The commutator stencils from the full and cut transfers agree exactly on planar observables more than two steps from the seam, because all gate factors in their respective conjugations agree on that neighborhood.

### Local representative of the derivative at the full seam

In fact there is a two-step transverse strip estimate for the **infinitesimal** cut. Set $L_s=\log M_s$, $P_s=M_s/\lambda_s$ at its Perron value, and $\operatorname{ad}_L X=[L,X]$. In an eigenbasis of $L_s$, differentiation of the exponential multiplies the $(i,j)$ matrix element of $\dot L_s$ by $(e^{l_i}-e^{l_j})/(l_i-l_j)$, with the continuous diagonal value. Since $\dot M_s=(VM_s+M_sV)/2$, this gives
$$
 \dot L_s=f(\operatorname{ad}_{L_s})V,\qquad f(x)=\tfrac{x}{2}\coth(x/2),\quad f(0)=1.
$$
The scalar argument can be made into an operator-norm estimate without a dimension factor. Write $c_n=2\pi n$. The partial fraction expansion of $\coth$ gives
$$
 f(x)=1+2\sum_{n\ge1}\frac{x^2}{x^2+c_n^2}
      =1+\frac{x^2}{12}+x^4 g(x),\qquad
 g(x)=-2\sum_{n\ge1}\frac{1}{c_n^2(x^2+c_n^2)} .
$$
Indeed $2\sum c_n^{-2}=1/12$. The negative of $g$ is a Fourier transform of a finite positive measure: each $(x^2+c^2)^{-1}$ is the transform of $e^{-c|t|}/(2c)$. The total mass is $2\sum c_n^{-4}=1/720$. Hence $g(\operatorname{ad}_{L_s})$ is a signed average of unitary conjugations of absolute mass $1/720$. It commutes with left and right multiplication by $P_s^m$. Expanding four commutators with $\log P_s$ (the scalar subtraction drops out) and applying the two-sided spectral bound above gives
$$
 \|P_s^m(\dot L_s-V-\tfrac1{12}\operatorname{ad}_{L_s}^2 V)P_s^m\|
 \le C m^{-4}\|V\|.
$$
Replace the double commutator by the second centered difference
$$
 C_s(V)=M_s V M_s^{-1}+M_s^{-1}V M_s-2V .
$$
For $m\ge2$, applying Taylor's theorem to $P_s^{m+u}V P_s^{m-u}$ at $u=0,\pm1$ bounds the change between its second derivative and its second centered difference by $C m^{-4}\|V\|$ in operator norm. The two diagonal gate layers and the product vertical kernel keep each summand of $C_s(V)$ within two transverse steps of its bond. Thus
$$
 \left\|P_s^m\left(\dot L_s - V - \tfrac1{12} C_s(V)\right)P_s^m\right\|
 \le C_\beta N m^{-4}.
$$
The approximant is self-adjoint since its two conjugated terms are adjoints. For normalized logarithms subtract $(\log\lambda_s)' I$; this scalar equals the Perron expectation of $V$, by the differentiated simple eigenvalue equation, and is also the Perron expectation of the approximant. The strip correction therefore has a specified centering. All constants are uniform in patch size and $s$. For $m\ge h/a$, $N=O(\ell/a)$ along a cut of fixed physical length $\ell$, the error after division by $a$ is $O(\ell a^2 h^{-4})$. In particular $s=1$ is an original-state estimate for the derivative of the cut coupling. The inserted operator varies the actual transverse seam bonds. It does not move a general compact region of magnetic sources. Integrating in $s$ would compare finite patch charges, but the displayed bound uses $P_s^m$ on both sides. Controlling the finite cut paired with $P_1^m$ requires an additional change-of-state or signed integral estimate.

## Exhaustion and the remaining density estimate

At each fixed lattice spacing and for finite spin supports, the stationary cylinders with increasing free lateral section converge locally to the infinite-volume free state. One justification is first to exhaust the normal length at fixed transverse width (Perron convergence), and then to exhaust the width. For finite spin monomials the even moments are monotone under increasing the encompassing free box by GKS, and odd moments vanish. The double exhaustion therefore has the full free-box limit. Finite local spin functions follow by expansion. The finite-cylinder response $W_s$ converges. The interpolated insertion $L_s$ also has a unique local matrix-element limit at each fixed $a,m_j$: approximate the continuous scalar function $x^{m_j}\log x$, extended by zero at zero, uniformly on $[0,1]$ by polynomials. Each term with an integer power replacing this single gap is a stationary local spin correlation with the gap changed accordingly (power zero identifies the two endpoint rows). Uniform kernel bounds control the approximation, and the other gaps retain their integer powers. This argument applies to local spin-product matrix elements; arbitrary vectors varying with transverse width are covered by the uniform finite-section bounds, with no claim that they have an infinite-volume limit.

One may likewise interpret sandwiched logarithms in an infinite OS transfer representation using the bounded spectral functions $x^m\log x$. Finite-section inverse matrices are used solely to derive the stabilized local stencil. No infinite-volume inverse is required. For arbitrary order on ordered slabs there is also a bound in magnetic moment norms. For each single differentiated gap in $L_s$, group the entire left and right products as two endpoint observables. Conditional Jensen and Hölder bound the product of their endpoint-vector norms by $\prod_j\|F_j\|_{2k}$. Consequently $|L_s|\le C_k h^{-1}\prod_j\|F_j\|_{2k}$, and each individual gap contribution differs from its centered **suffix**-translation quotient (suffix mask $1_{i>j}$ at gap $j$) by at most $C a^2h^{-3}\prod_i\|F_i\|_{2k}$. On the actual magnetic moment subsequence, use the original Wick envelope for these norms when each block is a fixed product of smooth normalized magnetic insertions. The smooth translated-source identity then passes each suffix quotient to the derivative with respect to every probe in that suffix. Summing with the coefficients $d_j$ assigns probe $i$ the coefficient $s_i-s_1$; joint translation invariance permits adding $s_1$ to every coefficient. Thus the common plane generator on this ordered family has the correct continuum magnetic Ward response at every fixed degree on the same subsequence. This argument uses no uniform supremum bound on the magnetic probes.

A next density test is to assign a charge $H_a(B)$ to a bounded *transverse* patch $B$ on a cut, with an error on buffered states controlled near its lateral boundary. Its commutator must reproduce the displayed stencil on insertions well inside $B$, vanish on distant insertions, and agree on adjacent patch seams. Passing from the commutator estimate above to a density by multiplying by local matrices or summing over sites would require estimates when the two-sided transfer buffer is missing at the multiplication. The displayed estimate has no such implication.

## A finite weak cut in the original buffered states

The varying-state estimate also yields a nonzero window of *finite* seam changes tested in the original states. Keep the fixed Hilbert space of the section. Let $S_s=V+C_s(V)/12$, $E_s=\dot L_s-S_s$, $t=1-s$ and $b=N\delta$, where $0\le t\le\delta$. The perimeter comparison applied from $s$ to $s+u$ gives $\|L_{s+u}-L_s\|\le C N|u|$. Indeed the two-site gate bounds in that proof are $e^{C|u|}$ per edge by the exponential series. The local conjugations of each seam bond cost a uniform constant, since only a bounded number of gates overlap a single bond. Thus $\|E_s\|\le C N$ even before buffering. Differentiating the normalized transfer gives $\|\dot P_s\|\le 2\|V\|$, using $|\partial_s\log\lambda_s|\le\|V\|$. Telescoping the powers of contractions proves $\|P_1^k-P_s^k\|\le C k t N$.

Take integers $2\le k\le m$. Reserve $m-k$ steps of the original buffer on each side. Replace the remaining $P_1^k$ by $P_s^k$ on the two sides of $E_s$, using the preceding bound for the replacement and the fourth-order estimate for the middle term. Integration gives the **original-state** inequality
$$
 \left\|P_1^m\left[L_1-L_{1-\delta}-
      \int_{1-\delta}^1 S_s\,ds\right]P_1^m\right\|/a
 \le C\frac{b}{a}\left(k^{-4}+k b\right).                     \tag{6}
$$
The inserted integral has a two-step transverse footprint about the seam. The same formula holds for normalized logarithms if the integral includes the known scalar $-\partial_s\log\lambda_s$. For $m\ge h/a$ with fixed $h>0$, choose $b\asymp a$ and $k\asymp a^{-1/5}$. This represents a finite cut of order one in the *a priori* Ward norm by a local strip with error $O(a^{4/5})$. No lower bound on its magnetic signal is implicit. More generally, for $a^5\lesssim_h b\ll1$ one can choose $k$ of order $b^{-1/5}$ truncated at $m$, and the bound is $O_h(b^{9/5}/a)$. A full deletion has $b=N$, beyond this estimate. Dividing the deletion into weak cuts transfers each estimate to the state at that cut. Summing them in the original buffered state still needs a bound on the resulting change of state. This is the remaining finite-seam problem even for the normal component.
