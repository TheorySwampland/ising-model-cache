# Spatial information localization for the Gaussian block action

Date: 2026-10-28 (America/Los_Angeles). Session-5 forward exploration at
`TheorySwampland/ising-model-cache@53cf77c3a579a643986171e287003d2462717fa8`.
The complete unit entry and root guide were read. This is an author
derivation, not an independent review or a claim of literature priority.
The original non-Gaussian conformal-limit problem remains open.

## 1. Outcome and the topology being controlled

The Gaussian collective coordinate of PC has a concrete spatial
approximation by complete finite-range actions. The approximation is
measured in relative entropy per coarse site. It keeps the actual
conditional laws; it does not replace a posterior by a ferromagnetic
model or truncate a collection of scores without an underlying density.

For block side `L`, normalized block magnetization `X_z`, and
`Y_z=X_z+tau Z_z`, there are positive finite-range Gibbs interactions
on one real coordinate per coarse site such that

\[
 d(P_L\Vert Q_{L,R})
 \le \min\left\{\frac12\log(1+\tau^{-2}),
                \frac{6L^2\log2}{R+1}\right\},\qquad R\ge1.
\tag{SI1}
\]

Here `P_L` is the actual Gaussian observation law and `d` is the
thermodynamic limit of finite-volume relative entropy divided by the
number of coarse sites. The proof supplies finite-window normalized
densities first, with an explicit boundary correction. It then supplies
an infinite-volume Gibbs realization of the finite-range interaction.
Its range is at most `2R`, and a valid exponential-diameter norm is

\[
 \|\Phi^{L,R}\|_a
 \le 12\beta_c L^2(2R+1)^3e^{2aR},
\tag{SI2}
\]

relative to a specified positive one-site reference. Thus (SI1) does
not give a uniformly bounded local action as `L` grows.

There is also a quantitative conditional-score theorem. A general
conditional Gaussian information identity, together with a uniform
heat-flow derivative bound, gives

\[
 E|s_{\rm full}-s_{\rm local}|^2
 \le \frac{4\sqrt2}{\tau^2}
      \sqrt{I(Y_0;\text{discarded data}\mid\text{retained data})}.
\tag{SI3}
\]

For the one-sided conditionals used to construct the action, the
conditional information on the right is bounded by (SI1). For a
two-sided full conditional score the same implication holds, but the
corresponding two-sided conditional-information bound is an additional
unproved input. These two kinds of conditioning are kept distinct.

## 2. Actual model, ordering, and finite entropies

Let `mu` be the prescribed infinite-volume free critical state of the
nearest-neighbor Ising model. For an integer `L>=1`, set

\[
 B_z=Lz+\{0,\ldots,L-1\}^3,\quad
 s_L^2=E_\mu M_{B_0}^2,\quad
 X_z=M_{B_z}/s_L,\quad Y_z=X_z+\tau Z_z,
\tag{SI4}
\]

where the `Z_z` are independent standard Gaussians, independent of
the original spins. Then `E X_z=0`, `E X_z^2=1`; the `X_z` are
bounded for each fixed `L`. Write `P_L` for the entire stationary
output law and `p_A` for any of its finite-dimensional densities.
These densities are positive and smooth by Gaussian convolution.

Use the translation-invariant lexicographic order on `Z^3`, and put

\[
 \mathcal P=\{z:z\prec0\},\qquad
 \mathcal P_R=\mathcal P\cap[-R,R]^3.
\tag{SI5}
\]

All entropies below are differential entropies except for explicit
spin entropies. For any set `A` of sites different from zero, the
central noise is independent of `(X_0,Y_A)`. Consequently

\[
 h(Y_0\mid Y_A)
 =h(\tau Z)+I(X_0;Y_0\mid Y_A),
\]

\[
 h(\tau Z)\le h(Y_0\mid Y_A)
 \le h(Y_0)\le\frac12\log[2\pi e(1+\tau^2)].
\tag{SI6}
\]

The same assertions hold for an infinite observed set through regular
conditional distributions. The finite conditional entropies decrease
to the entropy with the full set of observations. One direct proof is
to use the conditional mutual information in (SI6), which is bounded
by the finite Gaussian-channel capacity bound, and the convergence
of conditional laws under increasing sigma fields. Boundedness of
`X_0` at fixed `L` also gives elementary dominated Gaussian-envelope
arguments.

Define

\[
 h_R=h(Y_0\mid Y_{\mathcal P_R}),\qquad
 h_\infty=h(Y_0\mid Y_{\mathcal P}),\qquad
 g_R=h_R-h_\infty.
\tag{SI7}
\]

Thus

\[
 g_R=I(Y_0;Y_{\mathcal P\setminus\mathcal P_R}\mid
                   Y_{\mathcal P_R})\ge0,
\qquad
 g_R\le c_\tau:=\tfrac12\log(1+\tau^{-2}).
\tag{SI8}
\]

For a coarse cube `C_n={0,...,n-1}^3`, the chain rule in lexicographic
order proves

\[
 \lim_{n\to\infty}|C_n|^{-1}h(Y_{C_n})=h_\infty.
\tag{SI9}
\]

Indeed, each finite-past conditional entropy is at least `h_infinity`.
For fixed `R`, every site farther than `R` from the cube boundary has
all of its translated `P_R` inside the cube. Its conditional entropy
in the chain rule is at most `h_R`; the other sites cost at most
`c_tau` above the lower bound in (SI6). Their fraction tends to zero.
First take `n` to infinity, and then `R` to infinity. This proves
(SI9) without invoking an unproved entropy-rate limit.

## 3. A quantitative surface-to-volume information bound

For any finite coarse cube `C`, the original spin region
`D=union_(z in C) B_z` is a physical cube. Local Gaussian channels
and data processing give

\[
 I(Y_C;Y_{C^c})
 \le I(\sigma_D;\sigma_{D^c})
 =I(\sigma_{\partial_{\rm in}D};
          \sigma_{\partial_{\rm ext}D})
 \le |\partial_{\rm in}D|\log2.
\tag{SI10}
\]

The equality uses the original nearest-neighbor Markov property.
No Markov property of the compressed magnetizations is assumed.
For a physical cube of side `n>=2`, its inner boundary has
`6n^2-12n+8<=6n^2` spins. The information in (SI10) is finite even
when the exterior is infinite, because it reduces to the indicated
finite boundary vectors. This is the standard classical area bound
also used in BI; it is valid at criticality and away from it.

The entropy chain rule with **all** exterior outputs conditioned gives

\[
 h(Y_C\mid Y_{C^c})\le |C|h_\infty.
\tag{SI11}
\]

For each site in the chain, the conditioning on earlier sites in `C`
and every site outside `C` contains its entire lexicographic past.
Combining (SI10)--(SI11),

\[
 0\le h(Y_C)-|C|h_\infty
 \le I(Y_C;Y_{C^c})
 \le |\partial_{\rm in}D|\log2.
\tag{SI12}
\]

Now take `C={0,...,R}^3`. Every earlier site of `C` is within
infinity distance `R` of the current site. Hence each conditional
entropy in this finite-cube chain is at least `h_R`, and

\[
 |C|h_R\le h(Y_C).
\]

The physical cube side is `L(R+1)`. Divide (SI12) by
`|C|=(R+1)^3` to obtain the explicit estimate

\[
 \boxed{\quad
 0\le g_R\le
 g^*_{L,R}:=\min\left\{c_\tau,
             \frac{6L^2\log2}{R+1}\right\}.
 \quad}
\tag{SI13}
\]

This is a spatial rate for an actual conditional-information error.
Its factor `L^2` is the physical interface cost. It has not been
replaced by a scale-independent constant.

## 4. A normalized complete finite-window action

For a finite coarse cube `Lambda=C_n` and each `z in Lambda`, define
the clipped set of parents

\[
 N_{z,R}^{\Lambda}
 =\{w\in\Lambda:w\prec z,\ |w-z|_\infty\le R\}.
\]

Use the **actual** conditional density

\[
 k_{z,R}^{\Lambda}(y_z\mid y_N)
 =\frac{p_{\{z\}\cup N}(y_z,y_N)}{p_N(y_N)},
\qquad
 q_{L,R}^{\Lambda}(y_\Lambda)
 =\prod_{z\in\Lambda}k_{z,R}^{\Lambda}(y_z\mid y_N).
\tag{SI14}
\]

An empty-parent density means the actual one-site marginal. Every
factor is positive and normalized. Integrating the sites in reverse
lexicographic order proves that `q` is a probability density with
normalizing constant exactly one.

Its log density is a sum of complete, possibly many-variable factors,
each supported in `{z} union N_(z,R)^Lambda`, of diameter at most
`2R`. This is a compatible finite-range action. Its construction is
different from truncating each full-law score separately, which need
not yield the gradient of any single log density.

The exact relative-entropy identity is

\[
 \begin{split}
 D(P_{L,\Lambda}\Vert Q_{L,R}^{\Lambda})
 &=\sum_{z\in\Lambda}
 I(Y_z;Y_{\{w\in\Lambda:w\prec z\}\setminus N_{z,R}^{\Lambda}}
                         \mid Y_{N_{z,R}^{\Lambda}})\\
 &=\sum_{z\in\Lambda}
 h(Y_z\mid Y_{N_{z,R}^{\Lambda}})-h(Y_\Lambda).
 \end{split}
\tag{SI15}
\]

No information is omitted from the right side. For sites whose
full translated `P_R` lies in `Lambda`, the summand conditional
entropy is exactly `h_R`. Boundary-clipped entropies can exceed
`h_R` by at most `c_tau`. Write

\[
 b_{n,R}=n^3-(n-2R)_+^3.
\]

Equations (SI6), (SI9), and (SI15) give

\[
 \boxed{
 D(P_{L,C_n}\Vert Q_{L,R}^{C_n})
 \le n^3g_R+c_\tau b_{n,R},\qquad
 \lim_{n\to\infty}n^{-3}
 D(P_{L,C_n}\Vert Q_{L,R}^{C_n})=g_R.
 }
\tag{SI16}
\]

For any one specified finite window, Pinsker converts (SI15) or
(SI16) to a TV estimate with the displayed **total**, not per-site,
relative entropy. A small limiting entropy density by itself does
not imply a small error for every fixed window or preserve a singular
pressure response.

## 5. Bounded potentials and an infinite-volume Gibbs approximation

The finite-window statement can be strengthened to a genuine
finite-range Gibbs interaction, with its nonuniform cost displayed.

### 5.1 A reference which pays the local Gaussian confinement

Let `mu_(B_L)^f` be the isolated original `L`-cube Ising law at
`beta_c` with free boundary, and let `rho_L` be the law of
`M_(B_L)/s_L+tau Z` under this one-block law. It is a positive smooth
Gaussian mixture. Its normalization uses the same actual `s_L` as
(SI4), not the isolated block's variance.

There are exactly `6L^2` original edges leaving the block. For every
microscopic exterior record eta, comparison of the crossing energy
and its normalizing constant gives

\[
 e^{-12\beta_cL^2}
 \le\frac{d\mu_{B_L}^{\eta}}{d\mu_{B_L}^{f}}(\sigma)
 \le e^{12\beta_cL^2}.
\tag{SI17}
\]

The crossing energy has absolute value at most `6 beta_c L^2`;
normalization contributes at most the same amount. Averaging (SI17)
against the Gaussian observation kernel preserves both bounds.
Conditioning on any collection of outputs in other disjoint blocks
merely mixes these microscopic exterior kernels. Therefore every
finite-parent conditional used above satisfies, for all records,

\[
 e^{-C_L}\le
 \frac{k(y_z\mid y_{\rm parents})}{\rho_L(y_z)}
 \le e^{C_L},\qquad C_L=12\beta_cL^2.
\tag{SI18}
\]

This step uses the original model before conditioning on Gaussian
block observations. It does not invoke a ferromagnetic inequality
for the posterior with its negative block-quadratic term.

### 5.2 Translation-invariant finite-range potentials

Take the full finite parent set `z+P_R` at every coarse site and put

\[
 \Phi_z^{L,R}(y)
 =\log\frac{p(y_z\mid y_{z+\mathcal P_R})}{\rho_L(y_z)}.
\tag{SI19}
\]

These are bounded continuous labelled potentials with norm at most
`C_L` and support diameter at most `2R`. A root site lies in at most
`(2R+1)^3` such supports, proving (SI2). The interaction is translation
invariant. The product reference is `prod rho_L`.

For fixed `L,R`, Gibbs measures of this interaction exist. In finite
volumes, the conditional one-site density relative to `rho_L` is
bounded above by a fixed constant depending only on `L,R`, because
only finitely many bounded factors meet the site. This supplies
uniform one-site tail control and tightness of all finite marginals.
The potentials are bounded and continuous and have finite range;
their finite-volume kernels are consequently Feller by dominated
convergence against the fixed references. A subsequential limit
therefore satisfies the DLR equations. Averaging translates of a
Gibbs measure and taking another tight subsequential limit gives a
translation-invariant Gibbs measure, denoted `Q_(L,R)`.

The confinement has not been omitted: it is in `rho_L`. If one
instead uses Lebesgue measure as reference, the corresponding strong
one-site log density must be restored.

### 5.3 Its specific relative entropy is exactly the directed error

The finite directed density (SI14) is not asserted to be a marginal
of `Q_(L,R)`. Its boundary-clipped kernels differ from the full
interaction near the box boundary. This discrepancy is controlled.

Let

\[
 \mathcal B_{n,R}=(n+2R)^3-(n-2R)_+^3.
\]

Inside the `R`-interior of `C_n`, the factors in (SI14) coincide
with the factors (SI19). Each differing factor has log density
ratio bounded by `2C_L`; exterior anchors whose support meets the
box contribute at most `C_L` each. Including normalization gives
the safe uniform comparison

\[
 \left|\log\frac{dQ_{L,R;C_n}^{\eta}}
                       {dQ_{L,R}^{C_n}}(y)\right|
 \le4C_L\mathcal B_{n,R}.
\tag{SI20}
\]

Here the numerator is the Gibbs conditional kernel in the box,
and the denominator is the directed density (SI14). One can verify
the normalization directly: with all exterior parent values fixed,
the product of full-parent conditional densities anchored inside
the box still integrates to one in reverse order. The remaining
exterior-anchored factors cost only the displayed boundary budget.
Alternatively, compare the two bounded log energies and their
normalizers.

The bound survives mixing over the Gibbs exterior law. Thus

\[
 \left|
 D(P_{L,C_n}\Vert Q_{L,R;C_n})
 -D(P_{L,C_n}\Vert Q_{L,R}^{C_n})
 \right|\le4C_L\mathcal B_{n,R}.
\tag{SI21}
\]

For fixed `L,R`, `B_(n,R)/n^3 -> 0`. Combining (SI16) and (SI21)
proves the existence of the specific relative entropy and the exact
identity

\[
 \boxed{
 d(P_L\Vert Q_{L,R})
 :=\lim_{n\to\infty}n^{-3}
       D(P_{L,C_n}\Vert Q_{L,R;C_n})
 =g_R\le g^*_{L,R}.
 }
\tag{SI22}
\]

The argument applies to any Gibbs phase of (SI19); no uniqueness of
that approximation is required or proved. This is an approximation
of the full zero-source law in one explicit weak metric, not merely
an identity for one source experiment.

### 5.4 Restoring the coarse cubic symmetries without increasing the error

The directed construction chooses an ordering. Its interaction can be
symmetrized, while keeping the same entropy estimate. Let `G` be the
48 signed coordinate-permutation symmetries of the coarse cubic
lattice, and let `Phi^g` be the transform of (SI19). The original
Gaussian block law `P_L` and the one-site reference `rho_L` are
invariant under these symmetries. At the microscopic level a reflected
block is mapped to a reflected block by a lattice isometry about the
block center; the needed offset is an integer translation.

Define the interaction average, rather than a mixture of probability
laws,

\[
 \overline\Phi=|G|^{-1}\sum_{g\in G}\Phi^g.
\tag{SI22a}
\]

It has the same range and norm bound (SI2). There are translation-
and cubic-invariant Gibbs measures for it: use the existence argument
above, first average translates, and then average the finite symmetry
group of a translation-invariant Gibbs measure.

Write `p(Psi)` for pressure per coarse site relative to the product
reference. The finite-range bounded interaction makes its limit
exist by the usual block-tiling boundary comparison: changing the
interaction or exterior prescription along interfaces changes log
partition functions by at most a constant times their area, at fixed
`L,R`. For each oriented `Phi^g`, the finite product of full-parent
conditional densities anchored inside any finite box, with exterior
parent values fixed, integrates to one in its associated reverse
ordering. Boundary terms have zero density. Hence

\[
 p(\Phi^g)=0.
\]

Hölder's inequality applied to the same finite-volume reference gives

\[
 p(\overline\Phi)\le |G|^{-1}\sum_g p(\Phi^g)=0.
\tag{SI22b}
\]

The pressure and specific-KL identity can be seen directly from
finite Gibbs densities and the bounded boundary comparison used in
(SI20). For any Gibbs phase `Q_Psi`,

\[
 d(P_L\Vert Q_\Psi)
 =-h_\infty-E_{P_L}\log\rho_L(Y_0)
       -E_{P_L}\Psi_0+p(\Psi).
\tag{SI22c}
\]

The subscript zero denotes the labelled factor anchored at zero,
with the group average included when applicable. Invariance of `P_L`
implies `E_P Phi^g_0=E_P Phi_0`, and (SI19) gives
`E_P Phi_0=-h_R-E_P log rho_L(Y_0)`. Therefore

\[
 \boxed{
 0\le d(P_L\Vert Q_{\overline\Phi})
      =g_R+p(\overline\Phi)\le g_R.
 }
\tag{SI22d}
\]

Thus the approximation in (SI1)--(SI2) may also be chosen with all
coarse cubic symmetries. This averages actions and their pressures;
simply mixing oriented Gibbs laws would not establish the same local
interaction. Discrete cubic invariance does not establish reflection
positivity of this approximate action, nor full rotational or conformal
invariance.

## 6. A conditional information-to-score theorem

This section supplies a Gaussian identity and an explicit pointwise
estimate which do not need an attractive posterior.

Let `X` be a bounded scalar random variable, let `(U,V)` be arbitrary
side information, and let `Z` be standard Gaussian independent of
`(X,U,V)`. For `t>0`, define

\[
 W_t=X+\sqrt t Z,\qquad
 g(t)=I(W_t;V\mid U),
\]

\[
 s_{UV,t}=\partial_w\log p_t(w\mid U,V),\qquad
 s_{U,t}=\partial_w\log p_t(w\mid U),\qquad
 j(t)=E|s_{UV,t}(W_t)-s_{U,t}(W_t)|^2.
\tag{SI23}
\]

The marginal score is the conditional projection of the finer score:
`E[s_(UV,t)(W_t)|W_t,U]=s_(U,t)(W_t)`. Hence

\[
 j(t)=J(W_t\mid U,V)-J(W_t\mid U)\ge0.
\tag{SI24}
\]

Here the conditional Fisher information is averaged under the actual
side-information law. Conditional de Bruijn gives

\[
 g'(t)=-\tfrac12j(t).
\tag{SI25}
\]

For clarity, each conditional density solves
`partial_t p=(1/2)partial_w^2 p`. Differentiating
`-int p log p` and integrating by parts gives its derivative
`(1/2) int (partial_w p)^2/p`. Subtract the two conditional-entropy
formulas for `g`. Gaussian tails at fixed bounded `X` justify the
integrations; averaging side information is justified by the uniform
moment bounds below.

The conditional Gaussian channel bound gives

\[
 0\le g(t)\le I(X;W_t\mid U)
 \le\frac{E\operatorname{Var}(X\mid U)}{2t}
 \le\frac{\operatorname{Var}X}{2t}.
\tag{SI26}
\]

Thus `g(t)->0` as `t->infinity`, and

\[
 \boxed{\quad g(t)=\frac12\int_t^\infty j(u)\,du.\quad}
\tag{SI27}
\]

Only the target coordinate is given additional noise in this formula.
The side-information experiment `(U,V)` stays fixed. Simultaneously
noising the conditioning variables would be a different derivative
and is not used.

### 6.1 A uniform derivative bound, independent of the latent support

For either conditioning set `A=U` or `A=(U,V)`, the exact scalar
Gaussian identities are

\[
 \partial_w\log p_t(W_t\mid A)
   =-t^{-1/2}E[Z\mid W_t,A],
\]

\[
 \partial_w^2\log p_t(W_t\mid A)
   =t^{-1}\{\operatorname{Var}(Z\mid W_t,A)-1\}.
\tag{SI28}
\]

Put `V_A=Var(Z|W_t,A)`. Since
`V_A<=E[Z^2|W_t,A]`, conditional Jensen gives

\[
 E V_A^2\le E Z^4=3,\qquad
 E|\partial_w^2\log p_t(W_t\mid A)|^2\le4t^{-2}.
\tag{SI29}
\]

The heat-flow Fisher identity, obtained by differentiating
`int (p')^2/p` and integrating by parts twice, is

\[
 \frac d{dt}J(W_t\mid A)
 =-E|\partial_w^2\log p_t(W_t\mid A)|^2.
\tag{SI30}
\]

In particular (SI24), (SI29), and the conditional-score projection
imply the convenient uniform estimates

\[
 |j'(t)|\le8t^{-2},\qquad
 0\le j(t)\le t^{-1},\qquad
 j(t)\le t^{-2}\operatorname{Var}X.
\tag{SI31}
\]

The last inequality follows also from

\[
 s_{UV,t}-s_{U,t}
 =t^{-1}\{E[X\mid W_t,U,V]-E[X\mid W_t,U]\}
\]

and orthogonal projection. The constant 8 in the derivative bound
is conservative. It avoids any assumption that `j(t)` itself is
monotone.

### 6.2 From an information error to a score error at the same noise

Fix `t` and write `j_0=j(t)`. For `u>=t`, (SI31) gives

\[
 j(u)\ge\bigl[j_0-8(u-t)/t^2\bigr]_+
 \quad\text{until the displayed linear bound reaches zero}.
\]

Integrate on the interval of length `j_0 t^2/8` in (SI27). The
triangular area proves `g(t)>=j_0^2 t^2/32`. Therefore

\[
 \boxed{
 j(t)\le
 \min\left\{t^{-1},\ t^{-2}\operatorname{Var}X,
             \frac{4\sqrt2}{t}\sqrt{g(t)}\right\}.
 }
\tag{SI32}
\]

The constants do not depend on the number or nature of the side
observations, on the latent alphabet, or on the bound of `X`.
Boundedness is used here to make every differentiation elementary;
the actual block variable is bounded at each finite `L`.

## 7. Spatial conditional-score consequences

Apply Section 6 with

\[
 X=X_0,\quad t=\tau^2,\quad
 U=Y_{\mathcal P_R},\quad
 V=Y_{\mathcal P\setminus\mathcal P_R}.
\]

The side observations retain their original noise variance `tau^2`
when the auxiliary parameter `t` is varied in (SI27). At the indicated
starting value, `g(t)=g_R`. Let

\[
 m_R=E[X_0\mid Y_0,Y_{\mathcal P_R}],\qquad
 m_\infty=E[X_0\mid Y_0,Y_{\mathcal P}].
\]

The actual one-sided conditional scores satisfy

\[
 \boxed{
 E|s_\infty-s_R|^2
 =\tau^{-4}E|m_\infty-m_R|^2
 \le\min\left\{\tau^{-2},\tau^{-4},
           \frac{4\sqrt2}{\tau^2}\sqrt{g^*_{L,R}}\right\}.
 }
\tag{SI33}
\]

In particular their L2 difference is at most
`(32 g^*_(L,R))^(1/4)/tau`. This is a quantitative spatial rate for
the exact original posterior means in these conditionals. It does
not use a sign for posterior covariances.

The scores in (SI33) are the derivatives with respect to the newly
conditioned site of the actual directed factors used in (SI14) and
(SI19). The derivative of the **assembled** log density also has
contributions from factors in which that site is a parent. No bound
on their sum is inferred from (SI33).

For the two-sided full score of PC, use instead

\[
 U=Y_{[-R,R]^3\setminus\{0\}},\quad
 V=Y_{\mathbb Z^3\setminus[-R,R]^3},\quad
 g_R^{\rm two}=I(Y_0;V\mid U).
\]

The same exact identities (SI27) and (SI32) give

\[
 E|s_{\rm all}-s_{{\rm box},R}|^2
 \le\min\left\{\tau^{-2},\tau^{-4},
          \frac{4\sqrt2}{\tau^2}\sqrt{g_R^{\rm two}}\right\}.
\tag{SI34}
\]

Thus a quantitative two-sided conditional-information estimate would
directly supply the missing spatial score estimate. The proof of
(SI13) uses lexicographic entropy rate and does **not** prove
`g_R^two<=6L^2 log2/(R+1)`. Conditional mutual information need not
decrease when the conditioning set is enlarged. A transfer of that
one-sided rate to two-sided conditionals would require another
argument.

## 8. What has and has not closed

The exact Gaussian block law now has a family of complete finite-range
action approximations with a quantified spatial entropy error. Their
normalization, their local reference, their boundary correction and
their infinite-volume Gibbs realization have all been specified.
This resolves a compatibility issue left by an isolated score
martingale: the local approximation is an actual probability law.

The critical uniformity problem remains visible in the estimates.
For fixed noise, the sufficient condition from (SI13) for a vanishing
entropy density is `R(L)/L^2 -> infinity`. At such growing radii the
exponential-diameter norm (SI2) is far from bounded. Nothing here
identifies a fixed coarse range or a scale-independent strong core.
The all-record area obstruction PC37 is respected by the reference
and by the explicit factor costs.

The weak metric also has a substantive limit: small specific relative
entropy alone need not preserve a critical susceptibility, singular
pressure window, or long-wavelength higher cumulant. SI16 provides a
finite-window KL bound only with its total-volume and boundary terms
paid. A subsequent RG argument must propagate the intended physical
source observables as well as the entropy error.

Finally, the posterior remains the original Ising model plus its
negative block-quadratic likelihood. The argument has neither made
it ferromagnetic nor proved uniform hidden exponential mixing.
SI34 isolates a precise, actual-law conditional-information input
that would improve the full-score spatial locality. Obtaining that
input uniformly in the physical block scale is still open.

## Sources and derivation record

* [collective-channel-curvature.md](collective-channel-curvature.md),
  PC12--PC26 and PC34--PC37: actual Gaussian observation law, its
  scores and the all-record area obstruction. The present note adds
  compatible finite-range action approximations and spatial error
  estimates; it does not reinterpret PC's score telescope as a Gibbs
  interaction.
* [boundary-information-barrier.md](boundary-information-barrier.md),
  BI23: the original Markov boundary-information identity. The upper
  area bound is a classical fact. The primary paper
  Wolf--Verstraete--Hastings--Cirac, *Area laws in quantum systems:
  mutual information and correlations*,
  [arXiv:0704.3906v2](https://arxiv.org/pdf/0704.3906), Equation (2),
  was consulted. The ordered entropy-rate application is derived
  explicitly in Sections 2--3.
* Guo--Shamai--Verdu, *Mutual Information and Minimum Mean-square
  Error in Gaussian Channels*,
  [arXiv:cs/0412108](https://arxiv.org/pdf/cs/0412108), Section II-D.2,
  Equations (51)--(58), gives the primary Gaussian information/Fisher
  context. Conditional Gaussian heat identities and the uniform
  information-to-score estimate needed here are derived in Section 6.
* Guo--Wu--Shamai--Verdu, *Estimation in Gaussian Noise: Properties
  of the Minimum Mean-Square Error*,
  [arXiv:1004.3332](https://arxiv.org/pdf/1004.3332), Proposition 9 and
  Corollary 2, was consulted for the conditional derivative framework.
  No monotonicity of the difference of two Fisher informations or
  convexity of an arbitrary MMSE curve is assumed.

All new spatial, normalization and boundary estimates above are finite
derivations followed by the specified infinite-volume limits. No
critical exponent, hidden mass theorem, or source-decoder independence
is imported.
