# A uniform local counterterm expansion for the conditional source

Date: 2026-10-27 (America/Los_Angeles). Forward exploration from main
6dac6b3e2dbe314e1fee6ca8ca0a2b71496d0434. The repository guide and
this unit's complete ENTRY.md were reread. This note continues the
actual separator construction; it is not an independent review or a
claim of a closed critical renormalisation-group trajectory.

## 1. Result and constructive purpose

The all-record conditional source bound in
[uniform-fiber-source.md](uniform-fiber-source.md) gives more than a
quadratic upper bound. Each finite interior has a source partition
function with an explicit complex zero-free disk. Its logarithm can
be expanded to any fixed order, with a remainder uniform in the
separator record. The coefficients are actual finite-interior
conditional cumulants and depend only on the adjacent boundary.

For X_a(f)=b_a sum_x f(ax) sigma_x, let ell=am. On a fixed weighted
source ball ||f||_H<=A define deterministic upper bounds

\[
v_{a,m}=b_a^2a^{-3}m^2=b_a^2a^{-5}\ell^2,
\qquad q_{a,m}=b_am^{5/2}.
\tag{FC1}
\]

If A q_(a,m) is sufficiently small, the local conditional source
polynomial through degree N>=1 has uniform log-partition error

\[
\boxed{
\delta_{a,m,N}(A)
\le C_N A^{N+1}v_{a,m}q_{a,m}^{N-1}.
}
\tag{FC2}
\]

Using that polynomial for the retained source and reconstructing
with the true source-dependent interior kernels gives sum of both
KL errors at most delta^2 and TV at most delta/2. The statement
survives every integrable weight on the terminal separator record.
There is no pressure-envelope or record-density hypothesis in this
comparison.

At pressure normalization b_a=P^(-1)(a^3)<=Ca^(9/4), the quadratic
counterterm N=2 already works for ell comparable to a^theta with
theta>1/6. For general fixed N the sufficient threshold is

\[
\theta>\frac{N+1}{2(5N-1)},
\tag{FC3}
\]

which decreases to 1/10. These larger physical blocks concern source
integration and source-dependent reconstruction. The bare residual
field need not be small on those larger blocks.

The second part of the note adds a finite-energy variance lower
bound. It yields a cumulant estimate relative to the actual
conditional variance, and a uniform conditional scalar central
limit at theta>2/5. Its normalization is record dependent; it is
not a nonzero continuum fluctuation theorem for the original field.

## 2. Exact finite-interior setting and the public input

Let Sigma_m be the grid of sites with some coordinate in mZ and
S_m its spin sigma-algebra. Its complementary interiors are
I_z=mz+{1,...,m-1}^3. Given a record s, the original critical free
state has the product of the actual finite conditional Ising laws
K_0^m(s). Each interior has pair couplings beta_c and boundary fields
beta_c sum_(y in Sigma_m:y~x) s_y.

For real absolutely summable coefficients w, put

\[
Y_I=\sum_{x\in I}w_x
 [\sigma_x-E(\sigma_x\mid S_m)],\qquad
D_I=\sum_{x,y\in I}|w_x|G_I^{\mathrm f,0}(x,y)|w_y|.
\tag{FC4}
\]

Ding--Song--Sun, [arXiv:2107.09243v3, Corollary 1.3](https://arxiv.org/html/2107.09243v3),
is used through the already proved UF4--UF7. Its arbitrary real-field
covariance comparison applies to the finite open graph I, including
its boundary-induced signed fields. Integration along the signed
linear source gives, for every record s,

\[
E[e^{tY_I}\mid S_m=s]\le e^{D_It^2/2}
\quad(t\in\mathbb R),\qquad
D_I\le Cm^2\sum_{x\in I}w_x^2.
\tag{FC5}
\]

The last estimate uses zero-field GKS followed by the original
homogeneous infrared bound G(x)<=C/(1+|x|). No complex-field
correlation inequality is assumed: the complex estimate below is
an elementary consequence of the real exponential bound.

For w_x=b_af(ax), the sampled weighted Sobolev estimates used in
separator-response.md give

\[
D:=\sum_I D_I\le C A^2v_{a,m},\qquad
q:=\sup_I\sqrt{D_I}\le C A q_{a,m}.
\tag{FC6}
\]

Indeed a cell contains at most m^3 sites, so its squared coefficient
sum is at most b_a^2m^3||f||_infinity^2. This is the origin of the
power m^(5/2) in q. All statements below first hold for finitely many
cells; the displayed summable bounds justify the infinite product.

## 3. A zero-free disk from a real sub-Gaussian bound

Let Y be any centered real random variable with
E exp(tY)<=exp(Dt^2/2) for all real t. The case D=0 is immediate.
Gaussian integration gives

\[
E\exp\{Y^2/(4D)\}\le\sqrt2.
\tag{FC7}
\]

For |z|sqrt(D)<=1, the elementary bound
u^2 exp(|u|)<=C exp(u^2/4) and Taylor's integral remainder imply

\[
|Ee^{zY}-1|
\le\tfrac12|z|^2 E[Y^2e^{|z||Y|}]
\le C D|z|^2.
\tag{FC8}
\]

Choose a universal c_0>0 making the last quantity at most 1/2 when
|z|sqrt(D)<=c_0. The MGF is then nonzero on that disk, and the
analytic logarithm K(z) with K(0)=0 obeys

\[
|K(z)|\le CD|z|^2,
\qquad |z|\sqrt D\le c_0.
\tag{FC9}
\]

In particular K(z)/z^2 extends analytically through zero. Cauchy's
coefficient bound on a slightly smaller disk gives constants C_0,C_1
independent of the law such that

\[
\frac{|\kappa_n(Y)|}{n!}
\le C_0 C_1^n D^{n/2},\qquad n\ge2.
\tag{FC10}
\]

For every fixed N>=1, summing the geometric tail yields

\[
\left|K(z)-\sum_{n=2}^N
             \frac{z^n}{n!}\kappa_n(Y)\right|
\le C_N D|z|^{N+1}D^{(N-1)/2},
\qquad |z|\sqrt D\le c_1,
\tag{FC11}
\]

with one sufficiently small universal c_1. For N=1 the sum is
empty. No symmetry of Y or sign of its higher cumulants is needed.
This lemma is proved here; it is not assigned to the DSS theorem.

## 4. Actual local cumulant counterterm

Write

\[
M_m(f;s)=E[X_a(f)\mid S_m=s],\qquad
\Gamma_m(tf;s)=\log E[e^{tX_a(f)}\mid S_m=s].
\tag{FC12}
\]

The fixed separator contribution belongs to M_m. Conditional
independence of the interiors gives the exact analytic identity

\[
\Gamma_m(tf;s)=tM_m(f;s)+\sum_I K_{I,s}(t)
\quad\text{for }|t|q\le c_1.
\tag{FC13}
\]

The sum of logarithms converges uniformly on smaller disks by
(FC9) and sum_I D_I<infinity. It agrees with the log of the actual
conditional MGF: truncate the absolutely summable original spin
source, use finite products, and pass by dominated convergence.

Define the degree-N counterterm

\[
\mathcal C_{m,N}(tf;s)
=tM_m(f;s)
 +\sum_{n=2}^N\frac{t^n}{n!}\sum_I\kappa_n(Y_I\mid s).
\tag{FC14}
\]

Every summand is an actual finite-cell function of the adjacent
separator spins and the local source coefficients. For N=2 it is
exactly

\[
\mathcal C_{m,2}(f;s)
=M_m(f;s)+\tfrac12 V_m(f;s),\qquad
V_m(f;s)=\operatorname{Var}(X_a(f)\mid S_m=s).
\tag{FC15}
\]

Summing (FC11) proves the all-record, complex-source remainder

\[
\boxed{
|\Gamma_m(tf;s)-\mathcal C_{m,N}(tf;s)|
\le C_N |t|^{N+1}D q^{N-1},
\qquad |t|q\le c_1.
}
\tag{FC16}
\]

This yields (FC2) at t=1. Fixed mixed cumulant coefficients follow
by polarization. The counterterm is local on the retained grid;
its coefficients need not have ferromagnetic signs. In particular
no GHS assertion is made for the approximate nonlinear source.

## 5. Normalized reconstruction under every terminal weight

Fix a terminal grid M divisible by m, and let F>=0 be S_M-measurable
with 0<mu(F)<infinity. Put mu^F=F mu/mu(F). The conditional kernel
given S_m is still K_0^m, so (FC16) holds for all its records without
any condition on the entropy of F.

Let mu_f^F be the exact X_a(f) tilt. Approximate its retained source
Gamma_m(f) by C_(m,N)(f), then reconstruct with the exact conditional
kernel K_f^m. If
E_N(s)=Gamma_m(f;s)-C_(m,N)(f;s), the resulting full-spin law is

\[
d\widetilde\mu_{f,N}^F
=\frac{e^{X_a(f)-E_N(S_m)}}{Z_N^F}\,d\mu^F,
\qquad Z_N^F=E_{\mu^F}e^{\mathcal C_{m,N}(f)}.
\tag{FC17}
\]

At a fixed mesh all original sources and counterterms are bounded,
so these expressions are defined for every such F. If |E_N|<=delta,
then

\[
|\log E_{\mu^F}e^{X_a(f)}-\log Z_N^F|\le\delta.
\tag{FC18}
\]

For the entropy comparison, interpolate the retained log density
between C_(m,N) and C_(m,N)+E_N. Its log normalizer has curvature
Var_t E_N<=delta^2 because E_N lies in [-delta,delta]. The two
Bregman formulas, followed by the common reconstruction kernel,
therefore give

\[
\boxed{
D(\mu_f^F\Vert\widetilde\mu_{f,N}^F)
+D(\widetilde\mu_{f,N}^F\Vert\mu_f^F)\le\delta^2,
\qquad
\|\mu_f^F-\widetilde\mu_{f,N}^F\|_{\rm TV}\le\delta/2.
}
\tag{FC19}
\]

Each individual entropy is at most delta^2/2, which gives the
displayed Pinsker constant with TV one half of the L1 distance.
The estimate is uniform in F and in the original source ball.

This reconstruction uses the true source-dependent kernel. A
zero-source heat-bath reset generally loses an order-V_m amount
of conditional source information. Adding a retained counterterm
does not restore that lost information to a source-independent
kernel. The two constructions have different purposes.

## 6. The scale window and explicit rates

At pressure normalization and ell comparable to a^theta, with
0<theta<1,

\[
v_{a,m}\le C a^{2\theta-1/2},\qquad
q_{a,m}\le C a^{5\theta/2-1/4}.
\tag{FC20}
\]

For every fixed N and fixed A, (FC2) gives

\[
\delta_{a,m,N}(A)
\le C_N A^{N+1}
a^{[(5N-1)\theta/2]-(N+1)/4}.
\tag{FC21}
\]

The condition (FC3) implies theta>1/10, so q tends to zero as
required for the analytic expansion. The first three thresholds
are 1/4, 1/6 and 1/7 for N=1,2,3. Any fixed theta>1/10 admits a
sufficiently large finite N. No estimate at theta=1/10 is claimed.

At the balanced scale ell comparable to sqrt(a),

\[
\delta_{a,m,N}(A)\le C_N A^{N+1}a^{N-1/2},\qquad
\mathrm{KL}_{\rm sym}\le C_N A^{2N+2}a^{2N-1}.
\tag{FC22}
\]

In particular, keeping the actual quadratic conditional variance
gives TV<=C A^3 a^(3/2) and sum of both KL errors <=C A^6 a^3.
The degree-one predictor reconstruction had TV O(A^2 a^(1/2))
and symmetric KL O(A^4 a). These are comparisons with the same
source-dependent conditional reconstruction convention.

For the original candidate b_a=c a^(3-Delta), the analogous exponent
is

\[
\delta_{a,m,N}(A)
\le C_{N,c}A^{N+1}
a^{[(5N-1)\theta/2]+(N+1)(1/2-\Delta)}.
\tag{FC23}
\]

Thus a sufficient condition is
theta>2(N+1)(Delta-1/2)/(5N-1). For any Delta>1/2 the limiting
threshold is (2/5)(Delta-1/2). These statements require no prior
fixed-power tightness, but they do not establish it.

The counterterm approximation can be accurate even when the
available bound v_(a,m) does not vanish. In that regime the retained
quadratic source is not an ignorable perturbation. This is why the
larger-block thresholds in (FC3) must not be quoted as bare-field
replacement thresholds.

## 7. Finite energy improves the coefficient bound relative to actual variance

For the ordinary zero-source fiber, conditioning additionally on
one bipartite class leaves the other class independent. Every
single-spin conditional field has absolute value at most 6 beta_c.
Choose the parity containing at least half of sum_I w_x^2. Total
variance then gives, at every separator record,

\[
V_I(s):=E[Y_I^2\mid s]
\ge c_\beta\sum_{x\in I}w_x^2,
\qquad c_\beta=\tfrac12\operatorname{sech}^2(6\beta_c)>0.
\tag{FC24}
\]

Consequently D_I/V_I<=Cm^2 whenever D_I>0. With
tau_I=C sqrt(D_I log(2+m)), one obtains the stronger estimate

\[
E[Y_I^2e^{c|Y_I|/\tau_I}\mid s]\le C V_I(s).
\tag{FC25}
\]

Here is a direct proof of the general ingredient. For a centered
sub-Gaussian Y with proxy D and variance V>0, set
T=sqrt(K D log(2+D/V)) with fixed sufficiently large K. On |Y|<=T,
Y^2 exp(c|Y|/T)<=e^cY^2. For the tail use
P(|Y|>u)<=2 exp(-u^2/(2D)) and integration by parts for
u^2 exp(cu/T). At u>=T and fixed small c, the resulting integral
is at most C(D+T^2)exp(-T^2/(4D)), which is <=CV for large fixed K.
This proves the version of (FC25) with T. Enlarging T to the stated
tau_I only reduces its exponential, and D_I/V_I<=Cm^2 pays that
enlargement uniformly in s.

Repeat the zero-free/Cauchy proof using (FC25), now on the disk
|z|tau_I<=c. This gives

\[
\frac{|\kappa_n(Y_I\mid s)|}{n!}
\le C_0 C_1^n V_I(s)\tau_I^{n-2},\qquad n\ge2.
\tag{FC26}
\]

If tau=max_I tau_I, the remainder relative to the actual total
conditional variance V_m=sum_I V_I satisfies

\[
|\Gamma_m(tf;s)-\mathcal C_{m,N}(tf;s)|
\le C_N |t|^{N+1}V_m(f;s)\tau^{N-1},
\qquad |t|\tau\le c.
\tag{FC27}
\]

For N=2 this is a uniform relative quadratic-source expansion.
Its extra sqrt(log m) is absent from the absolute estimate (FC16);
the two bounds should be used according to which denominator matters.

## 8. A uniform conditional scalar central limit

Fix a nonzero real Schwartz test f. Let
R_m(f)=X_a(f)-M_m(f) and sigma_m(s)^2=V_m(f;s). Equation (FC24)
and the sampled L2 norm of f give, for all sufficiently small a,

\[
\sigma_m(s)^2\ge c_f b_a^2a^{-3},\qquad
\frac\tau{\sigma_m(s)}
\le C_f a^{3/2}m^{5/2}\sqrt{\log(2+m)}.
\tag{FC28}
\]

When m grows and ell tends to zero, the fraction of sites lying in
the interiors tends to one, so their sampled squared coefficients are
bounded below by a positive multiple of a^(-3) integral f^2.
Bounded m>=2 can instead be treated by its fixed positive interior
density; m=1 has no residual and is excluded here.

Conditional independence and (FC27) applied to the imaginary source
z=it/sigma_m(s) imply, uniformly over s and each fixed bounded t,

\[
\log E\left[
e^{itR_m(f)/\sigma_m(S_m)}\mid S_m=s\right]
=-t^2/2
+O\left(|t|^3a^{3/2}m^{5/2}\sqrt{\log(2+m)}\right).
\tag{FC29}
\]

The logarithm is the analytic branch from zero; the expansion
requires the displayed small parameter to tend to zero. In
particular, ell comparable to a^theta with theta>2/5 suffices.
The error is O_f(a^((5theta-2)/2)sqrt(log(1/a))).

For every bounded S_m-measurable observable A_a, and even under
any integrable retained weight F as in Section 5,

\[
\left|
E_{\mu^F}\left[A_a e^{itR_m(f)/\sigma_m(S_m)}\right]
-e^{-t^2/2}E_{\mu^F}A_a
\right|
\le C_{f,t}\|A_a\|_\infty
a^{3/2}m^{5/2}\sqrt{\log(2+m)}.
\tag{FC30}
\]

Thus this conditionally standardized scalar innovation is
asymptotically standard normal and independent of any supplied
limiting retained observable. Its normalization depends on the
record and on f. The result is not a linear white-noise field
construction, does not make the original retained field Gaussian,
and supplies no deterministic lower bound at pressure normalization.

## 9. What is preserved under a further exact integration

For nested grids m dividing M, let E_M denote conditioning on S_M.
The exact conditional cumulants obey total-cumulance identities.
The first two are

\[
M_M=E_M M_m,\qquad
V_M=E_M V_m+\operatorname{Var}(M_m\mid S_M).
\tag{FC31}
\]

The third is

\[
\kappa_3(X_a(f)\mid S_M)
=E_M\kappa_3(X_a(f)\mid S_m)
+\kappa_3(M_m\mid S_M)
+3\operatorname{Cov}(M_m,V_m\mid S_M).
\tag{FC32}
\]

These follow by differentiating the exact nested identity
exp(Gamma_M)=E[exp(Gamma_m)|S_M]. They show explicitly that
fluctuations of the retained predictor and of its quadratic term
produce further source coefficients. Simply averaging the fine
quadratic coefficient would miss the second term in (FC31).

The theorem can be applied directly at every chosen terminal grid,
with the same arbitrary terminal weight and local finite-cell
formula. It does not assert that repeated truncation of an unknown
effective interaction stays in a fixed small-potential class.
In particular, it gives no contraction of the exact retained
Dobrushin matrix, which the preceding note proved impossible.

The Bałaban-inspired gain is a local analytic source expansion with
a stated norm, a zero-free domain, explicit counterterms and a paid
remainder. The remaining critical zero-source interaction, its
nonlinear fluctuation lower bound, the fixed pure-power amplitude,
full-mesh uniqueness and special conformal covariance remain open.
