# A signed test of the joint thermal mechanism

This is a stopping record for the signed question at cache commit
`99dad51`, [native-joint-thermal.md, JT5](native-joint-thermal.md).
It does not improve an absolute modulus or add a local cycle credit.
The corrected Ursell proof yields an explicit positive representation
for the four-spin thermal derivative, but no paying comparison with the
Wick and repeated-star costs. A proposed GHS reduction also fails under
the actual independent vacuum measure; its common-spin repair has a
quantitatively negligible original-law weight.

Keep the actual retained record \(T\subseteq S\), event \(E_R=A_R^*\),
critical source prior, and base law \(Q=\widehat Q_{v_R}\) of SP14.
All vacuum expressions below use the same full free exterior and
the prescribed interval \(\tau_R\le s\le u_R\), where

\[
 u_R=Lh_R\log R,\qquad
 \tau_R=u_R/(\log R)^3,\qquad
 v_R=u_R/(\log R)^4.
\]

## What a favorable thermal sign requires

Use the finite-strength star interpolation of JT2–JT5. Its disjoint
edge sets have couplings \(\alpha\beta\), \(\gamma\beta\), and
\(\beta\) elsewhere. For every background in that interpolation,

\[
 \partial_\beta\!\left[\beta^2
      \operatorname{Cov}(\sigma_e,\sigma_f)\right]
 =2\beta\operatorname{Cov}(\sigma_e,\sigma_f)
   +\beta^2\sum_g a_g
                 \kappa_3(\sigma_e,\sigma_f,\sigma_g),
 \qquad 0\le a_g\le1.
 \tag{JS1}
\]

The covariance term is nonnegative. The repeated-star derivative
\(\partial_\beta\mathcal A\) is nonnegative too. Since cooling
decreases \(\beta\), positive whole-set synergy requires a sufficiently
negative sum of the three-energy terms to dominate both costs.

The exact labeled-slot expansion from JT7b is

\[
 \kappa_3=U_6-\mathcal B+\mathcal T,
 \qquad
 \mathcal B=\sum_{12\ {\rm cross\ pairs}}G_{ij}(-U_4)\ge0.
 \tag{JS2}
\]

Thus the six-point sign \(U_6\ge0\) has the adverse direction for
this particular lower-bound problem. The four-point contribution must
exceed \(U_6+\mathcal T\), and then also pay the two costs in JS1.
The proved \(\mathcal B\le3\mathcal T\) gives the two-sided modulus
but not this excess. Monotonicity of every signed Ursell function does
not compare these three different orders quantitatively.

## Extracting the positive representation in the corrected proof

Work first in a finite free graph \(H\) with arbitrary nonnegative
couplings \(J\), exactly as needed for a deletion interpolation. Let

\[
 F_H(x)=-\log\langle e^{i\sum_zx_z\sigma_z}\rangle_H,
 \qquad H_{uv}(x)=\partial_{J_{uv}}F_H(x).
\]

For \(D=H\setminus U\), let \(w_U^{pq}\ge0\) be the weights in
Lemma 1 of the corrected CJN proof. Here \(F_D\) depends only on fields
at retained vertices: every derivative involving a removed site is
zero. The notation \(G_D,U_{4,D}\) below uses that convention.
With spin partition functions,

\[
 w_U^{pq}
 =2^{1+|U|}\frac{Z_D(J)^2}{Z_H(J)^2}
   \sum_{\substack{\partial n=\{p\}\triangle\{q\}\\
                   (U,\operatorname{supp}n)\ {\rm connected}}}
                  \prod_{e\subset U}\frac{(2J_e)^{n_e}}{n_e!},
 \qquad \sum_{U\supset\{p,q\}}w_U^{pq}=G_H(p,q).
 \tag{JS3}
\]

The exact identities (8) and (15) in that proof give

\[
 \partial_{x_w}H_{uv}(x)
  =\sum_{U\supset\{u,w\}}w_U^{uw}
       \partial_{x_v}F_D(x)e^{2(F_H(x)-F_D(x))}
   +(u\leftrightarrow v).
 \tag{JS4}
\]

Differentiate JS4 in three labeled field slots \(a,b,c\) and put
\(x=0\). Odd field derivatives vanish. The result is the following
positive formula, including repeated slots:

\[
\begin{aligned}
 \partial_{J_{uv}}[-U_{4,H}(w,a,b,c)]
 ={}&\sum_{U\supset\{u,w\}}w_U^{uw}
 \bigl\{-U_{4,D}(v,a,b,c)\\
 &\quad+2G_D(v,a)[G_H(b,c)-G_D(b,c)]\\
 &\quad+2G_D(v,b)[G_H(a,c)-G_D(a,c)]\\
 &\quad+2G_D(v,c)[G_H(a,b)-G_D(a,b)]\bigr\}
 +(u\leftrightarrow v).
\end{aligned}
 \tag{JS5}
\]

Every summand is nonnegative by the four-spin sign and GKS. This
also verifies directly why the thermal derivative in JT5 has the
correct nonnegative sign. It exposes the magnitude that the sign
theorem does not supply: correlations remaining outside the auxiliary
cluster multiplied by correlations actually lost through that cluster,
plus a four-spin deficit in its complement.

The weights in JS3 are auxiliary two-copy cluster weights; they are
not the sourced native record probabilities. Their normalizing factor
is \(Z_D^2/Z_H^2\), and the internal current has parameter \(2J\).
In particular, for a coupling \(J_e\) on an edge entirely outside \(U\),

\[
 \partial_{J_e}\log w_U^{pq}
     =2[G_D(e)-G_H(e)]\le0
 \tag{JS6}
\]

whenever the weight is positive. Hence even these positive summands
do not have individually increasing cluster weights under the thermal
change. Replacing their law by a native path or using termwise weight
monotonicity would be invalid.

Applying JS5 inside JT5 keeps the original \(Q\)-average intact, but
the established geometric bounds are upper bounds on the native
occupation. They give no lower on the outside correlation, the lost
correlation, or their product in JS5 in the actual interpolation
background. No comparison obtained from this representation shows
\(\Delta\mathcal U>\Delta\mathcal W+\Delta\mathcal A\) by a paying
amount. This is a failed quantitative use of the new representation,
not a claim that its terms vanish in the actual model.

## Why conditioning does not provide the missing GHS sign

There is a precise one-root observation: for bonds \(xa,xb,xc\)
sharing a single vertex \(x\), global spin-flip symmetry allows
conditioning on \(\sigma_x=+1\). Their joint distribution becomes
that of \(\sigma_a,\sigma_b,\sigma_c\) in a ferromagnet with
nonnegative fields on the neighbors of \(x\). GHS then gives a
nonpositive third cumulant. This observation does not control the
full sum in JS1, whose three bonds need not share a root.

For an entire retained set, conditioning on
\(\eta=\sigma_T\) gives the exterior field

\[
 h_y(\eta)=\sum_{x\in T:\,x\sim y}J_{xy}\eta_x.
 \tag{JS7}
\]

These fields can have both signs. Moreover, averaging conditional
cumulants is not the unconditional cumulant. For any three observables,
writing \(m_i=E[X_i\mid\eta]\), the exact formula is

\[
\begin{aligned}
 \kappa_3(X_1,X_2,X_3)
 ={}&E[\kappa_3(X_1,X_2,X_3\mid\eta)]
       +\kappa_3(m_1,m_2,m_3)\\
 &+\sum_{\rm cyc}
       \operatorname{Cov}\bigl(m_1,
                    \operatorname{Cov}(X_2,X_3\mid\eta)\bigr).
\end{aligned}
 \tag{JS8}
\]

The last two terms have no supplied favorable sign. Even on a common-sign
pattern, the differentiated bond in JS1 can lie entirely outside
\(T\); its energy is then a two-spin product, so the three-spin GHS
inequality does not automatically sign that conditional cumulant. For one fixed root,
global flip symmetry makes the conditional energy distribution the
same for its two signs. For a whole set there are relative boundary
patterns that cannot be removed by one global flip. Thus GHS at a
selected boundary condition does not give a sign for the original
zero-field vacuum response.

The most direct repair, requiring all spins of \(T\) to have a common
sign, has an explicit cost in the original experiment. Write

\[
 W_T=\{\sigma_x\text{ is constant over }T\},\qquad
 p_{\mathrm{fe}}=(1+e^{-12\beta_c})^{-1}<1.
\]

In every deletion interpolation and every finite or infinite free
volume, the single-site conditional probability of either prescribed
spin value is at most \(p_{\mathrm{fe}}\). Sequential conditioning and the union
over the two signs give

\[
 \nu_{s,\alpha,\gamma}(W_T)\le2p_{\mathrm{fe}}^{|T|}.
 \tag{JS9}
\]

The vacuum spin field here is independent of the original sourced
record. Connectivity of that sourced record does not impose \(W_T\)
on this independent field. If a proposed helpful certificate is
supported on \(W_T\) and is bounded by a fixed multiple of the edge
score \(u_RM_T\le3u_R|T|\), its actual original-prior contribution
satisfies

\[
 E_Q\!\left[\mathbf1_{E_R}
       u_RM_T\,\nu_{s,\alpha,\gamma}(W_T)\right]
 \le6u_R\sup_{n\ge1}np_{\mathrm{fe}}^n=O(u_R)=o(1).
 \tag{JS10}
\]

For the literal event \(A_R^*\), the bound is stronger. Its original
retention rule gives \(|T|>3|S|/4\), while source separation and
connectedness give \(|S|\ge d_0R\). The same fixed event therefore obeys
\[
 E_Q\!\left[\mathbf1_{A_R^*}
       u_RM_T\,\nu_{s,\alpha,\gamma}(W_T)\right]
 \le C_{L,b_0}\log R\,e^{-cR}=o(1).
 \tag{JS11}
\]
This stronger estimate still concerns only the proposed event-supported
certificate. It is not a bound on the unrestricted thermal cumulant.

This is uniform in the frozen native set and in the temperature and
deletion parameters. It does not use a changed source denominator or
a conditional native law. It rules out this direct common-spin event
as the source of an order-one paying certificate. It does not rule out
a different collective sign argument summing all boundary patterns;
JS8 displays the additional terms such an argument would have to
control. Nor does JS10 bound the unrestricted true joint response.

## Putting the tested contribution back into JD17

The geometrical test in
[native-joint-sign-geometry.md](native-joint-sign-geometry.md) does
remove one actual JT5 term: an induced forest, ordered parent before
child, has \(\Delta\mathcal A=0\) exactly. Its JG4--JG6 then evaluate
the whole complete-native forest class under the actual source-trail
law and give probability \(Ce^{-cR}\). This estimate reuses the
established scan only to compute a probability; it assigns no local
thermal credit.

Independently, [native-joint-sign-weight.md](native-joint-sign-weight.md)
pays the complete direction-word entropy of every native Euler trail
with at most \(M/8\) turns. JW5--JW9 give exponentially vanishing
original-law contributions, including for the full positive
\(\Delta\mathcal U\) before any subtraction. That class includes
three-dimensional sparse induced paths passing the current density
and thin-slab tests. All their placements retain their original
source and exterior weights.

Let \(\mathcal B_R\) be the union of these two tested native classes,
and use a superscript \(\mathrm{rem}\) for expectations additionally
restricted to its complement. These are restrictions of the same
original experiment; they are not conditional probability laws.
The proved estimates imply, for fixed constants \(C,c>0\),
\[
 \begin{aligned}
 &E_Q[\mathbf1_{A_R^*\cap\mathcal B_R}
       (\Delta\mathcal U+\Delta\mathcal W+\Delta\mathcal A)]
   +E_Q[\mathbf1_{A_R^*\cap\mathcal B_R}|Z_R(T)|]
       \le\varepsilon_R,\\
 &\varepsilon_R=C(R+1)^2(\log R)^2e^{-cR}=o(1),
 \qquad
 Z_R(T)=u_RM_T-C_{\tau_R,u_R}(T).
 \end{aligned}
 \tag{JS12}
\]
The individual JD16 terms on \(\mathcal B_R\) satisfy the same bound,
using JW13 and the identical cut-off estimate on the forest class.
In particular
\(\mathcal K_R=\mathcal K_R^{\mathrm{rem}}+O(\varepsilon_R)\).

Write
\[
 \Sigma_R^{\mathrm{rem}}
 =E_Q[\mathbf1_{A_R^*\setminus\mathcal B_R}
       (\Delta\mathcal U-\Delta\mathcal W-\Delta\mathcal A)],
 \qquad
 \Theta=p_0\log(p_0/r_0)-r_0/e.
\]
JT5 and JD16 give the following actual threshold balance:
\[
 \boxed{\begin{aligned}
 \Theta-\mathcal K_R
 &=\Sigma_R^{\mathrm{rem}}
    -\bigl(u_Rm_R^{\mathrm{rem}}
             -c_R^{\mathrm{pt}}n_R^{\mathrm{rem}}-\Theta\bigr)
      +O(\varepsilon_R)\\
 &=\mathfrak H_R^{\mathrm{rem}}
    -\bigl(u_Rm_R^{\mathrm{rem}}
       -c_R^{\mathrm{pt}}n_R^{\mathrm{rem}}
       +\kappa_Re_R^{\mathrm{rem}}
       +\mathfrak R_R^{\mathrm{rem}}-\Theta\bigr)
      +O(\varepsilon_R).
 \end{aligned}}
 \tag{JS13}
\]
This substitutes the **weighted test**, not the positivity of a local
summand, into JD17. A strict SP17 bound requires the right side to be
bounded below by some fixed \(\delta>0\) eventually. The largest
positive contribution supplied by the tested geometric classes is
at most \(\varepsilon_R\). Even granting those classes every favorable
four-point term without charging Wick growth or repeated stars leaves
at least \(\delta-\varepsilon_R\ge\delta/2\) of any such proposed
fixed margin unsupported for all large scales.

The actual sign of the remaining bracket in JS13 has not been
computed. It would be incorrect to label the actual net deficit as
\(\Theta\), as \(\log R\), or as the shared-edge charge alone.
What is known in the alternative \(p_R\ge p_0\), \(r_R\le r_0\)
that SP17 is intended to contradict is
\[
 \begin{aligned}
 \mathcal K_R^{\mathrm{rem}}&\ge\Theta-o(1),\\
 \kappa_Re_R^{\mathrm{rem}}&\ge\rho_c\Theta-o(1),\\
 \mathcal K_R^{\mathrm{rem}}
       &\le u_Rm_R^{\mathrm{rem}}\le3Lb_0\log R.
 \end{aligned}
 \tag{JS14}
\]
The first two inequalities are SP16/JD18 after the tested class has
been paid by JS12. The last uses only the nonnegativity of the full
heat loss. Consequently the still-allowed threshold excess lies in
\[
 -o(1)\le\mathcal K_R^{\mathrm{rem}}-\Theta
       \le3Lb_0\log R-\Theta.
 \tag{JS15}
\]
This is the available signed budget, conditional on that alternative.
It gives no negative margin. The explicitly nonvanishing shared-edge
charge remains in JS13, together with all the terms that may cancel
it; it has not been used as a lower bound for the net deficit.

The only immediately available lower estimates on the remaining
joint surplus are
\(\Sigma_R^{\mathrm{rem}}\ge
 -E_Q[\mathbf1_{A_R^*\setminus\mathcal B_R}
       (\Delta\mathcal W+\Delta\mathcal A)]\)
and
\(\Sigma_R^{\mathrm{rem}}\ge-c_R^{\mathrm{pt}}n_R^{\mathrm{rem}}\).
Neither establishes the lower bound demanded by JS13. Cyclic complete
records can yield forest retained sets after pruning, so their weight
cannot be removed using the complete-forest estimate. High-turn
records also remain outside the independent coding test. The missing
input is a signed comparison on these **actual remaining records**,
including the conditional mixing terms and the changed vacuum law.
No such tool was obtained; this attempt stops here.

## Stopping conclusion and source

The signed lower requested at JT5 has not been obtained. The corrected
CJN representation was tested at its actual coefficients rather than
treated only as a sign theorem. The GHS conditioning test retained the
original independent vacuum and paid the common-spin event exactly.
Neither yields a lower bound on the net joint surplus on \(A_R^*\).
There is no actual-native averaged counterexample to SP17 here, and
no replacement of its same-temperature, same-prior experiment.

All finite-graph identities above apply to every deletion background.
In JS3--JS5 retain the complete finite-volume sum before exhaustion;
no termwise infinite cluster-sum identity is needed. Its limit is
identified through the finite spin-moment derivative on the left.
For each fixed record and \(s\ge\tau_R>0\), free exhaustion is taken
before the scale limit. The bounded-correlation formulas and the
summable subcritical derivative majorant from JT7c–JT9 justify that
passage. JS9 is a uniform finite-energy statement and passes directly
to the infinite free state. No vacuum boundary is imposed at a block
or at the scoring window.

Sources: Camia–Jiang–Newman,
[corrected proof, arXiv:2611.09151v1](https://arxiv.org/abs/2611.09151),
Lemma 1, equations (8), (9), (15), and the last step of Proposition 1,
read in full from the
[author-paper mirror](https://arxiv.cnoctave.top/pdf/2611.09151).
The GHS input is the nonpositive three-spin cumulant at nonnegative
fields, as proved in Lebowitz,
[GHS and other Inequalities, CMP 35 (1974)](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf),
equation (1.8). JS5 and JS9–JS10 are the deductions made in this test.
