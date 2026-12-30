# Smooth pin-response densities and the spatial location of nonlinearity

Date: 2026-10-27 (America/Los_Angeles). Forward exploration from main
9935bd98d1aa26489af94be5e428729115ac0a9b. The complete unit ENTRY.md was
read. All measures below are the prescribed critical nearest-neighbor
Ising free state, or explicitly specified finite-source tilts of it.
The argument uses the existing arbitrary-source pressure estimate,
ordinary GKS/GHS and finite ferromagnetic monotonicity. It does not
adopt the signed covariance comparison used in collective-response.md,
and does not claim an independent review or literature novelty.

During this derivation, concurrent main
df84fb4f9a4c238aff8594eac0f2bca520cc3ebe published session 1's
[magnetic-localization-03.md](https://github.com/TheorySwampland/ising-model-cache/blob/df84fb4f9a4c238aff8594eac0f2bca520cc3ebe/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/magnetic-localization-03.md),
which was then read in full. That note proves per-pin domination for
variance-normalized Gaussian/Poisson sources and stronger normalized
Poisson mark Harnack and tail bounds without a defect floor. The
absolute pin-density conclusion here overlaps that localization
principle. The additional scope here is all fixed signed Schwartz
source profiles at the actual pressure normalization, unique smooth
partially smeared insertions with locally uniform convergence, and
the positive-test continuum conditional response without a signed
comparison adoption. The proofs below do not require the concurrent
note as an input.

## 1. Outcome: a diffuse response density, without a lower bound

Put
\[
b=b(a)=P^{-1}(a^3),\qquad
\delta_a=\frac{a^3}{b}=\frac{P(b)}b\longrightarrow0,\qquad
X_a(f)=b\sum_{i\in\mathbb Z^3}f(ai)\sigma_i .
\tag{PDN1}
\]
The vanishing of delta follows from critical magnetization continuity,
since P(b)/b<=M(b)->0. The normalization is exactly the existing
pressure normalization, not a new choice.

For every fixed real Schwartz source psi and tests f_1,...,f_n, the
single-pin cumulant satisfies
\[
\boxed{
\sup_i\left|
\kappa_{a,\psi}\bigl(\sigma_i,X_a(f_1),\ldots,X_a(f_n)\bigr)
\right|
\le C_{n,s,B}\delta_a\prod_{j=1}^n q_s(f_j),
}
\quad
q_s(f)=\sup_x(1+|x|)^s|f(x)|,\quad s>3.
\tag{PDN2}
\]
Here d mu_(a,psi)=exp(X_a(psi))d mu/E exp(X_a(psi)),
q_s(psi)<=B, and n is fixed. For n=0 the left side is the tilted
magnetization and the empty product is one. The constants are
independent of the pin location and small a.

Consequently the piecewise constant response
\[
J_{a,\psi}[f_1,\ldots,f_n](x)
=\frac b{a^3}
\kappa_{a,\psi}\bigl(\sigma_i,X_a(f_1),\ldots,X_a(f_n)\bigr),
\quad x\in a(i+[0,1)^3),
\tag{PDN3}
\]
is uniformly bounded. Along any moment-convergent pressure tangent
Phi it converges locally uniformly to a bounded smooth function
J_psi[f_1,...,f_n]. No extra subsequence is needed for a fixed source
and finite list of tests. Its exact distributional identification is
\[
\boxed{
\int g(x)J_\psi[f_1,\ldots,f_n](x)\,dx
=\kappa_{\Phi,\psi}
 \bigl(\Phi(g),\Phi(f_1),\ldots,\Phi(f_n)\bigr).
}
\tag{PDN4}
\]
For n=0, the right side means E_(Phi,psi) Phi(g). This is smoothness
after all but one insertion have been smeared. It is not a theorem
about unsmeared coincident-point products or the entire separated
Schwinger hierarchy.

Smoothness in the single marked location does not separate two or
more insertions. It does not exclude collision-supported contributions
to a full multipoint distribution by itself.

In particular, for psi>=0 define
\[
k_{a,\psi}(x)
=-\frac b{a^3}\kappa_\mu(\sigma_i,X_a(\psi),X_a(\psi),X_a(\psi)).
\tag{PDN5}
\]
These are nonnegative, uniformly bounded and uniformly Lipschitz on
lattice nodes. Along the tangent they converge locally uniformly to
a nonnegative smooth bounded function k_psi, with
\[
\boxed{
\int \psi(x)k_\psi(x)\,dx
=-\kappa_4(\Phi(\psi)).
}
\tag{PDN6}
\]

The positive pinned-third-cumulant budget from
[conditional-nonlinearity.md](conditional-nonlinearity.md) has this
same limiting density. It cannot concentrate on a set of vanishing
physical volume. In particular the contribution of deterministic
separator pins at spacing m is O(1/m), although the separator record
may still carry substantial information about the remaining spins.

These results locate a possible nonzero nonlinear response. They do
not prove that its total mass is positive, nor bring the positive
large-box budget in local-pressure-response.md to a fixed-support
source.

## 2. One marked spin costs delta_a in every fixed smooth-source moment

We use, for arbitrary summable real lattice sources,
\[
\log E_\mu\exp\Bigl(\sum_i h_i\sigma_i\Bigr)
\le\sum_iP(|h_i|),\qquad
\frac{P(tb)}{P(b)}\le\max(t,t^2),\quad t>=0,
\tag{PDN7}
\]
as proved and sourced in [source-growth.md](source-growth.md).
In particular, on a bounded q_s ball of profiles,
\[
\sup_{0<a<=a_0} E_\mu e^{X_a(g)}<\infty
\tag{PDN8}
\]
for nonnegative g bounded by C(1+|x|)^(-s). Absolute values of
Schwartz profiles are allowed here; differentiability is not needed
for the lattice source estimate.

For g>=0 with H=||g||_infinity>0, finite ferromagnetic field
monotonicity and its free-state limit give
\[
0\le E_{a,g}\sigma_i\le M(bH)
\le\frac{2P(bH)}{bH}
\le2\delta_a\max(1,H).
\tag{PDN9}
\]
The case g=0 has zero magnetization. Thus
\[
0\le E_\mu[\sigma_i e^{X_a(g)}]
\le C_g\delta_a
\tag{PDN10}
\]
uniformly in i and a.

Here is the useful coefficient argument, including signed profiles.
First truncate every source and work in a finite free box. At zero
field every spin correlation is nonnegative by GKS. The power-series
coefficients of
\[
E_\mu\left[
 \sigma_i\exp\Bigl(X_a(|\psi|)
       +\sum_{j=1}^n t_jX_a(u_j)\Bigr)\right],
\quad u_j>=0,
\tag{PDN11}
\]
are therefore nonnegative. Its coefficient of t_1...t_n is
E[sigma_i exp(X_a(|psi|)) product_j X_a(u_j)]. It is bounded by
the value of (PDN11) at all t_j=1.

Expanding the signed original profiles and taking absolute values
term by term is legitimate: each fixed-mesh source is a bounded
random variable, and the resulting absolute series converges. With
u_j=|f_j|/q_s(f_j), omitting zero tests, this gives
\[
\begin{aligned}
&\left|E_\mu\left[
 \sigma_i e^{X_a(\psi)}
 \prod_jX_a(f_j)\right]\right|\\
&\qquad\le
\prod_jq_s(f_j)\,
E_\mu\left[
 \sigma_i e^{X_a(|\psi|+\sum_j u_j)}\right]
\le C_{n,s,B}\delta_a\prod_jq_s(f_j).
\end{aligned}
\tag{PDN12}
\]
Pass finite free boxes and source truncations by bounded convergence
at fixed a. Jensen and spin flip give E exp(X_a(psi))>=1, so division
by the tilted normalizer preserves the bound.

Unmarked mixed moments have the same bound with delta_a removed.
For example they follow by the same coefficient argument without
sigma_i and (PDN8). In the finite partition formula for a cumulant,
exactly one factor contains sigma_i. Bounding that factor by
(PDN12), and the other factors by their unmarked bounds, proves
(PDN2).

The statement is uniform for psi in a bounded q_s ball and multilinear
in the tests. Differentiating the source along a real direction u
adds X_a(u) to the cumulant. Hence every fixed source derivative of
(PDN3) obeys the corresponding bound with one extra factor q_s(u).
All differentiations are first on bounded lattice sums; uniform
exponential moments justify subsequent limits. No mixed-sign
conditional covariance inequality is used.

## 3. The continuum insertion and its spatial smoothness

Suppose a_j->0 is a sequence on which the actual pressure fields have
the moment-convergent tangent Phi. Existing pressure exponential
bounds imply convergence of finite-source tilted mixed moments:
truncate e^(X_a(psi)) by its series, use uniform exponential moments
of positive envelopes to control the tail, and then use the supplied
mixed-moment convergence. In particular the tilted limit in (PDN4)
is the actual law proportional to exp(Phi(psi)).

Let g be compactly supported and smooth. Integrating (PDN3) over the
physical cells differs from sampling g(ai) by at most C a times a
fixed compact-support derivative norm of g. Thus
\[
\int g J_{a,\psi}[f_1,\ldots,f_n]
=
\kappa_{a,\psi}
 \bigl(X_a(g),X_a(f_1),\ldots,X_a(f_n)\bigr)+o(1).
\tag{PDN13}
\]
The same assertion for Schwartz g follows from its integrable tail.
The uniform L-infinity bound gives weak-star compactness; (PDN13)
identifies every accumulation point by the same functional (PDN4).
The density is therefore unique almost everywhere, and the entire
chosen mesh sequence converges weak-star for this tuple.

For clarity, the stronger spatial regularity has a direct lattice
proof. Write tau_v f(x)=f(x+v). Translation invariance of the
prescribed lattice state gives, at lattice nodes,
\[
J_{a,\psi}[f_1,\ldots,f_n](a(i+k))
=
J_{a,\tau_{ak}\psi}
 [\tau_{ak}f_1,\ldots,\tau_{ak}f_n](ai).
\tag{PDN14}
\]
For |ak|<=1, smoothness of the profiles, the multilinear bound
(PDN2), and the source derivative bound give
\[
|J_{a,\psi}[f](a(i+k))-J_{a,\psi}[f](ai)|
\le C_{\psi,f}|ak|.
\tag{PDN15}
\]
The bound is uniform over i. For n=0 only the source derivative is
present. For larger translations a chain of short lattice
translations gives the same local Lipschitz conclusion.

Interpolating nodal values by a standard piecewise multilinear
interpolation changes the cellwise function by at most C a and
gives a uniformly bounded Lipschitz family on compact sets.
Arzela--Ascoli and the already unique weak-star limit prove local
uniform convergence of the original cellwise functions.

The limiting density is in fact smooth. Continuous stationarity of
the pressure tangent follows from the finite-mesh translation
argument already proved in [pressure-tangent.md](pressure-tangent.md).
Differentiate the stationarity identity in which g, every f_j and
the source psi are translated together. The result, in the sense of
distributions, is
\[
\boxed{
\partial_\ell J_\psi[f_1,\ldots,f_n]
=
J_\psi[\partial_\ell\psi,f_1,\ldots,f_n]
+\sum_{j=1}^n
J_\psi[f_1,\ldots,\partial_\ell f_j,\ldots,f_n].
}
\tag{PDN16}
\]
The first term is the source derivative; it is absent when psi=0.
To verify the sign, the derivative hitting g in the stationarity
identity is -int g partial_ell J, after integration by parts.

Every term on the right is a bounded density by (PDN2)--(PDN4).
Repeating this argument gives bounded weak derivatives of every
order. Mollification, or elementary Sobolev embedding at successively
higher orders, supplies a unique smooth bounded representative with
bounded derivatives of every fixed order. This establishes the
regularity asserted in Section 1 without invoking a separated-point
hierarchy theorem.

The same argument applies to raw mixed moments with one marked spin,
using (PDN12). At zero source, for any fixed polynomial A in finitely
many smeared fields,
\[
\frac b{a^3}\bigl(E[A\mid\sigma_i=+]-EA\bigr)
=\frac b{a^3}E[\sigma_i A]
\tag{PDN17}
\]
has a bounded smooth limiting density in the pin location. The
unscaled conditional effect vanishes; its rescaled insertion can
remain nonzero.

## 4. The nonlinear pin measure is absolutely continuous

Fix psi>=0, put X=X_a(psi), v_a=E X^2 and c_{a,i}=E[X sigma_i].
The exact identity CN8 gives
\[
-\kappa_3(X\mid\sigma_i=+)
=
-\kappa_\mu(\sigma_i,X,X,X)-2c_{a,i}^3.
\tag{PDN18}
\]
The left side is nonnegative by ordinary GHS in the plus-pinned
ferromagnetic model. GKS gives E[X^3 sigma_i]>=0. Thus
\[
0\le-\kappa_3(X\mid\sigma_i=+)
\le-\kappa_\mu(\sigma_i,X,X,X)
\le3v_a c_{a,i}.
\tag{PDN19}
\]
The variance is uniformly bounded at pressure normalization and
c_(a,i)<=C_psi delta_a by (PDN2). In particular k_(a,psi) in (PDN5)
is nonnegative and uniformly bounded at every mesh.

For a set E of pin sites define the actual subbudget
\[
K_a^\psi(E)=
\sum_{i\in E}b\psi(ai)
  [-\kappa_3(X\mid\sigma_i=+)].
\tag{PDN20}
\]
Its complete, unconditional localization estimate is
\[
\boxed{
0\le K_a^\psi(E)
\le C_\psi a^3\sum_{i\in E}\psi(ai).
}
\tag{PDN21}
\]
The same bound holds for the total fourth-cumulant pin budget obtained
by omitting the subtraction in (PDN18).

For a density version, let psi_a(x)=psi(ai) on the cell at i and set
\[
k^{\rm pin}_{a,\psi}(x)
=\frac b{a^3}[-\kappa_3(X\mid\sigma_i=+)].
\]
Then
\[
0\le k_{a,\psi}(x)-k^{\rm pin}_{a,\psi}(x)
=2\frac b{a^3}c_{a,i}^3
\le C_\psi\delta_a^2.
\tag{PDN22}
\]
This is a uniform spatial bound on the regression density, stronger
in quantifier than its integrated vanishing. It is an o(1) bound in
the actual pressure normalizer, not a claimed fixed power of a.

Equations (PDN3)--(PDN6) and (PDN22) imply
\[
\psi_a k^{\rm pin}_{a,\psi}
\longrightarrow \psi k_\psi
\quad\hbox{locally uniformly and in }L^1(\mathbb R^3)
\tag{PDN23}
\]
along the chosen tangent sequence. The L1 passage uses the common
bound C psi_a and the integrable Schwartz tail. Integrating gives
(PDN6) and the existing CN identification, now with a unique smooth
spatial density.

Three consequences clarify the constructive target.

1. A set whose weighted physical lattice volume
   a^3 sum_(i in E_a) psi(ai) tends to zero carries vanishing budget.
   For compact sources, any fixed compact smooth surface with a
   thickness epsilon_a->0 has this property, with a bound
   O(epsilon_a+a). This statement concerns a deterministic set of
   pin locations, not an event-dependent choice inside the
   conditional spin law.

2. For Sigma_m={i: some coordinate of i is in m Z}, am<=1, the
   sparse-plane count used in separator-observables.md gives
   \[
   \boxed{K_a^\psi(\Sigma_m)\le C_\psi/m.}
   \tag{PDN24}
   \]
   At ell=am asymptotic to a^(1/3), this is O(a^(2/3)).
   Removing pins from the diagnostic is not the same action as
   deleting separator spins from the Gibbs measure.

3. If a tangent has -kappa_4(Phi(psi))>0, then psi k_psi is positive
   on a nonempty open set. Smoothness rules out an entirely singular
   spatial carrier. A supplied uniform lower bound on K_a(psi),
   together with the uniform nodal Lipschitz bound, also supplies a
   ball of a fixed positive physical radius on which a subsequential
   limiting budget density stays positive. The radius depends on
   that lower bound and the fixed source norms. No such positive
   lower bound is established here.

## 5. Finite-source response densities need only ordinary scalar GHS

Let psi>=0 and f,g>=0 be fixed Schwartz profiles. For t in [0,T] use
the actual tilt proportional to exp(t X_a(psi)). Define
\[
q_a(t,x;f,g)
=-\frac b{a^3}
\kappa_{a,t\psi}(\sigma_i,X_a(f),X_a(g)).
\tag{PDN25}
\]
Ordinary GHS gives q_a>=0. The estimates in Section 2 give uniform
bounds for q_a and all fixed t derivatives. In particular q_a(0)=0
by spin flip, q_a is odd under t->-t, and
\[
q_a(t,x;f,g)
=t\,k_a(x;\psi,f,g)+O(t^3),
\]
\[
k_a(x;\psi,f,g)
=-\frac b{a^3}
\kappa_\mu(\sigma_i,X_a(\psi),X_a(f),X_a(g))\ge0.
\tag{PDN26}
\]
The remainder is uniform in x, small a, and t in a fixed bounded
interval near zero. Positivity of k_a follows either from the
right derivative of q_a at zero or the polarized plus-pin GHS
identity.

Let m_i(t)=E_t sigma_i, v_i(t)=1-m_i(t)^2, and
c_i^f(t)=Cov_t(X_a(f),sigma_i). The exact binary conditional identity
from collective-response.md is algebraic even without its additional
signed comparison:
\[
\begin{aligned}
q_a(t,x;f,g)
={}&
\frac b{a^3}\frac{2m_i(t)}{v_i(t)}
    c_i^f(t)c_i^g(t)\\
&+\frac b{a^3}\frac{v_i(t)}2
 \left[\operatorname{Cov}_t(X_a(f),X_a(g)\mid\sigma_i=-)
      -\operatorname{Cov}_t(X_a(f),X_a(g)\mid\sigma_i=+)\right].
\end{aligned}
\tag{PDN27}
\]
For sufficiently small a, v_i>=1/2 uniformly on the stated t interval.
Equation (PDN2) bounds m_i and each c_i by C delta_a. Therefore
\[
0\le
\frac b{a^3}\frac{2m_i(t)}{v_i(t)}c_i^f(t)c_i^g(t)
\le C_{T,\psi,f,g}\delta_a^2.
\tag{PDN28}
\]
The second line of (PDN27) is not assigned a finite-mesh positive
sign here. Its negative part is at most the right side of (PDN28),
and it has the same nonnegative continuum limit as q_a.

Along a moment tangent the convergence of q_a to
\[
q_\psi(t,x;f,g)=-J_{t\psi}[f,g](x)
\]
is locally uniform jointly in (t,x). One proves this by the
uniform t-derivative bounds, the spatial Lipschitz bound, and the
unique weak-star identification at each t, first on a countable
dense set of strengths. The limit is smooth in x and t. It satisfies
\[
\boxed{
-\frac{d}{dt}
\operatorname{Cov}_{\Phi,t\psi}(\Phi(f),\Phi(g))
=\int\psi(x)q_\psi(t,x;f,g)\,dx,\qquad q_\psi>=0.
}
\tag{PDN29}
\]
All limits and integrals are controlled by C psi. For f=g=psi,
\[
q_\psi(t,x;\psi,\psi)=t k_\psi(x)+O(t^3).
\tag{PDN30}
\]
Thus the fourth-cumulant pin density is the initial slope of the
positive finite-source covariance response density.

This conclusion uses positive tests and scalar ordinary GHS. It is
not the positive-semidefinite statement for all signed pairs f,g in
collective-response.md, whose additional comparison remains named.
It shows that the scalar continuum conditional-response
interpretation can be paid without that stronger input.

## 6. One microscopic pin is invisible to fixed smooth probes

A complementary consequence separates the small effect of one pin
from the collective budget of many pins.

Fix a real source psi and a finite vector
V_a=(X_a(f_1),...,X_a(f_r)). The two actual conditional laws given
sigma_i=+ and sigma_i=- admit a monotone coupling of the entire spin
configuration. One finite-volume construction uses the same
heat-bath update sites and uniform random numbers for the two
ferromagnetic chains, with the pin held at its two signs. The
ordered state is preserved; a stationary subsequential coupling has
the desired finite Gibbs marginals. Passing finite free boxes gives
the stated infinite conditional marginals, since each pin event
has positive limiting probability. Fixed-a summable source tails
justify passage of the smeared costs.

For this coupling,
\[
|X_a(f_j)^+-X_a(f_j)^-|
\le X_a(|f_j|)^+-X_a(|f_j|)^-.
\]
The difference of the latter expectations is exactly
\[
\frac{2}{1-m_i^2}
\operatorname{Cov}_{a,\psi}(X_a(|f_j|),\sigma_i).
\tag{PDN31}
\]
The covariance is nonnegative by ferromagnetic association, including
for a signed external source. Its absolute size is O(delta_a) by
the one-pin moment estimate. Since 1-m_i^2>=1/2 for small a,
\[
\boxed{
W_1\!\left(\mathcal L_{a,\psi}(V_a\mid\sigma_i=+),
           \mathcal L_{a,\psi}(V_a\mid\sigma_i=-)\right)
\le C_{\psi,f_1,\ldots,f_r}\delta_a
}
\tag{PDN32}
\]
for the l1 cost on R^r, uniformly in i. The same bound holds between
either pin law and the unconditioned mixture, with no larger
constant.

If an independent centered Gaussian of covariance tau^2 I_r,
tau>0 fixed, is added to V_a, the corresponding total-variation
distance is at most
\[
\boxed{C_{\psi,f_1,\ldots,f_r}\delta_a/\tau.}
\tag{PDN33}
\]
Indeed, couple the two signal vectors as above. Gaussian translates
have TV at most their Euclidean displacement divided by a constant
times tau, capped at one; integrate this bound over the coupling.
This is a noise-smoothed observation statement. It does not assert
TV convergence of the unsmoothed discrete observations, which may
retain microscopic lattice information.

There is no conflict between (PDN32) and a finite nonzero nonlinear
budget. Each single-pin cumulant is O(delta_a), whereas there are
order a^(-3) pins with weight b, and b a^(-3) delta_a=1. The
collective response is precisely the density extracted in (PDN3).

## 7. What this pays, and what remains missing

The actual pressure-scale pin response has a bounded spatial density.
For any supplied moment tangent its smooth partially smeared
insertion is uniquely recovered; no additional pin-subsequence or
singular spatial carrier is needed. Positive scalar finite-source
response and its limiting conditional-covariance interpretation use
ordinary GHS. The contribution of a sparse deterministic separator
set to the nonlinear diagnostic vanishes at an explicit rate.

These statements do not control the zero-source information stored
in a separator record. A separator can predict many interior spins
even though pins located on the separator contribute negligibly to
this particular source-weighted budget. The complementary
source-sensitive conditional-information question is developed in
[separator-response.md](separator-response.md).

Most importantly, the lower bound is still absent. The new density
may be identically zero. Bounds here are for fixed Schwartz sources
and fixed source-strength intervals; their constants are not
asserted uniform when the physical support grows like the length
a M(b)/b in local-pressure-response.md. Consequently the established
large-box positive response cannot be transferred to a fixed
support by this note alone.

The original fixed-power normalizer, noncollapse, uniqueness and
special conformal covariance remain open.
