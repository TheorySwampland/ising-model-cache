# Source-free elimination of the mixed row polynomials

Keep the notation of [the local face motion identity](local-face-motion.md), in particular $C=\cosh(2\beta_c)$, $S=\sinh(2\beta_c)$. For a fixed column write $l,s,t,u$ for its four consecutive signs at temporal offsets $-3/2,-1/2,1/2,3/2$ from the midpoint of the move. Only the two central sites need be avoided by the observable tested below. All identities are in the unchanged nearest-neighbor critical law.

## Flip identity

Write $b_s$ for the four transverse neighbors' spin sum on the $s$ row, and $g_s=e^{-2\beta_c s b_s}$, $p_s=s g_s$; use the same notation on the $t$ row. The density for flipping the single $s$ spin is $g_s e^{-2\beta_c s(l+t)}$. Thus for every $F$ independent of that spin,
$$
 \langle g_s F\rangle=\langle e^{-2\beta_c s(l+t)}F\rangle,\qquad
 \langle s g_s F\rangle=-\langle s e^{-2\beta_c s(l+t)} F\rangle .
$$
These follow either by changing the spin or from its two conditional Boltzmann weights. Use the second equality with the spectator $t F$ at the $s$ site and with $s F$ at the $t$ site, where $F$ avoids both spins. Since $e^{-2\beta_c s t}=C-Sst$, expansion gives exactly
$$
 \langle(p_s t-s p_t)F\rangle
  =\langle\{CS(lt-su)-S^2(ls-tu)\}F\rangle .                 \tag{1}
$$
Similarly the measured difference of the diagonal row multipliers is
$$
 \langle(g_s-g_t)F\rangle
   =\langle\{S^2(lt-su)-CS(ls-tu)\}F\rangle.                 \tag{2}
$$
The two right-hand sides involve only ordinary vertical bonds at separations one and two. In particular, with the mask $k_y$, the entire response of the mixed $3{:}1$ and $5{:}1$ remainder in the local motion note is the sum of the right side of (1) over the masked columns **plus**
$$
 C^3S\sum_{\{y,z\}} (k_y-k_z)
                \langle(s_z t_y-s_y t_z)F\rangle .
$$
This sign compensates the side current already extracted in that note. Multiply by $1/(4a^2)$ for the time derivative. This reduction is valid term by term for arbitrary remote tests, preserving all connected contributions. It is an equality of responses, not an identity of two-row monomials. For instance $F$ may be a bulk magnetic product on either side of the move, at fixed positive distance from its footprint. If a marked magnetic site coincides with a flipped spin the separate contact formula is needed.

## Choosing a diagonal completion and evaluating its quadratic response

Add $\alpha g_y/(4a)$ to the Hermitian face $\widehat Q_y$ of the local motion note. This preserves its calibrated equal-time commutators. Equations (1)–(2) give its complete source-free derivative as
$$
 \frac1{4a^2}\sum_y k_y
 \big\langle[ A(lt-su)+B(ls-tu)]F\big\rangle,\qquad
 A=CS+\alpha S^2,\quad B=-S^2-\alpha CS .
$$
The particular scalar
$$
 \alpha=\frac{C-2S}{2C-S}
$$
sets $B=-A/2$. The stencil $V=lt-su-(ls-tu)/2$ cancels the leading two-point contractions before any continuum limit. Each unconnected internal contraction times $\langle F\rangle$ cancels already by time stationarity, including without this choice. For an alternative exact test choose $\alpha=1$, giving $B=-A$ and $A=S(C+S)$. Then the stencil before the factor $A$ is $(st-1)(ls-tu)=4n_{st}(n_{ls}-n_{tu})$, where $n_{ij}=(1-ij)/2$. Thus only a central disagreement accompanied by a neighboring disagreement contributes in that completion. These actual events still have microscopic weight; no rarity at the required scale follows.

Take $F=X_a(f)X_a(h)$ with fixed smooth compact tests outside the moving patch. At the mesh, let $A_R^2=R^3\chi_R$, $s_R=\chi_R/R^2$ and $a=1/R$. Introduce the smooth convolution
$$
 b_{f,a}(\xi)=\chi_R^{-1}\sum_{v}G(v) f(\xi+av).
$$
On a compact set of $\xi$, every fixed derivative has a uniform bound by positivity and $\chi_{MR}\le C_M\chi_R$. At an actual spin position $x$, the contracted magnetic leg equals $(\chi_R/A_R)b_{f,a}(ax)$. Use the midpoint $\xi_y$ of each measured temporal step; the four physical locations have the offsets specified above times $a$. In the two cross pairings of an $i,j$ bond one obtains the symmetric product $b_f(\xi_y+ia e_0)b_h(\xi_y+ja e_0)+(f\leftrightarrow h)$, times $\chi_R^2/A_R^2$. The stencil is odd under simultaneous time reflection of the two offsets, so every even Taylor order vanishes. Its first-order coefficient is zero: the four offset sums of $lt,su,ls,tu$ are $-1,1,-2,2$. Its cubic term is $a^3\,\mathcal B(b_f,b_h)$, where primes are temporal derivatives and
$$
 \mathcal B(b,c)=\frac12[-b c'''-b'''c+3b'c''+3b''c'] .
$$
The remainder is $O_{f,h}(a^5)$, uniformly over the compact footprint. Thus the complete cross-pairing part of this time derivative, including the physical normalization, is
$$
 \frac{A s_R}{4R^2}
      \sum_y k_y\,\mathcal B(b_{f,a},b_{h,a})(\xi_y)
       +O_{f,h,k}(s_R R^{-2}) .                               \tag{3}
$$
Here $k$ is bounded and the number of footprint sites is $O(R^2)$. The expression is $O(s_R)$ at all scales, and $o(1)$ if $s_R\to0$. More generally, on a two-point moment subsequence the convolved fields and their derivatives converge locally to the convolution with its normalized covariance tangent, by smooth test convergence and uniform derivative bounds. For a fixed smooth face and $s_R\to s$, (3) tends to $As/4$ times the planar integral of the displayed cubic expression. This explicit contribution, potentially nonzero for distinct two-source time profiles, belongs in the side-current comparison. At constant mask and bounded finite section the exact algebra (1) still holds; the continuum summation estimate (3) uses a bounded physical footprint.

## Remaining native quantity

For $i,j$ on the indicated column let $U(i,j;f,h)$ be the connected four-point cumulant of those two lattice spins and the two original smeared magnetic fields. After (3), the remainder for the tuned face is exactly
$$
 \frac{A}{4a^2}\sum_y k_y
 \left[
 U(l,t;f,h)-U(s,u;f,h)
 -\frac12\{U(l,s;f,h)-U(t,u;f,h)\}
 \right].
$$
The first difference translates a length-two bond by one step; the second translates a length-one bond by two. Translating both far smearings gives another exact expression for each difference but does not compare the two different microscopic bond lengths. In particular the cancellation in the cubic Taylor calculation for products of single magnetic legs does not establish an analogous cancellation for this cumulant. Single-site DLR has removed the whole mixed-row six-spin sector from the source-free measurements. The needed estimate now concerns this signed, native, length-one/length-two four-point combination and its comparison to the local lateral shear.

### Folded interpretation of the remaining cumulant

For the tuned choice it is possible to keep a sign in the connected quantity. Reflect in the bond midplane interchanging $s\leftrightarrow t$ and $l\leftrightarrow u$, taking $t,u$ on the plus side. Write $e_1=(t+s)/2,\ o_1=(t-s)/2,\ e_2=(u+l)/2,\ o_2=(u-l)/2$ at the measured column. Now the complete local stencil is the sparse combination
$$
 V=3 e_2 o_1-e_1 o_2 .
$$
For a far plus-side point $x$, denote its mirror-even and odd variables by $e_x,o_x$. Given the set $\mathcal S$ of mirror pairs occupied by the even channel, set
$$
 P_i(x)=\mathbb E[e_i e_x\mid\mathcal S],\qquad
 J_i(x)=\mathbb E[o_i o_x\mid\mathcal S].
$$
As in the [folded-bond argument](vacuum-response.md), the two sign systems conditional on the colors are independent ferromagnets. Here the mirror cuts vertical bonds. Each such fixed bond between paired endpoints contributes $\beta_c(e_v^2-o_v^2)$, a one-site potential of the color; it leaves the color FKG lattice condition unchanged. Thus $P_i(x)$ is increasing and $J_i(x)$ decreasing. For $x,w$ both on the plus side define the nonnegative loss
$$
 L_{ij}(x,w)=-\operatorname{Cov}_{\mathcal S}(P_i(x),J_j(w))
              -\operatorname{Cov}_{\mathcal S}(P_i(w),J_j(x)).
$$
Then the fully connected part of $\langle V\sigma_x\sigma_w\rangle$ equals $L_{12}(x,w)-3L_{21}(x,w)$. Indeed $\langle e_i o_j\sigma_x\sigma_w\rangle=\mathbb E[P_i(x)J_j(w)+P_i(w)J_j(x)]$; replacing each color product by the product of its means gives exactly the cross contractions. This extends by positive smearing. For opposite-side tests the extracted sign is that of the leg placed in the odd channel, and the two summands in a single loss need not have the same sign after unfolding.

For thick positive plus-side sources a fixed macroscopic distance from the patch, each loss separately is bounded above by its two products of means. The odd two-point leg then gains one normal difference, by the original coordinate difference bound in the folded-bond note; the even leg is bounded by the undifferenced two-point estimate. With the full mask and time-derivative normalization this costs $O(\chi_R)$ per loss, compared with the $O(s_R)$ contraction calculation (3). An additional comparison of these two color losses is necessary; the ratio of their unconditioned odd two-point legs cannot be inserted inside their covariances. In particular a color pattern can occupy just one of $o_1,o_2$, making the other conditional odd correlation exactly zero.

## Removing the cubic scalar buys a power for the complete original response

For $j=0,1,2$ write
$$
 B_{2,j}(z)=\sigma_{z-e_j}\sigma_{z+e_j},\qquad
 B_{1,j}(z)=\sigma_z(\sigma_{z-e_j}+\sigma_{z+e_j}),\qquad
 V_j=A B_{2,j}+ B B_{1,j}.
$$
For the cubic-stencil choice above $V_j=A[B_{2,j}-B_{1,j}/2]$. In fact for every constant $\alpha$, $4a$ times the source-free face itself acts as $V_0$ plus a deterministic scalar. To check this directly, $4a Q_y$ acts as $B_{1,0}$ in two one-step buffers, while $g_s$ acts as $C^2-CS B_{1,0}+S^2 B_{2,0}$ by the flip. The multiplier coefficient added to $4a Q_y$ is $C/S+\alpha$. The stated $A,B$ follow.

Subtract $V_i/(4a)$ as a row multiplication for a transverse $i$, or average both transverse choices; all calibrated row commutators are identical at finite mesh. The remaining centered face has source-free physical representative $(V_0-V_i)/(4a)$. This is a cubic scalar subtraction for both microscopic bond lengths. In particular it has zero vacuum one-point function by axis symmetry. Its time derivative tested on distant smooth thick magnetic sources $F=X_a(f)X_a(h)$ is bounded in the full interacting state by
$$
 \left|\frac{1}{4a^2}\sum_{y}k_y
    \left\langle[(V_0-V_i)(m,y)-(V_0-V_i)(m+1,y)]F\right\rangle
 \right|\le C_{\alpha,f,h,k}\frac{\chi_R}{R}.                 \tag{4}
$$
This improves the $O(\chi_R)$ separate-loss estimate by a power of $R$, including its connected part. It does not yet give vanishing at fixed physical normalization.

First translate the later insertion back by one time step, shifting both magnetic smearings by one step in the opposite direction. Telescope the product difference; its two terms have one smooth source replaced by a shifted derivative test times $a$, with uniformly bounded compact profiles and fixed separation. At each center $z=(m,y)$ reflect through the diagonal plane interchanging $e_0,e_i$. Each difference $B_{d,0}-B_{d,i}$ is a sum of a bounded number of near even-odd products relative to this same plane. For example, with $u=z+e_0,v=z-e_i$ both on the plus side, $B_{2,0}-B_{2,i}=2(e_v o_u-e_u o_v)$, while $B_{1,0}-B_{1,i}=2\sigma_z(o_u-o_v)$. One can apply the color-product argument with any even leg $e_b$, including away from the plane: its conditional pair estimate with the even part of a source at $x$ is increasing in the occupied even sites, and has mean $[G(b-x)+G(\theta b-x)]/2$. The odd leg paired with a distant source costs a native difference divided by two, bounded by $Cq(cR)/R$. Taking absolute values for mixed-side sources as in the folded-bond note, each point response is bounded by $Cq(cR)^2/R$, uniformly in the position of the local diagonal plane and with no positivity of $f,h$ required. The transverse footprint has $O(R^2)$ sites and the thick probes $O(R^6)$ pairs. Multiplication by $a/(a^2 A_R^2)$ and $q(cR)\le C\chi_R/R^3$ proves (4).

For the tuned $B=-A/2$, the cross-pairing calculation is still explicit and $O(s_R)$. In (3) replace $\mathcal B(b,c)$ by
$$
 \mathcal B(b,c)+\partial_0\!\left[
       (\partial_i^2 b\,c+b\,\partial_i^2c)/2
                        -2\,\partial_i b\,\partial_i c\right].
$$
Indeed the quadratic expansion of the symmetric products for $B_{2,i}-B_{1,i}/2$ starts with $a^2[(\partial_i^2 b\,c+b\,\partial_i^2c)/2-2\,\partial_i b\,\partial_i c]$. Taking the centered time difference of the transverse row subtraction gives the displayed sign and an $O(a^5)$ pre-normalization remainder. Thus the remaining four-point part of (4) also costs at most $C\chi_R/R$. A sharp layer-confined test generally has no smooth time difference of size $a$; (4) does not multiply a sharp-layer bound by that extra factor.

Another admissible choice is $\alpha=-S/C$. It gives $B=0,\ A=S/C>0$, so the cubic-completed source-free insertion is just the anisotropy of the length-two bond. In the notation of the two diagonal reflections in the folded-bond note, let $a,b,c,d$ denote the four spins at $+e_0,+e_i,-e_i,-e_0$ respectively relative to the tested center. Then $B_{2,0}-B_{2,i}=ad-bc=8 S_{00}S_{11}$: Fourier inversion gives $4(S_{00}S_{11}-S_{10}S_{01})$, and $S_{10}S_{01}=-S_{00}S_{11}$ both in pure-channel states and in the four-active case. For an orbit-even magnetic source and another magnetic source in the fundamental wedge the full finite-strength response of this anisotropy is nonnegative by the adjusted-sign Griffiths proof there. For a first source on the common fixed line and a second in the open wedge the sign is strict at fixed lattice separations: prescribe a four-active orbit at the starting site, transmit its $00$ sign to the fixed line via the positive neighboring edge and along the line to the first source, and transmit its $11$ sign via a path in the open wedge to the other source with pure $11$ signs on later orbits. Prescribing these finitely many magnitudes has positive probability by one-site finite energy; conditional Griffiths monotonicity supplies positive chain lower bounds. These signs concern the face itself; the difference of two translated faces in (4) has no fixed sign.
