# Retained decoder means carry the magnetic field and its sources

Date: 2026-10-28 (America/Los_Angeles). Session-5 batch 7, from
`main@9d328408537c028a3687382f527a8eb20de97dbd`, with own-unit
continuation `114837a7` as input. The complete ENTRY and root guide
were reread. This is a new forward derivation from the RC hierarchy,
not an independent review of its unchanged proofs. The manuscript
belongs to this unit's `work/` record.

## 1. Result and the weaker target

After the genuine code-to-code recodings of RC, replace the local
latent decoder and its Gaussian observation by the deterministic
mean of that decoder. The resulting scalar field is a function of
the retained correlated code prior. Its direct linear magnetic tilt
is a positive source law on those means. It requires no Gaussian
source translation and no emission normalizer in its definition.

This mean field has the same actual-variance-normalized macroscopic
law, fixed moments, and magnetic source responses as the original
spin field in the scale windows below. Two proofs give different
information:

* A generic terminal-decoder theorem compares its natural emission
  source with the direct mean source. It pays both the change in
  code prior and the conditionally tilted emission fluctuations.
* A sharper common-raw-record argument compares the current mean
  directly with the original spins. It uses the pointwise mean
  preservation of every recoding and does not pay RC's conditional
  kernel error epsilon. Field-law error is of order the square root
  of the initial conditional fluctuation budget; fixed smooth
  nonlinear responses have the smaller, linear order in that budget.

This is a weaker target than reconstructing each complete conditional
emission experiment. A scalar quantized conditional mean can be
stored directly much more cheaply. The full AE/RC decoder theorem is
therefore not needed merely to define a mean-only magnetic field.
The conclusion here identifies what remains after emissions are
removed from an already constructed genuine RC hierarchy.

The exact correlated mean prior remains uncontrolled as an
interaction. No locality, Gibbs property, reflection positivity,
or critical fixed point follows from discarding conditional
randomness. The normalization throughout is the actual `sqrt(V(R))`,
not the unresolved prescribed pure power.

## 2. Uniform initial centered conditional control

Partition the original lattice into `L_0`-cubes and retain their raw
inner boundaries `xi_i`. Let

\[
 X_{0,i}=M_{B_{L_0,i}}/s_{L_0},\qquad
 \bar m_{0,i}(\xi_i)=E[X_{0,i}\mid\xi_i],\qquad
 s_L^2=V(L).
 \tag{RM1}
\]

Conditioning on the raw boundary leaves the original ferromagnetic
Ising model on the block interior, with signed boundary fields. The
boundary part of the block magnetization is deterministic. DSS on
this original interior graph bounds each truncated covariance at
arbitrary real added fields by its zero-field free covariance.
Ferromagnetic volume monotonicity bounds the latter by the original
infinite-volume covariance. Summing over interior sites and dividing
by `V(L_0)` therefore gives, uniformly in the boundary and source,
a second source derivative at most one. Integrating twice yields

\[
 E\!\left[e^{u(X_{0,i}-\bar m_{0,i})}\mid\xi_i\right]
        \le e^{u^2/2},\qquad u\in\mathbb R.
 \tag{RM2}
\]

This use of arbitrary fields is on the original ferromagnetic
interior. It is not an assertion about a Gaussian posterior or a
recoded decoder. Given all retained raw boundaries, these original
centered block variables are independent.

## 3. Centered proxies through all current decoders

Write `p_(j,c)` for the RC latent decoder at level j, and set

`m_j(c)=E_(p_(j,c)) X`.

Before its final node rounding, each good RC recoding preserves the
mean and does not increase any real Laplace transform. Hence it
preserves any centered sub-Gaussian proxy of its input. The bad
branch keeps the input kernel exactly.

For the last node rounding, write the new variable as `U+D`, with
`|D|<=d_j`; U and D need not be independent. The centered bounded
variable `D-ED` has sub-Gaussian proxy `d_j^2` by the elementary
bounded-variable exponential estimate: under every exponential tilt
a variable in `[-d_j,d_j]` has variance at most `d_j^2`, and
integrating its centered log-mgf twice gives that bound. Hölder with conjugate
exponents, optimized over those exponents, shows

\[
 \sqrt{v(U+D)}\le\sqrt{v(U)}+d_j.
 \tag{RM3}
\]

Indeed the resulting proxy is the infimum of
`p v(U)+q d_j^2` over conjugate p,q, namely
`(sqrt(v(U))+d_j)^2`. This proves the claim without independence
of the rounding error.

Let `r=b^3`, `a_j=s_(L_(j-1))/s_(L_j)`, and
`nu_j=r a_j^2`, as in RC22. The children in the input decoder
are independent conditional on their code tuple, so every current
code, including every exceptional tuple, has a uniform proxy v_j
satisfying

\[
 \begin{split}
 E_{p_{j,c}}e^{u(X-m_j(c))}&\le e^{v_j u^2/2},\qquad u\in\mathbb R,\\
 \sqrt{v_0}&\le1+d_0,\qquad
 \sqrt{v_j}\le\sqrt{\nu_j v_{j-1}}+d_j.
 \end{split}
 \tag{RM4}
\]

Under inherited minimum noise `t_j=nu_j t_(j-1)`, division by
`sqrt(t_j)` gives

\[
 \boxed{\quad
 \frac{v_j}{t_j}
 \le\left(\frac1{\sqrt{t_0}}
                    +\sum_{k=0}^j\frac{d_k}{\sqrt{t_k}}\right)^2.
 \quad}
 \tag{RM5}
\]

For the RC schedule `d_k=W^(-3)`, `W=e+R+N_0`, and
`t_k>=t_0 r^(-k)`, the sum is at most
`C_b t_0^(-1/2) W^(-5/2)`, since `r^j<=N_0<=W`.
Thus `v_j/t_j<=t_0^(-1)(1+O(W^(-5/2)))^2`, uniformly through
all those recodings. The observation variance is not included in
v_j; v_j controls only the latent conditional fluctuations.

## 4. A generic terminal mean-source theorem

This section needs no Ising assumption. Let Gamma be any correlated
prior on finitely many records c. Given c, let latent variables
`U_i=m_i(c_i)+zeta_i` be independent, with each centered residual
having sub-Gaussian proxy v. Optionally observe
`Y_i=U_i+sqrt(t) Z_i` with independent centered Gaussians.

For a finite physical latent source h, define

\[
 \begin{split}
 k_i(h_i,c_i)&=\log E[e^{h_i\zeta_i}\mid c_i],\\
 D_h(c)&=\sum_i k_i(h_i,c_i),\qquad
 0\le D_h(c)\le A_h:=\tfrac12v\|h\|_2^2,\\
 \Gamma_h^{\rm mean}(dc)
  &=\frac{e^{h\cdot m(c)}}{Z_h^{\rm mean}}\Gamma(dc),\\
 \Gamma_h^{\rm em}(dc)
  &=\frac{e^{h\cdot m(c)+D_h(c)}}{Z_h^{\rm em}}\Gamma(dc).
 \end{split}
 \tag{RM6}
\]

The last prior is the true prior after tilting the emissions before
observation; the first is the direct linear tilt of the retained
means. In particular the source does change the record prior.

The partition functions and two prior divergences obey

\[
 \boxed{\begin{split}
 0&\le\log Z_h^{\rm em}-\log Z_h^{\rm mean}\le A_h,\\
 D(\Gamma_h^{\rm em}\Vert\Gamma_h^{\rm mean}),\quad
 D(\Gamma_h^{\rm mean}\Vert\Gamma_h^{\rm em})
       &\le A_h^2/8,\\
 \|\Gamma_h^{\rm em}-\Gamma_h^{\rm mean}\|_{\rm TV}
       &\le\min\{1,A_h/4\}.
 \end{split}}
 \tag{RM7}
\]

Here is the bound used also later. If one measure is tilted into
another by a potential V whose range has length omega, set
`K(s)=log E exp(sV)`. Under every interpolating tilt,
`K''(s)=Var_s(V)<=omega^2/4`. Integrating this second derivative
with weight s or `1-s` bounds each directed KL by `omega^2/8`.
Pinsker gives TV at most `omega/4`. Apply this with `V=D_h`,
whose range lies in `[0,A_h]`. This is a statement about the
priors; it does not identify the tilted emission kernels with
their zero-source kernels.

### Conditional fluctuations under the actual source

Zero-source sub-Gaussian control of a general decoder does not
give a uniform Hessian bound at all nonzero sources. The following
direct estimates suffice and do not make that inference.

For any coefficients w, conditional independence gives the
zero-source proxy `v||w||_2^2` for `R_w=sum_i w_i zeta_i`.
Conditional Hölder under the actual tilt gives

\[
 \begin{split}
 E_h[|R_w|^p\mid c]
 &\le\frac{(E[e^{2h\cdot\zeta}\mid c])^{1/2}
                 (E[|R_w|^{2p}\mid c])^{1/2}}
                {E[e^{h\cdot\zeta}\mid c]},\\
 \|R_w\|_{L^p(\text{natural source})}
 &\le C_p e^{v\|h\|_2^2/p}\sqrt v\,\|w\|_2.
 \end{split}
 \tag{RM8}
\]

The denominator is at least one, and the bound is uniform in c,
so it survives either source-dependent prior. Gaussian observation
noise adds at most `C_p sqrt(t)||w||_2`; the physical latent source
does not tilt that noise.

There is a useful smaller bound for the residual mean. For a
centered scalar cumulant function k with
`0<=k(u)<=v u^2/2`, convexity gives `|k'(u)|<=2v|u|`:
for u>0 use the chord from u to 2u, and for u<0 apply the same
argument to `k(-u)`. Hence

\[
 |E_h[R_w\mid c]|
       \le2v\sum_i|w_i h_i|
       \le2v\|w\|_2\|h\|_2.
 \tag{RM9}
\]

Equations RM7--RM9 pay for removing the entire natural emission
source experiment at the level of mean observables. In a physical
family where `v||h||^2` and `(v+t)||w||^2` vanish, the mean field
has the same bounded-Lipschitz laws. With uniform higher moments,
a second-order Taylor expansion gives the corresponding nonlinear
moment comparison; Section 7 gives the sharper original-model form.

## 5. Pointwise mean transport through the actual RC code hierarchy

Use the common initial raw-record space throughout, solely as a
proof coupling. The current prior is exactly the deterministic
pushforward `Gamma_j` specified in RC24. Mean preservation before
node rounding gives pointwise, for every input tuple D,

\[
 \begin{split}
 |m_0(C_{0,i})-\bar m_{0,i}(\xi_i)|&\le d_0,\\
 m_j(f_j(D))&=a_j\sum_{k=1}^r m_{j-1}(D_k)+e_j(D),
                     \qquad |e_j(D)|\le d_j.
 \end{split}
 \tag{RM10}
\]

The exceptional branch has `e_j=0`. These are deterministic
inequalities, not average consequences of conditional KL. They
also hold when distinct input tuples receive the same good code.

Let `A_(k:j)` be the product of the exact block-sum matrices from
level k to j, with `A_(j:j)=I`. For a final source h_j put
`h_k=A_(k:j)^T h_j`. Iteration of RM10 proves

\[
 \left|h_j\cdot m_j(C_j)
              -h_0\cdot\bar m_0(\xi)\right|
       \le E_j(h):=\sum_{k=0}^j d_k\|h_k\|_1.
 \tag{RM11}
\]

More generally, between two current levels k<j the analogous error
is `sum_(l=k+1)^j d_l||h_l||_1`. The zero-source code prior pushes
forward exactly. The direct mean source prior at level j and the
pushforward of the corresponding level-k direct mean source prior
therefore have partition-function log error at most this number,
both KL errors at most one half its square, and TV at most half
this number, by the bounded-potential argument in RM7.

Thus the mean readout approximately commutes with linear blocking
under a deterministic, fully paid source error. The RC next-code
map still uses the full child codes and decoders; RM10 does not
claim that its exact code map can be recovered from child means
alone. No new emissions are needed to read the mean field from
any already constructed current level.

## 6. A sharper comparison with the original source prior

The actual original step source at the final block scale is
`S=h_j dot X_j=h_0 dot X_0`. Conditional independence and RM2
give its raw-record conditional mass

\[
 E[e^S\mid\xi]
   =\exp\{h_0\cdot\bar m_0(\xi)+D_0(h_0,\xi)\},
 \qquad 0\le D_0(h_0,\xi)\le A_0(h):=\tfrac12\|h_0\|_2^2.
 \tag{RM12}
\]

The direct current mean source has weight
`exp(T)`, where `T=h_j dot m_j(C_j)`. RM11 shows that the
log-ratio of these two unnormalized raw-record weights lies in

\[
 [-E_j(h)-A_0(h),\ E_j(h)].
 \tag{RM13}
\]

Let `nu_h` be the raw-record prior under the actual original
source S, and `nu_h^M` the raw lift of the direct current mean
source. The latter pushes forward exactly to
`Gamma_(j,h)^(mean)`. With `Omega_h=2E_j(h)+A_0(h)`,

\[
 \boxed{\begin{split}
 |\log Z_h^{M}-\log Z_h^{\rm spin}|&\le E_j(h)+A_0(h),\\
 D(\nu_h\Vert\nu_h^M),\quad D(\nu_h^M\Vert\nu_h)
       &\le\Omega_h^2/8,\\
 \|\nu_h-\nu_h^M\|_{\rm TV}&\le\min\{1,\Omega_h/4\}.
 \end{split}}
 \tag{RM14}
\]

Projection gives the same bounds on every retained current record
or deterministic mean observable. Unlike the complete Gaussian
output comparison in RC30, RM14 contains no epsilon term. Mean
preservation is enough for this weaker target.

The coupling used below is source-dependent: draw raw records
under `nu_h^M`, then draw original interiors with their correct
conditional source h_0. Its raw prior differs from that of the
actual original source, but its conditional interior kernels agree.
Its two KL discrepancies from the actual sourced original joint
law are consequently exactly the prior discrepancies in RM14.
This auxiliary lift is only used to prove field comparisons. It
is not a claim of source-independent reconstruction. The latter,
stronger experiment statement is treated separately in
[mean-coordinate-sufficiency.md](mean-coordinate-sufficiency.md).

## 7. Macroscopic error budgets and nonlinear moment cancellation

Let the physical normalization be `s_R=sqrt(V(R))`, the terminal
block side be `L_J<=R`, and the initial side be L0. For a smooth
test profile f, optionally multiplied by a smooth cutoff chi_A,
define the retained mean field

\[
 \mathsf M_{R,J}(f)
 =\frac{s_{L_J}}{s_R}\sum_{z\in I_J}
        m_J(C_{J,z})\,\chi_A(c_{J,z}/R)f(c_{J,z}/R).
 \tag{RM15}
\]

Let `w_J(f)` be its coefficient vector and let `w_k(f)` be its
exact pullback. The corresponding original step spin field is
`w_0(f) dot X_0`. Introduce

\[
 \lambda_R=(R/L_0)^3\frac{V(L_0)}{V(R)},\qquad
 e_R=\sum_{k=0}^J N_kd_k.
 \tag{RM16}
\]

Schwartz decay on the terminal mesh and exact repetition under
pullback give, for one fixed Schwartz seminorm p_M,

\[
 \|w_0(f)\|_2\le C\sqrt{\lambda_R}\,p_M(f),\qquad
 \sum_{k=0}^Jd_k\|w_k(f)\|_1\le e_Rp_M(f).
 \tag{RM17}
\]

For the first inequality, each final sample is repeated on
`(L_J/L_0)^3` fine blocks, while the fine coefficient is
`s_(L0)/s_R`; the sampled squared Schwartz sum is at most
`C(R/L_J)^3 p_M(f)^2`. This also shows why the conditional
fluctuation budget is determined by the initial block side.
The second inequality uses `s_(L_k)<=s_R` and `N_k` coefficients.

Fix finitely many magnetic source profiles and a compact parameter
set. Their final step source h_J and pullback h_0 satisfy

\[
 \|h_0\|_2^2\le C_\Theta\lambda_R,
 \qquad E_J(h)\le C_\Theta e_R,
 \qquad \Omega_h\le C_\Theta(\lambda_R+e_R).
 \tag{RM18}
\]

Consider the auxiliary lift described after RM14. With
`zeta_i=X_(0,i)-mbar_(0,i)(xi_i)`, the discrepancy between the
original step spin pairing and the current mean pairing is

`sum_i w_(0,i)(f) zeta_i` minus a deterministic-in-xi rounding
error of absolute value at most `e_R p_M(f)`. The correct
conditional source is h0, so RM8--RM9, with v=1, prove uniformly
in the raw records

\[
 \begin{split}
 \|\text{spin step}(f)-\mathsf M_{R,J}(f)\|_{L^p(\rm auxiliary)}
       &\le C_{p,\Theta}(\sqrt{\lambda_R}+e_R)p_M(f),\\
 |E[\text{spin step}(f)-\mathsf M_{R,J}(f)\mid\xi]|
       &\le C_\Theta(\lambda_R+e_R)p_M(f).
 \end{split}
 \tag{RM19}
\]

The first line controls the fluctuation size. The second is
smaller because the source-induced residual mean is bounded by
`2||w_0(f)||_2||h_0||_2`; it is not estimated by its absolute
fluctuation size.

### Uniform moments of the retained mean field

Put `L_R(f)=w_0(f) dot mbar_0(xi)`. Conditional Jensen gives

`E exp(u L_R(f)) <= E exp(u spin step(f))`.

The latter has the original DSS Laplace bound. RM11 adds only
the deterministic error `|M_R(f)-L_R(f)|<=e_R p_M(f)`.
For a direct mean-source family, apply the same argument to the
combined profile `sum theta_a g_a+u f`. The source denominator
is bounded below by `exp(-C_Theta e_R)`, since the original
projected source has mean zero. It follows that, when e_R is
bounded,

\[
 E_{\Gamma^{\rm mean}_{J,\theta}}
       e^{u\mathsf M_{R,J}(f)}
 \le\exp\{C_\Theta+C_\Theta u^2p_M(f)^2
                                      +|u|e_Rp_M(f)\},
 \qquad
 \|\mathsf M_{R,J}(f)\|_{L^p}
       \le C_{p,\Theta}p_M(f).
 \tag{RM20}
\]

The bounds for the original step fields under the auxiliary lift
follow either from RM19 or from the bounded likelihood comparison
RM14 and the original sourced DSS bound. Thus all polynomial
moments used next are uniformly integrable under both laws.

### Fixed nonlinear expectations have the smaller linear error

Let F be a fixed C2 function of finitely many test pairings, with
F and its first two derivatives of polynomial growth. Conditional
Taylor expansion around the deterministic mean-field vector gives
a first-order term bounded by the second line of RM19. Conditional
second and higher residual moments from RM8 bound its quadratic
remainder by `C(lambda_R+e_R^2)`, multiplied by a fixed polynomial
of the mean vector. RM20 integrates that polynomial. Therefore
the auxiliary expectation error is `O(lambda_R+e_R)`.

The auxiliary and actual source priors have Hellinger distance at
most `Omega_h/sqrt(8)`, by RM14. Weighted Cauchy--Schwarz and the
uniform second moment of F give the same order for changing that
prior. Consequently

\[
 \boxed{\quad
 |E_{\Gamma^{\rm mean}_{J,\theta}}F(\mathsf M_{R,J})
      -E_{\mu_{h_0}}F(\text{original step field})|
       \le C_{F,\Theta}(\lambda_R+e_R).
 \quad}
 \tag{RM21}
\]

Every fixed mixed polynomial, moment, and cumulant is covered.
Evaluating these under a compact source family also controls
every fixed magnetic response order. The estimate uses conditional
mean cancellation and pays the actual source-induced mean; it
does not replace a source-tilted covariance by its zero-source
value in a general decoder.

## 8. Full distribution fields and smooth original sources

Choose a smooth cutoff chi_A equal to one on an increasing physical
region, with `A=A_R->infinity`. Let the finite fine window contain
the full preimage of its terminal blocks. As in NR14,

`N_0 <= C(1+A_R R/L_0)^3`.

The original/step-field seminorm estimate from FE contributes
`C L_J/R`, with the terminal mesh, not the initial mesh. Schwartz
cutoff tails contribute `C A_R^(-q)` for any fixed q after choosing
a sufficiently strong test seminorm. The same estimates apply to
the difference between the original smooth source and its step
source. Original DSS exponential budgets control the differences
of their normalized source likelihoods.

Apply RM19 and RM20 to Hermite test functions. First choose an
exponent s0 for which the squared weighted seminorm sum converges.
This gives uniform second moments and the field-difference bounds
in `H^(-s0)`. Then take `s>s0`; the Hermite embedding into
`H^(-s)` is compact. Uniform stronger-space second moments prove
tightness in the weaker space. Thus no assertion of infinite-
dimensional tightness is inferred from a single Hilbert moment
bound without compactness.

For the original full field
`Xi_R(f)=s_R^(-1) sum_x sigma_x f(x/R)` and a compact family of
finitely many original smooth magnetic sources, one obtains

\[
 \boxed{\begin{split}
 d_{\rm BL,H^{-s}}
    (\mathcal L_{\rm mean\ source}(\mathsf M_{R,J}),
                  \mathcal L_{\rm original\ source}(\Xi_R))
 &\le C_\Theta\left[\sqrt{\lambda_R}+e_R
                          +L_J/R+A_R^{-q}\right],\\
 |E_{\rm mean\ source}F(\mathsf M_{R,J})
                  -E_{\rm original\ source}F(\Xi_R)|
 &\le C_{F,\Theta}\left[\lambda_R+e_R
                          +L_J/R+A_R^{-q}\right]
 \end{split}}
 \tag{RM22}
\]

for every F in RM21. The constants depend on the fixed profiles
and source parameter set. The cutoff sources may be finitely many
Schwartz profiles; compactly supported profiles are a simpler case.

In particular,

\[
 \lambda_R\to0,\qquad e_R\to0,\qquad
 L_J/R\to0,\qquad A_R\to\infty
 \tag{RM23}
\]

give equivalence of all subsequential full-field laws and all fixed
mixed moments and magnetic responses. If the original or the mean
sequence has a full limit along all integers R at the actual
variance normalization, the other has the same limit. This proves
neither the existence nor uniqueness of that limit.

The estimate is independent of the emission error epsilon. The
actual RC construction still has its separately proved complete
kernel/source error, and that theorem is needed when the requested
object is the whole conditional emission experiment.

## 9. Relation to current emissions and an explicit growing-depth window

For the current level j, a physical coefficient vector satisfies
`||w_j(f)||_2^2<=C(R/L_j)^3 V(L_j)/V(R) p_M(f)^2`. The terminal
mean-source theorem therefore has conditional fluctuation budget

\[
 (v_j+t_j)(R/L_j)^3\frac{V(L_j)}{V(R)}
       =\left(1+\frac{v_j}{t_j}\right)\kappa_j,
 \qquad
 \kappa_j=t_j(R/L_j)^3\frac{V(L_j)}{V(R)}.
 \tag{RM24}
\]

Minimum-noise RG conserves kappa. RM5 bounds `v_j/t_j`, so
current emissions and Gaussian noise can be removed directly in
the original NR/RC field window. Their natural record source is
changed into the direct mean source with prior discrepancy of
order `v_j||h_j||_2^2`, as quantified in RM7. This generic route
is consistent with the sharper direct original comparison RM22.

For example choose the fully integer scales from RC39:

`L_0=floor(R^(2/3)/log R)`, `A_R=log R`,

and let `L_J=b^J L_0` be the largest such scale below `R/log R`.
With `d_j=W^(-3)` and `W=e+R+N_0`,

\[
 \lambda_R\le C/\log^2R,\qquad
 e_R\le C N_0W^{-3}=O(W^{-2}),\qquad
 J=\tfrac13\log_b R+O(1).
 \tag{RM25}
\]

The original variance bounds used here are
`V(L_0)<=C L_0^5` and `V(R)>=c R^(13/3)`.
The full-field and smooth-source moment errors in RM22 are
`O(1/log R)`. For the already stepped source and field, RM21 has
the sharper `O(1/log^2 R)` nonlinear expectation error. Choosing
the final mesh smaller can keep the smooth-profile error at that
smaller order; no such rate is claimed without paying `L_J/R`.

The retained mean variables are deterministic functions of the
current records. Their entropy is therefore bounded by the RC
current-record budget, `O(R log^8 R)` in this example. Under the
direct mean source the same order follows either from RM7 or
from RM14 and the actual-source record bounds; their likelihood
ratios are uniformly bounded. This is inherited information
bookkeeping, not a new entropy contraction or an optimality claim.

## 10. The direct scalar mean target and the remaining prior

For the mean-only target there is a simpler initial encoding. The
exact conditional normalized block mean lies in
`[-K_L,K_L]`, `K_L=L^3/s_L`. Rounding it to accuracy d uses a
source-independent scalar alphabet with

\[
 \log|\mathcal C_{\rm mean}|
       \le\log\left(2+\frac{2K_L}{d}\right).
 \tag{RM26}
\]

There is no exceptional record for this bounded mean target.
Subsequent averaging and rounding can be defined directly on
these scalar values. The same common-raw-record mean argument
applies whenever its deterministic rounding budget is paid.
It does not reconstruct the full conditional emission density,
its higher source experiments at fixed block scale, or the other
physical statistics retained by the full decoder.

Thus RM26 should not be presented as an improvement of AE at the
same target. Conversely, the full conditional-kernel code should
not be credited as necessary for the weaker mean-field conclusion.
The purpose of this note is to identify the law and source carried
by the current code prior after the genuine RC iterations, and to
state exactly which discarded fluctuations are asymptotically
irrelevant for magnetic fields.

All difficult spatial information can remain in the exact correlated
prior of these deterministic means. The code-to-mean map does not
make that prior finite-range or quasilocal. Its source is an ordinary
linear potential on a positive retained scalar law, rather than a
Gaussian source surrogate; its interaction is still the unresolved
object. The accompanying source-independent reconstruction result
is in [mean-coordinate-sufficiency.md](mean-coordinate-sufficiency.md),
and does not follow merely by asserting that zero-source fluctuations
are small.

## 11. Scalar-only coarsening and a terminal experiment corollary

There is a finite scalar hierarchy that uses only the initial actual
conditional means and scalar arithmetic. Let Q_d be a fixed odd
nearest-grid map with `|Q_d(x)-x|<=d`. Define

\[
 C_{0,i}^{\rm sc}=Q_{d_0}(\bar m_{0,i}(\xi_i)),\qquad
 C_{j,z}^{\rm sc}=Q_{d_j}\!\left(
          a_j\sum_{i\text{ child of }z}C_{j-1,i}^{\rm sc}\right).
 \tag{RM27}
\]

No decoder kernel, conditional emission distribution, Gaussian
sample, or interior-spin draw is used in this recursion. The
initial exact conditional means are functions of the raw fine
boundary skeleton. That skeleton includes internal fine-block
boundaries inside each terminal cube; the predictor is not being
identified with conditioning only on the outer terminal boundary.

Set `beta_0=d_0` and `beta_j=r a_j beta_(j-1)+d_j`. Since
`r a_j K_(L_(j-1))=K_(L_j)` and `r a_j<=sqrt(r)`,

\[
 |C_{j,z}^{\rm sc}|\le K_{L_j}+\beta_j,\qquad
 \beta_j\le C_b d_* r^{j/2}\quad(d_k\le d_*),\qquad
 \left|h_J\cdot C_J^{\rm sc}
             -h_0\cdot\bar m_0(\xi)\right|
       \le\sum_{k=0}^Jd_k\|h_k\|_1.
 \tag{RM28}
\]

Thus every intermediate rounding is paid. If only terminal rounding
is wanted, take exact averaging at the earlier levels and the error
reduces to `d_J||h_J||_1`. Alternatively, round the mean readout of
the already constructed RC terminal codes once more to a scalar
grid of mesh d. RM11 gives the same estimate with the additional
term `d||h_J||_1`. Its range is at most
`K_(L_J)+beta_J+d`. This alternative reads a mean from current RC
records and likewise makes no emission or interior draw.

For either terminal scalar statistic C, let

\[
 \Gamma=\mathcal L_\mu(C),\qquad
 \Gamma_{h_J}(dC)=Z_C(h_J)^{-1}e^{h_J\cdot C}\Gamma(dC),
 \qquad K(C,d\sigma)=\mu(d\sigma\mid C).
 \tag{RM29}
\]

The reconstruction kernel K is independent of the source. It is the
original zero-source conditional law given the entire terminal
scalar vector; it need not factor over blocks or be locally
samplable. The deterministic observation map and K are the two
comparison kernels for the source experiment.

The proof of MS13--MS15 in
[mean-coordinate-sufficiency.md](mean-coordinate-sufficiency.md)
uses only that C is a function of the raw skeleton and that its
source exponent differs from `h_0 dot mbar_0` by at most E. Hence
it applies to RM28, with

\[
 A=\tfrac12\|h_0\|_2^2,\qquad
 E=\sum_{k=0}^Jd_k\|h_k\|_1
       \quad\text{(plus a terminal readout rounding term, if used)}.
 \tag{RM30}
\]

It gives both code-source KL errors at most `(A+2E)^2/8`, and
both complete-spin reconstruction KL errors at most
`A+(A+2E)^2/8`. In particular

\[
 \|C_\#\mu_{h_0}-\Gamma_{h_J}\|_{\rm TV}
       \le(A+2E)/4,\qquad
 \|\mu_{h_0}-K\Gamma_{h_J}\|_{\rm TV}
       \le\sqrt{A/2+(A+2E)^2/16}.
 \tag{RM31}
\]

Here the original source is the terminal piecewise-constant source
`h_J dot X_J=h_0 dot X_0`. This use of the source-independent
reconstruction theorem is separate from the source-dependent
auxiliary lift used for the sharper moment comparison in Section 7.

For the explicit scales in RM25, choose the whole hierarchy's grid
error `d_k=W^(-3)`, where `W=e+R+N_0`, and retain terminal blocks
covering the cutoff `A_R=log R`. Then

`N_J=O(log^6 R)`, `N_0=O(R log^6 R)`, and `log W=O(log R)`.

For fixed compact families of normalized smooth profiles, the
pulled-back source satisfies `A=O(1/log^2 R)`, by RM17, while
`E<=C N_0W^(-3)=O(W^(-2))`. Original positive correlations give
`V(L)>=L^3`, hence `K_(L_J)<=L_J^(3/2)<=R^(3/2)`. The terminal
scalar grid therefore has polynomially many values in R per
block, and

\[
 \boxed{\begin{split}
 \log|\mathcal C_{\rm terminal}|
 &\le N_J\log\!\left(3+
          2\left\lceil\frac{K_{L_J}+\beta_J+W^{-3}}{W^{-3}}
                     \right\rceil\right)
        =O(\log^7R),\\
 \|C_\#\mu_{h_0}-\Gamma_{h_J}\|_{\rm TV}
        &=O(1/\log^2R),\\
 \|\mu_{h_0}-K\Gamma_{h_J}\|_{\rm TV}
        &=O(1/\log R).
 \end{split}}
 \tag{RM32}
\]

The first bound is worst-case log alphabet, not only expected
entropy, and makes no independence assumption about terminal
records. Passing from frozen terminal profiles to the original
smooth sources adds `O(L_J/R+A_R^(-q))=O(1/log R)` for `q>=1`,
by the original-source estimate in MS. Thus both directions of the
smooth physical source experiment have source-independent comparison
kernels with error `O(1/log R)` on these integer scales.

**Benchmark and interpretation.** The exact original terminal block
magnetization already has only `L_J^3+1` values. Storing those
magnetizations on the same `N_J=O(log^6R)` blocks also costs
`O(log^7R)` worst-case bits, and is exactly sufficient for every
piecewise-constant magnetic source on those blocks: its source
density is already a function of that statistic, so the original
conditional kernel reconstructs it exactly. Consequently RM32 is
not a new information limit, an optimality theorem, or a claim to
beat that exact-magnetization benchmark. Its distinct assertion is
that a deterministic predictor from the retained fine boundary
means, or from current RC means, suffices asymptotically without
drawing the block interiors. The correlated scalar prior and its
global reconstruction kernel still retain the unresolved original
spatial information.

## Sources and derivation record

* [iterated-analytic-recoding.md](iterated-analytic-recoding.md),
  RC2, RC7--RC17, RC23--RC26, and RC31--RC38: mean preservation
  before node rounding, bounded final displacement, the closed
  code prior, and current-record budgets.
* [gaussian-field-equivalence.md](gaussian-field-equivalence.md),
  FE8--FE14: original DSS signed-field control, actual-variance
  tiling, smooth source/step comparison, and the Hermite setup.
  RM2 applies that original-graph covariance bound to the finite
  interior with its signed fixed-boundary fields.
* [noise-adapted-source-renormalization.md](noise-adapted-source-renormalization.md),
  NR14--NR17 and NR23--NR32: growing windows, whole-space cutoffs,
  inherited Gaussian noise, and the conserved physical noise
  coefficient.
* [mean-coordinate-sufficiency.md](mean-coordinate-sufficiency.md):
  companion source-independent reconstruction of the full physical
  spin-source experiment and the original conditional-projection
  interpretation. The present proof's auxiliary lift is expressly
  source-dependent and is used only for the field comparison.

Publication synchronization also found session 9's
[growing contact replacement](https://github.com/TheorySwampland/ising-model-cache/blob/ee7b1254488cc5b0127ad6350232ca9352404b52/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/growing-contact-replacement.md),
GR11--GR21. Its general local-record projection, full distribution
comparison, and separately paid nonlinear-source range are credited.
The present special linear-block construction adds the deterministic
multiscale decoder-mean identities, rounding and source priors, and
complete-spin comparison kernels; it does not claim the general
conditional-projection mechanism as new. The companion
[nonlinear contact actions](https://github.com/TheorySwampland/ising-model-cache/blob/ee7b1254488cc5b0127ad6350232ca9352404b52/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/nonlinear-contact-actions.md),
NA18--NA24, retains a genuine even action at a larger contact strength.
Removing the emission fluctuations in the weak magnetic window here
is not permission to delete such a term from a finite action.

The uniform decoder proxy, bounded-potential prior estimates,
properly source-tilted residual bounds, deterministic hierarchy
identity, direct original comparison without epsilon, and the
different law/moment rates are proved above. No numerical example,
unchanged-proof audit, or unproved field-uniform Hessian estimate
for the recoded kernels is used.
