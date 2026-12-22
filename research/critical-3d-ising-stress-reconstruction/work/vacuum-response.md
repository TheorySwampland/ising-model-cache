# A folded two-source bound for the anisotropic bond on a face

Use coordinate unit vectors $e_0,e_1,e_2$ in the original zero-field nearest-neighbor critical free Ising state. A row multiplication correction to the normal vertical-bond insertion can subtract the horizontal bond. The centered, site-symmetrized difference is proportional to
$$
 D(z)=\sigma_z\big(\sigma_{z+e_0}+\sigma_{z-e_0}
                       -\sigma_{z+e_1}-\sigma_{z-e_1}\big).
$$
Its vacuum expectation vanishes by cubic symmetry. This note estimates its original vacuum-to-two-magnetic-source response, including both sources on the same macroscopic time side of the candidate face. One can average the corresponding calculation over the two transverse directions for the cubic traceless diagonal combination. On a plane normal to $(e_0-e_1)/\sqrt2$ the same bond difference has the cubic symmetries of normal-tangential shear with tangent $(e_0+e_1)/\sqrt2$. Identification with a normalized stress component remains open.

## A one-reflection inequality

Let $\Pi$ be the diagonal lattice plane through $z$ fixed by the reflection $\theta$ that exchanges relative coordinates $0,1$. Choose the plus side to contain $z+e_0$. For $u$ strictly on that side put $d_u=\sigma_u-\sigma_{\theta u}$ and $g_u(y)=G(u-y)-G(\theta u-y)$, where $G$ is the native spin covariance. For $x,y$ in the closed plus side,
$$
 0\le \langle\sigma_z d_u\sigma_x\sigma_y\rangle
 \le G(z-x)g_u(y)+G(z-y)g_u(x).
 \tag{1}
$$
For arbitrary sides one retains the absolute upper bound with $|g_u|$ in each term. These are finite-strength inequalities in the interacting law.

Prove the estimate first in a reflection-symmetric finite free box. Each mirror pair away from the fixed plane has an even and odd spin variable
$$
 s_v=(\sigma_v+\sigma_{\theta v})/2,\qquad
 t_v=(\sigma_v-\sigma_{\theta v})/2 .
$$
Exactly one of these is an Ising sign; the other is zero. On the fixed plane put $s_v=\sigma_v,t_v=0$. Given the subset $S$ of pairs occupied by $s$, the signs on $S$ plus the fixed plane, and those on the complementary $t$ sites, have independent zero-field ferromagnetic laws. Indeed no nearest-neighbor edge crosses this diagonal site plane; paired edge energies give $2\beta(s_vs_w+t_vt_w)$, an edge orbit meeting the fixed plane gives $2\beta s_vs_w$, and edges contained in the plane retain $\beta$.

The law of $S$ is positively associated. Its weight is proportional to $Z_s(S)Z_t(S^c)$. To prove log-supermodularity of each occupied-set partition function, keep idle signs as independent normalized single-site variables and turn on an edge exactly when its endpoints belong to the required set (with fixed-plane sites always present for $s$). In nonnegative edge couplings, the logarithm of the partition function is coordinatewise increasing by the first Griffiths inequality and has nonnegative mixed derivatives by the second. Each edge activation $1_{\{i,j\in S\}}$ is increasing and supermodular as a function of $S$. More explicitly, for $S\subset S'$ and $v\notin S'$, the coupling vector at $S'$ dominates that at $S$, and the vector of increments upon adding $v$ also dominates its counterpart. Integrating the nonnegative increasing first derivatives along these increments proves increasing differences for the composed set function. Restoring sign-count factors adds a modular term. Complementation preserves supermodularity. The FKG lattice condition for $S$ follows.

Define $p_v(S)=\mathbb E[s_z s_v\mid S]$ and $q_{u,v}(S)=\mathbb E[t_u t_v\mid S]$, with absent-color factors set to zero. They are nonnegative. The first is increasing in $S$ by Griffiths monotonicity, and the second decreasing. For $x,y$ on the plus side, expanding $\sigma_x=s_x+t_x,\ \sigma_y=s_y+t_y$ and using the two independent spin-flip symmetries gives precisely
$$
 \langle\sigma_z d_u\sigma_x\sigma_y\rangle
    =2\mathbb E[p_x q_{u,y}+p_y q_{u,x}].
$$
If a leg belongs to the fixed plane its $q$ vanishes. Also $\mathbb E p_x=\langle\sigma_z\sigma_x\rangle$ and $2\mathbb E q_{u,y}=\langle d_u\sigma_y\rangle$. Apply the color FKG inequality to $p_x$ and $-q_{u,y}$, and then to the swapped term. This proves (1). For a minus-side source, expand $\sigma_x=s_{\theta x}-t_{\theta x}$ instead. After each minus leg is folded back to plus, precisely the term in which that leg is odd acquires a minus sign, and (1) gives the claimed absolute bound. All spin expressions have their infinite free limits by box exhaustion. One may take a subsequential joint weak limit of spins and colors, or define the finite-volume color deficits below through the uncolored two- and four-spin expressions and then take their unique limits.

## The complete symmetric bond response

Both $u=z+e_0$ and $v=z-e_1$ are on the plus side of the **same** diagonal plane. Their mirrors are $z+e_1$ and $z-e_0$, respectively, so $D(z)=\sigma_z(d_u-d_v)$. With both source legs in the closed plus side define
$$
 L_u(x,y)=-2\operatorname{Cov}_{S}(p_x,q_{u,y})
           -2\operatorname{Cov}_{S}(p_y,q_{u,x})\ge0
$$
in the limiting sense just described, and define $L_v$ identically for $v$. Writing $\delta_i^2=\tau_{e_i}+\tau_{-e_i}-2$, one obtains
$$
 \langle D(z)\sigma_x\sigma_y\rangle
 =G(z-x)(\delta_0^2-\delta_1^2)G(z-y)
  +G(z-y)(\delta_0^2-\delta_1^2)G(z-x)
  -L_u(x,y)+L_v(x,y).
 \tag{2}
$$
Thus the two directional responses are positive in this geometry, but are subtracted, including their entire color-correlation deficits. For other source sides the expansion uses the sign of each odd leg separately; the second-difference Wick expression is still the same and the two color losses need those signs. There is no asserted sign for (2). In particular replacing the rear odd bond by a second positive contribution would give the wrong finite response.

## Size in the magnetic normalization

Write $a=R^{-1}$, $A_R^2=R^3\chi_R$. For point separations of order $R$, the original coordinate difference estimates give $|g_u(x)|+|g_v(x)|\le C q(cR)/R$ and $|(\delta_0^2-\delta_1^2)G(z-x)|\le C q(cR)/R^2$; here $q$ is the axial two-point function, $G\le C q(cR)$ on this annulus and $q(cR)\le C\chi_R/R^3$. These estimates and their fixed-width diagonal-sheet version are proved in the pinned [original magnetic difference calculation](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/critical-exterior-variance-power.md).

Test $a^{-1}\sum_{z\in P_R} k(az)D(z)$ with bounded $k$ and $O(R^2)$ face sites against two normalized bulk magnetic probes of bounded compact profiles, both at fixed positive distance from the tested sites. Multiplying the pointwise bounds by $O(R^6)$ source pairs and $a^{-1}O(R^2)/A_R^2$, the first two terms of (2) contribute at most $C\chi_R/R^2$; the full response is bounded in absolute value by $C\chi_R/R$. The latter costs one power fewer than the undifferenced Wick envelope, but can still diverge. The positive-loss description in (2) applies pointwise if both probes are on the plus side of the plane specific to that $z$; one can arrange this throughout a time face by choosing a small fixed footprint and both probes in a future cone. The absolute estimate does not require this arrangement.

For a second test take $P_R$ in a single diagonal plane $\Pi$ and put both source profiles in parallel lattice layers at bounded microscopic offsets, with fixed positive transverse distances from $P_R$. On such a layer take the sharp normalization $R/A_R$ for each probe. The two-derivative sheet estimate now gives $|g_u(x)|+|g_v(x)|\le C q(cR)/R^2$: the offsets at both endpoints are bounded. Equivalently, for any fixed nonzero offsets, apply the diagonal-sheet magnetic difference estimate to the reflected dipoles at the two endpoints; reflecting the far leg doubles the desired difference. This is an estimate with the far leg near the same diagonal plane, not one for a bulk source at a fixed positive normal distance from it. There are $O(R^4)$ source pairs, and the factor $R^2$ in the two sharp normalizations exactly restores the bulk counting. Consequently the complete response here, including the color deficits, has the bound $C\chi_R/R^2$. On a sequence with $\chi_R/R^2\to0$ this particular shear test vanishes. For both sources exactly on the plane it is identically zero by reflection at every lattice spacing. These slice tests do not require an unbuffered sharp-field scaling limit. They evaluate native finite-mesh mixed moments.

The same-side bulk vacuum correlation and its movement between nearby faces still require cancellation of the two color losses in (2) at the Ward scale. Equation (2) identifies the signed quantity in the original law and specifies the one-power gain still missing from bounding the losses separately.

## Two diagonal reflections and a sign for the entire symmetric insertion

Put $z$ at the origin. Let $\theta_+$ exchange $t=x_0$ and $x_1$, and $\theta_-$ send $(t,x_1)$ to $(-x_1,-t)$. They commute and act trivially on $x_2$. Their common fixed line is $\mathbb Z e_2$. Use the fundamental wedge $W=\{t\ge |x_1|\}$, including its two boundary faces, and $u=e_0$. For $x=\ell e_2$ and $y\in W$ the **full** response has the lower bound
$$
 \langle D(0)\sigma_x\sigma_y\rangle
 \ \ge\ (\tanh\beta)^{|\ell|}
       (\delta_0^2-\delta_1^2)G(-y) \ \ge\ 0.                 \tag{3}
$$
In a wedge reflected once its sign reverses, and on either mirror its value is zero. This axial-source condition matters. Generic configurations in the previous one-reflection geometry do not acquire the sign of either directed bond by (3).

To prove this in a finite group-invariant free box, write $\Gamma=\langle\theta_+,\theta_-\rangle$ and $\chi_{ij}$ for its four real characters, with $\chi_{11}$ odd under each reflection. At each orbit choose its unique representative $v\in W$ and set
$$
 S_\chi(v)=\tfrac14\sum_{g\in\Gamma}\chi(g)\sigma_{gv}.
$$
Components nontrivial on the stabilizer vanish. Fourier inversion gives $\sigma_{gv}=\sum_\chi\chi(g)S_\chi(v)$. There is no relative sign in gluing neighboring orbits: both linear functions $t-x_1,t+x_1$ change by at most one on a nearest-neighbor step, so a lattice edge cannot cross either mirror without an endpoint lying on it. The midpoint of an edge therefore lies in a closed chamber containing the whole edge. Apply one group element taking that chamber to $W$; its endpoints then are the chosen representatives of the two vertex orbits. Summing the orbit of that edge produces $(4/|\operatorname{Stab}(\text{edge})|)\beta\sum_\chi S_\chi(v)S_\chi(w)$ by orthogonality. This formula includes edges meeting a mirror or lying in one. A nearest-neighbor edge is never exchanged end-for-end by these site-diagonal reflections (a would-be exchanged pair has even lattice distance). Free exhaustion by invariant boxes preserves these facts.

On a four-site orbit the discrete Fourier transform has just two possibilities. When the four spins have even sign parity they are a character pattern up to an overall sign: a single $S_\chi$ has magnitude one. With odd parity all four $S_\chi$ have magnitude $1/2$ and their signs have product $-1$. This follows directly by taking the transform of one minus sign with three plus signs; moving the minus sign just multiplies channel signs by characters and a global flip changes four signs. There are exactly eight such output patterns, all equally weighted a priori. A two-site orbit has one active channel of magnitude one, and an axis orbit has only the trivial one. Reverse the sign of the $11$ channel throughout, writing $\widetilde S_{11}=-S_{11}$ and leaving the other channels unchanged. Every edge product retains its sign. At fixed channel magnitudes the remaining spin signs now form a ferromagnetic multispin model: each active two-site same-channel interaction has nonnegative coupling and at each four-active orbit the product of its four signs is fixed to $+1$. The latter is the limit of an interaction with positive coupling tending to infinity. The Griffiths inequalities for Ising spins with nonnegative spin-product couplings apply before the limit, hence also under this constraint. Conditioning on magnitudes preserves the global sign symmetries from the four group elements; a product with nontrivial total character has zero expectation. [Kelly–Sherman inequalities for spin-product couplings](https://doi.org/10.1063/1.1664600)

Since $D(0)=4S_{00}(0)S_{11}(u)$, the source on the fixed line is pure $00$, and only $S_{11}(y)$ in the second source survives. The two reversed $11$ signs cancel. The first Griffiths inequality gives positivity. The second, at each choice of magnitudes, bounds the conditional four-sign expectation below by the product of the $00$ pair expectation and the adjusted $11$ pair expectation. Whenever either $11$ leg is absent the entire contribution is zero. The two $00$ legs on the fixed line always have magnitude one. Their conditional pair correlation is at least that of the $|\ell|$-edge chain along that line with its original coupling $\beta$, by turning off other nonnegative spin-product couplings. This proves the factor in (3); the surviving averaged $11$ pair times four is exactly $(\delta_0^2-\delta_1^2)G(-y)$. Passing to the free-state limit proves (3). For fixed physical separation $\ell\asymp R$ the displayed chain factor is exponentially small. The sign is strict at a fixed lattice point in the open wedge. Join $u=e_0$ to $y$ by a finite nearest-neighbor path staying in $t>|x_1|$ (one may increase $t$ before changing the transverse coordinates). Force the magnitudes on each of its mirror orbits to be pure $11$ by prescribing one admissible pattern of the four spins. The probability of the resulting event is positive uniformly in any containing free box by successive one-site finite energy. On that magnitude event, switch off all but the positive $11$-channel couplings along the path; conditional Griffiths monotonicity bounds the pair correlation below by the corresponding positive spin-chain correlation. Off this event it is nonnegative. This proves strict positivity of the last factor in (3) and hence of the full response. The path bound can decay exponentially with the lattice separations, so it supplies no continuum amplitude.

The nonnegative sign still holds if the first source is replaced by its full orbit average $S_{00}(x)$ for arbitrary $x$: only the same $11$ component at the second leg survives, with two cancelling gauge signs. Thus nonnegative bulk profiles invariant under both mirrors about the chosen insertion, paired with nonnegative source profiles in $W$, give a nonnegative symmetric-bond response. Both magnetic preparations can lie strictly on the same side of an $e_2$-time plane through the insertion, since the mirrors fix $x_2$. The symmetry center refers to that tested site (or to sites on its common fixed line). It does not give an arbitrary two-dimensional patch a single shared transverse symmetry center.

There is also a two-derivative **upper** bound near either mirror for the axial-source geometry. For $|y|\asymp R$, let $d$ be the smaller lattice depth of $y$ from the two mirrors, measured by $\min(|t-x_1|,|t+x_1|)$. Applying the one-fold bound using the nearer mirror eliminates the odd $x$-leg. For either of the two near bond dipoles its two-point correlation with $y$ is bounded by
$$
 C q(cR)\min\{R^{-1},(1+d)R^{-2}\}.
$$
For $d\ll R$, choose the tangential component of $y$ (of length comparable to $R$) fixed, and telescope the bounded normal **second** differences from the symmetry midpoint of the normal line up to the depth $d$; the diagonal second-difference estimate and the integer/half-integer parity convention are those of the pinned sheet calculation. When the $e_2$ component dominates and $d$ is not bounded, one may instead use the integer translation identity $D_{e_0-e_1}=2D_{e_0}+2D_{e_1}+D_{e_0}D_{e_1}-D_{e_0+e_1}$: a bound on the last diagonal is needed. A direct bound valid also in this geometry follows from the transverse-gradient vector norm after half the $e_2$ transfer distance. Namely the matrix element of the centered second difference in any transverse lattice direction $w=e_0\pm e_1$ is the overlap of two first differences, one on each end of the $e_2$ transfer; the outside displacement is a commuting tangential shift. The resulting squared-norm majorants cost $Cq(cR)/R^2$ by splitting $w$ into its two coordinate steps, using evenness at the axis and the pinned coordinate second-difference bound. If the tangential component is instead dominated by the face diagonal orthogonal to the nearer mirror normal, that diagonal has large projection and the same translation identity controls the normal second difference by the pinned large-projection transfer bound and the coordinate bounds. These arguments remain uniform on the telescoping interval since the tangential projection is fixed. For $d$ comparable to $R$ use the first-derivative estimate directly. As a result the upper bound for the complete axial-source mixed response is
$$
 C G(-x) q(cR)\min\{R^{-1},(1+d)R^{-2}\}.
$$
Fixed microscopic depth reaches the two-derivative scale, and the sign theorem applies throughout the wedge. No uniform two-derivative bound throughout a wedge of macroscopic opening is established.
