# Unrestricted quartic splitting association through a continuous auxiliary spin

Date: 2026-10-28, America/Los_Angeles. Twelfth exploration batch.
Starting repository revision: b9a2b376ce246b89cb4991a86884643f8e1ee4e7.
Status: author derivations with inherited inputs identified; not
independently reviewed or formally certified. No literature-priority
claim is made.

## 1. Result and scope

For the actual scalar quartic prior
\(\rho_g(d\phi)\propto e^{-g(\phi^2-1)^2}d\phi\), at every fixed
\(g>0\), the corrected fixed-total-current splitting coefficients
of [QSC](quartic-splitting-covariance.md) satisfy
\[
 \boxed{\quad W_0(N)W_{uv}(N)\ge W_u(N)W_v(N),\qquad
              T_{uv}(N)\ge Y_u(N)Y_v(N).\quad}
 \tag{QPC1}
\]
This holds for every finite total current N with sources x,y and
every two distinct nonsource marks u,v. There is no restriction on
current degrees, cycles, their overlap, or the source geometry.
The proof applies at \(\beta_c(g)\), and the fixed-current algebra
is independent of the positive edge couplings.

The mechanism is an exact enlargement of the rotated current
measure. Each current edge copy has an Ising color. At each vertex,
a continuous auxiliary variable \(h=\frac12\log(a/b)\) couples
ferromagnetically to all incident colors. The current constraints
are positive hard color-product interactions, and the sources give
nonnegative fields in h. After one radial integral, the complete
marked conditional mean is an odd, strictly increasing function
of h. A direct Ginibre duplication argument then proves the required
correlations.

This pays the unrestricted unconditioned coefficient inequality
left open in QSC, [QCA](quartic-cycle-association.md), and
[QPM](quartic-parity-mixture.md). It gives disjoint-multimark
inequalities as well. After averaging, the earlier two-point/four-point
upper kernel has no unfavorable-parity or exceptional-geometry
error. The method also survives positive color-product constraints,
including matched rotated-parity reveals.

It does not establish association after arbitrary partial parity
records. QPM's exact negative conditional theta covariance remains
valid. Nor does it assert competitive FKG for the original amplitude
marginal, which QPM disproved. The new argument uses a different
space and a specific class of observables.

All results in this note are finite-volume statements. Their bounds
are uniform in the finite graph wherever explicitly stated.
Passage of a global fixed-total-current conditional variable through
an infinite-volume limit requires its own definition and convergence
argument. No full local-IIC uniqueness or conformal-limit conclusion
is claimed here.

### Inputs and attribution

We adopt QSC's exact replica rotation and corrected source allocations,
and AQS's current moment bounds, without rechecking their unchanged
proofs. The continuous variables and the monotonicity calculation
below are derived here. The mechanism emerged through collaboration:
finite color calculations exposed the negative direct coefficients,
and the continuous auxiliary-spin proposal led to the exact radial
monotonicity identity and the unrestricted proof. The duplication argument is the familiar
Griffiths--Ginibre mechanism; its precise extension to the required
odd increasing functions is proved in Section 5. For historical
references see [Kelly--Sherman, J. Math. Phys. 9 (1968), 466--484](https://doi.org/10.1063/1.1664600)
and [Ginibre, CMP 16 (1970), 310--328](https://doi.org/10.1007/BF01646537).
No external correlation theorem beyond the displayed argument is
needed for the new conclusion.

## 2. The positive rotated measure, with all source multiplicities

It is useful first to allow an arbitrary nonnegative integer source
function A on a finite graph, compatible with a finite total current:
\[
 d_z=d_z(N),\qquad d_z+A_z\in2\mathbb N_0,\qquad
 D_z=d_z+A_z,\qquad m_z=D_z/2.
 \tag{QPC2}
\]
The coefficient application will take \(A=\delta_x+\delta_y\).
Replace each edge e by \(N_e\) labeled copies. Give each copy i
an Ising color \(\sigma_i\in\{-1,+1\}\), with +1 denoting red,
and write \(I_z\) for the incident copy set. Let \(j_e\) be the
number of red copies of e. Summing over the labels reproduces
exactly the factor \(\binom{N_e}{j_e}\).

The rotated positive amplitudes are
\[
 a=|\phi+\chi|/\sqrt2,\qquad b=|\phi-\chi|/\sqrt2,
\]
for independent \(\phi,\chi\sim\rho_g\), with density
\[
 d\widetilde\rho_g^+(a,b)\ \propto\
 \exp\{-\tfrac g2(a^4+b^4)-3ga^2b^2+2g(a^2+b^2)\}\,da\,db.
 \tag{QPC3}
\]
The generalized positive rotated measure has weight
\[
 \prod_z a_z^{d_z(j)+A_z}b_z^{d_z-d_z(j)}
                     d\widetilde\rho_g^+(a_z,b_z),
 \qquad \partial j=A\pmod2.
 \tag{QPC4}
\]
Equivalently, its color constraints are
\[
 \prod_{i\in I_z}\sigma_i=+1\qquad\text{at every vertex }z.
 \tag{QPC5}
\]
Indeed, the product is \((-1)^{d_z-d_z(j)}\), and d and j have
the same required parity. The all-red configuration satisfies all
constraints. Adjoining \(A_z\) fixed red ghost legs is an equivalent
way to account for the source factor.

For \(A=\delta_x+\delta_y\), this is precisely QSC's \(\Pi_N\).
With \(B_z=(a_z^2-b_z^2)/2\), its inherited identities are
\[
 Y_u=\Pi_NB_u,\qquad T_{uv}=\Pi_N(B_uB_v),\qquad
 T_{uv}-Y_uY_v=\operatorname{Cov}_{\Pi_N}(B_u,B_v).
 \tag{QPC6}
\]
Here the coefficient allocations are
\[
 W_0=W_{(x+y,0)},\quad
 W_u=W_{(x+u,u+y)},\quad
 W_{uv}=W_{(x+u+v+y,u+v)}.
\]
The marked sites are distinct from x,y. No change to the corrected
two-mark quantity of QSC is made.

## 3. Exact continuous auxiliary variables and integrability

At each vertex put
\[
 t=ab>0,\qquad h=\tfrac12\log(a/b)\in\mathbb R,\qquad
 a=\sqrt t\,e^h,\quad b=\sqrt t\,e^{-h}.
 \tag{QPC7}
\]
The absolute Jacobian is one. Write \(c(h)=\cosh(2h)\).
Then the complete single-site density, including the common
amplitude power \(t^{m_z}\), becomes
\[
 t^{m_z}
 \exp\{-2g(c(h)^2+1)t^2+4gc(h)t\}\,dt\,dh.
 \tag{QPC8}
\]
The remaining color and source factor at z is
\[
 \exp\left[h_z\left(\sum_{i\in I_z}\sigma_i+A_z\right)\right].
 \tag{QPC9}
\]
Thus the source gives the nonnegative field \(A_zh_z\).
It is not hidden in a symmetric prior or omitted.

For an even nonnegative D, define the finite symmetric measure
\[
 \lambda_D(dh)=w_D(h)\,dh,\qquad
 w_D(h)=\int_0^\infty t^{D/2}
       e^{-2g(c(h)^2+1)t^2+4gc(h)t}\,dt.
 \tag{QPC10}
\]
Its normalization may be absorbed into the partition function.
After integrating t, the exact joint law of h and the labeled
colors is
\[
 d\widehat\Pi_{N,A}(h,\sigma)\ \propto\
 \prod_z\lambda_{D_z}(dh_z)\,
 \exp\left\{\sum_zA_zh_z+
             \sum_z\sum_{i\in I_z}h_z\sigma_i\right\}
 \prod_z\mathbf1_{\{\prod_{i\in I_z}\sigma_i=+1\}}.
 \tag{QPC11}
\]
Every height-color pair coupling has coefficient +1. The hard
constraints are positive color-product interactions. The height
priors are independent and even before the displayed interactions.

### 3.1 Explicit tail bounds

Put \(u=c(h)t\) in QPC10. For \(m=D/2\),
\[
 w_D(h)=c(h)^{-m-1}
   \int_0^\infty u^m
       e^{-2g(1+c(h)^{-2})u^2+4gu}\,du.
 \tag{QPC12}
\]
Since \(1\le1+c(h)^{-2}\le2\), the integral is bounded above and
below by strictly positive finite constants depending only on D,g.
Consequently
\[
 C_{D,g}^{-1}e^{-(D+2)|h|}
 \le w_D(h)\le C_{D,g}e^{-(D+2)|h|}.
 \tag{QPC13}
\]
At any color configuration, the absolute local field in QPC9 is at
most \(d_z+A_z=D_z\). Multiplying QPC13 by the maximal interaction
factor therefore leaves an integrable tail bounded by
\(C_{D_z,g}e^{-2|h_z|}\), with all polynomial h moments.

Moreover
\[
 |B|=t|\sinh(2h)|\le c(h)t=u.
\]
The u densities appearing in QPC12 have every fixed moment uniformly
in h. Hence
\[
 \sup_{h\in\mathbb R}E\bigl[|B|^p\mid h,\sigma\bigr]
      \le C_{D,g,p}\qquad(p<\infty).
 \tag{QPC14}
\]
The conditional t law given h does not depend on the colors.
These bounds justify all finite distinct-mark moments below.
They also justify symmetric height truncation followed by removal
of that truncation in the correlation argument.

## 4. The complete marked mean is odd and increasing

Given all heights and colors, the radial variables t at distinct
vertices are independent. Define
\[
 F_D(h)=E[t\mid h]\,\sinh(2h).
 \tag{QPC15}
\]
Then, for every finite set U of distinct vertices,
\[
 E\left[\prod_{u\in U}B_u\,\middle|\,h,\sigma\right]
      =\prod_{u\in U}F_{D_u}(h_u).
 \tag{QPC16}
\]
In particular the full radial dependence has been retained.
No hardening expansion or truncation of the mark is used.

**Lemma 1.** For every \(g>0\) and every even nonnegative D,
\(F_D\) is bounded, odd, continuous, and strictly increasing.

*Proof.* Oddness follows because the conditional t density in QPC8
is unchanged by \(h\mapsto-h\). Continuity follows from the same
Gaussian-in-t integrability, locally uniformly in h. In particular
\(F_D(0)=0\).

For \(h>0\), set
\[
 \alpha=\coth(2h)>1,\qquad u=t\sinh(2h),\qquad m=D/2.
\]
The conditional density of u, up to normalization, is exactly
\[
 u^m e^{-A_\alpha u^2+B_\alpha u}\,du,\qquad
 A_\alpha=2g(2\alpha^2-1),\quad B_\alpha=4g\alpha.
 \tag{QPC17}
\]
Let \(\mu_\alpha=E_\alpha u\) and
\(V_\alpha=\operatorname{Var}_\alpha(u)\).
Two integrations by parts, with the vanishing boundary factors
\(u^{m+1}\) and \(u^{m+2}\), give
\[
 2A_\alpha E_\alpha u^2=B_\alpha\mu_\alpha+m+1,
 \qquad
 2A_\alpha E_\alpha u^3
     =B_\alpha E_\alpha u^2+(m+2)\mu_\alpha.
\]
Subtracting \(\mu_\alpha\) times the first identity from the second
yields the exact covariance identity
\[
 \operatorname{Cov}_\alpha(u,u^2)
       =\frac{B_\alpha V_\alpha+\mu_\alpha}{2A_\alpha}.
 \tag{QPC18}
\]
Differentiation in the parameter \(\alpha\), justified locally by
the positive quadratic coefficient, now gives
\[
 \begin{aligned}
 \frac{d\mu_\alpha}{d\alpha}
 &=4g\bigl[V_\alpha-2\alpha
                  \operatorname{Cov}_\alpha(u,u^2)\bigr]\\
 &=-\frac{4gV_\alpha+2\alpha\mu_\alpha}{2\alpha^2-1}<0.
 \end{aligned}
 \tag{QPC19}
\]
But \(\alpha=\coth(2h)\) is strictly decreasing in h. Since
\(F_D(h)=\mu_{\coth(2h)}\), this proves strict increase on the
positive half-line; oddness gives it everywhere.

As \(h\to+\infty\), \(\alpha\downarrow1\), and dominated convergence
in QPC17 gives
\[
 F_D(h)\ \longrightarrow\
 \ell_{D,g}:=
 \frac{\int_0^\infty u^{m+1}e^{-2gu^2+4gu}\,du}
      {\int_0^\infty u^m e^{-2gu^2+4gu}\,du}<\infty.
 \tag{QPC20}
\]
The negative limit is \(-\ell_{D,g}\). This proves boundedness,
also available from QPC14. \(\square\)

The sign in QPC19 is the specific property of the actual quartic
radial integral that completes the argument. An arbitrary
amplitude prior would give a different conditional mean and does
not inherit this calculation.

## 5. A Griffiths--Ginibre lemma for the required observables

The following finite-system statement supplies exactly the correlation
property used here. Some coordinates are Ising spins, others are
real variables with independent even priors. The interactions are
nonnegative pair couplings and nonnegative fields, together with
any nonnegative spin-product interactions among the Ising coordinates.
For every real-coordinate site z, allow an odd nondecreasing function
\(f_z\) as an observable.

Subject to the integrability described below, for disjoint finite
sets U,V of these real-coordinate sites,
\[
 \left\langle\prod_{u\in U}f_u\right\rangle\ge0,
 \qquad
 \left\langle\prod_{u\in U\cup V}f_u\right\rangle
 \ge
 \left\langle\prod_{u\in U}f_u\right\rangle
 \left\langle\prod_{v\in V}f_v\right\rangle.
 \tag{QPC21}
\]
The functions may differ from site to site. No FKG lattice condition
on the interacting measure is assumed.

Here is a proof including the nonpolynomial observable step.
First truncate every real coordinate symmetrically to a compact
interval and keep all Ising interaction strengths finite.
Approximate unbounded observables if necessary; our \(F_D\)'s are
already bounded. On the compact system every exponential expansion
below is absolutely convergent.

For the first inequality, expand all interaction exponentials into
monomials. Their coefficients are nonnegative. At a real site,
\(f_z(h)\) has the sign of h because it is odd and nondecreasing.
Thus a one-site factor has zero integral when its parity is odd,
and otherwise has nonnegative integral. The Ising sites have the
same property. Every surviving term is nonnegative.

For the second inequality, take independent replicas \(X,X'\).
For an observable \(f\) of one real coordinate, use
\[
 h^+=h+h',\quad h^-=h-h',\qquad
 f^+=f(h)+f(h'),\quad f^-=f(h)-f(h').
 \tag{QPC22}
\]
Oddness and monotonicity imply
\[
 h^+f^+\ge0,\qquad h^-f^-\ge0.
 \tag{QPC23}
\]
For the plus sign, for example, \(h+h'\ge0\) implies
\(h\ge-h'\), hence \(f(h)\ge f(-h')=-f(h')\).

The product prior \(\nu(dh)\nu(dh')\) is invariant under exchanging
h,h', which flips both minus quantities and fixes both plus quantities.
It is also invariant under
\((h,h')\mapsto(-h',-h)\), which flips both plus quantities and
fixes both minus quantities. Therefore a monomial
\[
 (h^+)^a(h^-)^b(f^+)^c(f^-)^d
 \tag{QPC24}
\]
has integral zero if either \(a+c\) or \(b+d\) is odd. If both are
even, QPC23 makes the monomial nonnegative pointwise. Thus every
such one-site integral is nonnegative. The identical argument
applies to Ising coordinates, or follows directly from their
four two-replica states.

For a nonnegative pair interaction, its replicated exponent is
\[
 J(X_iX_j+X'_iX'_j)
   =\tfrac J2\bigl[X_i^+X_j^++X_i^-X_j^-\bigr].
\]
A nonnegative field contributes \(bX_i^+\). For an Ising monomial
interaction, \(\sigma_J+\sigma'_J\) expands into monomials with
an even number of minus factors and positive coefficients.
Likewise
\[
 \prod_{u\in U}f_u-\prod_{u\in U}f'_u
 =2^{1-|U|}
   \sum_{\substack{K\subset U\\ |K|\text{ odd}}}
      \prod_{u\in K}f_u^-
      \prod_{u\in U\setminus K}f_u^+.
 \tag{QPC25}
\]
Every coefficient in these expansions is nonnegative. Expand the
replicated Boltzmann weight and the product of the two differences
for U,V. Each resulting one-site integral is nonnegative by QPC24.
Since
\[
 2\operatorname{Cov}\left(\prod_{u\in U}f_u,
                         \prod_{v\in V}f_v\right)
 =
 \left\langle
   \left(\prod_{u\in U}f_u-\prod_{u\in U}f'_u\right)
   \left(\prod_{v\in V}f_v-\prod_{v\in V}f'_v\right)
 \right\rangle,
 \tag{QPC26}
\]
this proves the second inequality in the truncated system.

A positive hard Ising-product constraint is obtained by
\[
 \mathbf1_{\{\sigma_J=+1\}}
   =\lim_{H\to\infty}\exp[H(\sigma_J-1)].
 \tag{QPC27}
\]
The approximating factors lie between zero and one, and the all-plus
Ising configuration satisfies every such constraint. The limiting
normalizer is positive. Thus the inequalities pass to the hard
constraints. For QPC11, removal of the symmetric height truncations
is justified by QPC13 and the local field bound \(D_z\); all inserted
\(F_{D_z}\)'s are bounded. This completes the lemma in the exact
scope required here.

The restriction to disjoint U,V is sufficient for the current
application. The auxiliary correlation argument itself permits
other products with the same one-site sign property, but repeated
physical B insertions involve additional radial moments and are
not identified with powers of \(F_D\) by QPC16.

## 6. Unrestricted association and the coefficient theorem

Apply QPC21 to the exact law QPC11, with \(f_z=F_{D_z}\).
Lemma 1 verifies the observable hypothesis, QPC13 verifies the
integrability, and QPC5 gives positive hard interactions.
Using conditional independence in QPC16 proves the following.

**Theorem 2 (all finite current degrees).** In the generalized
positive rotated measure QPC4, for disjoint finite vertex sets U,V,
\[
 \Pi_{N,A}\prod_{u\in U}B_u\ge0,
 \qquad
 \Pi_{N,A}\prod_{u\in U\cup V}B_u
 \ge
 \left(\Pi_{N,A}\prod_{u\in U}B_u\right)
 \left(\Pi_{N,A}\prod_{v\in V}B_v\right).
 \tag{QPC28}
\]
In particular every two distinct B variables have nonnegative
covariance. The theorem holds for every \(g>0\), every finite N,
and every compatible nonnegative source multiplicity A.

For \(A=\delta_x+\delta_y\), QPC6 proves QPC1. No graph-class
decomposition or estimate on an unfavorable parity mixture remains
in this unconditioned coefficient inequality.

### 6.1 Higher splitting allocations

For a finite set U of distinct nonsource marks, set
\[
 A_1(U)=\delta_x+\sum_{u\in U}\delta_u
           +\mathbf1_{\{|U|\text{ even}\}}\delta_y,\qquad
 A_2(U)=\sum_{u\in U}\delta_u
           +\mathbf1_{\{|U|\text{ odd}\}}\delta_y,
 \tag{QPC29}
\]
and \(W_U=W_{(A_1(U),A_2(U))}\). Both allocations have even total
multiplicity, and \(W_\varnothing=W_0\).

The same replica rotation as QSC gives
\[
 \frac{W_U}{W_0}=\Pi_N\prod_{u\in U}B_u.
 \tag{QPC30}
\]
To check the endpoint signs, before rotation use
\(\phi_x\phi_y\) for even \(|U|\) and \(\phi_x\chi_y\) for odd
\(|U|\). Each mark contributes \(\phi_u\chi_u=B_u\).
The ss and tt diagonal endpoint terms have respectively a plus
or minus sign; exchange of the rotated coordinates multiplies
the mark product by \((-1)^{|U|}\), so the two diagonal contributions
agree. Off-diagonal terms vanish by a global sign flip of one
rotated coordinate. The remaining integral is the same positive
\(\Pi_N\) numerator with its unchanged normalizer.

For disjoint U,V, Theorem 2 consequently gives
\[
 \boxed{\quad
 W_UW_V\le W_0W_{U\cup V},\qquad
 \prod_{u\in U}Y_u\le \frac{W_U}{W_0}.
 \quad}
 \tag{QPC31}
\]
The second inequality follows by iteration. All marked sites are
distinct. No claim about overlapping-set log-supermodularity or
repeated-mark allocations is needed.

## 7. Conditional scope and the averaged physical bound

### 7.1 Positive product records

Any additional finite collection of constraints
\[
 \prod_{i\in J}\sigma_i=+1
 \tag{QPC32}
\]
adds positive hard interactions of type QPC27. Its probability is
positive, since the all-red configuration satisfies the constraints.
The same proof establishes QPC28 under this conditioning.
The record may involve arbitrary labeled edge copies, with no
degree or geometric restriction.

For a physical edge e, its rotated red parity \(p_e=j_e\bmod2\)
satisfies
\[
 \prod_{i\text{ copy of }e}\sigma_i=(-1)^{N_e-j_e}.
 \tag{QPC33}
\]
Thus every reveal \(p_e=N_e\bmod2\), and every collection of such
reveals, is permitted. Revealing individual copies to be red is
permitted as well.

An opposite-parity reveal imposes a negative product, which is
not of type QPC27. On QPM's unit-current theta graph, revealing a
third path edge to be blue leaves the other two path colors opposite
and equiprobable. Their distinct interior marked covariance is
exactly \(-M_2^2\). QPC28 therefore must not be upgraded to arbitrary
partial parity records. Nor does its proof provide an exploration
that encounters only permitted records.

### 7.2 The unfavorable-event error is removed

Let \(\mu_0\) be the total-current law of
\(\mathsf P^{xy}\otimes\mathsf P^0\) in a finite volume.
QSC4 gives
\[
 E_{\mu_0}T_{uv}
 =\frac{G(u,v)\langle\varphi_x\varphi_u\varphi_v\varphi_y\rangle}
        {G(x,y)}.
\]
Combining QPC1 with the inherited quartic Wick upper bound yields
\[
 \boxed{\quad
 E_{\mu_0}(Y_uY_v)
 \le
 G(u,v)^2+
 \frac{G(u,v)}{G(x,y)}
       [G(x,u)G(v,y)+G(x,v)G(u,y)].
 \quad}
 \tag{QPC34}
\]
There is no exceptional-current probability or negative-parity
covariance term in this estimate. It replaces the weaker bounds
QCA29, QPM30--QPM31 on their finite-volume domain.

More generally, summing QPC31 over the same base total-current law
gives
\[
 E_{\mu_0}\prod_{u\in U}Y_u
 \le
 \frac{\langle\varphi^{A_1(U)}\rangle
       \langle\varphi^{A_2(U)}\rangle}{G(x,y)}.
 \tag{QPC35}
\]
The definition of the raw-current weights pays this equality for
\(E(W_U/W_0)\); it is not a factorization hypothesis for the Y's.
Usual Wick bounds may subsequently estimate the physical moments.

The pointwise coefficient inequality and QPC34--QPC35 hold in
every finite graph, uniformly in its size and positive couplings.
For repeated marked sites, retain the AQS moment-ratio estimates
instead of treating QPC35 as a new repeated-mark identity.

### 7.3 What has and has not been resolved

The unrestricted signed coefficient error, the degree/cycle
classification gap, and the unfavorable full-parity-mixture upper
error are now removed from the finite-current estimate. It is not
necessary to prove that every full parity-mixture covariance is
nonnegative separately: QPC28 establishes the complete covariance
directly, after retaining the radial integral.

Further applications still must identify their exact random
variable. AQS's raw splitting variable X and its conditional
expectation \(Y=E[X\mid N]\) are different. QPC34 controls the latter.
It must be used with the actual normalization and any diagonal
moment terms in a proposed concentration estimate. It does not
by itself discard a conditional variance of X.

Similarly, a finite-volume bound on globally conditioned Y is not
an automatic infinite-volume identification of that global
conditional expectation. Limits of the required laws, localization
of the observable, or a finite-volume-uniform argument must be
supplied when needed. One-fixed-source IIC uniqueness and the full
original Ising conformal limit are not asserted by this note.

## 8. Why direct finite color calculations suggested a false degree barrier

The following intermediate calculations are retained because they
explain why the continuous enlargement matters. They are not
remaining obstructions to QPC28.

Let
\(m_{r,s}=E_{\widetilde\rho_g^+}a^rb^s\) and
\(M_j=E_{\rho_g}\phi^j\), for even indices. If amplitudes are fully
integrated before enlarging the space, a vertex of even degree D,
including source ghost legs, has color factor
\[
 L_D(\sigma)
   =m_{k,D-k}\mathbf1_{\{\prod_i\sigma_i=+1\}},
 \qquad k=\#\{i:\sigma_i=+1\}.
 \tag{QPC36}
\]
Up to D=6 this has the elementary form
\(c_D\exp(K_D\sum_{i<j}\sigma_i\sigma_j)\) on the parity support,
where
\[
 K_4=\tfrac18\log\frac{m_{4,0}}{m_{2,2}}>0,\qquad
 K_6=\tfrac1{16}\log\frac{m_{6,0}}{m_{4,2}}>0.
 \tag{QPC37}
\]
Indeed
\(m_{4,0}-m_{2,2}=2M_2^2\) and
\(m_{6,0}-m_{4,2}=4M_4M_2\).
At marked degrees two and four, the conditional B mean given all
colors is a positive multiple of their sum:
\[
 E[B_z\mid\sigma]=c(d_z)\sum_{i\in I_z}\sigma_i,\qquad
 c(2)=M_2/2,\quad
 c(4)=\frac{M_4M_2}{M_4+3M_2^2}.
 \tag{QPC38}
\]
This already gives a degree-controlled arbitrary-cycle inequality,
but it does not reveal the full result.

At degree six put
\[
 p=\frac{m_{8,0}-m_{6,2}}{2m_{6,0}},\qquad
 q=\frac{m_{6,2}-m_{4,4}}{2m_{4,2}}.
\]
On its positive-parity support the exact conditional mean is
\[
 E[B\mid\sigma]
 =\frac{p+5q}{16}\sum_i\sigma_i
   +\frac{p-3q}{32}\sum_{i<j<k}\sigma_i\sigma_j\sigma_k.
 \tag{QPC39}
\]
For \(v=(8g)^{-1}\downarrow0\), \(p,q\to1\), so the cubic coefficient
tends to \(-1/16\). There is therefore no representation of this
local function on its parity support as a polynomial with
nonnegative color-monomial coefficients: symmetrizing any such
representation would make the degree-one and degree-three
coefficients nonnegative, with degree five identified with degree
one by parity, contrary to QPC39.

At D=8 the complete symmetric logarithmic weight on the parity
support has a four-spin coefficient
\[
 K_4^{(8)}
   =\frac1{128}\log
           \frac{m_{8,0}m_{4,4}^{\,3}}{m_{6,2}^{\,4}}.
 \tag{QPC40}
\]
To see this, at red counts 8,6,4 the pair sums are 28,4,-4,
and the four-spin sums are 70,-10,6. Eliminating the constant
and the pair coefficient gives QPC40.

For completeness, the large-g signs above follow directly from
the radial Laplace limit. With \(v=(8g)^{-1}\),
\((r-1)/\sqrt v\) converges in all fixed moments to a standard
normal under the positive radial prior. Setting
\(r=1+\sqrt v\,z\) gives exponent
\(-z^2/2-\sqrt v\,z^3/2-vz^4/8\). On \(r\ge1/2\), it is bounded
above by a negative constant times \(z^2\); the remaining radial
region has exponentially small mass. Thus the stated moment
passage follows by dominated convergence and tail truncation.

For two independent radial variables, with probability one-half
the large rotated amplitude is \((r_1+r_2)/\sqrt2\) and the small
one is \(|r_1-r_2|/\sqrt2\), and with probability one-half the roles
are exchanged. This gives
\[
 m_{6,0}=4(1+o(1)),\quad m_{4,2}=2v(1+o(1)),\quad
 m_{8,0}=8(1+o(1)),
\]
\[
 m_{6,2}=4v(1+o(1)),\qquad m_{4,4}=12v^2(1+o(1)).
 \tag{QPC41}
\]
Hence
\[
 K_4^{(8)}=\tfrac1{128}\log(54v^2)+o(1)<0
\]
for sufficiently large g. The direct color interaction and direct
observable cones both contain negative terms. The exact continuous
height enlargement avoids those cones: its interactions are positive,
and its complete conditional marked function is increasing by QPC19.
Thus neither direct negative coefficient is a counterexample to the
unrestricted association theorem.

A preliminary floating-point search examined 1,206 four-vertex
currents with edge multiplicities in \(\{0,1,2,3,4\}\), exactly two
odd-degree sources, positive vertex degrees, \(d_z+A_z\le6\), and
at least one degree-six nonsource mark. The two nonsource vertices
were marked. At \(g=0.1,1,10,100\), no negative full covariance was
found in its 4,824 evaluations. It used one-site SciPy quadrature,
the finite rotated-moment formula QPM32, and exhaustive admissible
red counts, run through uv. This was not interval-certified.
The unrestricted theorem is proved above and does not rely on the
search or on extrapolation from a finite graph catalogue.

