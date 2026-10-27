# Adaptive fluctuation scales and a quantitative magnetic-amplitude exclusion

Date: 2026-10-27 (America/Los_Angeles). Forward exploration from main `9935bd98d1aa26489af94be5e428729115ac0a9b`. The current unit `ENTRY.md` was read in full. The model throughout is the prescribed critical nearest-neighbor Ising free state on Z^3. This is a written research derivation, without an independent-review, formal-verification, or literature-novelty claim. No existing note or remote file was edited.

## 1. Conclusions and their limits

Write P(h) for the dimensionless homogeneous pressure increment, and set

\[
A(h)=\frac{P(h)}{h^{4/3}},\qquad
A_*(h)=\sup_{s\ge h}\frac{P(s)}{s^{4/3}}.
\tag{PA1}
\]

The supremum includes all larger fields, as in [pressure-length.md](pressure-length.md). This note derives a quantitative strengthening of the earlier unbounded-amplitude conclusion:

\[
\boxed{
\log\log(1/h)
\le C\,[1+A_*(h)]^{60}\log(2+A_*(h))
}
\tag{PA2}
\]

for sufficiently small h. In particular, after changing constants,

\[
\boxed{A_*(h)\ge c[\log\log(1/h)]^{1/64}.}
\tag{PA3}
\]

Neither the exponent 64 nor the intermediate powers are optimized. The quantitative content is an explicit iterated-logarithmic loss at the mean-field magnetic endpoint. It does not prove a strictly different pressure power. The distinction between A and its running envelope A_* remains essential: (PA3) is not claimed for A(h) at every field. It holds for A itself at the exact endpoint records A(h_L)=A_*(h_L)=L.

The mechanism is to work on a finite correlation window supplied by the actual pressure envelope, improve the dimension-three current mixing step quantitatively on that window, and compare its fourth-cumulant upper bound with a Lee--Yang lower bound at a smaller, adaptively chosen spatial scale. Currents are never confined to this window. Every use of a correlation estimate is localized explicitly, and roots outside the window are bounded with the unconditional infrared estimate.

Section 8 also gives actual nonzero subsequential fields under variance normalization along published regular scales, with positive covariance between fixed disjoint supports. Their covariance is therefore not purely a contact term; the absence of an additional contact component is not inferred. This normalization alone does not give a non-Gaussian limit. Consequently the full original conformal-limit problem, and pressure-scale noncollapse, remain open.

## 2. Inputs and a finite correlation window

The source estimate, Lee--Yang lower bound, MMS inequalities, and current graph identities are the already used inputs in [source-growth.md](source-growth.md), [pressure-scaling.md](pressure-scaling.md), and [current-pressure.md](current-pressure.md). The additional primary references used quantitatively are:

* Duminil-Copin--Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Theorem 1.3/(1.13), together with its infrared estimate (1.6).
* Panis, [arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2), Section 5: Theorem 5.3 on regular scales, Lemma 5.4 on the switching-weight concentration, and identities (5.8)--(5.9). These inputs explicitly apply in d=3. We replace the qualitative crossing estimates in Lemma 5.6; we do not import a quantitative version of its Theorem 2.5.
* Aizenman--Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), the finite-graph switching, backbone, and annular-counting inputs specified in CP Sections 2--5. Version 4 fixes the numbering.

Let L>=2 and suppose, for some h>0,

\[
P(s)\le Ls^{4/3}\quad(s\ge h).
\tag{PA4}
\]

There are fixed constants c_0>0 and C_0<infinity such that, with

\[
S=c_0 L^{-1/3}h^{-4/9},\qquad
\Lambda=C_0L^{3/2}\ge2,
\tag{PA5}
\]

one has

\[
\boxed{
\Lambda^{-1}(1+|x|)^{-3/2}
\le G(x)\le
\Lambda(1+|x|)^{-3/2}
\quad(|x|\le S).
}
\tag{PA6}
\]

Here and below distance is the maximum norm. To obtain the upper estimate, use a constant source s_r=(C_box Lr^3)^(-3/4) on B_(2r). For r up to a fixed multiple of S, the choice of c_0 ensures s_r>=h, and its source free energy is at most one. The cosh lower bound and Var(S_(B_(2r)))>=|B_r|chi_r yield chi_r<=C L^(3/2)r^(3/2). MMS then gives the pointwise upper estimate. Apply the actual DCP inequality

\[
g(n)\ge\frac{c}{\chi_{4n}+n\sum_{k\le4n}(k+2)g(k)}
\]

inside that slightly larger upper-bound window. Its denominator is at most C L^(3/2)n^(3/2). MMS transfers the resulting axis lower estimate to all |x|<=S. Choosing c_0 smaller absorbs the factors 4 and 3; increasing C_0 covers the fixed small-distance range. This proves (PA6) with constants independent of h and L. Outside this window we use only

\[
G(x)\le C(1+|x|)^{-1}.
\tag{PA7}
\]

## 3. Quantitative mixing conditional on a finite window

For this section assume (PA6) with parameters Lambda>=2 and S, independently of how they were obtained. There are universal constants C,D such that the following separation suffices:

\[
F_\Lambda(n,\varepsilon)
=\left\lceil
[C\Lambda^3\varepsilon^{-1}(n+1)]^D
\exp(C\varepsilon^{-2})\right\rceil.
\tag{PA8}
\]

If 2F_Lambda(n,epsilon)<=S, then for s<=4 independent currents, t<=s source pairs x_i y_i with x_i in B_n and y_i outside B_F, and the remaining currents sourceless,

\[
\boxed{
|\mathbb P(E\cap H)-\mathbb P(E)\mathbb P(H)|
\le\varepsilon
}
\tag{PA9}
\]

whenever E uses edges with both endpoints in B_n and H uses edges with both endpoints outside B_F. The far endpoints have no upper distance cutoff. The constants in (PA8) are independent of their positions. We now derive this particular finite-window statement.

### 3.1 The two crossing bounds that replace qualitative FK decay

For a sourceless current, append an independent sourceless current and use switching. Connection probability in the union is G(v-w)^2. For a sourced current, the backbone decomposition and its depleted-current estimate give the same square upper bound for a crossing that avoids the backbone. These are the graph estimates CP10--CP11. In particular, when the distances are inside the window and b>=2a,

\[
\mathbb P(\text{a backbone-avoiding crossing of Ann}(a,b))
\le C\Lambda^2\frac{a^2}{b}.
\tag{PA10}
\]

The bound also holds for a single sourceless current. It is a union bound over the two boundaries, using O(a^2 b^2) pairs and G(v-w)^2<=C Lambda^2 b^(-3). Adding a current here is only a device for a probability upper bound; it does not change the current measures in the switching kernel below.

Use the notation of Panis Section 5. A regular annular endpoint u in the set A_y(p), with m<=p<=M/2, satisfies

\[
\frac{G(y-v)}{G(y-u)}
\le1+\mathbf C\frac{|v-u|}{|y-u|}
\le C
\quad(v\in B_r),
\tag{PA11}
\]

provided r<=m/d and |y|>=N>=2dM. The first inequality is the definition of A_y(p). Thus (PA11) is valid even when y lies beyond S; the finite-window bound is not being used on either far correlation.

For a current with sources u,y, a crossing of Ann(n,m) implies either that its backbone visits B_r, or that a backbone-avoiding component crosses Ann(n,r). The backbone chain rule, (PA11), and (PA10) therefore give

\[
\mathbb P^{uy}(\operatorname{Ann}(n,m)\text{ is crossed})
\le C\left(\Lambda\frac{r^2}{m^{3/2}}
                 +\Lambda^2\frac{n^2}{r}\right).
\tag{PA12}
\]

Only G(u-v), at distances at most 2M, is bounded using (PA6) in the backbone term.

For the other sourced current, with x in B_n and u in B_M, introduce a separate outer cutoff Q>=2M. If its backbone does not reach the boundary of B_Q, a crossing of Ann(M,N) has a backbone-avoiding portion from that boundary to the boundary of B_N. Hence

\[
\begin{aligned}
\mathbb P^{xu}(\operatorname{Ann}(M,N)\text{ is crossed})
&\le\sum_{v\in\partial B_Q}
       \frac{G(x-v)G(v-u)}{G(x-u)}
       +C\Lambda^2\frac{Q^2}{N}\\
&\le C\left(\Lambda^3\frac{M^{3/2}}{Q}
                 +\Lambda^2\frac{Q^2}{N}\right).
\end{aligned}
\tag{PA13}
\]

The two bounds in (PA13) use distances at most 2N. The intermediate cutoff is necessary: a backbone stopping partway through the annulus can join a loop that completes the crossing. Bounding only backbone visits to B_N would miss this event. For a sourceless current, the corresponding inner and outer bounds follow directly from (PA10).

### 3.2 One switching kernel with explicit separation

Fix eta in (0,1/10). Take, with harmless integer ceilings,

\[
Z=C\Lambda^3\eta^{-1}(n+1),\quad
r=Z^3,\quad m=Z^9,\quad
M=m^3\exp(C_1\eta^{-2}),\quad
Q=M^3,\quad N=M^9.
\tag{PA14}
\]

Assume 2N<=S. Constants C and C_1 are fixed sufficiently large. The four terms in (PA12)--(PA13) are then at most c eta. The same is true of the sourceless terms and of n/m and M/N. All the source-distance requirements, including r<=m/d, m>=2dn and N>=2dM, hold.

Theorem 5.3 and the thinning in Panis Section 5 provide at least c log(M/m)>=c C_1 eta^(-2) regular scales between m and M/2. Lemma 5.4 therefore bounds the switching-weight fluctuation by C/sqrt(number of scales)<=c eta. Equations (5.8)--(5.9), together with the just-proved crossing estimates, give a probability kernel delta_(x,y)(u), supported on vectors of regular endpoints u_i in Ann(m,M), for which

\[
\sum_{\mathbf u}\delta_{\mathbf x,\mathbf y}(\mathbf u)=1,
\]
\[
\left|
\mathbb P^{\mathbf{xy}}(E\cap H)
-\sum_{\mathbf u}\delta_{\mathbf x,\mathbf y}(\mathbf u)
       \mathbb P^{\mathbf{xu}}(E)
       \mathbb P^{\mathbf{uy}}(H)
\right|\le\eta.
\tag{PA15}
\]

The remaining s-t currents on each side are sourceless, as in the published identity. The bound includes E=Omega or H=Omega. Increasing C_1 absorbs the finitely many error terms. Write N_0(n,eta) for this explicit N; then

\[
N_0(n,\eta)
\le[C\Lambda^3\eta^{-1}(n+1)]^{D_0}
       \exp(C\eta^{-2})
\tag{PA16}
\]

with fixed D_0 (for example a sufficiently enlarged version of 243).

### 3.3 Two nested kernels give mixing for arbitrary remote sources

First apply (PA15) with inner radius n and H=Omega. If y and y' both belong to regular scales and lie outside B_(N_0(n,eta)), regular-scale property P2 makes the two kernel weights differ in total variation by at most C M/N<=eta. The allowed A_y(p) sets are then the complete intermediate annuli. It follows that

\[
|\mathbb P^{\mathbf{xy}}(E)-
  \mathbb P^{\mathbf{xy'}}(E)|\le3\eta
\tag{PA17}
\]

for these regular remote endpoints. Property P2 is an unconditional published regular-scale property, so this comparison also permits y or y' outside the marginal window. No global power-law estimate is inserted here.

Let n'=N_0(n,eta), and use a second kernel (PA15) with inner radius n' and outer radius N'=N_0(n',eta). Its intermediate endpoints u are regular and lie beyond n'. Thus every P^(xu)(E) differs by at most 3 eta from a common value a, obtained by choosing any fixed vector of regular endpoints beyond n'. Such endpoints exist by Theorem 5.3. For arbitrary y outside B_(N'), (PA15) consequently gives

\[
\begin{aligned}
\mathbb P^{\mathbf{xy}}(E\cap H)
 &=a\sum_{\mathbf u}\delta_{\mathbf x,\mathbf y}(\mathbf u)
                   \mathbb P^{\mathbf{uy}}(H)+O(\eta),\\
\mathbb P^{\mathbf{xy}}(H)
 &=\sum_{\mathbf u}\delta_{\mathbf x,\mathbf y}(\mathbf u)
                   \mathbb P^{\mathbf{uy}}(H)+O(\eta),\\
\mathbb P^{\mathbf{xy}}(E)&=a+O(\eta).
\end{aligned}
\tag{PA18}
\]

The errors have universal constants because all probabilities lie in [0,1]. Subtraction proves (PA9) after setting eta to a fixed small multiple of epsilon. Composing the two estimates (PA16) preserves the form (PA8), with a larger fixed D. The assumption 2F<=S supplies the window for both kernels. This argument sums the outer H-marginals rather than asserting a pointwise comparison between them. It therefore needs no unproved exterior-source transport estimate.

## 4. Explicit annulus counts within the window

We now quantify the local construction and counting already written in CP Sections 3--5. For an integer r>=2 use its scales

\[
n=r^3,\quad m=r^9,\quad M=r^{18},\quad
N=r^{54},\quad R=r^{162}.
\tag{PA19}
\]

Suppose R<=S/4 and two remote sources x,z satisfy 2R<|x|,|z|<=S/2. Then their distances from the origin and every distance to an annulus point used below are inside the window. Under P^(0x,0z,empty,empty), let I(r,R) be the event that each doubled current has a unique annular crossing cluster and the two clusters intersect.

For the middle-annulus intersection count Z of CP8, the finite-window correlation ratios are between c Lambda^(-2) and C Lambda^2. Consequently its first and second moments obey

\[
\mathbb EZ\ge c\Lambda^{-6}\log(M/m),\qquad
\mathbb EZ^2\le C\Lambda^8\log(M/m)\log(2+M).
\tag{PA20}
\]

The squared first moment divided by the second is at least c Lambda^(-20), because M=m^2. The four localization failure events in CP12 have total probability at most C Lambda^4/r, including both doubled currents. Thus there are fixed c,C such that

\[
\mathbb P(I(r,r^{162}))\ge\rho,
\qquad \rho=c\Lambda^{-20},
\qquad r\ge r_*:=\lceil C\Lambda^{24}\rceil.
\tag{PA21}
\]

Increase C or decrease c so that rho<=1/4. These are explicit uniform estimates for endpoints in the indicated finite window, not for arbitrary distant endpoints based on (PA6).

Put q=1-rho/2. Start with r_1>=max(r_*,2), R_1=r_1^162. At step j>=2 set

\[
\varepsilon_j=(\rho/2)q^{j-1},\qquad
r_j\ge\max\{F_\Lambda(R_{j-1}+1,\varepsilon_j)+2,
                 2R_{j-1}+1\},\qquad R_j=r_j^{162},
\tag{PA22}
\]

using the smallest integer that satisfies the displayed bound. Provided R_K<=S/100, every mixing invocation is within its window. The annuli have the same half-open endpoint convention as CP13 and CP23. Equation (PA9), followed by the CP14 induction, gives

\[
\mathbb P\left(\bigcap_{j\in J}I_j^c\right)\le q^{|J|}.
\tag{PA23}
\]

The source-removal inequality and the deterministic annular-counting lemma then apply exactly as in CP17--CP24. Take delta=c_1 rho^2 with sufficiently small fixed c_1. The binary-entropy bound H(delta)+(1-delta)log q<=-c rho implies a many-annulus error at most C exp(-c rho K). The large-intersection threshold contributes at most exp(-c delta K). Thus the combined tree coefficient is at most

\[
\epsilon_K\le C\exp(-c\rho^2K).
\tag{PA24}
\]

Choose

\[
K=\lceil C\Lambda^{40}\log(2+\Lambda)\rceil
\tag{PA25}
\]

with C large enough that epsilon_K<=c_2 Lambda^(-10), where c_2 may be any preassigned fixed positive constant.

For clarity, the enormous spatial growth still has an explicit bound. From (PA8) and (PA22), a_j=log(R_j+e) satisfies

\[
a_j\le D_1 a_{j-1}+C\varepsilon_j^{-2}
                         +C\log(\Lambda/\varepsilon_j).
\]

Since epsilon_j^(-2)<=C rho^(-2)exp(C rho K) and rho K<=C Lambda^20 log(2+Lambda), iteration for K steps gives

\[
\boxed{
R_K\le\exp\!\left\{\exp\!left[
 C\Lambda^{40}\log(2+\Lambda)\right]\right\}.
}
\tag{PA26}
\]

All constants in this estimate are fixed. The exponential in epsilon^(-2) in (PA8) and the iteration in j are both accounted for; no qualitative mixing modulus is hidden in (PA26).

## 5. Root truncation and a finite-window fourth-cumulant upper bound

Take four external sites in B_(3r), with every pair at distance greater than ell=4R_K, and assume 3r<=S/100. In the two doubled-current representation, use the root set B_(S/10).

For a root u in this set, at least one endpoint from each paired source lies at distance greater than 2R_K from u. All distances used in the local annulus calculation are at most S: the external points lie in B_(3r), roots lie in B_(S/10), and annulus radii are at most R_K. Hence (PA21)--(PA24) apply after translation and relabeling.

If the intersection set T contains a root outside B_(S/10), its probability is bounded by the expected number of such roots. If T is contained in B_(S/10), the small-intersection counting argument selects a root within that same set. For large T use the ordinary first moment, as in CP24. Switching therefore gives the finite-window version

\[
\begin{aligned}
|U_4(x_1,x_2,x_3,x_4)|
\le {}&C\epsilon_K\sum_{u\in B_{S/10}}\prod_{i=1}^4G(u-x_i)\\
 &+C\sum_{u\notin B_{S/10}}\prod_{i=1}^4G(u-x_i).
\end{aligned}
\tag{PA27}
\]

The full intersection set is almost surely finite: (PA7) makes the four-leg root sum finite, since its tail is bounded by a constant times sum |u|^(-4) in d=3. This pays the counting lemma's finiteness assumption without extending (PA6) beyond S.

For sources supported in B_(3r), summing the two diagrams gives

\[
\sum_{u\in B_{S/10}}
 \left(\sum_{x\in B_{3r}}G(u-x)\right)^4
\le C\Lambda^4 r^9,
\]
\[
\sum_{u\notin B_{S/10}}
 \left(\sum_{x\in B_{3r}}G(u-x)\right)^4
\le C\frac{r^{12}}S.
\tag{PA28}
\]

For the first estimate split at |u|=6r and use (PA6); the inner sums are at most C Lambda r^(3/2) near the source support and C Lambda r^3 |u|^(-3/2) farther away. For the second, (PA7) gives C r^3/|u|, and the fourth-power tail sums to C/S. This is the explicit cost of unrestricted roots.

For tuples containing a pair within ell, use the Lebowitz pairing bound CP29. After multiplication by Lambda^(-2)r^(-9), its complete collision contribution is at most

\[
C\left[(\ell/r)^{3/2}+(\ell/r)^3\right].
\tag{PA29}
\]

Indeed the matching that contains the close pair costs at most C Lambda^2 r^(15/2)ell^(3/2), and each crossed matching at most C Lambda^2 r^6 ell^3. Repeated sites are included. These estimates use correlations only up to 6r<=S.

## 6. The adaptive source and the contradiction

Fix one smooth bump psi, with 0<=psi<=1, equal to one on B_2 and supported in B_3. Given L and r set

\[
w=L^{-3/4}r^{-9/4},\qquad
X=w\sum_x\psi(x/r)\sigma_x.
\tag{PA30}
\]

Assume r<=S, so that the choice (PA5), with c_0 small enough, ensures w>=h. For u<=1 convexity gives P(wu)<=uP(w)<=Lw^(4/3)u; for u>=1, (PA4) gives P(wu)<=Lw^(4/3)u^(4/3). The arbitrary-source comparison therefore yields

\[
\log\mathbb Ee^{tX}\le K_0 |t|^{4/3}\quad(|t|\ge1),
\qquad \mathbb EX^2\le C,
\tag{PA31}
\]

with constants independent of h,L,r. There is no upper cutoff on |t|, because (PA4) holds for every s>=h. Small values of t psi(x/r) are covered by the convexity estimate, not by extrapolating (PA4) below h.

The lower half of (PA6) and the positive plateau of psi imply

\[
v:=\mathbb EX^2\ge cL^{-3/2}\Lambda^{-1}
\ge c\Lambda^{-2}.
\tag{PA32}
\]

The finite-mesh Lee--Yang lower inequality, optimized against (PA31) as in PL22--PL24, gives

\[
\boxed{-\kappa_4(X)\ge c v^4\ge c\Lambda^{-8}.}
\tag{PA33}
\]

This step uses source strengths of order v^(-3/2) or larger; their availability has just been paid. The source normalizer in (PA30) was chosen adaptively for this argument and is not asserted to coincide with the eventual field normalizer of the original goal.

On the other hand, w^4=L^(-3)r^(-9) is a fixed constant times Lambda^(-2)r^(-9). Equations (PA27)--(PA29) give

\[
-\kappa_4(X)
\le C\left[
\Lambda^2\epsilon_K
+(\ell/r)^{3/2}+(\ell/r)^3
+\Lambda^{-2}\frac{r^3}{S}\right].
\tag{PA34}
\]

Choose the constant in (PA25) so that its first term is at most one quarter of (PA33). Next take an integer

\[
r=\lceil C_2\Lambda^6\ell\rceil,
\qquad S\ge C_3\Lambda^6 r^3,
\tag{PA35}
\]

with fixed C_2,C_3 sufficiently large. The collision and root-tail terms are then also smaller than the lower bound. The conditions R_K<=S/100, 3r<=S/100, and every finite-window mixing cutoff follow automatically by increasing C_3. This contradicts (PA33).

Consequently (PA4) cannot hold if its available window (PA5) exceeds the threshold in (PA35). Combining (PA26) and (PA35), that threshold is bounded above by

\[
\boxed{
\exp\!\left\{\exp\!\left[
C\Lambda^{40}\log(2+\Lambda)\right]\right\}.
}
\tag{PA36}
\]

This is a finite-window exclusion. Its proof does not assume a power-law estimate outside the window, a rate for critical FK one-arm decay, or a global marginal current theorem.

## 7. Consequences for the actual running pressure amplitude

For each small h set L=max{2,A_*(h)}. Then (PA4) holds by definition. The elementary pressure bound P(s)<=s gives A_*(h)<=h^(-1/3), so L<=h^(-1/3) for all sufficiently small h. The window in (PA5) consequently satisfies

\[
S\ge c h^{-1/3}.
\tag{PA37}
\]

It must lie below the exclusion threshold (PA36). Taking two logarithms, and using Lambda=C_0 L^(3/2), gives

\[
\log\log(1/h)
\le C L^{60}\log(2+L).
\tag{PA38}
\]

In particular L tends to infinity, so eventually L=A_*(h). This proves (PA2). The deliberately weaker bound (PA3) follows from L^60 log(2+L)<=C L^64. A sharper inversion of (PA38) would retain the logarithm dividing log log(1/h), but that optimization is not needed here.

Two concrete interpretations are useful.

1. At every sufficiently large exact endpoint record A(h_L)=A_*(h_L)=L,

   \[
   h_L\ge\exp\{-\exp[C L^{60}\log(2+L)]\}.
   \tag{PA39}
   \]

   Thus a given amplitude level cannot persist to arbitrarily larger pressure lengths. This is a restriction on how late the level can be reached, not a positive-density assertion about records.

2. For any fixed gamma<1/64, no constants C,h_0 can satisfy

   \[
   P(h)\le C h^{4/3}[\log\log(1/h)]^\gamma
   \quad(0<h<h_0)
   \tag{PA40}
   \]

   after reducing h_0 so that the logarithms are positive. For gamma>=0 the proposed right-hand amplitude is increasing as h decreases, so it also bounds A_*(h), up to a fixed contribution from s>=h_0; this contradicts (PA3). For negative gamma even bounded amplitude would follow. The result leaves logarithmic and many faster slowly varying corrections open, and supplies no strict change of pressure exponent.

There is also a direct normalization consequence. Fix a sufficiently small a_0>0 and write b(a)=P^(-1)(a^3). The change of variables r=P(s)^(1/3) gives the exact identity

\[
\inf_{a\le r\le a_0}\frac{b(r)}{r^{9/4}}
=\left[\sup_{b(a)\le s\le b(a_0)}A(s)\right]^{-3/4}
=A_*(b(a))^{-3/4}
\quad\text{for all sufficiently small }a.
\tag{PA47}
\]

The last equality holds eventually because A_* tends to infinity by (PA3), whereas sup_(s>=b(a_0)) A(s)<=b(a_0)^(-1/3) is finite. The pressure bounds P(h)<=h and P(h)>=c h^(4/3) imply a^3<=b(a)<=C a^(9/4), hence log log(1/b(a))=log log(1/a)+O(1). Applying (PA3) in (PA47) yields

\[
\boxed{
\inf_{a\le r\le a_0}\frac{b(r)}{r^{9/4}}
\le C[\log\log(1/a)]^{-3/256}
\quad\text{for every sufficiently small }a.
}
\tag{PA48}
\]

This is a quantitative running-minimum version of CP35. It does not assert that b(a)/a^(9/4) obeys this bound at each individual mesh or tends to zero pointwise.

## 8. What variance normalization does and does not supply

There is a direct actual construction of nonzero subsequential fields that avoids pressure-scale noncollapse. Fix the same bump psi and define

\[
V_R=\operatorname{Var}\!\left(\sum_x\psi(x/R)\sigma_x\right),\qquad
\widehat\Phi_R(f)=V_R^{-1/2}\sum_x f(x/R)\sigma_x.
\tag{PA41}
\]

MMS and elementary box geometry give

\[
cR^3\chi_R\le V_R\le CR^3\chi_R,
\qquad \chi_{\lambda R}\le C_\lambda\chi_R
\tag{PA42}
\]

for fixed lambda>=1. For a Schwartz function f, partition the lattice into boxes of side comparable to R. If a_z is the supremum of |f| on the corresponding physical box, the L2 triangle inequality and (PA42) show

\[
\mathbb E\widehat\Phi_R(f)^2
\le C\left(\sum_{z\in\mathbb Z^3}a_z\right)^2
\le C p(f)^2,
\tag{PA43}
\]

where p is one fixed Schwartz seminorm with weight exponent greater than three. Gaussian moment domination for positive Ising sums, and absolute values of the coefficients for signed f, bound the 2k-th moment by (2k-1)!! times the right-hand variance bound to the k-th power. Thus the same nuclear-space tightness and moment-passage argument used in pressure-tangent applies. Every sequence R tending to infinity has a subsequence with an all-moment limit in tempered distributions; every such limit has variance one on psi.

A nonzero covariance between disjoint supports can be ensured by choosing R=2^k along the actual regular scales of Panis Theorem 5.3. Its property P3 and MMS give

\[
c\chi_R\le\chi_{2R}-\chi_R\le CR^3g(R),
\tag{PA44}
\]

and property P1 gives g(2R)>=c g(R). Choose two fixed positive smooth bumps supported in small disjoint boxes centered at 0 and e_1. Their support differences have l1 distance at most 2R after rescaling. Their normalized covariance is therefore at least

\[
\frac{cR^6g(2R)}{V_R}\ge c>0.
\tag{PA45}
\]

There are arbitrarily large regular scales by the published theorem. Tightness and all-moment passage now give an actual nonzero limit with nonzero covariance between these disjoint supports. No pure-power normalizer, uniqueness, or non-Gaussianity has been inferred from this construction.

At the pressure endpoint records, dividing PL24 by the squared variance gives only

\[
-\kappa_4\!\left(\frac{X_{h_L}}{\sqrt{v_{h_L}}}\right)
\ge c v_{h_L}^2\ge cL^{-6}.
\tag{PA46}
\]

The lower bound still tends to zero. The new amplitude exclusion does not reverse that conclusion. Its payoff is a quantitative restriction on the slow endpoint regime, obtained by an adaptive mesoscopic contradiction, rather than a uniform standardized nonlinear floor. A mechanism that pays the remaining pressure/variance mismatch or forces a uniform connected-fourth defect is still required for a non-Gaussian tangent and for the original goal.
