# Common averaged boundary coordinates under changes of law

Date: 2026-10-28 (America/Los_Angeles). Source snapshot:
`9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5` on `main`.
The repository `AGENTS.md` and this unit's complete `ENTRY.md` were read.
Other research units were read only. These are exploratory written
derivations, not an independent review or a proof of the full target.

## 1. New result and its scope

The fixed-record spectral estimate in
[session 2, retained action](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-retained-action.md)
does not select one subspace that works pointwise for every boundary
record. The present note uses the actual distribution of records and
proves a different, averaged statement. One subspace chosen from a
reference law remains useful when **both the record distribution and
the conditional interior law change**.

Write `M_mu = E_mu Cov_mu(B | R)` for the averaged boundary response of
one original cube of side `m`, and let `P_k` project onto its `k` largest
eigenvalues. There are constants `A,C` independent of `m` such that the
reference discarded response is at most `A m delta_k`, where
`delta_k <= C(k+1)^(-1/3)`. For every other full-spin law `nu=w mu` with
`||w||_(L^2(mu)) <= R_2`, the **same** projection satisfies

\[
 \boxed{
 \|(1-P_k)\,E_\nu\operatorname{Cov}_\nu(B\mid R)\,(1-P_k)\|_{
 \mathrm{op}}
 \le A m R_2\,F(\delta_k),
 \quad
 F(\delta)=\sqrt{12\delta\log(2/\delta)+8\delta}.
 }
 \tag{AM1}
\]

Set `F(0)=0`. Thus bounded likelihood cost allows reusable averaged
coordinates, even if the conditional kernels themselves change.
This is stronger than reweighting a fixed matrix `H(R)`: the matrix on
the left is the conditional covariance computed under `nu`.

There are two further consequences.

* For a bounded ball of real boundary sources at scale `m^(-1/2)`,
  discarding the source component perpendicular to `P_k` has a
  uniformly small **averaged conditional relative-entropy cost**.
  Section 5 gives the exact statement. It requires no unproved global
  magnetic moment estimate.
* An entropy budget `D(nu || mu) <= D_0` can replace the `L^2`
  likelihood budget if the candidate conditional laws have a common
  sub-Gaussian fluctuation bound. The resulting modulus is of order
  `log log(1/delta) / log(1/delta)` for fixed `D_0`; a two-copy proof is
  given in Section 6. Actual real magnetic tilts preserve the required
  conditional Ising bound. General thermal tilts need a separate
  estimate.

These conclusions are averaged over records, for deterministic source
directions and one fixed cube. They do not give pointwise transport of
every strong eigenspace, small total variation after compressing binary
records, closure of critical coordinates, or the strict cross-law
contraction O1. In particular, the law of the conditional predictor
`E_nu[B | R]` remains uncontrolled.

## 2. Finite model, reference coordinates, and adopted input

Work first in a finite nearest-neighbor ferromagnetic Ising graph
`D subset Z^3`, at couplings at most `beta_c` and arbitrary real site
fields. Let

\[
 I_m=\{1,\ldots,m-1\}^3\subset D,
 \qquad R=\sigma_{D\setminus I_m}.
 \tag{AM2}
\]

Taking the whole exterior as the record makes every conditioning below
unambiguous; its only influence on the cube is through adjacent spins.
Let `B=(B_u)_(u in S_m)` be the boundary-observable vector used in
session 2, with

\[
 B_u=\beta_c\sum_{x\in I_m:x\sim u}\sigma_x,
 \quad
 b_\mu(R)=E_\mu[B\mid R],
 \quad
 H_\mu(R)=\operatorname{Cov}_\mu(B\mid R),
 \quad
 M_\mu=E_\mu H_\mu(R).
 \tag{AM3}
\]

At unit original couplings this is exactly the source derivative of
the cube log partition function; reduced bonds only improve the
zero-field comparison. The relevant adopted facts are BA5, BA8, BA9
and BA19 of the cited retained-action note:

\[
 \begin{gathered}
 H_\mu(R)\succeq0,
 \qquad 0\le H_\mu(R)_{uv}\le\frac{C}{1+|u-v|},\\
 \|H_\mu(R)\|_{\mathrm{op}}\le A m,
 \qquad
 \operatorname{tr}(M_\mu/m)^3\le C_3,\\
 E_\mu\left[
 \exp\left\{s\frac{q\cdot(B-b_\mu(R))}{\sqrt{A m}}\right\}
 \,\middle|\,R\right]
 \le\exp\{s^2\|q\|_2^2/2\}
 \quad(s\in\mathbb R).
 \end{gathered}
 \tag{AM4}
\]

Increase `A` once if necessary. All constants are independent of the
exterior record, fields, cube size, and enclosing box. The last bound
follows by integrating the same Schur Hessian bound along the entire
real source line. It is a bound for signed linear sources, derived
from entrywise domination with absolute coefficients; no signed
Loewner comparison to a zero-field covariance is used.

The external input behind that domination is Ding--Song--Sun,
[Corollary 1.3, equation (1.4)](https://arxiv.org/html/2107.09243v3),
on the same finite ferromagnetic graph, followed by the zero-field
infrared envelope already adopted in the source note. The cubic trace
estimate and its averaging argument are adopted at their stated
scope, not proved again here.

Choose any rank-`k` spectral projection `P=P_k` onto the largest
eigenvalues of `M_mu`. No spectral gap or continuously varying choice
of eigenvectors is needed. For `k < |S_m|`, put

\[
 \delta_k=\min\left\{1,
 \frac{C_3^{1/3}}{A(k+1)^{1/3}}\right\}.
 \tag{AM5}
\]

Then

\[
 \|(1-P)M_\mu(1-P)\|_{\mathrm{op}}
 \le A m\delta_k.
 \tag{AM6}
\]

For `k >= |S_m|`, take `P=1` and `delta_k=0`. The projection depends on
the reference law and cube, but not on the later density `w`.

## 3. Change of the conditional law with a likelihood budget

### 3.1 A scalar moment lemma

If a real random variable `Y` satisfies

\[
 \Pr(|Y|>u)\le2e^{-u^2/2},
 \qquad E Y^2\le\delta\le1,
 \tag{AM7}
\]

then

\[
 E Y^4\le12\delta\log(2/\delta)+8\delta.
 \tag{AM8}
\]

For `delta=0` the assertion is immediate. Otherwise let `Z=Y^2` and
`L=2 log(2/delta)`. Markov's inequality gives `Pr(Z>t)<=delta/t`, while
AM7 gives `Pr(Z>t)<=2 exp(-t/2)`. Integrating the first bound up to `L`
and the second above `L` yields

\[
 \begin{aligned}
 E Z^2
 &=2\int_0^\infty t\Pr(Z>t)\,dt\\
 &\le2\delta L+4\int_L^\infty t e^{-t/2}\,dt\\
 &=2\delta L+8(L+2)e^{-L/2}
 =6\delta L+8\delta.
 \end{aligned}
 \tag{AM9}
\]

This proves AM8. Only the variance and a common fluctuation envelope
are used; a variance-sensitive sub-Gaussian estimate is not assumed.

### 3.2 The common-projection theorem

Let `w>=0`, `E_mu w=1`, and `nu=w mu`. It need not be a Gibbs law or
preserve FKG. Define

\[
 b_\nu(R)=E_\nu[B\mid R],
 \qquad M_\nu=E_\nu\operatorname{Cov}_\nu(B\mid R).
 \tag{AM10}
\]

For a deterministic unit vector `q perpendicular to ran(P)`, set

\[
 Y=\frac{q\cdot(B-b_\mu(R))}{\sqrt{A m}}.
 \tag{AM11}
\]

AM4 and AM6 give AM7 with `delta=delta_k`. Conditional expectation is
the least-squares predictor also under `nu`, so

\[
 \begin{aligned}
 \frac{q^{\mathsf T}M_\nu q}{A m}
 &=E_\nu\left[
 \left(\frac{q\cdot(B-b_\nu(R))}{\sqrt{A m}}\right)^2\right]\\
 &\le E_\nu Y^2
 =E_\mu(wY^2)
 \le\|w\|_{L^2(\mu)}(E_\mu Y^4)^{1/2}
 \le R_2 F(\delta_k).
 \end{aligned}
 \tag{AM12}
\]

Taking the supremum over such `q` proves AM1. The predictor in the
first line is the new predictor, while the one used for the bound is
the old predictor. This distinction is what permits simultaneous
changes of record probabilities and interior conditionals.

For fixed `R_2`, a rank

\[
 k\le C_{R_2}\epsilon^{-6}
          [\log(e/\epsilon)]^3
 \tag{AM13}
\]

can be chosen, with the right-hand side increased by an inessential
integer rounding, to make the bound in AM1 at most `epsilon m` for
every law in the same likelihood ball. The statement means that there
exists a suitable rank bounded by the displayed quantity; if the
ambient dimension is smaller, take the whole space. The constants
depend on the fixed input constants and `R_2`, never on `m`.

### 3.3 Any number of intermediate integrations

For deterministic nested retained sets
`I_m=T_0 superset T_1 superset ... superset T_J=emptyset`, put

\[
 \mathcal G_j=\sigma(R,\sigma_{T_j}),
 \qquad d_j^\nu=E_\nu[B\mid\mathcal G_{j-1}]
                   -E_\nu[B\mid\mathcal G_j].
 \tag{AM14}
\]

Reverse-martingale orthogonality gives the exact identity

\[
 \sum_{j=1}^J E_\nu[d_j^\nu(d_j^\nu)^{\mathsf T}]=M_\nu.
 \tag{AM15}
\]

Consequently, for every deterministic `q perpendicular to ran(P)`,

\[
 \sum_j E_\nu(q\cdot d_j^\nu)^2
 \le A m R_2 F(\delta_k)\|q\|_2^2.
 \tag{AM16}
\]

There is no factor equal to the number of intermediate steps. This
uses no positivity of the matrix entries under `nu`; orthogonality
and positive semidefiniteness suffice. The normalization is always
the **same outer cube size** `m`. It does not establish a summable
bound after each stage is renormalized by its own smaller cell size.

## 4. Source and thermal density perturbations

For any real observable `X`, let

\[
 \frac{d\nu_X}{d\mu}
 =\frac{e^X}{E_\mu e^X},
 \qquad Y_X=X-E_\mu X.
 \tag{AM17}
\]

Then, exactly,

\[
 \left\|\frac{d\nu_X}{d\mu}\right\|_2^2
 =\frac{E_\mu e^{2Y_X}}{(E_\mu e^{Y_X})^2}
 \le E_\mu e^{2Y_X}.
 \tag{AM18}
\]

Thus a family of original smooth magnetic sources with a common
centered exponential envelope at parameter `2` has one common
projection in AM1. The source may act inside and outside the cube:
both effects are already included in the likelihood. A sub-Gaussian
global envelope is unnecessary; a finite uniform value of AM18 is
enough. Convex mixtures of these laws keep the same `L^2` budget by
the triangle inequality.

For a perturbation `tV`, its exact likelihood cost is

\[
 \left\|\frac{e^{tV}}{E_\mu e^{tV}}\right\|_2
 =\exp\left\{\tfrac12\Lambda_V(2t)-\Lambda_V(t)\right\},
 \quad\Lambda_V(t)=\log E_\mu e^{tV}.
 \tag{AM19}
\]

This applies to a thermal energy observable as an identity. It does
not make the right-hand side uniform in the box or critical scale.
For example, a bounded oscillation `osc(tV)<=K` gives the elementary
bound `R_2<=exp(K/2)` because the density is at most `exp(K)` and has
mean one. An extensive thermal perturbation does not have such a
budget at a fixed nonzero parameter. Its fluctuation scale, moment
envelope, and allowed parameter range must be supplied separately.

The ordinary infrared upper bound alone also does not prove the
needed global source envelope at the unknown critical normalization
in the original problem. AM18 is a precise interface to whichever
pressure or source estimates are actually available.

## 5. A controlled nonlinear source-coordinate change across records

Let `rho=mu_R` be the actual reference record law. For a deterministic
dimensionless boundary-source vector `v`, define the conditional
tilt and its record-preserving joint law by

\[
 \mu_R^v(d\sigma)
 =\frac{\exp\{v\cdot B/\sqrt{A m}\}}
        {E_\mu[\exp\{v\cdot B/\sqrt{A m}\}\mid R]}
      \mu(d\sigma\mid R),
 \qquad \widehat\nu^v(dR,d\sigma)=\rho(dR)\mu_R^v(d\sigma).
 \tag{AM20}
\]

The denominator is conditional. This is not a global magnetic tilt
with its changed record law. Centering inside each conditional
expectation and using AM4 give

\[
 \left\|\frac{d\widehat\nu^v}{d\mu}\right\|_2^2
 \le e^{2\|v\|_2^2}.
 \tag{AM21}
\]

Therefore AM1 applies **simultaneously** to every `||v||<=r`, with
`R_2=e^(r^2)` and the same `P`.

Write `u=Pv`, `e=(1-P)v`, and let

\[
 L_R(v)=\log E_\mu[e^{v\cdot B/\sqrt{A m}}\mid R].
 \tag{AM22}
\]

Along `v_s=u+se`, `0<=s<=1`, one has `||v_s||<=||v||<=r`, and

\[
 E_\rho D^2L_R(v_s)[e,e]
 =\frac{e^{\mathsf T}M_{\widehat\nu^{v_s}}e}{A m}
 \le e^{r^2}F(\delta_k)\|e\|_2^2.
 \tag{AM23}
\]

The exact exponential-family entropy formulas are

\[
 \begin{aligned}
 D(\mu_R^{u+e}\|\mu_R^u)
 &=\int_0^1 s\,D^2L_R(u+se)[e,e]\,ds,\\
 D(\mu_R^u\|\mu_R^{u+e})
 &=\int_0^1(1-s)\,D^2L_R(u+se)[e,e]\,ds.
 \end{aligned}
 \tag{AM24}
\]

Integrating over the actual record law proves

\[
 \boxed{
 \begin{aligned}
 E_\rho D(\mu_R^v\|\mu_R^{Pv})
 &\le\tfrac12 e^{r^2}F(\delta_k)\|(1-P)v\|_2^2,\\
 E_\rho\left[D(\mu_R^v\|\mu_R^{Pv})
             +D(\mu_R^{Pv}\|\mu_R^v)\right]
 &\le e^{r^2}F(\delta_k)\|(1-P)v\|_2^2.
 \end{aligned}}
 \tag{AM25}
\]

This bounds a genuine change of conditional laws, including their
normalizing constants and all higher source orders. No Taylor-jet
truncation is involved. The physical source coefficients are
`v/sqrt(A m)`, so the assertion concerns a fixed ball of weak real
boundary sources, not a macroscopic number of binary boundary flips.

For a global tilt, the entropy chain rule additionally contains

\[
 D(\nu^v\|\nu^u)
 =D(\rho_v\|\rho_u)
  +E_{\rho_v}D(\mu_R^v\|\mu_R^u).
 \tag{AM26}
\]

The first term is a comparison of record laws. AM25 does not control
it, and its reference weighting `rho` must not be silently replaced
by `rho_v` without a likelihood estimate. Thus AM25 alone is not a
contraction of the complete retained law.

## 6. Joint entropy budgets with a common conditional envelope

The `L^2` condition can be weakened if additional information about
the new conditional law is available. Suppose

\[
 D(\nu\|\mu)\le D_0
 \tag{AM27}
\]

and, for all deterministic unit vectors `q`, all real `s`, and
`nu_R`-almost every record,

\[
 E_\nu\left[
 \exp\left\{s\frac{q\cdot(B-b_\nu(R))}{\sqrt{A m}}\right\}
 \,\middle|\,R\right]
 \le e^{s^2/2}.
 \tag{AM28}
\]

Here `A` can be enlarged to cover both families. Real magnetic tilts
of the original Ising model retain exactly the finite conditional
pair graph and arbitrary real fields, so AM28 follows from the same
input as AM4. General density perturbations and thermal bond changes
do not automatically retain AM28.

### 6.1 The conditional two-copy argument

For each law, attach two independent interior configurations given
the *same* record:

\[
 \widetilde\mu(dR,d\sigma_1,d\sigma_2)
 =\mu_R(dR)\mu(d\sigma_1\mid R)\mu(d\sigma_2\mid R),
 \tag{AM29}
\]

and likewise for `tilde nu`. The entropy chain rule gives

\[
 \begin{aligned}
 D(\widetilde\nu\|\widetilde\mu)
 &=D(\nu_R\|\mu_R)
   +2E_{\nu_R}D(\nu(\cdot\mid R)\|\mu(\cdot\mid R))\\
 &=2D(\nu\|\mu)-D(\nu_R\|\mu_R)
 \le2D_0.
 \end{aligned}
 \tag{AM30}
\]

For `q perpendicular to ran(P)` with unit norm, define

\[
 Z=\frac{q\cdot(B(\sigma_1)-B(\sigma_2))}{\sqrt{A m}},
 \qquad W=Z^2.
 \tag{AM31}
\]

The unknown change of conditional means cancels. In particular,

\[
 E_{\widetilde\mu}W\le2\delta_k,
 \qquad
 E_{\widetilde\nu}W=
       \frac{2q^{\mathsf T}M_\nu q}{A m},
 \qquad
 \widetilde\nu(W>t)\le2e^{-t/4}.
 \tag{AM32}
\]

The last estimate follows by multiplying the two conditional
sub-Gaussian moment bounds in AM28, then averaging the record.

Choose any `a>2 delta_k`. For `E={W>a}`, Markov's inequality gives
`tilde mu(E)<=2 delta_k/a`. Binary entropy contraction and
`h_binary<=log 2` imply

\[
 \widetilde\nu(E)\le b,
 \qquad
 b=\min\left\{1,
 \frac{2D_0+\log2}{\log(a/(2\delta_k))}\right\}.
 \tag{AM33}
\]

If the reference probability is zero, the candidate probability is
zero by absolute continuity. For any event of probability at most
`b`, the last tail bound in AM32 gives

\[
 E_{\widetilde\nu}[W1_E]
 \le\int_0^\infty\min\{b,2e^{-t/4}\}\,dt
 =4b[1+\log(2/b)].
 \tag{AM34}
\]

The expression is interpreted as zero at `b=0`. Combining the part
`W<=a` with AM32--AM34 proves

\[
 \boxed{
 \frac{\|(1-P)M_\nu(1-P)\|_{\mathrm{op}}}{A m}
 \le\min\left\{1,
     \frac a2+2b[1+\log(2/b)]\right\}.
 }
 \tag{AM35}
\]

The outer bound `1` follows directly from AM28. Taking
`a=2 sqrt(delta_k)` for `0<delta_k<1` yields

\[
 b=\min\left\{1,
 \frac{2(2D_0+\log2)}{\log(1/\delta_k)}\right\},
 \quad
 \text{AM35}=O_{D_0}\!\left(
 \frac{\log\log(1/\delta_k)}{\log(1/\delta_k)}\right)
 \quad(\delta_k\downarrow0).
 \tag{AM36}
\]

Use the exact AM35 at moderate `delta_k`; the asymptotic notation in
AM36 is only for fixed finite `D_0` and sufficiently small `delta_k`.
If `delta_k=0`, absolute continuity already forces the left side to
vanish. AM15 extends this same bound to the sum over all intermediate
integration stages.

### 6.2 Why the extra candidate-law hypothesis matters

Joint entropy alone gives no vanishing modulus under the reference
sub-Gaussian bound. This can be seen in a three-state example, which
is **not** asserted to be an Ising counterexample.

For `L>=2`, put a symmetric scalar variable on `{0,-L,L}`. Write
`pi_p` for the law assigning total probability `p` to the two nonzero
points. When `p<=exp(-L^2)`, all these laws have a uniform
sub-Gaussian envelope:

\[
 E_{\pi_p}e^{tY}
 =1+\sum_{j\ge1}\frac{pL^{2j}t^{2j}}{(2j)!}
 \le1+\sum_{j\ge1}\frac{j!t^{2j}}{(2j)!}
 \le e^{t^2}.
 \tag{AM37}
\]

Here `exp(-L^2)L^(2j)<=j!` and `(2j)!>=(j!)^2`. Three choices show
the sharp limits of the transfer estimates.

1. **Bounded `L^2` likelihood.** Set `p=exp(-L^2)` and `r=sqrt(p)`.
   The density of `pi_r` relative to `pi_p` has squared `L^2` norm
   `2/(1+r)<=2`. With `delta=pL^2`, its variance is
   `rL^2 ~ sqrt(delta log(1/delta))`. Thus the order in AM1 cannot be
   uniformly improved using only the stated scalar information.
2. **Entropy without a candidate fluctuation envelope.** Set
   `p=exp(-L^2)` and `r=L^(-2)`. Since `r>p`,
   `D(pi_r||pi_p)<=r log(r/p)<=1`, but the new variance is `1` while
   the old variance tends to zero. The candidate law is not uniformly
   sub-Gaussian. This is exactly the missing hypothesis in AM28.
3. **Entropy with a common sub-Gaussian envelope.** Set
   `p=exp(-exp(L^2))` and `r=exp(-L^2)`. Both laws obey AM37 and
   `D(pi_r||pi_p)<=r log(r/p)<=1`. With `delta=pL^2`, the candidate
   variance is
   `L^2 exp(-L^2) ~ log log(1/delta)/log(1/delta)`. Hence the order
   in AM36 is also sharp for this general information class.

These examples concern the logical strength of the likelihood,
entropy, and fluctuation premises. They do not rule out stronger
estimates from additional spatial Ising structure.

## 7. What has and has not been paid

The result supplies common **averaged observable coordinates** across
a quantitatively specified neighborhood of full laws. It pays an
explicit cost for changing conditional source coordinates and allows
arbitrarily many intermediate integrations with one outer-scale
budget. No eigenvector derivative, spectral gap, fixed Fourier basis,
or all-record chart transport is required.

The following distinctions remain essential.

* The vectors tested in AM1, AM16, AM25 and AM35 are deterministic.
  A record-adapted vector can follow a different large eigenvector at
  every record, and cannot be substituted inside an averaged operator
  estimate. The rotating-matrix example in BA22--BA23 remains a
  relevant obstruction to such a substitution.
* The conditional response is only one term in
  `Cov_nu(B)=M_nu+Cov_nu(b_nu(R))`. Neither the predictor's law nor its
  cross-law response has been compressed. Likewise, AM26 leaves the
  record relative entropy separate.
* Common small discarded covariance is not a strict contraction of
  a coarse-graining map. The retained low-dimensional coordinates
  still need dynamics, transverse closure, and an actual contraction
  margin. The constants here do not supply O1.
* The reference projection may change with `m` and with the reference
  law. No interscale intertwining, continuous scale-phase control,
  or attraction of the original critical trajectory is proved.
* The reference covariance inputs use the original finite conditional
  Ising graph. The `L^2` transfer itself permits a non-Gibbs candidate
  law; the Ising application of AM28 again uses real-field conditional
  pair graphs. When combined with the exact local-action representation,
  repeated elimination must remain inside the same massive original
  network, as required in
  [session 2, interface locality, Section 6](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-interface-locality.md).
  A generic generated many-spin action is not silently assigned the
  finite-graph correlation estimate.

The next useful test is therefore quantitative: for the **actual
two-layer comparison of retained laws**, establish a scale-uniform
likelihood budget, or a joint entropy budget together with the
conditional fluctuation envelope, and determine whether the
corresponding deterministic projection is compatible with the
retained smooth-source map. Even if that succeeds, the predictor and
retained-record sector must still produce a strict contraction or a
summable Cauchy estimate. The uniqueness mechanism is not established.

### Synchronization with the stronger zero-field geometric input

The preexisting session-2
[boundary-mode note](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-boundary-mode.md),
BM10--BM11, supplies more than a small variance on its geometric
complement: it supplies a Gaussian proxy of that same small order.
BM33 already extends its source-chart estimates under bounded
original source tilts. These are prior results, not new constructions
of this note.

Using that stronger original-zero-field premise, the companion
[infrared coordinate note](infrared-average-coordinates.md) gives
sharper full-law entropy-ball estimates, with no candidate conditional
envelope required. The generic counterexamples in Section 6 concern
only a small reference variance and a coarser fixed proxy; they do
not apply once this variance-sensitive exponential input is supplied.
The present generic theorem still applies to the broader arbitrary
real-background reference class in AM2--AM4, where such a prescribed
geometric small proxy has not been obtained.

## 8. Provenance

* [Unit direction](../input/direction.md): the requested cross-record
  coordinate problem and exact O1 scope.
* [Retained action](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-retained-action.md),
  at source snapshot `9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`:
  BA5, BA8--BA10, BA17 and BA19 supply the all-record entrywise
  covariance envelope, averaged cubic trace budget, and uniform
  real-source sub-Gaussian input. The source note was read in full.
* [Interface locality](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-interface-locality.md),
  Sections 2 and 6: original latent pair graph and fixed-network
  restriction.
* [Ding--Song--Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
  Corollary 1.3/(1.4): arbitrary-real-field connected-correlation
  comparison on a fixed finite ferromagnetic graph. The primary
  statement was consulted directly; no matrix-order strengthening is
  used.

The transfer arguments in AM8--AM37,
the common conditional-covariance projection theorem, the averaged
nonlinear source entropy cost, the conditional two-copy entropy
method, and the three scalar examples are derived in this note.
No numerical experiment, independent audit, fixed exponent,
non-Gaussian limit, or conformal covariance result is claimed.
