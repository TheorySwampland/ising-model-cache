# A tangential translation contact on a finite face

Take time normal to the face and let e be either of its two transverse coordinate vectors. Work in the symmetric spin-configuration row Hilbert space, with positive Perron vector Ω, symmetric nearest-neighbor row transfer T, and a=1/R. Multiplication by the sharp-time magnetic trace is
$$
 M_f=\frac R{A_R}\sum_x f(ax)Z_x,\qquad A_R^2=R^3\chi_R.
$$
The trace label x is a transverse lattice site. Future and past endpoints are original magnetic preparations on the two sides, separated from the marked row by fixed positive physical time. Each preparation is any fixed finite product of smooth bulk magnetic smearings, with no disjointness requirement within a preparation. It can also be empty. In symmetric-transfer matrix elements their row predictions are multiplied by Ω. Take the infinite free section by exhaustion at each mesh. All formulas below for finite sections with fixed supports stabilize in original cylinder expectation before scaling.

## Point splitting the normal velocity and the transverse magnetic difference

Use the real skew row operator from [the oriented row calculation](local-response.md),
$$
 V_y=(TZ_yT^{-1}-T^{-1}Z_yT)/2
     =- Z_y X_y\cosh(\beta_c b_y)/\sinh(2\beta_c),
 \qquad b_y=\sum_{z\sim_\perp y}Z_z .
$$
Here X_y flips the spin. Inverses are a finite-section derivation of the displayed local matrix; the local formula requires no infinite-volume inverse. If z≠y then [V_y,Z_z]=0. Its single equal-site commutator is the even matrix
$$
 H_y=[V_y,Z_y]=2X_y\cosh(\beta_c b_y)/\sinh(2\beta_c).
$$
With one outgoing transfer step available in any buffered magnetic matrix element, H_y has an exact representation as a bounded even two-row spin function on a fixed footprint. Indeed, for rows s,t, replace X_y by the ratio T(s^y,t)/T(s,t), where s^y is s with spin y flipped, retaining the commuting diagonal factor. Only the finitely many factors touching y change. Its original vacuum expectation is
$$
 \gamma=2[\coth(2\beta_c)-G(e_0)]>0.
$$
This follows either from the [normal-site transfer identity](local-normal-face.md) or from the explicit finite spin weight there. The fixed free-state constant is independent of all magnetic probes.

Let L=⌊R^{3/4}⌋, and define the compactly supported real skew face generator
$$
 J_{a,e}(k)=\frac{1}{2\gamma a L}\sum_y k(ay)
      V_y (Z_{y+Le}-Z_{y-Le}).
$$
The spectator spins commute with V_y. Thus J is real skew-adjoint and even under global spin reversal; −iJ gives a self-adjoint momentum convention. Its transverse spin-matrix support lies within (L+1)a of supp k, which tends to zero. The equal-time commutator at finite mesh is
$$
 [J_{a,e}(k),M_f]=\frac{R/A_R}{2\gamma aL}
     \sum_y k(ay) f(ay)(Z_{y+Le}-Z_{y-Le})H_y .
$$
The magnetic readout displaced along the transverse face now lies L lattice spacings away from the kinetic factor H_y. This is what allows its vacuum normalization to be used between *both* original magnetic preparations.

There is also an exact formula away from the marked insertion. For z≠y, [Z_y,T^{-1}Z_zT]=0 by the same local transfer identity. Hence
$$
 T V_y Z_z T=\tfrac12(TZ_zT Z_y-Z_yTZ_zT).
$$
If U denotes the left outer row, B the central one and D the right outer row, inserting V_y Z_z in the free two-step gap is therefore exactly multiplication by (D_y−U_y)B_z/2 on the ordinary spin path. In particular J itself has a three-row realization using the two centered magnetic differences. This identifies the source-free observable. The separated two-source estimate below uses its original three-row weight.

## Removing the local even factor in the original state

Let H_x be a bounded even spin function on a fixed two-row footprint, with its original mean c. Denote the product of the unmarked bulk preparations by F, and set d_R=χ_R/A_R. Uniformly for x in a compact physical set,
$$
 \big|\langle(H_x-c)\sigma_{w_x}F\rangle\big|
 \le C_F\big[(1+L)^{-1}d_R+d_R^2\big].
$$
Here is a proof for arbitrary finite source order. Expand H_x in the finite spin-monomial basis on its footprint. Spin reversal leaves only even monomials. It suffices to estimate the covariance of one such even monomial σ_U with the spectator times the probes. Expand the normalized probe sums and take absolute values of the coefficients. The exterior spin list W contains the single spectator and one spin from each magnetic leg. For large R its sites are outside the footprint of U: the spectator is L steps away and the unmarked bulk supports have a positive normal buffer. If W has odd cardinality the covariance is zero by symmetry. Repeated labels within W can be reduced modulo two in current source sets.

For an even exterior list the random-current switching lemma gives
$$
 0\le \operatorname{Cov}(\sigma_U,\sigma_W)
 \le \sum_{i\in U,\,j\in W} G(i-j)
       \langle\sigma_{U\setminus i}\,\sigma_{W\setminus j}\rangle .
$$
Indeed express the covariance by the current pair with sources U△W and ∅ in which some union component contains an odd number of W sources. That component contains an odd number of U sources as well. Sum over an i,j it connects and switch those two sources to the second current. The equality for that connection event is the product displayed on the right; a current carrying just i and j already joins them. This derivation uses the original zero-field ferromagnetic currents in finite boxes and then the free limit. For repeated exterior labels choose a surviving representative of the odd multiplicity at j and keep the remaining original labels in the spin product. The upper bound may sum over all labelled choices. [Current switching, Duminil-Copin, Lemma 3.1](https://www.unige.ch/~duminil/publi/2016EMS_proceedings.pdf#page=10)

Use the original even-moment Ising pairing bound on the remaining product. Each of its two labelled groups has odd size after removing i,j. Every pairing therefore has at least one more line crossing from the local group to the exterior. The two crossed exterior labels are distinct even for overlapping test functions. A normalized bulk leg paired with a fixed spin costs at most C_F d_R by the covariance row bound; a pair of normalized bulk legs costs O_F(1). A crossing to the spectator costs at most C/(1+L) by infrared. If the two crossing lines both end at bulk legs, their combined bound is O_F(d_R²); if one ends at the spectator, the bound is O_F(d_R/(1+L)). Other pairs are bounded after performing the independent absolute source sums. Since χ_R≤CR² we have d_R≤CR^{-1/2}. This proves the estimate, including if the bulk fields on the two sides do not have the same magnetic order. In particular the removal of the even factor uses its full original connected covariance.

## The point-split face contact

Use H_y as the above scalar spin weight with mean γ. Both spectator signs have the same covariance estimate. Removing H_y in favor of γ over the entire face costs at most
$$
 C_{F,k,f}\frac{R}{L}\big[(1+L)^{-1}+d_R\big],
$$
because (R³/A_R)d_R=1. For L=⌊R^{3/4}⌋ and d_R≤CR^{-1/2} this tends to zero. The remaining matrix element is exactly the mixed spin average of
$$
 -\frac R{A_R}\sum_y D^{\rm cen}_{aL,e}(kf)(ay)\,\sigma_y ,
 \qquad D^{\rm cen}_{t,e}h(u)=[h(u+te)-h(u-te)]/(2t).
$$
Indeed this is ordinary summation by parts in the transverse coordinate. Since aL→0, the centered quotients converge uniformly to ∂_e(kf). Against the buffered F the cost of replacing them is O((aL)²), by the same row-to-bulk contraction bound (or the uniform pinned bound). On any chosen original magnetic moment-convergent subsequence the pinned density (R³/A_R)⟨σ_y F⟩ has the smooth marked-coordinate limit m_F(0,u) from [the pinned-correlation proof](sharp-region-translation.md). Riemann sums give
$$
 \boxed{\displaystyle
 \lim_{a\to0}\langle u_+,[J_{a,e}(k),M_f]u_-\rangle
 =-\int_{\mathbb R^2}\partial_e(kf)(u)m_F(0,u)\,du
 =\int_{\mathbb R^2}k(u)f(u)\partial_e m_F(0,u)\,du .}
$$
Here u_+,u_- are the symmetric-transfer representatives of the original future and past preparations; conjugate the bra preparation for complex tests. The sign is for the displayed real skew generator. The same operator works for every prescribed finite set of buffered bulk magnetic legs on either side, including overlapping unmarked probes. The face can vary across the marked spin profile. This determines the equal-time tangential magnetic contact; the matching of stress components under source-free face motion remains a separate estimate.

## An alternative using exchange on a nearest-neighbor bond

Write y=x+e and set
$$
 A_{xy}=|+, -\rangle\langle-,+|-|-,+\rangle\langle+,-|,qquad
 O_{xy}=|+, -\rangle\langle-,+|+|-,+\rangle\langle+,-|.
$$
These act trivially on spectator sites (identity tensor factors); on the equal pair configurations they vanish. Let X_x flip the spin, Z_x read it, and B_x=X_xZ_x. The operators A_{xy}, B_x are real skew-adjoint. Their elementary commutators are
$$
 [A_{xy},Z_x]=-2O_{xy},\quad [A_{xy},Z_y]=2O_{xy},
 \qquad [B_x,Z_x]=2 X_x .
$$
Choose L=⌊√R⌋ and w_x=x+L e, with R large so w_x is distinct from both sites. More generally L→∞, L/R→0 suffices. The distant spin Z_{w_x} supplies the odd magnetic factor while the exchange or flip factor in each commutator is *even*. Their separation is microscopic on the physical scale and diverges on the lattice scale.

For a real smooth compact face profile k write k_x=k(ax). Define
$$
 \mathcal P_{a,e}(k)=
 -\frac1{2a}\sum_x Z_{w_x}
 \left[\frac{k_y}{c_{\rm ex}} A_{xy}
       +\frac{k_y-k_x}{c_{\rm fl}} B_x\right].
$$
Here c_ex and c_fl are the positive translation-invariant vacuum means of O_xy and X_x respectively, evaluated by the original local spin formula below. These constants are fixed once at the coupling and do not depend on the probes, tangent, face shape, or k. The skew operator is even under global spin reversal, since Z_{w_x}, A_{xy}, B_x are odd. Multiplication by −i gives a self-adjoint momentum convention, equivalently report the spatial derivative using the commutator of the displayed real skew generator. Its row support is contained within (L+O(1))a of supp k in the transverse plane. The operator is local on the original spin matrices even before specifying the magnetic tests. As an insertion in a source-free temporal gap it also has a two-row spin representation.

The exchange preserves the total spin of the bond, so its commutator with M_f comes with a *difference of the marked test weights*. The second term produces the derivative of k. This choice gives the exact discrete product rule: k_y(f_y−f_x)+f_x(k_y−k_x)=k_y f_y−k_x f_x.

### Exchange and flip weights

Let s,t be successive physical rows. Write the unnormalized symmetric transfer as T₀(s,t)=D(s)exp(β_c∑_v s_v t_v)D(t), with D(s)=exp((β_c/2)∑_{lateral edges ij}s_i s_j). Define s^τ by swapping x,y and s^x by flipping x. In any matrix element with a free outgoing transfer step at the cut, insertion of O_{xy} or X_x is exactly insertion of the respective scalar
$$
 H_{\rm ex}(s,t)=\mathbf1_{s_x\ne s_y}\frac{T_0(s^\tau,t)}{T_0(s,t)},
 \qquad
 H_{\rm fl}(s,t)=\frac{T_0(s^x,t)}{T_0(s,t)}.
$$
To verify, insert the spin basis: the row operator changes the incoming argument of that one transfer and leaves every later readout fixed. Its Perron normalization cancels in the ratio. For A_{xy} and B_x themselves multiply these weights by s_x and −s_x respectively. The commutator with the marked row multiplier is computed by the exact row algebra above, specifying its two relative orderings. An additional Z_{w_x} is the ordinary spin readout on s as the modified sites miss w_x.

Both H are even and bounded, supported on a fixed number of spins in two rows. The ratios are bounded above and below by constants on their allowed configurations, because only finitely many factors change. Finite energy gives a uniform positive probability of an opposite-spin bond. Thus the original infinite-state constants c_ex=E H_ex and c_fl=E H_fl are strictly positive. No comparison with a cut or rewired infinite-volume state is used. Free-cylinder exhaustion at fixed mesh gives the stated identities in the original free state by locality. The estimator for the skew operator on the spin paths can be large; no bounded continuum operator norm is inferred.

### The exchange commutator

Apply the row commutators to M_f, then the two local spin weights in the free outgoing transfer. The matrix element equals
$$
 -\frac R{A_R}\sum_x\left[
 k_y\frac{f_y-f_x}{a}\,
     \frac{\langle H_{{\rm ex},x}\sigma_{w_x}F\rangle}{c_{\rm ex}}
 + f_x\frac{k_y-k_x}{a}\,
     \frac{\langle H_{{\rm fl},x}\sigma_{w_x}F\rangle}{c_{\rm fl}}
 \right].
$$
Both coefficients in square brackets multiplying the magnetic expectations are bounded uniformly. There are O(R²) contributing sites. Since (R³/A_R)d_R=1, simultaneously removing the even factors as above costs O_F((1+L)^{-1}+d_R). The discrete product rule leaves
$$
 -\frac R{A_R}\sum_x
 \frac{k_y f_y-k_x f_x}{a}\langle\sigma_{w_x}F\rangle .
$$
On any original magnetization moment-convergent subsequence the pinned density (R³/A_R)⟨σ_{w_x}F⟩ converges on compact sets to m_F(0,u) at u=a w_x. Its smooth interpolation uses simultaneous translations of the bulk smearings and the original Wick envelope; see [the pinned proof](sharp-region-translation.md). Since aL→0, the Riemann sum tends to the derivative contact
$$
 \boxed{\displaystyle
 \lim_{a\to0}\langle u_+,[\mathcal P_{a,e}(k),M_f]u_-\rangle
 =-\int_{\mathbb R^2}\partial_e(kf)(u)m_F(0,u)\,du
 =\int_{\mathbb R^2} k(u)f(u)\partial_e m_F(0,u)\,du .}
$$
The notation uses the symmetric-transfer representatives of the two endpoints; conjugate the bra's magnetic preparation for complex tests. The skew commutator with a real magnetic multiplier is self-adjoint, consistent with the plus sign for the spatial derivative at the marked point. Smooth k may vary across f. The derivative-of-k flip term is needed even when f is constant on part of the face. When kf vanishes identically the limit is zero. The region, direction and normalization are independent of the unmarked magnetic probes, whose supports may overlap away from the gap.

This gives a local tangential face operator with the correct equal-time contact for one marked magnetic field between arbitrary fixed buffered magnetic preparations. Its definition does not show that it generates tangential translations on unmarked separated states, that its vacuum amplitude has the stress normalization, or that its variation cancels the source-free normal-face variation. Those are additional conservation and density questions.

## Crossing smooth sources and the closed-region functional

There is a bulk version with a specified coincident prescription, analogous to [the singleton identity](local-normal-face.md). On each time row, take the commutator with the diagonal row part of a path observable, holding the other rows fixed in its spin expansion. Let $\partial^b_y$ be its two-value spin derivative. The one-flip row algebra is exact:
$$
 [V_y,M_p]=H_y M_{\partial^b_y p}.
$$
The binary derivative and the two spectators miss the flipped spin. Consequently when this matrix product is followed by one original transfer step, its scalar path insertion uses the ordinary central-row values of the spectators and of $\partial^b_y p$. Spin factors on the adjacent outgoing row are inserted *after* that step. Arbitrary finite spin functions elsewhere on the path are spectators in this computation.

Take $F=\prod_j X_a(f_j)$, now allowing every bulk support to cross the tested slice. Sum these commutators over the slices with compact smooth mask $v(ax)$ at site $x$. In the signed path pairing replace $\partial^b_x F$ by $A_R^{-1}\sum_i f_i(ax)\prod_{j\ne i}X_a(f_j)$. The $L^1$ error is $O(A_R^{-2})$ per site by the one-site product expansion and fixed-order moment bounds. The two-row representation of $H_y$ is bounded. The prefactor $(aL)^{-1}$ and $O(R^3)$ sites give total error $O(R/(L\chi_R))$. In each remaining bulk factor omit the fixed footprint of $H_y$ when applying the decoupling bound. The cost of this omission and of restoring the sites in the undressed term is again $O(R/(L\chi_R))$: changing a smooth normalized bulk leg at finitely many sites costs $O(A_R^{-1})$ in every fixed moment norm. All the other sites in the bulk sums may approach the two rows arbitrarily closely. The current argument only needs disjoint labels at the footprint and the normalized row sum of $G$ against an absolute bulk test. Both conditions hold after the omission. Repeated labels at the spectator are harmless as in the labelled pairing proof. The same $O((R/L)(L^{-1}+d_R))$ error now applies to the sum over $O(R^3)$ sites with the bulk coefficient $A_R^{-1}$ in place of the previous $O(R^2)$ sites with trace coefficient $R/A_R$.

Discrete summation by parts and pinned-moment convergence yield, for any fixed finite number of crossing, possibly overlapping smooth sources,
$$
 \sum_i \int v(x) f_i(x)\,\partial_{x^e}m_i(x)\,d^3x
     =-\sum_i M_n(f_1,\ldots,\partial_e(v f_i),\ldots,f_n).
$$
For a fixed cubical indicator use the pre-summation-by-parts expression: the centered difference of the pinned function at offsets $\pm aL$ converges uniformly on the compact displacement set, and the mask is Riemann integrable. This matches the closed cubical translation response on the same magnetic subsequence even when the translation is tangent to the chosen row. The local operators and time-order convention have been fixed before choosing the tests. The result concerns the row commutator, independently of whether integrating the standalone shear over the boundary of a spacetime region gives that response.

## A separated two-source test of the point-split shear

The three-row representation above gives a bound on the face *without* a coincident field. Take two smooth magnetic probes $F_1,F_2$ at positive physical time distance from the face, on either side or on the same side. For a bounded compact face profile and $1\ll L=o(R)$,
$$
 \left|\langle J_{a,e}(k)\,F_1F_2\rangle_{\rm ordered}\right|
     \le C_{k,F_1,F_2}\frac{\chi_R}{LR}
     = C_{k,F_1,F_2}\frac{s_R}{aL}.
 \tag{10}
$$
Reflect through the central time row. Each term contains a spin on that row at $w=y\pm Le$, a unit normal dipole $D_y-U_y$ about the row, and the two source spins $x_1,x_2$. The [one-reflection bound](vacuum-response.md) applies to coordinate site planes by the same decomposition into two independent ferromagnets conditional on their occupied sites. The fixed-plane anchor $w$ can have any transverse distance from the dipole. In absolute value the four-spin expectation is at most
$$
 G(w-x_1)\,|G((1,y)-x_2)-G((-1,y)-x_2)|+(1\leftrightarrow 2),
$$
with the arguments understood in common lattice coordinates. The two factors are respectively at most $C q(cR)$ and $C q(cR)/R$ by the native first difference estimate, uniformly for these supports. The two $R^3$-site source sums, face area $O(R^2)$, factors $A_R^{-2}$ and $(aL)^{-1}$ now give (10) since $q(cR)\le C\chi_R/R^3$.

On a subsequence with $s_R\to0$ take, for example,
$$
 L=\left\lceil R\max\{R^{-1/4},\sqrt{s_R}\}\right\rceil .
$$
This choice uses only the native susceptibility. Its physical radius tends to zero and all the preceding velocity contact errors still vanish, since $L\ge R^{3/4}$. Yet (10) tends to zero for *every* fixed pair of temporally buffered magnetic probes. Thus on that branch one can retain the correct one-field contact and the integrated crossing contacts in every magnetic order while losing the entire separated two-source response of this shear. This is a test of a genuine row operator, in addition to the strictly local internal contact with zero complete transfer in [the conditional-table example](local-response.md). No existence of an anomalous-susceptibility branch is assumed. The vanishing claim uses the displayed choice of $L$; it does not apply by this bound to every shrinking separation or to the one-step edge current.

## Several marked fields on one sharp row

On the [actual plane-trace sequence](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/actual-plane-trace.md) all fixed smeared sharp traces and bulk fields converge jointly in moments. Here the tangential contact extends to the *ordinary product* of any fixed number of marked fields on the same row, including overlapping supports. In the skew-generator convention its limiting matrix element is
$$
 -\sum_i\left\langle F_+\,
    \Phi_0\big(\partial_e(k f_i)\big)
     \prod_{j\ne i}\Phi_0(f_j)\,F_-\right\rangle ,
$$
where $\Phi_0$ is the actual trace and the other preparations are as above.

Indeed put $c_R=R/A_R$. The two-value derivative of the row product differs from $c_R\sum_i f_i(ay)\prod_{j\ne i} S_R(f_j)$ by $O(c_R^2)$ in every fixed moment norm, by the spin-product expansion and the bounded trace moments on this sequence. The prefactor and site sum cost $O(R^3/L)$, giving $O(R^2/(L\chi_R))=o(1)$ for $L\ge R^{3/4}$ and $\chi_R\gtrsim R^{3/2}$. Omitting the fixed kinetic footprint in the other trace factors has the same cost. The current decoupling proof also admits these remaining normalized sharp legs: the ultraviolet bound in the cited construction gives $\sum_{\text{trace support}}G(z-x)\le C\chi_R/R$ uniformly for a fixed spin $x$ at the face or its neighboring rows. Multiplying by $c_R$ costs $O(d_R)$, as for a bulk leg, and trace-trace or trace-bulk pair sums are bounded. The earlier dressing error therefore still vanishes, including when different legs can choose the same lattice site. After removal, summation by parts acts on $kf_i$ for each mark; all other fields in that term are common random variables throughout its site sum. Bounded joint moments and convergence of the smoothed centered quotients give the displayed limit by the original trace theorem. The special sequence supplies the ordinary sharp products; the one-marked identity and the crossing bulk-source functional above retain their all-magnetic-subsequence statements.
