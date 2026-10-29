# Replica products above the square-integrability threshold

Date: 2026-10-29, UTC. Eleventh exploration batch, starting at main
1561a78047895d1c7b1fb505cf9f956014ef1dc8. The root guide and full
unit entry were read. Other units remain read-only. These are new
author derivations from the explicit inputs below, without independent
review, formal certification, or a literature-priority claim.

## 1. Result and the hypothesis that is still required

Keep the prescribed critical nearest-neighbor Ising free state in
three dimensions and independent original replicas. Write
\[
 G(z)=E\sigma_0\sigma_z,\qquad
 C(R)=\sum_{|z|_2\le R}G(z),\qquad
 \chi_R=\sum_{|z|_\infty\le R}G(z),\qquad
 B_R=\sum_{|z|_\infty\le R}G(z)^2 .
 \tag{PI1}
\]
The main hypothesis of Sections 2--7 is actual radial regular
variation along all real scales:
\[
 \boxed{\quad C\in {\rm RV}_\rho,\qquad 3/2<\rho\le2.\quad}
 \tag{PI2}
\]
Neither this premise nor its exponent is proved here. It is the
strictly super-endpoint branch of the radial criterion in GC.
No pointwise asymptotic, angular limit, rotation invariance, or
uniqueness of the magnetic limit is added to (PI2).

Use the magnetic and product normalizations
\[
 \Psi_R^a(f)=\frac{\sum_xf(x/R)\sigma_x^a}{\sqrt{R^3C(R)}},
 \qquad
 Y_R^{ab}(f)=\frac1{C(R)}
               \sum_xf(x/R)\sigma_x^a\sigma_x^b,\quad a\ne b .
 \tag{PI3}
\]
The conclusions are as follows.

1. MMS cone monotonicity and (PI2) give a quantitative weighted
   spatial \(L^2\) translation estimate for the rescaled two-point
   kernel. For every
   \[
          0<\kappa<\rho-3/2,
   \tag{PI4}
   \]
   a suitable positive smoother at physical scale \(\epsilon\)
   approximates \(Y_R^{ab}(f)\), in its original replica coupling,
   with \(L^2\) error at most
   \(C_{f,\kappa}(\epsilon+R^{-1})^\kappa\).
2. Along every subsequence on which the actual magnetic fields
   converge to \(\Phi^a\), the complete finite array
   \((\Psi_R^a,Y_R^{ab})\) converges jointly in tempered
   distributions, with every fixed Schwartz mixed moment, to
   \[
                 (\Phi^a,Z^{ab}),\qquad Z^{ab}=\Phi^a\Phi^b .
   \tag{PI5}
   \]
   The product in (PI5) is defined by the \(L^2\) limit of products
   of separately mollified independent fields. The proof identifies
   this product from the lattice itself; it is not an assumed
   multiplication operation on arbitrary distributions.
3. Along the same subsequence the rescaled two-point kernel has a
   strong weighted \(L^2\) limit \(K\), determined by the magnetic
   covariance. The canonical bubble normalization has a definite
   limit
   \[
   \frac{R^3B_R}{C(R)^2}\longrightarrow
                b(K):=\int_{[-1,1]^3}K(u)^2\,du>0 .
   \tag{PI6}
   \]
   Thus the canonical overlap tends to \(Z^{ab}/\sqrt{b(K)}\).
   In particular this branch has a positive limiting \(Q_R\),
   and its product retains a nonzero mixed moment with the
   constituent magnetic fields.

Section 8 treats a stronger, separate hypothesis: an actual magnetic
covariance limit with unit kernel \(|x-y|^{-2\Delta}\).
MMS then upgrades the weak covariance limit to a uniform pointwise
two-point asymptotic away from the origin. At \(\Delta=3/4\), this
pays the previously missing exact logarithmic bubble amplitude:
\[
                         B_R\sim4\pi c^{-4}\log R .
 \tag{PI7}
\]
Consequently the explicit logarithmically normalized overlap has
the unit-white-noise limit, jointly independent of actual magnetic
subsequential limits, by RO and RJ. At \(\Delta<3/4\), the
appropriately normalized overlap is the product in (PI5).
The unit-covariance hypothesis itself remains unproved.

## 2. The original-model inputs and a uniform kernel envelope

The monotonicity input is the following consequence of the
Messager--Miracle-Sole reflection inequality:
\[
 G(y)\le G(x)
 \quad\hbox{if}\quad
 x_1\ge0,\qquad y_1\ge x_1+\sum_{j>1}|y_j-x_j|.
 \tag{PI8}
\]
Coordinate reflections and permutations give the corresponding
statement in each coordinate direction. The precise form (PI8)
is written in footnote 6, equations (6.17)--(6.19), of
Aizenman--Duminil-Copin, arXiv:1912.07973v4. Their Section 5.1
and Proposition 5.1 give the underlying reflection comparison.
The use here is dimension three; no four-dimensional limit theorem
is imported.

The other spatial inputs are the original MMS mass upper bound
and sliding infrared bound already used in RM, MD and RO:
\[
 G(z)\le\frac{C_0\chi_{|z|_\infty}}{(|z|_\infty+1)^3}
 \quad(z\ne0),\qquad
 G(z)\le\frac{C_0\chi_N}{N^2|z|_\infty}
 \quad(|z|_\infty\ge N\ge1).
 \tag{PI9}
\]
Integer rounding changes constants only. The first inequality
also follows by averaging the comparison of Proposition 5.1
over a smaller cube. We retain \(G(0)=1\) separately.

Set
\[
 k_R(z)=\frac{R^3}{C(R)}G(z),
 \qquad
 K_R(u)=k_R(z)\quad\hbox{on }
                  \frac{z+[-1/2,1/2)^3}{R}.
 \tag{PI10}
\]
Choose \(0<\zeta<\rho-3/2\), and put
\[
 s=3-\rho+\zeta\in(1,3/2),\qquad
 \beta=3-2s=2(\rho-3/2-\zeta)\in(0,1),\qquad
 \kappa=\beta/2 .
 \tag{PI11}
\]
This realizes every exponent in (PI4).

Potter's bound for (PI2), the inclusions of a ball and a cube,
and (PI9) give, uniformly for all sufficiently large real \(R\),
\[
 0\le k_R(z)\le C_\zeta
 \begin{cases}
 ((|z|_\infty+1)/R)^{-s},&|z|_\infty\le R,\\
 (|z|_\infty/R)^{-1},&|z|_\infty\ge R .
 \end{cases}
 \tag{PI12}
\]
For the first line use
\(C(r)/C(R)\le C_\zeta(r/R)^{\rho-\zeta}\) for
\(1\le r\le R\), with the fixed-factor change \(r\mapsto\sqrt3r\).
The finitely many small radii, including zero, are paid by
\(C(R)\ge c_\zeta R^{\rho-\zeta}\).
For the second line use the sliding bound at \(N=\lfloor R\rfloor\)
and \(\chi_N/C(R)\le C_\zeta\).

For \(N\ge6\), define a weighted lattice norm by
\[
 \|h\|_{2,R,N}^2
       =R^{-3}\sum_z(1+|z|_\infty/R)^{-N}|h(z)|^2 .
 \tag{PI13}
\]
It is uniformly bounded for \(h=k_R\). More specifically,
\[
 R^{-3}\sum_{|z|_\infty\le rR}k_R(z)^2
                  \le C_\zeta(r+R^{-1})^\beta
                         \quad(0<r\le1),
 \tag{PI14}
\]
and the weighted tail outside \(|z|_\infty\ge AR\) is
\(O(A^{1-N})\) for \(A\ge1\).
The strict inequality \(s<3/2\) is the essential local
square-integrability condition. It fails at the radial endpoint.

## 3. MMS pays quantitative spatial translation

For every integer vector \(a\), with
\(h=|a|_1/R\le1/16\), we claim
\[
 \boxed{\quad
 \|k_R(\,\cdot+a)-k_R\|_{2,R,N}^2
                         \le C_{\zeta,N}(h+R^{-1})^\beta .
 \quad}
 \tag{PI15}
\]
The case \(a=0\) is immediate. Otherwise put \(m=|a|_1\ge1\).
The region \(|z|_\infty\le8m\), together with its translate,
costs \(O((h+R^{-1})^\beta)\) by (PI14).

On a dyadic annulus \(rR\le|z|_\infty<2rR\), \(r\ge8h\),
divide into the six choices of a dominant coordinate and its
sign. Reflect and permute so that the chosen coordinate is
the first one and \(z_1\ge rR\). Equation (PI8) gives
\[
 k_R(z+me_1)\le k_R(z+a),k_R(z)\le k_R(z-me_1).
 \tag{PI16}
\]
The endpoints still have positive first coordinate. Hence the
absolute difference is bounded by the nonnegative difference
of the two extreme terms in (PI16).

Enlarge the sector to the slab
\[
       rR\le z_1\le2rR,\qquad |z_j|\le2rR\quad(j>1).
 \]
For each fixed transverse coordinate, summing
\(k_R(z-me_1)-k_R(z+me_1)\) along the first coordinate
telescopes to at most \(2m\) values at the inner face;
the subtracted outer-face sum is nonnegative. All remaining
arguments have radius comparable to \(rR\).
For \(r\le1\), (PI12) therefore gives
\[
 R^{-3}\!\!\sum_{rR\le|z|_\infty<2rR}
               |k_R(z+a)-k_R(z)|\le C_\zeta h r^{2-s}.
 \tag{PI17}
\]
At every site the difference is at most \(C_\zeta r^{-s}\).
Multiplying (PI17) by this maximum yields an \(L^2\)
annulus cost \(C_\zeta h r^{2-2s}\).
Because \(2-2s<0\), its dyadic sum from \(r\asymp h\)
to one is \(O(h^{3-2s})=O(h^\beta)\).

For \(r\ge1\), repeat the argument with the second line of
(PI12). The unweighted \(L^2\) annulus cost is \(O(h)\);
the weight in (PI13) makes its dyadic sum \(O(h)\), which
is at most \(O(h^\beta)\) for \(h\le1\).
This proves (PI15).

For the step kernels in (PI10), an arbitrary real translation
is an integer-cell translation followed by at most one cell
in each coordinate. Integrating over cells expresses the
last differences as convex combinations of adjacent-cell
differences. The weights at points within \(1/R\) are comparable.
Thus (PI15) also implies
\[
 \int(1+|u|_\infty)^{-N}
       |K_R(u+v)-K_R(u)|^2\,du
                    \le C_{\zeta,N}(|v|_1+R^{-1})^\beta
                 \quad(|v|_1\le1/32).
 \tag{PI18}
\]
Together with (PI14) and the uniform weighted tail, this
gives precompactness of \(K_R\), as \(R\to\infty\), in
weighted \(L^2\). One can first apply the usual translation
compactness criterion on a fixed box, and then let that box
grow. The finitely many small \(R\)'s play no role.

The proof has not differentiated \(G\), assumed a pointwise
power law, or averaged away angular dependence. It uses the
actual cone monotonicity to pay the spatial oscillation.

## 4. A positive Fourier smoother and an exact overlap error

Choose a fixed nonnegative even
\(\eta\in C_c^\infty(\mathbb R^3)\) with integral one.
For \(m=\epsilon R\ge1\), define lattice probabilities
\[
 u_m(z)=\frac{\eta(z/m)}{\sum_y\eta(y/m)},\qquad
 p_m=u_m*\widetilde u_m,\qquad
 \nu_m=p_m*p_m,\qquad \widetilde u_m(z)=u_m(-z).
 \tag{PI19}
\]
Choose \(\eta\) positive near zero, so its denominator is nonzero.
All these kernels have support of radius \(O(m)\).
The multiplier \(a_m=\widehat p_m=|\widehat u_m|^2\)
satisfies \(0\le a_m\le1\). In particular \(p_m\) is
nonnegative, symmetric, and has a nonnegative Fourier multiplier.
The measure \(\nu_m\) is symmetric, has mean zero, and has
second moment \(O(m^2)\).

Use exactly the same original spin configurations to define
\[
 Y_{R,\epsilon}^{ab}(f)
   =\frac1{C(R)}\sum_xf(x/R)
                (p_m*\sigma^a)_x(p_m*\sigma^b)_x .
 \tag{PI20}
\]
Let \(\mu_G\) be the positive spectral measure of \(G\),
normalized by \(G(z)=\int e^{ip\cdot z}\,d\mu_G(p)\).
For real Schwartz \(f\), let
\(\widehat f_R(t)=\sum_xf(x/R)e^{it\cdot x}\).
Independence of the two replicas gives the exact identity
\[
 \begin{split}
 E|Y_R^{ab}(f)-Y_{R,\epsilon}^{ab}(f)|^2
   =\frac1{C(R)^2}\iint
       |\widehat f_R(p+q)|^2
       |1-a_m(p)a_m(q)|^2\,d\mu_G(p)d\mu_G(q).
 \end{split}
 \tag{PI21}
\]
Since \((1-u)^2\le1-u^2\) for \(0\le u\le1\),
\[
 E|Y_R^{ab}(f)-Y_{R,\epsilon}^{ab}(f)|^2
                 \le E|Y_R^{ab}(f)|^2
                          -E|Y_{R,\epsilon}^{ab}(f)|^2 .
 \tag{PI22}
\]
This variance comparison is valid also for signed \(f\).
Choosing a smoother with a nonnegative multiplier is what
makes this useful inequality available.

Write
\[
 S_{R,f}(u)=R^{-3}\sum_xf(x/R)f(x/R-u).
 \tag{PI23}
\]
Every Schwartz seminorm of \(S_{R,f}\), with any fixed number
of derivatives, is bounded uniformly for \(R\ge1\).
The variance difference on the right of (PI22) is exactly
\[
 R^{-3}\sum_z S_{R,f}(z/R)
                  \{k_R(z)^2-(k_R*\nu_m)(z)^2\}.
 \tag{PI24}
\]
Use the identity
\[
 k^2-(k*\nu)^2
       =[k^2-k^2*\nu]+[k^2*\nu-(k*\nu)^2].
 \tag{PI25}
\]
In the first term of (PI25), move the convolution onto
\(S_{R,f}\). Symmetry of \(\nu_m\) cancels the first derivative.
Taylor's formula, its second moment, and the uniform
Schwartz bounds in (PI23) show that its absolute contribution
to (PI24) is at most
\[
                          C_f\epsilon^2\|k_R\|_{2,R,N}^2 .
 \tag{PI26}
\]
Weights before and after the convolution are uniformly comparable
for sufficiently small fixed \(\epsilon\).

The second bracket of (PI25) is the pointwise variance
\[
 k^2*\nu-(k*\nu)^2
       =\tfrac12 E_{a,b\sim\nu}
                           [k(\,\cdot-a)-k(\,\cdot-b)]^2 .
 \tag{PI27}
\]
Bound \(|S_{R,f}|\) by a Schwartz weight. All shifts here
have size \(O(\epsilon R)\), so (PI15), including the
harmless weight translations, bounds this contribution
by \(C_{f,\zeta}(\epsilon+R^{-1})^\beta\).
Equations (PI22)--(PI27) prove
\[
 \boxed{\quad
 \|Y_R^{ab}(f)-Y_{R,\epsilon}^{ab}(f)\|_2
                    \le C_{f,\kappa}(\epsilon+R^{-1})^\kappa .
 \quad}
 \tag{PI28}
\]
Initially take \(\epsilon\) sufficiently small, depending
only on the fixed support of \(\eta\), and \(R\ge1/\epsilon\).
This is the regime needed for the double limit.
The finitely many pair labels share the same estimate.

## 5. Identifying the limiting covariance without angular assumptions

The bounds (PI12) give a uniform Schwartz-seminorm bound
for \(E|\Psi_R(f)|^2\). The original Ising Wick upper bound
then gives all fixed higher magnetic moments. The same
seminorm tightness criterion as in RO Section 4 makes
\(\Psi_R\) tight in \(\mathcal S'\).

Select any actual magnetic subsequence
\(\Psi_{R_j}\Rightarrow\Phi\). Independent replicas have
independent copies \(\Phi^a\) as their joint magnetic limit.
Uniform fourth moments make the covariances converge.
Every further subsequence admits, by Section 3, a strong
weighted \(L^2\) limit of \(K_{R_j}\).
Riemann summation in the covariance identity gives
\[
 E\Phi(f)\Phi(g)
             =\iint f(x)g(y)K(x-y)\,dx\,dy .
 \tag{PI29}
\]
The grid-to-step error is \(o(1)\): take first compact smooth
probes, use their uniformly bounded first derivatives and
the local \(L^1\) bound in (PI12), and then use Schwartz tails.

Equation (PI29) identifies \(K\) uniquely as a distribution.
Indeed the functions \(f*\widetilde g\) determine a
distribution, by taking \(g\) to be a smooth approximate
identity. Thus all further kernel limits coincide, and
the entire selected magnetic subsequence satisfies
\[
             K_{R_j}\longrightarrow K
       \quad\hbox{strongly in weighted }L^2 .
 \tag{PI30}
\]
The limit is nonnegative, even, and inherits the cubic
symmetries. It need not be assumed radial. Its normalization is
\[
                         \int_{|u|_2\le1}K(u)\,du=1 .
 \tag{PI31}
\]
To see this, compare the step integral with
\(C(R)/C(R)=1\). The cells crossing the unit sphere have
vanishing total mass, since (PI12) is uniformly bounded
near that sphere. Local \(L^1\) convergence then proves
(PI31). The same reasoning works for cube boundaries.

Strong \(L^2\), (PI14), and the boundary observation give
\[
 \frac{\chi_{R_j}}{C(R_j)}\longrightarrow
            a(K):=\int_{[-1,1]^3}K(u)\,du,\qquad
 \frac{R_j^3B_{R_j}}{C(R_j)^2}\longrightarrow b(K).
 \tag{PI32}
\]
Both limits are finite and strictly positive; in particular
the unit ball is contained in the cube and has \(K\)-mass one.
Consequently
\[
                  Q_{R_j}=\frac{\chi_{R_j}^2}{R_j^3B_{R_j}}
                         \longrightarrow\frac{a(K)^2}{b(K)}>0 .
 \tag{PI33}
\]
This determines the bubble amplitude from an actual magnetic
covariance subsequence. It does not require a unique
magnetic law or declare that all subsequences have the same
angular covariance. If the magnetic covariance has a unique
full limit, then the limits in (PI32)--(PI33) are full limits.

## 6. The continuum product and its recovery from the lattice

Let \(\varrho=\eta*\widetilde\eta\), with
\(\varrho_\epsilon(x)=\epsilon^{-3}\varrho(x/\epsilon)\).
For independent limiting magnetic fields define, initially,
\[
 I_\epsilon^{ab}(f)=
       \int f(x)(\Phi^a*\varrho_\epsilon)(x)
                     (\Phi^b*\varrho_\epsilon)(x)\,dx .
 \tag{PI34}
\]
For compactly supported smooth \(f\), this is an ordinary
integral of smooth random functions. Schwartz tests follow
by the uniform tail estimates below.

At fixed positive \(\epsilon,\delta\), replica independence
and (PI29) give
\[
 E I_\epsilon^{ab}(f)I_\delta^{ab}(g)
   =\iint f(x)g(y)
       [(K*\varrho_\epsilon*\varrho_\delta)(x-y)]^2\,dx\,dy .
 \tag{PI35}
\]
Approximate identities converge in local \(L^2\), and the
weighted bounds pay the Schwartz tails. The right side tends
to \(\iint f(x)g(y)K(x-y)^2\,dx\,dy\) as
\(\epsilon,\delta\downarrow0\).
It follows by expanding the square of a difference that
\(I_\epsilon^{ab}(f)\) is Cauchy in \(L^2\). Define
\[
 Z^{ab}(f)=L^2\!-\!\lim_{\epsilon\downarrow0}I_\epsilon^{ab}(f),
 \qquad
 E Z^{ab}(f)Z^{ab}(g)
      =\iint f(x)g(y)K(x-y)^2\,dx\,dy .
 \tag{PI36}
\]
The same mixed-mollifier identity proves independence of
the chosen smooth approximate identity. The resulting
distribution is measurable with respect to the pair of
magnetic fields: take an almost surely convergent subsequence
of the \(L^2\) approximations for a countable dense set of tests.
This construction uses distinct independent replicas.
It makes no assertion about the square of one field.

For fixed \(\epsilon>0\), lattice smoothing and continuum
smoothing agree:
\[
 \begin{split}
 Y_{R,\epsilon}^{ab}(f)
  -\int f(x)(\Psi_R^a*\varrho_\epsilon)(x)
                     (\Psi_R^b*\varrho_\epsilon)(x)\,dx
                          \longrightarrow0
                   \quad\hbox{in every fixed }L^p .
 \end{split}
 \tag{PI37}
\]
Here \(\Psi_R\) is the literal atomic tempered distribution
from (PI3). To justify (PI37), first take compact smooth
\(f\). At a lattice point, Poisson summation for the fixed
smooth compact kernel shows
\[
 p_{\epsilon R}(z)
            =R^{-3}\varrho_\epsilon(z/R)+O_{\epsilon,A}(R^{-A})
 \]
for every \(A\), uniformly in the \(O_\epsilon(R^3)\)
points of its support. The normalization in \(u_m\) has
the same super-polynomial accuracy. Since \(|\sigma_x|\le1\),
choosing \(A\) large pays the coefficient replacement even
before expectation.

The remaining expression is a Riemann sum of the product
of two smoothed magnetic fields. At fixed \(\epsilon\),
their derivatives of every fixed order have uniformly bounded
moments, by the magnetic Wick bound applied to derivatives
of the smooth kernel. The integral-versus-grid error on a
compact set is therefore \(O_{\epsilon,f,p}(R^{-1})\).
For Schwartz \(f\), truncate first and use the corresponding
uniform weighted moment bounds; this proves (PI37).

For compact \(f\), the continuum expression in (PI37)
is a continuous functional of two tempered distributions:
convolution with a fixed compact smooth function is
continuous into smooth functions on each compact set.
The magnetic subsequence therefore gives, jointly with
all magnetic probes,
\[
                   Y_{R_j,\epsilon}^{ab}(f)
                           \Rightarrow I_\epsilon^{ab}(f)
                   \quad(\epsilon>0\hbox{ fixed}).
 \tag{PI38}
\]
Combine (PI28), (PI36), and (PI38), sending first
\(j\to\infty\) and then \(\epsilon\downarrow0\).
This identifies every finite collection of overlap probes
jointly with the magnetic fields as the products \(Z^{ab}\).

## 7. Tightness, all moments, and retained magnetic dependence

For any nonnegative finite source \(w\), the original Ising
Wick bound and replica independence give RO8:
\[
 E\left|\sum_xw_x\sigma_x^a\sigma_x^b\right|^{2m}
       \le[(2m-1)!!]^2
                  \left(\sum_{x,y}w_xw_yG(x-y)^2\right)^m .
 \tag{PI39}
\]
For signed sources use absolute weights. The identical
inequality holds with each spin replaced by \(p_m*\sigma\):
expand the positive convolution in the original Wick bound.
Its two-point function is \(G*\nu_m\).
The envelopes above uniformly bound the corresponding
variances, and hence all fixed moments, for both
\(Y_R(f)\) and \(Y_{R,\epsilon}(f)\).

These bounds have the form
\(E|Y_R(f)|^2\le C p_M(f)^2\), \(M>3\), and the same
holds for the magnetic field. They give joint
\(\mathcal S'\) tightness by the seminorm criterion used
in RO. Alternatively RO's canonical overlap tightness
applies because (PI12)--(PI14) uniformly bound
\(R^3B_R/C(R)^2\).
Each finite set of pair labels is therefore jointly tight.
The preceding identification of all probes proves (PI5)
as a convergence of tempered distributions.

Uniform moments of arbitrary fixed order make all fixed
Schwartz mixed moments uniformly integrable. They also
upgrade the smoothing error in (PI28) to convergence
in each fixed \(L^p\), by interpolation with a higher
moment. Thus the joint distributional limits and every
fixed mixed moment agree.

The relation to the canonical normalization is exact:
\[
 \mathcal O_R^{ab}(f)
      =\frac{Y_R^{ab}(f)}{\sqrt{R^3B_R/C(R)^2}}
         \Rightarrow\frac{Z^{ab}(f)}{\sqrt{b(K)}} .
 \tag{PI40}
\]
The product here retains dependence on the magnetic fields.
For example independence of replicas and (PI29)--(PI36)
give
\[
 E[Z^{ab}(f)\Phi^a(g)\Phi^b(h)]
      =\int f(x)(K*g)(x)(K*h)(x)\,dx .
 \tag{PI41}
\]
Choose nonnegative smooth compact \(f,g,h\) with overlapping
regions that see the positive mass in (PI31). The right
side is strictly positive. Since \(EZ^{ab}(f)=0\), this
rules out independence of this overlap from the joint
constituent magnetic fields. It does not by itself assert
that every one-dimensional overlap marginal is non-Gaussian.

The condition (PI2) therefore gives an actual product law
on each magnetic subsequence, whereas the \(Q_R\to0\)
branch of RO/RJ/CP gives independent white noises.
No contradiction is present: (PI33) excludes \(Q_R\to0\)
under the strictly super-endpoint premise.

## 8. A unit covariance limit pays the pointwise and bubble amplitudes

This section assumes an actual full covariance scaling, stronger
than (PI2). Suppose \(c>0\), \(1/2\le\Delta\le3/4\), and,
for all real Schwartz \(f,g\), along all real \(R\to\infty\),
\[
 \begin{split}
 &c^2R^{-2(3-\Delta)}
       \sum_{x,y}f(x/R)g(y/R)G(x-y)\\
 &\hspace{20mm}\longrightarrow
       \iint f(x)g(y)|x-y|^{-2\Delta}\,dx\,dy .
 \end{split}
 \tag{PI42}
\]
This is a two-point premise, not a claim that a full magnetic
law has already been constructed. A magnetic subsequence is
needed only for the product-law identification.

### 8.1 Weak covariance convergence determines the positive kernel measure

Introduce the locally finite positive measures
\[
       \nu_R=c^2R^{2\Delta-3}
                         \sum_zG(z)\delta_{z/R}.
 \tag{PI43}
\]
For compact smooth \(f,g\), put
\[
 A_{R,f,g}(u)=R^{-3}\sum_xf(x/R)g(x/R-u),
 \qquad A_{f,g}(u)=\int f(x)g(x-u)\,dx .
 \]
The left side of (PI42) is exactly
\(\int A_{R,f,g}\,d\nu_R\).
For any fixed compact set of displacements choose nonnegative
compact smooth \(f=g\) that are positive on a sufficiently
large ball. Their discrete autocorrelation has a uniform
positive lower bound on that set for large \(R\).
Equation (PI42) thus bounds the local masses of \(\nu_R\).
Uniform Riemann convergence \(A_{R,f,g}\to A_{f,g}\),
on their common compact support, now gives convergence
against every \(A_{f,g}\).

To pass to an arbitrary compact smooth test \(h\), set \(f=h\)
and let \(g\) be a compact smooth approximate identity.
Then \(A_{h,g}\to h\) uniformly, with uniformly bounded
support. The just-proved local mass bound pays the
approximation uniformly in \(R\). Hence
\[
                     \nu_R\ \longrightarrow\
                       |u|^{-2\Delta}\,du
                   \quad\hbox{vaguely on }\mathbb R^3 .
 \tag{PI44}
\]
All limiting compact boundaries of zero Lebesgue measure
are therefore continuity sets. In particular,
\[
 C(R)\sim
       \frac{4\pi}{c^2(3-2\Delta)}R^{3-2\Delta}.
 \tag{PI45}
\]
This already supplies (PI2) when \(\Delta<3/4\).

### 8.2 MMS upgrades the weak limit to pointwise convergence

Here the positivity and cone monotonicity of the actual
lattice correlations do more than weak convergence alone.
Let \(z/R\) range over a compact set away from the origin.
Choose a coordinate of maximum absolute size and reflect
it to be positive. Passing to a subsequence if necessary,
this is one fixed coordinate, and \(z/R\to u\ne0\).
For sufficiently small fixed \(\delta>0\), consider cubes
of half-side \(\delta\) centered at
\[
                    z/R-3\delta e_i,\qquad
                    z/R+3\delta e_i .
 \tag{PI46}
\]
All first coordinates in the backward cube remain positive.
For each lattice point \(y\) in that cube, (PI8) compares
\(G(y)\ge G(z)\): the first-coordinate gap is at least
\(2\delta R\), and the sum of the other two gaps is
at most \(2\delta R\).
Every lattice point in the forward cube similarly has
\(G(y)\le G(z)\).

Averaging these comparisons sandwiches
\(c^2R^{2\Delta}G(z)\) between the corresponding averages
of \(\nu_R\), divided by the scaled lattice point count
of each cube. That count tends to \((2\delta)^3\).
By (PI44), the moving cubes have the integrals of
\(|v|^{-2\Delta}\) as their limits: their centers converge,
and their boundaries have zero limiting mass.
Send first \(R\to\infty\), then \(\delta\downarrow0\).
Continuity of the limiting density at \(u\) gives
\[
 \boxed{\quad
 \sup_{z/R\in A}
    |c^2R^{2\Delta}G(z)-|z/R|_2^{-2\Delta}|
                 \longrightarrow0
 \quad}
 \tag{PI47}
\]
for every compact \(A\subset\mathbb R^3\setminus\{0\}\).
Uniformity follows by contradiction, extracting a convergent
subsequence of offending directions in that compact set
and using the same comparison.

Because (PI42) holds at all real scales, we may take
\(R=|z|_2\) in (PI47). This proves the full directional
asymptotic
\[
 \boxed{\quad
        G(z)=c^{-2}|z|_2^{-2\Delta}(1+o(1)),
        \quad |z|_2\to\infty,
        \quad\hbox{uniformly in direction}.
 \quad}
 \tag{PI48}
\]
The pointwise input is therefore derived from the actual
covariance premise and MMS, rather than inserted as an
additional hypothesis. This derivation also applies at
\(\Delta=3/4\); it needs no local \(L^2\) control of the
limiting squared kernel there.

### 8.3 The exact normalizations on the two branches

If \(\Delta<3/4\), summing (PI48) and treating a fixed
inner ball separately gives
\[
 \boxed{\quad
 B_R\sim c^{-4}R^{3-4\Delta}
                J_{4\Delta},\qquad
 J_\alpha:=\int_{[-1,1]^3}|u|_2^{-\alpha}\,du .
 \quad}
 \tag{PI49}
\]
The singularity is integrable since \(4\Delta<3\).
For a Euclidean ball cutoff, the coefficient is instead
\(4\pi c^{-4}/(3-4\Delta)\).
Likewise \(\chi_R\sim c^{-2}J_{2\Delta}R^{3-2\Delta}\)
and \(Q_R\to J_{2\Delta}^2/J_{4\Delta}>0\).

Suppose now that the unit-covariance magnetic fields
\[
             \widehat\Psi_R^a(f)
                   =cR^{-(3-\Delta)}\sum_xf(x/R)\sigma_x^a
 \]
converge along some actual subsequence to \(\widehat\Phi^a\).
Equations (PI45) and (PI5), including the deterministic
normalization conversion, give
\[
 \boxed{\quad
 c^2R^{-(3-2\Delta)}
           \sum_xf(x/R)\sigma_x^a\sigma_x^b
                \Rightarrow
                    (\widehat\Phi^a\widehat\Phi^b)(f),
                \qquad \Delta<3/4 .
 \quad}
 \tag{PI50}
\]
Convergence is joint with the magnetic fields and with all
fixed Schwartz mixed moments. No additional amplitude is
left in this product normalization.

At \(\Delta=3/4\), (PI48) instead gives (PI7).
For completeness the reference lattice sum obeys
\[
       \sum_{0<|z|_\infty\le R}|z|_2^{-3}
                            =4\pi\log R+O(1).
 \tag{PI51}
\]
Compare each unit cell outside a fixed ball with the
integral of \(|x|^{-3}\); the gradient error is summable.
A ball cutoff has coefficient \(4\pi\), and its difference
from the cube cutoff is bounded by the integral over the
annulus \(R\le|x|_2\le\sqrt3R\), hence is \(O(1)\).
The uniform relative error in (PI48), outside a fixed
large ball, is at most any prescribed \(\varepsilon>0\).
Its square contributes at most \(O(\varepsilon\log R)\).
The fixed inner ball contributes only \(O(1)\).
Divide by \(\log R\) and then send \(\varepsilon\downarrow0\)
to prove (PI7).

Equations (PI45), (PI7), and the corresponding cube
mass asymptotic also give the sharper signal size
\[
                 Q_R\sim
                   \frac{J_{3/2}^2}{4\pi\log R}.
 \tag{PI52}
\]
RO and RJ therefore identify the full overlap array as
\[
 \boxed{\quad
 \frac{c^2}{\sqrt{4\pi}}\,
     R^{-3/2}(\log R)^{-1/2}
         \sum_xf(x/R)\sigma_x^a\sigma_x^b
                   \Rightarrow W^{ab}(f),
                  \qquad \Delta=3/4 .
 \quad}
 \tag{PI53}
\]
The \(W^{ab}\) are independent unit white noises for
distinct unordered pair labels. Convergence holds along
all real scales with all fixed Schwartz moments. Along
any actual magnetic subsequence they are jointly
independent of its constituent magnetic limits.
The product normalization without the factor
\((4\pi\log R)^{-1/2}\) is not tight for a nonzero
nonnegative test, by RO's fourth-moment and variance
argument. A same-field product is not being renormalized
or asserted to exist.

The exact coefficient in (PI53) is conditional on (PI42).
Radial regular variation at index \(3/2\) alone still
selects the canonical white-noise law but does not, by
this argument, select a numerical logarithmic amplitude.

## 9. Provenance, new contribution, and remaining task

Primary spatial input:

* Michael Aizenman and Hugo Duminil-Copin,
  [Marginal triviality of the scaling limits of critical 4D Ising
  and phi-four models](https://arxiv.org/abs/1912.07973),
  version 4; Section 5.1, Proposition 5.1, the sliding infrared
  estimate in Section 5.3, and footnote 6 near equations
  (6.17)--(6.19). The dimension-free reflection and spatial
  inequalities apply to the actual three-dimensional Ising
  law. The four-dimensional Gaussian theorem is not used.

Own-unit inputs and interfaces:

* [Radial mass normalization](radial-mass-normalization.md)
  and [Gaussian correlation rigidity](gaussian-correlation-rigidity.md)
  define the original Euclidean mass and its regular-variation
  criterion.
* [Mass-record density](mass-record-density.md) and
  [Replica overlap normalization](replica-overlap-normalization.md),
  especially RO Section 7, give the preceding bubble comparison
  and endpoint normalization obstruction.
* [Replica joint decoupling](replica-joint-decoupling.md)
  gives joint white-noise independence on \(Q_R\to0\) branches.
  [Replica characteristic propagation](replica-characteristic-propagation.md)
  provides the concurrent quantitative finite-array consequences.

The new step is the quantitative MMS translation estimate
(PI15), followed by the positive-multiplier variance identity
(PI21)--(PI28). Together they identify the lattice composite
as the actual mollified product of magnetic limits above
the radial endpoint. Strong kernel convergence then pays
the bubble amplitude on each magnetic covariance subsequence.
The separate weak-to-pointwise MMS argument pays the exact
logarithmic endpoint amplitude when the actual unit covariance
limit is given.

The note proves no regular-variation premise, no unit-covariance
limit, no uniqueness of the magnetic law, no scale-uniform
Binder floor, and no conformal or Osterwalder--Schrader limit.
Those remain the original research obligations. The product
and white-noise identifications specify what those covariance
branches would force in the unchanged replica observables.

## Twelfth-batch continuation: ranks at least three need no covariance premise

[Higher replica normalization](higher-replica-normalization.md),
HR1--HR46, proves unconditional joint white-noise limits for all
distinct products of at least three original replicas, normalized
by \((R^3B_{k,R})^{-1/2}\). The cubic Hardy estimate pays the
marginal contractions; ranks at least four have finite amplitudes
\(b_k=\sum G^k\) and pure \(b_k^{-1/2}R^{-3/2}\) normalization.
The higher noises are independent of every actual joint magnetic
and pair-overlap limit, including the dependent product branch
identified here. Cubic summability remains undecided without
an extra covariance premise. None of this removes the radial
or unit-covariance hypotheses of the present pair-product theorem.
