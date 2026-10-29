# Complete dense-component activities with signed energies and real sources

Date: 2026-10-29 (UTC). Forward derivation from BRL's raw geometric
cut and BRD's original-law count budget. No independent audit of
those unchanged inputs is claimed.

## 1. The component bound to be paid

BRL replaces the total reweighting volume by a local raw-boundary
energy and obtains a dense-block chart conditional on every raw
exterior. This note extends that cut to bounded signed complete
local energies and real magnetic sources. The resulting conditional
joint bound pays complete marked component kernels, including an
extra surface-order weight and the full raw output. No interaction
inside a component is replaced by a finite-order expansion.

The activity is an exact conditional subkernel with the actual
regional partition function in its denominator. It is not divided
by the probability of the exceptional event. Collections of
components use one common conditional law. These choices preserve
both the exact weight and its rarity without asserting a product
factorization of the critical retained model.

The components here consist of dense mesoscopic blocks. A sparse
path of old exceptional cells may traverse blocks that are all
nondense, as explained in section 7 of BRL. This result does
not yet integrate all such old-cell components.

## 2. Fixed flags, complete signed factors and the local source

Use BRL's original zero-source flags b_x, c_x and
d_x=c_x vee b_x, the ownership cubes C_x, m=n+1 and fixed raw
coarse support radius R_0>=1. Let mu be the original critical
nearest-neighbor Ising state and retain
\[
 r=\delta e^{\epsilon+\eta},\qquad
 r_d=2r-r^2<1,\qquad q=\delta^2,\qquad
 q=r^2e^{-2\epsilon-2\eta}\le r^2.
 \tag{BDA1}
\]
All b_x, c_x and factor energies F_x have raw support contained
in C_(N_R0(x)). Allow an arbitrary collection of complete local
energies satisfying
\[
 |F_x(\sigma)|\le U b_x(\sigma),
 \qquad 0\le U<\infty.
 \tag{BDA2}
\]
There is at most one such energy per center; finitely many terms
at one center may instead be combined under the same total bound.
Setting F_x=0 represents an omitted factor. The energies may have
arbitrary multispin dependence within their stated supports.
Finite positive or negative exponents are covered. Hard zero
weights are outside BDA2.

Add a real magnetic field h_i. The finite raw-domain specification
gamma_(Omega,F,h)^xi contains exactly the original bonds meeting
Omega, the F_x with supports meeting Omega, and
sum_(i in Omega)h_i sigma_i. Fixed outside terms cancel. This
defines a strictly positive finite-range specification for any
finite or infinite collection of the allowed factors and bounded
h. Every statement below holds for each compatible Gibbs state
and for the finite specification at every raw exterior xi.

For a coarse cube A of side L set
\[
 \Omega=C_{N_{R_0}(A)},\qquad
 I=A,\qquad W_I=e^{\sum_{x\in I}F_x},\qquad
 \mu_I^F=\frac{W_I\mu}{\mu(W_I)}.
 \tag{BDA3}
\]
For a finite collection the zero-energy convention is equivalent
to using only its centers in A. All target flags and W_I are
Omega-measurable. The source used in gamma need not vanish outside
Omega; its outside values cancel on conditioning.

## 3. The signed normalizer and the exact raw cut

The original joint tail mu(b_J=1)<=q^|J| gives
\[
 \begin{split}
 \mu(W_I^2)&\le[1+q(e^{2U}-1)]^{|I|},\\
 \mu(W_I)&\ge
       \exp\!\left(\mu\sum_{x\in I}F_x\right)
       \ge e^{-Uq|I|}.
 \end{split}
 \tag{BDA4}
\]
The first inequality expands the positive polynomial in the
original b flags; the second is Jensen. In particular, with
\[
 c_2^\pm=\log[1+q(e^{2U}-1)]+2Uq=O_U(r^2),
 \tag{BDA5}
\]
Cauchy--Schwarz yields, for any event E,
\[
 \mu_I^F(E)\le
       e^{c_2^\pm |I|/2}\mu(E)^{1/2}.
 \tag{BDA6}
\]
This is BRD22 used only for the local interior tilt I. No total
far-volume normalizer is introduced.

Let gamma_(Omega,I)^xi be the original Ising kernel reweighted
by the same W_I, before inserting the crossing factors or source.
For two raw boundaries xi, xi', W_I cancels from their density
ratio even when its logarithm changes sign. The remaining
boundary energy has oscillation at most 4 beta_c |partial_e Omega|.
The global mu_I^F is a mixture of gamma_(Omega,I)^xi' with its
own actual exterior law. Consequently
\[
 \gamma_{\Omega,I}^{\xi}(H)
       \le e^{4\beta_c|\partial_e\Omega|}\mu_I^F(H),
       \qquad H\ge0.
 \tag{BDA7}
\]
The boundary cost is the same as in BRL7: the comparison is made
after inserting the common interior weight.

Every factor centered outside N_(2R0)(A) is constant on the
Omega fiber and cancels exactly. At most
(L+4R0)^3-L^3 remaining centers lie outside I. Their combined
energy oscillation is at most twice U times that number. The
source energy oscillation is at most 2 sum_(i in Omega)|h_i|.
Normalizing a positive tilt costs at most its energy oscillation.
Thus
\[
 \boxed{\quad
 \gamma_{\Omega,F,h}^{\xi}(H)
       \le e^{B_{L,n,h}^{\pm}}\mu_I^F(H),\qquad H\ge0,
 \quad}
 \tag{BDA8}
\]
where the local-source version of the budget is
\[
 B_{L,n,h}^{\pm}
 =24\beta_c m^2(L+2R_0)^2
  +2U[(L+4R_0)^3-L^3]
  +2\sum_{i\in\Omega}|h_i|.
 \tag{BDA9}
\]
For a uniform bound |h_i|<=h_* one may replace its last term by
2h_*m^3(L+2R0)^3. This latter budget is independent of the cube's
location. All far factor values and all far source values have
already canceled; their total number is unrestricted.

The two surface terms in BDA9 are respectively the original
nearest-neighbor cut and the crossing complete signed factors.
The source pays a local volume term. No source-dependent bad
flag, conditional original rarity assumption, or covariance
inequality for a nonlinear posterior is used.

## 4. Conditional dense-block rarity under the actual sourced law

For r_d<=b<=1 let
\[
 E_A=\left\{\sum_{x\in A}d_x\ge bL^3\right\},\qquad
 J_\pm(b)=\frac{D(b\Vert r_d)}{16}-\frac{c_2^\pm}{2},
 \tag{BDA10}
\]
where D is binary relative entropy. BRD20 gives the original
count tail mu(E_A)<=exp[-L^3 D(b||r_d)/8]. Combining it with
BDA6 and BDA8 proves
\[
 \boxed{\quad
 \gamma_{\Omega,F,h}^{\xi}(E_A)
 \le p_{L,h}^{\pm}:=
       \min\{1,\exp[B_{L,n,h}^{\pm}-L^3J_\pm(b)]\}.
 \quad}
 \tag{BDA11}
\]
Use the location-independent version of BDA9 when taking a
uniform p over all cubes. The retained-only flag c_x has the
same theorem with r_d replaced by r.

Tile the coarse lattice by A_z=Lz+{0,...,L-1}^3, take
Omega_z=C_(N_R0(A_z)), and write E_z=E_(A_z). Assume L>=2R0.
For any finite block-index set D, put U_D=union_(z in D)Omega_z.
The buffers in any one parity class of z are disjoint. Within
the actual conditional law on U_D, condition successively on
the full complement of a buffer from a largest parity subclass.
The remaining selected events are measurable there, and BDA11
applies to every resulting exterior. Dropping the other events
gives the joint conditional estimate
\[
 \boxed{\quad
 \gamma_{U_D,F,h}^{\xi}\left(\bigcap_{z\in D}E_z\right)
 \le (p_{L,h}^{\pm})^{\lceil |D|/8\rceil}
 \le (p_{L,h}^{\pm})^{|D|/8}.
 \quad}
 \tag{BDA12}
\]
This remains valid after averaging any compatible actual law.
Buffers from different colors may overlap. No independence or
factorization across those buffers has been assumed.

## 5. Complete component subkernels and their exact denominator

Give the macroblock lattice its 26-neighbor graph. Fix a finite
connected shape D. Let H_D(omega,xi) be any measurable selection
in [0,1], allowing a compatibility rule, a specified stopping
label, or the requirement that D be an entire dense component.
The last requirement includes the nondense neighboring blocks
and is a local condition on the complete spins.

Let M_D(omega,xi;dt) be a subprobability kernel containing all
desired auxiliary output, and let V_D be an optional complete
component energy, real or complex, satisfying the pointwise bound
\[
 |e^{V_D(\omega,\xi)}|\le e^{v_L|D|},\qquad v_L\ge0.
 \tag{BDA13}
\]
Define the full marked subkernel, including the internal raw
assignment omega itself among its outputs, by
\[
 \begin{split}
 {\cal A}_D^{\xi,h}(d\omega,dt)
   ={}&{\bf1}_{\cap_{z\in D}E_z}\,
       H_D(\omega,\xi)e^{V_D(\omega,\xi)}\\
     &{}\times\gamma_{U_D,F,h}^{\xi}(d\omega)
                       M_D(\omega,\xi;dt).
 \end{split}
 \tag{BDA14}
\]
This retains every internal original bond, every background
factor touching U_D, every source term, all admissibility
conditions and the complete output. Summing omega, or applying
a deterministic response code to it, is a marginalization of
the same kernel.

Its total-variation mass, using the variation norm without the
one-half convention, obeys
\[
 \boxed{\quad
 \sup_\xi\|{\cal A}_D^{\xi,h}\|_{\rm var}
 \le e^{v_L|D|}(p_{L,h}^{\pm})^{|D|/8}.
 \quad}
 \tag{BDA15}
\]
Indeed H_D<=1 and M_D has mass at most one, so the modulus of the
complete integral is bounded by e^(v_L|D|) times the event in
BDA12. No supremum over individual rare output values is taken
before summing their actual probabilities.

When V_D is real, H_D is a hard selection and M_D has mass one,
the mass of BDA14 is exactly the restricted regional partition
function with the additional V_D divided by the actual
unrestricted Z_(U_D,F,h)^xi. This denominator is explicitly part
of the definition. Dividing instead by the probability of the
event cap E_z would create a normalized exceptional conditional
kernel and would remove the rarity factor.

For a collection of disjoint macroshapes D_1,...,D_k, use one
common conditional kernel on U=union_j U_(D_j), with all their
selections and a joint output kernel of mass at most one. If
the extra total energy satisfies
|exp(V)|<=exp(v_L sum_j|D_j|), the same argument gives
\[
 \|{\cal A}_{D_1,\ldots,D_k}^{\xi,h}\|_{\rm var}
 \le\exp\!\left(v_L\sum_j|D_j|\right)
       (p_{L,h}^{\pm})^{(\sum_j|D_j|)/8}.
 \tag{BDA16}
\]
In particular the buffers may overlap. BDA16 does not multiply
separately normalized component probabilities. A bounded
complete output of modulus at most one may be inserted without
changing either BDA15 or BDA16.

### Local raw dependence

The base kernel gamma_(U_D,F,h)^xi uses exterior raw spins only
through original bonds and factor supports meeting U_D. Those
supports lie inside the ownership union C_(N_(3R0)(A_D)), where
A_D=union_(z in D)A_z. At L>=2R0 this is contained in a fixed
macroblock neighborhood N_2(D).

If H_D, V_D and M_D also use only a fixed macroblock halo, then
the exact subkernel depends on xi only in the maximum of those
halos and N_2(D). Entire-component selection needs neighboring
block flags, whose raw supports fit in such a fixed halo.
This is exact finite raw dependence. If an output mark is
permitted to inspect a remote part of xi, the mass estimate
still holds, but that mark has no asserted locality.

The locality is conditional on the actual raw exterior. The
critical law of that exterior has not been contracted or
replaced. Evaluating the complete finite partition functions
may be expensive; BDA15 is an activity estimate, not a claim
of polynomial computational complexity.

## 6. Surface-order weights in a rooted activity norm

Suppose the uniform version of BDA11 has
\[
 \Xi_{L,n,h}:=L^3J_\pm(b)-B_{L,n,h}^{\pm}>0,\qquad
 p_{L,h}^{\pm}=e^{-\Xi_{L,n,h}}.
 \tag{BDA17}
\]
For an exponential size weight alpha>0 define
\[
 t_L=\exp[\alpha+v_L-\Xi_{L,n,h}/8].
 \tag{BDA18}
\]
There are at most 676^(k-1) rooted connected macroshapes of
size k. Summing BDA15 over all of them gives
\[
 \boxed{\quad
 \sum_{\substack{D\ni0\\D\ {\rm connected}}}
        e^{\alpha|D|}
        \sup_\xi\|{\cal A}_D^{\xi,h}\|_{\rm var}
 \le\frac{t_L}{1-676t_L},\qquad 676t_L<1.
 \quad}
 \tag{BDA19}
\]
An extra exponential graph-diameter weight can be paid by
increasing alpha, since diam(D)<=|D|-1. Marks of arbitrary
alphabet size are already included through their total mass.

In particular take any fixed nu>=0 and allow
\[
 v_L=\nu[m(L+2R_0)]^2.
 \tag{BDA20}
\]
This pays an arbitrary fixed multiple of one raw block-face
area per macroblock. The sufficient criterion is
\[
 \frac{L^3J_\pm(b)-B_{L,n,h}^{\pm}}8
       >\alpha+\nu[m(L+2R_0)]^2+\log676.
 \tag{BDA21}
\]
At zero source and fixed n,U,b with J_pm(b)>0, the rare volume
cost grows as L^3 while every displayed geometric cost grows
as L^2. Thus BDA21 holds for all sufficiently large L. The
next section gives a common shrinking physical schedule.

This is a summable family of complete conditional rare-event
activities. It is not a claimed polymer expansion of the
unconditioned critical retained partition function, nor does
it identify an independent gas law for all components.

## 7. Actual physical sources on a common shrinking schedule

Let the microscopic spacing a tend to zero. Take a dyadic
n comparable to a^(-zeta) and the balanced threshold
K_n=kappa log n+O(1). Write p_c=kappa/1024. Fix U, R0, nu,
alpha and a proposed 0<=Delta_phi<1. Choose vartheta>0,
d=Delta_phi+vartheta, and
\[
 \zeta p_c>d,\qquad
 3\zeta+d<1,\qquad
 2\zeta+d<\lambda<1-\zeta.
 \tag{BDA22}
\]
BRL17 explains existence when kappa is sufficiently large.
Set L_a=ceil(a^(-lambda)), b_a=a^d and
ell_a=amL_a. Then ell_a tends to zero, and
r_d=a^(zeta p_c+o(1)). BDA5 gives
c_2^pm=O_U(r_d^2), so
\[
 J_\pm(b_a)\ge c\,b_a\log(1/a)
 \tag{BDA23}
\]
for all small a. The constant c may be chosen positive since
zeta p_c>d. This is the original zero-source chart throughout.

Let the actual real source be a finite smooth-test source
\[
 h_i=c_*a^{3-\Delta_\phi}
       \sum_{\ell=1}^k s_\ell f_\ell(ai),
 \qquad |s_\ell|\le S_*,
 \tag{BDA24}
\]
where k,S_* are fixed and each f_ell is bounded. Compactly
supported or Schwartz tests are allowed; the conditional
argument uses only their uniform bound. In particular
sup_i|h_i|<=H_*a^(3-Delta_phi), uniformly over the displayed
source cube. The ratio of the local-source cost to the
rare volume exponent is at most
\[
 \frac{2h_*m^3(L_a+2R_0)^3}
           {L_a^3b_a\log(1/a)}
 \le C\frac{a^{\,3-2\Delta_\phi-3\zeta-\vartheta}}
                  {\log(1/a)}
 \longrightarrow0.
 \tag{BDA25}
\]
Indeed 3zeta+Delta_phi+vartheta<1 makes the numerator's
power strictly greater than 2-Delta_phi>0.

The raw-cut surface term and the additional allowed surface
weight satisfy
\[
 \frac{B_{L_a,n,0}^{\pm}+8v_{L_a}}
           {L_a^3b_a\log(1/a)}
 \le C\frac{n^2+UR_0+\nu n^2}
               {L_a b_a\log(1/a)}
 \longrightarrow0,
 \tag{BDA26}
\]
using lambda>2zeta+d. Consequently, uniformly over all
allowed signed factor fields, all raw boundaries and the
source parameters in BDA24,
\[
 p_{L_a,h}^{\pm}\le
   \exp[-c a^{-(3\lambda-d)}\log(1/a)],\qquad
 t_{L_a}\le
   \exp[-c' a^{-(3\lambda-d)}\log(1/a)].
 \tag{BDA27}
\]
Both c,c' are positive for small enough a and 3lambda-d>0.
The full rooted activity norm BDA19 therefore tends to zero
faster than every power of a, while the physical halo of
each fixed-size component shrinks as ell_a.

No comparison between total factor volume and observation
volume occurs in this conclusion. Far real source values are
also unrestricted apart from the stated pointwise bound.
For infinite signed factor fields it holds in every
compatible Gibbs state; uniqueness is not assumed.

## 8. Exceptional-field deletion under these actual sourced laws

For a bounded test f supported in a fixed physical box define
the old composite exceptional contribution
\[
 \Phi_a^{\rm bad}(f)
   =c_*a^{3-\Delta_\phi}
      \sum_xd_x\sum_{i\in C_x}\sigma_i f(ai).
 \tag{BDA28}
\]
The number N_a(f) of macroblocks meeting the support box is
at most C_f(1+ell_a^(-3)). With probability at least
1-N_a(f)p_(L_a,h)^pm, each such block contains fewer than
b_a L_a^3 old exceptional cells. Ownership and boundedness
then give |Phi_a^bad(f)|<=C_f a^vartheta. Always its modulus
is at most C_f a^(-Delta_phi). Hence for every fixed j>=1,
\[
 \boxed{\quad
 \sup_{F,h,\ {\rm compatible\ laws}}
       {\mathbb E}|\Phi_a^{\rm bad}(f)|^j
 \le C_{f,j}a^{j\vartheta}
     +C_{f,j}a^{-j\Delta_\phi}N_a(f)p_{L_a,h}^{\pm}
 \longrightarrow0.
 \quad}
 \tag{BDA29}
\]
The supremum includes actual finitely tilted full-spin laws,
any compatible infinite-volume Gibbs state, and finite raw
specifications whose domains contain the observation buffers.
Sources range over BDA24 and flags remain the zero-source
ones. Deleting entire dense macroblocks has the same bound
without the first term. Finite families of compact tests
follow by one union bound.

This proves exceptional deletion in moments under the actual
sourced laws themselves. It does not obtain a bound on
moments of the remaining critical retained mean. Passing
full-field polynomial moments between undeleted and deleted
fields still needs uniform moments of those full fields.
Distributional subsequential limits transfer whenever they
exist, by the vanishing difference.

## 9. Remaining closure

The new module pays complete dense-component integration,
surface-order weights and physical real sources without a
far-volume restriction. It applies to bounded signed
finite-range energies, and requires neither positive-only
factorization nor uniqueness of the full changed Gibbs law.

The unsolved tasks are still substantive. Thin connected
paths of old-cell exceptions need a separate control; the
macroblock chart does not cover them. Hard zero factors do
not obey the signed bounded-energy cut used here. Global
signed pressure locality, a complex per-site source domain,
and cross-scale control of the critical retained interaction
are not derived by BDA19. The original non-Gaussian
conformal-limit proposition remains open.

## Source and derivation record

* [balaban-retained-locality.md](balaban-retained-locality.md),
  BRL5--BRL15 and BRL17--BRL22: exact raw cut, conditional
  parity iteration, connected counting and physical schedule.
* [balaban-retained-density.md](balaban-retained-density.md),
  BRD20--BRD23: original composite count tail, signed complete
  weight normalizer budget and balanced rarity exponent.
* [balaban-posterior-chart.md](balaban-posterior-chart.md):
  fixed zero-source local flags and original joint rarity.
* [balaban-component-weight.md](balaban-component-weight.md)
  and [balaban-weighted-activity.md](balaban-weighted-activity.md):
  prior complete-output convention and the need to keep one
  actual common denominator for simultaneous components.

The signed raw-cut extension, explicit local magnetic-source
cost, complete conditional component subkernels, surface-paid
rooted activity norm and actual-sourced-law deletion above
are derived here. Their claims are distinct from a full
critical retained-law or multiscale closure.
