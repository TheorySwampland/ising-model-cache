# Smooth inhomogeneous fields pay detail profiles and exceptional crossings

Date: 2026-10-31 (Asia/Shanghai). Forward exploration from
d1e25d579a822913b0a8e4f9221e7c42dd119034. The complete unit ENTRY
and root guide were read. This note retains the original zero-source
scores and charts. Its new estimates concern actual normalized
inhomogeneous-field laws, not a replacement of their exterior by a
homogeneous reference.

## 1. Result and mechanism

The homogeneous-field closure in BMP extends to a class containing
every fixed finite Schwartz source experiment. The mechanism is a
spatial derivative bound for the actual magnetization profile.
Translation covariance of a homogeneous reference converts a
translation of the mean into a difference of external fields.
The inherited arbitrary-field DSS covariance bound then controls
that difference by a weighted discrete derivative of the field.
The zero sum of each discarded face detail converts this bound
into a small high-detail mean.

For a finite family I of coarse cells, the centered detail
quadratic exponential is paid when

\[
 2^{-J}\mathcal R(I)\ \hbox{is sufficiently small},\qquad
 \mathcal R(I)=\sup_{x\in I}\sum_{y\in I}
                          \frac1{1+\|x-y\|_\infty}.
 \tag{BFT1}
\]

This follows from a complete covariance trace bound and an
absolute-row operator estimate, both valid under every real
linear detail tilt. No signed Loewner comparison is used.

For a set with at most one cell in each coordinate slice,
R(I) grows only logarithmically in its longitudinal span, no
matter how its cells wander transversely. Such slice selections
can be extracted from every connected exceptional crossing.
Counting their possible transverse choices pays crossings and
bounded-core truncation in a fixed physical box under actual
Schwartz sources.

The result does not give a volume-uniform joint rarity bound
for every dense animal. Nor does it control a general far
nonlinear weight, which need not preserve the ordinary pair
covariance input. Those distinctions remain explicit below.

## 2. The exact field law and its covariance input

Fix a homogeneous field h in R. Let mu_h be a translation-invariant
periodic thermodynamic limit as in BMP. For a real
v in ell^1(Z^3), define the actual field law

\[
 \mu_{h,v}(d\sigma)
  =\frac{\exp(V(\sigma))}{\mu_h(e^V)}\,\mu_h(d\sigma),
 \qquad
 V(\sigma)=\sum_i v_i\sigma_i,\qquad H_i=h+v_i.
 \tag{BFT2}
\]

The source is a bounded function for every such v, and its
normalizer in BFT2 is the exact one. Its total ell^1 norm need
not be uniformly small in a scaling family. The law has the
ordinary Ising DLR kernels with field H. No factor involving
exp(||v||_1) is introduced in the estimates below.

The inherited pair-model bound gives

\[
 0\le\operatorname{Cov}_{\mu_{h,v}}(\sigma_i,\sigma_j)
 \le G_0(i,j)
 \le\frac{C_{\rm IR}}{1+\|i-j\|_\infty}.
 \tag{BFT3}
\]

Here G_0 is the two-point function of the original prescribed
critical zero-field state. One way to justify BFT3 on precisely
the law BFT2 is to start with finite periodic tori. DSS compares
the covariance at every real field to the zero-field correlation
on that same finite ferromagnetic graph. For a fixed finite
support v, pass along the subsequence defining mu_h. Critical
zero-field uniqueness identifies the comparator's limit with
G_0. Then approximate an ell^1 source by finite-support sources:
their bounded densities and normalizers converge uniformly.
The covariance inequality passes to this limit.

This argument also proves BFT3 after every additional finite
real linear tilt of the spins, including each linear tilt of
the detail vector used below. It is not a covariance theorem
for arbitrary nonlinear or hard-label posteriors.

## 3. A weighted field derivative controls the mean derivative

Write m_i(h,v)=mu_(h,v)(sigma_i), and define

\[
 L(v)=C_{\rm IR}\max_{e\in\{e_1,e_2,e_3\}}\sup_i
       \sum_j\frac{|v_{j+e}-v_j|}
                         {1+\|i-j\|_\infty}.
 \tag{BFT4}
\]

This number is finite for ell^1 v. It can be much smaller
than ||v||_1. Translation invariance of mu_h gives the exact
identity
m_(i+e)(h,v)=m_i(h,v^(e)), where v^(e)_j=v_(j+e).
Interpolate between v and v^(e). Differentiation of the
bounded-source expectation yields

\[
 \begin{split}
 m_{i+e}(h,v)-m_i(h,v)
  &=\int_0^1\sum_j(v_{j+e}-v_j)
       \operatorname{Cov}_{\mu_{h,v+t(v^{(e)}-v)}}
                           (\sigma_i,\sigma_j)\,dt,\\
 \boxed{\quad |m_{i+e}(h,v)-m_i(h,v)|\le L(v).\quad}
 \end{split}
 \tag{BFT5}
\]

The sums and differentiation are justified by ell^1 summability;
then BFT3 gives the second line. The homogeneous component
does not appear in L(v). A constant mean is removed by the
zero-sum detail coordinates, rather than estimated by an
unknown critical magnetization rate.

For a real Schwartz function f and any candidate
Delta in (1/2,1), set

\[
 v_{a,j}=a^{3-\Delta}f(aj),\qquad 0<a\le1.
 \tag{BFT6}
\]

For each a this is an ell^1 source, even though its ell^1
norm is typically of order a^(-Delta). Define the finite
Schwartz seminorm

\[
 \begin{split}
 S_f&=\sup_{0<a\le1}
          a^3\sum_{j\in\mathbb Z^3}
               \sup_{|w|_\infty\le a}|\nabla f(aj+w)|_\infty,\\
 C_f&=27\|\nabla f\|_\infty+S_f.
 \end{split}
 \tag{BFT7}
\]

The rapid decay of the derivative makes S_f finite. The
mean-value theorem and an elementary lattice-shell sum give

\[
 \boxed{\quad
 L(v_a)\le C_{\rm IR}C_f a^{2-\Delta},
 \qquad \|v_a\|_\infty\le a^{3-\Delta}\|f\|_\infty .
 \quad}
 \tag{BFT8}
\]

For the shell calculation, split the sum in BFT4 into
||i-j||_infinity<=a^(-1) and its complement. In the first
part the kernel sum is at most 27a^(-2): the shell at
integer radius r has 24r^2+2 sites. In the second part
the kernel is at most a, and the sum of sampled derivative
envelopes is at most a^(-3)S_f. Multiplication by
a^(4-Delta), from the field difference, proves BFT8.
The bound is uniform over i, so there is no location or
source-support-volume factor.

For f in a bounded finite linear combination of fixed
Schwartz tests, both constants in BFT8 are uniform by the
triangle inequality. A fixed normalization constant for
the physical field can be included in these coefficients.

## 4. Geometry pays the global centered covariance operator

Use the original n=2^N, m=n+1, common p,s,J and the normalized
tail detail coordinates

\[
 Y_{x,jk}
   =\tau_J^{-1/2}2^{-sj}n^{-1/2}q_{x,jk}\cdot B_x,
 \quad B_{x,u}=\beta_c\sigma_{x(u)},\quad
 \tau_J=C_\tau2^{-(2s-1)J},\quad s>1/2.
 \tag{BFT9}
\]

Each q has norm one, is supported on one parent square of
side ell_j=n2^(-j), and has zero sum there. There are at most
18r_p4^j details at level j over the six faces, with
r_p=(p+1)(p+2)/2. The vector Y_I contains all these details
for every x in a finite I and j>=J.

The single-parent-patch Schur calculation in BTU9 gives,
under the law BFT2 and every real detail tilt,

\[
 \operatorname{Tr}\operatorname{Cov}(Y_I)
       \le T_0|I|,\qquad
 T_0=\frac{18r_p(9\beta_c^2 C_{\rm IR})}
                 {C_\tau(1-2^{1-2s})}.
 \tag{BFT10}
\]

No global domain or tube boundary enters that local
trace calculation.

Let F_I be the multiset of the 6n^2 adjacent interior face
coordinates of each cell. Keep repetitions at cell edges
and corners as in the original source vector. For a target
coordinate in cell x, each face in a cell y with
d=||x-y||_infinity<=1 has infrared row sum at most
9 C_IR n. The six faces contribute at most 54 C_IR n.
For d>=2, their raw distance is at least m(d-1), and
their total contribution is at most 12 C_IR n/d.
Consequently

\[
 \sup_{i\in F_I}\sum_{j\in F_I}G_0(i,j)
       \le108 C_{\rm IR}n\,\mathcal R(I).
 \tag{BFT11}
\]

Apply this absolute-row bound to the covariance of the
complete vector B/sqrt(n). Its matrix is positive
semidefinite. Orthogonal detail projection and multiplication
by the tail weights therefore give

\[
 \boxed{
 0\preceq\operatorname{Cov}(Y_I)\preceq A_I\,\mathrm{Id},
 \qquad
 A_I=C_{\rm op}\,2^{-J}\mathcal R(I),\quad
 C_{\rm op}=\frac{108\beta_c^2C_{\rm IR}}{C_\tau}.
 }
 \tag{BFT12}
\]

BFT10 and BFT12 hold after every real linear tilt of Y_I.
Absolute values were taken before the Schur estimate;
entrywise DSS is not being promoted to a signed matrix
inequality.

If at most one member of I lies in each slice x_e=k,
and the e-coordinate span is at most M, then

\[
 \boxed{\quad
 \mathcal R(I)\le1+2\sum_{r=1}^{M}\frac1{1+r}
       \le1+2\log(M+1).
 \quad}
 \tag{BFT13}
\]

For each r there are at most two other occupied slices.
Their sup-norm distance is at least r, regardless of
their other two coordinates. No straight-cylinder
condition or bound on transverse wandering is used.

## 5. The actual high-detail mean is small

Fix one parent patch. Since the detail vector has zero
sum, subtract the mean at any anchor in that patch.
BFT5 and a coordinate path of length at most 2ell_j give

\[
 |q_{x,jk}\cdot m_{\rm face}|
 \le \|q_{x,jk}\|_1\,2\ell_j L(v)
 \le2\ell_j^2L(v).
 \tag{BFT14}
\]

Sum the square of BFT14 over the normalized coordinates
in BFT9. The result is

\[
 \boxed{
 \|\mu_{h,v}Y_I\|_2^2
       \le B_{n,J}(v)|I|,\qquad
 B_{n,J}(v)=C_{\rm mean}\,n^3\,2^{-3J}L(v)^2,
 }
 \tag{BFT15}
\]

where the explicit constant is

\[
 C_{\rm mean}
   =\frac{72r_p\beta_c^2}
          {C_\tau(1-2^{-(2s+2)})}.
 \tag{BFT16}
\]

Indeed each squared coordinate costs
4 beta_c^2 n^3 L(v)^2 2^(-(2s+4)j)/tau_J;
there are at most 18r_p4^j such coordinates at level j.
The geometric sum and tau_J leave exactly 2^(-3J).
This is a derivative estimate for the actual mean,
not a pointwise comparison of signed covariances.

Apply the already proved BTU trace/operator Gaussian lemma
to the centered vector Y_I, using BFT10 and BFT12 at all
real tilts. Its uncentered form gives, if 4t A_I<1,

\[
 \log\mu_{h,v}e^{t\|Y_I\|_2^2}
 \le-\frac{T_0|I|}{A_I}\log(1-4tA_I)
                   +2tB_{n,J}(v)|I|.
 \tag{BFT17}
\]

At A_I=0 use the continuous interpretation. In the
convenient regime 4t A_I<=1/2 this becomes

\[
 \boxed{\quad
 \log\mu_{h,v}e^{t\|Y_I\|_2^2}
 \le[8tT_0+2tB_{n,J}(v)]|I|.
 \quad}
 \tag{BFT18}
\]

The full actual field law, its normalizer and every
generated finite spin correlation remain inside this
expectation. The bound has no global source-pressure
or total-source-oscillation factor.

## 6. The original score and old retained chart

Let H_x^det=sum_(j,k)Y_(x,jk)^2 and retain the original
zero-source score and flag,

\[
 \widetilde V_x(S)=K_{x,0}^{S}(H_x^{\rm det}),\qquad
 b_x=\mathbf1_{\{\widetilde V_x>K\}}.
 \tag{BFT19}
\]

The actual interior kernel under BFT2 is K_(x,H)^S.
Its density and the reciprocal density relative to
K_(x,0)^S are at most exp(2 sum_(i in Q_x)|H_i|).
After conditional Jensen, as in BMP8, this proves

\[
 \begin{split}
 \log\mu_{h,v}e^{t\sum_{x\in I}\widetilde V_x}
 &\le2\sum_{i\in Q_I}|H_i|
           +[8tT_0+2tB_{n,J}(v)]|I|\\
 &\le[2n^3\|H\|_\infty+8tT_0
                   +2tB_{n,J}(v)]|I|,
 \qquad4tA_I\le1/2 .
 \end{split}
 \tag{BFT20}
\]

The cell conditional kernels form the exact ordinary
product once S is fixed. The local density comparison
is made after Jensen; it does not enlarge the
exponential parameter t. No flow-color restriction
is needed for BFT20, since its global covariance
operator was paid directly by R(I).

Consider any class of finite target sets for which
A_I<=1/2, including their subsets. At t=1/4 put

\[
 q_b=\exp\left[
       -K/4+2n^3\|H\|_\infty+2T_0+B_{n,J}(v)/2\right].
 \tag{BFT21}
\]

Every set in that class obeys
mu_(h,v)(b_I=1)<=q_b^|I| whenever q_b<1.

Now use the unchanged BPC local retained risk ell_x
on a free separator patch of fixed coarse radius r:
c_x(tau)=1_{ell_x(tau)>delta}. Put

\[
 \begin{gathered}
 w_n=3n^2+3n+1,\qquad v_{n,r}=w_n(2r+1)^3,\\
 a_H=s_{n,r}+2v_{n,r}\|H\|_\infty,\qquad
 q_c=\delta^{-1}e^{a_H}q_b,\qquad q_g=\delta e^{a_H}.
 \end{gathered}
 \tag{BFT22}
\]

The actual separator given tau is still an ordinary
pair law with real, now spatially varying, field H.
Its uniform BPC localization/factorization bounds
remain valid. A complete local patch density
comparison between H and zero gives, on each of the
eight coordinate-parity classes,

\[
 e^{-a_H|I|}\prod_{x\in I}\ell_x(\tau)
 \le K_H^\tau(b_I=1)
 \le e^{a_H|I|}\prod_{x\in I}\ell_x(\tau).
 \tag{BFT23}
\]

Integrating the lower bound over {c_I=1} against
the actual retained marginal and using BFT21 gives
nu_(int,H)(c_I=1)<=q_c^|I|. On a fixed retained record
good throughout I, the upper bound gives
K_H^tau(b_I=1)<=q_g^|I|. The actual strong retained
law is never replaced by an independent law.

If q_c,q_g<1, combine these two bounds by the same
positive generating-polynomial argument as BPC21.
For d_x=c_x vee b_x, on one parity class,

\[
 \mu_{h,v}(d_I=1)
 \le[q_g+(1-q_g)q_c]^{|I|}.
 \tag{BFT24}
\]

For a general target set in the stated geometry
class, choose its largest parity subclass. It is
still in the class, and hence

\[
 \boxed{
 \mu_{h,v}(d_I=1)\le Q^{|I|},\qquad
 Q=[q_g+(1-q_g)q_c]^{1/8}.
 }
 \tag{BFT25}
\]

The loss is eight, not 64: the original flow Gram
coloring has been replaced here by the paid global
Riesz-row geometry. This improvement applies only
to the geometry class for which A_I<=1/2.

## 7. Payment of the original boundary mean profile

Let Omega be any finite raw region containing all
target interiors and adjacent separator faces, and
let Pi_(h,v) be the actual exterior marginal of
BFT2. Keep BTU's original zero-interior-source
definition

\[
 \mathcal M_{\Omega,I}(\xi)
       =\|\gamma_\Omega^{\xi,0}Y_I\|_2^2.
 \tag{BFT26}
\]

Conditional Jensen and the exact finite-domain
field-density comparison give

\[
 e^{t\mathcal M_{\Omega,I}(\xi)}
 \le e^{2\sum_{i\in\Omega}|H_i|}
                 \gamma_\Omega^{\xi,H}e^{t\|Y_I\|_2^2}.
 \tag{BFT27}
\]

Integrate this inequality against Pi_(h,v).
Its true DLR kernel is gamma_Omega^(xi,H);
BFT18 therefore yields

\[
 \boxed{
 \log\int e^{t\mathcal M_{\Omega,I}}\,d\Pi_{h,v}
 \le2\sum_{i\in\Omega}|H_i|
          +[8tT_0+2tB_{n,J}(v)]|I|,
 \qquad4tA_I\le1/2 .
 }
 \tag{BFT28}
\]

This pays precisely the original boundary profile,
under its actual changed exterior. No Renyi comparison
with the entire original exterior is needed.
For Omega=C_(N_R(I)), its source cost is at most
2m^3(2R+1)^3||H||_infinity |I|. The region can follow
arbitrarily transversely wandering selected cells;
the new geometry condition is on R(I), not on a
straight enclosing cylinder.

General fields with large L(v), large local field
cost, or target geometry violating BFT12 retain
those explicit quantities. They are not included
in the small-budget conclusion by a change of words.

## 8. From slice selections to every exceptional crossing

Let W_M={-M,...,M}^3 in coarse coordinates, M>=1.
Choose one common J such that

\[
 C_{\rm op}2^{-J}[1+2\log(2M+1)]\le1/2.
 \tag{BFT29}
\]

Every subset of W_M having at most one cell in each
slice of a chosen coordinate direction then satisfies
the operator condition for BFT21--BFT25. Its transverse
positions are arbitrary.

Use the 26-neighbor coarse graph. If the induced
d-bad set in W_M has a connected component of
sup-norm diameter at least an integer R, 1<=R<=2M,
some coordinate has span at least R. Connectedness
and unit coordinate steps give one d-bad cell in
each of R+1 successive coordinate slices.
There are at most 3(2M+1) choices for the direction
and starting slice, and at most (2M+1)^2 choices
in each slice. A union bound using BFT25 gives

\[
 \boxed{
 \mu_{h,v}\{\exists\ d\hbox{-bad component in }W_M
                 \hbox{ of diameter }\ge R\}
 \le3(2M+1)\bigl[(2M+1)^2Q\bigr]^{R+1}.
 }
 \tag{BFT30}
\]

This counts selections, not entire lattice animals.
It controls every crossing component inside the box,
including a component whose paths wander widely.
It does not assert the same per-cell tail for all
cells of an arbitrary dense animal.

The bound is an estimate on the full actual law.
Adding any common selection in [0,1] and any
positive complete output kernel of mass at most one
preserves it as a total-variation mass bound for
the corresponding exceptional submeasure.
No component law is normalized separately and no
independence between components is inferred.

## 9. Physical Schwartz schedules and bounded-core truncation

Take any candidate Delta in (1/2,1), a bounded finite
Schwartz source family f, and optionally a homogeneous
background h_a=H_0 a^(3-Delta) with H_0 bounded.
Use BFT6, and choose dyadic n_a comparable to a^(-zeta),
where

\[
 0<\zeta<(3-\Delta)/3,\qquad
 K_n=\kappa_0\log n+O(1),\qquad
 \delta=\exp[-K_n/1024+(\log2)/256].
 \tag{BFT31}
\]

A fixed bounded physical window is covered by W_(M_a)
with M_a=O((a m_a)^(-1)). Thus log M_a=O(log n_a).
Choose a common polylogarithmic resolution
2^J comparable to D(log n)^b, with
b>=1 and b(2s-1)>1, and D large enough for BFT29.
For all sufficiently small a, J<N and this also gives
K_n tau_J to zero, as required by the old source chart.

The new field budgets satisfy

\[
 \begin{split}
 n_a^3\|H^{(a)}\|_\infty
       &=O(a^{3-\Delta-3\zeta})=o(1),\\
 B_{n_a,J_a}(v_a)
       &=O(n_a^3 2^{-3J_a}a^{4-2\Delta})=o(1),\\
 a_{H^{(a)}}&=o(1).
 \end{split}
 \tag{BFT32}
\]

The second exponent is positive already under the
first restriction: 4-2Delta-3zeta>1-Delta>0.
Constants are uniform on each fixed finite source cube.
The true full source normalizer may vary strongly;
none of its total-volume cost enters BFT32.

Now q_c is exponentially smaller in K than q_g.
Equations BFT21--BFT25 therefore give

\[
 -\log Q=K_n/8192+O(1)+o(1),\qquad
 (2M_a+1)^2Q=a^{\eta+o(1)},
 \quad
 \eta=\frac{\zeta\kappa_0}{8192}-2(1-\zeta).
 \tag{BFT33}
\]

One sufficient choice is
kappa_0>16384(1-zeta)/zeta, which makes eta>0.
Macroscopic exceptional crossings then have probability
at most a polynomial prefactor times
exp[-(eta+o(1))R_a log(1/a)] for
R_a comparable to (a m_a)^(-1).

There is a useful stronger local-cutoff formulation.
For every desired P>0 choose a fixed integer R_P
large enough that eta(R_P+1)>P+(1-zeta).
Then BFT30 implies, uniformly on the source cube,

\[
 \boxed{
 \mu_{h_a,v_a}\{\exists\ d\hbox{-bad component in }W_{M_a}
                    \hbox{ of diameter }\ge R_P\}
       =O(a^P).
 }
 \tag{BFT34}
\]

A component of diameter below R_P has at most
(2R_P+1)^3 coarse cells. Thus a fixed core-size
cutoff, depending on the requested error power,
is paid under the actual physical source law.
This is a growing-window conclusion with its
selector entropy explicitly included; it is not
a thermodynamic volume-uniform activity norm.
The same probability pays complete exceptional
submeasures and every bounded output. For polynomially
growing output bounds one can choose a larger P first.

The event in BFT34 concerns induced components in W_(M_a).
For full-lattice cores meeting an inner target window, use
W_(M_a-R_P), with M_a>=R_P, or retain a fixed physical collar.
If such a full component exited W_(M_a), the initial part of
its path to the boundary would already be an induced bad
connected set of diameter at least R_P. That event is paid
by BFT34. On its complement, every full core meeting the
inner window stays inside W_(M_a) and has the same bounded
diameter and size.

## 10. What remains open

This argument extends BMP to genuine inhomogeneous
Schwartz source experiments, including arbitrary signs
and bounded finite source cubes. It controls the old
zero-source chart, the actual changed-exterior profile,
and exceptional crossings in a fixed physical window.
The relevant source cost is local field amplitude
and a weighted spatial derivative, rather than the
total ell^1 amplitude or a global Laplace prefactor.

It still relies on ordinary real-field Ising covariances.
An arbitrary far nonlinear insertion need not have
BFT3 along the translation interpolation. Its profile
budget is not supplied here.

For dense target sets, R(I) can be large; the required
detail resolution and source-code cost must then be paid.
BFT30 avoids this issue only for the crossing event,
through its slice selection. It does not prove a
complete local connected logarithm for every
exceptional animal or contract the strong critical
retained law.

The fixed pure-power normalization, nonzero macroscopic
nonlinear amplitude, complete scaling limit and
conformal covariance of the original problem remain open.

## Sources and derivation record

- [BTU](balaban-tube-response.md), BTU1 and BTU8--BTU15:
  the inherited pointwise infrared envelope, the
  same-graph all-real-field DSS bound, detail trace
  calculation and trace/operator Gaussian lemma.
- Ding, Song and Sun,
  [A new correlation inequality for Ising models with
  external fields](https://arxiv.org/abs/2107.09243v3):
  the finite ferromagnetic pair-model covariance
  comparison already adopted in BTU, used only in
  its recorded finite-graph, arbitrary-real-field
  scope before the explicit limiting argument above.
- [BE](balaban-exceptional-response.md), BE17--BE18,
  and [BM](balaban-boundary-mode.md), BM15:
  the normalized detail coordinates, zero sum on
  each parent patch and complete detail counts.
- [BPC](balaban-posterior-chart.md), BPC6--BPC12
  and BPC20--BPC21: exact local retained risk,
  uniform separator localization/factorization and
  the joint composite-flag argument.
- [BMP](balaban-mean-profile.md), BMP2--BMP8 and
  BMP21--BMP24: the specified homogeneous reference,
  unchanged-score conditional Jensen comparison and
  the actual exterior mean-profile interface.

The translation derivative, weighted Schwartz bound,
global Riesz-row geometry, small high-detail mean,
actual inhomogeneous profile payment and slice-selector
crossing estimates are derived above. They are author
derivations without an independent old-proof audit or
a claim of a resolved original research target.
