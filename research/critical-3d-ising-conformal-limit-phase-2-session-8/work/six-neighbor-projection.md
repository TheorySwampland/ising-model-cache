# A vanishing higher-color correction for the actual six-neighbor record

**Date:** 2026-10-28, America/Los_Angeles. Eighth exploration batch.
**Base revision:** d544628bd040d602f735c20fbd9ace3ccf9d4d3a.
**Status:** author derivations; no independent audit, numerical
certification, or literature-priority claim.

## 1. Result and model boundary

Fix a sufficiently large finite \(g\), and work at the actual critical
quartic parameter \(\beta=\beta_c(g)\). Let \(\mu_g\) be the free
physical law and \(\nu_g\) its own sign marginal. The complete sign
interaction and every higher-order observable remainder are retained.

The six-neighbor record isolated in session 7 is
\[
 N_x=\sum_{y\sim x}s_y,\qquad
 R_x=\mathfrak r(N_x),\qquad
 \mathfrak r(n)=
 \begin{cases}
  \operatorname{sign}n,& |n|=2\text{ or }6,\\
  0,& |n|=0\text{ or }4 .
 \end{cases}
 \tag{SN1}
\]
Its scalar projection remains unproved. This note removes a nontrivial
part of it with a quantitative bound under the actual law.

Condition on the amplitudes and the annealed FK clusters. Their
independent fair colors give an orthogonal expansion
\[
 R_x=A_x+H_x^{(3)}+H_x^{(5)},
 \tag{SN2}
\]
where \(A_x\) is linear in the cluster colors, and the other terms have
color degrees three and five. These degrees count **distinct FK
clusters**, not the Walsh degree in the six individual neighboring
spins. The distinction is essential: a degree-three spin monomial can
have a first-color component.

We prove, on the actual joint quartic/FK space,
\[
 \begin{aligned}
 |\mathbb E[H_x^{(3)}H_y^{(3)}]|
       &\leq C_g(1+|x-y|_\infty)^{-3},\\
 |\mathbb E[H_x^{(5)}H_y^{(5)}]|
       &\leq C_g(1+|x-y|_\infty)^{-5},\\
 \mathbb E[H_x^{(3)}H_y^{(5)}]
       &=\mathbb E[(H_x^{(3)}+H_x^{(5)})s_y]=0 .
 \end{aligned}
 \tag{SN3}
\]
For a fixed smooth compactly supported nonnegative source
\(w_R(x)=f(x/R)\), let \(V_R=\nu_g(S_{w_R}^2)\). Consequently
\[
 \boxed{
 \frac{\|R_{w_R}-A_{w_R}\|_2^2}{V_R}
 \leq C_{g,f}\frac{\log(2+R)}{\chi_{\rm eff}(w_R)}
 \leq C_{g,f}R^{-4/3}\log(2+R),\qquad
 \chi_{\rm eff}(w_R)=\frac{V_R}{\|w_R\|_2^2}.}
 \tag{SN4}
\]
The correction can also be realized as a bounded odd record of the
actual signs alone. It is nonzero microscopically, has zero covariance
with every spin, and its smeared field vanishes at the rate in SN4.
No bound on its summed worst-case coordinate oscillations is asserted.

The new ingredient is a product upper bound for connections carried
by **distinct annealed FK clusters**. It follows from a complete-cluster
exploration with its radial boundary penalties kept in the conditional
law. This is not a BK inequality for arbitrary disjoint increasing
events, and it does not identify a raw physical-current path
complement with a sourceless current.

## 2. Inputs used without redoing their proofs

The following are inherited results at the stated repository base.

1. [Actual quartic current projection](quartic-current-projection.md),
   QCP18, compares the actual sign and physical two-point functions:
   \[
    0\leq G_s(x,y):=\nu_g(s_xs_y)
       \leq C_gG_\phi(x,y)
       \leq \frac{C_g'}{1+|x-y|_\infty}.
    \tag{SN5}
   \]
   Its finite-free-volume comparison is uniform in the volume.
   The last inequality is the physical infrared bound.
   QCP19--QCP23 identify the actual annealed FK law; Proposition 6
   proves that its critical infinite-volume clusters are all finite.
2. [Block projection closure](block-projection-closure.md), PC9,
   gives
   \[
    \chi_{\rm eff}(w_R)\geq c_{g,f}R^{4/3}
    \tag{SN6}
   \]
   for nonzero nonnegative smooth Schwartz sources. This was obtained
   from the physical quartic susceptibility inequality before
   transferring to signs.
3. [Nonlinear observable correctors](https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/nonlinear-observable-correctors.md)
   (NC), NC18--NC19, gives the exact second-order reduction with a
   complete \(O(g^{-3})\) remainder. NC27 supplies the six-spin Walsh
   identity, and NC31--NC32 supply its first-color coefficient bounds.
   The file was fetched at this base; its blob remained
   fbf12327f860228702e3c9934538dd976c86a9e5.
4. The actual-sign association comparison and moment bound in
   [quartic transfer](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/quartic-transfer.md)
   and [observable projection energy](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/observable-projection-energy.md)
   give
   \[
    \|R_w\|_p\leq3\|S_{|w|}\|_p,\qquad
    \|S_w\|_p\leq C_g\sqrt p\,\sqrt{\nu_g(S_w^2)}
       \quad(w\geq0,\ p\geq2).
    \tag{SN7}
   \]

For the finite-volume comparison below, the primary amplitude input is
the absolute-value FKG inequality:
[Gunaratnam--Panagiotis--Panis--Severo, Proposition B.2](https://arxiv.org/html/2211.00319v2).
It applies at free zero field. The cluster coloring is the finite
[Edwards--Sokal coupling](https://doi.org/10.1103/PhysRevD.38.2009).
All new conditional-law and product bounds are derived below.

## 3. The exact law after revealing a whole FK cluster

### 3.1 A stable class of radial penalties

Start on a finite free graph \(D\), with nonnegative nearest-neighbor
couplings, and let \(\rho_g^+\) be the normalized positive-amplitude
single-site law. Write
\[
 t_{uv}(r)=\beta r_ur_v,\qquad r_x>0.
 \]
For any vector \(h=(h_x)_{x\in D}\geq0\), define an auxiliary
amplitude/bond law
\[
 \begin{split}
 \mathbb Q_{D,h}(dr,d\omega)
 \ \propto\ {}&
  e^{-\sum_{x\in D}h_xr_x}
  \prod_{x\in D}\rho_g^+(dr_x)\,
  2^{k_D(\omega)}\\
 &\times\prod_{uv\in E_D}
       e^{-t_{uv}(r)}
       \bigl(e^{2t_{uv}(r)}-1\bigr)^{\omega_{uv}} .
 \end{split}
 \tag{SN8}
\]
The actual free annealed FK law is \(\mathbb Q_{D,0}\).
The auxiliary \(h\) is a penalty on amplitudes, not a magnetic
field on signed physical spins.

Given \(r\), the bonds have the ordinary \(q=2\) FK law with
\(p_{uv}=1-e^{-2t_{uv}(r)}\). Given \(r,\omega\), the cluster
colors are independent fair signs. Summing bonds first gives the
amplitude density
\[
 \pi_{D,h}(dr)\ \propto\
 e^{-h\cdot r} Z_D^{\rm I}(r)\prod_{x\in D}\rho_g^+(dr_x),
 \qquad
 Z_D^{\rm I}(r)=\sum_{s\in\{-1,1\}^D}
                  e^{\sum_{uv\in E_D}\beta r_ur_vs_us_v}.
 \tag{SN9}
\]
Changing the normalization of \(Z_D^{\rm I}\) by \(2^{-|D|}\)
has no effect on any conditional law here.

Reveal a whole open cluster \(C\) in \(\omega\), its internal bond
configuration, and all \(r_x\), \(x\in C\). All edges from \(C\)
to \(D\setminus C\) are then known to be closed. Their factors in
SN8 are
\[
 \prod_{\substack{x\in C,\ y\in D\setminus C\\x\sim y}}
      e^{-\beta r_xr_y}.
 \]
The conditional law of the unrevealed amplitudes and bonds is
**exactly**
\[
 \boxed{
 \mathbb Q_{D\setminus C,h'},\qquad
 h'_y=h_y+\beta\sum_{\substack{x\in C\\x\sim y}}r_x
       \quad(y\in D\setminus C).}
 \tag{SN10}
\]
The factor for the revealed connected component is constant under this
conditioning. In particular there is no remaining wiring between
vertices of the complement. The class SN8 is stable under any finite
sequence of complete-cluster revelations, and all its new penalties
remain nonnegative.

### 3.2 Radial penalties suppress connection events after annealing

Let \(F\) be a bounded increasing bond function on \(D\), and set
\[
 F_D(r)=\mathbb E_{\rm FK,D,r}F.
 \]
Ordinary finite FK monotonicity in the edge parameters makes \(F_D\)
increasing in every amplitude. This also follows from its conditional
edge probabilities: for an edge of parameter \(p\), the probabilities
are \(p\) and \(p/[p+2(1-p)]\), depending on the outside connection.

The unpenalized amplitude law \(\pi_{D,0}\) is associated. To check
explicitly why the usual absolute-value FKG input applies, put
\[
 B_i(s,r)=\sum_{j\sim i}\beta r_js_is_j.
 \]
For \(i\ne j\), differentiating the finite Ising partition function
gives
\[
 \partial_{r_i}\partial_{r_j}\log Z_D^{\rm I}(r)
 =\beta\mathbf1_{\{i\sim j\}}\langle s_is_j\rangle_{D,r}
       +\operatorname{Cov}_{D,r}(B_i,B_j)\geq0.
 \tag{SN11}
\]
Both terms are nonnegative by finite ferromagnetic Ising GKS. The
single-site factors have no mixed derivatives. Thus the radial
density has the FKG lattice condition; this is also the free
zero-field instance of GPPS Proposition B.2.

The function \(e^{-h\cdot r}\) is decreasing. Applying radial
association to \(F_D\) and its negative therefore yields
\[
 \boxed{
 \mathbb Q_{D,h}(F)
 =\frac{\pi_{D,0}(F_D e^{-h\cdot r})}
        {\pi_{D,0}(e^{-h\cdot r})}
 \leq\pi_{D,0}(F_D)
 =\mathbb Q_{D,0}(F).}
 \tag{SN12}
\]
This proves suppression for the **annealed** law. Merely conditioning
on amplitudes and invoking a fixed-coupling FK inequality would not
prove SN12.

### 3.3 Free-domain enlargement also survives annealing

For \(D\subseteq\Lambda\), the amplitude marginal on \(D\) under
\(\pi_{\Lambda,0}\), relative to \(\pi_{D,0}\), is proportional to
\[
 \Xi(r_D)=
 \int \frac{Z_\Lambda^{\rm I}(r_D,r_{\Lambda\setminus D})}
              {Z_D^{\rm I}(r_D)}
       \prod_{z\in\Lambda\setminus D}\rho_g^+(dr_z).
 \tag{SN13}
\]
For fixed exterior amplitudes, the ratio inside this integral is
increasing in \(r_D\). Indeed, its logarithmic derivative at \(i\in D\)
is
\[
 \begin{split}
 &\sum_{\substack{j\sim i\\j\in D}}\beta r_j
   \bigl(\langle s_is_j\rangle_{\Lambda,r}
               -\langle s_is_j\rangle_{D,r_D}\bigr)\\
 &\hspace{15mm}
 +\sum_{\substack{j\sim i\\j\in\Lambda\setminus D}}
       \beta r_j\langle s_is_j\rangle_{\Lambda,r}\geq0.
 \end{split}
 \tag{SN14}
\]
Finite Ising GKS gives both the nonnegative added correlations and
their monotonicity under adding ferromagnetic edges and vertices.
Integration preserves increasingness of \(\Xi\). Radial association,
using bounded increasing truncations of \(\Xi\) and then monotone
convergence, shows that \(\pi_{\Lambda,0}|_D\) stochastically
dominates \(\pi_{D,0}\).

For fixed amplitudes the full FK law also dominates the free FK
restriction to \(D\). Combining these two comparisons proves
\[
 \mathbb Q_{D,0}(F)\leq\mathbb Q_{\Lambda,0}(F)
 \tag{SN15}
\]
for bounded increasing bond functions supported in \(D\).
In particular, for \(a,b\in D\), SN12 and domain enlargement give
\[
 \boxed{
 \mathbb Q_{D,h}(a\leftrightarrow b)
 \leq \mathbb Q_{\Lambda,0}(a\leftrightarrow b)
 =G_{s,\Lambda}(a,b).}
 \tag{SN16}
\]
The connection on the right may use the whole graph \(\Lambda\).
These inequalities require no uniform upper bound on the amplitudes
or on the nonnegative penalties.

## 4. Distinct-cluster connections and the infinite-volume passage

**Proposition.** Fix pairs \((a_i,b_i)\), \(i=1,\ldots,k\), in a
finite free graph \(\Lambda\). Then
\[
 \boxed{
 \mathbb Q_{\Lambda,0}
 \bigl(a_i\leftrightarrow b_i\text{ for all }i,\
       C(a_1),\ldots,C(a_k)\text{ distinct}\bigr)
 \leq\prod_{i=1}^kG_{s,\Lambda}(a_i,b_i).}
 \tag{SN17}
\]
Here distinct means distinct entire open clusters, a stronger
requirement than disjoint witnessing paths.

**Proof.** Prove simultaneously the same upper bound for
\(\mathbb Q_{D,h}\), every \(D\subseteq\Lambda\) containing the
endpoints, and every \(h\geq0\), retaining the right side from the
fixed ambient free law. The case \(k=1\) is SN16. For the inductive
step reveal \(C(a_1)\), its amplitudes, and its internal bonds.
The event is impossible unless \(b_1\in C(a_1)\) and every endpoint
of the remaining pairs is outside this cluster. On the latter
event SN10 leaves another law in the same penalized class.
Induction bounds its remaining distinct connections by
\(\prod_{i=2}^kG_{s,\Lambda}(a_i,b_i)\), independently of the
revelation. SN16 bounds the probability of \(a_1\leftrightarrow b_1\).
This proves SN17. \(\square\)

This proof does not incorrectly treat the event of distinct clusters
as increasing. Only the one-connection probability in SN16 uses
stochastic domination; the entire distinctness condition is retained
in the sequential exploration.

To pass to the actual critical free state, first use SN15 on increasing
bond cylinder events. Their free-volume limits agree with the
annealed FK law obtained from \(\mu_g\) and independent edge uniforms,
as identified in QCP19--QCP23. QCP Proposition 6 gives absence of
infinite clusters in that law.

For a fixed finite endpoint set, the probability that any of its
clusters exits a box \(B_L\) therefore tends to zero as \(L\to\infty\).
The corresponding finite-free-volume probabilities are bounded by
the infinite-volume probability: reaching the boundary is an
increasing event determined before the first exit, so SN15 applies.
On the complementary event the complete cluster partition of the
endpoints is determined inside \(B_L\). Thus the finite-volume
partitions converge, not just the individual bonds. Apply this
argument first at fixed \(L\) and then send \(L\to\infty\). It proves
the infinite-volume form of SN17:
\[
 \mathbb Q_g
 \bigl(a_i\leftrightarrow b_i\ \forall i,\
       C(a_i)\text{ distinct}\bigr)
 \leq\prod_iG_s(a_i,b_i).
 \tag{SN18}
\]
It also pays the independent fair coloring of every finite collection
of complete clusters in the limiting joint law. All later color
projections and their local partition formulas use this limit.
No incipient-cluster uniqueness theorem is assumed.

## 5. The explicit first-color projection

Let \(\mathcal C_x\) be the set of FK clusters meeting the six
neighbors of \(x\), and write \(\varepsilon_C\) for their colors.
After conditioning on \(r,\omega\), expand
\[
 R_x=\sum_{\substack{I\subseteq\mathcal C_x\\|I|\ {\rm odd}}}
          \widehat R_x(I)\prod_{C\in I}\varepsilon_C,\qquad
 \widehat R_x(I)=
   \mathbb E_\varepsilon\left[
       R_x\prod_{C\in I}\varepsilon_C\mid r,\omega\right].
 \tag{SN19}
\]
Since at most six clusters occur, the degrees are one, three and
five. Every coefficient has absolute value at most one. Define
\[
 A_x=\sum_{C\in\mathcal C_x}a_x(C)\varepsilon_C,\qquad
 a_x(C)=\widehat R_x(\{C\}),\qquad
 H_x^{(k)}=
   \sum_{\substack{I\subseteq\mathcal C_x\\|I|=k}}
       \widehat R_x(I)\prod_{C\in I}\varepsilon_C.
 \tag{SN20}
\]
This gives SN2 exactly.

The coefficient \(a_x(C)\) has a finite explicit formula. If \(C\)
contains \(k\) of the six neighbors, and the remaining neighbors
have cluster multiplicities \(\lambda_1,\ldots,\lambda_m\), then
\[
 a_x(C)=2^{-m}\sum_{\epsilon\in\{-1,1\}^m}
       \mathfrak r\left(k+\sum_{\ell=1}^m\lambda_\ell\epsilon_\ell\right).
 \tag{SN21}
\]
The finite enumeration NC32 proves
\[
 0\leq a_x(C)\leq\tfrac12|C\cap\{y:y\sim x\}|,\qquad
 \sum_Ca_x(C)\leq3.
 \tag{SN22}
\]
Hence \(|A_x|\leq3\) and \(|H_x^{(3)}+H_x^{(5)}|\leq4\).
The coefficients depend on the actual cluster partition of the
neighbors, rather than only on the sign configuration in that
neighborhood.

Orthogonality of distinct color characters gives, at once,
\[
 \mathbb E[H_x^{(k)}s_y]=0,\qquad
 \mathbb E[H_x^{(k)}A_y]=0,\qquad
 \mathbb E[H_x^{(3)}H_y^{(5)}]=0 .
 \tag{SN23}
\]
These identities hold after averaging amplitudes and bonds.

## 6. The higher-color covariance is quantitatively small

For \(k=3\) or \(5\), conditional color orthogonality gives
\[
 \mathbb E_\varepsilon[
       H_x^{(k)}H_y^{(k)}\mid r,\omega]
 =\sum_{\substack{I\subseteq\mathcal C_x\cap\mathcal C_y\\|I|=k}}
        \widehat R_x(I)\widehat R_y(I).
 \tag{SN24}
\]
The absolute value is bounded by the number of \(k\)-subsets of
clusters meeting both neighbor sets.

For each such subset choose one neighbor of \(x\) and one neighbor
of \(y\) in each of its clusters. These are \(k\) connections
carried by distinct clusters. Summing over all choices and applying
SN18 bounds the expectation of the number in SN24 by
\[
 \sum_{\substack{A\subseteq\{u:u\sim x\},\
                 B\subseteq\{v:v\sim y\}\\|A|=|B|=k}}
       \ \sum_{\pi:A\longrightarrow B\ {\rm bijective}}
              \prod_{u\in A}G_s(u,\pi(u)).
 \tag{SN25}
\]
There are at most \(\binom6k^2k!\) summands. For
\(|x-y|_\infty\geq4\), SN5 bounds each factor by
\(C_g/(1+|x-y|_\infty)\). At bounded distances, conditional
Parseval and Cauchy--Schwarz bound the covariance by one.
Therefore
\[
 |\mathbb E[H_x^{(k)}H_y^{(k)}]|
       \leq C_g(1+|x-y|_\infty)^{-k}.
 \tag{SN26}
\]
Together with SN23 this proves SN3.

Let \(w\) be supported in a box of diameter at most \(CR\), with
arbitrary real coefficients. Summing the absolutely bounded
covariance kernel and using the \(\ell^2\) convolution inequality
gives
\[
 \begin{aligned}
 \|(H^{(3)})_w\|_2^2
       &\leq C_g\log(2+R)\|w\|_2^2,\\
 \|(H^{(5)})_w\|_2^2
       &\leq C_g\|w\|_2^2,\\
 \|H_w\|_2^2
       &=\|(H^{(3)})_w\|_2^2+\|(H^{(5)})_w\|_2^2
         \leq C_g\log(2+R)\|w\|_2^2,
       \qquad H=H^{(3)}+H^{(5)} .
 \end{aligned}
 \tag{SN27}
\]
The logarithm is the three-dimensional sum of
\((1+|z|)^{-3}\); the degree-five kernel is summable. No strict
anomalous-dimension bound is used. Dividing by \(V_R\) and applying
SN6 proves SN4.

The same bound holds for \(w_R=f(\cdot/R)\) with fixed Schwartz
\(f\). One can bound its absolute discrete autocorrelation by
\(C_{f,M}R^3(1+|z|/R)^{-M}\), split at \(|z|=R\), and sum
SN26. The outer sum then contributes \(O(R^3)\), while the inner
sum contributes \(O(R^3\log R)\).

## 7. A genuine correction on the actual sign space

The preceding calculation used the joint FK space. It gives an
actual-sign record by conditional expectation:
\[
 \mathcal T R_x=\mathbb E[A_x\mid s],\qquad
 h_x=R_x-\mathcal T R_x=\mathbb E[H_x\mid s].
 \tag{SN28}
\]
These are bounded, translation-covariant, odd measurable functions
of the actual signs; \(|h_x|\leq4\). Conditional Jensen gives, for
every finitely supported real \(w\),
\[
 \boxed{
 \|h_w\|_2^2\leq\|H_w\|_2^2,\qquad
 \nu_g(h_xs_y)=0\quad\text{for every }x,y.}
 \tag{SN29}
\]
Thus \(R\) and \(\mathcal T R\) have the same critical smeared field
up to the quantitative vanishing error SN4, on the original sign
probability space. The record \(h\) is not claimed to have finite
summed coordinate oscillation. Whole-cluster information is part
of its definition. Nor does SN29 claim a pointwise covariance
decay for \(h_x,h_y\); its source-variance bound follows by
conditional contraction.

The correction is nontrivial. With positive probability all six
neighbors of the origin are isolated FK clusters. On that event
NC27 gives
\[
 A_0=\frac3{16}T_{1,0},\qquad
 H_0=-\frac1{16}T_{3,0}+\frac3{16}T_{5,0},\qquad
 \mathbb E_\varepsilon[H_0^2\mid r,\omega]=\frac{37}{128}.
 \tag{SN30}
\]
Here the six colors are independent, and the last value is
\(\binom63/16^2+9\binom65/16^2\).

There is an explicit positive probability bound if desired. Let
\(S_g\) be the uniform physical second-moment bound QCP7--QCP8,
and choose \(L_g^2=50S_g\). The six neighbors and the endpoints
of their incident edges use 25 vertices. A union bound gives
probability at least \(1/2\) that their amplitudes are at most
\(L_g\). Given the physical spins, the 36 incident FK edges are
independently closed with probability at least
\(e^{-2\beta_gL_g^2}\) each. Consequently
\[
 p_g:=\mathbb Q_g(\text{all six neighbors isolated})
       \geq\tfrac12e^{-72\beta_gL_g^2}>0 .
 \tag{SN31}
\]
Since \(R_0\) is sign-measurable and \(H_0\) is orthogonal to
\(A_0\),
\[
 \nu_g(R_0h_0)=\mathbb E[R_0H_0]
       =\mathbb E[H_0^2]\geq\frac{37}{128}p_g>0.
 \tag{SN32}
\]
In particular \(h_0\) itself is nonzero. The construction removes
an actual microscopic part of the six-neighbor observable; it is
not just a restatement of its optimal scalar coefficient.

For interpretation, let \(J\) embed sign observables in the joint
space and let \(P_1\) be the conditional first-color orthogonal
projection. Then
\[
 \mathcal T=J^*P_1J,\qquad 0\leq\mathcal T\leq I,\qquad
 \mathcal T s_x=s_x .
 \tag{SN33}
\]
This is a positive self-adjoint contraction in the Hilbert-space
sense. No Markov-kernel or positivity-preserving assertion about
\(\mathcal T\) is needed. The correction is \(h=(I-\mathcal T)R\).

## 8. The determinant reduction and what survives

For a nonnegative finite source write
\[
 V_w=\nu_g(S_w^2),\qquad
 r_w=\frac{\nu_g(R_wS_w)}{V_w},\qquad
 \mathscr D_w^R=\frac{\nu_g[(R_w-r_wS_w)^2]}{V_w}.
 \tag{SN34}
\]
SN23 makes \(r_w\) exactly the response coefficient of \(A_w\)
and of \((\mathcal T R)_w\), too. Orthogonality gives
\[
 \boxed{
 \mathscr D_w^R
 =\frac{\mathbb E[(A_w-r_wS_w)^2]}{V_w}
      +\frac{\mathbb E[H_w^2]}{V_w}.}
 \tag{SN35}
\]
The second term is now bounded by
\(C_g\log(2+R)/\chi_{\rm eff}(w)\) for the sources in SN27.
This is a proved vanishing portion of NC51's determinant.
The first term is not yet bounded by a quantity tending to zero.

It has a useful precise geometric meaning. Put
\[
 M_C(w)=\sum_{x\in C}w_x,\qquad
 a_C(w)=\sum_xw_xa_x(C).
 \]
Then
\[
 \frac{\mathbb E[(A_w-r_wS_w)^2]}{V_w}
  =\frac{\mathbb E\sum_C
          [a_C(w)-r_wM_C(w)]^2}
         {\mathbb E\sum_C M_C(w)^2}.
 \tag{SN36}
\]
Thus the remaining issue is the variation of the local geometric
marks along clusters that contribute to the magnetic variance.
Independent coloring does not make those marks constant. A common
limit of \(r_w\), independent of the source shape, also remains
unproved. The positive response already proved in NC lies entirely
in this surviving first-color part.

On the sign space, define \(\mathscr D_w^{\mathcal T R}\) using
the same \(r_w\). Conditional expectation in SN28 gives the
additional exact identity
\[
 \mathscr D_w^R-\mathscr D_w^{\mathcal T R}
   =\frac{2\mathbb E[H_w^2]-\nu_g(h_w^2)}{V_w}
   \in\left[
       \frac{\mathbb E[H_w^2]}{V_w},
       \frac{2\mathbb E[H_w^2]}{V_w}\right].
 \tag{SN37}
\]
Indeed \(\nu_g(R_wh_w)=\mathbb E[H_w^2]\),
\(\nu_g(S_wh_w)=0\), and
\(\nu_g(h_w^2)\leq\mathbb E[H_w^2]\).
The correction improves the finite-source scalar error and changes
its normalized determinant by at most the proved vanishing bound.
It does not eliminate the remaining term in SN36.

## 9. Moment and finite-source consequences

The correction has more than a second-moment interpretation. For
\(w\geq0\), SN22 gives, conditionally on the FK partition,
\[
 0\leq a_C(w)
    \leq \frac12\sum_{z\in C}(\operatorname{Adj}w)_z.
 \]
Increasing any nonnegative coefficient of an independent fair-sign
sum increases every convex moment. Hence, after averaging the
partition and using translation invariance,
\[
 \|A_w\|_p
   \leq\tfrac12\|S_{\operatorname{Adj}w}\|_p
   \leq3\|S_w\|_p,\qquad
 \|H_w\|_p\leq6\|S_w\|_p,\qquad p\geq1.
 \tag{SN38}
\]
The first coefficient comparison follows one coordinate at a time
from convexity and symmetry; it is not an FKG assertion about the
nonmonotone record \(R\). Conditional Jensen gives the same bounds
for \(\mathcal T R\) and \(h\).

Together with SN7, these bounds give uniform moments of every order
at magnetic normalization. Interpolating with SN4 proves
\[
 \frac{\|h_{w_R}\|_p}{\sqrt{V_R}}\longrightarrow0,\qquad
 \frac{\|H_{w_R}\|_p}{\sqrt{V_R}}\longrightarrow0
 \quad\text{for every fixed finite }p .
 \tag{SN39}
\]
For example, for \(p>2\), interpolation with the \(2p\) moment
gives a bound \(C_{g,p,f}\delta_R^{1/(p-1)}\), where
\[
 \delta_R=C_{g,f}
      \sqrt{\log(2+R)/\chi_{\rm eff}(w_R)}.
 \]
Finite collections of sources follow by linear combinations and
the same estimates.

There is also direct equivalence of bounded real source tilts on
the actual sign space. Put
\[
 X_R=R_{w_R}/\sqrt{V_R},\qquad
 Y_R=(\mathcal T R)_{w_R}/\sqrt{V_R}.
 \]
They are centered and have uniform sub-Gaussian moment bounds by
SN7 and SN38. For every fixed \(T<\infty\),
\[
 \begin{split}
 \sup_{|t|\leq T}
  |\log\nu_g(e^{tX_R})-\log\nu_g(e^{tY_R})|
       &\leq C_{g,f,T}\delta_R,\\
 \sup_{|t|\leq T}
   D_{\rm sym}\left(
     \frac{e^{tX_R}\nu_g}{\nu_g(e^{tX_R})},
     \frac{e^{tY_R}\nu_g}{\nu_g(e^{tY_R})}\right)
       &\leq C_{g,f,T}\delta_R .
 \end{split}
 \tag{SN40}
\]
To verify the first bound, integrate the exponential along the
segment between \(X_R,Y_R\), then use Cauchy--Schwarz with
\(\|X_R-Y_R\|_2\leq\delta_R\) and the uniform exponential moments.
Both partition functions are at least one by centering and Jensen.
For the second, symmetric relative entropy is
\[
 t\left(\mathbb E_{tX_R}[X_R-Y_R]
              -\mathbb E_{tY_R}[X_R-Y_R]\right).
 \]
Each tilted expectation is bounded by the same
Cauchy--Schwarz estimate. Thus the new correction is negligible
for finite nonlinear source experiments as well.

## 10. The full conditional mean and the remaining scalar task

With \(v=(8g)^{-1}\), the inherited exact NC18--NC19 identity is
\[
 m_x=z_{g,\beta}^{(2)}s_x-a_{g,\beta}(\mathsf Ls)_x
       +b_{g,\beta}(\mathsf L^2s)_x
       -d_\beta v^2R_x-c_\beta v^2B_x(s_x-q_x)
       +e_x^{(3)},\qquad
 \mathcal A(e_0^{(3)})\leq C_Iv^3 .
 \tag{SN41}
\]
All coefficients and \(B_x\) are the exact ones in NC. The
conditional mean \(q_x\) belongs to the complete actual sign law.
Replacing \(R\) by \(\mathcal T R\) changes the normalized source
in SN41 by at most
\[
 d_\beta v^2\delta_R\longrightarrow0
 \quad\text{at this fixed }g .
 \tag{SN42}
\]
The spatial Laplacians and heatbath contact have their previously
paid vanishing costs. The full \(e^{(3)}\) is still present, with
an \(O(g^{-3})\) relative bound that does not tend to zero merely
because \(R\to\infty\).

Thus two separate tasks remain: scalar matching of the random
first-color marks in SN36, and control of the complete higher
hardening orders. The determinant's higher-color part is now
removed with an actual-law rate, but no scalar matching theorem
for the remaining part has been proved.

This route uses averaged cluster geometry and an explicit
conditional-color projection. It does not supply convergence of
the supremum-over-boundaries oscillation certificate in OP, and
does not claim that the new correction is an image of the
single-site heatbath generator. Those stronger norms are not
needed for SN4, SN29, or SN40.

## 11. Provenance and verification boundary

The new steps are the annealed radial-penalty comparison
SN10--SN16, its distinct-cluster product bound SN17--SN18, and
the resulting covariance and source estimates for the actual
record in SN1. The six-sign identity and positive first-color
coefficients are credited to NC; the pointwise two-point
comparison and absence of infinite FK clusters are credited
to QCP; the \(R^{4/3}\) susceptibility improvement is credited
to PC.

The root guide and the complete unit ENTRY were reread for this
batch. Only this note was written. All finite identities and
infinite-volume passages used by the new argument are displayed
above. No finite-volume numerical calculation is substituted
for a critical limit, and no uniqueness of an incipient law or
continuum field is asserted.
