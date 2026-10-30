# The two-source stress response as a signed current-root difference

Date: 2026-10-29 (America/Los_Angeles). Eleventh exploration batch,
starting from `main@40a552f42f1e9cab3f39244c310d57bcc18f3796`.
The session-9 entry was read in full. These are author-level exploratory
derivations, not independently reviewed or formally certified results.
No priority claim is made.

**Twelfth-batch continuation.** [Contact transport through a growing
collar](current-stress-local-transport.md), CT5--CT39, evaluates every
fixed or sufficiently slowly growing root/source collar. Its leading
contact is scalar, with a positive increasing coefficient
\(\Theta_L\) starting at the endpoint coefficient below. The
compensated exterior response is asymptotically independent of
the collar; convergence of the coefficient or signed exterior
response separately is not asserted.

**Thirteenth-batch continuation.** [Contact growth](current-contact-growth.md),
CG23--CG28, rules out absolute summability of the complete actual
pair-contact array. This does not show divergence of the axial
scalar coefficient alone or of the signed tensor response.
The growing-collar compensation above remains the applicable
quantity, with its signed exterior term kept explicit.

[Quantified stress collars](quantified-stress-collars.md), QSC7--QSC11,
now supplies an explicit triple-log growing radius and a finite
source-separation calibration of its contact, with the full collar
error paid using the pinned session-8 original-Ising endpoint bound.

## 1. Advance and scope

The retained source formulation CB25 keeps a large tensor and two low
FK-color sectors in one signed equation. This note gives an alternative
**exact original-law interface for its two-magnetic-source coefficient**.
It combines the actual axial/plaquette tensor before estimating any of
its conditional colors.

The result has three parts.

* The actual tensor is a quadratic form in specified microscopic spin
  differences. Its two-source response is an explicit Wick-gradient
  expression plus a mixed finite difference of the fourth cumulant.
  The Wick expression has the paid bound
  `C chi(R)/R^2` under the inherited one-bump normalization premise.
* The cumulant is a weighted connection probability of two original
  currents. Keeping its coincident-root values gives an exact signed
  root-difference formula. An equivalent representation uses a positive
  two-current avoidance kernel before applying the signed tensor array.
* The part where a magnetic spin is literally one of a tensor pair's
  two endpoints can be evaluated by exact reindexing. Its leading
  scalar contact is
  `-beta_c(1-G(2e_1))` times the two trace-weighted magnetic covariances.
  Its remainder is `O(a^2+b_a^2 a^{-3})`. The actual offdiagonal grids
  cancel this leading collision term. The resulting off-root current
  formula is a concrete two-source Ward gate, including overlap.

The remaining signed current estimate is not proved. In particular,
positivity of each avoidance probability does not control their signed
axial/plaquette combination. The scalar coefficient just displayed is
for the **literal endpoint-collision layer in the specified pair
representation**; it is not the full trace amplitude, the retained
`alpha_ax`, or a thermal matching coefficient.

## 2. Original state, sources, and the actual pair array

Let `mu` be the prescribed critical free nearest-neighbor hard-spin
state. Write

\[
G(x-y)=\mu(\sigma_x\sigma_y),\qquad
\Phi_a(f)=b_a\sum_x f(ax)\sigma_x,
\]
\[
C_a(f,g)=\mu[\Phi_a(f)\Phi_a(g)],\qquad
u_{a,f}(x)=\mu[\sigma_x\Phi_a(f)]
          =b_a\sum_y f(ay)G(x-y).
\tag{CW1}
\]

The tests are fixed Schwartz functions, and tensor tests are initially
fixed smooth compact functions. Complex tests are allowed by linearity.
All estimates use the same-mesh M0 premise and its already adopted
consequences from VC9--VC10 and SL3:

\[
R=a^{-1},\qquad \chi(R)=\sum_{|x|_\infty\le R}G(x),\qquad
b_a^2R^3\chi(R)\le C_M,\qquad
\chi(R)\le CR^2,\qquad b_a^2\le C_Ma^{13/3}.
\tag{CW2}
\]

The translated-box/Schwartz convolution bound used below is
`sup_x sum_y |f(ay)|G(x-y) <= C_f chi(R)`, including fixed
derivatives and bounded families of microscopic test shifts. No
pointwise critical power law is assumed.

Use exactly B6.19:

\[
Q^0_{ii}(ax)=\frac{\beta_c}{2}
 (1-\sigma_{x-e_i}\sigma_{x+e_i}),
\]
\[
Q^0_{ij}\!\left(a(x+\tfrac12(e_i+e_j))\right)
 =\frac{\beta_c}{2}
 (\sigma_{x+e_i}\sigma_{x+e_j}
              -\sigma_x\sigma_{x+e_i+e_j}),\quad i<j.
\tag{CW3}
\]

The contraction `T_a^0(h)` sums diagonal entries once and offdiagonal
entries twice, with no extra `a^3`. In its canonical distinct-pair
form it is a deterministic term plus

\[
\sum_t c_t\sum_{r\in\mathbb Z^3}
 h_t(a(r+d_t/2))\sigma_r\sigma_{r+d_t}.
\tag{CW4}
\]

The finite list is

| Pair family | `d_t` | `c_t` | Profile |
| --- | --- | --- | --- |
| axial `i` | `2e_i` | `-beta_c/2` | `h_ii` |
| first plaquette diagonal `i<j` | `e_i-e_j` | `+beta_c` | `h_ij` |
| second plaquette diagonal `i<j` | `e_i+e_j` | `-beta_c` | `h_ij` |

Both plaquette families sample the same physical midpoint coset. The
first row is the original vertex grid, since `d_t/2` is integral.
This fixes the representation used for the collision split later.

## 3. Exact gradient form and the connected stress kernel

Define the dimensionless central spin difference at a vertex and the
two averaged differences at a plaquette by

\[
D_i\sigma(x)=\frac{\sigma_{x+e_i}-\sigma_{x-e_i}}2,
\]
\[
\delta_i^{ij}\sigma(x)=
 \frac{\sigma_{x+e_i}+\sigma_{x+e_i+e_j}
                   -\sigma_x-\sigma_{x+e_j}}2,
\]
\[
\delta_j^{ij}\sigma(x)=
 \frac{\sigma_{x+e_j}+\sigma_{x+e_i+e_j}
                   -\sigma_x-\sigma_{x+e_i}}2.
\tag{CW5}
\]

The hard-spin identities `sigma_x^2=1` give exactly

\[
Q^0_{ii}=\beta_c(D_i\sigma)^2,\qquad
Q^0_{ij}=\beta_c\delta_i^{ij}\sigma\,
                         \delta_j^{ij}\sigma.
\tag{CW6}
\]

For the second identity, put
`p=sigma_{x+e_i+e_j}-sigma_x` and
`q=sigma_{x+e_i}-sigma_{x+e_j}`. The product in CW6 is
`(p^2-q^2)/4=(sigma_{x+e_i}sigma_{x+e_j}
-sigma_x sigma_{x+e_i+e_j})/2`.
CW6 is a hard-spin identity; substituting unrestricted Gaussian
variables into the canonical pair formula and the gradient formula
would not preserve their equality without the self-square terms.

Let

\[
U_4(p,q,y,w)=\mu(\sigma_p\sigma_q\sigma_y\sigma_w)
 -G(p-q)G(y-w)-G(p-y)G(q-w)-G(p-w)G(q-y).
\tag{CW7}
\]

Every occurrence is labelled, including repeated sites. Set

\[
\Gamma_{a;f,g}(p,q)
 =-\frac{b_a^2}{2}\sum_{y,w}f(ay)g(aw)U_4(p,q,y,w).
\tag{CW8}
\]

It is symmetric in `p,q` and in `f,g`. For a two-point kernel `K`,
write

\[
\begin{split}
\mathscr H_a(h;K)={}&\sum_{x,i}h_{ii}(ax)
                 D_i^{(1)}D_i^{(2)}K(x,x)\\
&+2\sum_{x,i<j}h_{ij}(a(x+(e_i+e_j)/2))
       (\delta_i^{ij})^{(1)}(\delta_j^{ij})^{(2)}K(x,x).
\end{split}
\tag{CW9}
\]

Each superscript means that the finite stencil CW5 acts on that
kernel argument, with the same indicated vertex/plaquette anchor.
In particular the first term includes the four values
`K(x+e_i,x+e_i)`, `K(x+e_i,x-e_i)`,
`K(x-e_i,x+e_i)`, and `K(x-e_i,x-e_i)`, with coefficients
`(+1,-1,-1,+1)/4`.

Define the explicit Wick expression

\[
\mathscr W_a(h;f,g)=\beta_c\mathscr H_a
  (h;u_{a,f}\otimes u_{a,g}+u_{a,g}\otimes u_{a,f}).
\tag{CW10}
\]

The moment-cumulant identity for four centered linear spin fields
then gives

\[
\boxed{\quad
\operatorname{Cov}_\mu(\mathcal T_a^0(h),
                           \Phi_a(f)\Phi_a(g))
 =\mathscr W_a(h;f,g)-2\beta_c\mathscr H_a
                                     (h;\Gamma_{a;f,g}).
\quad}
\tag{CW11}
\]

This is exact, with no scale limit, source separation, or contact
deletion. The covariance subtracts the tensor mean for general
`h`; for a compact exact strain that mean is zero.

### 3.1 A paid bound for the Wick part

Translation invariance moves each finite difference in `u_{a,f}`
onto its smooth source. A stencil of fixed radius and zero coefficient
sum therefore satisfies

\[
|D_i u_{a,f}(x)|+
|\delta_i^{ij}u_{a,f}(x)|
\le C_f|b_a|a\chi(R).
\tag{CW12}
\]

This follows by the mean-value formula for the translated source and
the convolution bound after CW2, not a pointwise derivative estimate
for `G`. Since the absolute tensor coefficient sum for fixed `h`
costs `C_hR^3`, CW2 yields

\[
\boxed{\quad
|\mathscr W_a(h;f,g)|
\le C_{h,f,g}b_a^2R\chi(R)^2
\le C_{h,f,g,M}\frac{\chi(R)}{R^2}.
\quad}
\tag{CW13}
\]

The estimate is uniform on bounded test families. In particular it
is bounded by the infrared bound. It tends to zero if the spin
susceptibility deficit `chi(R)=o(R^2)` holds. Under target-power M0,
`b_a=c a^{3-Delta}` with `Delta>1/2`, the same-mesh budget in CW2
gives the explicit rate

\[
|\mathscr W_a(h;f,g)|\le C a^{2\Delta-1}.
\tag{CW14}
\]

Target-power M0 is an additional hypothesis, not a newly established
normalization. For a cut off polynomial vector of degree `m<=2`, the
elementary absolute coefficient proof of CW13 has the separate
factor `L^{m+2}` for its strain. We do not claim a uniform growing
cutoff Wick estimate from this argument.

## 4. The original two-current connection and avoidance kernels

Start on a finite free graph containing all marked sites. Write
`P^{A}` for the original random-current law with parity source set
`A`, with weights `prod_e beta_c^{n_e}/n_e!`. A repeated source
cancels: the pair `p,y` means `{p} symmetric_difference {y}`.
Connections are in the support of `n_1+n_2`, and a vertex is
connected to itself by the length-zero path.

The standard switching identity for the four-point Ursell function
gives

\[
U_4(p,q,y,w)
 =-2G(p-y)G(q-w)
 (P^{\{p\}\triangle\{y\}}\otimes
  P^{\{q\}\triangle\{w\}})
                   [p\leftrightarrow q].
\tag{CW15}
\]

For four distinct sites this is the usual connection representation
of the Ursell function; see [the random-current exposition][RC],
equation (24). The collision extension needed here can also be
checked directly, and is not obtained by deleting diagonal sets.

* If `p=q`, the connection event is certain and
  `U_4(p,p,y,w)=-2G(p-y)G(p-w)`.
* If `y=w`, both sourced currents meet at `y`, so the event is
  again certain, consistently with
  `U_4(p,q,y,y)=-2G(p-y)G(q-y)`.
* If `p=y`, one current is sourceless. Switching source sets
  `{p,q}` and `{p,w}` to `{q,w}` and the empty set gives
  `G(q-w) P^{empty,qw}[p connected q]=G(p-q)G(p-w)`.
  This is exactly CW15 for that collision. The case `q=w` is
  the same.
* If `p=w` or `q=y`, the two source paths already meet at that
  common marked site. The event is certain and gives the direct
  repeated-spin cumulant. Further coincidences are covered by
  these same identities, including `U_4(p,p,p,p)=-2`.

For infinite volume, one can define the probability in CW15 by
increasing free-box limits. Its limit exists from CW15 because the
four spin moments and the strictly positive two-point denominators
converge. This definition suffices here; no new continuity theorem
for a nonlocal event under a changed current law is needed. The
finite-volume switching formula is retained before all limits.

Substitution in CW8 gives the concrete original-current kernel

\[
\boxed{\quad
\Gamma_{a;f,g}(p,q)
 =b_a^2\sum_{y,w}f(ay)g(aw)G(p-y)G(q-w)
                       P^{py,qw}[p\leftrightarrow q].
\quad}
\tag{CW16}
\]

For nonnegative tests it is nonnegative. Its full symmetry follows
from CW8 or switching; no symmetry of a particular chosen pair of
current source sets is being assumed. Most importantly,

\[
\boxed{\quad \Gamma_{a;f,g}(p,p)=u_{a,f}(p)u_{a,g}(p).\quad}
\tag{CW17}
\]

These diagonal values appear in CW9. Replacing the kernel by a
separated-point formula and discarding them changes the tensor
response.

It is useful to define the avoidance kernel

\[
\mathcal A_{a;f,g}(p,q)
 =b_a^2\sum_{y,w}f(ay)g(aw)G(p-y)G(q-w)
                         P^{py,qw}[p\not\leftrightarrow q].
\tag{CW18}
\]

Then `A_fg(p,q)=u_f(p)u_g(q)-Gamma_fg(p,q)`, so exactly

\[
\boxed{\quad
\operatorname{Cov}(\sigma_p\sigma_q,\Phi_a(f)\Phi_a(g))
 =\mathcal A_{a;f,g}(p,q)+\mathcal A_{a;g,f}(p,q).
\quad}
\tag{CW19}
\]

For nonnegative tests both terms are positive. At `p=q` they
vanish. The summands with `y=w` vanish too, since the two currents
then share the external source vertex. Thus the identity
`sigma_y^2=1` cancels every external equal-site contribution
pointwise, before a tensor sum. Root/source collisions such as
`y=p` need not vanish and are retained next.

All fixed-mesh source sums converge absolutely: bounded spin
moments and summable source profiles suffice. Finite profile
truncation, then free-box exhaustion, proves CW11 and CW16--CW19
in the original state. No extensively tilted current measure is
introduced.

## 5. The literal root/source collision layer is explicit

For one canonical tensor pair `p,q=p+d`, define its collision part
by restricting the two labelled magnetic sums to
`y in {p,q} or w in {p,q}`. The union is important: summing the
two conditions separately double counts pairs with both labels at
the tensor endpoints.

Direct use of `sigma_p^2=sigma_q^2=1` gives the exact pair formula

\[
\begin{split}
\mathcal C^{\rm end}_{a;p,q}(f,g)
={}&b_a\{f(ap)[u_{a,g}(q)-G(d)u_{a,g}(p)]\\
&\qquad+f(aq)[u_{a,g}(p)-G(d)u_{a,g}(q)]
                  +(f\leftrightarrow g)\}\\
&-b_a^2[ f(ap)g(aq)+f(aq)g(ap)](1-G(d)^2).
\end{split}
\tag{CW20}
\]

The last line subtracts precisely the two nonzero double-counted
endpoint pairs. Equal endpoints of the two magnetic labels have
zero covariance and need no additional subtraction. Repeated tests
`f=g` retain their labelled multiplicities in this formula.

For a midpoint profile `h`, introduce the smooth test operator

\[
\begin{split}
\mathcal L_{a,d}(h,f)(z)
={}&h(z-ad/2)f(z-ad)+h(z+ad/2)f(z+ad)\\
&-G(d)[h(z-ad/2)+h(z+ad/2)]f(z),
\end{split}
\tag{CW21}
\]

and the explicit deterministic overlap sum

\[
\begin{split}
\mathcal D_{a,d}(h;f,g)
={}&b_a^2(1-G(d)^2)\sum_rh(a(r+d/2))\\
&\quad\times[f(ar)g(a(r+d))+f(a(r+d))g(ar)].
\end{split}
\tag{CW22}
\]

Reindex `u_{a,g}(q)` by `q` and `u_{a,g}(p)` by `p` in CW20.
No profile freezing is needed. The collision response of the
complete tensor CW4 is exactly

\[
\boxed{\quad
\mathcal C^{\rm end}_a(h;f,g)
 =\sum_t c_t\{ C_a(\mathcal L_{a,d_t}(h_t,f),g)
       +C_a(f,\mathcal L_{a,d_t}(h_t,g))
       -\mathcal D_{a,d_t}(h_t;f,g)\}.
\quad}
\tag{CW23}
\]

This is an exact scalar-source representation of the entire literal
collision layer, at the actual tensor grids.

### 5.1 Its leading scalar coefficient and quantitative remainder

Symmetric Taylor expansion in CW21 cancels the first-order term.
With `partial_d=d dot nabla`,

\[
\begin{split}
\mathcal L_{a,d}(h,f)
={}&2(1-G(d))hf\\
&+a^2\left\{\frac{1-G(d)}4(\partial_d^2h)f
                  +(\partial_dh)(\partial_df)
                  +h\partial_d^2f\right\}
 +O_{\mathcal S}(a^4).
\end{split}
\tag{CW24}
\]

The remainder is in the source-weighted Schwartz seminorms needed
by the inherited magnetic covariance envelope. Thus the error in
the first line alone is `O(a^2)` after either pairing in CW23.
Moreover

\[
|\mathcal D_{a,d}(h;f,g)|\le C_{h,f,g,d}b_a^2a^{-3}.
\tag{CW25}
\]

Cubic symmetry makes all axial `G(2e_i)` equal. It also gives
`G(e_i-e_j)=G(e_i+e_j)`, so the leading contributions from the two
oppositely signed plaquette families in CW4 cancel. We obtain

\[
\boxed{\begin{split}
\mathcal C^{\rm end}_a(h;f,g)
={}&-\beta_c[1-G(2e_1)]\{
 C_a((\operatorname{tr}h)f,g)
             +C_a(f,(\operatorname{tr}h)g)\}\\
&+O_{h,f,g,M}(a^2+b_a^2a^{-3}).
\end{split}}
\tag{CW26}
\]

Under CW2 the last error is `O(a^{4/3})`. For a pointwise
tracefree tensor test, the whole literal collision layer therefore
vanishes at that rate. There is no missing offdiagonal source
shift: CW21 used both actual midpoint offsets before expanding.

For `h=S_a(v_L)` with cut off polynomial vectors of degree at
most two, CW23--CW26 have errors uniform in `L>=1`. Every term
there contains a magnetic test at its tensor location, so its
source-weighted Schwartz seminorms are uniformly bounded. This
is distinct from the Wick estimate CW13, whose elementary proof
has the separate cutoff cost stated after CW14.

The contact coefficient in CW26 depends on the fixed distinct-pair
description CW4. Enlarging the collision tube to nearby sites
would move further terms from the off-root response into this
coefficient. No such change is made here, and CW26 is not an
identification of the full stress trace amplitude.

## 6. A finite-current gate for the complete two-source Ward relation

Let `A_off` denote CW18 with both external sums restricted to
`y,w not in {p,q}`. Define the explicit signed off-root response

\[
\begin{split}
\mathcal E_a(h;f,g)
 =\sum_t c_t\sum_r h_t(a(r+d_t/2))
 \{\mathcal A^{\rm off}_{a;f,g}(r,r+d_t)
  +\mathcal A^{\rm off}_{a;g,f}(r,r+d_t)\}.
\end{split}
\tag{CW27}
\]

By CW19 and the union split defining CW20,

\[
\operatorname{Cov}(\mathcal T_a^0(h),\Phi_a(f)\Phi_a(g))
 =\mathcal C^{\rm end}_a(h;f,g)+\mathcal E_a(h;f,g)
\tag{CW28}
\]

exactly. This formula specifies the law, all current source sets,
the event, the actual pair orientations, the midpoint weights, and
every source collision. It is not a definition of an unspecified
Ward remainder.

For a compact smooth vector `v`, let `bar v_a` and `S_a(v)` be
the unchanged edge averaging and actual staggered strain in
B6.20--B6.24. Put

\[
\mathscr D_a(v,f)(z)=\sum_j
 \frac{(\bar v_{j,a}f)(z+ae_j)
                -(\bar v_{j,a}f)(z-ae_j)}{2a}.
\tag{CW29}
\]

The exact original two-source score identity B6.17 reads

\[
\mu[\mathcal P_a^{\rm e}(v)\Phi_a(f)\Phi_a(g)]
 =-C_a(\mathscr D_a(v,f),g)-C_a(f,\mathscr D_a(v,g)).
\tag{CW30}
\]

There is no external overlap remainder in CW30. The mean of the
tensor at a compact exact strain vanishes by telescoping and cubic
symmetry. Combine CW26, CW28, and CW30, and use
`tr S_a(v)=div v+O(a^2)` and
`D_a(v,f)=div(vf)+O_S(a^2)`. With

\[
\vartheta_{\rm end}=\beta_c[1-G(2e_1)],
\tag{CW31}
\]

the actual residual `R_a^0=P_a^e-T_a^0(S_a(v))` satisfies

\[
\boxed{\begin{split}
\mu[\mathcal R_a^0(v)\Phi_a(f)\Phi_a(g)]
={}&-\mathcal E_a(\mathcal S_a(v);f,g)\\
&-C_a(v\cdot\nabla f,g)-C_a(f,v\cdot\nabla g)\\
&-(1-\vartheta_{\rm end})\{
 C_a((\operatorname{div}v)f,g)
       +C_a(f,(\operatorname{div}v)g)\}\\
&+O_{v,f,g,M}(a^2+b_a^2a^{-3}).
\end{split}}
\tag{CW32}
\]

Thus the vanishing of this **specified two-source coefficient** is
equivalent to the vanishing of the signed expression on the right
before its error. The formulation uses only original two-current
avoidance probabilities and two-point functions. It does not require
separate estimates for the retained first and third color sectors,
and it does not assert that either sector vanishes individually.

The useful cancellation in the collision layer is already paid.
The remaining current sum is not. Absolute values in CW27 give
only `C b_a^2 R^3 chi(R)^2 <= C_M chi(R)=O(R^2)` for fixed
profiles. A new signed comparison of its axial and plaquette root
orientations, or another exact contact cancellation, is needed.
Neither `P[avoid]<=1` nor a scalar current-intersection estimate
by itself proves CW32 tends to zero.

This is a two-source interface. The finite-dimensional nonlinear
magnetic source gate CB25 and the joint magnetic/even source
formula JW40 retain their broader quantifiers; CW32 is not a
replacement for their higher-source estimates.

## 7. A conditional diagnostic for the near-diagonal connected sector

There is a sharp consequence if one assumes the target-power M0
premise with `Delta>1/2` and a nonzero homogeneous two-point limit

\[
C_a(f,g)\longrightarrow
C(f,g)=\iint f(x)g(y)|x-y|^{-2\Delta}\,dx\,dy.
\tag{CW33}
\]

Take compact tests `f,g` and a compact vector `v` equal to `x`
on a neighborhood of their supports. Distributional homogeneity
gives

\[
C(\operatorname{div}(vf),g)
 +C(f,\operatorname{div}(vg))=2\Delta C(f,g).
\tag{CW34}
\]

If the two-source stress residual vanishes for this `v`, CW30
forces the tensor response to converge to `-2Delta C(f,g)`.
Since CW14 pays disappearance of the Wick part, CW11 then requires

\[
\beta_c\mathscr H_a(\mathcal S_a(v);\Gamma_{a;f,g})
 \longrightarrow\Delta C(f,g).
\tag{CW35}
\]

Also `div v=3` on the source supports, so CW26 and CW28 require

\[
\mathcal E_a(\mathcal S_a(v);f,g)
 \longrightarrow(6\vartheta_{\rm end}-2\Delta)C(f,g).
\tag{CW36}
\]

These are diagnostic necessary amplitudes under the displayed
additional assumptions, not proved limits. In particular a blanket
estimate making the mixed microscopic root difference of the
connected kernel as small as CW13 would erase the required stress
action whenever `C(f,g)` is nonzero. The stress information resides
at the near-diagonal root scale, with its explicit coincident values
CW17, even when ordinary macroscopic four-point convergence is
available. Conversely, a nonzero limit in CW35 would not by itself
prove that a fixed macroscopic `Phi(f)` has a non-Gaussian law: the
root-difference test is singular at the lattice diagonal and is not
one of the fixed Schwartz four-field tests in that assertion.

## 8. Provenance and remaining limits

The unchanged actual tensor and exact two-source score action are
from [translation contact transport][TT], B6.17 and B6.19--B6.24.
The M0/Schwartz sliding budgets are from [the color reduction][VC],
VC9--VC10, and SL3 of [the linear stress reduction][SL]. The full
retained magnetic source gate is [CB25][CB]; [JW41--JW43][JW]
give a different exact conditional decomposition of the same tensor
response. Those adopted source records were read at session-9
publication `bdf7ba540c5ba530bb1db3799097986b972278f5`, unchanged
in the starting main of this batch.

The random-current identity CW15 is standard. Its finite-volume
form and switching interpretation are credited to [RC], equation
(24), with the collision extension explicitly checked above. No
estimate from a quartic or otherwise changed law is imported.

The advances here are the actual-grid gradient/current-root
interface, the paid Wick-gradient budget, the complete endpoint
collision operator and scalar coefficient, and the resulting signed
two-source avoidance gate. The companion [retained hierarchy](retained-stress-hierarchy.md) pays
conditional source truncation for every fixed number of tensor insertions.
The current-root estimate in CW32, the signed full source hierarchy, tensor convergence, trace/virial control,
and the original full conformal-limit proposition remain open.

[TT]: translation-contact-transport.md
[VC]: stress-vector-color-reduction.md
[SL]: stress-linear-reduction.md
[CB]: fk-color-retained-source.md
[JW]: joint-retained-stress-source.md
[RC]: https://www.unige.ch/~duminil/publi/2016EMS_proceedings.pdf

## Fourteenth-batch continuation: divergent collars and thermal subtraction

The complete collar extension [CT](current-stress-local-transport.md)
replaces the endpoint-only coefficient by `Theta_L`. The subsequent
[AC1--AC14b](axial-contact-response.md) prove a two-sided comparison
of all fixed nonzero pair contact densities outside a fixed core,
and hence **`Theta_L->infinity`**. AC applies published local
current surgery separately to the two CW19 crossed terms, retaining
the labelled remote sources and full avoidance; it does not take
a global avoidance limit or assume rooted-current collision.

[TR1/TR9](trace-contact-renormalization.md) show that the actual
bare diagonal tensor has response tending to negative infinity
against `Phi_a(f)^2` and every fixed nonzero real exponential
source, for nonnegative compact `f` at exact variance normalization
and `h=psi I`, with `psi>=0` equal to one on its support. The
endpoint collision coefficient alone therefore does not describe
the complete bare trace response. This is not a negative answer
to the original spin-field conformal-limit proposition.

TR20--TR27 construct a bounded running nearest-neighbor thermal
addition with `kappa_L=Theta_L/S_L^nn`. It cancels the complete
leading collar at QSC's explicit radius and leaves an exact signed
calibrated exterior current term in the two-source Ward equation.
No convergence of `kappa_L` or estimate forcing that exterior
equation to vanish is proved. The original current identities and
conditional diagnostic amplitudes above remain historical inputs;
collar cancellation does not establish a conserved stress or the
full magnetic-source hierarchy.
