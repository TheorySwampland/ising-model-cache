# Surface bounds for finite Poisson contact coefficients

Date: 2026-10-28 (America/Los_Angeles). Eighth exploration batch.
The complete session-9 `ENTRY.md` and repository `AGENTS.md` were read.
Working source snapshot: `main@534333a2609094e7afb9df3a50a9d7817a4a6dd9`;
the preceding session-9 publication is
`d2b01c344bc5b29269ca702f402468db5e27ae32`.
Status: author derivation, without an independent review or a
literature-priority claim.

**Ninth-batch continuation.** [The stress-vector chain defect](stress-vector-chain-defect.md)
finds a fixed contact reduction for the specified $U_j$, with at most 42 terms
and summed multiplier norm $156/q_*$. PC15 pays that subtraction directly,
leaving a radius-two polynomial to which the growing-boundary method below
can still be applied. [Even contact-response range](even-contact-response-range.md)
classifies the enhanced thermal contact pairing: its annihilator among fixed
local densities is exactly constants plus finite lattice differences. No
quantitative boundary decay is inferred from either development.


## 1. What is paid

The finite Poisson representation in GR22--GR24 of
[growing contact replacement](growing-contact-replacement.md) left its
inverse cost unspecified. This note supplies an explicit bound,
uniform in every exterior boundary condition. A cube of radius `r`
admits a representation

\[
 O-P_{B_r}O=\sum_{x\in B_r}(\sigma_x-m_x)g_{x,r},
 \qquad \partial_xg_{x,r}=0,
\]

whose weighted `L²` coefficient sum grows at most as a polynomial in
`r` times \(\exp(C\beta_c r^2)\). The summed supremum norm has the same
surface exponential form. Every multiplier has support in the cube
and its nearest exterior boundary. The construction applies in
particular to \(U-\lambda_U\sigma_0\) and the signed odd vector records
in [the stress reduction](stress-linear-reduction.md).

At \(r\asymp\sqrt{\log R}\), both coefficient norms are polynomial in
`R`, the physical support tends to zero, and the contact part can be
removed after one extra factor `R` in a linear insertion into the
original magnetic source experiment. Fixed local-even sources are
also allowed in their established complex Laplace neighborhood.
Arbitrary bounded signed masks, including either lattice parity, are
allowed in the insertion. A precise growing-boundary predictor is
left as the quantitative matching gate.

This is a coefficient estimate, not a claim that the logarithmic
radius is optimal for weak source pairings. CQ40 of
[the combined quotient note](combined-contact-quotient.md), combined
with the later susceptibility lower bound, already permits a small
polynomial radius after one magnetic derivative factor. Section 6
also gives a direct two-copy response bound that avoids inverse costs.
Neither observation supplies controlled contact coefficients at those
larger radii.

## 2. The original finite conditional chain

Keep the original critical zero-field nearest-neighbor Ising state
\(\mu\), without a changed retained law. For a finite cube

\[
 B=B_r=[-r,r]^3\cap\mathbb Z^3,\quad
 L=2r+1,\quad n=L^3,
\]

let \(\partial B\) be its one-site exterior vertex boundary. Fix a
boundary spin configuration \(\tau\) on \(\partial B\), and write
\(\pi_B^\tau\) for the conditional Gibbs law in the cube. Its
Hamiltonian includes all original internal bonds and all original
bonds crossing from `B` to \(\partial B\). No interactions are removed.

For a fixed real bounded local record `O`, take `r` large enough that
\(\operatorname{supp}O\subset B\), and write

\[
 M=\|O\|_\infty,\qquad
 P_BO=\mu(O\mid\sigma_{B^c}),\qquad F_r=O-P_BO.
 \tag{PC1}
\]

The one-site conditional means and variances are

\[
 m_x=\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),
 \qquad q_x=1-m_x^2,\qquad \xi_x=\sigma_x-m_x.
 \tag{PC2}
\]

All six neighbors, including exterior neighbors, are included. Put
\(P_x=\mu(\,\cdot\mid\sigma_{x^c})\) and

\[
 \mathcal L_B=\sum_{x\in B}(P_x-I),\qquad
 p_*=(1+e^{12\beta_c})^{-1}.
 \tag{PC3}
\]

This is a continuous-time heatbath chain with rate one at **each**
site. Its flip rate
\(c_x(\sigma)=\pi_B^\tau(-\sigma_x\mid\sigma_{x^c})\) satisfies
\(c_x\ge p_*\), uniformly in `B`, `x`, and `τ`.

### A boundary-uniform spectral estimate

Order the sites lexicographically, with one coordinate varying
fastest. Let \(w_r\) be the maximum number of internal bonds crossing
between an initial segment of this order and its complement. Then

\[
 w_r\le L^2+L+1\le3L^2.
 \tag{PC4}
\]

Indeed an initial segment consists of complete planes, then complete
rows within the next plane, then part of one row. At most \(L^2\),
`L`, and one bonds cross the cut in the respective coordinate
directions. Boundary bonds are not part of this count.

For every boundary configuration,

\[
 \boxed{\quad
 \operatorname{gap}(-\mathcal L_B;\pi_B^\tau)
 \ge\gamma_r:=\frac{p_*}{n}e^{-4\beta_c w_r}.
 \quad}
 \tag{PC5}
\]

**Proof.** Join configurations \(\sigma\) and \(\eta\) by changing
each differing coordinate in the declared order. The path has at
most `n` edges. At a directed edge \(e=(\omega,\omega^{i})\), the
coordinates before `i` in \(\omega\) agree with \(\eta\), and those
at and after `i` agree with \(\sigma\). Form the complementary hybrid
\(\zeta\) by taking the earlier coordinates from \(\sigma\) and
the remaining coordinates from \(\eta\). For this fixed edge, the
map \((\sigma,\eta)\mapsto\zeta\) is injective.

In the ratio

\[
 \frac{\pi_B^\tau(\sigma)\pi_B^\tau(\eta)}
      {\pi_B^\tau(\omega)\pi_B^\tau(\zeta)},
\]

all exterior-field terms cancel coordinate by coordinate. Internal
bonds lying on one side of the cut also cancel. For a crossing bond,
the change in the sum of its two spin products has absolute value
at most four. Consequently the ratio is at most
\(e^{4\beta_c w_r}\), and

\[
 \sum_{(\sigma,\eta):\,e\in\gamma_{\sigma\eta}}
 \pi_B^\tau(\sigma)\pi_B^\tau(\eta)
 \le e^{4\beta_c w_r}\pi_B^\tau(\omega).
\]

Expand
\(\operatorname{Var}_{\pi}(f)=\frac12\sum_{\sigma,\eta}
\pi(\sigma)\pi(\eta)[f(\sigma)-f(\eta)]^2\), telescope along each
path, and use Cauchy--Schwarz with path length at most `n`. Regroup
the resulting terms by directed edges and use
\(\pi(\omega)c_i(\omega)\ge p_*\pi(\omega)\). This gives

\[
 \operatorname{Var}_{\pi}(f)
 \le\frac{n e^{4\beta_c w_r}}{p_*}\,
 \frac12\sum_{\omega,i}\pi(\omega)c_i(\omega)
       [f(\omega^i)-f(\omega)]^2.
\]

The last sum is the Dirichlet form of \(-\mathcal L_B\), proving
(PC5). The proof shows why arbitrary boundary conditions cost no
additional exponential in the volume. ∎

## 3. Explicit finite contact coefficients

For each boundary, take the conditionally centered finite solution

\[
 -\mathcal L_Bu_r=F_r,\qquad P_Bu_r=0.
 \tag{PC6}
\]

Irreducibility gives existence and uniqueness. Boundary spins are
parameters in this finite linear system, so `u_r` is an actual local
function supported in \(B\cup\partial B\). Let

\[
 g_{x,r}=\partial_xu_r
  =\tfrac12[u_r|_{\sigma_x=1}-u_r|_{\sigma_x=-1}].
\]

Then \(g_{x,r}\) is independent of \(\sigma_x\), and

\[
 \boxed{F_r=\sum_{x\in B}\xi_xg_{x,r}.}
 \tag{PC7}
\]

This follows from
\((I-P_x)u_r=\xi_x\partial_xu_r\). For odd `O`, simultaneous spin
flip of the interior and boundary sends `u_r` to \(-u_r\), by
uniqueness of (PC6); the multipliers \(g_{x,r}\) are therefore even.

### The weighted coefficient norm that enters source pairings

Define the norm of this particular representation by

\[
 \mathcal C_{2,r}(O)
 :=\sum_{x\in B}\|\sqrt{q_x}\,g_{x,r}\|_{L^2(\mu)}.
 \tag{PC8}
\]

All expectations in (PC8) are under the original infinite-volume
state. A uniform finite-volume estimate pays them:

\[
 \boxed{
 \mathcal C_{2,r}(O)
 \le M\sqrt{\frac n{\gamma_r}}
 =\frac{Mn}{\sqrt{p_*}}e^{2\beta_c w_r}.}
 \tag{PC9}
\]

**Proof.** On each conditional fiber, the spectral theorem and (PC5)
give

\[
 \begin{split}
 \sum_{x\in B}\pi_B^\tau[q_xg_{x,r}^2]
 &=\langle u_r,-\mathcal L_Bu_r\rangle_{\pi_B^\tau}\\
 &=\langle F_r,(-\mathcal L_B)^{-1}F_r\rangle_{\pi_B^\tau}\\
 &\le\gamma_r^{-1}\operatorname{Var}_{\pi_B^\tau}(O)
 \le\gamma_r^{-1}M^2.
 \end{split}
\]

Disintegrate `μ` over the exterior and then use Cauchy--Schwarz in
the `n` contact centers. ∎

Thus the inverse is controlled in the Dirichlet norm that the exact
Boolean source identity uses. This is a finite-block upper bound;
it does not assert an infinite-volume spectral gap or a finite
infinite-volume Poisson energy for an arbitrary record.

### A supremum bound, if an actual coefficient bound is required

There is also the uniform estimate

\[
 \boxed{
 \mathcal C_{\infty,r}(O):=\sum_{x\in B}\|g_{x,r}\|_\infty
 \le \frac{2Mn}{\gamma_r}
       \left[1+\frac n2(\log2+12\beta_c)\right]
 \le C_{\beta_c}M n^3e^{4\beta_c w_r}.}
 \tag{PC10}
\]

To see this, the number of internal and crossing bonds is at most
`6n`, so every conditional spin configuration has probability at
least
\(\pi_{\min}\ge2^{-n}e^{-12\beta_cn}\).
The semigroup representation for (PC6) and its `L²` spectral decay
give

\[
 \|e^{t\mathcal L_B}F_r\|_\infty
 \le 2M\min\{1,\pi_{\min}^{-1/2}e^{-\gamma_rt}\}.
\]

Integration in `t` bounds
\(\|u_r\|_\infty\) by
\(2M\gamma_r^{-1}[1+\frac12\log(\pi_{\min}^{-1})]\).
Use \(\|\partial_xu_r\|_\infty\le\|u_r\|_\infty\) and sum over
the contact centers. The constants do not depend on the exterior
configuration. Since every multiplier has at most \(C n\) possible
coordinates, the existing coordinate-oscillation norm also satisfies

\[
 \sum_{x\in B}\Omega(g_{x,r})
 \le C_{\beta_c}M n^4e^{4\beta_c w_r}.
 \tag{PC11}
\]

These are intentionally coarse constructive upper bounds. They
are compatible with the spin-channel lower cost in GR33--GR34;
no bounded-cost approximation to a spin has been inferred.

## 4. Original source experiments and arbitrary masks

Use the actual variance normalization

\[
 \Phi_R(f)=b_R\sum_z f(z/R)\sigma_z,
 \quad b_R^2R^3\asymp\chi(R)^{-1},
 \quad cR^{4/3}\le\chi(R)\le CR^2,
 \quad b_R\le CR^{-13/6}.
 \tag{PC12}
\]

These are the previously adopted inputs recorded in GR5; no target
power or magnetic exponent is being imposed. Let

\[
 X_R(\mathbf z,\mathbf s)
 =\sum_jz_j\Phi_R(f_j)
  +\sum_ks_k\mathcal E_R^{A_k}(h_k),
 \qquad
 \mathcal E_R^{A}(h)=R^{-2}\sum_yh(y/R)(A_y-\mu A),
 \tag{PC13}
\]

where the \(A_k\) are fixed bounded local even records. The source
profiles are fixed real Schwartz functions; compact smooth profiles
are included. The existing odd-source envelope and
[even-field Laplace estimate](even-core-laplace-control.md) give

\[
 \sup_{R\ge1,\,z\in K^+}\mu e^{2\operatorname{Re}X_R(z)}<\infty
\]

on a slightly enlarged compact source set \(K^+\): magnetic source
variables range in arbitrary compact complex sets, and the even
variables stay in a sufficiently small common complex neighborhood
that permits the fixed Hölder dilations. When the even sources are
absent there is no restriction on the compact magnetic source set.

For an arbitrary deterministic mask \(|\omega_{R,y}|\le1\), a
Schwartz profile `h`, and a field coefficient `c_R`, put

\[
 Z_{R,r}^{O,\omega}(h)
 =c_R\sum_y\omega_{R,y}h(y/R)\tau_yF_r.
 \tag{PC14}
\]

The mask may be either parity indicator, a signed combination of
the parities, or any other bounded mask. Uniformly on `K`,

\[
 \boxed{
 \left|\mu[Z_{R,r}^{O,\omega}(h)e^{X_R}]\right|
 \le C_K |c_R| R^3(b_R+R^{-2})\mathcal C_{2,r}(O).}
 \tag{PC15}
\]

With purely magnetic sources, omit the \(R^{-2}\) term. Multiplying
the insertion by a deterministic factor multiplies the right side
by its absolute value. Every fixed derivative in the original
source variables obeys the same estimate with a new constant.

**Proof.** At a contact center `v`, decompose the source exactly as
\(X_R=A_v+\sigma_vT_v\), with both `A_v` and `T_v` independent of
\(\sigma_v\). Fixed local support and bounded source profiles give

\[
 |T_v|=|\partial_vX_R|\le C_K(b_R+R^{-2})
\]

uniformly in `v`. The one-site conditional identity is

\[
 \mu[\xi_vg e^{X_R}]
 =\mu[q_vg\,\partial_ve^{X_R}],
 \qquad \partial_vg=0.
 \tag{PC16}
\]

Since \(\partial_ve^{X_R}=e^{A_v}\sinh T_v\),

\[
 |\partial_ve^{X_R}|
 \le |T_v|e^{2|T_v|}e^{\operatorname{Re}X_R}.
\]

Cauchy--Schwarz and \(q_v\le1\) therefore yield

\[
 |\mu[\xi_vg e^{X_R}]|
 \le C_K(b_R+R^{-2})\|\sqrt{q_v}g\|_2.
\]

Insert (PC7), use translation invariance of `μ` for the coefficient
norm, take absolute values of the masks, and use
\(\sum_y|h(y/R)|\le C_hR^3\). This proves (PC15), without any
positivity assumption on the mask or on the record. Source
derivatives follow from Cauchy's formula on \(K^+\). ∎

The source envelope is used under `μ`; no mixing or covariance
bound for a signed source-tilted Gibbs law has been substituted.

## 5. One magnetic derivative factor with controlled coefficients

Set \(c_R=b_R\), and multiply the insertion by `R`. Equations
(PC12) and (PC15) give

\[
 \begin{array}{ll}
 \displaystyle
 \sup_K|\mu[R Z_{R,r}^{O,\omega}(h)e^{X_R}]|
 \le C_K\frac R{\chi(R)}\mathcal C_{2,r}(O)
 \le C_K R^{-1/3}\mathcal C_{2,r}(O),
 &\text{magnetic sources only},\\[2mm]
 \displaystyle
 \sup_K|\mu[R Z_{R,r}^{O,\omega}(h)e^{X_R}]|
 \le C_K(R^{-1/3}+R^{-1/6})\mathcal C_{2,r}(O),
 &\text{joint magnetic/even sources}.
 \end{array}
 \tag{PC17}
\]

Choose, for definiteness,

\[
 r_R=\max\!\left\{r_0,
     \left\lfloor\sqrt{\frac{\log R}{96\beta_c}}\right\rfloor\right\},
 \qquad R>1,
 \tag{PC18}
\]

where `r_0` contains the fixed record. Since
\(2\beta_cw_{r_R}\le8\beta_cr_R^2+O(r_R)\), the explicit bounds give

\[
 \mathcal C_{2,r_R}(O)\le M R^{1/12+o(1)},\qquad
 \mathcal C_{\infty,r_R}(O)
   +\sum_x\Omega(g_{x,r_R})\le M R^{1/6+o(1)}.
 \tag{PC19}
\]

All multipliers have physical support radius at most
\((r_R+1)/R\to0\). In this explicit family,

\[
 \boxed{
 \begin{array}{ll}
 \displaystyle
 \sup_K|\mu[R Z_{R,r_R}^{O,\omega}(h)e^{X_R}]|
 \le C_K R^{-1/4+o(1)},
 &\text{magnetic sources only},\\[1mm]
 \displaystyle
 \sup_K|\mu[R Z_{R,r_R}^{O,\omega}(h)e^{X_R}]|
 \le C_K R^{-1/12+o(1)},
 &\text{joint magnetic/even sources}.
 \end{array}}
 \tag{PC20}
\]

The same rates hold for every fixed source derivative. The statements
are along all real `R` tending to infinity, since only the local
block radius is rounded.

This does **not** prove that the enhanced innovation converges to
zero in `L²` or in a strong distribution topology. There is one
enhanced innovation insertion into a source experiment built from
the previously controlled fields. Exponentiating that enhanced
insertion would be a different assertion.

## 6. A response-only estimate without a Poisson inverse

For clarity, coefficient size is not necessary for every weak
boundary replacement. The following elementary estimate can be
strictly better than (PC15), while saying nothing about multipliers.

Take two conditionally independent samples of the spins in `y+B`,
with the same exterior. Denote their observables and complete
sources by \(O,O'\) and \(X,X'\). Conditional exchangeability gives

\[
 \mu[(O-P_{y+B}O)e^X]
 =\tfrac12\mathbb E[(O-O')(e^X-e^{X'})].
 \tag{PC21}
\]

Both complete configurations have marginal law `μ`. Moreover,

\[
 |X-X'|\le C_K n(b_R+R^{-2}),\qquad
 |e^z-e^{z'}|
 \le |z-z'|(e^{\operatorname{Re}z}+e^{\operatorname{Re}z'}).
\]

For the even sources, changing the block affects only source records
whose fixed support intersects that block; there are at most
\(C n\) such records. Thus (PC21) and the original exponential
envelope give

\[
 \boxed{
 |\mu[Z_{R,r}^{O,\omega}(h)e^{X_R}]|
 \le C_K M |c_R|R^3 n(b_R+R^{-2}).}
 \tag{PC22}
\]

There is no \(e^{C(b_R+R^{-2})n}\) factor in this argument.
It also pays every fixed source derivative on smaller compact sets.
At \(c_R=b_R\), after a factor `R`, it gives the sufficient ranges

\[
 r_R=o(R^{1/9})\quad\text{for magnetic sources},\qquad
 r_R=o(R^{1/18})\quad\text{for joint magnetic/even sources}.
 \tag{PC23}
\]

For pure magnetic sources, the older conditional-covariance
estimate CQ40 and the current susceptibility input do better:
for every fixed \(\gamma<1/6\), choose a fixed `p>1` with
\(\gamma(2+1/p)<1/3\), then CQ40 tends to zero after the extra
factor `R` for \(r_R\le R^\gamma\). Its exponential prefactor
also tends to one under (PC12). This is an application of that
existing estimate, not a new correlation theorem.

Equations (PC19)--(PC20) have a different additional conclusion:
they pay explicit coefficient norms **at the same time** as the
enhanced replacement. At the polynomial radii in (PC23), (PC9)
only gives surface exponential coefficient costs, and those costs
cannot silently be treated as bounded or polynomial in `R`.

## 7. The exact remaining zero-amplitude gate

Let \(\widehat O\) be a fixed local odd record with inherited
magnetic amplitude \(\lambda_{\widehat O}=0\). Two intended examples
are

\[
 \widehat O=U-\lambda_U\sigma_0
 \quad\text{and}\quad
 \widehat O=U_j
 \text{ from the degree-one stress reduction}.
\]

For every fixed `r`, the predictor \(P_{B_r}\widehat O\) still has
zero magnetic amplitude. In fact, (PC7) and (PC16) with a remote
spin in place of the exponential show the exact identity

\[
 \mu[(\widehat O-P_{B_r}\widehat O)\sigma_z]=0,
 \qquad z\notin B_r.
 \tag{PC24}
\]

This does not require `z` to be outside the supports of the
multipliers: a multiplier is independent of its own contact center,
and \(\partial_x\sigma_z=0\) whenever \(x\ne z\).

At the explicit radius (PC18), define the boundary insertion

\[
 \mathcal B_R^{\widehat O,\omega}(h)
 =R b_R\sum_y\omega_{R,y}h(y/R)
                \tau_yP_{B_{r_R}}\widehat O.
 \tag{PC25}
\]

Then (PC20) gives, uniformly on the indicated source sets and with
every fixed source derivative,

\[
 \begin{split}
 &\mu\!\left[
 Rb_R\sum_y\omega_{R,y}h(y/R)\widehat O_y\,e^{X_R}\right]
 -\mu[\mathcal B_R^{\widehat O,\omega}(h)e^{X_R}]\\
 &\hspace{20mm}=\begin{cases}
 O(R^{-1/4+o(1)}),&\text{magnetic sources},\\
 O(R^{-1/12+o(1)}),&\text{joint magnetic/even sources}.
 \end{cases}
 \end{split}
 \tag{PC26}
\]

Consequently vanishing of the enhanced zero-amplitude insertion is
equivalent, in this source-pairing topology, to vanishing of (PC25).
The interior finite contact cost is now paid explicitly. The
remaining assertion is a quantitative statement about the actual
growing boundary predictor.

For the stress reduction, take \(\omega_{R,y}=\mathbf1_{\{y\in I\}}\)
and `h` equal to the appropriate product of the vector test profile
and magnetic source profile. A source-dependent finite linear
combination of such profiles causes no change to (PC26); work
uniformly on a larger compact source set. Spatial reflection makes
the fixed vector record's magnetic amplitude zero, but does not
itself estimate (PC25).

The critical uniqueness input already used in GR25 does imply

\[
 \epsilon_r:=\|P_{B_r}\widehat O\|_\infty\longrightarrow0.
 \tag{PC27}
\]

Thus the contacts constructed here approximate
\(\widehat O\) uniformly at actual criticality, with the explicit
support and coefficient bounds above. No rate for \(\epsilon_r\)
has been established. For comparison, a sufficient but much
stronger boundary estimate would be

\[
 R b_RR^3\epsilon_{r_R}\longrightarrow0;
 \qquad
 \epsilon_{r_R}=o(R^{-11/6})
 \text{ is sufficient under (PC12)}.
 \tag{PC28}
\]

The implication follows by taking the absolute value of the
boundary insertion before applying the source envelope. It is
not claimed to follow from (PC27), and it is not presented as a
necessary rate. Signed response cancellation could pay (PC25)
without such a uniform bound. Qualitative fixed-record magnetic
matching and fixed-`r` zero amplitude do not supply that cancellation
after multiplication by `R`.

## 8. Thermal scope and relation to previous gates

The general coefficient in (PC15) is useful for checking scales.
If \(c_R=R^{-2}\) and the insertion is multiplied by `R`, it becomes

\[
 C_K(R^2b_R+1)\mathcal C_{2,r}(O)
\]

in the joint magnetic/even source topology. The second term need
not tend to zero. Thus (PC20) must not be transferred to a thermal
field merely by changing its normalization.

There is an actual original-law example of the surviving contact.
For the conditional quadratic contact
\(N_x=\xi_x\xi_{x+2e_1}\) on one parity, with
\(\gamma=\mu(q_0q_{2e_1})>0\), NA21--NA24 of
[nonlinear contact actions](nonlinear-contact-actions.md) give

\[
 \mu[(a^{-1}\mathcal E_a^N(w))\mathcal E_a^N(h)]
 =\gamma a^3\sum_{x\in I}w(ax)h(ax)
 \longrightarrow\frac\gamma2\int w h.
 \tag{PC29}
\]

The thermal obstruction here is therefore not just an artifact of
an upper bound. The new
[compensated contact action](compensated-contact-actions.md) keeps
track of such source translations separately.

The conclusions do not change the following open distinctions:

- The all-finite exact obstruction for `U` in
  [all finite contacts](all-finite-contact-obstruction.md) remains
  separate from approximation with growing support and cost.
- The conditional Dirichlet identity used in (PC9) is finite-volume.
  It does not close an infinite-volume dynamic Poisson criterion
  by discarding the boundary predictor or by using a different law.
- The growing-boundary strong estimates and full nonlinear-source
  windows in GR11--GR21 remain valid at their stated normalization;
  this note's enhanced estimate has one contact insertion only.
- The odd matching theorem still does not supply the rate required
  in (PC25). No stress conservation law, improved virial identity,
  conformal limit, or target magnetic normalization is concluded.

The remaining task is now stated for an explicit family of original
boundary observables, while finite interior contact coefficients
have a proved support and norm budget.
