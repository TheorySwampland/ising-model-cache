# A local tangential contact across a microscopic time layer

Take one lattice axis as time and let $i$ be transverse. An original, bounded, even spin insertion, supported in a fixed space-time neighborhood, can realize the normal crossing contact of tangential translation at every site. Its complete transfer through its support is identically zero. This separates an exact localized **contact in a time-ordered product** from a nonzero local face operator. It also gives an explicit contact that may be added or removed when comparing proposed faces with different microscopic prescriptions for coincident insertions.

## A signed two-spin conditional table

Use two adjacent rows $A,B$ in the native critical free state and fix a transverse site $y$. Let $\mathcal E_y$ contain all spins except $A_y,B_y$. For signs $v,w$, denote their conditional probabilities by $p_y(v,w)$. These are genuine positive local functions: the two-spin conditional Boltzmann weight is proportional to $\exp[\beta_c v w+h_A v+h_B w]$ with $h_A,h_B$ determined by the remaining nearest neighbors of the two sites. All four probabilities are bounded below by a constant depending only on the coupling and coordination. This applies directly in the infinite-volume DLR state.

Write $d_i C_y=(C_{y+e_i}-C_{y-e_i})/2$ on either row $C$. Both $d_i A_y,d_i B_y$ are $\mathcal E_y$-measurable. Define the unscaled local insertion
$$
 h_{i,y}=
 \frac{(d_i B_y)B_y-(d_i A_y)A_y}{8\,p_y(A_y,B_y)} .
$$
It is uniformly bounded, even under spin flip, and odd under either the exchange of the two time halves or spatial reflection in direction $i$ about $y$. The conditioning includes the temporal neighbor on each outer side, so its support can occupy **four** consecutive rows. Direct summation over the four signs gives
$$
 \mathbb E[h_{i,y}\mid\mathcal E_y]=
 \mathbb E[h_{i,y}A_yB_y\mid\mathcal E_y]=0,\qquad
 \mathbb E[h_{i,y}B_y\mid\mathcal E_y]=\tfrac12 d_i B_y,\qquad
 \mathbb E[h_{i,y}A_y\mid\mathcal E_y]=-\tfrac12 d_i A_y .
$$
For a real smooth compact transverse profile $k$ set $L_{a,i}(k)=a^{-1}\sum_y k(ay)h_{i,y}$. Its ordinary support is a fixed microscopic enlargement of that profile on the indicated time layer. The formulas are uniform term by term and can first be used on any section covering these neighborhoods.

## Exact row-crossing formula

For any function $Q$ on a single row and a fixed configuration on that row, let $\partial_y Q$ be the spin difference $(Q(C^{y,+})-Q(C^{y,-}))/2$. Take $F$ supported outside all central pairs in the sum, in particular any finite product of original magnetic probes buffered in time. Expanding a function of one binary sign as an affine function gives
$$
 \mathbb E[L_{a,i}(k)(Q(B)-Q(A))F]
 =\frac{1}{2a}\sum_y k(ay)\,
    \mathbb E\big[F\{(d_i B_y)\partial_y Q(B)
                     +(d_i A_y)\partial_y Q(A)\}\big].
 \tag{1}
$$
This probes the two possible placements of the magnetic insertion **inside** the microscopic layer.

Use $S_C(f)=c_R\sum_y f(ay)C_y$, $c_R=R/A_R$, $a=1/R$. For $Q=S(f)$, discrete summation by parts gives exactly
$$
 \mathbb E[L_{a,i}(k)(S_B(f)-S_A(f))F]
 =-\tfrac12\mathbb E\big[(S_B(D_{i,a}(kf))+S_A(D_{i,a}(kf)))F\big],
$$
where $D_{i,a}g(u)=(g(u+ae_i)-g(u-ae_i))/(2a)$. The coefficient and the sign correspond to translating the spin readout in positive direction $i$. On the same magnetic moment subsequence, the smooth one-marked-coordinate extension from the [sharp-region construction](sharp-region-translation.md) passes the right side to the tangential derivative tested on this row. There is no transverse leakage estimate or extrapolation of a fitted coefficient in (1).

For a fixed product $Q(C)=\prod_{j=1}^n S_C(f_j)$ the full collision rule before any bound is
$$
 \partial_y Q(C)=
 \sum_{\varnothing\ne J\subseteq\{1,\dots,n\}}
 (-2C_y)^{|J|-1}\,c_R^{|J|}
 \prod_{j\in J} f_j(ay)\prod_{\ell\notin J} S_C(f_\ell).
 \tag{2}
$$
It follows by expanding the product about the actual sign $C_y$ and taking its two-value difference. In particular all higher terms vanish exactly when the marked profiles have pairwise disjoint supports; each singleton gives the tangential difference of its own magnetic test after summing over $y$. Equation (2) also allows overlapping and coincident profiles and keeps their lattice contact terms.

For two marked profiles the physical absolute size of the additional term is already small even with overlap. Setting $w_y=k(ay)f_1(ay)f_2(ay)$, the extra term on one row before the final average of the two rows is $-2c_R^2 a^{-1}\sum_y w_y C_y d_i C_y$. Use
$$
 \sum_y w_y C_y d_i C_y
   =\tfrac12\sum_y(w_y-w_{y+e_i})C_y C_{y+e_i}.
$$
The $O(R^2)$-site sum then costs at most $C c_R^2R^2=C R/\chi_R$ after its normalization. Multiplying by $F$ costs only $\mathbb E|F|$, bounded for a fixed smooth buffered magnetic product. This remainder vanishes on the supplied critical susceptibility floor. The estimate compares two measured lattice contacts, and does not assume that every same-time product has an unrenormalized trace limit.

## Why this insertion leaves the open face undetermined

For any observable $Y$ buffered off the two affected spins one has $\mathbb E[h_{i,y}Y]=0$ exactly. In particular between arbitrary functions of the two **outer** endpoint rows the transfer matrix element of the complete four-row insertion is zero. On a finite stationary section the positive Perron vector has strictly positive entries, so these arbitrary endpoint tests imply that the entire decorated transfer matrix is zero. Thus (1) is an internal-layer contact and cannot be interpreted as an ordinary commutator of that complete transfer. This distinction persists for the summed patch. Its nonzero single-marked contact and its correct two-marked transport up to $O(R/\chi_R)$ coexist with a zero mixed response to every buffered magnetic source on either side.

A time-oriented lattice prescription for a shear face can therefore be altered by this strictly local null insertion, changing its internal crossing test without changing any separated magnetic matrix element. A nonzero localized shear flux still has to be detected on **separated** sources and glued to the other faces of a closed region. Conversely, a result for the commutator of a specified one-row OS operator, with probes at the endpoints of its support, has fixed that prescription and is stronger than (1). The native two-spin formulas identify which additional contact must be retained when a measured field crosses the short microscopic support. No critical dynamics assumptions enter the finite-mesh distinction.

## A genuine row generator from the oriented two-wall edge

There is a separate finite-mesh construction acting at the boundary of a row operator, where the previous null example has no bearing on separated tests. Use the symmetric finite-section transfer $T$, positive Perron vector $\Omega$ of norm one, spin multiplication $Z_y$ and single-spin flip matrix $X_y$. Take periodic transverse directions for the wall-wide algebra, or supported masks in the interior of a free section. Write $b_y=\sum_{z\sim_\perp y}Z_z$, $u=\coth(2\beta)$, $v=1/\sinh(2\beta)$. With $Q_y$ denoting the uncentered normal site operator from [the normal face](local-normal-face.md), set
$$
 V_y=\tfrac12(T Z_yT^{-1}-T^{-1}Z_yT),\qquad
 d_i Z_y=\tfrac12(Z_{y+e_i}-Z_{y-e_i}).
$$
Conjugation by the single-site vertical kernel and the diagonal transverse factors yields
$$
 V_y=-v Z_y X_y\cosh(\beta b_y),\qquad
 2aQ_y=uI-v X_y\cosh(\beta b_y),\qquad
 [V_y,Z_y]=2(uI-2aQ_y).
$$
In particular $V_y$ is real antisymmetric, commutes with the spins away from $y$, and commutes with $d_i Z_y$. The vacuum expectation of $2a Q_y$ is the native vertical bond mean $g_y=\langle\sigma_{y,0}\sigma_{y,1}\rangle$: use $W_y=Z_y T Z_y$, the formula $4aQ_y=W_y T^{-1}+T^{-1}W_y$, and $T\Omega=\lambda\Omega$. On a periodic transverse section use its common $g$; equivalently in the infinite free state use its vertical bond mean. Define $\gamma=2(u-g)>0$.

The supported real antisymmetric generator
$$
 J_i(k)=\frac{1}{\gamma a}\sum_y k(ay)(d_i Z_y)V_y
$$
has a true row commutator with a sharp magnetic insertion:
$$
 [J_i(k),S(f)]=-S(D_{i,a}(kf))
   -\frac{4c_R}{\gamma}\sum_y k(ay) f(ay)(d_i Z_y)
                       (Q_y-gI/(2a)).
 \tag{3}
$$
Only a marked $Z_y$ can fail to commute with $V_y$. In its coefficient use the displayed single-site commutator and center $Q_y$ at the native expectation. The constant part then gives exactly $c_R\sum_y k(ay)f(ay)d_i Z_y/a$, the first term by summation by parts. The two factors of the remaining operator commute. Equation (3) is a local matrix identity, so it applies between arbitrary row states, with no shuffle of buffered states through row multipliers. It displays one specific signed kinetic term still to be estimated on the original magnetic states. It makes no assertion that the expectation of this term is small just because its second factor is centered. For finite free sections one can use the fixed infinite-volume value of $g$ in the algebraic identity; exact site centering there would use $g_y$ instead.

For the comparison with the oriented lateral current of [the normal-face motion](local-face-motion.md), let $z=y+e_i$ and set
$$
 W_{yz}=Z_z T Z_y-Z_y T Z_z .
$$
Its entrywise ratio to $T(s,t)$ is exactly $s_z t_y-s_y t_z$. The associated real antisymmetric planar matrix satisfies
$$
 \tfrac12(W_{yz}T^{-1}+T^{-1}W_{yz})=Z_z V_y-Z_y V_z.
$$
Here $T^{\pm1}Z_yT^{\mp1}$ commutes with $Z_z$ at $z\ne y$: its only nondiagonal site is $y$. For constant weight the sum of $(d_i Z_y)V_y$ is one half the sum of these oriented edge matrices. For a varying site mask it is one half the edge sum of $k_y Z_zV_y-k_z Z_y V_z$. This specifies the placement of the weight on both endpoints that gives $D_{i,a}(kf)$ in (3). The same native kinetic coefficient thus enters both the motion of the normal face and a tangential row commutator. Its additional signed response is an original-model mixed correlation with the explicit operator in (3).
