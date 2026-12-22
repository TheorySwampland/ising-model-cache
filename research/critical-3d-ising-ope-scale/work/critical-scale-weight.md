# Physical weight and a finite dilation chain

This lemma pays the physical normalization of the uniform dyadic-cell DSS average. It also permits a finite chain of copies of the same near/far geometry. It does not compare even responses at different far readouts or establish strict contraction.

## Inherited critical input

Use the infinite-volume free nearest-neighbor state at the exact critical coupling. The accessible pinned backend [critical-ope-cutoff, §3](https://github.com/TheorySwampland/ising-model-cache/blob/963928ab8445ebc76d2e48413411afc271d107d8/research/critical-3d-ising-non-gaussian-tangent/work/critical-ope-cutoff.md#3-the-critical-input-paid-so-far-and-the-one-that-is-still-missing) supplies an unbounded sequence of SQ radii and positive amplitudes \(h_R\). In any fixed bounded, separated geometry that lies inside its record margins,
\[
G(x-y)\asymp h_R,\qquad
\chi(R)\asymp R^3h_R.
\tag{1}
\]
For a unit-mass positive broad far source \(M_R=\sum_a w_R(a)\sigma_a\), with coefficients at most \(CR^{-3}\), a near cube \(A_R\) of side \(L\asymp R\), and a fixed smooth positive outer envelope,
\[
F_x:=\langle\sigma_xM_R\rangle\asymp h_R
\quad(x\in A_R),\qquad
X_R=\sum_x R^{-3}g(x/R)\sigma_x,\qquad
V_R:=\operatorname{Var}X_R\asymp h_R.
\tag{2}
\]
The envelope has a positive plateau covering the near cube and far support. Its support, every cell's threefold buffer, and all exit neighbors are chosen within the fixed record margins and at positive macroscopic separation from the far support. The comparison for \(F_x\) is also imposed on this enlarged near window. The concrete geometry in [the main lemma](stopped-scale-response.md) has these properties for \(0<\rho\le1/8\). This is exactly the good-scale input adopted here; no Coulomb amplitude or critical exponent is assumed.

The cubic side \(L\) may be taken dyadic and comparable to the supplied radius. A bounded rescaling changes only the fixed geometric constants in (1)–(2). The physical state and coupling are unchanged.

## Lemma: uniform cell average transfers with a \(\rho^3\) factor

Partition \(A_R\) into cubes \(\tau\) of side \(r=\rho L\), where \(\rho>0\) is a fixed dyadic fraction. Let \(m=|A_R|/r^3\) be the number of cells and set
\[
U_\tau=\sum_{x\in\tau}\frac{\sigma_x}{r^3F_x},
\qquad
D_\tau=\frac{-\kappa_4(U_\tau,U_\tau,M_R,M_R)}2,
\qquad
\overline D_r=\frac1m\sum_\tau D_\tau.
\tag{3}
\]
Each source has unit crossed gain, \(\langle U_\tau M_R\rangle=1\). Thus
\[
D_\tau=1-\frac{\operatorname{Cov}(U_\tau^2,M_R^2)}2\in[0,1].
\]
Every inner scale uses this same \(M_R^2\). In particular, \(1-\overline D_r\) is the uniform-cell average of the identity-subtracted even response divided by its two crossed Wick terms.

There is a constant \(c>0\), independent of \(R\) and \(\rho\), such that at all sufficiently large radii of the inherited sequence,
\[
\boxed{\qquad B_R(g):=
\frac{-\kappa_4(X_R)}{V_R^2}
\ge c\,\rho^3\,\overline D_r.\qquad}
\tag{4}
\]
Dependence on the fixed outer and far shapes, the near geometry, and their good-scale comparison constants is allowed.

### Proof

Define the averaged near-pair coefficient array before the \(F_x^{-1}\) factors:
\[
J_r(x,y)=\frac1m\sum_\tau
\frac{{\bf1}_{x\in\tau}{\bf1}_{y\in\tau}}{r^6}
=\frac{{\bf1}_{x,y\text{ in the same cell}}}{|A_R|r^3}.
\tag{5}
\]
It has total mass one and satisfies
\[
J_r(x,y)\le C\rho^{-3}R^{-6}.
\tag{6}
\]
Put \(Q(x,y,a,b)=-\kappa_4(\sigma_x,\sigma_y,\sigma_a,\sigma_b)\ge0\), including repeated labels. Expanding (3),
\[
2\overline D_r
=\sum_{x,y,a,b}
\frac{J_r(x,y)}{F_xF_y}w_R(a)w_R(b)\,
Q(x,y,a,b).
\tag{7}
\]
By \(F_x\ge ch_R\), the broad far coefficient bound, and (6), the coefficient in this sum is at most
\[
C\rho^{-3}h_R^{-2}R^{-12}.
\]
On the indicated support, the corresponding coefficient in \(-\kappa_4(X_R)\) is at least \(cR^{-12}\), because the fixed envelope has a positive plateau there. Entrywise nonnegativity therefore yields
\[
-\kappa_4(X_R)\ge c\rho^3h_R^2\overline D_r.
\]
The upper bound \(V_R\le Ch_R\) in (2) proves (4). This comparison uses only the lower bound for \(F_x\) and the upper bound for \(V_R\).

The \(\rho^3\) factor comes from averaging the quadratic near arrays across the parent cube. Bounding each individual small-cell source separately would waste an additional factor \(\rho^3\).

## The fixed-ratio contribution survives separation

Let
\[
K_{xy}=\frac{-\kappa_4(\sigma_x,\sigma_y,M_R,M_R)}{2F_xF_y}\in[0,1].
\]
Then \(\overline D_r=\sum_{x,y}J_r(x,y)K_{xy}\). Within any cell, pairs with \(|x-y|_\infty<\delta r\) have conditional pair mass at most \(C\delta^3+Cr^{-3}\). Hence their contribution to \(\overline D_r\) has the same upper bound.

If \(\overline D_r\ge\epsilon>0\) on a subsequence, choose one fixed \(\delta>0\) sufficiently small and then let \(R\to\infty\). The pairs satisfying
\[
\delta r\le |x-y|_\infty\le r
\]
retain a deficit at least \(\epsilon/2\). Their separation is a fixed positive fraction of \(R\), since \(\rho\) and then \(\delta\) are fixed. Equation (4) still applies to the restricted nonnegative array. Thus a positive cell-averaged deficit cannot be supplied only by repeated sites or a disappearing microscopic window.

## Finite dilation chain

For every fixed integer \(K\ge0\), choose a comparable dyadic top radius \(T_j\) inside an inherited SQ record of radius \(R_j\), and set
\[
S_{j,k}=2^{k-K}T_j,\qquad 0\le k\le K.
\tag{8}
\]
The fixed proportionality \(T_j\asymp R_j\) is chosen small enough that the entire finite collection of rescaled near/far and outer-envelope geometries lies inside the original record margins, and \(C_gT_j\le R_j\) for the susceptibility cutoff below. At the smallest scale, crossed distances are still at least \(c_KR_j>0\) times the record radius. Thus the separated-point assertion in (1) applies simultaneously to every one of these finitely many geometries:
\[
F_x^{(j,k)}\asymp_K h_{R_j}.
\tag{9}
\]
Here and below the constants may depend on \(K\), but not on \(j\).

For the variance upper bound, if \(S=S_{j,k}\), the usual coefficient count gives
\[
V(S)\le CS^{-3}\chi(C_gS).
\]
Since \(C_gS\le R_j\), monotonicity gives \(\chi(C_gS)\le\chi(R_j)\le CR_j^3h_{R_j}\). Together with \(S\ge c_KR_j\), this yields
\[
V(S)\le C_Kh_{R_j}.
\tag{10}
\]
A lower bound follows either from the inherited fixed-shape comparison or by retaining two positive separated patches of the outer envelope and using (1). Consequently the physical argument (5)–(7) applies at every chain scale, with its own copy \(M_S\) of the far shape:
\[
\boxed{\qquad
B_{S_{j,k}}(g)\ge c_K\rho^3
\overline D^{(j,k)}_{\rho L_{j,k}},
\qquad 0\le k\le K.
\qquad}
\tag{11}
\]
This pays an arbitrary fixed number of dilations in the actual critical state.

For example, if on infinitely many \(j\)
\[
\sum_{k=0}^K\overline D^{(j,k)}_{\rho L_{j,k}}\ge\delta>0,
\tag{12}
\]
one fixed \(k\) occurs on a subsequence with deficit at least \(\delta/(K+1)\). Equation (11) then gives a Binder floor \(c_K\rho^3\delta/(K+1)>0\). The normalization of this implication is paid; (12) is not established here.

The order of quantifiers is \(K,\rho\) fixed, followed by \(j\to\infty\). No uniformity as \(K\to\infty\) is claimed. Inside a given outer scale, changing \(r\) to \(2r\) keeps \(M_S\) fixed. In contrast, the simultaneous dilation \((r,S)\mapsto(2r,2S)\) changes \(M_S\). The fixed-readout DSS identity therefore does not telescope the terms in (12), and (11) does not assert a comparison of their even responses.

## Where criticality enters

The algebraic positive-array comparison is valid whenever its covariance and variance bounds hold. Exact criticality enters through the inherited existence of arbitrarily large SQ records with the unsuppressed weights (1)–(2); the finite chain reuses a single such record.

For fixed \(\beta<\beta_c\), the pinned backend [critical-ope-cutoff, §2](https://github.com/TheorySwampland/ising-model-cache/blob/963928ab8445ebc76d2e48413411afc271d107d8/research/critical-3d-ising-non-gaussian-tangent/work/critical-ope-cutoff.md#2-exact-native-cutoff-in-the-disordered-phase) gives for the same separated broad geometry
\[
\frac{W_\beta(r,R)}{V_\beta(R)^2}\le Ce^{-cR/\xi_\beta},
\qquad R\ge C_0\xi_\beta.
\]
Thus a pointwise or unit-crossed-gain even response need not be small, while its physical contribution is exponentially cut off. Behavior at \(r,R\ll\xi_\beta\) is not excluded. No ordered state is used.

## Provenance note

The main statements above use only the accessible pinned backend good-scale geometry and variance comparison explicitly adopted in (1)–(2). They do not require the stronger explicit past-scale envelope or an independent reconstruction of the bubble lower bound.

The main-repository ref supplied in the input returned “No commit found” during this attempt. A prior local copy of its SQ proof was found, but its commit provenance could not be independently verified. No extra theorem from that unpinned copy is used in (4) or (11).

