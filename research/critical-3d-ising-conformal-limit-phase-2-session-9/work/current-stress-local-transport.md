# Transport of two-source stress contacts through a growing collar

Date: 2026-10-29 (America/Los_Angeles). Twelfth exploration batch,
starting from `main@5a8bc8259e5afcd988be58adbaf1f8c40a8467b2`.
The complete `ENTRY.md` and fixed problem were read. These are
author-level exploratory derivations, not independently reviewed or
formally certified results. No priority claim is made.

**Thirteenth-batch continuation.** [Contact growth](current-contact-growth.md),
CG1--CG32, proves nearest-neighbor contact nonsummability and
transfers it to the sum of the axial and face-diagonal masses.
The absolute contact mass of the complete actual tensor pair
array therefore diverges. The axial coefficient \(\Theta_L\)
alone remains undecided because the two diagonal scalar contacts
cancel. The signed compensation CT35 is retained throughout.
[Collision geometry](rooted-collision-geometry.md), RG1, shows
that either axial or diagonal zero avoidance alone would imply
all fixed-root collision conditions; none is established.

[Quantified stress collars](quantified-stress-collars.md), QSC1--QSC11,
adopts the concurrent session-8 original-Ising GWR11 at its pinned
commit. The full collar below then admits the explicit radius
\(L(R)=\lfloor\kappa(\log\log\log R)^{1/6}\rfloor\), complete error
\(Ce^{-c\sqrt{\log\log\log R}}\), and a finite source-separation
calibration of \(\Theta_L\). Section 7 below records the earlier
qualitative construction; QSC retains every part of its error.

## 1. Advance and boundary

The literal endpoint coefficient in CW26 is only the first member of
an explicit family of contact coefficients. This note evaluates the
two-source response of the actual axial/plaquette tensor when either
magnetic source lies in a larger microscopic collar around a tensor
pair. At every fixed collar radius, its entire leading response is
scalar. The axial coefficient is nonnegative and increases with the
radius; the two signed plaquette coefficients cancel by cubic symmetry.

The result also holds for a sufficiently slowly growing collar. The
double-collar overlap has the quantitative bound
`C chi(L)^2/chi(R)`. The matching of the local three-spin records remains
qualitative, and its radius dependence is retained explicitly. Thus no
power schedule for the full collar theorem follows from the existing
odd-observable theorem.

The meaningful exterior current response is the exterior avoidance sum
**minus its specified scalar collar contact**. This compensated expression
is asymptotically independent of the collar. Neither the exterior sum
nor the increasing coefficient is proved to converge separately. The
signed exterior Ward estimate remains open.

## 2. Original model, pair array, and the inherited input

Use the original critical free nearest-neighbor hard-spin state `mu`,
the magnetic normalization, and the actual distinct-pair tensor array
from [CW1--CW4][CW]:

\[
G(x)=\mu(\sigma_0\sigma_x),\qquad
\Phi_a(f)=b_a\sum_x f(ax)\sigma_x,\qquad
C_a(f,g)=\mu[\Phi_a(f)\Phi_a(g)],\quad R=a^{-1}.
\tag{CT1}
\]

Write the nonconstant part of the actual tensor as

\[
\mathcal T_a^0(h)=\mathrm{constant}
 +\sum_t q_t\sum_r h_t(a(r+d_t/2))\sigma_r\sigma_{r+d_t}.
\tag{CT2}
\]

The array is unchanged:

| Family | Displacement `d_t` | Coefficient `q_t` | Profile |
| --- | --- | --- | --- |
| Axial `i` | `2e_i` | `-beta_c/2` | `h_ii` |
| First plaquette `i<j` | `e_i-e_j` | `+beta_c` | `h_ij` |
| Second plaquette `i<j` | `e_i+e_j` | `-beta_c` | `h_ij` |

In particular, both plaquette families use the same physical midpoint
coset. We do not replace their profiles by a vertex profile in the exact
identities below.

The same-mesh one-bump premise M0 has the already adopted consequences

\[
b_a^2R^3\chi(R)\le C_M,\qquad
cR^{4/3}\le\chi(R)\le CR^2,
\quad \chi(R)=\sum_{|x|_\infty\le R}G(x).
\tag{CT3}
\]

It also bounds all fixed Schwartz magnetic covariances. These are the
normalization budgets used in CW2 and CD10--CD16, not a new critical
power law. The lower bound is used only to give the polynomial upper
caps for a slowly chosen collar.

The fixed-local odd matching theorem is adopted in precisely the form
MS3--MS9 of [matched scalar response][MS]. For every fixed local odd
record `O`, a translation- and cubic-invariant linear functional
`lambda_O` satisfies

\[
\frac{\mu[O\sigma_y]}{G(y)}\longrightarrow\lambda_O,
\qquad \lambda_{\sigma_z}=1,
\tag{CT4}
\]

uniformly as `|y|` tends to infinity. For
`Ohat=O-lambda_O sigma_0`, its self-covariance divided by `G(x)`
tends to zero, and the normalized smeared field tends to zero in
`L^2` under M0. The source derives this from original-current local
mixing and the local IIC limits. Its finite-radius conclusion is
used without multiplying an unspecified error by a growing collar.
The maximum of the actual residual moduli will be retained below.

## 3. A positive local magnetic-response coefficient

For every displacement in CT2 and every `z in Z^3`, define

\[
O_{d,z}=\sigma_0\sigma_d\sigma_z-G(d)\sigma_z,
\qquad
c_d(z)=\lambda_{O_{d,z}}
       =\lambda_{\sigma_0\sigma_d\sigma_z}-G(d).
\tag{CT5}
\]

Repeated sites are reduced using the hard-spin identity. Thus

\[
c_d(0)=c_d(d)=1-G(d).
\tag{CT6}
\]

The coefficients have the useful positive bound

\[
\boxed{\quad 0\le c_d(z)\le G(z)+G(z-d).\quad}
\tag{CT7}
\]

Indeed, GKS and the four-spin Lebowitz inequality give, including
repeated labels,

\[
0\le\operatorname{Cov}(\sigma_0\sigma_d,\sigma_z\sigma_y)
\le G(z)G(y-d)+G(y)G(z-d).
\tag{CT8}
\]

Divide by `G(y)>0` and send `|y|` to infinity. CT4 identifies the
left-hand limit with CT5, while CT4 for fixed translated spins gives
`G(y-d)/G(y)->1`. This proves CT7 without a critical exponent or a
global current-connectivity limit.

Translations, inversion, and cubic transformations imply

\[
c_d(d-z)=c_d(z),\qquad c_{Ud}(Uz)=c_d(z)
\tag{CT9}
\]

for every signed coordinate permutation `U`. The first identity follows
by translating the three-spin record by `-d` and then inverting it.

### A finite-perturbation characterization

The coefficient is a concrete original-model local response, not an
unspecified matching constant. Reweight by one bounded pair observable:

\[
\mu_t^{(d)}(F)
 =\frac{\mu[F e^{t\sigma_0\sigma_d}]}{\mu[e^{t\sigma_0\sigma_d}]},
\qquad u=\tanh t.
\tag{CT10}
\]

This is used only to characterize the coefficient; the state in all
stress formulas remains `mu`. Since `exp(t sigma_0 sigma_d)` is
`cosh(t)(1+u sigma_0 sigma_d)`, CT4 gives the exact finite-strength
remote-amplitude formula

\[
\boxed{\quad
\lim_{|y|\to\infty}
 \frac{\mu_t^{(d)}(\sigma_z\sigma_y)}{G(y)}
 =1+\frac{u\,c_d(z)}{1+uG(d)}.
\quad}
\tag{CT11}
\]

The limit is uniform in direction, at each fixed `t,d,z`. The
denominator is positive for finite real `t`. In particular the
derivative at `t=0` of this explicitly computed limiting amplitude
is `c_d(z)`. For `t>=0`, CT7 makes the added amplitude nonnegative.
No interchange of an unbounded-volume coupling derivative and a
scaling limit is used.

### A bounded original-current formula

Choose a nearest-neighbor path `P_d` from `0` to `d`. For every
displacement in CT2 it can be chosen with exactly two edges. Put
`t_c=tanh(beta_c)` and, for the parity `eta_e` of an original current,

\[
M_d(\eta)=\prod_{e\in P_d}t_c^{\,1-2\eta_e}.
\tag{CT11a}
\]

Toggling the parity along `P_d` changes the source set by
`{0} triangle {d}`. The finite free-graph high-temperature expansion
therefore gives
`mu(sigma_0 sigma_d sigma_z sigma_y)/G(y-z)=E^{zy} M_d` and
`G(d)=E^empty M_d`. The mark is bounded between `t_c^2` and
`t_c^(-2)`. Original-current local IIC convergence from the fixed root
`z`, together with `G(y-z)/G(y)->1`, now gives

\[
\boxed{\quad
c_d(z)=\mathbf E^{z\infty}M_d
               -\mathbf E^{\emptyset}M_d.
\quad}
\tag{CT11b}
\]

Both expectations concern the same bounded two-edge parity mark;
only the original current's source prescription differs. This is
a local-event consequence of the dimension-three IIC theorem, not
an assertion about continuity of a global avoidance event. Different
two-edge paths give the same difference because each equals CT5.
The decay bound CT7 is consequently also a positive bound on this
specific rooted-current local response.

## 4. The exact collar split, including both-source overlap

Let `L` be a nonnegative integer and define the symmetric collar

\[
K_d(L)=B_L\cup(d+B_L),\qquad B_L=[-L,L]^3\cap\mathbb Z^3.
\tag{CT12}
\]

It contains both endpoints, is invariant under `z -> d-z`, and
transforms covariantly with `d` under cubic symmetry. For the pair
`r,r+d`, its collar contribution is the original double magnetic
sum restricted to

\[
y\in r+K_d(L)\quad\text{or}\quad w\in r+K_d(L).
\tag{CT13}
\]

Let `C_{a,d,L}(h;f,g)` denote the sum of these contributions with
the actual midpoint profile `h(a(r+d/2))`. Define

\[
\begin{split}
S^f_{a,d,L}(h;f,g)
={}&b_a\sum_r\sum_{z\in K_d(L)}
 h(a(r+d/2))f(a(r+z))\,
 \mu[\tau_r O_{d,z}\,\Phi_a(g)],\\
D_{a,d,L}(h;f,g)
={}&b_a^2\sum_r h(a(r+d/2))
 \sum_{z,z'\in K_d(L)}f(a(r+z))g(a(r+z'))\\
&\hspace{15mm}\times
 \operatorname{Cov}(\sigma_r\sigma_{r+d},
                     \sigma_{r+z}\sigma_{r+z'}).
\end{split}
\tag{CT14}
\]

Then inclusion-exclusion, with the two source labels distinguished,
gives the exact identity

\[
\boxed{\quad
C_{a,d,L}=S^f_{a,d,L}(h;f,g)
          +S^f_{a,d,L}(h;g,f)-D_{a,d,L}(h;f,g).
\quad}
\tag{CT15}
\]

When `z=z'`, the overlap covariance is zero. Other double-collar
terms are retained; they are not identified with an endpoint contact.
CT15 reduces at `L=0` to the exact endpoint union split CW20.

For fixed smooth compact `h` and Schwartz `f,g`, uniformly while
`a(L+3)<=1`, CT8 yields

\[
\begin{split}
|D_{a,d,L}(h;f,g)|
&\le C_{h,f,g}b_a^2R^3
 \Big(\sum_{z\in K_d(L)}G(z)\Big)
 \Big(\sum_{z\in K_d(L)}G(z-d)\Big)\\
&\le C_{h,f,g,M}\frac{\chi(L+3)^2}{\chi(R)}.
\end{split}
\tag{CT16}
\]

For the first inequality, the sum over `r` of the absolute profile
product costs `C R^3`, uniformly in the two collar shifts. Each
crossed Wick bound in CT8 then separates into the displayed positive
susceptibility sums. The final inequality uses CT3. This improves
the naive `L^6/chi(R)` count to `chi(L)^2/chi(R)`.

## 5. Matching at the source location, with its radius dependence

Translate the local record to the magnetic source:

\[
\widetilde O_{d,z}=\tau_{-z}O_{d,z}
 =\sigma_{-z}\sigma_{d-z}\sigma_0-G(d)\sigma_0,
\qquad
\widehat O_{d,z}=\widetilde O_{d,z}-c_d(z)\sigma_0.
\tag{CT17}
\]

All these residuals are spin odd. Their sup norms are uniformly
bounded: the fixed-local oscillation bound gives
`|lambda_{sigma_0 sigma_d sigma_z}|<=3`, so
`||Ohat_{d,z}||_infty<=4`, including the reduced repeated-site cases.
Their supports grow with `|z|`, and no uniform matching rate is inferred.

Let `D` be the finite displacement list in CT2. Define its actual
finite-family residual modulus by

\[
\varepsilon_L(N)=
\max_{d\in D,\ z\in K_d(L)}\ 
\sup_{|x|_\infty>N}
 \frac{|\mu[\widehat O_{d,z}\,\tau_x\widehat O_{d,z}]|}{G(x)}.
\tag{CT18}
\]

For every fixed `L`, it is finite and tends to zero as `N` tends
to infinity by the inherited fixed-local theorem. Nothing here says
that it is uniform in `L`.

Use `Psi_a(O,F)=b_a sum_y F(ay) tau_y O`. Reindex `y=r+z`
in CT14, and set

\[
F_{a,d,z}(x)=h(x+a(d/2-z))f(x).
\tag{CT19}
\]

Then exactly

\[
S^f_{a,d,L}(h;f,g)=
 \sum_{z\in K_d(L)}c_d(z)C_a(F_{a,d,z},g)
 +\sum_{z\in K_d(L)}
       \mu[\Psi_a(\widehat O_{d,z},F_{a,d,z})\Phi_a(g)].
\tag{CT20}
\]

This places the comparison spin at the source location before any
profile expansion. For `a(L+3)<=1`, the tests in CT19 are uniformly
bounded in the source-weighted Schwartz seminorms, independently of
`L,z`. The near/far covariance proof of MS9, the uniform sup bound
after CT17, and M0 therefore give

\[
\|\Psi_a(\widehat O_{d,z},F_{a,d,z})\|_2^2
\le C_{h,f,M}\left[
 \varepsilon_L(N)+\frac{(N+1)^3}{\chi(R)}\right].
\tag{CT21}
\]

For the near sum, for each displacement `x` use
`sum_y |F(ay)F(a(y+x))|<=C R^3`; for the far sum use
the M0 magnetic covariance envelope with `G(x)`. The two bounds
are uniform in the displayed finite family. Cauchy--Schwarz with
`Phi_a(g)` and the number `O((L+1)^3)` of collar sites then pays
the complete matching error by

\[
\mathfrak m_a(L)
=C_{h,f,g,M}(L+1)^3
 \inf_{N\ge1}
 \left[\varepsilon_L(N)+\frac{(N+1)^3}{\chi(R)}\right]^{1/2}.
\tag{CT22}
\]

In particular, the collar cardinality has not been suppressed inside
an `o(1)` assertion.

## 6. Cubic cancellation and the running scalar contact

Define

\[
S_d(L)=\sum_{z\in K_d(L)}c_d(z),\qquad
\Theta_L=\frac{\beta_c}{2}S_{2e_1}(L).
\tag{CT23}
\]

By CT7, CT9, and the nesting of the collars,

\[
\boxed{\quad
0<\Theta_0=\beta_c[1-G(2e_1)]\le\Theta_L\le\Theta_{L+1},
\qquad \Theta_L\le C\chi(L+3)\le C(L+3)^2.
\quad}
\tag{CT24}
\]

Strict positivity of `1-G(2e_1)` follows from finite-temperature
finite energy. The infinite-radius limit exists in `[Theta_0,infinity]`;
its finiteness or divergence is not established here.

### Relation to the two-root collision condition

There is a limited connection to the distinct two-root avoidance
quantity in [TC][TC]. For a fixed displacement `d`, let

\[
\theta_d=\mathbf P^{0\infty,d\infty}
                     (0\not\leftrightarrow d).
\tag{CT24a}
\]

Here the event concerns the union of the two original IIC currents.
For `d=2e_1`, translation identifies it with the axial probability
used in TC. The one-sided local-window argument proves

\[
\boxed{\quad
\limsup_{|z|\to\infty}
 \frac{c_d(z)}{G(z)+G(z-d)}\le\theta_d.
\quad}
\tag{CT24b}
\]

To see this, use the two crossed avoidance terms CW19 before
taking the far-spin ratio in CT5. They are
`G(z)G(y-d) P^{0z,dy}(0 not connected d)` and
`G(y)G(z-d) P^{0y,dz}(0 not connected d)`. For a fixed large
box containing `0,d`, bound each avoidance event by nonconnection
inside that box. This is a local event. The all-direction local
IIC theorem applies as both `|z|,|y|` tend to infinity. First use
the `y` limit defining `c_d(z)`, then send `|z|` to infinity;
uniformity in the manner of escape gives the box nonconnection
probability as an upper bound for the displayed ratio. Finally
increase the box. Continuity from above of the IIC law gives CT24b.
No equality between a global finite-endpoint avoidance limit and
its IIC counterpart is used.

In particular, **if** `theta_ax=0`, then `c_{2e_1}(z)=o(G(z)+G(z-2e_1))`
and positive summation yields

\[
\Theta_L=o(\chi(L)).
\tag{CT24c}
\]

The fixed near-root contribution divided by `chi(L)` vanishes,
and fixed translations of the remaining positive susceptibility
sum cost only a constant, by GKS. This is a conditional subleading
growth statement, not summability. Even under the unproved collision
condition, `Theta_L>=Theta_0>0`; removing the normalized trace
fluctuation does not delete these microscopic source contacts.

The companion [root-transport theorem](rooted-current-transport.md),
RT19, proves that nearest-neighbor zero avoidance implies
\(\theta_d=0\) for every fixed displacement. Equivalently, both
the axial and face-diagonal zero-avoidance conditions suffice.
Under either of those equivalent hypotheses, CT24b applies with
zero right side to every actual tensor pair shape. No one of
these zero-avoidance hypotheses is established.

The symmetric profile averaging in CT20 is

\[
H_{a,d,L}h(x)=
 \sum_{z\in K_d(L)}c_d(z)h(x+a(d/2-z)).
\tag{CT25}
\]

CT9 cancels its linear Taylor term. CT7 gives the second-moment
bound

\[
\sum_{z\in K_d(L)}c_d(z)|z-d/2|^2
\le C(L+3)^2\chi(L+3).
\tag{CT26}
\]

Consequently, in the source-weighted seminorms needed to pair with
`Phi_a(g)`,

\[
[H_{a,d,L}h-S_d(L)h]f
=O\big(a^2(L+3)^2\chi(L+3)\big).
\tag{CT27}
\]

This is a bound on the full symmetric average. Bounding the shifts
one by one would lose the cancellation and give a weaker first-order
error.

Cubic symmetry makes `S_{2e_i}(L)` independent of `i`, and it makes
`S_{e_i-e_j}(L)=S_{e_i+e_j}(L)`. Thus the two actual plaquette
families cancel after CT27; no offdiagonal leading contact remains.
Let

\[
B_a(h;f,g)=C_a((\operatorname{tr}h)f,g)
                  +C_a(f,(\operatorname{tr}h)g).
\tag{CT28}
\]

For the full collar response
`C^{col}_{a,L}(h;f,g)=sum_t q_t C_{a,d_t,L}(h_t;f,g)`,
CT15--CT27 prove

\[
\boxed{\quad
\mathcal C^{\rm col}_{a,L}(h;f,g)
 =-\Theta_L B_a(h;f,g)+O(\delta_a(L)),
\quad}
\tag{CT29}
\]

where, with constants depending only on the fixed test family and M0,

\[
\begin{split}
\delta_a(L)\le C\bigg\{&
(L+1)^3\inf_{N\ge1}
  \left[\varepsilon_L(N)+\frac{(N+1)^3}{\chi(R)}\right]^{1/2}\\
&+a^2(L+3)^2\chi(L+3)
 +\frac{\chi(L+3)^2}{\chi(R)}\bigg\}.
\end{split}
\tag{CT30}
\]

For each fixed `L`, `delta_a(L)->0`. At `L=0`, the sharper exact
endpoint computation CW23--CW26 remains available, with its
`O(a^2+b_a^2R^3)` rate. CT30 is designed for the larger collar and
does not replace that sharper special case.

**A traceless consequence.** For every fixed pointwise tracefree
tensor test, the entire contribution of a fixed collar tends to zero.
This uses the original three-spin matching and cubic cancellation;
it does not require the signed exterior avoidance estimate.

## 7. A growing collar without an invented matching rate

The two explicit nonmatching terms in CT30 obey

\[
a^2(L+3)^2\chi(L+3)
 +\frac{\chi(L+3)^2}{\chi(R)}
\le C\left[R^{-2}(L+3)^4+R^{-4/3}(L+3)^4\right].
\tag{CT31}
\]

Thus both vanish along any `L=o(R^(1/3))`. This is only the
profile/overlap budget. It does not by itself pay CT22.

For any prescribed `0<gamma<1/3`, there is a nondecreasing
integer-valued choice `L=L(R)->infinity`, with `L(R)<=R^gamma`,
for which all of CT30 tends to zero. One construction is as follows.
For each integer `k>=1`, choose `N_k` so large that

\[
(k+1)^6\varepsilon_k(N_k)\le k^{-2}.
\tag{CT32}
\]

Then choose increasing thresholds `R_k` so large that, for every
`R>=R_k`, the remaining contribution
`(k+1)^6(N_k+1)^3/chi(R)` and the two terms of CT31 are at most
`k^{-2}`, and `k<=R^gamma`. This is possible by CT3. Put
`L(R)=k` on `[R_k,R_{k+1})`. This pays the matching cardinality
before increasing the collar. No effective growth rate for `R_k`
is asserted.

The modulus CT18 is independent of the test functions. The same
construction therefore works for every fixed bounded family of the
Schwartz/compact test seminorms used above; constants may depend on
that family. In particular, the collar need not be chosen anew for
each individual pair of magnetic tests.

## 8. Exterior current transport and the complete two-source residual

Let `A^{ext,L}_{a;f,g}(r,r+d)` be the original current avoidance
kernel CW18 with both external labels restricted to the complement
of `r+K_d(L)`. Define, on the unchanged actual tensor array,

\[
\mathcal E_{a,L}(h;f,g)=
 \sum_t q_t\sum_r h_t(a(r+d_t/2))
 \{\mathcal A^{\rm ext,L}_{a;f,g}(r,r+d_t)
       +\mathcal A^{\rm ext,L}_{a;g,f}(r,r+d_t)\}.
\tag{CT33}
\]

This uses exactly the original two currents, their original parity
source sets, and the event that their two nearby tensor roots are
not connected. It adds no vacuum current and takes no nonlocal
event limit under an IIC law. The finite free-box exhaustion convention
of CW15--CW19 continues to define the kernels.

Inclusion-exclusion gives, at every mesh,

\[
\operatorname{Cov}(\mathcal T_a^0(h),\Phi_a(f)\Phi_a(g))
=\mathcal E_{a,L}(h;f,g)
   +\mathcal C^{\rm col}_{a,L}(h;f,g).
\tag{CT34}
\]

Consequently the compensated exterior response

\[
\boxed{\quad
\mathcal F_{a,L}(h;f,g)
 :=\mathcal E_{a,L}(h;f,g)-\Theta_L B_a(h;f,g)
\quad}
\tag{CT35}
\]

differs from the complete actual tensor response by `O(delta_a(L))`.
For two fixed radii `L_1<=L_2`, or any two growing choices for which
the respective errors in CT30 vanish, this yields the shell transport
law

\[
\mathcal E_{a,L_2}-\mathcal E_{a,L_1}
 =(\Theta_{L_2}-\Theta_{L_1})B_a
       +O(\delta_a(L_1)+\delta_a(L_2)).
\tag{CT36}
\]

The arguments and profiles of each term are the same as CT35.
This quantifies the dependence of CW's off-endpoint sum on where
one stops calling an external spin a local contact. It is the
compensated quantity that is asymptotically independent of that
choice. A possible divergence of `Theta_L` must be retained alongside
the corresponding exterior response; the present estimates neither
prove nor exclude it.

For a fixed compact smooth vector `v`, use the actual staggered
strain `S_a(v)`, the exact score action CW30, and the unchanged
residual `R_a^0(v)=P_a^e(v)-T_a^0(S_a(v))`. Put

\[
B_a(v;f,g)=C_a((\operatorname{div}v)f,g)
                  +C_a(f,(\operatorname{div}v)g).
\tag{CT37}
\]

CT24 bounds the additional error from replacing
`tr S_a(v)` by `div v` by `C a^2 chi(L+3)`, which is covered by
CT30. The complete residual formula is therefore

\[
\boxed{\begin{split}
\mu[\mathcal R_a^0(v)\Phi_a(f)\Phi_a(g)]
={}&-\mathcal E_{a,L}(\mathcal S_a(v);f,g)\\
&-C_a(v\cdot\nabla f,g)-C_a(f,v\cdot\nabla g)\\
&-(1-\Theta_L)B_a(v;f,g)
 +O(\delta_a(L)+a^2).
\end{split}}
\tag{CT38}
\]

This holds for every fixed collar and for the slowly growing
collar construction in Section 7. It includes overlaps rather than
assuming the source supports are separated from the tensor.

If, additionally, the target homogeneous two-point limit and this
two-source Ward vanishing are assumed, take `v=x` on the supports
of compact magnetic tests, as in CW33--CW35. The necessary amplitude
condition is

\[
\mathcal E_{a,L}(\mathcal S_a(v);f,g)
 -\Theta_L B_a(v;f,g)\longrightarrow-2\Delta C(f,g).
\tag{CT39}
\]

For a growing collar, one must keep the finite-mesh `B_a` in CT39.
The mere convergence `C_a->C` supplies no rate with which to multiply
its error by a possibly growing `Theta_L`. At fixed `L`, CT39 reduces
to the necessary exterior amplitude
`(6 Theta_L-2 Delta) C(f,g)`, recovering CW36 when `L=0`.

## 9. Remaining limits and provenance

The forward results are the nonnegative local contact density CT5--CT11,
the complete inclusion-exclusion collar formula, the improved overlap
budget, the explicit growing-family matching modulus, cubic cancellation
at every fixed or sufficiently slow collar, and the compensated exterior
transport law. They do not estimate the signed exterior quantity in CT35
at the scale required to prove CT38 vanishes.

Two tempting shortcuts remain invalid. The endpoint value `Theta_0`
cannot be identified with the full trace amplitude: every additional
shell carries the explicit CT5 coefficient. Conversely, positivity of
those coefficients does not prove an infinite total contact, since CT7
is only an upper bound and supplies no nonsummable lower estimate.
The current trace-intersection probabilities in [the trace note][TC]
are different quantities from `Theta_L`; no equality between them is
asserted.

All original tensor/current identities and the endpoint special case
come from [CW][CW] at the pinned starting main. The fixed-local theorem
and its covariance modulus are adopted from [MS][MS], with the
oscillation bounds recorded in [QM][QM]. The original-current
local-limit scope in Panis's [Theorem 3.1][Panis] was consulted directly:
it covers dimension three and local events. No high-dimensional
global-avoidance localization statement or Proposition 3.3 is imported.
GKS and Lebowitz are used in their standard finite free-volume forms
before the specified spin-state exhaustion, as already used in CW19
and the coefficientwise thermal envelope.

No raw stress tightness, thermally compensated stress construction,
full nonlinear-source Ward relation, pure-power normalization,
non-Gaussian scaling law, or conformal-limit conclusion is established.

[CW]: two-source-current-stress.md
[MS]: matched-scalar-response.md
[QM]: quasilocal-odd-matching.md
[TC]: trace-current-avoidance.md
[Panis]: https://arxiv.org/html/2406.15243v2

## Fourteenth-batch continuation: the scalar collar diverges

The earlier undecided status of `Theta_infinity` is superseded by
[AC1--AC14b](axial-contact-response.md). Its two-sided comparison
of every two fixed nonzero pair contact densities outside a fixed
core, combined with nearest-neighbor nonsummability, proves
**`Theta_L->infinity`**. CT29--CT39 retain their exact formulas;
the growing scalar factor must now be treated as known to diverge.
The finite-mesh magnetic factor next to it cannot be replaced by
a limiting covariance without paying the multiplied error.

[TR1/TR9](trace-contact-renormalization.md) use the negative axial
exterior sign to show that the bare response to `Phi_a(f)^2` and
every fixed nonzero real exponential source tends to negative
infinity for the positive compact trace test specified there,
at exact magnetic variance normalization. This needs only the
fixed-collar order of limits, not the quantitative QSC adoption.

TR20--TR27 extend the present collar argument to centered
nearest-neighbor energy on its actual midpoint grid. The bounded
running coefficient `kappa_L=Theta_L/S_L^nn` cancels the leading
collar of `T_a^0(h)+kappa_L H_a(tr h)`; QSC pays the complete
error at an explicit growing radius. In the residual, the thermal
profile remains the exact `tr S_a(v)`. The signed calibrated
exterior term survives in TR27. No limit of `kappa_L`, exterior
Ward cancellation, conserved continuum tensor or conformal-limit
conclusion follows from this collar subtraction. The historical
proofs above are unchanged.

## Fifteenth-batch continuation: the complete magnetic-source collar

[Complete-source stress collars](complete-source-stress-collars.md),
CS2 and CS15--CS21, extends the present one-tensor collar to
complete complex magnetic sources and every fixed source derivative.
Its additional argument retains the full exponential in the
two-local-source remainder and pays the overlap by
\(C(L+1)^6/\chi(R)\). A sufficiently slow qualitative diagonal
may lie below \(R^\gamma\), \(0<\gamma<2/9\), after paying the
actual matching modulus; this does not assert a matching rate at
the power radius itself.

The explicit GOP7 schedule \(L=\lfloor\epsilon_*T_R^{1/3}\rfloor\)
and error \(Ce^{-cT_R}\) also pay the new overlap. The same bounded
running thermal coefficient, or its finite-separation calibration
used identically in the exterior, cancels the entire leading
source collar. CS29 gives the corresponding single-tensor Ward
formula with all source contacts retained.

[Thermal tangents](thermal-tangent-response.md), TT8--TT16, permits
adaptive collars within \(O((\log M)^2)\) of the admitted cap and
gives the selected-radius bound
\(\limsup\kappa_L\le\beta_c\coth(2\beta_c)\).
Neither this selection nor the complete-source collar proves
fixed-coefficient thermal matching or an exterior Ward limit.
