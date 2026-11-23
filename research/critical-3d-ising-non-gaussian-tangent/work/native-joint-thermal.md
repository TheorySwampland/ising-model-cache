# A two-sided thermal bound for full joint deletion

This note tests the full hard-deletion interaction at its original
coupling strength. It gives an exact finite-strength
decomposition of the joint thermal correction into three terms with known
signs. The positive correction comes from a specific growth of the
negative four-spin Ursell function in the actual deletion interpolation.
A recent corrected monotonicity theorem, combined with its six-spin case
and an exact product-cumulant expansion, gives a two-sided triangle bound
for the three-energy cumulant in every partially deleted background.

The resulting thermal modulus is for full hard deletion at its original
coupling strength. On the actual native law its direct global upper is
\(O((\log R)^3)\), worse than the existing general thermal upper.
For randomly translated spatial blocks of side \(\ell\), a susceptibility
estimate improves the bound to
\(C\log R[1+\log^2(R/\ell)]+C(\log R)^2/\ell\).
This is \(O(\log R)\) for macroscopic blocks, but supplies no positive
lower bound on the joint correction required by SP17.

## A finite-strength decomposition

First work in a finite free graph \(H\). Write
\(F_\beta(H)=\log Z_H^{\rm ev}(\beta)\), and define
\[
 a_\beta^H(T)=F_\beta(H)-F_\beta(H\setminus T),\qquad
 I_\beta^H(T)=\sum_{x\in T}a_\beta^H(\{x\})-a_\beta^H(T).
 \tag{JT1}
\]
The usual coupling interpolation and GKS give \(I_\beta^H(T)\ge0\).
This static sign by itself does not determine its thermal increment.

Order the vertices of \(T\) as \(x_1,\ldots,x_m\), and let \(F_i\)
be the full incident-edge star of \(x_i\). Put
\[
 P_i=\bigcup_{j<i}F_j,\qquad B_i=F_i\setminus P_i,\qquad
 D_i=F_i\cap P_i.
\]
These are edge sets, and the deletion of an edge set leaves unused vertices
isolated. The sets \(B_i\) partition all edges removed by deleting \(T\).
For an edge set \(B\), write
\(a_\beta^H(B)=F_\beta(H)-F_\beta(H\setminus B)\). Exact telescoping gives
\[
\begin{aligned}
 I_\beta^H(T)
 &=\mathcal A_\beta^H(T)+\sum_i\mathcal I_\beta^H(B_i,P_i),\\
 \mathcal A_\beta^H(T)
 &=\sum_i a_\beta^{H\setminus B_i}(D_i),\\
 \mathcal I_\beta^H(B,P)
 &=F_\beta(H)+F_\beta(H\setminus(B\cup P))
                  -F_\beta(H\setminus B)-F_\beta(H\setminus P).
\end{aligned}
 \tag{JT2}
\]
In the last line \(B\cap P=\varnothing\). The first term accounts
explicitly for edges occurring in more than one original vertex star;
each such edge is assigned only once in the complete deletion.

For a term with \(B=B_i\), \(P=P_i\), let the interpolated coupling be
\(\alpha\beta\) on \(B\), \(\gamma\beta\) on \(P\), and \(\beta\)
on all other edges. Here \(0\le\alpha,\gamma\le1\); no boundary of a
spatial block is cut. If \(e=ab\), \(f=cd\), define in this interpolated
model
\[
 W(e,f)=G(a,c)G(b,d)+G(a,d)G(b,c),
 \qquad U(e,f)=-U_4(a,b,c,d)\ge0.
\]
The exact identity \(\operatorname{Cov}(\sigma_e,\sigma_f)=W(e,f)-U(e,f)\)
and the mixed derivative of \(F\) give
\[
 \mathcal I_\beta^H(B_i,P_i)
  =\beta^2\int_0^1\!\int_0^1
           \sum_{e\in B_i,\ f\in P_i}[W(e,f)-U(e,f)]
                                              \,d\alpha\,d\gamma.
 \tag{JT3}
\]
The \(\log\cosh\) factors in \(Z^{\rm ev}\) have zero mixed derivative
for these disjoint edge sets. Define \(\mathcal W_\beta^H(T)\) and
\(\mathcal U_\beta^H(T)\) by summing the corresponding two nonnegative
integrals in (JT3). Then
\[
 \boxed{\qquad
 I_\beta^H(T)=\mathcal A_\beta^H(T)
                 +\mathcal W_\beta^H(T)-\mathcal U_\beta^H(T).
 \qquad}
 \tag{JT4}
\]
All three displayed quantities are nondecreasing in \(\beta\).
For \(\mathcal A\) this is vacuum insertion monotonicity. For
\(\mathcal W\) it is GKS, including the factor \(\beta^2\). For
\(\mathcal U\), use the corrected Camia–Jiang–Newman theorem:
\(-U_4\) increases when any ferromagnetic pair coupling increases.
It permits repeated spin arguments, so incident edges sharing an endpoint
are included. Every coupling in the interpolation is a nonnegative
multiple of \(\beta\).

Keep \(t_s=e^{-s}t_c\), \(\beta_s=\operatorname{arctanh}t_s\), and
\(0<\tau<u\). For any of these functions let
\(\Delta\mathcal F=\mathcal F_{\beta_\tau}-\mathcal F_{\beta_u}\ge0\).
Let
\(C_{\tau,u}(T)=a_{\beta_\tau}(T)-a_{\beta_u}(T)\) be the full
compensator accumulated over that interval. Equation (JT4) proves
\[
\boxed{\begin{aligned}
 C_{\tau,u}(T)-\sum_{x\in T}C_{\tau,u}(\{x\})
 &=I_{\beta_u}(T)-I_{\beta_\tau}(T)\\
 &=\Delta\mathcal U-\Delta\mathcal W-\Delta\mathcal A.
\end{aligned}}
 \tag{JT5}
\]
Thus the positive part of the full joint correction is at most
\(\Delta\mathcal U\). It requires that term to exceed the two specified
negative costs. Neither positivity of the static interaction nor positivity
of \(-U_4\) gives that excess.

For each fixed finite \(T\), there are only finitely many edges in the
stars and finitely many terms in (JT3). Bounded correlations and the free
limit give (JT2)–(JT5) in the infinite exterior, by dominated convergence
in \(\alpha,\gamma\). The insertion factors in \(\mathcal A\) have their
usual finite-product limits. No difference of separately infinite free
energies is taken. These limits are taken at fixed native record and fixed
strictly positive \([\tau,u]\), before the SQ limit.

## A two-sided three-energy triangle bound

For bonds \(e=ab\), \(f=cd\), and \(g=zw\), differentiation in the
coupling \(J_g\) gives the exact decomposition
\[
 \kappa_3(\sigma_e,\sigma_f,\sigma_g)
   =\partial_{J_g}W(e,f)-\partial_{J_g}U(e,f).
 \tag{JT6}
\]
The second term is nonpositive by the corrected Ursell monotonicity
theorem. Each derivative of one of the two-point factors in \(W\) is
bounded by the four-point Lebowitz inequality. For instance,
\[
 \partial_{J_{zw}}G(a,c)
       \le G(a,z)G(c,w)+G(a,w)G(c,z).
\]
Write \(\mathcal T(e,f,g)\) for the sum of the eight perfect pairings
of the six labeled spin slots whose three pairs connect the three energy
bonds in a triangle. Consequently
\[
 \kappa_3(\sigma_e,\sigma_f,\sigma_g)
       \le\mathcal T(e,f,g).
 \tag{JT7a}
\]
The eight terms come from four product derivatives, each with the two
Lebowitz pairings. To control the other direction, expand the cumulant of
the three products into spin cumulants. A partition of the six labeled
slots contributes exactly when it connects the three two-slot energy
blocks. Zero field removes odd blocks. The surviving partitions are one
six-slot block, twelve partitions into a cross-energy pair and its
four-slot complement, and the eight triangle pairings. Hence
\[
 \kappa_3(\sigma_e,\sigma_f,\sigma_g)
   =U_6(a,b,c,d,z,w)
     +\sum_{\substack{\{i,j\}\text{ joins}\\
                         \text{distinct energy bonds}}}
                   G(i,j)U_4(\text{the other four slots})
     +\mathcal T(e,f,g).
 \tag{JT7b}
\]
The sum has twelve terms. Slots remain labeled if lattice vertices
coincide, so the identity also covers adjacent or repeated bonds.

The corrected Camia–Jiang–Newman theorem gives \(U_6\ge0\): its
derivative in every nonnegative pair coupling is nonnegative, and its
zero-coupling value is zero if its slots involve at least two sites, or
\(16\) if all six slots coincide. The random-current four-point identity
gives, for any ordering of four slots,
\[
 -U_4(p,q,r,s)
       \le 2\min\{G(p,r)G(q,s),G(p,s)G(q,r)\}.
\]
This includes repeated sites. For any cross-energy pair chosen in
(JT7b), the two products on the right complete that pair into two of
the eight triangles. Since \(2\min(A,B)\le A+B\), summing over the
twelve cross pairs bounds the total negative four-spin contribution by
\(3\mathcal T\): each triangle is counted once for each of its three
pairs. Therefore
\[
 \boxed{\quad
 -2\mathcal T(e,f,g)
      \le\kappa_3(\sigma_e,\sigma_f,\sigma_g)
      \le\mathcal T(e,f,g),\qquad
 0\le\partial_{J_g}[-U_4(a,b,c,d)]\le3\mathcal T(e,f,g).
 \quad}
 \tag{JT7c}
\]
The second inequality follows from (JT6), GKS, and
\(0\le\partial_{J_g}W\le\mathcal T\). This is a genuine absolute
three-energy bound, valid at arbitrary nonnegative inhomogeneous
couplings. It does not provide a positive lower on that derivative.


The exact symbolic expansion and both triangle multiplicities were also
checked by [verify_joint_cumulant.py](../script/verify_joint_cumulant.py),
run with `uv run python` from the repository root. It enumerates all
203 partitions of six labeled slots, expands the definition of the
three-product cumulant, and finds exactly one \(U_6\), twelve
\(G U_4\), and eight triangle monomials. The lower and upper covers
have multiplicities three and one. This validates the algebra and its
coefficients; the Ursell signs are theorem inputs, not numerical claims
from a finite-graph simulation.

## The full hard modulus under the native law

This calculation retains the full vacuum exterior and the actual native
measure. Let \(Q\) be \(Q_0\) or the precise
\(\widehat Q_{v_R}\) with its unchanged critical source prior. Keep
\[
 E_R\subseteq\{S\subset W_R,\ N\le b_0/h_R\},\quad T\subseteq S,\qquad
 u_R=Lh_R\log R,\quad
 v_R=u_R/(\log R)^4,\quad \tau_R=u_R/(\log R)^3.
\]
Put \(g(z)=(1+|z|)^{-3/2}\), and absorb the constant in the global
critical bound into subsequent constants. The endpoint-sensitive two-visit
bound and its macroscopic split give
\[
\begin{aligned}
 E_Q\!\left[\mathbf1_{E_R}\sum_{\{x,y\}\subset T}g(x-y)^2\right]
       &\le CR^{3/2},\\
 E_Q\!\left[\mathbf1_{E_R}\sum_{\{x,y\}\subset T}g(x-y)\right]
       &\le CR^{3/2}\log R.
\end{aligned}
 \tag{JT8}
\]
The first line sums the native \(G_c\) factor against \(g^2\), giving
the summable third power. The second sums the squared kernel and retains
its logarithm. For separations of order \(R\), the separated source legs
are summed separately as in VL8–VL10. The version for \(\widehat Q_{v_R}\)
uses TS28 only on these nonnegative quantities restricted by \(E_R\).

In each deletion interpolation in (JT3), all bond couplings are bounded
by the homogeneous \(\beta_s\). Differentiate along the same uniform
temperature parameter and apply (JT7c). Summing the third energy bond
over the full exterior turns a triangle into
\(G_s(x,y)(G_s*G_s)(x-y)\), up to a constant depending on degree.
Nearest-neighbor shifts of homogeneous two-point functions cost a bounded
factor throughout the temperature interval. The derivative of the
\(\beta^2\) prefactor contributes \(G_s(x,y)^2\). Thus each of
\(\Delta\mathcal W\), \(\Delta\mathcal U\), and the absolute thermal
increment of the non-overlap interaction is bounded by
\[
 C\sum_{\{x,y\}\subset T}\int_{\tau_R}^{u_R}
  \left[G_s(x,y)^2+
       G_s(x,y)(G_s*G_s)(x-y)\right]ds.
 \tag{JT9}
\]
Each edge pair in (JT3) can be assigned to two distinct retained vertices
in its two stars; the multiplicity is bounded by the degree squared.
This calculation keeps the full original bond strengths, including the
entire ranges \(0\le\alpha,\gamma\le1\). No small artificial coupling
is inserted into the hard response.

The repeated-star term can be peeled edge by edge. The insertion factor
is \(1+t_sG_s^{D}(p,q)\) in an actually deleted background. Lebowitz,
homogeneous domination and Cauchy–Schwarz give
\(\partial_\beta\mathcal A_\beta(T)\le C|T|(1+B_\beta)\), where
\(B_s=\sum_zG_s(z)^2\le C\log R\) on the required interval.
Using \(G_s*G_s\le B_s\) in (JT9), together with (JT8), gives
\[
\begin{aligned}
 E_Q[\mathbf1_{E_R}\Delta\mathcal U]
  +E_Q[\mathbf1_{E_R}\Delta\mathcal W]
       &\le C u_RR^{3/2}(\log R)^2
         \le C_L(\log R)^3,\\
 E_Q[\mathbf1_{E_R}\Delta\mathcal A]
       &\le C u_RR^{3/2}\log R
         \le C_L(\log R)^2.
\end{aligned}
 \tag{JT10}
\]
The global consequence is therefore weaker than the inherited
\(O((\log R)^2)\) absolute thermal bound. A spatial refinement gives
a better bound when the compared deletions are large blocks.

## A sharper spatial block modulus

The following convolution estimate uses only \(G_s\le Cg\) and the
finite susceptibility \(\chi_s=\sum_zG_s(z)\):
\[
 (G_s*G_s)(z)
 \le C\left[1+\log^+\frac{\chi_s^{2/3}}{1+|z|}\right].
 \tag{JT11}
\]
Indeed let \(r=1+|z|\) and \(L_s=\chi_s^{2/3}\). For
\(r\ge L_s\), splitting according to which convolution leg is at
least \(|z|/2\) gives \(C\chi_s r^{-3/2}\le C\). For
\(r<L_s\), the two regions within distance \(r/2\) of an endpoint
cost \(O(1)\); each dyadic shell between \(r\) and \(L_s\) costs
\(O(1)\) by the critical decay; and the tail costs
\(CL_s^{-3/2}\chi_s=O(1)\). This proves (JT11), including bounded
separations by changing the constants.

On \(\tau_R\le s\le u_R\), the established susceptibility estimate
gives
\(\chi_s\le C s^{-1}\log(2/s)
 \le C_Lh_R^{-1}(u_R/s)\). Since \(h_R^{-2/3}\asymp R\), integration
of (JT11) therefore yields
\[
 \int_{\tau_R}^{u_R}(G_s*G_s)(z)ds
   \le C_Lu_R\left[1+\log^+\frac{R}{1+|z|}\right].
 \tag{JT12}
\]
Here \(\int_0^{u_R}\log(u_R/s)ds=u_R\); there is no extra
\(\log R\) or \(\log\log R\) from the temperature integration.

Partition the ambient lattice into cubes of side
\(1\le\ell\le R\), with a translation uniform in one period and
independent of the native record. Put \(T_j=T\cap B_j\), omitting
empty sets, and define the full block comparison
\[
 J_{\tau,u}^{\ell}(T)
      =C_{\tau,u}(T)-\sum_j C_{\tau,u}(T_j).
\]
The original vacuum measure still has the entire infinite free exterior.
The cubes only group terms of the comparison; no cube boundary is imposed
on that measure. Let \(E_{\rm shift}\) denote the independent averaging
over this partition. Then
\[
 \boxed{\quad
 E_QE_{\rm shift}
       [\mathbf1_{E_R}|J_{\tau_R,u_R}^{\ell}(T)|]
 \le C_L\left\{
  \log R\,[1+\log^2(R/\ell)]
                  +\frac{(\log R)^2}{\ell}\right\}.
 \quad}
 \tag{JT13}
\]

To prove (JT13), repeat (JT2)–(JT3) with the stars of whole sets
\(T_j\). Distinct block stars can overlap only on a lattice edge
joining two blocks. Every non-overlap pair of removed edges can be
assigned to distinct vertices \(x,y\) in those distinct blocks, with
uniformly bounded multiplicity. The probability under the independent
translation that these vertices lie in distinct blocks is at most
\(C\min\{(1+|x-y|)/\ell,1\}\). The triangle term in (JT9), after
(JT12) and the native two-visit bound, is consequently at most
\[
 C_Lu_RR^{3/2}
   \sum_{\substack{r\le CR\\r\ {
m dyadic}}}
       \min\{r/\ell,1\}\,[1+\log^+(R/r)]
 \le C_Lu_RR^{3/2}[1+\log^2(R/\ell)].
 \tag{JT14}
\]
For \(r\) below a fixed small multiple of \(R\), the source-leg
bound is \(C g(x-y)(w_x+w_y)\), with
\(\sum_{x\in W_R}w_x\le CR^{3/2}\); this explains the squared
critical kernel and the dyadic sum in (JT14). At separations comparable
with \(R\), sum the two original source legs separately: the factor
\(G_c(x-y)/G_c(a,c)\) is bounded and the remaining thermal factor is
\(O(u_Rh_R)\), giving the same \(O(u_RR^{3/2})\) contribution.
Both arguments are uniform over the original separated source marks,
so their original positive source mixture is retained exactly.

The \(G_s^2\) term in (JT9) has the summable third critical power
after the native probability, and its averaged contribution is at most
\(Cu_RR^{3/2}/\ell\). An internal retained edge crosses the random
partition with probability at most \(C/\ell\). The overlap term
\(\mathcal A\) therefore contributes at most
\(Cu_RR^{3/2}\log R/\ell\). These are the two remaining terms in
(JT13). The original-law arguments pass to \(\widehat Q_{v_R}\) on
\(E_R\) by the same nonnegative density comparison as in (JT8).

For each fixed native record, the couplings in all interpolation formulas
are strictly subcritical on \([\tau_R,u_R]\). Their full-volume
third-bond sums are dominated by the homogeneous triangle sum, which is
summable because \(\chi_s<\infty\). Finite free exhaustion, integration
over the deletion parameters and then the thermal interval therefore
give these inequalities in the infinite exterior. The source and SQ
limits follow only afterwards. The proof makes no truncation of the
vacuum law and no return to a finite exterior at the final scale.

For \(\ell\asymp R\), (JT13) is \(O(\log R)\). For
\(\ell=R/(\log R)^k\) with fixed \(k>0\), it is
\(O(\log R(\log\log R)^2)\). These improve the generic
\(O((\log R)^2)\) absolute modulus on those spatial groupings.
For singleton blocks, the estimate returns \(O((\log R)^3)\), so
the generic bound remains better. None of these upper bounds gives the
positive excess in (JT5), nor an \(o(1)\) comparison with the sum of
full singleton compensators. SP17 needs a signed lower bound on the net
excess large enough to pay the remaining edge score; that bound is
unproved. An \(o(1)\) comparison is not being asserted as a necessary
condition for SP17.

## Applying the improved modulus to SP17

Now fix the literal event \(E_R=A_R^*\) and retained set from SP14.
Let \(\mathcal K_R^\ell\) be the sum of the full block scores in
[native-joint-interaction.md, JR16](native-joint-interaction.md), and
let \(M_\times\) count original retained odd edges crossing the block
partition. With all expectations still under the original critical
mark prior and the one base temperature \(\beta(v_R)\),
\[
 \mathcal K_R=\mathcal K_R^\ell
       +u_RE_{Q,\mathrm{shift}}[\mathbf1_{E_R}M_\times]
       -E_{Q,\mathrm{shift}}[\mathbf1_{E_R}J^\ell_{\tau_R,u_R}(T)].
 \tag{JT15}
\]
The edge term is at most \(C_{L,b_0}\log R/\ell\). Thus, combining
JT13 with the previously proved static and general thermal bounds,
\[
 \begin{aligned}
 |\mathcal K_R-\mathcal K_R^\ell|
 \le C_{L,b_0}\biggl[\frac{\log R}{\ell}
 +\min\biggl\{\frac{R^{3/2}}{\ell},(\log R)^2,
  \log R\,[1+\log^2(R/\ell)]
       +\frac{(\log R)^2}{\ell}\biggr\}\biggr].
 \end{aligned}
 \tag{JT16}
\]
For \(\ell=R/(\log R)^k\), fixed \(k>0\), the original crossing-edge
cost is \(o(1)\) and the newly controlled joint thermal error is
\(O(\log R(\log\log R)^2)\). This is the improvement actually used
in the original score. It is still larger than the fixed threshold
\(p_0\log(p_0/r_0)-r_0/e\), and it gives no useful sign for the last
term of JT15. The helpful positive part retains only the original
\(O(\log R)\) upper bound from the exact source likelihood.

For the point partition \(\ell=1\), each internal block edge mass is
zero, the crossing-edge mass is \(M_T\), and JT15 is exactly the point
comparison JD16 in
[native-joint-response.md](native-joint-response.md). The best proved
absolute mean bound remains \(O((\log R)^2)\); the new triangle
calculation alone would give \(O((\log R)^3)\). It therefore does
**not** repair the point-to-whole compensation gap. In particular, the
nonnegative \(\Delta\mathcal U\) in JT5 has not been shown to exceed
\(\Delta\mathcal W+\Delta\mathcal A\) by the required amount.

The grouping scale \(\ell\) is only an auxiliary partition of the
same native record. It does not change the fixed physical near/far
ratio or its normalized source weights in the final Wick-deficit goal.

## Source and conclusion

The hard-response scope is the one at cache commit
`f227b72`, particularly
[native-cycle-strength.md](native-cycle-strength.md) and
[native-contact-strength.md](native-contact-strength.md), read through
the GitHub connector. No capped single-point or local plaquette credit
is increased here.

The monotonicity input in (JT4) and (JT7a)–(JT7c) is Theorem 1 of
Camia–Jiang–Newman,
[Monotonicity of Ursell functions in the Ising model](https://arxiv.org/abs/2207.12247),
using their corrected proof in
[the November 2026 erratum, arXiv:2611.09151v1](https://arxiv.org/abs/2611.09151).
The erratum was read in full from
[the mirrored author PDF](https://arxiv.cnoctave.top/pdf/2611.09151)
because the primary PDF retrieval failed. It identifies an error in an
intermediate inequality of the original proof, retains the theorem, and
provides a new proof. The \(k=2\) case controls the four-spin derivative;
the \(k=3\) case supplies the six-spin sign in (JT7b). The latter is
essential for the lower side of the three-energy bound.

The exact full-strength formula (JT5), the two-sided cumulant bound
(JT7c), and the spatial thermal modulus (JT13) all concern the same
hard deletion, native record, temperature interval, source prior, and
infinite free exterior. The spatial modulus gives a quantitative bound
at the original coupling strength that improves the previous absolute
estimate for large blocks. It still cannot show that
\(\Delta\mathcal U\) exceeds \(\Delta\mathcal W+\Delta\mathcal A\)
by the missing native mass contribution. No quantitative lower on that
hard surplus has been obtained; SP17 remains open.
