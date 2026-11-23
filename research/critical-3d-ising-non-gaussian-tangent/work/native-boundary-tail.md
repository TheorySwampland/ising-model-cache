# A boundary tail for the actual native record

This advances the vacuum-compensator calculation on the bounded-height SQ subsequence. It controls a whole class of records with small edge boundary, including the compact-block example, under the original separated-source law. Combining that tail with the infinite-exterior calculation shows that this class obstructs a uniform recordwise bound but contributes \(o(1)\) to the positive effective-exponent mean on any actual small-mass event of fixed positive probability. It does not control the remaining records.

The inherited inputs are the endpoint-sensitive native two-visit upper used in [the separated-window calculation](ope-current.md#low-sq-height-transfer-of-the-gaussian-native-lower-tail-to-a-separated-window), and the bounded-height SQ past envelope. All source windows, the observation guard, and the fixed positive near/far ratio are selected before taking the scale limit. No independent augmentation is used for a lower native-mass bound.

## Setup

Fix separated source marks \(a,c\) with \(|a-c|_\infty\ge d_0R\) in the chosen SQ sector. Write \(S\) for the complete original native odd component, \(N=|S|\), and
\[
 b(S)=|\{\{x,y\}:x\in S,\ y\notin S,\ |x-y|_1=1\}|.
 \tag{BT1}
\]
This is the full lattice edge boundary of the complete component, including any finite holes. It is not the boundary of its intersection with a guard.

Let \(W_R\) be a deterministic box of diameter \(O(R)\), containing the source sector, with all displacements needed below inside the SQ margins. Put \(\mathcal L_R=\{S\subset W_R\}\). At bounded SQ height,
\[
 h_R\asymp R^{-3/2},\qquad
 \sum_{x\in W_R}G_c(z,x)\le CR^{3/2}\quad(z=a,c),\qquad
 \sum_{|w|_\infty\le\ell}G_c(w)\le C\ell^{3/2}
 \tag{BT2}
\]
for \(1\le\ell\le c_0R\), where \(c_0>0\) is small compared to the source separation and the margin. Constants may depend on these fixed choices, but not on \(R,\ell\), or the actual marks in the sector.

For this fixed \(R\), take the free infinite-volume limit first. All events concerning the complete record below use the inherited complete-record law. The finite-window two-visit upper is uniform through that exhaustion.

## A near-pair count

Define the ordered near-pair count, including its diagonal, by
\[
 T_\ell(S\cap W_R)=
 \sum_{x,y\in S\cap W_R}\mathbf1_{\{|x-y|_\infty\le\ell\}}.
 \tag{BT3}
\]
The endpoint-sensitive upper is
\[
 P^{ac}(x,y\in S)
 \le \frac{C G_c(x,y)}{G_c(a,c)}
 \bigl[G_c(a,x)G_c(c,y)+G_c(a,y)G_c(c,x)\bigr].
 \tag{BT4}
\]
For \(|x-y|_\infty\le\ell\le c_0R\), at least one factor in each displayed product has source distance at least a fixed multiple of \(R\). SQ bounds that factor by \(Ch_R\), while \(G_c(a,c)\ge ch_R\). Consequently
\[
 P^{ac}(x,y\in S)
 \le C G_c(x,y)
 \bigl[G_c(a,x)+G_c(c,x)+G_c(a,y)+G_c(c,y)\bigr].
 \tag{BT5}
\]
Summing first over the displacement and then over the remaining source leg gives
\[
 \boxed{\quad E^{ac}T_\ell(S\cap W_R)
                 \le C R^{3/2}\ell^{3/2}.\quad}
 \tag{BT6}
\]
No conditioning on \(\mathcal L_R\), on a mass band, or on a small-boundary event was made in this expectation. Uniformity in \(a,c\) also gives BT6 under any mixture supported in the fixed separated sector.

## Translation counts the full boundary

For a deterministic finite nonempty \(S\subset\mathbb Z^3\), let \(b_j(S)\) count crossing edges parallel to the \(j\)-th coordinate axis. Then
\[
 |S\mathbin\triangle(S+e_j)|=b_j(S),\qquad
 \sum_{j=1}^3b_j(S)=b(S).
 \tag{BT7}
\]
The first equality counts the two ends of every occupied interval on each coordinate line. The triangle inequality for symmetric difference, followed by translation invariance of its cardinality, gives for every lattice displacement \(z\)
\[
 |S\mathbin\triangle(S+z)|
       \le\sum_{j=1}^3|z_j|b_j(S).
 \tag{BT8}
\]
Both translates have cardinality \(N\), hence
\[
 |S\cap(S+z)|
     =N-\tfrac12|S\mathbin\triangle(S+z)|
     \ge N-\tfrac12\ell b(S)
       \quad (|z|_\infty\le\ell).
 \tag{BT9}
\]
In particular,
\[
 \ell b(S)\le N
 \quad\Longrightarrow\quad
 T_\ell(S)
    =\sum_{|z|_\infty\le\ell}|S\cap(S+z)|
    \ge\tfrac12(2\ell+1)^3N.
 \tag{BT10}
\]
This deterministic estimate does not require connectedness. Its use for the complete native record retains \(\mathcal L_R\), so that \(T_\ell(S)=T_\ell(S\cap W_R)\) on the event being bounded.

## Probability and moment

For every real \(n\ge1\) and integer \(1\le\ell\le c_0R\), BT6 and BT10 give
\[
 \boxed{\quad
 P^{ac}\bigl(\mathcal L_R,\ N\ge n,\ b(S)\le N/\ell\bigr)
     \le\min\left\{1,
           \frac{C R^{3/2}}{n\ell^{3/2}}\right\}.
 \quad}
 \tag{BT11}
\]
There is no union bound over shapes, locations, or possible components. All such records are charged to the same ordered-pair random variable.

For completeness, this gives inverse-boundary-density moments on an actually present positive-probability event. If \(E\subset\mathcal L_R\cap\{N\ge n\}\) and \(P^{ac}(E)\ge p>0\), then for \(0<\alpha<3/2\)
\[
 E^{ac}\left[\left.(N/b(S))^\alpha\right|E\right]
 \le C_\alpha\left(1+
              \frac{R^{3/2}}{np}\right)^{2\alpha/3}.
 \tag{BT12}
\]
To justify the upper end of the layer integral, \(\mathcal L_R\) gives \(N/b(S)\le C_WR\) deterministically: project onto one coordinate plane, use at most \(C_WR\) sites per occupied line, and at least two crossing edges on that line. BT11, with integer parts, bounds the conditional tail by
\(\min\{1,CR^{3/2}/(np\,t^{3/2})\}\) up to \(c_0R\). For \(c_0R\le t\le C_WR\), use the tail at \(c_0R\); since this interval has fixed endpoint ratio, the same bound holds after changing its fixed constant. Integrating \(\alpha t^{\alpha-1}\) times this tail proves BT12. The restriction \(\alpha<3/2\) is exactly the integrability range supplied by BT11.

In particular, on a positive-probability localized target-mass event \(N\ge b_0R^{3/2}\), the conditional moments in BT12 are uniformly bounded. This conclusion does not assert that such a target-mass event has been established.

## Consequence for compensation-poor geometry

First, fix \(b_0,K>0\). Taking
\(\ell=\lfloor b_0R^{1/2}/(K\log(2+R))\rfloor\) in BT11 gives, for all sufficiently large \(R\),
\[
 P^{ac}\bigl(\mathcal L_R,\ N\ge b_0R^{3/2},
                         \ b(S)\le KR\log(2+R)\bigr)
 \le C_{b_0,K}R^{-3/4}[\log(2+R)]^{3/2}.
 \tag{BT13}
\]
This covers every shape with that boundary budget. A block with stems is one example, but no block, diameter profile, or thickness assumption enters BT13.

Second, the already paid lower native mass is only of order \(R^{3/2}/\log R\). Even at that mass, a boundary fraction smaller than \(1/\log R\) is negligible:
\[
 P^{ac}\left(\mathcal L_R,
       N\ge\frac{a_0R^{3/2}}{\log(2+R)},\quad
       b(S)\le\frac{N}{\log(2+R)}\right)
       \le C_{a_0}[\log(2+R)]^{-1/2}.
 \tag{BT14}
\]
More generally, replacing the denominator in the boundary condition by \([\log(2+R)]^\gamma\) gives the upper \(C_{a_0}[\log(2+R)]^{1-3\gamma/2}\); it vanishes whenever \(\gamma>2/3\). Thus an event of localized original records with the paid mass and fixed positive probability has a fixed positive subevent where
\[
 b(S)\ge c\,N/[\log(2+R)]^{2/3}.
 \tag{BT15}
\]
One obtains BT15 by choosing the constant in \(\ell\asymp(\log R)^{2/3}\) in BT11 so that the discarded probability is less than half the actual event probability.

BT13–15 control one relevant failure mechanism of the vacuum argument: an exceptionally small full boundary. Boundary size alone gives no additive lower bound on the exterior response, since it can face finite cavities or have overlapping thermal influences. The next calculation instead uses the proved infinite-exterior upper bound and retains the actual probability of these records.

## An uncompensated class with negligible mean contribution

On the unbounded bounded-height SQ subsequence, the past envelope gives the global bound \(q(k)\le C(1+k)^{-3/2}\): fix \(k\) and then take a selected SQ scale beyond it. Consequently the uniform local thermal modulus in [the infinite-exterior note](native-vacuum-exterior.md), (IT21a)–(IT21b), gives for every finite set \(S\)
\[
 C_u^\infty(S)
 \le 3p_*uN+C b(S)u\log(2/u),\qquad
 p_*={t_c\over1+t_c},\qquad \kappa:=1-3p_*>0.
 \tag{BT16}
\]
The strict coefficient follows there from \(t_c\le\sqrt2-1\). The compensator in BT16 is the limit with the entire free exterior retained, not a finite-box substitute.

Fix \(L>0\) and put \(u_R=Lh_R\log R\). For all sufficiently large selected \(R\), \(\log(2/u_R)\le2\log R\). Choose a fixed \(\varepsilon>0\) so small that \(2C\varepsilon\le\kappa/2\). Since every nontrivial connected native record has \(M=|\xi|\ge N-1\), BT16 gives
\[
 b(S)\le {\varepsilon N\over\log R}
 \quad\Longrightarrow\quad
 X_R:=u_RM-C_{u_R}^\infty(S)
       \ge {\kappa\over2}u_RN-u_R.
 \tag{BT17}
\]
Thus for any fixed \(0<a_0<b_0\), every record in
\[
 F_R(a_0,b_0)=\left\{
 S\subset W_R,\quad a_0/h_R\le N\le b_0/h_R,\quad
 b(S)\le\varepsilon N/\log R\right\}
\]
has \(X_R\ge c_{a_0,L}\log R\) for large \(R\). Nevertheless, taking \(\ell=\lfloor\log R/\varepsilon\rfloor\) in BT11 yields
\[
 P^{ac}(F_R(a_0,b_0))
       \le C_{a_0}\varepsilon^{3/2}(\log R)^{-3/2}.
 \tag{BT18}
\]
This is a quantitative distinction between a failing uniform estimate and an annealed estimate on the same actual record law.

The class is not empty by a merely formal graph construction. A cube of even side \(\ell_0\asymp\alpha\sqrt R\), a Hamiltonian path through its vertices, and two disjoint stems of total length \(O(R)\) give a literal complete native record with \(N\asymp\alpha^3R^{3/2}\), \(M=N-1\), and \(b(S)=O_\alpha(R)\). Choose \(\alpha>0\) small enough for any prescribed fixed upper threshold \(b_0/h_R\), and then choose a fixed smaller \(a_0>0\). For large selected scales this record belongs to \(F_R(a_0,b_0)\). Its original finite-volume probability is
\[
 {t_c^M\over G_{H,c}(a,c)A_{H,S}(0)},\qquad
 A_{H,S}(0)={Z_H^{\rm ev}(0)\over Z_{H\setminus S}^{\rm ev}(0)}.
\]
The exact finite crossing-factor product in (IT9) of the cited note bounds \(A_{H,S}(0)\) uniformly in the exterior graph for this fixed \(S\); it also has a finite positive limit. Therefore the complete record has strictly positive probability in the actual infinite free law for each fixed \(R\). Neither this positivity nor BT17 claims probability bounded away from zero as \(R\) grows.

The whole small-boundary class can now be removed from the positive part of the conditional exponent mean, without imposing the target lower mass. Set
\[
 F_R^0=\left\{
 S\subset W_R,\quad N\le b_0/h_R,\quad
 b(S)\le\varepsilon N/\log R\right\},\qquad
 \ell_R=\lfloor\log R/\varepsilon\rfloor,\qquad
 D_R={C_0R^{3/2}\over\ell_R^{3/2}},
\]
with \(C_0\) large enough for BT11. That bound gives
\(P^{ac}(F_R^0,N\ge t)\le\min\{1,D_R/t\}\) for \(t\ge1\). Since \(D_R\to\infty\), layer integration up to \(n_{\max}=b_0/h_R\) gives for all large \(R\)
\[
 E^{ac}[N\mathbf1_{F_R^0}]
 \le D_R\left[1+\log_+\left({b_0\over h_RD_R}\right)\right].
 \tag{BT19}
\]
Here the same boundary condition is used at every mass level; it is not replaced by a condition on a mean mass. Positivity of the compensator and the lattice degree bound give \((X_R)_+\le u_RM\le3u_RN\). Since \(h_RR^{3/2}\asymp1\), \(u_RD_R=O((\log R)^{-1/2})\), and \(b_0/(h_RD_R)=O((\log R)^{3/2})\). Consequently
\[
 \boxed{\quad
 E^{ac}\bigl[\mathbf1_{F_R^0}(X_R)_+\bigr]
 \le C_{L,b_0,\varepsilon}
       {1+\log\log R\over\sqrt{\log R}}
       \longrightarrow0.
 \quad}
 \tag{BT20}
\]
For any actual event \(E_R\) with \(P^{ac}(E_R)\ge p>0\), its conditional contribution from \(F_R^0\) is at most the right side divided by \(p\), hence also tends to zero. This applies in particular if a proposed small-mass event has probability at least \(p\); it does not assume or prove that this probability condition holds. Uniformity in the separated marks allows all of BT16–20 to be used under the same fixed sector source mixture as well.

Thus the small-boundary obstruction is paid in the conditional-mean bookkeeping: it cannot alone create an order-one positive contribution when the conditioning event has fixed positive probability. The remaining localized small records have \(b(S)>\varepsilon N/\log R\). Their effective exponent, together with any unlocalized contribution, still requires control at exactly the same \(u_R\) as \(V_{\beta(u_R)}/V_c\). BT20 supplies no upper bound on those remaining terms and no lower thermal response merely from their larger boundary.

No constant collision probability or non-Gaussian subsequence follows from this note alone. The critical input used here is precisely the actual SQ sector and its past envelope. This is not a bound on fixed subcritical records at distances much greater than their correlation length.
