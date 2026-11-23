# Full joint deletion in the actual SP17 experiment

The smallest missing estimate is a lower bound on the **signed integrated
joint excess**, on the actual retained records, large enough to pay the
remaining native edge score to the fixed SP17 threshold.

This attempt compares the full hard deletion of one set with the sum of
the full single-vertex responses. It proves two quantitative facts used
in the score below. First, all response measured on edges farther than
\(R\log R\) from the original guard costs
\(O(\log\log R/\sqrt{\log R})\), including the redistribution part.
The vacuum measure itself remains the infinite free measure. Second,
the joint excess has an explicit **negative** shared-edge contribution
\((\rho_c+o(1))u_RE|E(T)|\); the other negative cross-deletion term has
actual mean \(O(\log R)\). The genuinely collective surviving-exterior
response has an \(O(\log R)\) upper bound on its helpful part, but no
lower bound paying those terms and the residual score is obtained.

The calculation does not add a single-point cycle cap or a local cell
certificate. The comparison quantities are the complete responses,
including every external change of the vacuum law.

## The record and the fixed experiment

Use exactly the bounded-height SQ branch and the law of
[SP14](native-sparse-compensator.md):
\[
 h_R\asymp R^{-3/2},\qquad
 u_R=Lh_R\log R,\qquad
 \tau_R=u_R/(\log R)^3,\qquad
 v_R=u_R/(\log R)^4.
 \tag{JD1}
\]
The source marks have the original critical prior
\(\pi_0(a,c)=f(a)g(c)G_c(a,c)/V_c(f,g)\). Given those marks, the
complete native record is sampled at \(\beta(v_R)\), giving
\(\widehat Q_{v_R}\). This law is fixed throughout the integral in
\(s\). The response is evaluated at
\(t_s=t_ce^{-s}\), \(\beta(s)=\operatorname{arctanh}t_s\).

Initially allow any measurable
\[
 E_R\subseteq\{S\subset W_R,\ |S|\le b_0/h_R\},\qquad T\subseteq S.
\]
For literal substitution in SP17, take its existing event
\(E_R=A_R^*\) and its existing retained set \(T\). No new conditioning,
record sampling, or change of source normalization is made. The bounds
also apply to the later retained set in
[MO17](native-marked-occupation.md).

Write \(\mathbb E\) for \(\widehat Q_{v_R}\) expectation,
\(\mathbb E_E Z=\mathbb E[\mathbf1_{E_R}Z]\), and set
\[
 n_R=\mathbb E_E|T|,\quad m_R=\mathbb E_E M_T,\quad
 e_R=\mathbb E_E |E(T)|.
 \tag{JD2}
\]
Here \(E(T)\) is the set of **all** lattice edges with both endpoints in
\(T\), whereas \(M_T\) counts the original retained odd edges.
Consequently \(m_R\le e_R\le3n_R\). All vacuum expectations below are
independent of the native sample once its set \(T\) is specified.

## An occupation representation with a summable exterior

For a present edge \(e=pq\) in a free graph \(D\), its vacuum odd
occupation probability is
\[
 p_s^D(e)=\frac{t_s\bigl(G_{D,s}(p,q)-t_s\bigr)}{1-t_s^2}.
 \tag{JD3}
\]
Put \(p_s^D(e)=0\) for an absent edge. In the homogeneous infinite
lattice let \(\rho_s=p_s^{\mathbb Z^3}(e)\), independent of \(e\), and
define
\[
 d_s(U,e)=\rho_s-p_s^{\mathbb Z^3\setminus U}(e)\ge0.
\]
For \(e\) surviving deletion of \(U\), turn off the finitely many
edges \(F(U)\) incident to \(U\), one at a time. GKS and Lebowitz,
applied to each coupling interpolation, give
\[
 \begin{aligned}
 0\le d_s(U,e)
 \le C\sum_{f=xy\in F(U)}
 \bigl[G_s(p,x)G_s(q,y)+G_s(p,y)G_s(q,x)\bigr].
 \end{aligned}
 \tag{JD4}
\]
The full-lattice \(G_s\) in this inequality is at the **same**
\(s>0\). Constants are uniform for \(s\le u_*\), with fixed small
\(u_*>0\). Couplings on the interpolation graph range between zero
and \(\beta(s)\), so GKS domination applies even after other edges
have been deleted.

The sum of the right side over surviving \(e\) is at most
\(C|U|B_s\). Thus it is summable at every \(s>0\), by TS7. Passing
the finite-volume occupation identity to the limit yields
\[
 D_s^{\mathbb Z^3}(U)=\sum_{e\in E(\mathbb Z^3)}d_s(U,e).
 \tag{JD5}
\]
This is a convergent sum of **differences**, agreeing with the finite
crossing-product definition TS8--TS13. It does not subtract two
separately infinite totals. The same summability justifies all
rearrangements on \([\tau_R,u_R]\).

## Paying the far scoring tail without changing the vacuum

Let the deterministic guard \(W_R\) lie in \(Q_{c_WR}\), after a fixed
translation. For \(a\ge4c_W+4\), call an edge far if it is not entirely
inside \(Q_{aR}\). Every such edge is at distance at least \(c aR\)
from \(W_R\). Define
\[
 D_s^{\rm far}(T)=\sum_{e\text{ far}}d_s(T,e).
\]
The global bounded-height envelope \(G_c(z)\le C(1+|z|)^{-3/2}\)
allows one leg in each product of JD4 to be bounded by
\(C(aR)^{-3/2}\). Summing the other leg over scoring edges costs
at most \(C\chi_s\); the nearest-neighbor multiplicity is bounded.
Since \(|F(T)|\le6|T|\),
\[
 \boxed{\quad
 D_s^{\rm far}(T)\le C|T|(aR)^{-3/2}\chi_s.
 \quad}
 \tag{JD6}
\]
For **any** finite partition \(\mathcal P\) of the same \(T\),
the identical bound holds for
\(\sum_{B\in\mathcal P}D_s^{\rm far}(B)\), because
\(\sum_B|B|=|T|\). It includes the partition into points.

By TS6, \(\chi_s\le Cs^{-1}\log(2/s)\). Hence
\[
 \int_{\tau_R}^{u_R}\chi_s\,ds
 \le C\log(2/\tau_R)\log(u_R/\tau_R)
 \le C_L\log R\log\log R.
\]
On every record in \(E_R\), the mass cutoff and JD1 therefore give
\[
 \begin{aligned}
 &\int_{\tau_R}^{u_R}
   \left[D_s^{\rm far}(T)
      +\sum_{B\in\mathcal P}D_s^{\rm far}(B)\right]ds\\
 &\hspace{12mm}\le C_{L,b_0}a^{-3/2}\log R\log\log R.
 \end{aligned}
 \tag{JD7}
\]
This is a pointwise bound on the cut-off record class, so it applies
directly under \(\widehat Q_{v_R}\), without a new source transfer or
an independence assumption on the blocks.

Choose \(a_R=\log R\), increasing it by a fixed factor if necessary.
Write \(D_s^{\rm near}\) for the sum on the remaining scoring edges.
Then, uniformly over all the above records and partitions,
\[
 \boxed{\quad
 \left|\int_{\tau_R}^{u_R}
 \left[D_s(T)-\sum_BD_s(B)
       -D_s^{\rm near}(T)+\sum_BD_s^{\rm near}(B)\right]ds\right|
 \le\varepsilon_R^{\rm far},\qquad
 \varepsilon_R^{\rm far}
 =C_{L,b_0}\frac{\log\log R}{\sqrt{\log R}}=o(1).
 \quad}
 \tag{JD8}
\]
In particular, replacing \(D_s(T)\) by \(D_s^{\rm near}(T)\) in
SP14 changes its score by a nonnegative amount at most
\(\varepsilon_R^{\rm far}\). **Both** probabilities in each
\(d_s(U,e)\), including for near edges, are still calculated in their
infinite free domains. JD8 is not a free-box approximation. Its use
removes a genuine uncontrolled scoring tail; it does not remove the
infinite exterior's influence on the near-edge probabilities.

## The exact negative contribution in a point comparison

Put \(F(T)=\{e:e\cap T\ne\varnothing\}\). For an edge surviving
deletion of the single point \(x\), set
\[
 \delta_s^x(e)=\rho_s-p_s^{\mathbb Z^3\setminus\{x\}}(e)\ge0.
\]
Define the nonnegative cross-deletion charge and the signed collective
surviving-edge excess by
\[
 \begin{aligned}
 \mathscr R_s(T)
 &=\sum_{e\in F(T)}\ \sum_{\substack{x\in T\\x\notin e}}
                  \delta_s^x(e),\\
 \mathscr H_s(T)
 &=\sum_{e\notin F(T)}
       \left[d_s(T,e)-\sum_{x\in T}\delta_s^x(e)\right].
 \end{aligned}
 \tag{JD9}
\]
The second sum is absolutely convergent by JD4. An edge with one
endpoint in \(T\) contributes \(-\sum_{x\in T\setminus e}\delta_s^x(e)\)
to \(d_s(T,e)-\sum_xd_s(\{x\},e)\). An edge with both endpoints
in \(T\) contributes an additional \(-\rho_s\): its full removal
was counted twice by the two single-point responses. Therefore
\[
 \boxed{\quad
 D_s(T)-\sum_{x\in T}D_s(\{x\})
 =-\rho_s|E(T)|-\mathscr R_s(T)+\mathscr H_s(T).
 \quad}
 \tag{JD10}
\]
This holds for disconnected or empty retained sets as well.
\(\mathscr H_s\) contains the entire change of the surviving exterior,
including redistribution. It is not the positive newly destroyed
cycle support. JD8 applies to its far scoring tail too, since the
other terms of JD10 are supported next to \(T\).

The homogeneous one-point coefficient and the shared-edge coefficient
over the **same** interval are
\[
 c_R^{\rm pt}=\int_{\tau_R}^{u_R}D_s(\{0\})\,ds,\qquad
 \kappa_R=\int_{\tau_R}^{u_R}\rho_s\,ds.
 \tag{JD11}
\]
No capped response has been substituted for \(c_R^{\rm pt}\).
The local thermal modulus IT21a and JD3 imply
\(\rho_s=\rho_c+O(s\log(2/s))\), where \(\rho_c>0\).
The strict positivity is just positive vacuum occupation of a fixed
edge at \(t_c>0\); it is used here to quantify a **negative** term,
not to propose a local compensation certificate. Thus
\[
 \frac{\kappa_R}{u_R}
 =\rho_c+O((\log R)^{-3}+u_R\log(2/u_R)),\qquad
 \kappa_Re_R=\rho_cu_Re_R+o(1).
 \tag{JD12}
\]
The last error is uniform under the mass cutoff, because
\(u_Re_R=O(\log R)\).

## Actual native orders of the remaining terms

JD4 for a singleton, followed by nearest-neighbor GKS comparison,
gives
\[
 \mathscr R_s(T)
 \le C\sum_{\substack{x,y\in T\\x\ne y}}G_s(x,y)^2.
 \tag{JD13}
\]
To see the assignment, assign an edge in \(F(T)\) to an endpoint
\(y\in T\). In JD9 that endpoint differs from \(x\), and at most
six assigned edges occur for each \(y\). Each deletion of the star
at \(x\) has at most six interpolation edges. All endpoints are
within one step of \(x,y\), so the crossed products in JD4 are
at most \(C G_s(x,y)^2\).

For nearby native visits, the original two-visit inequality gives
\[
 P_0^{ac}(x,y\in S)
 \le C G_c(x,y)\,[w_x+w_y],\qquad
 w_x=(1+|a-x|)^{-3/2}+(1+|c-x|)^{-3/2}.
\]
The source denominator is canceled by the long source leg, as in
VL8--VL12, and \(\sum_{x\in W_R}w_x\le CR^{3/2}\).
Multiplication by JD13 gives the summable kernel \(G_c^3\).
Macroscopic pairs are bounded directly by the full two-visit formula;
their contribution is \(O(1)\). The original-prior density comparison
on \(E_R\) consequently gives, uniformly over \(s\in[\tau_R,u_R]\),
\[
 \mathbb E_E\mathscr R_s(T)\le CR^{3/2},\qquad
 \boxed{\quad
 0\le\mathfrak R_R:=\int_{\tau_R}^{u_R}
       \mathbb E_E\mathscr R_s(T)\,ds\le C_L\log R.
 \quad}
 \tag{JD14}
\]
No independent native record is used in this product: only the
vacuum response is independent of the given record.

For the collective term, pointwise nonnegativity of each single-point
loss gives
\[
 (\mathscr H_s(T))_+\le D_s(T),\qquad
 (\mathscr H_s(T))_-\le\sum_{x\in T}D_s(\{x\}).
\]
Use the exact original complete-record likelihood TS22--TS30 and
\(C_{u_R}(T)\le C_{u_R}(S)\). Transferring its nonnegative bound
to \(\widehat Q_{v_R}\) on \(E_R\) gives
\[
 \begin{aligned}
 \int_{\tau_R}^{u_R}\mathbb E_E(\mathscr H_s(T))_+\,ds
 &\le C_{L,b_0}\log R,\\
 \int_{\tau_R}^{u_R}\mathbb E_E(\mathscr H_s(T))_-\,ds
 &\le c_R^{\rm pt}n_R\le C_{L,b_0}(\log R)^2.
 \end{aligned}
 \tag{JD15}
\]
The first estimate uses the source likelihood. Merely integrating
the uniform per-record rate TS11 would give \(O((\log R)^2)\)
on that side too. The same orders bound the positive and negative
parts of the true integrated joint excess, respectively. These are
upper budgets only; JD15 supplies no helpful positive lower bound.

## Substitution and the amount still unpaid

Let
\(\mathfrak H_R=\int_{\tau_R}^{u_R}\mathbb E_E\mathscr H_s(T)\,ds\).
Integrating JD10 and using translation invariance of the **full**
single-point response gives the actual SP14 score
\[
 \boxed{\quad
 \mathcal K_R
 =u_Rm_R-c_R^{\rm pt}n_R
      +\kappa_Re_R+\mathfrak R_R-\mathfrak H_R.
 \quad}
 \tag{JD16}
\]
Replacing \(\mathfrak H_R\) by its near scoring sum changes JD16
by at most \(\varepsilon_R^{\rm far}=o(1)\), by JD8. Thus the
localization has actually been used in the remaining SP17 test.
With
\[
 \Theta=p_0\log(p_0/r_0)-r_0/e>0,
\]
the missing comparison is a positive-margin version of
\[
 \mathfrak H_R>
 u_Rm_R-c_R^{\rm pt}n_R+\kappa_Re_R+\mathfrak R_R-\Theta.
 \tag{JD17, open}
\]
The two extra nonnegative charges on its right cannot be dropped.
For the literal SP14 event and retained set (or a replacement already
proved to inherit SP16), consider the alternative \(p_R\ge p_0\),
\(r_R\le r_0\) that SP17 is intended to contradict. Then SP16 and \(D_s(T)\ge0\) already imply
\(u_Rm_R\ge\Theta-o(1)\). Therefore
\[
 \kappa_Re_R\ge\rho_c\Theta-o(1),\qquad
 \kappa_Re_R\le C_{L,b_0}\log R.
 \tag{JD18}
\]
The negative shared-edge contribution is not an error tending to
zero. When retained native edge mass is of order \(h_R^{-1}\),
it is of order \(\log R\); no assertion that this mass occurs with
nonvanishing probability is made. The cross-deletion charge JD14
can also only be controlled at \(O(\log R)\) by the available
native visitation bound.

The actual orders established in this experiment are consequently:

| Contribution | Proven control on the cut-off native class |
| --- | --- |
| Far scoring tail of the full joint comparison | \(O(\log\log R/\sqrt{\log R})=o(1)\) |
| Shared-edge subtraction from joint excess | Exactly \(-\kappa_Re_R\), equal to \(-\rho_cu_Re_R+o(1)\) |
| Cross-deletion subtraction | Nonpositive, with magnitude at most \(C\log R\) in mean |
| Helpful part of the surviving-exterior excess | Mean integral at most \(C\log R\); no paying lower bound |
| Adverse part of the surviving-exterior excess | Mean integral at most \(C(\log R)^2\) |
| Required final score | A strict upper bound below the fixed constant \(\Theta\) |

The additional block comparison and its exact thermal-sign test are
in [native-joint-interaction.md](native-joint-interaction.md).
[native-joint-cycle.md](native-joint-cycle.md) distinguishes newly
destroyed support of arbitrary cooperative order from repeated
single-block credit. Its occurrence bound does not provide the
length or the signed response required by JD17.
[native-joint-thermal.md](native-joint-thermal.md) adds a two-sided
three-energy triangle bound and improves the absolute thermal modulus
for large spatial blocks. Its actual SP17 substitution JT15--JT16
still leaves the point-to-whole deficit in JD17 unpaid.

This attempt has paid the full far scoring tail and evaluated the
negative overlap terms in the actual SP17 experiment. It has not
shown that the remaining near scoring excess pays the compensation
gap. Neither SP17, the native mass upgrade, nor the final fixed
positive-ratio, positively weighted Wick deficit is proved.
