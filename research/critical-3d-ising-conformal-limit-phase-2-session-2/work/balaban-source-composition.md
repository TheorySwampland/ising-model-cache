# Exact composition of local source counterterms

Date: 2026-10-28 (America/Los_Angeles). Forward exploration from main
f3af2a10360d98855dff441eec50ba8e9c18fbc2. The root guide and the complete
unit ENTRY.md were read. This note advances the source side of the
Bałaban route. Its identities and estimates are author derivations;
no independent review, formal verification or literature novelty is
claimed.

## 1. Result and distinction from the preceding expansion

The local source polynomial in [fiber-counterterm.md](fiber-counterterm.md)
can be propagated through any finite nested sequence of separator
integrations without accumulating a truncation error in its coefficients.
The correct recursion integrates exponential polynomials in the algebra
of source Taylor coefficients through the chosen degree. In that algebra,
conditional integration, exponential and logarithm obey an exact
composition law.

There are three consequences beyond a one-stage scalar expansion.

1. Every mixed source coefficient through degree N is exact at every
   level, independently of the number or placement of intermediate
   grids. The recursion is local inside each coarse cell and is valid
   in an arbitrary signed real spin-source background.
2. The complete finite-source approximation and its full-spin
   reconstruction have an error determined by the terminal grid alone.
   Every fixed terminal-record weight is allowed. All response
   derivatives through degree N agree exactly at zero added source.
3. A remainder bound uniform in N permits N to grow logarithmically
   with inverse mesh. At pressure normalization this reaches physical
   block side ell = eta a^(1/10), with sufficiently small fixed eta,
   with an arbitrary prescribed power of a in the source error. The
   earlier fixed-N theorem required a strictly larger exponent.

This is a closed recursion for source coefficients carrying their
microscopic linear-source representation. It is not closure of a norm
ball of arbitrary nonlinear effective interactions. The exact
zero-source retained kernels are still used at each integration. Their
critical long-distance law, non-Gaussian lower response, normalization
and continuum uniqueness are not constructed by this theorem.

## 2. Setting and a joint complex source norm

Let mu_u be the original critical free Ising state tilted by a fixed
absolutely summable real spin source u. More generally the finite-cell
statements hold for any selected DLR state with real fields and the
same ferromagnetic pair couplings. Only its ordinary finite Ising
conditional kernels enter the proof. The constants below are independent
of u, including its signs and magnitude.

For m dividing M, use the nested separator sigma-algebras S_m and S_M
from [uniform-fiber-source.md](uniform-fiber-source.md), so S_M is a
sub-sigma-algebra of S_m. Set

\[
 X_i=\sum_x w_{i,x}\sigma_x,\qquad
 X(z)=\sum_{i=1}^kz_iX_i,\qquad z\in\mathbb C^k,
 \qquad w_i\in\ell^1(\mathbb Z^3;\mathbb R).
 \tag{BC1}
\]

Conditioning on S_m gives a product of finite interior laws, with
arbitrary signed boundary fields. For each interior I put

\[
 Y_{I,i}=\sum_{x\in I}w_{i,x}
       [\sigma_x-E_u(\sigma_x\mid S_m)],\qquad
 d_{I,i}^2=\sum_{x,y\in I}|w_{i,x}|
     G_I^{\mathrm f,0}(x,y)|w_{i,y}|.
 \tag{BC2}
\]

The public Ding--Song--Sun comparison, already stated with its exact
scope in UF1--UF7, gives for every separator record and every real t

\[
 E_u[e^{tY_{I,i}}\mid S_m]\le e^{t^2d_{I,i}^2/2}.
 \tag{BC3}
\]

For a joint complex source define

\[
 Q_I(z)=\sum_i|z_i|d_{I,i},\qquad
 q_m(z)=\sup_IQ_I(z),\qquad
 D_m(z)=\sum_IQ_I(z)^2.
 \tag{BC4}
\]

For the smooth profiles w_(i,x)=b_a f_i(ax), let
A(z)=sum_i |z_i| ||f_i||_H, where H is the sampled weighted source
space used in separator-response.md. The estimates underlying FC6,
followed by Minkowski in the cell index, give

\[
 D_m(z)\le C A(z)^2v_{a,m},\qquad
 q_m(z)\le C A(z)q_{a,m},
 \quad
 v_{a,m}=b_a^2a^{-3}m^2,\quad q_{a,m}=b_am^{5/2}.
 \tag{BC5}
\]

These constants do not grow with the number k of source directions.
The chosen weighted sum A(z), rather than a coordinate cube of fixed
side, specifies the joint source domain.

## 3. Joint analyticity and a remainder uniform in the degree

The scalar real exponential bound (BC3) implies
||Y_(I,i)||_Lp <= C sqrt(p) d_(I,i) for p>=1. For
L_I(z)=sum_i z_i Y_(I,i), Minkowski consequently gives

\[
 \|L_I(z)\|_{L^p}\le C\sqrt p\,Q_I(z),\qquad E_uL_I(z)=0.
 \tag{BC6}
\]

Expand exp(L_I) into its absolutely convergent power series. The
inequality p! >= (p/e)^p shows that, for Q_I(z) at most a universal
small r_0,

\[
 |E_ue^{L_I(z)}-1|
 \le\sum_{p\ge2}\frac{(C\sqrt p Q_I(z))^p}{p!}
 \le C Q_I(z)^2\le\tfrac12.
 \tag{BC7}
\]

Here and below conditional expectations are on the fixed record.
This proves a joint complex zero-free domain using only real
sub-Gaussian estimates. No complex-field correlation theorem is
assumed. The logarithm K_I(z) chosen to vanish at zero obeys
|K_I(z)| <= C Q_I(z)^2. Summing over cells yields

\[
 \Gamma_m(z;s):=\log E_u[e^{X(z)}\mid S_m=s]
  =\sum_i z_iE_u[X_i\mid S_m=s]+\sum_IK_I(z;s),
 \qquad
 \left|\sum_IK_I(z;s)\right|\le C D_m(z)
 \tag{BC8}
\]

when q_m(z)<=r_0. The sum converges normally on smaller domains by
(BC4); at fixed mesh absolute summability of the microscopic sources
also justifies direct finite-volume truncation. The displayed
logarithm is defined by this sum and its linear term. The conditional
MGF equals its exponential, so the branch is unambiguous.

Write J_N for Taylor truncation in the source coordinates to total
degree at most N, and set P_(m,N)=J_N Gamma_m. For a fixed z apply
Cauchy's estimate to

\[
 t\longmapsto
 \frac{\Gamma_m(tz;s)-t\sum_i z_iE_u[X_i\mid S_m=s]}{t^2}
\]

on the disk |t|<=r_0/q_m(z), with r_0 reduced once so its closed disk
lies in the preceding zero-free domain. This analytic function has
modulus at most C D_m(z). If rho=q_m(z)/r_0<1, summing its coefficient
tail gives the degree-uniform bound

\[
 \boxed{
 |\Gamma_m(z;s)-P_{m,N}(z;s)|
 \le \frac{C D_m(z)\rho^{N-1}}{1-\rho},
 \qquad N\ge1.
 }
 \tag{BC9}
\]

The constant C is independent of N, k, the boundary record, and the
real background u. If q_m(z)=0, the centered conditional source
vanishes and the remainder is zero. The usual fixed-order form
C_N A^(N+1) v q^(N-1) follows from (BC5), but (BC9) also permits an
order depending on a.

For completeness, the same analytic ball gives a useful mixed tensor
bound for n>=2:

\[
 |\kappa_u(X_a(f_1),\ldots,X_a(f_n)\mid S_m=s)|
 \le C n! C_1^n v_{a,m}q_{a,m}^{n-2}
       \prod_{i=1}^n\|f_i\|_{\mathcal H}.
 \tag{BC10}
\]

To see this, apply joint Cauchy to n source coordinates with radii
r_i=c/(n q_(a,m)||f_i||_H). On this polydisc (BC8) bounds the
centered logarithm by C v_(a,m)/q_(a,m)^2. Its z_1...z_n coefficient
is the mixed cumulant. The factor n^n is at most e^n n! and is
absorbed into (BC10). Zero source directions can be omitted. This
is an all-record tensor estimate, not a sign statement about the
tensor.

## 4. A finite source algebra and the exact composition theorem

At a fixed finite degree N let A_N be the commutative algebra of
polynomials in z_1,...,z_k modulo all monomials of total degree>N.
Let I_N be its ideal of polynomials with zero constant term. Every
P in I_N is nilpotent. Hence

\[
 \exp_NP=\sum_{r=0}^N\frac{P^r}{r!},\qquad
 \log_N(1+Q)=\sum_{r=1}^N\frac{(-1)^{r+1}Q^r}{r}
 \tag{BC11}
\]

are finite operations in A_N and are mutual inverses. Conditional
expectation is taken coefficient by coefficient. Initially the
coefficients are bounded functions of the spin configuration; this
remains true at every fixed mesh and degree. Thus every conditional
expectation below is defined.

For m dividing M and an S_m-measurable source polynomial define

\[
 \mathcal T^N_{m\to M}(P)
  =\log_N E_u[\exp_NP\mid S_M].
 \tag{BC12}
\]

The conditional expectation has constant term one, so its formal
logarithm exists without a probabilistic smallness assumption.
For m dividing M dividing L, the tower property and (BC11) give

\[
 \boxed{
 \mathcal T^N_{M\to L}\mathcal T^N_{m\to M}(P)
 =\log_NE_u[E_u[\exp_NP\mid S_M]\mid S_L]
 =\mathcal T^N_{m\to L}(P).
 }
 \tag{BC13}
\]

This is an exact equality in A_N. In particular, start at m_0=1,
where S_1 contains every spin and P_0(z)=X(z), and choose any finite
nested sequence

\[
 1=m_0\mid m_1\mid\cdots\mid m_J=M,
 \qquad P_{j+1}=\mathcal T^N_{m_j\to m_{j+1}}(P_j).
\]

Then

\[
 \boxed{P_j=J_N\log E_u[e^{X(z)}\mid S_{m_j}]
              =P_{m_j,N}\quad(0\le j\le J).}
 \tag{BC14}
\]

One may prove the equality to the analytic Taylor coefficients by
differentiating finite conditional partition functions at zero.
Equivalently, exponential, expectation and logarithm in (BC11)
are precisely their Taylor operations in the quotient algebra.
Terms of degree>N cannot generate terms of lower degree under any
of these operations. This proves (BC14) even if J and N depend on
the mesh, provided they are finite at each fixed mesh.

This algorithm does not evaluate exp(P_j) at a finite source and
declare the resulting nonlinear potential to satisfy the original
Ising inequalities. It retains only the prescribed Taylor
coefficients at each step. That distinction is what permits exact
composition with no unproved inequality for a nonlinear source.

## 5. Locality and the explicit coefficient recursion

The formal maps in (BC12) can be implemented separately in every
coarse interior. If m divides M, every fine interior lies in one
coarse interior, and the intermediate separator sites inside
different coarse interiors are conditionally independent given
S_M. Their conditional law is the actual marginal of the finite
Ising model in that coarse interior, with its outer separator
spins fixed.

Concretely, if T=Sigma_m intersect I is the intermediate separator
inside a coarse cell I, its density is proportional to the
exponential of its retained pair-edge and real-field terms times

\[
 \prod_{J\subset I\,\text{fine interior}}
 Z_J\bigl(u+\hbox{boundary field induced by }(\sigma_T,s)\bigr).
 \tag{BC15}
\]

This formula is only a description of the exact finite kernel; it
does not approximate those zero-source partition factors. A fine
source term attached to J depends only on its adjacent separator
spins. Consequently the exponential source factor and its
integration split by coarse cell. Taking the formal logarithm
preserves the additive decomposition into coarse-cell terms,
plus the direct linear source on S_M. Every resulting coefficient
depends only on that coarse cell's adjacent boundary record.

The joint law-of-total-cumulance formula makes all generated terms
explicit. For indices i_1,...,i_n and every set partition pi of
{1,...,n}, put

\[
 C_B=\kappa_u(X_{i_j}:j\in B\mid S_m).
\]

Differentiating (BC12) in the formal algebra gives

\[
 \boxed{
 \kappa_u(X_{i_1},\ldots,X_{i_n}\mid S_M)
 =\sum_{\pi}
  \kappa_u(C_B:B\in\pi\mid S_M).
 }
 \tag{BC16}
\]

For a partition with one block the outer cumulant means conditional
expectation. To verify the formula directly, expand the exponential
of the inner log-MGF: each block B corresponds to one derivative
falling on the same inner cumulant. The outer logarithm retains
the connected cumulant over those blocks, giving exactly one term
for each set partition. This derivation supplies the identity here
without an additional external theorem.

For one scalar source let M_m,V_m,T_m,Q_m denote its conditional
cumulants of orders 1 through 4, and let E_M and kappa_M refer to
conditioning on S_M. The first four equations are

\[
\begin{aligned}
 M_M&=E_MM_m,\\
 V_M&=E_MV_m+\operatorname{Var}_M(M_m),\\
 T_M&=E_MT_m+\kappa_{3,M}(M_m)
                  +3\operatorname{Cov}_M(M_m,V_m),\\
 Q_M&=E_MQ_m+\kappa_{4,M}(M_m)
      +4\operatorname{Cov}_M(M_m,T_m)
      +3\operatorname{Var}_M(V_m)
      +6\kappa_M(M_m,M_m,V_m).
\end{aligned}
 \tag{BC17}
\]

The joint second-order version preserves positive semidefiniteness:
the coarse conditional covariance matrix is the expected fine
conditional covariance matrix plus the covariance matrix of the
fine predictor. At fourth order the positive term
3 Var_M(V_m) is already present. Merely averaging the fine fourth
coefficient would miss that term and the three other generated
terms. No sign of the complete fourth coefficient is obtained by
this upper-bound argument.

Equations (BC13)--(BC17), together with the actual-model bound
(BC10) at every terminal cell size, give a quantitatively controlled
multiscale source recursion. They do not prove that every arbitrary
polynomial satisfying the same coefficient bounds lies in a class
preserved by (BC12). The microscopic linear-source representation
is retained as part of the hypothesis.

## 6. Finite-source reconstruction and exact response matching

Let F>=0 be S_M-measurable with 0<mu_u(F)<infinity, independent of
the added source z, and put mu_u^F=F mu_u/mu_u(F). Since F is
constant in every intermediate fiber, all preceding conditional
kernels and coefficient recursions are unchanged. For real z in
the domain of (BC9), let

\[
 E_N(z;s)=\Gamma_M(z;s)-P_{M,N}(z;s),\qquad
 |E_N(z;s)|\le\delta_N(z)
 :=\frac{C D_M(z)\rho^{N-1}}{1-\rho}.
 \tag{BC18}
\]

Draw the terminal separator with density proportional to
exp(P_(M,N)(z)) relative to its actual mu_u^F marginal, and
reconstruct the interior with the exact conditional kernel tilted
by the microscopic source X(z). The resulting full-spin law is

\[
 \frac{d\widetilde\mu_{z,N}^F}{d\mu_u^F}
  =\frac{\exp\{X(z)-E_N(z;S_M)\}}
           {E_{\mu_u^F}\exp P_{M,N}(z)}.
 \tag{BC19}
\]

One may reconstruct through the same nested sequence using its
exact source-tilted backward kernels; their composition is the
same terminal conditional kernel. Thus (BC19) depends on the
terminal polynomial and record, not on the inserted scales.

For the exact source law mu_z^F and the partition functions,
the elementary bounded-log-density interpolation used in FC18--FC19
gives

\[
\begin{aligned}
 \left|\log E_{\mu_u^F}e^{X(z)}
       -\log E_{\mu_u^F}e^{P_{M,N}(z)}\right|
      &\le\delta_N(z),\\
 D(\mu_z^F\Vert\widetilde\mu_{z,N}^F)
 +D(\widetilde\mu_{z,N}^F\Vert\mu_z^F)
      &\le\delta_N(z)^2,\\
 \|\mu_z^F-\widetilde\mu_{z,N}^F\|_{\rm TV}
      &\le\delta_N(z)/2.
\end{aligned}
 \tag{BC20}
\]

Indeed interpolate the retained exponent between P and P+E_N.
The second derivative of its log normalizer is a variance of E_N,
at most delta_N^2 because E_N lies in [-delta_N,delta_N]. The two
relative-entropy integrals have weights summing to one. Each
individual entropy is at most delta_N^2/2, and Pinsker gives the
TV constant. The common conditional reconstruction kernel preserves
the retained entropy identities. This proof requires no bound on
F's density or entropy.

There is also an exact finite-mesh statement. Since E_N has no
source Taylor coefficient of degree<=N,

\[
 J_N\log E_{\mu_u^F}e^{P_{M,N}(z)}
   =J_N\log E_{\mu_u^F}e^{X(z)}.
 \tag{BC21}
\]

For every fixed bounded spin observable A, (BC19) further implies

\[
 J_N E_{\widetilde\mu_{z,N}^F}A
     =J_N E_{\mu_z^F}A.
 \tag{BC22}
\]

At fixed mesh all sources and source-polynomial coefficients are
bounded, so expansion and expectation commute even for merely
integrable F. Equations (BC21)--(BC22) encode exact response
derivatives through degree N. Since P_(M,N)(z) is nonlinear in z,
its finite-source partition function is not asserted to be the MGF
of a new linear random field. These equalities also do not remove
the need for the exact source-dependent reconstruction kernel.

## 7. The limiting block exponent with a logarithmic counterterm order

Take a fixed joint source ball A(z)<=A and the actual pressure
normalization b_a=P^(-1)(a^3)<=C a^(9/4). Choose a terminal integer
grid size M comparable to eta a^(-9/10), with eta>0 fixed and small.
A dyadic choice within a factor two is sufficient for an arbitrarily
refined dyadic schedule. Its physical size is

\[
 \ell=aM\asymp\eta a^{1/10},\qquad
 v_{a,M}\le C\eta^2a^{-3/10},\qquad
 q_{a,M}\le C\eta^{5/2}.
 \tag{BC23}
\]

Choose eta small enough, depending on A and the fixed source norm,
that q_M(z)/r_0<=rho_*<1 throughout that ball. Then (BC9) gives

\[
 \sup_{s,A(z)\le A}|E_N(z;s)|
 \le C_A a^{-3/10}\rho_*^{N-1}.
 \tag{BC24}
\]

For any prescribed p>0, set

\[
 N(a)=1+\left\lceil
       \frac{(p+3/10)\log(1/a)}{|\log\rho_*|}
                         \right\rceil.
 \tag{BC25}
\]

Then the real source partition error and TV in (BC20) are O(a^p),
and the sum of the two relative entropies is O(a^(2p)), uniformly
over every terminal record, every fixed real background u and every
common integrable terminal weight F. Intermediate grid count and
placement do not alter these bounds.

The same conclusion applies to the original candidate
b_a=c a^(3-Delta), without assuming tightness at that normalization.
Put theta_*=(2Delta-1)/5 and choose M comparable to
eta a^(-(6-2Delta)/5). For every fixed Delta in (1/2,1),

\[
 \ell\asymp\eta a^{\theta_*},\qquad
 q_{a,M}\le C_c\eta^{5/2},\qquad
 v_{a,M}\le C_c\eta^2a^{-3\theta_*}.
 \tag{BC26}
\]

Replacing 3/10 in (BC25) by 3theta_* again gives arbitrary power
accuracy. Thus the limiting exponent of the fixed-degree expansion
is attained with a sufficiently small prefactor and a logarithmically
growing degree. No claim at an arbitrary prefactor or a larger
physical block scale follows from this argument.

The conditional variance bound v_(a,M) in (BC23) grows. The gain is
therefore a high-degree source integration result. It is not a
statement that the bare eliminated field, its quadratic counterterm,
or its conditional fluctuations vanish. The order N(a) also makes
no assertion of computational efficiency or numerical stability of
the finite-cell integrations.

## 8. What this pays for the Bałaban route

The finite source algebra supplies a repeatable exact operation;
the joint zero-free domain supplies a norm and a remainder; the
conditional nearest-neighbor specification supplies locality; and
(BC20) compares normalized full-spin laws after any finite number
of such operations. This advances source bookkeeping from a scalar
one-stage estimate to a joint coefficient recursion with a uniform
terminal error and an attained limiting block exponent.

The interaction component is still the actual retained marginal in
(BC15). Its critical mode is not bounded by the source error. In
particular, arbitrary source Taylor coefficients obeying (BC10)
cannot replace the microscopic represented-source hypothesis, and
the nonlinear exponent at a finite source cannot be fed into DSS
as if it were an ordinary spin field. The unresolved step is a
quantitative class for the retained interaction or for its relevant
macroscopic response, with enough lower control to prevent collapse.
Nothing here supplies the fixed pure-power normalization, full-mesh
uniqueness or special conformal covariance in the target problem.

## 9. A common source norm on the massive separator network

The complementary [separator mass theorem](balaban-separator-mass.md),
BM18--BM19, supplies a stronger norm for a different elimination
geometry. Fix one network Sigma_m with m>=3, eliminate nested subsets

\[
 \varnothing=A_0\subset A_1\subset\cdots\subset A_J
                  \subset\Sigma_m,
 \qquad\mathcal R_j=\sigma(\sigma_x:x\notin A_j),
 \tag{BC27}
\]

and retain all other spins. For every real background and every
outside record the actual conditional pair model obeys

\[
 \operatorname{Var}\!\left(\sum_{x\in A_J}w_x\sigma_x
                       \mid\mathcal R_J\right)
 \le D:=105\sum_{x\in A_J}|w_x|^2,
 \qquad
 \log E[e^{t(X-E[X\mid\mathcal R_J])}\mid\mathcal R_J]
 \le\tfrac12t^2D .
 \tag{BC28}
\]

Here X may also contain an arbitrary summable source on the retained
sites, since that part is fixed by the record. The same deterministic
D controls every earlier subset A_j. There is no cell-size factor
m^2. Finite subsets suffice initially; the full-network kernel
exhaustion in BM16--BM19 and absolute source summability give the
corresponding infinite-network statements.

The algebraic semigroup (BC11)--(BC14) applies unchanged with
S_(m_j) replaced by R_j. For its joint analytic estimate, regard the
whole hidden network as one conditional factor: take

\[
 d_i=\sqrt{105}\,\|w_i|_{A_J}\|_2,
 \qquad q(z)=\sum_i|z_i|d_i,
 \qquad D(z)=q(z)^2.
 \tag{BC29}
\]

Equations (BC6)--(BC9) then give the same degree-uniform remainder
with a norm common to the entire nested schedule. Conditional
independence of separate interiors is unnecessary in this use.

Already the first-order source P_1(t)=tE[X|R_J] gives a useful
uniform comparison. Jensen and (BC28) yield

\[
 0\le\Gamma_J(t)-P_1(t)\le t^2D/2.
 \tag{BC30}
\]

Under any common nonnegative integrable terminal-record weight F,
use exp(P_1(t)) for the retained source and the **exact source-dependent
conditional kernel** for the hidden spins. Applying (BC20) with
delta=t^2D/2 gives

\[
 \boxed{
 \begin{aligned}
 |\log Z_t^F-\log Z_{P_1(t)}^F|&\le t^2D/2,\\
 D(\mu_t^F\Vert\widetilde\mu_{t,1}^F)
 +D(\widetilde\mu_{t,1}^F\Vert\mu_t^F)&\le t^4D^2/4,\\
 \|\mu_t^F-\widetilde\mu_{t,1}^F\|_{\rm TV}&\le t^2D/4.
 \end{aligned}}
 \tag{BC31}
\]

These constants use precisely the BC20 convention; keeping the
one-sided range in (BC30) could sharpen them. The bounds in (BC31)
are for exact sourced reconstruction. Resetting the hidden spins
with their zero-source conditional law instead has the order-D
entropy bound BM22, and is a different operation.

For w_x=b_a f(ax), a fixed Schwartz profile, and 3<=m<=a^(-1),
the plane count BM23 gives D<=C_f b_a^2a^(-3)/m. Therefore pressure
normalization gives, uniformly over A_J subset Sigma_m,

\[
 D=O_f(a^{3/2}/m),\qquad
 \mathrm{KL}_{\rm sym}=O_{f,t}(a^3/m^2),\qquad
 \mathrm{TV}=O_{f,t}(a^{3/2}/m).
 \tag{BC32}
\]

At the original candidate b_a=c a^(3-Delta), replace D by
O_(c,f)(a^(3-2Delta)/m), again without first assuming tightness.
The critical retained law is unchanged at zero added source; its
many-spin action is separately represented in BM26--BM27. The
common norm here is preserved only while the eliminated union
stays inside the same massive original separator network. A later
elimination outside that network requires a new bound and cannot
be justified by treating its generated visible action as a pair
Ising model.

## Source and derivation record

* [uniform-fiber-source.md](uniform-fiber-source.md), UF1--UF7 and
  UF11--UF15: the exact arbitrary-field covariance input, ordinary
  separator specification, deterministic source norm and terminal
  weight principle. The published input is Ding--Song--Sun,
  [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Corollary
  1.3; its entrywise scope is retained.
* [fiber-counterterm.md](fiber-counterterm.md), FC7--FC23 and
  FC31--FC32: preceding scalar zero-free estimate, fixed-order
  approximation, reconstruction convention and first total-cumulance
  identities. BC7--BC10 prove the joint and degree-uniform versions;
  BC13--BC22 prove exact finite-degree composition and response
  matching; BC23--BC26 prove the logarithmic-order endpoint.
* [retained-flow.md](retained-flow.md): the preceding all-level
  martingale source budget concerns different records and a different
  reconstruction. The present source algebra uses exact separator
  kernels and exact Taylor coefficients, not that martingale estimate.
* [balaban-separator-mass.md](balaban-separator-mass.md), BM18--BM23:
  the common variance norm 105 on induced subsets of one separator
  network, arbitrary-field scope, and sparse-plane count used in
  the cross-corollary BC27--BC32.

