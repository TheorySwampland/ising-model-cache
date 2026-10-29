# Finite-volume certificates on a sparse schedule of Gaussian radii

Date: 2026-10-28, America/Los_Angeles. Eighth exploration batch,
starting at main 534333a2609094e7afb9df3a50a9d7817a4a6dd9.
The complete unit entry and root guide were reread. Other units
are read-only. These are author derivations, without independent
review or a literature-priority claim.

## 1. Result: replace the infinite correlation by finite partition sums

Retain the exact critical nearest-neighbor Ising free state and
the mixed Gaussian correlation of GC2:
\[
 M_R=\sum_xe^{-|x|^2/(2R^2)}\sigma_x,\qquad
 \mathcal R(R)=
 \frac{\mathbb E(M_RM_{2R})}
 {\sqrt{\mathbb EM_R^2\,\mathbb EM_{2R}^2}}.
 \tag{FG1}
\]
The previous GC theorem gives radial regular variation if and
only if this correlation has a full limit, and gives a fixed
radial amplitude if and only if its specified signed logarithmic
defect integral converges. Neither convergence is proved here.

We now construct a definite sequence \(\widehat{\mathcal R}_k\)
of correlations in finite free Ising boxes. Each box is selected
by a finite free/wired variance-gap test. Every test eventually
succeeds, by the published critical-state uniqueness theorem.
No convergence rate for the ordinary plus-boundary mean is assumed.

The sampling radii and weights are
\[
 t_k=\sqrt{k},\qquad
 d_k=\sqrt{k+1}-\sqrt{k},\qquad
 s_k=(t_k+t_{k+1})/2,\qquad
 R_k=e^{s_k},\qquad k\ge0.
 \tag{FG2}
\]
The finite observables satisfy
\[
 \boxed{
 |\log\widehat{\mathcal R}_k-\log\mathcal R(R_k)|
 \le 2\epsilon_k,\qquad
 \epsilon_k=\frac1{100(k+1)^2}.}
 \tag{FG3}
\]
Consequently:

* Convergence of the single finite sequence
  \(\widehat{\mathcal R}_k\) is equivalent to regular variation
  of the original Euclidean two-point mass \(C(R)\).
* For every prospective \(\rho\in[3/2,2]\),
  \[
   \boxed{
   \frac{C(R)}{R^\rho}\longrightarrow A\in(0,\infty)
   \quad\Longleftrightarrow\quad
   \sum_{k=0}^\infty d_k
   \log\frac{\widehat{\mathcal R}_k}
                 {(4/5)^{(3-\rho)/2}}
   \text{ converges to a finite real number}.}
   \tag{FG4}
  \]

The series is signed. Its convergence is still an intrinsic
research target, not a consequence of the finite replacements.
There are only \(O((\log R)^2)\) sampled radii up to physical
radius \(R\). This counts radii, not the cost of evaluating
their partition sums or the sizes of the ambient boxes.

More precisely, with
\[
 e_\rho(t)=\log
   \frac{\mathcal R(e^t)}{(4/5)^{(3-\rho)/2}},
 \tag{FG5}
\]
the total replacement and quadrature error on any late interval is
\[
 \boxed{
 \left|
 \int_{t_K}^{t_{M+1}}e_\rho(t)\,dt
 -\sum_{k=K}^M d_k
   \log\frac{\widehat{\mathcal R}_k}
                 {(4/5)^{(3-\rho)/2}}
 \right|\le\frac{C}{\sqrt K},
 \quad M\ge K\ge1.}
 \tag{FG6}
\]
The bound is independent of the upper endpoint and of the
candidate exponent. It pays the representation change while
leaving the actual signed scale drift intact.

## 2. A uniform second derivative in logarithmic radius

Put
\[
 F(R)=\sum_zG(z)e^{-|z|^2/(4R^2)},\qquad
 g(t)=\log F(e^t),\qquad G(z)=\mathbb E\sigma_0\sigma_z.
 \tag{FG7}
\]
The established GP spatial/Fourier inequalities and RM24 give,
for the positive heat posterior
\[
 \pi_R(z)=G(z)e^{-U_R(z)}/F(R),\qquad
 U_R(z)=|z|^2/(4R^2),
 \tag{FG8}
\]
the exact bounds
\[
 0\le g'(t)\le3,\qquad
 E_{\pi_R}e^{\theta U_R}\le(1-\theta)^{-3/2}
 \quad(0<\theta<1).
 \tag{FG9}
\]
In particular every fixed posterior moment is uniformly bounded.
Differentiating the absolutely convergent heat sums gives
\[
 g'(t)=2E_{\pi_{e^t}}U,\qquad
 g''(t)=4\operatorname{Var}_{\pi_{e^t}}U
                          -4E_{\pi_{e^t}}U.
 \tag{FG10}
\]
Thus \(\sup_t|g''(t)|<\infty\), with no exponent or amplitude
assumption.

GC12 retains the exact lattice correction:
\[
 \log\mathcal R(e^t)
 =\frac32\log(4/5)+
 g(t+\alpha)-\tfrac12g(t)-\tfrac12g(t+\beta)+\zeta(t),
 \quad
 \alpha=\tfrac12\log(5/2),\quad\beta=\log2.
 \tag{FG11}
\]
Its correction also has uniformly bounded first two derivatives
on \(t\ge0\). Here is the needed additional estimate rather than
an inference from its small value alone.

The Poisson error in the mixed inner Gaussian is
\[
 E_{r,R}(z)=\sum_{m\ne0}
 e^{-c_rR^2|m|^2}e^{2\pi i m\cdot z/(1+r^2)},
 \qquad c_r=\frac{2\pi^2r^2}{1+r^2},\quad r=1,2.
 \tag{FG12}
\]
The phase is independent of \(R\). Differentiating with respect
to \(\log R\) at most twice inserts a polynomial of degree at
most two in \(R^2|m|^2\). Absolute summation therefore gives
\[
 \sup_z|\partial_{\log R}^j E_{r,R}(z)|
 \le C_j e^{-c_rR^2/2},
 \quad R\ge1,\quad j=0,1,2.
 \tag{FG13}
\]
The relative mixed error is its average against
\(\pi_{\sqrt{(1+r^2)/2}\,R}\).
One posterior derivative inserts
\(2(U-EU)\); two insert a polynomial in \(U\) of degree
at most two, with uniformly bounded coefficients.
Equation (FG9) bounds all the resulting absolute moments.
Thus the relative errors and their first two log derivatives
obey the same type of exponential bound. Taking the logarithms
in the correlation ratio is harmless because all three
relative errors have absolute value less than \(1/100\)
for \(R\ge1\), by GC9.
It follows that
\[
 \boxed{
 \sup_{t\ge0}\left|
 \frac{d^2}{dt^2}\log\mathcal R(e^t)\right|\le C_2.}
 \tag{FG14}
\]
This is an actual smoothness estimate for the infinite critical
correlation observable. It is not a Cauchy estimate at distant
scales.

We also retain the first-order comparison GC25:
\[
 |\log\mathcal R(R)-\log\mathcal R(S)|
 \le6|\log(R/S)|+Ce^{-\pi^2\min(R,S)^2}.
 \tag{FG15}
\]
Finally, for \(R\ge1\),
\[
                         \mathcal R(R)\ge1/5.
 \tag{FG16}
\]
Indeed the main factor in GC12 is at least
\((4/5)^{3/2}/\sqrt8=(2/5)^{3/2}>1/4\).
The numerator and denominator corrections change this by a
factor at least \(99/101\), which still exceeds \(1/5\).

## 3. Truncate the physical Gaussian probes at a controlled relative cost

Fix any \(R\ge1\), \(L>0\), and \(r=1,2\). Let
\[
 f_r(x)=e^{-|x|^2/(2r^2R^2)},\qquad
 f_r^L(x)=f_r(x)\mathbf1_{\{|x|_\infty\le LR\}},
 \quad X_r^L=\sum_x f_r^L(x)\sigma_x.
 \tag{FG17}
\]
The cutoff is literal on the original lattice. Outside it,
\[
 f_r(x)\le e^{-L^2/(4r^2)}f_{\sqrt2r}(x).
 \tag{FG18}
\]
All coefficients and correlations are nonnegative. Consequently
\[
 \|M_{rR}-X_r^L\|_2
 \le e^{-L^2/(4r^2)}\sqrt{V_{\sqrt2rR}}
 \le3e^{-L^2/(4r^2)}\sqrt{V_{rR}}.
 \tag{FG19}
\]
For the second inequality, GC11 and
\(F(\sqrt2u)/F(u)\le2^{3/2}\) give
\(V_{\sqrt2u}/V_u\le9\) for \(u\ge1\).
This tail comparison requires neither an infrared lower bound
nor a positive pressure variance.

Write \(\mathcal R^L(R)\) for the correlation of the two
truncated probes in the infinite critical state. If
\(t_L=3e^{-L^2/16}\), the two normalized \(L^2\) vectors
change by at most \(2t_L\) each. Therefore
\[
 |\mathcal R^L(R)-\mathcal R(R)|\le4t_L.
 \tag{FG20}
\]
If \(t_L\le1/40\), both correlations are at least \(1/10\)
by (FG16), and the mean-value theorem gives
\[
 |\log\mathcal R^L(R)-\log\mathcal R(R)|
 \le40t_L=120e^{-L^2/16}.
 \tag{FG21}
\]
In the schedule (FG2), take
\[
 L_k=4\sqrt{\log(120/\epsilon_k)},\qquad
 f_{r,k}=f_r^{L_k}\ \text{at }R=R_k .
 \tag{FG22}
\]
Then (FG21) is at most \(\epsilon_k\).
The source support has radius \(R_kL_k=O(R_k\sqrt{\log(k+2)})\).

## 4. One finite variance-gap test selects the ambient box

For a finite box \(\Lambda_N\) containing the source support,
let \(\mu_N^-\) be its zero-field free Ising law.
Let \(\mu_N^{\mathrm w}\) be the zero-field free-ghost law:
all nearest-neighbor bonds crossing the boundary terminate
at one additional ghost spin, with their original coupling
multiplicities, and the ghost is not fixed.
Conditioning this spin to be plus gives the ordinary plus
boundary law. Thus its even moments are the ordinary plus
**uncentered** moments. They are not plus-state connected
covariances.

The standard FK ordering gives, for source sites \(x,y\),
\[
 E_{\mu_N^-}\sigma_x\sigma_y
 \le G(x-y)
 \le E_{\mu_N^{\mathrm w}}\sigma_x\sigma_y.
 \tag{FG23}
\]
All three zero-field/symmetrized spin laws have mean zero.
The upper comparison is the wired connection probability;
it retains the event that both sites connect through the ghost.
This is the already-used physical free/wired comparison of
session 10, not a new boundary-order theorem.

At the fixed \(k\), define the finite positive source
\(w_k=f_{1,k}+f_{2,k}\). The finite numbers needed are
\[
 \begin{split}
 A_{k,N}&=E_{\mu_N^-}X_{1,k}^2,&
 B_{k,N}&=E_{\mu_N^-}X_{2,k}^2,&
 C_{k,N}&=E_{\mu_N^-}(X_{1,k}X_{2,k}),\\
 \Delta_{k,N}
 &=E_{\mu_N^{\mathrm w}}X_{w_k}^2
                         -E_{\mu_N^-}X_{w_k}^2.
 \end{split}
 \tag{FG24}
\]
Here \(B_{k,N}\) is just a probe variance, not a bubble or
a Binder parameter. Each number is a finite partition-sum
expectation at the declared critical coupling.

Start with any integer \(N_0\) exceeding twice the source
radius, and test \(N=N_0,2N_0,4N_0,\ldots\).
Let \(N_k\) be the first radius for which
\[
                      \Delta_{k,N_k}<\epsilon_k A_{k,N_k}.
 \tag{FG25}
\]
This stopping rule terminates for every \(k\). The published
critical magnetization-continuity theorem gives equality of
the infinite plus and free states. On the fixed finite support,
both endpoint two-point functions in (FG23) therefore converge
to \(G\). It follows that \(\Delta_{k,N}\to0\), while
\(A_{k,N}\) has a strictly positive limit (and a positive
diagonal lower bound). No uniform rate in the growing \(k\)
has been inferred from this fixed-support argument.

Set
\[
             \widehat{\mathcal R}_k
             =\frac{C_{k,N_k}}{\sqrt{A_{k,N_k}B_{k,N_k}}}.
 \tag{FG26}
\]
All three moment increments from the free law to the infinite
law are nonnegative and at most \(\Delta_{k,N_k}\), by (FG23)
and the positive envelope. Also \(f_{2,k}\ge f_{1,k}\), so
\[
              B_{k,N_k}\ge A_{k,N_k}>0,\qquad
              C_{k,N_k}\ge A_{k,N_k}.
 \tag{FG27}
\]
The relative increase of each of the three moments is at
most \(\epsilon_k\). Their logarithmic increases lie in
\([0,\log(1+\epsilon_k)]\). Subtracting half the two variance
increments from the covariance increment gives
\[
 |\log\mathcal R^{L_k}(R_k)
                  -\log\widehat{\mathcal R}_k|
 \le\log(1+\epsilon_k)\le\epsilon_k.
 \tag{FG28}
\]
Together with (FG21), this proves (FG3).

The same gap is usable for a joint bounded-source experiment
through the already established envelope-weighted FK color
coupling, FC2--FC16. The present correlation estimate only
needs the entrywise positive moment comparison and is linear
in the relative gap. No new coupling construction is claimed.

The rule defines a finite observable sequence at the stipulated
exact coupling. It does not assert that the required box sizes
are polynomial, that these partition sums have been evaluated,
or that an independent numerical enclosure of \(\beta_c\) has
been supplied. Certified finite calculations would need to
enclose their coupling and arithmetic errors as well.

## 5. Sparse logarithmic sampling pays the full signed quadrature cost

On the interval \([t_k,t_{k+1}]\), the midpoint rule and (FG14)
give
\[
 \left|\int_{t_k}^{t_{k+1}}e_\rho(t)\,dt
                         -d_k e_\rho(s_k)\right|
 \le C_2d_k^3/24.
 \tag{FG29}
\]
Subtracting a constant for the prospective exponent does
not change the second derivative. Also
\[
 d_k=\frac1{\sqrt{k+1}+\sqrt{k}},\qquad
 \sum_{k=K}^\infty d_k^3\le CK^{-1/2},\qquad K\ge1.
 \tag{FG30}
\]
The finite-volume and source-tail errors contribute at most
\[
 \sum_{k=K}^\infty 2d_k\epsilon_k
 \le CK^{-3/2}.
 \tag{FG31}
\]
Summing proves (FG6). The initial interval \(k=0\) has a
finite error and does not affect convergence.

Since the logarithmic mesh gaps tend to zero, (FG15) and
(FG3) also show
\[
 \widehat{\mathcal R}_k\to r_*
 \quad\Longleftrightarrow\quad
 \mathcal R(R)\to r_*
 \quad(R\to\infty\text{ through all real radii}).
 \tag{FG32}
\]
Thus the prior GC criterion proves the regular-variation
statement in Section 1. Equation (FG6) gives the Cauchy
equivalence between the signed series and the original
logarithmic integral; GC4 then proves (FG4).

A fixed-ratio grid would not have vanishing logarithmic
gaps or a summable midpoint error on the basis of (FG14).
The choice \(t_k=\sqrt{k}\) pays both issues explicitly.
No scale phase is silently omitted.

## 6. Relation to pressure normalization and remaining work

If the finite sequence converges, its limit chooses
\[
 \rho=3-\frac{2\log r_*}{\log(4/5)}\in[3/2,2].
 \tag{FG33}
\]
This selects the original radial index, provided the
unproved convergence is established. A positive finite
limit of the radius-one pressure-normalized variance
is still needed to obtain V3 and \(q=(3+\rho)/2\).
Convergence of the signed finite series is still needed
for a fixed amplitude. The extra finite-volume effort
does not prove either intrinsic convergence.

The construction supplies one explicit family of finite
physical experiments whose scale drift is the target.
Both source truncation and boundary replacement can
have summable logarithmic error without an assumed
boundary decay rate. The comparison neither substitutes
a tractable modified model nor proves that a selected
small box already captures the infinite critical source.
It does not establish angular covariance, non-Gaussianity,
higher-moment uniqueness, or the full conformal limit.

## 7. Sources and attribution

* [gaussian-correlation-rigidity.md](gaussian-correlation-rigidity.md),
  blob 0a8acf310b5c7a48e19fa2fb59216a90ee086ca8:
  GC9--GC14 and GC25 provide the exact mixed convolution,
  retained lattice error and first-order logarithmic
  comparison; GC3--GC4 are the inherited radial-index and
  amplitude criteria. The additional derivative control,
  finite source/volume certificate and sparse quadrature
  are derived above.
* [radial-mass-normalization.md](radial-mass-normalization.md),
  blob 88b4451700687dc760121d75b32420b3dc9a0218,
  RM23--RM24: uniform positive heat-posterior exponential
  moments. The underlying spatial/Fourier proof is GP3--GP8
  of [gaussian-variance-phase.md](gaussian-variance-phase.md).
* Session 10,
  [free-volume-source-coupling.md](../../critical-3d-ising-conformal-limit-phase-2-session-10/work/free-volume-source-coupling.md),
  blob 68b3b60be59237a308a2e45980e67e334c6d8c21:
  its finite physical free/wired variance-gap interface
  and FC2--FC16 retain their attribution to session 1's
  envelope-weighted color coupling. The coupling itself
  is not rediscovered here.
* Aizenman--Duminil-Copin--Sidoravicius,
  [Random Currents and Continuity of Ising Model's Spontaneous Magnetization](https://arxiv.org/abs/1311.1937),
  establishes the critical magnetization continuity for
  the nearest-neighbor model in dimension three.
  The resulting equality of plus/free states pays only
  termination at each fixed finite source support.
  No quantitative boundary rate is taken from that theorem.

The original model, exact critical coupling, all-real-scale
quantifiers, and distinction between radial covariance and
the full field problem are unchanged.

## Ninth-batch continuation

[Finite Gaussian exponent windows](gaussian-window-rigidity.md)
uses these same finite source/volume certificates to bound the
running heat exponent on a central logarithmic radius interval.
An explicit binomial/rotation-net estimate quantifies the
single-correlation rigidity step. The observation grid's error
is paid by FG14's second derivative bound. Accurate windows
and convergence of the signed amplitude series remain unproved.

## Tenth-batch continuation

[Relative fourth-defect certificates](relative-fourth-deficit-certificates.md)
adds a relative finite-box certificate for the Gaussian Binder
parameter, using the inherited positive-source fourth-root and
physical cumulant-order theorems. It pays Gaussian tails relative
to the raw fourth defect and selects the ambient box by a
computed free/wired relative test. Uniform logarithmic second
derivatives transfer these certificates across every real radius.
No Binder floor, evaluated finite sequence, or effective
ambient-box rate is thereby established.
