# A strictly local normal face realizing the closed-region contact

Fix a coordinate as time. The positive row-reveal charge has the correct [magnetic commutator](magnetic-face-commutator.md) and its whole-plane sum approximates the physical Hamiltonian after buffering. Here we instead construct a Hermitian charge supported on a site and its four transverse neighbors. Its commutator realizes the original **singleton spin-copy response exactly**, including for nonlinear row observables. Without a coincident probe its matrix element is an ordinary nearest-neighbor bond insertion. The local charge has a different whole-plane sum. We derive its source-free motion in [a separate calculation](local-face-motion.md).

## A bond derivative and its local row operator

Use the symmetric row transfer of the [finite-cylinder construction](slab-generator.md), writing it as $T=D V D/\lambda_0$, with positive row marginal vector $\Omega$. While differentiating a single vertical bond coupling, keep the common divisor $\lambda_0$ fixed. Thus the derivative $W_y(s,t)=s_y t_y T(s,t)$. Set
$$
 Q_y=\frac{W_yT^{-1}+T^{-1}W_y}{4a},\qquad
 Q(k)=\sum_y k(ay)Q_y .
$$
Here $Z_y$ multiplies by the spin and $X_y$ flips it in the symmetric row space with counting measure. Set $b_y=\sum_{z\sim_\perp y}Z_z$, $C=\cosh(2\beta_c)$, $S=\sinh(2\beta_c)$. The one-site vertical matrix has diagonal $e^{\beta_c}$ and off-diagonal $e^{-\beta_c}$. Its coupling derivative times its inverse is $(C I-X_y)/S$. Conjugation by the diagonal gates and averaging the two orders give
$$
 2a Q_y=\frac{C I-\cosh(\beta_c b_y)X_y}{S}.
 \tag{1}
$$
In particular $Q_y$ is even under global spin flip. Patches are exactly additive. Disjoint patches separated by more than two lattice steps commute, without any transfer buffer. Formula (1) is in the symmetric transfer representation. The physical spin insertion follows without using an infinite-volume inverse:
$$
 T Q_y T=(TW_y+W_yT)/(4a).
 \tag{2}
$$
Between preparations on rows at times at least $+a$ and at most $-a$, its matrix element is the expectation of the preparations times $e_{0,y}/(2a)$, where $e_{0,y}=\sigma_{0,y}(\sigma_{a,y}+\sigma_{-a,y})/2$. This identifies vacuum and two-sided separated-probe matrix elements at each mesh. The formula also applies at multiple time faces with disjoint intervening one-step buffers by placing (2) at each face. All native identities below stabilize on finite spin tests by free cylinder exhaustion at fixed $a$.

A row multiplication can be added to (1) without altering any commutator with a row spin function. For example, write $e_{i,x}=\sigma_x(\sigma_{x+e_i}+\sigma_{x-e_i})/2$ in lattice coordinates. Subtract $(e_{1,x}+e_{2,x})/(4a)$ on the row for the two transverse directions. In buffered tests the completed face is the original spin observable
$$
 (2a)^{-1}\big[e_{0,x}-(e_{1,x}+e_{2,x})/2\big].
 \tag{3}
$$
Its three axis versions sum to zero sitewise and its vacuum one-point function vanishes by cubic symmetry. This removes the cubic-invariant scalar in this particular bond combination. The trace choice is optional. Neither (2) nor (3) identifies the integrated face with the translation Hamiltonian in general separated tests.

## The exact contact for any row function

For every $y$, direct one-site conjugation in $T$ gives
$$
 [Q_y,Z_z]=\mathbf1_{y=z}\frac{T^{-1}Z_yT-TZ_yT^{-1}}{2a}.
 \tag{4}
$$
This exactly integrates the transverse-local commutator stencil of the full Hamiltonian on *all* the individual row spins. The finite difference is for the positive Hamiltonian, with the future on the bra side. Write $U,L$ for the future and past neighbor rows and $B$ for the central row. For a row function $p(B)$ set $\partial_y^b p=(p(B^{y,+})-p(B^{y,-}))/2$. It depends only on $B_{\ne y}$. Then for arbitrary endpoint preparations $F_+,F_-$, the operator identity has the matrix-element form
$$
 \langle u,[Q_y,M_p]v\rangle
 =\mathbb E\!\left[F_+ F_-\,\partial_y^b p(B)
                        \frac{U_y-L_y}{2a}\right].
 \tag{5}
$$
Take real observables here and use conjugation on the bra otherwise. To check the spectator $\partial_y^b p$ in (5), hold $U,L,B_{\ne y}$ fixed in the matrix product $T[Q_y,M_p]T$. Write $b=\sum_{z\sim_\perp y} B_z$. In a path with central row $B$, $T(B^y,L)/T(B,L)=\exp[-\beta_c B_y b-2\beta_c B_y L_y]$. The $y$-flip entry of the commutator in (1) is $B_y\cosh(\beta_c b)\partial_y^b p/(aS)$. The ordinary conditional distribution of $B_y$ is proportional to $\exp[\beta_c B_y (b+U_y+L_y)]$. After summing that spin, its multiplier apart from $\partial_y^b p/(aS)$ is
$$
 \frac{\cosh(\beta_c b)\sinh(\beta_c(U_y-L_y))}
      {\cosh(\beta_c(b+U_y+L_y))}
   = S(U_y-L_y)/2 .
$$
This proves (5) even with arbitrary fixed spectators on all other central-row sites. Functions of spins on other rows can be included termwise by expansion or conditioning.

Let $m_y=\tanh[\beta_c(b+U_y+L_y)]$. The conditional binary identity
$\mathbb E[(B_y-m_y)p/(1-m_y^2)\mid B_{\ne y},U,L]=\partial_y^b p$ identifies (5) with insertion of the *same* native score as the antisymmetric [one-site spin copy](sharp-region-translation.md):
$$
 L_{a,x}=\frac{\sigma_x-m_x}{1-m_x^2}
                \frac{\sigma_{x+e_0}-\sigma_{x-e_0}}{2a}.
 \tag{6}
$$
Thus the Euclidean equal-time commutator of $Q(k)$ with the row part of any path observable $F$ is exactly $\mathbb E[(\sum_y k(ay)L_{a,(0,y)}) F]$. Here “row part” means holding the other rows fixed in $F$ when inserting its diagonal matrix at time zero, as in (5). In particular a probe independent of the row has zero contact although the standalone face can have a nonzero separated response. A literal insertion of (3) coincident with another row observable requires the ordering (5) to describe this commutator.

For one marked row field $S_R(f)=(R/A_R)\sum_y f(ay)Z_y$, (5) is the exact centered normal spin difference with transverse weight $kf$. With the remaining smooth bulk magnetic preparations on the two sides the result on **each** original magnetic moment subsequence is
$$
 \lim_a\langle u,[Q(k),M_{S_R(f)}]v\rangle
 =\int k(w) f(w)\,\partial_t m_{F_+F_-}(0,w)\,d^2w ,
 \tag{7}
$$
by the smooth pinned-moment convergence in the [closed-region proof](sharp-region-translation.md). For the full product of ordinary smooth bulk sources $F=\prod_i X_a(f_i)$, take the commutator with its row part on each time slice, weight each site by $v(ax)$, and sum over the slices. By (5)–(6) this is exactly the singleton-score sum. Expanding the one-site binary derivative, all errors in replacing it by $A_R^{-1}\sum_i f_i(ax)\prod_{j\ne i}X_a(f_j)$ in the signed pairing are $O(A_R^{-2})$ per site before the factor $1/a$, by the uniform fixed-order moment bound. Hence the total error is $O(R/\chi_R)$. Centered differences of the smooth pinned correlations then give
$$
 \sum_i\int v(x) f_i(x)\,\partial_{x^0}m_i(x)\,d^3x .
$$
This allows crossing and overlapping bulk tests at any fixed order on the same subsequence. For a cubical mask the earlier uniform gluing estimate also identifies this sum of local commutators with the closed-boundary copy response up to a vanishing magnetic-test error. The sum here is of commutators. A divergence formula for the standalone local face requires the source-free motion estimate.

## An ultralocal double magnetic contact

A second commutator with a row field is supported on the same site at every mesh. In the original susceptibility convention $s_R=\chi_R/R^2$, one has
$$
 s_R [M_{S_R(g)},[Q(k),M_{S_R(f)}]]
 =\frac{2}{S R^2}\sum_y (kfg)(ay)\cosh(\beta_c b_y) X_y .
 \tag{8}
$$
No diagonal completion changes (8). In any magnetic matrix element with time buffers on both sides, it converges to the identity insertion multiplied by
$$
 2\big[\coth(2\beta_c)-G(e_0)\big]\int k f g\,d^2w .
 \tag{9}
$$
Indeed with one transfer step available on its right the spin representation of $\cosh(\beta_c b_y)X_y$ is the bounded local function
$d_y(B,L)=(1+e^{-2\beta_c B_y b_y})e^{-2\beta_c B_y L_y}/2$, by the same flip ratio. Its expectation is $C-SG(e_0)>0$ by (1)–(2) in the vacuum. A weighted plane average of $d_y-\mathbb E d_y$ with the $R^{-2}$ factor tends to zero in ordinary $L^2$. For detail, the critical plus and minus states coincide, so the influence of an arbitrary boundary condition at distance $r$ on a fixed finite set tends uniformly to zero: squeeze its single-site marginals by the two extremal finite-box boundary conditions and use monotone coupling and a finite union bound. This implies decay of the covariance of two translates of the bounded local function as their transverse separation tends to infinity. In the variance of the weighted average, pairs at fixed bounded separation cost $O(R^{-2})$ and the complementary pairs are bounded using this decay. Cauchy–Schwarz now tolerates arbitrary fixed products of buffered magnetic tests with their original bounded moments. This proves (9), including the factor given by the moment of the other insertions. The extra $s_R$ occurs only for this double sharp contact. The single Ward contact (7) has its original normalization.
