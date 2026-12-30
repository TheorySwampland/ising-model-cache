# A nonlinear heatbath observable quotient and growing local smoothing

Date: 2026-10-28 (America/Los_Angeles). Research snapshot:
`1f531937af2adc23b6327716f3c21a77b242da7f`.
The complete unit ENTRY and root guide were read. These are author
derivations, not an independent review, formal verification, or a
literature-priority claim.

## 1. Result and relation to the existing observable identities

Session 7's [fixed-hardening observables][FH], FH21--FH29, constructs
the exact one-site heatbath residual and proves that its critical field
vanishes. Its FH30--FH36 then shows that a particular higher odd Walsh
combination has a nonzero critical spin component. The earlier
[physical-score note][PS], PS7--PS8, already gives the exact one-site
source Ward identity and its first-order contact expansion. Those
identities are inputs and are not claimed as new here.

This note develops two additional consequences.

1. A whole normed family of local and quasilocal coefficient times
   heatbath residuals is negligible for **finite nonlinear source
   experiments**, with a direct symmetric-relative-entropy bound.
   The bound permits coefficients and support radii to grow with the
   observation scale. It does not merely compare zero-source second
   moments.
2. The actual stationary heatbath semigroup gives a source-independent
   smoothing kernel whose source error is proportional to
   `time times squared microscopic source norm`. Its conditional-mean
   observables therefore form a growing family of local representatives
   of the same possible critical field. This uses no critical relaxation
   or time-mixing estimate.

The quotient is a linear observable quotient, not an algebra quotient.
Multiplying a null observable by a spin can create a nonzero contact
term. Neither the quotient's dimension nor the critical projection of
an arbitrary odd local observable is identified. In particular there
is no strict spatial RG contraction O1 here.

## 2. A complete one-site specification and coefficient norm

First work on a finite spin set V with a strictly positive law mu.
Write

\[
 q_x=\mu(\sigma_x\mid\sigma_{\ne x}),\qquad
 \eta_x=\sigma_x-q_x,\qquad
 D_xF=\tfrac12(F(\sigma_x=1)-F(\sigma_x=-1)),
 \quad \delta_xF=\|D_xF\|_\infty .
 \tag{HO1}
\]

Assume there is a nonnegative matrix c, with zero diagonal, such that

\[
 \delta_xq_y\le c_{yx}\quad(x\ne y),\qquad
 \max\left\{\sup_y\sum_xc_{yx},\sup_x\sum_yc_{yx}\right\}
       \le C_q<\infty .
 \tag{HO2}
\]

There is **no** assumption that C_q is below one. For the original
nearest-neighbor Ising law, including arbitrary real fields and every
finite boundary prescription, one may take
`c_yx=beta 1_{x~y}` and C_q<=6 beta. For the complete soft-spin sign
specification, the existing FH24 argument gives

\[
 c_{yx}=J_{xy}{\bf1}_{\{x\sim y\}}
            +\sum_{S\ni x,y}\|\Psi_S\|_\infty .
 \tag{HO3}
\]

The full interaction is retained in this sum. The complete exponential
support norm bounds both row and column sums. Ferromagnetic
association of the perturbed sign law is unnecessary for what follows.

Let B_x be bounded functions **independent of sigma_x**, and put

\[
 M=\sup_x\|B_x\|_\infty,\qquad
 L_B=\max\left\{\sup_y\sum_{x\ne y}\delta_xB_y,
                    \sup_x\sum_{y\ne x}\delta_xB_y\right\},
 \qquad C_B=M(1+C_q)+2L_B.
 \tag{HO4}
\]

Define N_x=B_x eta_x and N_w=sum_x w_x N_x. An oscillation majorant
for this family is

\[
 A_{yx}=\begin{cases}
                 M,&x=y,\\
                 2\delta_xB_y+Mc_{yx},&x\ne y.
                \end{cases}
 \qquad \delta_xN_y\le A_{yx},\qquad
 \|A\|_{\rm row},\|A\|_{\rm col}\le C_B.
 \tag{HO5}
\]

Indeed |eta_y|<=2. The product oscillation inequality gives the
off-diagonal bound, while D_yN_y=B_y. The two row/column bounds
imply the l2 operator bound ||A||<=C_B by the elementary Schur test.
Both bounds are stated because an arbitrary nontranslation-invariant
coefficient family need not have equal row and column norms.

## 3. Exact conditional integration by parts under every finite tilt

For an arbitrary real function F on the finite state space, let
mu_F=e^F mu/mu(e^F). Its exact one-site mean is

\[
 q_x^F=\tanh\{\operatorname{arctanh}q_x+D_xF\}.
 \tag{HO6}
\]

Thus, with no locality or smallness assumption on F,

\[
 \mu_F(B_x\eta_x)=\mu_F[B_x(q_x^F-q_x)],\qquad
 |\mu_F(N_w)|\le M\sum_x|w_x|\delta_xF.
 \tag{HO7}
\]

The first equality conditions on all spins except x. The second uses
the 1-Lipschitz property of tanh and then the uniform coefficient
bound. HO7 extends PS7 from an original pair-law linear source to
arbitrary finite tilts of a complete specification. It does not assert
that such a tilted law remains ferromagnetic or has a small influence
matrix.

Let S be any real source function and define

\[
 a(S,w)=M\sum_x|w_x|\delta_xS,\qquad
 v(w)=MC_B\|w\|_2^2.
 \tag{HO8}
\]

Using F=S+tN_w in HO7 and HO5 gives

\[
 |\mu_{S+tN_w}(N_w)|\le a(S,w)+|t|v(w).
 \tag{HO9}
\]

Here the second term is bounded by
`M sum_x |w_x| sum_y |w_y| A_yx`, and the Schur bound pays it.
Integrating in t proves the finite nonlinear normalizer comparison

\[
 \boxed{
 |\log\mu e^{S+tN_w}-\log\mu e^S|
       \le |t|a(S,w)+\tfrac12t^2v(w).}
 \tag{HO10}
\]

In particular mu(N_w)=0, and at zero source

\[
 0\le\log\mu e^{tN_w}\le\tfrac12t^2MC_B\|w\|_2^2,
 \qquad \mu(N_w^2)\le MC_B\|w\|_2^2.
 \tag{HO11}
\]

This supplies every scalar sub-Gaussian moment bound for the complete
contact field. It requires no critical covariance or susceptibility
estimate. The spin correlations may have infinite susceptibility.

For P=mu_S and Q=mu_(S+tN_w), the exact symmetric relative entropy is

\[
 D_{\rm sym}(P,Q)
       =t\{\mu_{S+tN_w}(N_w)-\mu_S(N_w)\}.
\]

Apply HO9 at both endpoints to obtain

\[
 \boxed{
 D_{\rm sym}(\mu_S,\mu_{S+tN_w})
          \le2|t|a(S,w)+t^2v(w).}
 \tag{HO12}
\]

This is a comparison of two complete probability laws on the same
configuration space. Identity decoding works in both directions.
Each directed relative entropy is no larger than HO12, and Pinsker
gives TV at most the square root of half its right side. No entropy
triangle inequality is used.

For a local-observable source S_h=sum_y h_y O_y, suppose

\[
 L_O=\max\left\{\sup_y\sum_x\delta_xO_y,
                        \sup_x\sum_y\delta_xO_y\right\}<\infty.
\]

Then another Schur estimate gives

\[
 a(S_h,w)\le ML_O\|w\|_2\|h\|_2.
 \tag{HO13}
\]

The particularly relevant choice is w=h: replacing every O_x by
`O_x+t B_x eta_x` changes the log source partition function by at
most `(abs(t) M L_O+t^2 M C_B/2)||h||_2^2`, and the symmetric KL
by at most `(2 abs(t) M L_O+t^2 M C_B)||h||_2^2`.
These statements are uniform over every finite volume satisfying the
declared specification and coefficient bounds.

## 4. Infinite-volume and field-scale quotient

For the original infinite critical free state, q_x is the explicit
nearest-neighbor conditional mean. For the actual quartic sign law,
use its adopted complete quasilocal sign specification and HO3.
Start with finitely supported w and bounded local B. The identities
follow directly from the DLR conditional expectation, so no ambient
volume differentiation is needed. Quasilocal B follow by uniform
local approximation under HO4--HO5. Absolutely summable w and h
then follow by uniform convergence of their bounded source sums.

Use the source space already fixed in NF15 and QF,

\[
 \mathcal H=\{f:\langle z\rangle^4f\in H^2(\mathbb R^3)\},
 \qquad h_{a,x}=c_a f(ax),\qquad r_a=c_a^2a^{-3}.
 \tag{HO14}
\]

Its inherited sampling bound is
`sum_x |f(ax)|^2 <= C a^(-3)||f||_H^2`. Consequently, on every
fixed H source ball and for fixed coefficient norms,

\[
 \begin{aligned}
 |\log\mu e^{\sum h_{a,x}(O_x+tN_x)}
               -\log\mu e^{\sum h_{a,x}O_x}|&\le C_r r_a,\\
 D_{\rm sym}\left(
       \mu^{\sum h_{a,x}O_x},
       \mu^{\sum h_{a,x}(O_x+tN_x)}\right)&\le C_r r_a,\\
 \left\|c_a\sum_xN_x\delta_{ax}\right\|_{L^2(\mathcal H^*)}
                                                    &\le C\sqrt{r_a}.
 \end{aligned}
 \tag{HO15}
\]

For the last statement, point evaluation has norm
`||delta_z||_(H*) <= C <z>^(-4)`. HO11 bounds the covariance
operator of N on l2 by MC_B. Apply it to each coordinate of the
Hilbert-valued sum and sum an orthonormal basis; the trace is at most
`MC_B c_a^2 sum_x ||delta_(ax)||_(H*)^2 <= C MC_B r_a`.
This proves a full-field statement, not only separate scalar bounds.

At the trial fixed-power normalization, r_a=c^2 a^(3-2 Delta).
Thus the contact part vanishes for every Delta<3/2, without assuming
that the original fixed-power spin field is tight. At original pressure
normalization, the inherited bound b_a<=C a^(9/4) gives
r_a<=C a^(3/2). The source TV error in HO15 is then O_r(a^(3/4)).

For the zero-field spin-flip symmetric specifications used here, if
B_x is even under global sign reversal, N_x is odd. Therefore
HO15 defines a useful linear equivalence relation among odd local or
quasilocal observable densities: their difference may be a finite
sum of contact fields with the declared norms. If either field family
has a limiting law, the other has the same law under the same
normalization. The entire bounded source experiments are close as
well. Mixed-moment transfer additionally uses the baseline moment
bounds; those are already available for the original spin source,
and HO11 supplies all moments of the difference.

### Growing coefficient families

The proof keeps M, L_B, C_B, and L_O explicit. For mesh-dependent
families, it suffices that

\[
 r_a\{M_aL_{O,a}+M_aC_{B,a}\}\longrightarrow0.
 \tag{HO16}
\]

For example, take translation-covariant B_(a,x) supported in a radius
R_a cube about x, independent of sigma_x, and bounded by a fixed M.
Each half-oscillation is at most M, so
`L_(B,a)<=M(2R_a+1)^3`. With the original O_x=sigma_x and fixed
C_q, the sufficient condition is

\[
 r_a(1+R_a)^3\longrightarrow0.
 \tag{HO17}
\]

At pressure normalization, R_a=o(a^(-1/2)) is sufficient. This is
an actual growing-support class. It is not a uniform bound for all
bounded observables of arbitrarily large supports; their oscillation
budget is explicitly charged.

## 5. Spatial divergences and the multiplication obstruction

For a bounded local field A_x and a fixed coordinate direction e,
summation by parts gives

\[
 c_a\sum_xf(ax)(A_{x+e}-A_x)
        =c_a\sum_x[f(a(x-e))-f(ax)]A_x.
 \tag{HO18}
\]

For f in the source space HO14, the sampled first difference has
l1 norm at most `C a^(-2)||f||_H`; its centered second difference
has l1 norm at most `C a^(-1)||f||_H`. Here is a direct sampling
justification at the stated regularity. On a fixed cube containing
the two evaluation points, H2 embedding modulo constants bounds
their difference by the H1 and H2 derivative norms. Rescale the
cube to side a, sum cubes with bounded overlap, and use Cauchy--Schwarz
with the summable weight <ax>^(-4). The squared l2 first-difference
bound is `C(a^(-1)||grad f||_2^2+a||D^2 f||_2^2)`. For the centered
second difference, subtract an affine function before the same H2
embedding; its squared l2 bound is `C a||D^2 f||_2^2`. Weighted
derivatives satisfy the same estimates with the HO14 norm.

Consequently the corresponding full fields have deterministic H*
norm bounds

\[
 C\|A\|_\infty c_a a^{-2},\qquad
 C\|A\|_\infty c_a a^{-1},
 \tag{HO19}
\]

respectively. The first vanishes for trial Delta<1 and at pressure
normalization; the second vanishes for trial Delta<2. These are
spatial null directions in addition to the contact directions.
For a source perturbation R with ||R||_infty<=epsilon, log partition
functions differ by at most epsilon, and

\[
 D_{\rm sym}(\mu_S,\mu_{S+R})
       =\int_0^1\operatorname{Var}_{\mu_{S+tR}}(R)\,dt
       \le\epsilon^2.
 \tag{HO20}
\]

Thus their finite source experiments are also close. Finite sums of
the two types can be compared sequentially in log normalizer and TV;
no triangle inequality for KL is asserted.

**The null class is not an algebra ideal.** In the original Ising law,

\[
 \sigma_x\eta_x=1-\sigma_xq_x,
 \qquad \mu(\sigma_x\eta_x)=\mu(1-q_x^2)
                     \ge\operatorname{sech}^2(6\beta)>0.
 \tag{HO21}
\]

So multiplication by a bounded local spin turns a null contact field
into an observable with a nonzero constant component. Its uncentered
target-scaled positive smearing grows as a^(-Delta). More generally,
write an arbitrary coefficient C_x=C_x^(0)+sigma_x C_x^(1), with both
parts independent of sigma_x. Then the exact identity is

\[
 C_x\eta_x=(C_x^{(0)}-q_xC_x^{(1)})\eta_x
                         +C_x^{(1)}(1-q_x^2).
 \tag{HO22}
\]

The last term must be retained. This explains why removing a source
null field does not authorize deleting its products in an action or
in a nonlinear observable. In particular a formal gradient or
heatbath representation does not establish irrelevance of a squared
action density.

The specific higher odd Walsh combination in FH36 remains a useful
nonzero class: modulo the contact and second-difference terms above,
it equals `(1-L(beta_I)) sigma`, with the inherited proof that the
coefficient is nonzero. That calculation supplies one exact relation,
not a basis theorem for the quotient.

## 6. Constructive local conditional reductions and action/source pairs

Let E_x denote exact one-site conditional expectation. Every bounded
local observable F has

\[
 F-E_xF=\eta_xD_xF.
 \tag{HO23}
\]

The coefficient is independent of sigma_x. A finite sequence
`F_j=E_(x_j)F_(j-1)` therefore has the explicit telescoping expression
`F_0-F_n=sum_j eta_(x_j) D_(x_j)F_(j-1)`.
For the nearest-neighbor specification each F_j remains local;
||F_j||_infty<=||F_0||_infty and its support can only gain neighbors
of an updated site. Translation of this identity yields a finite
sum of HO15 contact families, with translated source weights where
needed. In particular every local heatbath-generator image

\[
 -\mathcal L F=\sum_x(F-E_xF)
                         =\sum_x\eta_xD_xF,
 \qquad \mathcal L=\sum_x(E_x-I),
 \tag{HO24}
\]

is a null observable after translation and field-scale smearing.
The sum is finite for local F. In the zero-field spin-flip symmetric
specification, if F is odd, the coefficients D_xF are even, so the
reduction stays in the odd sector.

This is a constructive collection of reductions with explicit support
costs. It is not a triangular elimination algorithm: updating one
neighbor can reintroduce dependence on a previously integrated spin.
No finite list of critical coordinates is obtained from HO23.

For completeness, retain the exact action/source identity behind PS7.
For bounded local v_x independent of sigma_x, consider the finite
action tangent F_v=sum_x v_x eta_x. Its mean is zero. Under the linear
magnetic source X_h=h.sigma,

\[
 \mu_h(F_v)=\mu_h\mathcal U_v(h),\qquad
 \mathcal U_v(h)=\sum_xv_x
        [\tanh(\operatorname{arctanh}q_x+h_x)-q_x].
 \tag{HO25}
\]

Thus the paired density/source tangent `(F_v,-U_v(h))` has exactly
zero first response of the log source partition function. At a
spin-flip symmetric specification, if v is odd, F_v is even and its
leading source density
`sum_x h_x v_x(1-q_x^2)` is odd; the source expansion remainder is
bounded by `sup_x||v_x||_infty ||h||_2^2`. This reproduces PS8 and
extends its specification scope through HO6. It does not say that
the density tangent F_v alone is invisible or has small Fisher norm.
An extensive microscopic Fisher residual can coexist with such an
action/source redundancy, and a thermal projection alone need not
produce a redundant pair.

For infinite systems, F_v denotes a response functional obtained from
finite sets. For a finitely supported h only its source sites occur
on the right of HO25, exactly as in PS. No infinite extensive random
variable or infinite exponential density is introduced.

## 7. Actual heatbath dynamics: a growing source-preserving smoothing

This section uses the exact nearest-neighbor critical Ising law mu.
In finite volume let P_t=exp(t L), with L as in HO24: each site has
rate one and is resampled from its exact conditional distribution.
The operator is self-adjoint in L2(mu), preserves mu, and its
Dirichlet form is

\[
 \mathcal E(F,G)=\langle F,-\mathcal LG\rangle_\mu
        =\sum_x\mu[\operatorname{Cov}_x(F,G)].
 \tag{HO26}
\]

These identities follow from E_x being an orthogonal conditional
expectation. Let sigma(0),sigma(t) be the stationary pair with kernel
P_t. For X_h=sum_x h_x sigma_x,

\[
 \mathcal E(X_h,X_h)=\sum_xh_x^2\mu(1-q_x^2)\le\|h\|_2^2,
\]
\[
 \boxed{
 \begin{aligned}
 \mu[(X_h(\sigma(t))-X_h(\sigma(0)))^2]&\le2t\|h\|_2^2,\\
 \|X_h-P_tX_h\|_2^2&\le t\|h\|_2^2.
 \end{aligned}}
 \tag{HO27}
\]

For the first line, stationarity and reversibility give
`2<X_h,(I-P_t)X_h>`, and the spectral inequality
`1-exp(-t lambda)<=t lambda` gives the bound. For the second use
`(1-exp(-t lambda))^2<=1-exp(-t lambda)`.
There is no spectral gap or relaxation-time premise.

Apply HO27 coordinatewise to the H* field coefficients from HO14.
The same stationary coupling, selected before the source, gives

\[
 \|\Phi_a(\sigma(t))-\Phi_a(\sigma(0))\|_{L^2(\mathcal H^*)}
                                  \le C\sqrt{t r_a},
\]
\[
 \left\|c_a\sum_x[\sigma_x-P_t\sigma_x]\delta_{ax}
                                    \right\|_{L^2(\mathcal H^*)}
                                  \le C\sqrt{t r_a}.
 \tag{HO28}
\]

### A direct relative-entropy estimate for the complete source experiment

Let pi_t be the stationary joint law of the two endpoints. Tilt it by
X_h(sigma(0)) or X_h(sigma(t)), obtaining P and Q respectively.
Their normalizers are the same, Z=mu(e^X). Reversibility gives

\[
 D_{\rm sym}(P,Q)=2 A_t(h),\qquad
 A_t(h)=\frac{\mu[e^X(X-P_tX)]}{Z}\ge0.
 \tag{HO29}
\]

Write `(I-P_t)X=int_0^t (-L)P_sX ds` and use Dirichlet-form
Cauchy--Schwarz. Spectral calculus gives
`E(P_sX,P_sX)<=E(X,X)`. If m=||h||_infty, direct two-state
conditioning gives

\[
 \mathcal E(e^X,e^X)
       \le e^{4m}\|h\|_2^2\,\mu e^{2X}.
\]

To check the last inequality, write X=R+h_x sigma_x. The conditional
variance of e^X is
`4p(1-p)e^(2R) sinh(h_x)^2`, at most
`h_x^2 e^(2 abs(h_x)) e^(2R)`. The conditional expectation of e^(2X)
is at least `e^(2R-2 abs(h_x))`. Sum the resulting bound over x.
Consequently

\[
 \boxed{
 A_t(h)\le t e^{2\|h\|_\infty}
          \frac{(\mu e^{2X_h})^{1/2}}{\mu e^{X_h}}
          \|h\|_2^2.}
 \tag{HO30}
\]

The second marginal of P is mu_h P_t, while that of Q is mu_h.
Data processing in both entropy orientations now yields

\[
 D_{\rm sym}(\mu_hP_t,\mu_h)\le2A_t(h).
 \tag{HO31}
\]

This is the same source-independent Markov kernel for every source.
By reversibility it also serves the reverse experiment; the two
zero-source priors are exactly the same actual critical law.
No microscopic density perturbation approximation is being made.

At original pressure normalization, NF9--NF16 give a uniform Gaussian
source envelope on bounded H balls. Jensen gives Z>=1, and the ratio
in HO30 is uniformly bounded on each such ball. Therefore

\[
 \boxed{
 \sup_{\|f\|_{\mathcal H}\le r}
      D_{\rm sym}(\mu_{h_a}P_{t(a)},\mu_{h_a})
                  \le C_r t(a)b_a^2a^{-3}.}
 \tag{HO32}
\]

Thus every `t(a)b_a^2 a^(-3)->0` is an admissible growing smoothing
time. The inherited pressure bound makes `t(a)=o(a^(-3/2))` a
sufficient explicit choice. At a fixed-power normalization HO27--HO28
remain unconditional, with `r_a=c^2 a^(3-2 Delta)`. The uniform source
version additionally requires a bounded original source envelope,
for example the bounded-variance consequence of tightness in QF34.
Under that premise `t(a)=o(a^(-(3-2 Delta)))` suffices.

### Nonlinear conditional-mean representatives

Let Y=P_tX, which is the magnetic source formed from the nonlinear
odd observables O_(t,x)=P_t sigma_x. Markov Jensen and stationarity
give `mu(e^Y)<=mu(e^X)`. The elementary entropy variational inequality
at the trial measure mu_X gives the reverse lower estimate
`log mu(e^Y)>=log mu(e^X)+mu_X(Y-X)`. Hence

\[
 \boxed{
 0\le\log\mu e^X-\log\mu e^{P_tX}\le A_t(h),\qquad
 D(\mu_X\Vert\mu_{P_tX})\le A_t(h).}
 \tag{HO33}
\]

Indeed the last entropy equals
`A_t(h)-[log mu(e^X)-log mu(e^(P_tX))]`. This is one explicitly
stated entropy orientation; no reverse-KL bound is inferred from it.
It already gives the symmetric TV distance and identity-kernel
comparison of the two source experiments. HO30 makes the log-MGF
and directed entropy errors O_r(t r_a), not merely O_r(sqrt(t r_a)).
All scalar moment envelopes for Y follow from Markov Jensen applied
to the original spin-source envelopes.

### Infinite-volume construction and physical locality

For the nearest-neighbor system, use rate-one Poisson clocks and
independent resampling uniforms. A possible influence from distance
at least R during time t requires a time-ordered nearest-neighbor
path with at least R clock events. There are at most 6^n paths of
length n from a specified site, and the ordered-event probability
is at most t^n/n!. Therefore the total exterior influence on
P_t sigma_x is bounded by a constant times

\[
 \sum_{n\ge R}\frac{(6t)^n}{n!}.
 \tag{HO34}
\]

For every fixed t this tends to zero as R grows, proving the local
finite-volume limit and the infinite dynamics. Its stationary law
is the actual Gibbs state because every one-site update preserves
that state. The spectral and entropy identities follow first for
finite-support sources and then by truncation; the displayed uniform
bounds pay the limits. No mixing of P_t as t tends to infinity is
used.

For R>=max(1,100t), the series in HO34 is at most C exp(-R).
One way to see this is the elementary bound
`sum_(n>=R)(6t)^n/n! <= exp(6t)(6e t/R)^R`, whose exponent is at
most `0.06 R+R log(6e/100)<-R`. Truncate the exterior spins of
P_t sigma_x and average the truncation with its sign-reversed copy.
This constructs a bounded **local odd** O_(t,R,x), with

\[
 \|O_{t,R,x}-P_t\sigma_x\|_\infty\le Ce^{-R}.
 \tag{HO35}
\]

Its source replacement costs at most `C c_a a^(-3)e^(-R)` on a
fixed H ball. The full H* norm has the same deterministic bound,
using `sum_x||delta_(ax)||_(H*)<=C a^(-3)`.

For example, take `t(a)=a^(-gamma)` with any fixed 0<gamma<1 and
`R(a)=ceil(100t(a))`. Then the physical dependence radius aR(a)
tends to zero. At pressure normalization, these explicit local odd
observables satisfy the same possible full-field limits as the
original spins, with L2 field error at most

\[
 C a^{3/4-\gamma/2}
       +C b_a a^{-3}e^{-R(a)},
 \tag{HO36}
\]

and source log-MGF/directed-KL error O_r(a^(3/2-gamma)), plus the
displayed exponentially small truncation cost. For the latter KL
comparison, use directly
`D(mu_X||mu_(P_tX+R))=D(mu_X||mu_(P_tX))`
`-mu_X(R)+log mu_(P_tX)(e^R)` and bound the last two terms by
`2||R||_infty`; no KL triangle inequality is needed.

These local densities can contain arbitrarily high odd spin degrees
as a grows small. Their critical field remains the original one.
The construction shows quantitatively why local nonlinear smoothing
is not automatically a reduction of the critical observable content.
It gives neither time-mixing nor a strict contraction after spatial
rescaling. The growing smoothing times are a family of representatives,
not a proof that the original critical field converges.

There is also exact consistency at arbitrary finite depth. For
nonnegative times t_1,...,t_n, set T=sum_j t_j and define the exact
conditional source map G_t(F)=log P_t(e^F). The semigroup identities are

\[
 P_{t_n}\cdots P_{t_1}=P_T,\qquad
 \mathcal G_{t_n}\circ\cdots\circ\mathcal G_{t_1}
                    =\mathcal G_T,\qquad
 \mu e^{\mathcal G_T(F)}=\mu e^F.
 \tag{HO37}
\]

Thus HO28, HO32, and HO33 depend on the total time T alone. The number
of stages may grow with a; no separate depth factor is introduced.
The exact transformed source has law mu_X P_T, while P_T X is its
conditional-mean representative with the paid HO33 error. This is a
closed and consistent action/source construction with the actual
invariant prior mu. The unchanged prior is precisely why it supplies
no comparison between different retained critical laws or meshes.

## 8. What remains for an actual critical projection

The new quotient is useful because it has a complete source-law
meaning and explicit norms, not only a formal equation of motion.
It provides a paid class of redundant observable changes for complete
specifications, and a concrete increasing-range smoothing family
inside the original critical law.

It does not establish that every bounded odd quasilocal density is
equivalent to a multiple of sigma. Even identifying the spin coefficient
of the fixed-g physical conditional amplitude mean still requires
control of its residual odd critical response. HO22 prevents treating
the quotient as closed under arbitrary products. HO25 prevents
confusing an action/source redundancy with small microscopic Fisher
information or with thermal calibration. HO32 preserves one actual
law's source experiment under temporal smoothing; it does not compare
that law at distinct physical meshes.

The next substantive issue is to construct a physical observable
projection with a controlled complement and prove its behavior under
the actual spatial action/source transformation. No finite-dimensional
projection, strict O1 margin, full-law uniqueness, or conformal-limit
theorem has been obtained in this note.

## Sources

- [FH] Session 7, [fixed-hardening-observables.md][FH] at the frozen
  research snapshot, FH21--FH36: simple heatbath null fields and the
  higher odd Walsh relation. Its fixed-strength white-noise theorem
  is not needed in the present proofs.
- [PS] [physical-score-transport.md][PS], PS7--PS8 and the following
  infinite-volume response discussion: the existing exact one-site
  source identity and action/source contact expansion.
- [NF] [nonlinear-fiber-comparison.md][NF], NF9--NF16: original
  pressure source envelopes, the source Hilbert space and sampling.
- [QF] [quantitative-full-law-coupling.md][QF], the weighted Hilbert
  construction and QF34: tightness implies bounded source variance
  for the declared physical fixed-power families. Only the original
  Ising side is needed for the conditional fixed-power source claim.

[FH]: https://github.com/TheorySwampland/ising-model-cache/blob/1f531937af2adc23b6327716f3c21a77b242da7f/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/fixed-hardening-observables.md
[PS]: physical-score-transport.md
[NF]: nonlinear-fiber-comparison.md
[QF]: quantitative-full-law-coupling.md
