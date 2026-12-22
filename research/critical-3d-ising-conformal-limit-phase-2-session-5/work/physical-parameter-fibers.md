# A common decoder for the physical magnetic and bond-energy parameter family

Date: 2026-10-28 (America/Los_Angeles). Session-5 exploration from
`TheorySwampland/ising-model-cache@53cf77c3a579a643986171e287003d2462717fa8`.
The complete unit entry and root guide were read. This is an author
derivation, not an independent audit, a novelty claim, or a solution
of the original conformal-limit problem.

## 1. Result and the distinction from a magnetic mark alone

The surface-fiber construction can preserve a whole physical parameter
family with one common conditional decoder. For the original Ising
model the additional marks are the three directional internal bond
energies, alongside the already retained block magnetization and full
boundary collar. Parent energies can be reconstructed from child
energies and the crossing-child bonds, which are known from the retained
child boundaries. Thus these are reusable physical coordinates rather
than derivatives of a separately recomputed decoder.

For a fixed small complete perturbation `Q`, start from

\[
 H_\theta(\sigma)=H_{\rm base}(\sigma)+Q(\sigma)
       +hM(\sigma)+\sum_{k=1}^3 t_kE_k(\sigma),
 \qquad \theta=(h,t_1,t_2,t_3),
 \tag{PS1}
\]

where `H_base` can be the nearest-neighbor action at `beta_c`,
`M=sum_x sigma_x`, and `E_k=sum_x sigma_x sigma_(x+e_k)` over the bonds
present in the volume. The perturbation `Q` is held fixed as theta
varies. A fixed surface-fiber compression can be chosen so that:

* its retained record map and its full conditional decoder are
  independent of theta;
* its complete output distant interaction, including the specified
  radius-label representation, is independent of theta and obeys the
  same contracting-tail estimate as SF25;
* theta enters the complete output action only through the explicitly
  reconstructed magnetic and bond-energy interactions;
* all finite-volume likelihood ratios, mixed parameter derivatives,
  and the Fisher covariance matrix are preserved exactly.

The last property is an isometry, not a contraction of thermal or
magnetic response. It agrees with session 8's general preserved-source
obstruction. The new input here is a concrete local sufficient record
and uniform complete-action construction for this entire original-model
parameter family, including its directional bond sources.

The alphabet cost of adding these four statistics is polynomial in
the physical block size. The logarithmic alphabet estimate remains
`O(L^(2+eta))` in the general stable surface-fiber class, for any fixed
`eta>0` with a sufficiently large fixed blocking factor. For the pure
nearest-neighbor model, the direct physical-block representation has
`log q_L = O(L^2)`. In fact its minimal universal decoder alphabet is
exactly the number of reachable boundary/magnetization/energy records.

None of this identifies a thermal eigenvalue, a critical hypersurface
in the compressed action space, a compact critical core, or a
non-Gaussian fixed point.

## 2. A general source-stable surface-fiber step

Work first on a finite union of disjoint `b`-blocks in a lattice of
finite old state spaces, with a positive product reference. Suppose

\[
 H_\theta(s)=H_0(s)+W(s)+\sum_{\alpha=1}^r\theta_\alpha A_\alpha(s),
 \qquad
 \operatorname{range}_\infty H_0\le1,
 \quad \operatorname{range}_\infty A_\alpha\le1,
 \quad \|W\|_a\le\epsilon.
 \tag{PS2}
\]

Here `A_alpha=sum_X A_(alpha,X)` is a specified range-one interaction;
it need not be a sum of one-site functions. Neither `H_0` nor the
source interactions are small. All source coefficients are real and
finite. The source list and the permitted supports are fixed before
theta varies.

For `B_z=bz+{0,...,b-1}^3`, retain its thickness-one collar and the
complete internal source sums:

\[
 \begin{split}
 T_z(s_{B_z})&=(\tau_z,U_{1,z},\ldots,U_{r,z}),\\
 \tau_z&=s_{\partial B_z},\qquad
 U_{\alpha,z}=\sum_{X\subset B_z}A_{\alpha,X}(s_X).
 \end{split}
 \tag{PS3}
\]

The site alphabet is the actual finite image of this map. Every source
support crossing between blocks consists entirely of collar sites, by
the same range-one geometry used for the core in SF8. Consequently

\[
 A_\alpha(s)=A'_\alpha(Ts),\qquad
 A'_\alpha(\eta)=\sum_z U_{\alpha,z}(\eta_z)
                  +A_{\alpha}^{\rm cross}(\tau),
 \quad \operatorname{range}_\infty A'_\alpha\le1.
 \tag{PS4}
\]

This is an equality of the physical source observables, including
their crossing-block terms. Dropping the latter would destroy the
thermal and anisotropic source identity.

Define the one-block reference using only the fixed zero-parameter
core:

\[
 p_z(ds_{B_z})=Z_{0,z}^{-1}
       e^{H_{0,z}^{\rm int}(s_{B_z})}
       \prod_{i\in B_z}\rho_i(ds_i),\qquad
 \rho'_z=(T_z)_*p_z,
 \quad p_z^\eta=p_z(\,\cdot\mid T_z=\eta_z).
 \tag{PS5}
\]

These references and fibers are independent of theta. Equivalently,
one could first tilt `p_z` by `exp(sum_alpha theta_alpha U_(alpha,z))`:
its conditional law on each fixed `T_z` fiber would be exactly the
same `p_z^eta`. Thus no size-dependent derivative of a fiber reference
is incurred when theta changes.

With `K_0` the cross-block core and `bar W` the complete grouped weak
interaction, the exact finite-volume output weight, relative to the
fixed product reference `prod_z rho'_z`, is

\[
 \exp\left\{K_0(\eta)+\sum_\alpha\theta_\alpha A'_\alpha(\eta)
                      +F_W(\eta)\right\},
 \qquad
 F_W(\eta)=\log E_{\prod_zp_z^\eta}e^{\bar W}.
 \tag{PS6}
\]

The complete backward conditional law is

\[
 \mathsf K_W(ds\mid\eta)=
 \frac{e^{\bar W(s)}}{E_{\prod_zp_z^\eta}e^{\bar W}}
                  \prod_zp_z^\eta(ds_{B_z}).
 \tag{PS7}
\]

It is independent of theta. It need not be a product when `W` is
nonzero. The actual weak interaction in PS7 is retained, rather than
replacing the conditional law by its unperturbed product reference.

## 3. The complete tail is uniform on the parameter family

The local-fiber lemma SF9--SF18 applies to PS6 without change. At a
fixed retained record, all reference factors, grouped weak terms,
interpolations, and finite-radius localizations are independent of
theta. Therefore **each potential in the specified radius-telescope
representation of `F_W` can be chosen independent of theta**.

Use the explicit SF constants

\[
 \begin{split}
 K_u&=\sup_{n\ge0}(n+1)^3e^{-un},\qquad D_b=e^{8a}b^3,\\
 C_{\rm fib}(a)&=K_{7a}+4e^{4a}K_{7a}
                    \sum_{n\ge1}(2n+1)^3e^{-2an},\\
 \kappa_b&=e^ab^3e^{-(a-a/b)(b+1)}.
 \end{split}
 \tag{PS8}
\]

Choose fixed `b>=16` with `kappa_b<=1/4`, and

\[
 \epsilon_*=
 \min\{(4K_{4a}D_b)^{-1},\ (4C_{\rm fib}(a)D_b^2)^{-1}\}.
 \tag{PS9}
\]

Assign the generated terms of permitted coarse diameter at most one
to `H'_0`, independently of theta. The remaining complete interaction
`W'` satisfies

\[
 \boxed{
 H'_\theta=H'_0+W'+\sum_\alpha\theta_\alpha A'_\alpha,
 \qquad
 \|W'\|_a\le\kappa_b\epsilon
       +C_{\rm fib}(a)D_b^2\epsilon^2\le\epsilon/2.
 }
 \tag{PS10}
\]

All terms in this identity are measured relative to the fixed reference
PS5. In particular,

\[
 \partial_{\theta_\alpha}W'=0,
 \qquad
 \partial_{\theta_\alpha}H'_\theta=A'_\alpha
 \tag{PS11}
\]

as identities of this action representation. This is stronger than
reapplying a uniform estimate separately to a different coarse law at
each parameter value: the retained map, decoder, and weak interaction
are the same throughout the family.

It does **not** say that the normalized log-density has zero response.
Its derivative is

\[
 \partial_{\theta_\alpha}\log\nu_\theta(\eta)
   =A'_\alpha(\eta)-\nu_\theta(A'_\alpha).
 \tag{PS12}
\]

If one instead absorbs `exp(theta U_z)` into a parameter-dependent
one-site reference, the derivative of that reference must also be
included. Moving this response into a reference measure does not
make it disappear from the full law.

Repeating PS3--PS10 uses the new range-one source interactions
`A'_alpha` and the new fixed zero-parameter core. Every finite
iteration is therefore available, with

\[
 H_{\theta,j}=H_{0,j}+W_j+\sum_\alpha\theta_\alpha A_{\alpha,j},
 \qquad \|W_j\|_a\le2^{-j}\|W_0\|_a,
 \quad \partial_\theta W_j=0.
 \tag{PS13}
\]

The maps and their backward kernels compose independently of theta.
The source norms can grow; their coefficients are not asserted to be
renormalized critical coordinates. The local state space also grows.

If the perturbation itself is `W(theta)`, PS11 no longer applies to
that dependence. For example multiplying a non-nearest-neighbor
perturbation by the temperature produces such a change. The fixed-W
assumption in PS1--PS2 is explicit.

## 4. Original directional energies really close under this map

For an original physical block `B`, write

\[
 M(B)=\sum_{x\in B}\sigma_x,
 \qquad
 E_k(B)=\sum_{x:\,x,x+e_k\in B}\sigma_x\sigma_{x+e_k}.
 \tag{PS14}
\]

Suppose a parent `B` is partitioned into physical children `C`. Then

\[
 \begin{split}
 M(B)&=\sum_C M(C),\\
 E_k(B)&=\sum_C E_k(C)
   +\sum_{\substack{x,x+e_k\in B\\
          x,x+e_k\text{ in different children}}}
                \sigma_x\sigma_{x+e_k}.
 \end{split}
 \tag{PS15}
\]

Every endpoint of a crossing-child bond is on its child's physical
boundary. These spins are extractable from the child's retained
record: at the first stage this is explicit, and at each later stage
the full old states on the new collar are retained. This proves the
claim inductively. Thus PS15 is computable from the old coarse
configuration without any conditional expectation or approximation.

At a current coarse scale, the magnetic source consists of one-site
block totals; each directional energy consists of one-site internal
energies and the known physical bonds crossing between neighboring
current blocks. It is a range-one source interaction. Its internal
sum in PS3 is precisely the physical parent energy in PS15. This is
why three energy marks supply a true physical parameter family at
every stage.

For the usual isotropic temperature change set `t_1=t_2=t_3=t`.
The remaining two independent directional combinations are physical
anisotropic bond deformations. No assertion of their relevance,
irrelevance, rotational restoration rate, or mixing with a continuum
stress tensor is made.

The direct microscopic construction applies at the prescribed
`beta_c` and all nearby positive directional couplings. Its algebraic
identities actually require only finite real parameters and positive
finite weights; ferromagnetic inequalities are not used in this step.

## 5. Alphabet cost and finite spatial source jets

At physical side `L`, each of the four integer statistics in PS14
has absolute value at most `L^3`. For the stable hierarchical
surface-fiber construction put `L_j=b^j` and
`s_b=6b^2-12b+8`. Then

\[
 q_{j+1}\le q_j^{s_b}(2L_{j+1}^3+1)^4.
 \tag{PS16}
\]

More generally a fixed initial physical side contributes a fixed
factor in the range bound. Iterating gives

\[
 \log q_j\le s_b^j
 \left[\log q_0+
       \frac{4\log3}{s_b-1}
       +\frac{12s_b\log b}{(s_b-1)^2}\right]
 \tag{PS17}
\]

for unit initial side and the displayed loose `2L^3+1<=3L^3` bound.
Thus the same `d_b=log_b s_b<=2+log6/log b` exponent applies. The
number and size of the marks do not enter PS8--PS10, because the
fiber estimate is independent of the finite state space.

A finite spatial polynomial source family can be preserved as well.
For each multi-index `nu` with `|nu|<=p`, retain the integer marks

\[
 \begin{split}
 M_\nu(B)&=\sum_{x\in B}(x-o_B)^\nu\sigma_x,\\
 E_{k,\nu}(B)&=\sum_{x:\,x,x+e_k\in B}
              (x-o_B)^\nu\sigma_x\sigma_{x+e_k},
 \end{split}
 \tag{PS18}
\]

where `o_B` is the block origin and the oriented lower endpoint is
used to locate a bond. Parent spin moments obey the finite binomial
translation rule

\[
 M_\nu(B)=\sum_C\sum_{\alpha\le\nu}
    {\nu\choose\alpha}(o_C-o_B)^{\nu-\alpha}M_\alpha(C).
 \tag{PS19}
\]

Parent bond moments obey the identical formula for child-internal
bonds, plus the exactly known weighted crossing-child bonds from
PS15. There is no missing boundary term in the energy jet.

There are `J_p=binom(p+3,3)` multi-indices and `4J_p` marks. Each
absolute range is at most `L^(p+3)` for `L>=1`. Consequently

\[
 \log q_{j+1}\le s_b\log q_j
       +4J_p[\log3+(p+3)(j+1)\log b].
 \tag{PS20}
\]

Its solution has the same `O(s_b^j)` growth. Fixed-degree spatial
polynomials change the constant, not the exponent, of the information
bound. Normalized coordinates `(x-o_B)/L` are obtained by known
deterministic scalings of these integer marks and do not require an
infinite-precision record.

Every magnetic or directional bond source which is a polynomial of
degree at most `p` inside a parent block is exactly reconstructible
from these marks, together with the explicit crossing-parent bonds.
All real source coefficients are allowed in finite volume, and all
their Taylor derivatives are then exact. This is a statement about
a finite spatial source family, not an error estimate for replacing
an arbitrary Schwartz function by such a polynomial. Any such
replacement must pay its own remainder.

At one specified scale the polynomial coefficients may differ from
block to block. Keeping the same `4J_p` mark budget through further
coarsening preserves a fixed global polynomial family, or another
fixed finite family whose translation rules have been included. It
does not preserve every earlier independently variable child source
as a separate coordinate. Retaining all microscopic independent field
parameters would force retaining all microscopic spins, in agreement
with OQ14's separation argument; no such alphabet claim is made here.

## 6. Exact likelihood ratios, mixed responses, and Fisher geometry

Let `T^(j)` denote the complete map to stage `j` in a finite aligned
volume. Write `mu_theta` for the original normalized law and
`nu_(theta,j)=T^(j)_*mu_theta`. The composed decoder `K_j` is supported
on the exact fibers and is common to all theta:

\[
 \mu_\theta(ds)=\nu_{\theta,j}(d\eta)K_j(ds\mid\eta).
 \tag{PS21}
\]

The complete physical observables satisfy
`A_alpha(s)=A_(alpha,j)(T^(j)s)`. Thus for any two parameter vectors,

\[
 \frac{d\mu_\theta}{d\mu_{\theta'}}(s)
 =\frac{d\nu_{\theta,j}}{d\nu_{\theta',j}}(T^{(j)}s)
 =\frac{Z(\theta')}{Z(\theta)}
   e^{(\theta-\theta')\cdot A_j(T^{(j)}s)}.
 \tag{PS22}
\]

The normalizing constants from the block disintegrations are
independent of theta and cancel in these ratios. Integrating an
arbitrary convex function of the likelihood ratio proves, whenever
the usual f-divergence is defined,

\[
 D_f(\mu_\theta\Vert\mu_{\theta'})
       =D_f(\nu_{\theta,j}\Vert\nu_{\theta',j}).
 \tag{PS23}
\]

This includes forward and reverse KL and total variation. For the
finite positive models here the likelihood ratios are bounded and
all these quantities are finite.

At a fixed parameter vector the full Fisher matrix is

\[
 \boxed{
 \mathcal I_{\alpha\beta}(\theta)
 =\operatorname{Cov}_{\mu_\theta}(A_\alpha,A_\beta)
 =\operatorname{Cov}_{\nu_{\theta,j}}
       (A_{\alpha,j},A_{\beta,j}).
 }
 \tag{PS24}
\]

Likewise every mixed derivative of the log partition function is
the identical joint cumulant of the reconstructed observables.
The source-normalized partition-function identity is

\[
 \frac{Z(\theta+u)}{Z(\theta)}
 =\nu_{\theta,j}(e^{u\cdot A_j})
 =\mu_\theta(e^{u\cdot A}).
 \tag{PS25}
\]

The physical magnetic susceptibility, specific-heat covariance, and
mixed magnetic/bond responses are all covered at finite volume.
For homogeneous thermodynamic pressure increments, the pressure
per current coarse site differs from that per original site by the
known factor `L_j^3`, when the corresponding limits exist.

Equations PS23--PS24 are applications of standard sufficient-statistic
identities. Session 8's OQ1--OQ17 already records the general
source-distance and tangent isometry for a common decoder; it is
not claimed again as a new contraction mechanism. Here PS3, PS15,
and PS19 explicitly construct that common decoder for the physical
magnetic and directional energy family while PS10 controls the
complete weak action.

In particular this family is not contracted in its unrescaled Fisher
metric. If block observables are divided by a chosen normalization,
the parameter coordinates change by the inverse scaling and the
Fisher matrix transforms accordingly. Choosing those units does not
prove an anomalous exponent, a thermal eigenvalue, or a fixed pure
power amplitude.

## 7. An explicit density-of-states reference for the pure model

For the unperturbed nearest-neighbor model, there is a simple direct
physical-block representation. Let

\[
 T_L(\sigma_B)=(\tau,M,E_1,E_2,E_3),\qquad
 g_L(t)=\#\{\sigma_B:T_L(\sigma_B)=t\}.
 \tag{PS26}
\]

Only reachable records are included; `g_L(t)>0` on this alphabet.
Use `rho_L(t)=2^(-L^3)g_L(t)` as a positive one-block reference.
For disjoint physical blocks, the full retained action is exactly

\[
 \sum_z\left[hM_z+\sum_{k=1}^3\beta_kE_{k,z}\right]
 +\sum_{k=1}^3\beta_k
       \sum_{\substack{x,x+e_k\text{ in}\text{ different blocks}}}
                  \sigma_x(\tau)\sigma_{x+e_k}(\tau).
 \tag{PS27}
\]

The reference `rho_L` is independent of all four parameters. Its
conditional decoder is uniform on each fiber of `T_L`, also independent
of those parameters: every configuration in a fiber has the same
internal energy vector and magnetization, while crossing energies
are fixed by the boundary record. No unknown interaction is replaced
by a product approximation in PS27.

With `s_L=6L^2-12L+8` for `L>=2`,

\[
 q_L\le 2^{s_L}(2L^3+1)
          \prod_{k=1}^3[2L^2(L-1)+1]
       \le2^{s_L}(2L^3+1)^4.
 \tag{PS28}
\]

Thus the four physical parameter statistics cost only `O(log L)`
extra bits/nats on top of the boundary alphabet. The finite-degree
jet version similarly has

\[
 \log q_{L,p}\le s_L\log2+
       4J_p\log(2L^{p+3}+1).
 \tag{PS29}
\]

The function `g_L` can be computationally very expensive; no efficient
algorithm, smooth asymptotic, convexity, or compact parametrization
of this density of states is supplied. It carries the strong local
physics that the tail estimate does not control.

## 8. Minimality for the entire boundary/parameter experiment

The preceding direct record is exactly the minimal sufficient
statistic for the family of all physical block kernels with arbitrary
microscopic exterior spin boundary, and with `(beta_1,beta_2,beta_3,h)`
varying in any open neighborhood with positive directional couplings.

Let `Gamma` be the nearest-neighbor exterior boundary of a physical
`L`-cube. For exterior `y`, its kernel is

\[
 p_{\beta,h,y}(x)=Z_{\beta,h,y}^{-1}
 \exp\left\{hM(x)+\sum_k\beta_k E_k(x)
       +\sum_{\substack{i\in B,u\in\Gamma\\i\sim u}}
                    \beta_{k(i,u)}x_i y_u\right\}.
 \tag{PS30}
\]

If two configurations lie in one deterministic sufficient-statistic
fiber, their likelihood ratio must be independent of every parameter
and every y. Flipping one exterior spin first forces equality of each
inner boundary spin, exactly as in BI10. Once the boundary vectors
agree, varying h forces the magnetizations to agree, and independently
varying the three beta coordinates forces their directional internal
energies to agree. Conversely these equalities make every likelihood
ratio independent of all parameters and boundary records. Thus `T_L`
is minimal, including any relations between its attainable values.

There is also an exact matrix-rank formulation that allows arbitrary
stochastic mixtures of fixed decoder laws. Let `D_L` be the number
of reachable values of `T_L`. The matrix with columns the block
configurations and rows all `(beta,h,y)` has rank

\[
 \operatorname{rank}\{p_{\beta,h,y}(x)\}=D_L.
 \tag{PS31}
\]

The rank here means the dimension of the span of the column functions
on this parameter set; equivalently it is attained by a finite subset
of rows. The upper bound follows because columns with the same mark
are identical.

For the lower bound choose one full configuration for every reachable
mark and suppose a linear combination of those columns vanishes.
Multiplying each row by its positive normalizer removes `Z`. For each
inner boundary vertex choose one of its exterior neighbors; these
chosen vertices are distinct. Vary the chosen exterior spins and fix
the others. At every fixed positive beta vector and fixed h, the
boundary coefficient matrix is, up to invertible diagonal factors,

\[
 \bigotimes_{i\in\partial B}
 \begin{pmatrix}
 e^{\beta_{k(i)}}&e^{-\beta_{k(i)}}\\
 e^{-\beta_{k(i)}}&e^{\beta_{k(i)}}
 \end{pmatrix}.
 \tag{PS32}
\]

Every factor is invertible. Therefore, separately for each fixed
boundary pattern tau,

\[
 \sum_{(m,e)\text{ reachable at }\tau}
      c_{\tau,m,e}\,e^{hm+\beta\cdot e}=0
 \tag{PS33}
\]

throughout an open parameter set. The exponent vectors `(m,e)` are
distinct. Choose a line in parameter space whose direction has
different scalar products with all these finitely many vectors.
Successive derivatives along that line give an invertible Vandermonde
matrix. Thus every coefficient in PS33 vanishes, proving PS31.

Any universal mixture factorization

\[
 p_{\beta,h,y}(x)=\sum_{t=1}^q a(t\mid\beta,h,y)K_t(x)
 \tag{PS34}
\]

with decoder laws `K_t` independent of the parameters and exterior
must consequently have `q>=D_L`. Equality is attained by the uniform
decoder on each `T_L` fiber. Since every boundary pattern has at least
one extension, PS28 gives

\[
 s_L\log2\le\log D_L\le s_L\log2+4\log(2L^3+1).
 \tag{PS35}
\]

This extends BI's fixed-parameter boundary-kernel rank statement to
the complete physical parameter family. It does not assume that the
four added statistics vary independently within each boundary fiber.
The same proof applies to a fixed finite polynomial source family,
with its reachable jet vector in place of `(m,e)` and an open set
where the crossing couplings stay positive; PS29 pays its alphabet.

The exact minimality statement is for the original pair-model block
experiment. It is not asserted for an arbitrary coarse strong core or
a perturbation with interactions crossing deeply into the block.
The source-stable weak-tail theorem PS2--PS13 covers such perturbations
through a common **global** decoder and its complete weak correction,
not by imposing the original pair-model kernel on each block.

## 9. Infinite-volume scope and what remains

In the weak-tail regime PS9, the conditional hidden system at each
retained record is the same theta-independent small perturbation of a
product of fibers. SF's weighted comparison therefore gives a unique
hidden Gibbs kernel, uniformly over theta. Its localizations and
relative-energy limits remain parameter independent. The pushforward
of each input Gibbs state has the corresponding exact output
specification. This concerns conditional hidden uniqueness; different
retained states and different physical phases are allowed.

All likelihood and Fisher identities above are stated first in finite
volume, or for finite-support parameter changes for which the Radon–
Nikodym ratios are defined. They do not identify mutually singular
infinite-volume temperature states by a finite global density.

The direct microscopic parameter family PS1 is important. One cannot
retroactively assume that the BIL action obtained after integrating a
separator at `beta_c` has a beta-independent remainder or decoder.
The integrated separator carries its own energy and magnetic response.
Applying this construction after that elimination would require those
statistics or the corresponding exact conditional source functional.
The direct microscopic route does not have that omission.

The new common physical family makes a restricted set of magnetic,
thermal and anisotropic tangent directions fully explicit, while the
weak distant action remains uniformly controlled. Its exact Fisher
isometry also explains why that property alone supplies no critical
spectral gap. A successful continuation must control the strong
density-of-states reference, choose actual field and thermal
normalizations, and prove estimates after the source-changing
rescaling. No such normalization or critical spectrum is imported
from a proposed continuum field theory.

The companion [Gaussian block flow](gaussian-block-renormalization.md) and
[distribution-field comparison](gaussian-field-equivalence.md) can change the source
normalization and add a controlled independent observation noise. They
address a different, genuinely source-changing map. The deterministic
family here supplies a complete strong-reference and parameter
bookkeeping interface; its Fisher isometry must not be substituted for
their rescaled action or field-limit estimates.

## Sources and provenance

* Session 5, `surface-fiber-renormalization.md`, SF9--SF30: the complete
  local-fiber integration, explicit tail constants and near-surface
  alphabet recursion. The present note specifies an entire physical
  source family for which those fibers and potentials are shared.
* Session 5, `boundary-information-barrier.md`, BI6--BI14: fixed-parameter
  boundary-kernel rank and sufficiency. PS30--PS35 adds an open physical
  parameter family and its exact reachable-statistic rank.
* Session 8, [observable-quotient.md](https://github.com/TheorySwampland/ising-model-cache/blob/53cf77c3a579a643986171e287003d2462717fa8/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/observable-quotient.md),
  OQ1--OQ17: the general shared-decoder source/tangent isometry and its
  obstruction to artificial contraction. Read in full; its principle
  is credited rather than renamed as a new RG contraction.
* Session 2, [balaban-randomized-record.md](https://github.com/TheorySwampland/ising-model-cache/blob/53cf77c3a579a643986171e287003d2462717fa8/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-randomized-record.md),
  opening through BRR10: an alternative exact stochastic magnetic-source
  generator with a true zero-source decoder. It does not assert that
  its naturally observed sourced record is the same joint experiment.
  The present deterministic sufficient record has the exact
  likelihood property PS22 and explicitly retains its surface cost.

The conditional-fiber argument, directional-energy reconstruction,
parameter-independent full weak action, spatial bond-jet bookkeeping
and reachable-statistic rank are derived above. No critical exponent,
unknown thermal susceptibility bound, or conditional ferromagnetism
is used.

