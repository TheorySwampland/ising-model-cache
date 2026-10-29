# Source geometry and sparse critical observation

Twenty-fourth exploration batch for phase-2-session-1. Date: 2026-10-28 (America/Los_Angeles). Starting remote main: 89a25c04e947ccdd0e4eee49ca8d233b15c1842e. The root guide and unit ENTRY.md were read in full. These are author exploration derivations, without an independent review or a literature-priority claim.

This manuscript gives three new signal results.

First, moving observations a uniformly bounded original-correlation distance loses only a fixed fraction of the optimized positive-source signal. This statement holds on every original zero-field ferromagnet; the sharper precision-matrix version applies to the already paid forest and cactus classes.

Second, the source-free hidden-layer theorem extends to entire connected hidden regions. Their size, depth, and number do not enter the constant: it is enough to bound the number of source-carrying exterior branches. An explicit source-correlation fraction also permits source inside a hidden region.

Third, in the actual critical cubic state and for the original fixed compact positive source, a regular mesh with microscopic spacing
\[
m_R=\lceil B_R^{1/3}\rceil,\qquad
B_R=\sum_{x\in\Lambda_R}G(x)^2,
\]
retains a fixed fraction of the dense-box signal using one fixed positive coordinate allocation. Its number of observations is of order \(R^3/B_R\), and this order is necessary for every finite observation set that retains that signal, even if arbitrarily distant observations are allowed. The mesh has bounded prior overlap covariance, a growing spin-covariance mode, and vanishing individual source factors. No positive-time posterior estimate is inferred from those prior facts.

## 1. Original-law correlation coverage

Let \(\sigma,\tau\) be independent copies of the same zero-field ferromagnetic pair model. For a fixed nonnegative source \(X=\sum_xw_x\sigma_x\), \(w\ne0\), write
\[
C=EX^2,\quad G_{ij}=E\sigma_i\sigma_j,\quad
K_{ij}=G_{ij}^2,\quad
g_i=EX\sigma_i,\quad h_i=g_i^2/C.
\]
For any finite available set \(J\), use the original diagonal allocation and the established SG cone formula:
\[
\mathcal A_J
=\max_{D_uK_{JJ}D_u\preceq I}\sum_{i\in J}u_i^2h_i^2
=\max_{v\ge0}\{2h_J^{\mathsf T}v-v^{\mathsf T}K_{JJ}v\}.
\tag{VG1}
\]
All available sets use the same source and the same \(C\). For an optimizer \(v\),
\(h_J^{\mathsf T}v=v^{\mathsf T}K_{JJ}v=\mathcal A_J\).

Original GKS with repeated labels gives \(G_{ij}\ge G_{ia}G_{aj}\). After summing the nonnegative source, this also gives
\[
g_a\ge G_{ai}g_i,\qquad h_a\ge K_{ai}h_i.
\tag{VG2}
\]
These are original-source inequalities, not generic consequences of covariance positivity.

Let \(I,J\) be two finite sets, and choose a deterministic map
\(\phi:J\to I\). Put \(r_i=G_{i,\phi(i)}\), allowing \(r_i=0\). Transport any nonnegative trial vector \(v\) on \(J\) to
\[
\widehat v_a=\sum_{\substack{i\in J\\\phi(i)=a}}r_i^2v_i
\qquad(a\in I).
\]
Applying the two-point GKS inequality twice gives
\[
G_{ij}\ge r_iG_{\phi(i),\phi(j)}r_j.
\]
Thus
\[
\widehat v^{\mathsf T}K_{II}\widehat v
\le v^{\mathsf T}K_{JJ}v,\qquad
h_I^{\mathsf T}\widehat v
\ge\sum_{i\in J}r_i^4h_iv_i.
\tag{VG3}
\]
The transport preserves nonnegativity and permits arbitrary many-to-one fibers; no bound on their cardinality is used.

If \(\mathcal A_J>0\), take its cone optimizer and define
\(\pi_i=h_iv_i/\mathcal A_J\), a probability vector. The positive Rayleigh form of SG3 then proves
\[
\boxed{\quad
\mathcal A_I\ge
\mathcal A_J\left(\sum_{i\in J}\pi_ir_i^4\right)^2.
\qquad
\min_{i\in J}G_{i,\phi(i)}\ge r
\ \Longrightarrow\
\mathcal A_I\ge r^8\mathcal A_J.
\quad}
\tag{VG4}
\]
The zero-capacity case is immediate. A covered subset carrying \(\pi\)-mass at least \(1-\varepsilon\) gives the lower bound
\(r^8(1-\varepsilon)^2\mathcal A_J\) by transporting only that subset.

VG4 is valid in any finite original ferromagnet. It also passes to the prescribed critical infinite-volume state for fixed finite source and observation sets, because it uses only finitely many original moments. It requires no inverse-sign hypothesis and no posterior comparison.

For example, an observation set within graph distance \(D\) of every point of \(J\), along edges with coupling at least \(j_0>0\), has \(r\ge(\tanh j_0)^D\). The path subgraph has this product correlation, and original GKS coupling monotonicity bounds the full-model correlation from below by it. Thus a fixed microscopic covering radius cannot destroy a fixed fraction of the original signal. The growing-mesh theorem in Section 5 is sharper than this exponential-in-distance bound.

## 2. A sharper source-weighted precision formula

For this section, take \(V\) to be the full finite vertex set and assume the two structural statements already paid on forests and cactus graphs:
\[
L:=K^{-1}\text{ is a positive-definite Z-matrix},
\qquad
v:=Lh\ge0.
\tag{VG5}
\]
Here “Z-matrix” means nonpositive off-diagonal entries. The forest proof is CM22–CM27; the cactus proof is CP1–CP33. Neither property is being assumed for the critical cubic graph.

Let \(I\subseteq V\), \(H=V\setminus I\), and put
\[
P=K_{VI}K_{II}^{-1},\qquad
R_i=K_{iI}K_{II}^{-1}K_{Ii}.
\tag{VG6}
\]
The rows on \(I\) are identity rows. On \(H\),
\(P_{HI}=-L_{HH}^{-1}L_{HI}\ge0\): a positive-definite Z-matrix has a nonnegative inverse, as in the existing CM26 argument. Thus \(P\ge0\).

The number \(R_i\in[0,1]\) is the squared \(L^2\) norm of the best linear prediction of the actual overlap \(q_i=\sigma_i\tau_i\) from \(q_I\). It is not identified with an arbitrary noisy posterior variance. In particular \(R_i=1\) on \(I\), and projection onto a single \(q_a\), \(a\in I\), gives
\(R_i\ge K_{ia}^2=G_{ia}^4\).

The inherited positive source-potential statement also gives the exact observed capacity. Restrict \(h=Kv\) to \(I\), multiply by \(K_{II}^{-1}\), and contract with \(h_I\):
\[
\mathcal A_I
=h_I^{\mathsf T}K_{II}^{-1}h_I
=\sum_{i\in V}v_i(Ph_I)_i.
\]
For each fixed \(i\), VG2 says \(h_I\ge K_{Ii}h_i\) coordinatewise. Positivity of \(P\) therefore gives
\((Ph_I)_i\ge R_ih_i\). Consequently
\[
\boxed{\quad
\mathcal A_I\ge\sum_{i\in V}R_ih_iv_i
=\mathcal A_V\sum_i\pi_iR_i,
\qquad
\pi_i=\frac{h_iv_i}{\mathcal A_V}.
\quad}
\tag{VG7}
\]
The capacity is positive for the full nonzero source. Coordinates with \(h_iv_i=0\) cause no division issue.

If every positive-charge vertex has an available vertex at original correlation at least \(r\), VG7 improves VG4 to
\[
\mathcal A_I\ge r^4\mathcal A_V.
\]
If only charge mass \(1-\varepsilon\) is covered, it gives
\(r^4(1-\varepsilon)\mathcal A_V\).
On a forest, FC19 shows that \(v\) is supported on the source-connecting subtree, so coverage is needed only there; source-free side branches with zero potential charge do not impose an observation cost.

The exact alternative form is the Schur loss from VS5:
\[
\boxed{\quad
\mathcal A_V-\mathcal A_I
=v_H^{\mathsf T}L_{HH}^{-1}v_H.
\quad}
\tag{VG8}
\]
VG7 gives a source-weighted geometric payment for this loss even when source is present at hidden vertices.

## 3. Connected hidden regions and exterior source flow

Return to a free ferromagnetic forest, but do not require hidden vertices to be independent or source-free. Let \(B\) be a connected component of the hidden induced forest \(T[H]\), and let
\(\partial B\subseteq I\) be its visible neighbors. Distinct boundary vertices lie in distinct components of \(T\setminus B\); otherwise the original graph would contain a cycle.

For \(a\in\partial B\), let \(T_a\) be that exterior component and define the actual exterior branch source
\[
S_a=\sum_{z\in T_a}w_zG_{az}\ge0.
\]
Write \(g_x^{\mathrm{out},B}\) for the part of \(g_x\) contributed by source vertices outside \(B\). The tree factorization gives, both for \(x\in B\) and for \(x\in\partial B\),
\[
g_x^{\mathrm{out},B}
=\sum_{a\in\partial B}G_{xa}S_a,
\qquad
0\le g_x^{\mathrm{out},B}\le g_x.
\tag{VG9}
\]
For \(x=a\in\partial B\), the source within \(T_a\) contributes \(S_a\), and the other branches factor through their boundary vertices, so the same formula remains exact. Source inside \(B\), if present, is retained in \(g_x-g_x^{\mathrm{out},B}\); it has not been deleted.

### A nonnegative harmonic subsolution

The precision \(L\) has support only on the forest edges. Put \(Q_B=L_{BB}\). The harmonic extension of the original squared source boundary data is
\[
H_B=-Q_B^{-1}L_{B,\partial B}h_{\partial B}.
\]
It is the restriction of \(Ph_I\) to \(B\). Define
\[
U_x=\frac1C\sum_{a\in\partial B}K_{xa}S_a^2
=\frac1C\sum_{a\in\partial B}(G_{xa}S_a)^2
\qquad(x\in B\cup\partial B).
\]
Each covariance column \(K_{\cdot a}\), with \(a\notin B\), is \(L\)-harmonic on \(B\), by \(LK=I\). Hence \(U_B\) is the harmonic extension of \(U_{\partial B}\). On the boundary, original source positivity and VG9 give
\[
U_x
\le \frac{(g_x^{\mathrm{out},B})^2}{C}
\le h_x.
\]
The harmonic-extension matrix is nonnegative. Therefore
\[
\boxed{\quad
(Ph_I)_x=H_x\ge U_x\qquad(x\in B).
\quad}
\tag{VG10}
\]
This is a maximum-principle argument for the exact original squared covariance, not a change of the Ising law or source.

For \(g_x>0\), put
\[
\eta_x=
\frac{\sum_{a\in\partial B}(G_{xa}S_a)^2}{g_x^2}.
\]
If \(g_x^{\mathrm{out},B}>0\), this can be written as
\[
\eta_x
=\left(\frac{g_x^{\mathrm{out},B}}{g_x}\right)^2
\sum_{a\in\partial B}\beta_{x,a}^2,
\qquad
\beta_{x,a}=\frac{G_{xa}S_a}{g_x^{\mathrm{out},B}},
\quad
\sum_a\beta_{x,a}=1.
\tag{VG11}
\]
Set \(\eta_x=0\) when the exterior contribution vanishes. Coordinates with \(h_xv_x=0\) may be omitted.

Combining VG7's exact capacity formula with VG10 gives
\[
\mathcal A_I
\ge
\sum_{i\in I}h_iv_i
+\sum_{x\in H}\eta_xh_xv_x.
\]
One may also use the larger of the two independently paid coefficients \(R_x\) and \(\eta_x\) at a hidden vertex. These weighted bounds do not require a worst-component constant.

### A uniform boundary-branch theorem

Suppose every hidden component has at most \(m\) boundary branches with \(S_a>0\), and for every positive-charge hidden vertex
\[
g_x^{\mathrm{out},B}\ge\kappa g_x
\quad\text{for a fixed }0<\kappa\le1.
\]
Cauchy–Schwarz in VG11 gives \(\sum_a\beta_{x,a}^2\ge1/m\). Thus
\[
\boxed{\quad
\mathcal A_I\ge\frac{\kappa^2}{m}\mathcal A_V,
\qquad
\delta_X\le\frac{m}{\kappa^2}\mathcal A_I.
\quad}
\tag{VG12}
\]
The second inequality uses the already proved full-vertex forest reverse comparison FC25.

If the hidden set carries no source, then \(g_x^{\mathrm{out},B}=g_x\) and \(\kappa=1\). In that case a bound of \(m\) on the number of source-carrying boundary branches is sufficient, with **no cost for the hidden component's diameter, volume, internal degree, or number of branching levels**. The number of hidden components is unrestricted. The previous independent hidden layer is the special case where every component is a singleton.

For source-positive hidden regions, the stated exterior fraction is an additional original-source condition. It has not been obtained merely from a local coupling cap. No source projection or replacement enters VG12.

A source-profile bound can replace the branch count. For example, if at every relevant \(x\) the largest exterior branch contribution is at least a fraction \(\alpha>0\) of their total, then \(\sum_a\beta_{x,a}^2\ge\alpha^2\); capacity retention is at least \(\kappa^2\alpha^2\), even with arbitrarily many branches. More generally, if the total potential-charge mass of exceptional hidden regions is at most \(\varepsilon\), and all other coordinates have a paid coefficient at least \(c\), the weighted formula gives retention at least \(c(1-\varepsilon)\).

The fixed-degree hidden-depth obstruction VS23–VS27 remains consistent with this theorem. Its one large hidden component has an increasing number of comparable source-bearing leaf branches; neither a fixed \(m\) nor a uniform quadratic branch fraction is present. That already proved family is not recomputed here.

## 4. Consequence for the same actual Gaussian experiment

The new capacity estimates can be inserted into the already proved QP source interface without changing the source or observation set.

On a forest with \(J_e\le J_*<\infty\), let \(L_{\mathrm f}=e^{2J_*}\). If any of the preceding estimates pays
\(\mathcal A_I\ge c\,\mathcal A_V\), then FC25 and FT give
\[
\operatorname{Var}m_{\mathrm{full}}
\le(L_{\mathrm f}-1)\delta_X
\le\frac{L_{\mathrm f}-1}{c}\mathcal A_I.
\]
FC's all-output conditional covariance bound holds for the same allocation on every available subset. QP10–QP12 therefore give, for its original optimal diagonal allocation,
\[
\boxed{\quad
\Delta_t^{\mathrm G}\ge\tfrac14t\mathcal A_I,
\qquad
0<t\le
\left[1+4(e^2-e)\frac{L_{\mathrm f}-1}{c}\right]^{-1}.
\quad}
\tag{VG13}
\]
For a correlation cover one can take \(c=r^4\), and for the hidden-region theorem one can take \(c=\kappa^2/m\). Source may lie at unobserved vertices whenever the corresponding coverage or exterior-fraction hypothesis is paid.

For an original forest of edge and triangle blocks with upper original cap \(J_*\), the prior batch gives
\(\delta_X\le3\mathcal A_{V_{\mathrm o}}\) and the full lifted variance bound
\(\operatorname{Var}\widetilde m\le(L_\triangle-1)\delta_X\).
The cactus precision theorem makes VG7 applicable on the original vertices. Consequently a correlation cover retaining fraction \(c\) of \(\mathcal A_{V_{\mathrm o}}\) gives the same actual original Gaussian statement with
\[
B=\frac{3(L_\triangle-1)}{c},
\qquad
0<t\le[1+4(e^2-e)B]^{-1}.
\]
The source can be arbitrary on original vertices, including unobserved ones. A fixed-radius net along original edges bounded below by \(j_0>0\) supplies \(c\ge(\tanh j_0)^{4D}\).

Alternatively, apply VG12 directly to connected hidden regions of the exact triangle-star forest. If their source-carrying visible boundary branches and exterior source fraction satisfy that theorem, one obtains \(B=m\kappa^{-2}(L_\triangle-1)\), without the extra factor three. The original visible set and source remain unchanged in this exact extension.

These are consequences on already paid graph classes. The general original-law transport VG4 alone does not provide an all-output posterior covariance bound on an arbitrary cyclic graph.

## 5. Sharp regular-mesh signal in the actual critical cubic state

This section returns to the prescribed nearest-neighbor critical free state on \(\mathbb Z^3\). Write
\[
G(x)=\mu(\sigma_0\sigma_x),\quad
j(n)=G(ne_1),\quad
\chi_R=\sum_{x\in\Lambda_R}G(x),\quad
B_R=\sum_{x\in\Lambda_R}G(x)^2,\quad
Q_R=\frac{\chi_R^2}{R^3B_R}.
\tag{VG14}
\]
Use a fixed nonzero \(f\ge0\) in \(C_c^\infty(\mathbb R^3)\) and the unchanged positive source amplitude:
\[
X_R=b_R\sum_xf(x/R)\sigma_x,\qquad b_R>0.
\]
Choose \(z_0\in\mathbb R^3\) and \(r>0\) such that \(f\) has a fixed positive lower bound on \(z_0+[-2r,2r]^3\). Let \(a_R\in\mathbb Z^3\) be a nearest lattice point to \(Rz_0\). For an integer \(m\ge1\), define
\[
I_{R,m}
=(a_R+m\mathbb Z^3)\cap
\{x\in\mathbb Z^3:|x-Rz_0|_\infty\le rR\}.
\]
Restrict to \(m\le c_fR\), with a fixed sufficiently small \(0<c_f\le r/10\). Integer rounding only changes fixed constants.

The SG26–SG28 compact-source estimates, which were separately proved for this source class, give
\[
|I_{R,m}|\asymp_f(R/m)^3,\qquad
h_{R,i}\asymp_f\chi_R/R^3\quad(i\in I_{R,m}),
\qquad
\sup_{i\in\mathbb Z^3}h_{R,i}\le C_f\chi_R/R^3.
\tag{VG15}
\]
All constants are uniform for sufficiently large real \(R\) and all the allowed integers \(m\). In particular the later choice of \(m\) is not restricted to an integer sequence of macroscopic scales.

### A sampled covariance lemma

For \(H=G\) or \(H=G^2\), put \(j_H(n)=j(n)\) or \(j(n)^2\), and \(S_H(R)=\sum_{\Lambda_R}H(x)\). MMS gives
\[
j_H(3|x|_\infty)\le H(x)\le j_H(|x|_\infty),
\]
with \(j_H\) nonincreasing. The earlier SG19 radial and fixed-dilation comparisons apply to both kernels.

For \(R\ge m\), the grid sum satisfies
\[
\boxed{\quad
\sum_{\substack{k\in\mathbb Z^3\\|mk|_\infty\le R}}H(mk)
\asymp
1+\frac{S_H(R)}{m^3}.
\quad}
\tag{VG16}
\]
Here and below the constants do not depend on \(R\) or \(m\).

For the upper bound, shell counting gives
\[
\sum_{|mk|\le R}H(mk)
\le1+C\sum_{k=1}^{\lfloor R/m\rfloor}(k+1)^2j_H(mk).
\]
For each \(k\ge1\), the interval \(m(k-1)\le r<mk\) contributes at least
\(c m^3k^2j_H(mk)\) to
\(\sum_r(r+1)^2j_H(r)\), by monotonicity. Summing and using SG19 proves the upper bound in VG16.

For the lower bound, MMS and shell counting give
\[
\sum_{|mk|\le R}H(mk)
\ge1+c\sum_{k=1}^{N}k^2j_H(3mk),
\qquad N=\lfloor R/m\rfloor.
\]
Group the radial sum into intervals
\(3mk\le r<3m(k+1)\), for \(0\le k<N\). Its contribution is at most
\(Cm^3(k+1)^2j_H(3mk)\); the \(k=0\) term is at most \(Cm^3\), since \(H(0)=1\). Also \(3mN\ge R\) when \(R\ge m\). Thus
\[
S_H(R)\le Cm^3
\left[1+\sum_{k=1}^{N-1}k^2j_H(3mk)\right],
\]
after adjusting constants for \((k+1)^2\). This proves the other half of VG16. The unit self-correlation is retained throughout; the statement does not replace a sparse sum by an integral without its diagonal term.

For a grid box of side comparable to \(R\), every row sum is bounded above by the corresponding sample sum on a fixed larger box. A fixed fraction of its vertices lie in a central box, and their row sums contain the sample sum on a fixed smaller box. Apply the constant-vector Rayleigh quotient for the lower bound and the maximum row sum for the upper bound. VG16 and fixed-dilation comparison therefore give
\[
\boxed{\quad
\|G_{I_{R,m}}\|_{\mathrm{op}}\asymp_f1+\frac{\chi_R}{m^3},
\qquad
\|K_{I_{R,m}}\|_{\mathrm{op}}\asymp_f1+\frac{B_R}{m^3}.
\quad}
\tag{VG17}
\]
These are norms of the actual original spin and overlap covariance matrices.

### Exact order of the optimized mesh signal

There are source-dependent positive constants, independent of \(R,m\), such that
\[
\boxed{\quad
\mathcal A_{I_{R,m}}(R)
\asymp_f
\frac{\chi_R^2}{R^3(B_R+m^3)}
=
Q_R\frac{B_R}{B_R+m^3}.
\quad}
\tag{VG18}
\]

For the lower bound, choose the same allocation at every available coordinate:
\[
u_i^2=\frac{1}{C_K(1+B_R/m^3)},
\]
where the fixed \(C_K\ge1\) is an upper-bound constant in VG17. This is admissible in the original experiment. VG15 gives
\[
\sum_{i\in I_{R,m}}u_i^2h_{R,i}^2
\ge
c_f\frac{(R/m)^3(\chi_R/R^3)^2}{1+B_R/m^3}
=
c_f\frac{\chi_R^2}{R^3(B_R+m^3)}.
\]
This lower bound uses no optimization or change of source.

For the upper bound, SG29 bounds every subset in a fixed physical box by \(C_fQ_R\). Separately, admissibility implies \(u_i^2\le1\), so
\[
\mathcal A_{I_{R,m}}
\le\sum_{i\in I_{R,m}}h_{R,i}^2
\le C_f\frac{\chi_R^2}{R^3m^3}
=C_fQ_R\frac{B_R}{m^3}.
\]
The minimum of these two bounds is comparable to the expression in VG18. This proves both regimes, including the loss when the mesh is too coarse.

## 6. An order-optimal sparse observation family

Now set
\[
m_R=\lceil B_R^{1/3}\rceil,\qquad I_R=I_{R,m_R}.
\tag{VG19}
\]
The existing critical bubble-divergence result gives \(B_R\to\infty\). The original infrared estimate gives \(B_R\le CR\), by shell summation of \(G(x)^2\le C(1+|x|)^{-2}\). Therefore \(m_R\to\infty\), while \(m_R=O(R^{1/3})\), so the mesh lies in the permitted range for all sufficiently large real \(R\).

Since \(B_R\le m_R^3\le8B_R\), VG17 gives a uniform bound on the prior overlap covariance. Choose once and for all
\[
u_i=u_0:=(2C_K)^{-1/2}\qquad(i\in I_R).
\]
The same positive \(u_0\) is admissible at every sufficiently large scale. Equations VG15 and VG18 show
\[
\boxed{\quad
|I_R|\asymp_f\frac{R^3}{B_R},\qquad
A_R(u_0)\asymp_f
\mathcal A_{I_R}(R)\asymp_f Q_R.
\quad}
\tag{VG20}
\]
Here \(A_R(u_0)=\sum_{i\in I_R}u_0^2h_{R,i}^2\) is the signal of the displayed uniform allocation. Thus the original dense-box signal is retained to a fixed positive fraction by a diverging-spacing mesh with vanishing microscopic density. The diagonal allocation does not shrink with \(R\).

This observation count is necessary in order. For every finite observation set \(I\), anywhere in \(\mathbb Z^3\), the global compact-source bound VG15 gives
\[
\mathcal A_I(R)
\le |I|\left(\sup_i h_{R,i}\right)^2
\le C_f|I|\frac{\chi_R^2}{R^6}.
\]
Consequently, for any fixed \(a>0\),
\[
\boxed{\quad
\mathcal A_I(R)\ge aQ_R
\ \Longrightarrow\
|I|\ge c_{f,a}\frac{R^3}{B_R}.
\quad}
\tag{VG21}
\]
Together VG20–VG21 give the optimal cardinality order for retaining the order of the dense physical-box signal. They do not identify the exact optimal constant or replace SX3's tail-supremum bound for unrestricted remote observations by a same-scale equivalence.

### The collective mode is retained

The same actual family obeys
\[
\boxed{\quad
\|K_{I_R}\|_{\mathrm{op}}\asymp_f1,\qquad
\|G_{I_R}\|_{\mathrm{op}}\asymp_f\frac{\chi_R}{B_R}
\longrightarrow\infty,
\qquad
\sup_{i\in I_R}h_{R,i}\le C_f/R\longrightarrow0.
\quad}
\tag{VG22}
\]
For the divergence, the already proved SC19 and SC22 give
\[
B_R\le C\sqrt{\chi_R},\qquad
\chi_R\ge cR^{4/3},
\]
and hence \(\chi_R/B_R\ge cR^{2/3}\). Thus the observation family has a growing collective spin mode unconditionally, while its prior overlap covariance stays bounded. Along any scales on which \(Q_R\ge a>0\), the original bound \(\chi_R\le CR^2\) improves the necessary growth to \(\chi_R/B_R\ge c_aR\), consistently with WO38.

Also \(cR^2\le |I_R|=o(R^3)\). In the already identified collapse branch, \(B_R=R^{o(1)}\), so \(m_R=R^{o(1)}\) and \(|I_R|=R^{3-o(1)}\), while \(A_R(u_0)\asymp Q_R\to0\). Sparse sampling does not evade that branch; it attains its signal with the sharp count.

The comparison \(\|K_{I_R}\|_{\mathrm{op}}=O(1)\) is a **prior** statement. It does not prove a uniform all-output covariance bound, a likelihood-denominator bound, or a positive-time quadratic even estimate. Diverging spacing is not a justification for treating the retained original law as independent, or for applying a local-coupling theorem after discarding all unobserved spins.

## 7. Provenance and the next actual-model gap

The exact allocation, compact-source estimates, positive-energy upper bound, and fixed-dilation MMS comparisons are SG3–SG29 in [overlap-signal-13.md](overlap-signal-13.md). The collapse characterization, quantitative susceptibility bound, and remote-observation boundary are SC8, SC19–SC23, and SX3–SX21 in [signal-collapse-13.md](signal-collapse-13.md). The latter manuscript was read in full for the present geometry. Its adopted public Duminil-Copin–Panis input is retained with the same source and scope; no stronger public exponent or bubble-growth theorem is assumed here.

The original GKS source constraint is CM10–CM11. The tree and cactus precision/source-potential statements are CM22–CM27 and CP1–CP33 in [overlap-signal-14.md](overlap-signal-14.md) and [overlap-signal-15.md](overlap-signal-15.md). Their needed proofs were read in the previous continuation and not independently audited again. The forest reverse signal and conditional covariance are FC17–FC25 and FC6–FC14 in [retained-response-21.md](retained-response-21.md); the full variance comparison is FT in [overlap-source-16.md](overlap-source-16.md).

The exact Schur loss and independent-hidden-layer result are VS5–VS11 in [overlap-signal-22.md](overlap-signal-22.md). The triangle application uses that manuscript's VS14–VS22 and the original ST complete lifted bound. The Gaussian parity interface is QP10–QP12 in [retained-response-22.md](retained-response-22.md). Its source, observation, and all-output requirements are preserved in Section 4.

The new results here are the positive observation transport VG3–VG4, the weighted prediction payment VG7, the connected-region harmonic subsolution VG9–VG12, and the sharp original critical mesh/count theorem VG16–VG22. They retain original source weights and actual covariance throughout. No numerical scan, independent audit, or current/overlap-law substitution was used.

For the concrete critical observation family VG19, the remaining signal-side question is still an all-large-real-scale lower bound on \(Q_R\), or first a precisely stated unbounded scale set. The separate response-side task is now explicit: control the same actual Gaussian posterior with the fixed \(u_0\), the unchanged compact source, \(|I_R|\asymp R^3/B_R\), and diverging microscopic spacing. Neither the bounded prior overlap spectrum nor the growing spin mode pays that posterior task.

No original critical compact-source positive Gaussian window, fixed pure-power amplitude, full real-spacing field limit, all Schwartz mixed moments, complete OS structure, or Möbius/SCT covariance has been obtained here.
