# Uniform local thermal modulus and the infinite exterior

This note advances the vacuum-compensator calculation of
[native-vacuum-compensator.md](native-vacuum-compensator.md). It proves that its
compact block-and-stem obstruction survives the required fixed-scale infinite
free exhaustion. The argument does not estimate the probability of these
records and does not improve the scale of the native mass lower tail. The companion
[native-source-attenuation.md](native-source-attenuation.md) makes the existing
tail scale uniform in each separated source pair.

The new input is a local thermal modulus uniform over arbitrary subgraphs of
the nearest-neighbor lattice. It avoids integrating a bubble bound all the way
to the critical point. Such a direct integral is not controlled by the existing
susceptibility estimate: its available upper contains a term proportional to
\(s^{-1}\) near zero.

## 1. A local modulus uniform in deleted domains

Write \(G_c(x,y)=G_c(y-x)\) for the original infinite-volume critical free
correlation, and \(q(k)=G_c(ke_1)\). Set
\[
 \mathcal B_c(T)=\sum_{|z|_\infty\le T}G_c(z)^2.
 \tag{IT1}
\]
Let \(D\) be any finite subgraph of \(\mathbb Z^3\), not necessarily induced or
connected. Every present edge has the same coupling \(\beta\); all absent edges
have zero coupling. Vertices can be retained as isolated vertices. For a fixed
nearest-neighbor pair \(p,q\), whether or not its edge is present, put
\(G_{D,\beta}(p,q)=\langle\sigma_p\sigma_q\rangle_{D,\beta}^{\rm free}\).

There is a model constant \(C\) such that for every integer \(T\ge3\) and
\(\beta_c/2\le\beta\le\beta_c\),
\[
 0\le G_{D,\beta_c}(p,q)-G_{D,\beta}(p,q)
 \le C\left[
       T^2q(T-1)^2+(\beta_c-\beta)\mathcal B_c(T+2)
       \right].
 \tag{IT2}
\]
The same bound holds for the infinite free limit on any fixed infinite
subgraph. In particular, its constant is independent of the number, location,
or shape of deleted edges.

To prove the estimate, translate \(p\) to the origin and let
\(Q=Q_T(p)\). Remove the edges of \(D\) crossing between \(Q\) and its complement,
and call its inner graph \(D_Q\). Interpolate those crossing couplings from zero
to \(\beta_c\). The zero-field Lebowitz inequality, including coincident
indices, gives on each intermediate nonnegative-coupling graph
\[
 \operatorname{Cov}(\sigma_p\sigma_q,\sigma_x\sigma_y)
 \le G(p,x)G(q,y)+G(p,y)G(q,x).
 \tag{IT3}
\]
GKS bounds the correlations on the right by the original \(G_c\). Each endpoint
of a crossing edge is at sup-norm distance at least \(T-1\) from each of \(p,q\).
The MMS bound by \(q\), its axial monotonicity, and the \(O(T^2)\) crossing-edge
count therefore imply
\[
 0\le G_{D,\beta_c}(p,q)-G_{D_Q,\beta_c}(p,q)
       \le CT^2q(T-1)^2.
 \tag{IT4}
\]
This is an interpolation in a deterministic graph. No random-domain
reflection-positivity assertion is used.

Within the finite graph \(D_Q\), differentiate with respect to its common
coupling. Equation (IT3) and GKS give
\[
 \frac{d}{d\beta}G_{D_Q,\beta}(p,q)
 \le\sum_{\{x,y\}\in E(D_Q)}
       [G_c(p,x)G_c(q,y)+G_c(p,y)G_c(q,x)]
 \le C\mathcal B_c(T+2).
 \tag{IT5}
\]
For the last bound use \(2ab\le a^2+b^2\), degree at most six, and translation
invariance of \(G_c\). The on-site terms are included. Integrating (IT5), then
using \(G_{D_Q,\beta}(p,q)\le G_{D,\beta}(p,q)\), proves (IT2). For an infinite
subgraph first apply the same estimate to each finite free exhaustion and pass
to the limit at the two fixed temperatures. Every bound is uniform in the
outer graph. No limit uniform in a growing \(T\) is required.

For the actual attenuation parameter
\[
 t_s=e^{-s}t_c,\qquad t_c=\tanh\beta_c,\qquad
 \beta(s)=\operatorname{arctanh}t_s,
 \tag{IT6}
\]
one has \(0\le\beta_c-\beta(u)\le Cu\) for small \(u\). Thus (IT2) holds with
\(Cu\) replacing \(\beta_c-\beta\).

## 2. Exact factorization across the boundary of a finite record

Fix a finite vertex set \(S\) and a finite free outer graph \(H\) containing it
and its incident edges. Write \(N=|S|\), \(b=|\partial_E S|\), and let
\(Z_D^{\rm ev}(s)\) be the even-subgraph partition function on \(D\) at edge
parameter \(t_s\). Define the finite insertion ratio
\[
 A_{H,S}(s)=\frac{Z_H^{\rm ev}(s)}{Z_{H\setminus S}^{\rm ev}(s)}.
 \tag{IT7}
\]
Order the \(b\) crossing edges as \(f_1,\ldots,f_b\). Let \(D_0=H\) and
\(D_j=D_{j-1}\setminus f_j\), retaining vertices. Expanding over the parity of
the single edge \(f_j=\{p_j,q_j\}\) gives exactly
\[
 \frac{Z_{D_{j-1}}^{\rm ev}(s)}{Z_{D_j}^{\rm ev}(s)}
   =1+t_sG_{D_j,\beta(s)}(p_j,q_j).
 \tag{IT8}
\]
After all crossing edges are removed, the two pieces are disjoint. Hence
\[
 A_{H,S}(s)=Z_{H[S]}^{\rm ev}(s)
   \prod_{j=1}^{b}
       [1+t_sG_{D_j,\beta(s)}(p_j,q_j)].
 \tag{IT9}
\]
There are only finitely many factors at fixed \(S\). Each factor has a finite
positive limit under \(H\uparrow\mathbb Z^3\) by ordinary free-state GKS
exhaustion on the fixed graph with \(f_1,\ldots,f_j\) removed. Thus
\(A_{H,S}(s)\) has a finite positive limit \(A_{\infty,S}(s)\), and the true
infinite-exterior compensator is well-defined by
\[
 C_u^{\infty}(S)
 =\log A_{\infty,S}(0)-\log A_{\infty,S}(u)
 =\lim_{H\uparrow\mathbb Z^3} C_{H,u}(S).
 \tag{IT10}
\]
This construction never divides two separately infinite vacuum partition
functions. Equation (IT9) also shows that the resulting value is independent
of the chosen crossing-edge order.

The internal factor has a useful coefficient. On any finite graph, the
vacuum odd occupation of a present edge at parameter \(t\) is
\[
 p_D^{\rm ev}(e)=\frac{t[G_{D,\beta}(e)-t]}{1-t^2}
                 \le\frac{t}{1+t}\le\frac{t_c}{1+t_c}=:p_*.
 \tag{IT11}
\]
Consequently
\[
 \log\frac{Z_{H[S]}^{\rm ev}(0)}{Z_{H[S]}^{\rm ev}(u)}
 =\int_0^u E_{H[S],s}^{\rm ev}|\eta|\,ds
 \le up_*|E(H[S])|\le3p_*uN.
 \tag{IT12}
\]
For every crossing factor, use \(\log(1+x)-\log(1+y)\le x-y\) for
\(x\ge y\ge0\), \(t_c-t_u\le t_cu\), and (IT2):
\[
\begin{aligned}
 0&\le
 \log\frac{1+t_cG_{D_j,\beta_c}(f_j)}
               {1+t_uG_{D_j,\beta(u)}(f_j)}\\
 &\le C\left[u+T^2q(T-1)^2+u\mathcal B_c(T+2)\right].
\end{aligned}
 \tag{IT13}
\]
Summing yields, uniformly in the outer graph and therefore in its infinite
free limit,
\[
 \boxed{\quad
 0\le C_u^{\infty}(S)
 \le3p_*uN+
 Cb\left[u+T^2q(T-1)^2+u\mathcal B_c(T+2)\right].
 \quad}
 \tag{IT14}
\]
The term multiplied by \(b\) is the full crossing-factor contribution, so it
already includes the response of the entire surviving exterior. It is not a
truncation of that exterior. The temporary radius \(T\) occurs only in the
proof of the uniform local modulus.

## 3. The obstruction persists in the actual infinite free law

Assume the bounded-height SQ subsequence used in the earlier obstruction:
\(h_R\asymp R^{-3/2}\), where here \(h_R\) is the SQ axial height, not NMT's
Gaussian quantity \(\lambda_R/R^2\). Its inherited past envelope, on every
fixed smaller margin, is
\[
 q(k)\le C h_R\left(\frac{R+1}{k+1}\right)^{3/2}.
 \tag{IT15}
\]
Take \(T=\lfloor\kappa R\rfloor\) with a fixed small \(\kappa>0\) fitting that
margin. Then
\[
 T^2q(T-1)^2\le C R^{-1},\qquad
 \mathcal B_c(T+2)\le C\log(2+R).
 \tag{IT16}
\]
The second estimate follows by the three-dimensional shell count and the
square of (IT15), including the bounded diagonal contribution.

Choose an even integer \(\ell\asymp\alpha\sqrt R\), with fixed \(\alpha>0\),
and let \(S_R\) be the full cube of side \(\ell\) together with two disjoint
straight thin stems of total length \(O(R)\). Their outer endpoints \(a,c\)
are separated by \(\asymp R\), in the same fixed SQ source sector. As in the
earlier finite-box construction, a serpentine Hamiltonian path through each
slice, reversed on alternate slices and joined at matching corners, has
endpoints on opposite exterior faces. Join these endpoints to the two stems.
Declare precisely this one simple \(a\)-to-\(c\) path to be the odd record
\(\xi_R\). Then
\[
 N_R=|S_R|\asymp\alpha^3R^{3/2},\qquad
 M_R=|\xi_R|=N_R-1,\qquad
 |\partial_E S_R|\le C(\ell^2+R)=O_\alpha(R).
 \tag{IT17}
\]
All other odd edges incident to \(S_R\) are absent. This is an admissible
complete native record, not a replacement of the native component by an
arbitrary path. In a finite free outer graph its probability under the
original \(ac\) sourced parity law equals
\[
 Q_{H,c}^{ac}(S_R,\xi_R)
 =\frac{t_c^{M_R}}{G_{H,c}(a,c)A_{H,S_R}(0)}.
 \tag{IT18}
\]
For fixed \(R\), (IT9) gives
\(A_{H,S_R}(0)\le Z_{S_R}^{\rm ev}(0)(1+t_c)^b<\infty\), uniformly in \(H\),
and \(G_{H,c}(a,c)\le1\). Hence (IT18) has a positive lower bound depending on
the fixed record. Passing to the original complete-record free exhaustion
gives a positive-probability record in the actual infinite law. No lower
bound uniform in \(R\) is asserted.

Now set \(u_R=Lh_R\log R\) for a fixed \(L>0\). The crossing contribution in
(IT14), with (IT16) and (IT17), is at most
\[
 C_\alpha R\,[R^{-1}+u_R\log(2+R)]
 \le C_\alpha+C_{\alpha,L}R^{-1/2}(\log R)^2=O_{\alpha,L}(1).
 \tag{IT19}
\]
The two-dimensional critical comparison gives
\(t_c\le\sqrt2-1\), so
\[
 3p_*\le 3\frac{\sqrt2-1}{\sqrt2}<1.
 \tag{IT20}
\]
Thus the effective exponent in the **true infinite exterior** satisfies
\[
\begin{aligned}
 u_RM_R-C_{u_R}^{\infty}(S_R)
 &\ge (1-3p_*)u_RN_R-u_R-O_{\alpha,L}(1)\\
 &\ge c_{\alpha,L}\log R-O_{\alpha,L}(1)
       \longrightarrow\infty.
\end{aligned}
 \tag{IT21}
\]
For any prescribed small positive mass threshold \(\varepsilon/h_R\), choose
the fixed cube prefactor \(\alpha\) sufficiently small. Since the SQ heights
\(R^{3/2}h_R\) are bounded and the stems contribute only \(O(R)\), this ensures
\(N_R\le\varepsilon/h_R\) for all sufficiently large selected \(R\), while
(IT21) still holds with a smaller positive coefficient.

The order of limits is explicit: first fix \(R,S_R,u_R,T\) and take the finite
free outer graph to infinity using (IT9)–(IT10), (IT14), and (IT18); only then
let the SQ scales tend to infinity. Enlarging the free exterior therefore
does not repair the uniform recordwise compensation target. The earlier
bound showing that compact records of this density are atypical in the
separated source law remains relevant. This result neither supplies an
annealed obstruction nor controls the conditional mean or effective-exponent
tail on the actual small-mass event.

On an unbounded bounded-height SQ subsequence one can sharpen (IT19) to
\(o(1)\). Indeed, fix \(k\) and take a selected \(R\) beyond it in (IT15).
The uniform bounded height gives
\(q(k)\le C(1+k)^{-3/2}\) for every \(k\). Thus
\(\mathcal B_c(T)\le C\log(2+T)\) for every \(T\), without an SQ-margin
restriction. Taking \(T=\lceil1/u\rceil\) in (IT2) gives the uniform local
modulus
\[
 \sup_D[G_{D,\beta_c}(p,q)-G_{D,\beta(u)}(p,q)]
       \le Cu\log(2/u).
 \tag{IT21a}
\]
The same crossing-factor proof therefore yields, for every finite \(S\),
\[
 C_u^{\infty}(S)\le3p_*u|S|
       +C|\partial_E S|\,u\log(2/u).
 \tag{IT21b}
\]
For (IT17) this exterior term is
\(O_{\alpha,L}(R^{-1/2}(\log R)^2)=o(1)\). The direct finite-margin proof
above is retained because it already settles the finite- versus
infinite-exterior distinction using only the tested scale's data.

More generally, let \(d_0=1-3p_*>0\), let \(C_0\) be the constant multiplying
the boundary term in (IT21b), and fix
\(0<\eta\le d_0/(4C_0)\). For every actual complete native record with
distinct marks, connectedness gives \(|\xi|\ge |S|-1\). At fixed
\(L,b_0>0\), suppose
\[
 |S|\ge b_0/h_R,\qquad
 |\partial_E S|\le\eta\,|S|/\log R.
 \tag{IT21c}
\]
Since \(h_R\asymp R^{-3/2}\), one has
\(\log(2/u_R)\le2\log R\) for all sufficiently large selected \(R\).
Equations (IT21b)–(IT21c) imply
\[
\begin{aligned}
 u_R|\xi|-C_{u_R}^{\infty}(S)
 &\ge u_R[d_0|S|-1-C_0|\partial_E S|\log(2/u_R)]\\
 &\ge\tfrac12d_0u_R|S|-u_R
 \ge\tfrac12d_0Lb_0\log R-u_R.
\end{aligned}
 \tag{IT21d}
\]
Thus the obstruction holds for every sufficiently small-boundary actual
record in a target mass band, regardless of its detailed shape or the number
of additional odd cycles. An upper mass bound \(|S|\le b_1/h_R\) can be
imposed to keep the event in the small-record test; it is not needed for the
displayed deterministic inequality. No probability estimate for this class
is claimed by (IT21d).


## Source

The fixed handoff and predecessor are at cache commit
`c3f98ecdc7c8d8f1f8ff120f3a071af3ae135024`. The SQ inputs and single-native-arm
scope are those used in [ope-current.md, (59)–(65)](ope-current.md). The exact
native attenuation identity is NMT18 as quoted in the predecessor. Its
original `ising-model` ref `4883f0d3` returned a connector 404 in this session;
the directly read upstream version is
[`36e3c9e22d37d20ee714ba5ce6797b92056a3e5d`](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/native-mass-lower-tail-and-short-range-energy.md),
blob `5ad7e458f64370f09736db1a2f332cbbea56b368`.
Equations (IT2), (IT14), and (IT21) are derived above; no unpublished
near-critical exponent or assumed Coulomb amplitude is used.
