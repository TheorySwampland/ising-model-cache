# Exact exterior preparation at a fixed Ising mesh

At any fixed mesh of the original critical nearest-neighbor Ising measure, take two perpendicular coordinate directions called $x$ and $t$, with $y$ the remaining direction. The conditional predictions on the plane $x=0$ of finite spin polynomials supported in the quadrant $x\ge1,\ t\ge h$ span a dense subspace of the **whole native row** $L^2(\pi_x)$, for every fixed integer $h$. Arbitrarily wide finite measurement supports and arbitrarily large polynomial coefficients are allowed in this statement. A finite additional distance from $x=0$ is allowed as well. In fact the two adjacent time slices $t=h,h+1$ suffice, and one time slice does not.

As a consequence, no nonzero bounded operator on the stationary time row that annihilates the time vacuum on the tested side can have all its exact buffered magnetic matrix elements represented by a bounded-footprint ordinary spin insertion. This conclusion at a fixed lattice spacing needs no estimate on a possible two-insertion norm. The [continuum preparation-budget argument](preparation-budget.md) treats a different situation in which the same-side signal is only known to tend to zero.

## Transfer through the native infinite row

Take $x$ as transfer direction, and write $s$ for its central row, $b$ for the next row, $P f(s)=\mathbb E[f(b)\mid s]$, and $Z_j f(s)=s_j f(s)$ at a row site $j=(t,y)$. The stationary process is reversible and Markov in the row. For clarity, the conditional independence of the two **infinite** half-spaces given their common row follows here from ferromagnetic comparison and uniqueness of the full zero-field critical state. In a large symmetric box, fix the portion of the central row inside the box to $s$ and put plus or minus boundary on the remaining outer surface. The two conditional upper-half laws bound the expectation of any increasing local upper event conditional on that row and any exterior spins, by the finite-volume Gibbs property and monotonicity. Their upper bound increases in the row configuration, and so does their lower bound. The restriction of the original row law to the box is stochastically bounded by the row marginals of the plus and minus boxes. Integrating the two bounds, their expected difference is at most the difference of the *unconditioned* plus-box and minus-box probabilities of that upper event. This tends to zero by uniqueness. Thus conditional prediction given the central row and the entire lower half agrees with prediction given that row alone, first on increasing upper cylinders and then on every cylinder. Reflection gives the identical one-step conditional law for the previous and next row, independently given $s$. The same calculation works directly on a stationary cylinder of finite free transverse section.

Let $s^j$ flip the row spin at $j$, and $N_j(s)=\sum_{k\sim j\ {\rm in\ row}}s_k$. Define
$$
 r_j(s)=\mathbb E[e^{-2\beta s_j b_j}\mid s],\qquad
 R_j f(s)=r_j(s)f(s^j).
$$
All these weights are bounded above and below at fixed $\beta=\beta_c>0$. Flipping the central spin in the full Gibbs measure has density $e^{-2\beta s_j(N_j+b_j+b'_j)}$ where $b'$ is the previous row. Disintegrating this identity, using the just-proved conditional independence, gives
$$
 \frac{d(\pi\circ\mathrm{flip}_j^{-1})}{d\pi}(s)
 =e^{-2\beta s_jN_j(s)}r_j(s)^2,
 \qquad
 \pi_{s^j}(db)=\frac{e^{-2\beta s_jb_j}}{r_j(s)}\pi_s(db),                \tag{1}
$$
with $\pi_s$ the next-row conditional law. Thus $r_j(s^j)=1/r_j(s)$. Formula (1) ensures that the weighted flip is a bounded operator on the **original** $L^2(\pi)$.

The self-adjoint original transfer $P$ is injective. If $Pf=0$, quasi-invariance of the row law under every finite spin flip makes $Pf(s^F)=0$ for all finite $F$ and almost every $s$, simultaneously. Iterating (1), this gives
$$
 \int f(b)\prod_{j\in F}e^{-2\beta s_jb_j}\,\pi_s(db)=0
$$
for each such $F$. For fixed $s$, the products span the cylinder polynomials in $b$, since $e^{-2\beta s_j b_j}=\cosh(2\beta)-s_j b_j\sinh(2\beta)$. These polynomials are dense for the conditional probability measure and $f$ is conditionally square-integrable almost surely. Hence $f=0$ in $L^2(\pi)$. This proof does not invert an infinite-volume transfer matrix.

Two identities will propagate the measured spins into the unmeasured part of the row. With $c=\coth(2\beta)$ and $d=1/\sinh(2\beta)$, they are
$$
 P Z_j=Z_j(cI-dR_j)P,
 \qquad R_jR_j^*=M_{\exp(2\beta s_jN_j(s))}.                            \tag{2}
$$
The first follows by expanding the conditional tilt in (1). For the second, change variables $s\leftrightarrow s^j$ in the row inner product. This gives $R_j^*f(s)=e^{-2\beta s_jN_j(s)}r_j(s)f(s^j)$, whose product with $R_j$ gives (2).

## Propagation of the measured half-row

Initially allow observations at $x\ge0$ and all row sites $j=(t,y)$ with $t\ge h$. In $L^2(\pi)$ their closed prediction space $W$ is the closed linear span generated from the constant function by $P$ and these row multipliers $Z_j$. This is the Markov formula for polynomials at ordered layers: empty layers insert extra powers of $P$, and several observations on one layer multiply. Conversely those operator words are finite original spin observations. Thus $W$ reduces $P$ and every measured $Z_j$, since these operators are bounded self-adjoint.

Whenever $W$ reduces $Z_j$, the first identity in (2) gives $dR_jP=cP-Z_jPZ_j$. The right-hand side preserves $W$ and $W^\perp$. The restrictions of the self-adjoint injective $P$ to these two subspaces have dense range in their respective spaces. Boundedness of $R_j$ now implies that $W$ reduces $R_j$ and hence $R_jR_j^*$. Taking the continuous logarithm of the positive boundedly invertible operator in (2), then multiplying by the known $Z_j$, shows $W$ reduces the diagonal multiplier $M_{N_j}$.

For a site $(h,y)$ on the frontier of the measured half-row, three neighbors are already measured. Subtract their multipliers from $M_{N_j}$ to obtain the last multiplier $Z_{(h-1,y)}$. This works for every $y$. Repeating the argument reaches every row site in finitely many frontier steps for each fixed site. Consequently $W$ contains every cylinder polynomial applied to the constant and equals $L^2(\pi)$. Finally a requirement $x\ge k$ for a fixed $k\ge1$ replaces a dense set of preparations by its image under $P^k$, still dense by injectivity. Exchanging $x$ and $t$ gives the corresponding result for the time row.

The same proof gives a sharp two-slice version on the full lattice. Start with just the two time lines $t=h,h+1$ of the transverse row, allowing every $y$ and all observation layers $x\ge k$. Each frontier site has its two $y$ neighbors and one $t$ neighbor already measured. The previous subtraction reaches $h-1$ and $h+2$, and induction reaches the entire row. If only the single line $t=h$ is observed, reflection of the transverse row across $t=h$ fixes every control, commutes with $P$, and fixes the constant. The resulting prediction space consists of reflection-invariant vectors. The row observable $Z_{(h-1,y)}1-Z_{(h+1,y)}1$ is a nonzero antisymmetric vector by finite energy. Hence one line cannot suffice. More generally the same one-unknown-neighbor propagation applies to any measured set on a nearest-neighbor section.

## A single-insertion obstruction

Let $Q$ be any square-integrable ordinary spin insertion supported strictly to the left of $x=b$ in a bounded patch footprint. Its conditional expectation on that separating spatial row has finite norm, even if the norm depends strongly on the mesh. If $\mathbb E[QF]=0$ for every finite future magnetic word $F$ in $t\ge h$, it is enough to take the words in the two exterior sheets $x>b$, $t=h,h+1$. By spatial row conditional independence their pairings are those of the conditional prediction of $Q$ against a dense set, by the preceding theorem. Thus the conditional prediction of $Q$ is zero and
$$
 \mathbb E[QF]=0\quad\hbox{for every finite spin word supported in }x>b ,
$$
including words with factors on both time sides. Transverse reflection is needed for the row Hilbert interpretation, and its uniform norm as the mesh varies is irrelevant to this exact conclusion.

Now suppose the matrix elements of a bounded operator $J$ on the time row are reproduced by $Q$ on all pairs of time-buffered magnetic words, including a vacuum on one side, and $J^*1=0$ with the convention that this vacuum is on the left. Then all the same-side tests above vanish. With $x$ and $t$ interchanged, the predictions of the words confined to $x>b$ and buffered on the positive time side are dense in the time row. By time reflection the same holds on the negative side. Their paired products all have zero $Q$ response by the exterior conclusion, so boundedness forces $J=0$. Consequently every nonzero vacuum-annihilating additive positive piece, for example a nonzero bounded reveal piece at fixed mesh on the original row, fails this exact single-insertion representation. This geometric obstruction also allows score variables involving many time layers, arbitrary finite footprints and arbitrary finite variance at the given mesh. It uses exact tests of every finite degree at that mesh. Neither a fixed-degree comparison nor a quantitative rate in a continuum scaling limit follows from density.

## An exact finite test family for each footprint

Fix a finite set $P_0$ of allowed insertion sites strictly to the left of the separating $x$-plane. Let $B\subset P_0$ be its inner vertex boundary, consisting of sites with at least one neighbor outside $P_0$. For an exterior word $F$ in $x>b$, write $v_F=\mathbb E[F\mid\sigma(P_0)]$. Finite-set Gibbs screening gives $v_F=\mathbb E[F\mid\sigma(B)]$: given the boundary spins, the finite interior $P_0\setminus B$ is conditionally independent of the exterior. Thus $v_F$ is a vector in a native Hilbert space of dimension at most $2^{|B|}$.

There are finitely many fixed spin monomials $F_1,\ldots,F_r$, all in the two exterior sheets $x>b$, $t=h,h+1$, with $r\le2^{|B|}$, such that the $v_{F_j}$ form a basis of the span of $v_F$ over **all** exterior words. Indeed choose a basis among all same-sheet-word vectors, meaning words whose factors may use either of the two sheets. If a boundary function $Q$ is orthogonal to this span, all its pairings with the two-sheet words vanish. The spatial wedge argument forces all its pairings with arbitrary exterior words to vanish. Equality of orthogonal complements in the finite boundary space proves the claim. The basis depends only on the footprint, the separating plane, the two sheets and the native law.

Put $G_{ij}=\langle v_{F_i},v_{F_j}\rangle_{L^2(\pi_B)}$, where $\pi_B$ is the actual finite spin marginal of the inner rim; $G$ is positive definite by construction. Its entries can be obtained by summing over the finitely many boundary configurations using their probabilities and their joint moments with the sheet monomials. For every exterior $F$ there are coefficients with exact identity
$$
 \mathbb E[F\mid\sigma(P_0)]=\sum_{j=1}^r c_j v_{F_j},
 \qquad \|c\|_{\ell^2}\le\lambda_{\min}(G)^{-1/2}\|F\|_2 .
$$
The coefficients follow by inverting this finite Gram matrix on the pairings with $v_F$. Therefore every square-integrable $Q$ supported in $P_0$ satisfies
$$
 |\mathbb E[QF]|\le
 \lambda_{\min}(G)^{-1/2}\|F\|_2
 \left(\sum_{j=1}^r |\mathbb E[QF_j]|^2\right)^{1/2}.
$$
This is an exact finite-mesh comparison between a mixed exterior signal and a fixed finite family of same-side tests. The number of tests is bounded in terms of the inner rim. The argument supplies neither a uniform lower singular-value bound nor a uniform support bound for the basis words as the mesh shrinks.

In the infinite critical state the transfer and the two measured lines also generate an irreducible von Neumann algebra. The propagation proof applies to **any** common reducing subspace, so its projection commutes with every site multiplier $Z_j$ and every weighted flip $R_j$. The row spin multipliers generate the full multiplication algebra on $L^2(\pi)$, which is maximal abelian. Thus the projection is multiplication by an event indicator. Its commutation with all $R_j$, whose weights are bounded below, makes that event invariant almost surely under every finite row flip. It is therefore a row tail event up to null sets: conditional on the complement of any finite row set every filling has positive probability, and the indicator is the same on every such filling. As an event of the full spin configuration it is also in the completed bulk tail, since it can ignore each prescribed finite set of bulk spins. Uniqueness of the critical Gibbs state implies extremality and bulk tail triviality. Consequently the projection is zero or the identity. The commutant is scalar by its spectral projections, and the bicommutant is the full bounded-operator algebra on the row. This operator-algebra statement concerns the transfer and controls with unrestricted operation length.
