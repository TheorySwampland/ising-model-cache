# Two-channel covariance certificates for physical interaction deletion

Date: 2026-10-28 (America/Los_Angeles). Continuation baseline:
`main@03379889`. The complete own ENTRY was reread. This is an
exploratory author derivation, with no literature-priority or independent-
verification claim. Other research units were read only.

## 1. Outcome and scope

The pure interaction pressure `J_C(t)` of
[quenched-deletion-pressure.md, QD17--QD23][QD] removes a set `C` from
the physical graph while leaving the original source coefficients on
its free complement. A hard-pin Schur bound does not directly control
this operation: pinning a spin and removing its interactions produce
different zero-field covariances.

This note gives a sufficient certificate involving only the actual
two-point functions on the induced free graphs `C` and `D=H minus C`.
Two positive parts of the surviving source send signals to the cut.
Their transmission through `C` is compared with their correlation
already present in `D`. The cut partition function is paid by a
Gaussian Wick upper bound and an explicit weakening of the original
cut couplings. No auxiliary edge is added.

For the certificate `Gamma` defined in DG4 below, the resulting finite
graph estimates are

\[
 \boxed{\quad
 \operatorname{Var}_{\mu_H}X_D-
 \operatorname{Var}_{\mu_D}X_D\ge\frac{\Gamma}{\sqrt2},
 \qquad
 J_C(t)\ge\log(1+k_t\Gamma),
 \quad k_t=\frac{t^2e^{-t^2/2}}{2\sqrt2}.
 \quad}
 \tag{DG1}
\]

The original source variance is assumed at most one. The first
inequality concerns **free graph deletion**, not a conditional
covariance after plus pins. Under the unchanged source-current law,
an average certificate floor consequently pays a fixed-time variance
response without a direct-source error subtraction.

That floor is not proved here. The certificate can vanish even when
the actual deletion pressure is positive. Its geometric premise and
a necessary internal-susceptibility condition for this particular
certificate are stated below. No all-scale current geometry or
non-Gaussian critical limit is concluded.

## 2. Finite graph and the two exterior channels

Let `H` be a finite free ferromagnetic Ising graph at zero field, with
dimensionless pair couplings `J_xy>=0`. Fix a nonnegative source

\[
 X=\sum_{i\in H}w_i\sigma_i,\qquad w_i\ge0,
 \qquad 0<v=\mu_HX^2\le1.
 \tag{DG2}
\]

Fix any vertex set `C` and put `D=H minus C`. Both `G_C` and `G_D`
mean the zero-field two-point matrices of the respective **induced
free Ising graphs**, with their original internal couplings. They are
not spin correlations conditioned on a current event. Define

\[
 \begin{split}
 X_D&=\sum_{i\in D}w_i\sigma_i,
 &v_D&=\mu_DX_D^2\le1,\\
 F_H^D(t)&=\log\mu_H e^{tX_D},
 &F_D(t)&=\log\mu_D e^{tX_D},\\
 J_C(t)&=F_H^D(t)-F_D(t)\ge0.
 \end{split}
 \tag{DG3}
\]

Choose any matrix `T`, with rows in `C` and columns in `D`, such that
`0<=T_xu<=J_xu` on the actual cut edges and `T_xu=0` otherwise.
Choose positive linear sources `U,V,W` on `D` with
`X_D=U+V+W` coefficient by coefficient. The remainder `W` may be
nonzero. Their supports need not be disjoint. Set

\[
 \begin{gathered}
 a_u=\mu_D(U\sigma_u),\qquad
 d_u=\mu_D(V\sigma_u),\qquad q=\mu_D(UV),\\
 K=T^{\mathsf T}G_CT,\qquad
 b=\operatorname{tr}(KG_D)
   =\sum_{u,v\in D}K_{uv}G_D(u,v),\\
 E=a^{\mathsf T}Kd-qb,\qquad
 \boxed{\quad\Gamma(C;T,U,V)
       =\frac{[E]_+}{1+2b}.\quad}
 \end{gathered}
 \tag{DG4}
\]

Here `K` is positive semidefinite and entrywise nonnegative. The first
term in `E` is transmission through the original induced region `C`.
The subtraction retains a bypass cost: `q` is the correlation of the
two source channels already present in the free complement, and `b`
is the zero-field variance of the selected cut interaction.

The optimized certificate is

\[
 \mathfrak C_H(C;X)=
 \max_{\substack{0\le T\le J_{C,D}\\
                  U,V,W\ge0,\ U+V+W=X_D}}
       \Gamma(C;T,U,V).
 \tag{DG5}
\]

All choices lie in finite-dimensional compact boxes or simplices,
and the displayed functions are continuous. Thus the maximum exists.
If either side is empty, or `X_D=0`, set the certificate to zero.
Selecting the maximizer after fixing `C` creates no measurability
issue on a finite graph. This optimization is over original cut
couplings and source coefficients; it introduces neither a new
boundary law nor an independent component.

## 3. The cut normalizer is explicitly paid

Work temporarily under the product zero-field law
`mu_C tensor mu_D`. For the selected cut matrix put

\[
 Y=\sum_{x\in C,u\in D}T_{xu}\sigma_x\sigma_u,
 \qquad Z_0(\lambda)=(\mu_C\otimes\mu_D)e^{\lambda Y},
 \qquad \lambda=(1+2b)^{-1/2}\le1.
 \tag{DG6}
\]

The standard Gaussian correlation inequality for zero-field
ferromagnetic Ising systems says that an even spin correlation is
at most the sum of its Wick pairings. One directly accessible
primary proof is [Lis, Section 6, Proposition 20][Lis] (Proposition
6.3 in the journal numbering); that section explicitly applies to
arbitrary finite graphs, and the Ising case is credited there to
Newman. This statement does not use planarity or reflection
positivity.

Repeated occurrences also obey this inequality. Pair equal
occurrences until at most one occurrence of each vertex remains;
each such pair contributes `G(i,i)=1`. Applying the inequality to
the remaining distinct occurrences gives a subset of the full Wick
sum, whose other terms are nonnegative.

Let `g_C,g_D` be independent centered Gaussian vectors with
covariances `G_C,G_D`. Expanding each even moment of `Y`, all its
coefficients are nonnegative because `T>=0`. Applying the Wick
upper bound separately on the two sides gives

\[
 (\mu_C\otimes\mu_D)Y^{2n}
 \le E(g_C^{\mathsf T}Tg_D)^{2n},
 \qquad (\mu_C\otimes\mu_D)Y^{2n+1}=0.
 \tag{DG7}
\]

This is only a bound for a finite auxiliary partition function; it
does not assert that either Ising field is Gaussian. Let

\[
 A=G_C^{1/2}TG_D^{1/2},\qquad
 L=AA^{\mathsf T},\qquad \operatorname{tr}L=b.
\]

Since `lambda^2 ||L|| <=lambda^2 b<1/2`, the Gaussian bilinear
integral exists. Summing the nonnegative even-moment bounds yields

\[
 Z_0(\lambda)
 \le E e^{\lambda g_C^{\mathsf T}Tg_D}
 =\det(I-\lambda^2L)^{-1/2}.
 \tag{DG8}
\]

For nonnegative eigenvalues with sum less than one,
`product_j(1-z_j)>=1-sum_j z_j`, by induction. Consequently

\[
 \boxed{
 Z_0(\lambda)
 \le(1-\lambda^2b)^{-1/2}
 =\sqrt{\frac{1+2b}{1+b}}\le\sqrt2.}
 \tag{DG9}
\]

Thus the full unnormalized cut partition function, including its
volume cost, is paid. The weakening `lambda T` consists entirely
of original physical edges and is never stronger than the original
cut. The argument does not omit the zero-field normalization.

## 4. From cut covariance to free-deletion variance

Let `H_(lambda T)` retain the original internal graphs on `C,D`
and give each cross edge coupling `lambda T_xu`. Its global spin-flip
symmetry implies that `X_D` is centered. Hence

\[
 \operatorname{Var}_{\mu_{H_{\lambda T}}}X_D-v_D
 =\frac{
   \operatorname{Cov}_{\mu_C\otimes\mu_D}
             (X_D^2,e^{\lambda Y})}{Z_0(\lambda)}.
 \tag{DG10}
\]

Expand the covariance in powers of `lambda`. Odd powers vanish
because of spin flip on `C`. In every even power, a term consists of
a nonnegative coefficient, a nonnegative spin correlation on `C`,
and `Cov_D(X_D^2,sigma_B)` for some even spin product on `D`.
The last covariance is nonnegative by GKS after expanding the
positive-coefficient polynomial `X_D^2`. Repeated indices are
retained and reduced using `sigma_i^2=1`; some terms can be zero.
Therefore retaining only the quadratic cut term is legitimate:

\[
 \operatorname{Var}_{\mu_{H_{\lambda T}}}X_D-v_D
 \ge\frac{\lambda^2}{2Z_0(\lambda)}Q,
 \qquad
 Q=\operatorname{Cov}_{\mu_D}
       \left(X_D^2,\sum_{u,v}K_{uv}\sigma_u\sigma_v\right)
 \ge0.
 \tag{DG11}
\]

We next lower-bound `Q` by the two channels, without assuming a
fourth-cumulant bound. Since

\[
 X_D^2-2UV=U^2+V^2+W^2+2UW+2VW,
\]

every coefficient on the right is nonnegative. GKS gives, for all
`u,v`,

\[
 \operatorname{Cov}_D(X_D^2,\sigma_u\sigma_v)
 \ge2\operatorname{Cov}_D(UV,\sigma_u\sigma_v).
 \tag{DG12}
\]

The two GKS pairings of each four-spin expectation give

\[
 \begin{split}
 \mu_D(UV\sigma_u\sigma_v)&\ge a_ud_v,\\
 \mu_D(UV\sigma_u\sigma_v)&\ge a_vd_u.
 \end{split}
\]

Averaging these two inequalities in DG12 yields

\[
 \operatorname{Cov}_D(X_D^2,\sigma_u\sigma_v)
 \ge a_ud_v+a_vd_u-2qG_D(u,v).
\]

Summing against the symmetric matrix `K` proves

\[
 Q\ge2a^{\mathsf T}Kd-2qb=2E,
 \qquad Q\ge2[E]_+.
 \tag{DG13}
\]

All couplings of `H_(lambda T)` are at most those of `H`.
At zero field, GKS increases each two-point function when the
remaining physical couplings are restored. This applies to the
positive source `X_D`. Combining DG9--DG13 gives the finite
free-deletion theorem

\[
 \boxed{
 \begin{split}
 \delta v_C
 &:=\operatorname{Var}_{\mu_H}X_D-v_D\ge0,\\
 \delta v_C
 &\ge\frac{\lambda^2[E]_+}{Z_0(\lambda)}
 \ge\frac{\Gamma(C;T,U,V)}{\sqrt2}
 \ge0.
 \end{split}}
 \tag{DG14}
\]

The same bound holds with `Gamma` replaced by its maximum
`mathfrak C_H(C;X)`. This is a bound for nonnegative source
coefficients. It is not a Loewner comparison between the two free
covariance matrices for arbitrary signed observables.

## 5. Source pressure and a bounded certificate

Restoring the cut also increases every even moment of `X_D`, since
each such moment is a sum of spin products with nonnegative
coefficients. Expanding both moment-generating functions and
retaining their quadratic difference proves

\[
 \mu_H e^{tX_D}-\mu_D e^{tX_D}
 \ge\frac{t^2}{2}\delta v_C,
 \qquad t\ge0.
 \tag{DG15}
\]

Positive-field GHS, integrated twice from zero, gives the existing
finite-source bound `F_D(t)<=t^2 v_D/2`. Dividing DG15 by the actual
source partition function on `D`, rather than omitting it, gives

\[
 \boxed{
 J_C(t)\ge
 \log\left(1+\frac{t^2}{2}e^{-t^2v_D/2}\delta v_C\right)
 \ge
 \log\left(1+
       \frac{t^2e^{-t^2v_D/2}}{2\sqrt2}
             \mathfrak C_H(C;X)\right).}
 \tag{DG16}
\]

Since `v_D<=1`, this proves DG1 with its uniform `k_t`. Both
normalizers have now been retained: DG9 pays the unnormalized
zero-field cut partition function, and DG16 pays the magnetic
partition function of the unchanged complement.

The certificate is uniformly bounded. Ordinary covariance
Cauchy--Schwarz implies the matrix inequalities

\[
 aa^{\mathsf T}\preceq\operatorname{Var}_D(U)G_D,
 \qquad dd^{\mathsf T}\preceq\operatorname{Var}_D(V)G_D.
\]

Taking traces against `K>=0` in the positive-semidefinite sense,
and then applying Cauchy--Schwarz for `K`, gives

\[
 a^{\mathsf T}Kd
 \le b\sqrt{\operatorname{Var}_D(U)\operatorname{Var}_D(V)}
 \le\frac{b v_D}{2}.
 \tag{DG17}
\]

The last step uses `X_D=U+V+W` and the nonnegativity of all its
pairwise source covariances. As `q>=0`,

\[
 \boxed{\quad
 0\le\Gamma\le\mathfrak C_H(C;X)\le\frac{v_D}{4}\le\frac14.
 \quad}
 \tag{DG18}
\]

## 6. Geometric meaning and a quantified limitation

### 6.1 Disconnected exterior channels

Suppose the actual induced complement has distinct connected
components `D_1,D_2`. Choose `U=X_(D_1)`, `V=X_(D_2)`, and put
all the remaining source in `W`. These are independent centered
spin systems before any cut edge is restored, so `q=0`.
Write

\[
 p_x=\sum_{u\in D_1}T_{xu}\mu_{D_1}(U\sigma_u),
 \qquad
 r_y=\sum_{v\in D_2}T_{yv}\mu_{D_2}(V\sigma_v).
\]

Then

\[
 \Gamma(C;T,U,V)=
 \frac{p^{\mathsf T}G_Cr}{1+2\operatorname{tr}(T^{\mathsf T}G_CT G_D)}.
 \tag{DG19}
\]

This is a particularly direct original-graph criterion: two exterior
source signals are transmitted through the removed region, and
there is no complementary source bypass. For example, if every
pair `x` in `supp p`, `y` in `supp r` can be joined inside `C` by
an original path of at most `ell` nearest-neighbor edges, then
zero-field GKS comparison with that path gives

\[
 p^{\mathsf T}G_Cr\ge
 (\tanh\beta_c)^\ell\,\|p\|_1\|r\|_1.
 \tag{DG20}
\]

The path transmission factor is explicit; a long path is not treated
as a unit-strength wire. No assertion is made that the actual
source-current component disconnects two macroscopic source
regions, or that DG19 has a positive lower bound under its law.

At the other extreme, a connected zero-field region meeting `D`
through only one exterior vertex has `J_C(t)=0` for every source
on `D`: its internal partition function at the two possible values
of that exterior spin is identical by global spin flip. The
certificate also vanishes. In that case `K` has only one diagonal
entry, and FKG under the single plus conditional on that exterior
vertex gives `q>=a_ud_u`. This is the two-channel distinction that
a hard-pin capacity would miss.

### 6.2 Internal free susceptibility required by this certificate

Let

\[
 M_D^*=\max_{u\in D}\mu_D(X_D\sigma_u),\qquad
 \chi_C^{\max}=\max_{x\in C}\sum_{y\in C}G_C(x,y).
 \tag{DG21}
\]

Assume each `x` in `C` has at most `Delta` original neighbors in
`D`; for the prescribed lattice, `Delta<=6`. Put
`s=sum_(x,u)T_xu^2` and `r_x=sum_u T_xu`. Nonnegative correlations
and `G(i,i)=1` imply `b>=s`, while Cauchy--Schwarz gives
`||r||_2^2<=Delta s`. Since `a,d<=M_D^*` entrywise,

\[
 \begin{split}
 a^{\mathsf T}Kd
 &\le (M_D^*)^2\,r^{\mathsf T}G_Cr\\
 &\le\Delta (M_D^*)^2\|G_C\|_{\mathrm{op}}s.
 \end{split}
\]

Consequently the optimized certificate obeys

\[
 \boxed{
 \mathfrak C_H(C;X)
 \le\min\left\{\frac14,
        \frac\Delta2(M_D^*)^2\|G_C\|_{\mathrm{op}}\right\}
 \le\min\left\{\frac14,
        \frac\Delta2(M_D^*)^2\chi_C^{\max}\right\}.}
 \tag{DG22}
\]

This gives a quantitative limitation of the certificate. Large
diameter and connectedness alone do not force it to be large.
For an induced path with couplings at most `beta_c`, for instance,
the unique-path two-point formula gives
`chi_C^max<=(1+tanh beta_c)/(1-tanh beta_c)`, independently of its
length. The certificate is then at most a constant times
`(M_D^*)^2`. This observation is **not** an upper bound on the
actual deletion pressure of a general thin region: DG14 and DG16
are lower bounds, and the discarded higher cut terms can matter.

## 7. The unchanged source-current law and the critical target

Draw `C` from the original source-weighted law `Q_(H,X)` of
[PF3][PF]: an ordered pair `(x,y)` has weight
`w_x w_y G_H(x,y)/v`, followed by the sourced-plus-vacuum current
experiment, with its complete marked component retained. Every
formal source coincidence remains included. For each realized
vertex set evaluate DG5 using the ordinary induced free graphs.
The original current distribution is not changed in that evaluation.

The already paid exact component identity and QD17--QD23 give

\[
 \frac{\operatorname{Var}_{\mu_{tX}}X}{v}
 =E_Qe^{-2(A_C(t)+J_C(t))},\qquad A_C(t)\ge0.
 \tag{DG23}
\]

Hence DG16 implies, at every `t>0`,

\[
 1-\frac{\operatorname{Var}_{\mu_{tX}}X}{v}
 \ge E_Q\left[1-(1+k_t\mathfrak C_H(C;X))^{-2}\right].
 \tag{DG24}
\]

The function `x ->1-(1+k_t x)^(-2)` is concave and vanishes at
zero. Its chord on `[0,1/4]`, together with DG18, yields the explicit
finite-time conclusion

\[
 \boxed{
 1-\frac{\operatorname{Var}_{\mu_{tX}}X}{v}
 \ge c_t E_Q\mathfrak C_H(C;X),\qquad
 c_t=4\left[1-(1+k_t/4)^{-2}\right]>0.}
 \tag{DG25}
\]

There is no subtraction of `O(t^2 M^2)` in this lower bound.
QD's direct-source deletion cost is nonnegative and helps the
response. Its small upper bound is useful for the reverse
approximation, but is not required by DG25.

Now use the prescribed infinite critical free state `mu`, a fixed
nonzero compact nonnegative smooth profile `f`, and

\[
 X_R=\frac{\sum_i f(i/R)\sigma_i}{\sqrt{V_R}},\qquad
 V_R=\operatorname{Var}_{\mu}\sum_i f(i/R)\sigma_i,\qquad
 \rho_R=\sqrt{\chi_R/R^3}.
 \tag{DG26}
\]

At each fixed `R`, exhaust by finite free graphs `H_n` and keep
these infinite-state coefficients unchanged. Their source
variances `v_(n,R)` increase to one and are at most one. Apply
DG25 before any limit. All finite-source spin moments and MGFs
converge. It follows that

\[
 \boxed{
 1-\operatorname{Var}_{\mu_{tX_R}}X_R
 \ge c_t\limsup_{n\to\infty}
    E_{Q_{H_n,X_R}}\mathfrak C_{H_n}(C;X_R).}
 \tag{DG27}
\]

Only these ordered finite-graph statements are used. They do not
require construction of a limiting complete component or an
assumption that it is finite.

A sufficient new geometric premise on any unbounded scale family
`mathcal R` is therefore

\[
 \boxed{
 \liminf_{\substack{R\to\infty\\R\in\mathcal R}}
 \limsup_{n\to\infty}
 E_{Q_{H_n,X_R}}\mathfrak C_{H_n}(C;X_R)>0.}
 \tag{DG28: unpaid}
\]

Unlike simply naming the desired fourth deficit, this premise is
a specific two-point transmission-minus-bypass test on the actual
random induced graphs and their physical cut. It is sufficient;
no necessity or equivalence to a Binder floor is asserted.

The all-location source-row estimate [SP7][SP] and zero-field GKS
give, uniformly in `n` and the deleted set,
`M_D^*<=C_f rho_R`. Thus DG22 imposes the explicit certificate
constraint

\[
 \mathfrak C_{H_n}(C;X_R)
 \le\min\{1/4,C_f\rho_R^2\chi_C^{\max}\}.
 \tag{DG29}
\]

For example, if the expected certificate is at least `gamma>0`
at a finite exhaustion volume, then

\[
 Q_{H_n,X_R}\left(
   \chi_C^{\max}>\frac{\gamma}{2C_f\rho_R^2}
                \right)\ge2\gamma.
 \tag{DG30}
\]

Indeed, on the complementary event the certificate is at most
`gamma/2`, and everywhere it is at most `1/4`. In particular this
method needs internally correlated induced regions at the scale
`rho_R^(-2)=R^3/chi_R`, with a quantitative probability under the
original current law. Neither that susceptibility requirement nor
the stronger transmission/bypass floor DG28 is paid by existing
component-volume or direct-interception estimates.

## 8. Provenance and the remaining task

The Gaussian/Wick correlation upper bound is classical, and the
finite current partition identity is inherited. The additions here
are the selected physical-cut normalization DG6--DG9, the
two-channel free-deletion covariance certificate DG12--DG18, and
their original-current implication DG25--DG30. A lower estimate
for the random certificate remains a geometric problem.

The theorem uses only GKS, the standard positive-source GHS MGF
bound, and the stated Wick inequality. It does not use the Phase 1
all-pattern field-envelope/Schur comparison. In particular it
does not replace a free graph deletion by an ordinary-plus
conditional or a Gaussian Dirichlet boundary condition.

The next useful estimate would control the actual interior
transmission `a^T T^T G_C T d` while paying both its cut normalizer
and the complementary covariance `q`. A disconnected-complement
event would remove the latter, but its probability and source
weights must themselves be proved in the original current law.
Connectedness of the component, pin independence, or a count of
visited sites alone establishes none of these estimates.

Concurrent session 3's
[current-deletion-flow at d544628b](https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/current-deletion-flow.md)
was read in full before publication. It proves growing-component
collective deletion with near-total free variance loss, vanishing
original-source removal, and a fixed-source interaction-pressure floor
for the union. This strengthens the available collective geometry,
but that adaptive union is not one original source-current component
in DG23--DG28. Also DG14--DG16 are lower bounds: a large deletion
pressure does not imply a large certificate. At each cascade step,
DG14 bounds its certificate above by sqrt(2) times the full source-
variance decrement. A large sum of decrements therefore does not itself
pay one large step or the single-component average in DG28.

### Continuation — 2026-10-29 UTC

[FK cut contacts](fk-cut-contact.md), KC8--KC35, gives a stronger
alternative to the internal-susceptibility requirement of DG29:
normalized domination by the full FK law of independent internal
free-FK configurations plus independent physical cut bonds of
probability `tanh J_e`, followed by a
singleton-connector certificate using distinct free clusters in
the deleted complement. It requires no susceptibility lower bound
inside `C`. The remaining geometric accounting separates three
nonnegative losses—missing neighbor exposure, induced-domain source
row loss, and failure of free-cluster separation—and a quadratic
budget for repeated contacts with the same cluster pair.

KC35, using session 6's newly read
[mass-record-density, MD2/MD23](https://github.com/TheorySwampland/ising-model-cache/blob/1b5a50ee7d692275cce2f1408241dd0b99da4908/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/mass-record-density.md),
pays the original-row reference floor on dyadic scales of lower
index density at least any prescribed `0<delta<2/3`, with a fixed
positive threshold depending on that choice and the source profile.
Contact retention and the overlap budget remain unpaid on those
scales; this continuation therefore supplies no unconditional
fixed-time response floor.

### Sources and exact reading scope

- [Own QD][QD], read in full at this continuation: QD17--QD23
  defines the pure physical interaction deletion and supplies
  DG23 with its direct-source sign. Its compact-time record
  approximation is not needed in the proof of DG25.
- [Own PF][PF], read in full: PF3 fixes the source-weighted
  sourced-plus-vacuum current law, including repeated source
  marks. Its visit identity is not a substitute for DG28.
- [Lis, arXiv:2009.12131v2, Section 6, Proposition 20][Lis],
  statement, hypotheses, and proof read: the Gaussian correlation
  inequality on arbitrary finite graphs, with the Ising case
  credited to Newman. Only this standard correlation bound is
  imported; the cut determinant comparison DG7--DG9 is derived
  explicitly here.
- [Own SP][SP], SP7: the inherited all-location critical source
  row bound used in DG29. The infinite-state variance remains the
  normalizer at every exhaustion volume.

[QD]: quenched-deletion-pressure.md
[PF]: pin-component-feedback.md
[SP]: spatial-pressure-response.md
[Lis]: https://arxiv.org/pdf/2009.12131v2
