# Complete finite-range actions with score and local-law convergence

Date: 2026-10-28 (America/Los_Angeles). Session-5 forward exploration,
continuing the batch published in `64f94979ed2fff7b8623f0e20c02447b33f4c6db`
at remote baseline `82d9df67e7ada7d8c56190158f78e12aea6f51d0`.
The complete unit entry and root guide were read. This is an integrated
author derivation, not an independent review or a claim of literature
priority. The original non-Gaussian conformal-limit proposition remains
open.

## 1. Results and their quantifiers

There is a translation-invariant, cubic-invariant, spin-flip-invariant
complete finite-range interaction built from the actual Gaussian block
marginals. Its full conditional score is an average of actual cube
scores, including the derivatives of every overlapping factor. The
reference-density derivatives cancel exactly.

For each fixed block side `L` and noise variance `t`, let `Q_{L,t,n}`
be any translation-invariant Gibbs state of the range-`n-1` interaction
constructed below. No uniqueness of that Gibbs state at finite `n` is
assumed. Two conclusions have different quantifiers:

* At almost every common fixed `t>0`, simultaneously for every finite
  integer `L`, the actual-law relative Fisher error tends to zero along
  dyadic `n` at a near-`1/n` squared-error rate. Differences of complete
  actions have summable assembled forces in actual-law `L^2`, with
  polynomial diameter weights of every order less than `1/2`.
* At **every** fixed `L` and `t>0`, every such choice of Gibbs states
  converges as all integers `n` tend to infinity to the actual output
  law on each fixed window. Finite-window densities converge in
  exponentially weighted `L^1`, so all fixed mixed moments and compact
  finite-source families converge as well.

The second conclusion is proved by lifting a reverse cube entropy
bound to the original spin-and-observation system. Its limiting
variational argument uses only the finite-alphabet Ising variational
principle and uniqueness of the original critical Ising Gibbs state.
It does not assume the Gaussian output law is Gibbsian.

The interaction norm grows with `L` and `n`, and the local-law theorem
supplies no rate for a growing physical observation window. Thus these
results do not establish the required macroscopic source transport,
a uniformly controlled critical action, or the original conformal-limit
claim.

## 2. The complete interaction and its Gibbs realizations

Use the actual Gaussian output law from PC, SI, and TH:

\[
 B_z=Lz+\{0,\ldots,L-1\}^3,\qquad
 X_z=M_{B_z}/s_L,\qquad E X_z=0,\quad E X_z^2=1,
 \qquad Y_z=X_z+\sqrt t\,Z_z,
 \qquad K_L=L^3/s_L.
 \tag{CA1}
\]

Here the original spin law is the unique free critical nearest-neighbor
Ising state `mu`; the independent `Z_z` are standard Gaussians, and
`|X_z|<=K_L`. Write `P=P_{L,t}` and `p_A` for its finite-dimensional
densities. The parameter `t` is noise variance.

Let `rho=rho_{L,t}` be the Gaussian observation density of one isolated
physical `L`-cube with free Ising boundary, using the same normalization
`s_L`. The original DLR boundary comparison in SI18 gives, for any
finite observed set `A` not containing `i`,

\[
 e^{-C_L}\le\frac{p(y_i\mid Y_A=y_A)}{\rho(y_i)}
                 \le e^{C_L},\qquad
 C_L=12\beta_cL^2.
 \tag{CA2}
\]

The bound holds for all finite real records. It follows by bounding
the `6L^2` original crossing bonds, and then applying the positive
Gaussian kernel. It is not a ferromagnetic claim about a posterior.
The reference `rho` is fixed throughout the construction.

Put `C_n={0,...,n-1}^3` and `m=n^3`. For every translated cube `C`
of this shape define the positive-log-weight interaction

\[
 \Phi_C^{L,t,n}(y_C)
 =\frac1m\log\frac{p_C(y_C)}{\prod_{i\in C}\rho(y_i)};
 \qquad \Phi_A^{L,t,n}=0
 \quad\text{for other supports }A.
 \tag{CA3}
\]

The sign convention is that a finite-volume density is proportional
to `exp(sum Phi_C)` relative to the product reference. The density
`p_C` and every generated multivariable term in its logarithm are kept
in full.

Applying (CA2) along any ordering of the `m` cube sites proves
`||Phi_C||_infinity<=C_L`. With diameter measured in the infinity
metric, the range is `n-1`, and the rooted exponential-diameter norm
satisfies

\[
 \|\Phi^{L,t,n}\|_a
 :=\sum_{A\ni0}e^{a\operatorname{diam}_\infty A}
                       \|\Phi_A^{L,t,n}\|_\infty
 \le C_L n^3e^{a(n-1)}.
 \tag{CA4}
\]

There are exactly `m` translated cubes containing a given site. This
is a finite bound for fixed parameters, not a uniform RG norm.

For a finite coarse region `Lambda`, define the fully contained-cube
Hamiltonian and its normalized free density by

\[
 H_{n,\Lambda}^{\rm f}
 =\sum_{C\subset\Lambda}\Phi_C^{L,t,n},\qquad
 q_{n,\Lambda}^{\rm f}
 =\frac{e^{H_{n,\Lambda}^{\rm f}}}{Z_{n,\Lambda}^{\rm f}}
      \prod_{i\in\Lambda}\rho(y_i).
 \tag{CA5}
\]

The corresponding DLR kernel includes all cubes meeting `Lambda`,
with their other coordinates taken from the exterior record. Bounded
finite-range interactions give an explicit comparison: if
`b_n(Lambda)` is the number of cubes crossing its boundary, the
logarithms of the DLR density and the free density differ by at most
`2C_L b_n(Lambda)`, uniformly in the exterior. Integrating over any
Gibbs exterior preserves the same density-ratio bound. For fixed `n`,
`b_n(C_N)/N^3` tends to zero.

The potentials are bounded and continuous. At fixed `L,t,n`, each
one-site conditional density relative to `rho` is bounded above by
`exp(2mC_L)`. Finite-volume laws are therefore tight on every fixed
window. A subsequential limit is Gibbs because finite-range bounded
continuous specifications are Feller, and their DLR identities pass
to weak limits. Translation averages yield a translation-invariant
Gibbs state. The whole family of cube potentials is invariant under
the coarse cubic group and global spin flip, so finite group averages
can impose those symmetries too. No reflection positivity or
finite-`n` uniqueness is asserted.

## 3. Pressure normalization and forward relative entropy

Color a translated cube by its anchor modulo `n` in each coordinate.
There are `m` colors. Cubes of one color are disjoint. For color `r`,
the density

`q_r = rho^Lambda product_(C subset Lambda, color r) [p_C/rho^C]`

is exactly normalized: it is a product of actual cube densities and
one-site reference densities on uncovered sites. Hence

\[
 e^{H_{n,\Lambda}^{\rm f}}\rho^\Lambda
       =\prod_{r=1}^{m}q_r^{1/m},\qquad
 Z_{n,\Lambda}^{\rm f}
       \le\prod_{r=1}^{m}\left(\int q_r\right)^{1/m}=1.
 \tag{CA6}
\]

This is ordinary finite Hölder with the explicit coloring; no
normalization of an overlapping product is left implicit. The usual
finite-range boundary estimate yields a pressure
`p_n=lim_(N to infinity) N^(-3) log Z_{n,C_N}^{f}`, independent of
bounded boundary choices, and (CA6) gives `p_n<=0`.

Let `h(P)=lim_N h(P_{C_N})/N^3`, whose existence and finiteness were
proved in SI. Define

\[
 a_n:=\frac{h(P_{C_n})}{m}-h(P),\qquad
 0\le a_n\le\frac{6L^2\log2}{n}.
 \tag{CA7}
\]

The last bound is SI's original-model area estimate: the cube/exterior
mutual information is at most `6L^2n^2 log 2`, while the chain rule
with all exterior outputs conditioned gives
`h(Y_C|Y_{C^c})<=m h(P)`.

For completeness, the finite Gibbs variational inequality tested on
the actual marginal says
`log Z>=E_P H-D(P_Lambda||rho^Lambda)`. Dividing by volume and using
stationarity gives `p_n>=-a_n`. The boundary comparison after (CA5)
also gives, for any Gibbs state `Q_n` of the interaction,

\[
 \boxed{\qquad
 -a_n\le p_n\le0,\qquad
 d(P\Vert Q_n)=a_n+p_n\in[0,a_n].
 \qquad}
 \tag{CA8}
\]

Here `d` is finite-volume relative entropy divided by coarse volume.
Indeed, the log density relative to `rho` differs from
`H_{n,Lambda}^{f}-log Z` only by a vanishing boundary density; its
expectation under `P` gives the formula. No Gibbs property of `P` is
used.

## 4. The assembled full score and uniform tails

Let `Q_n` now denote any translation-invariant Gibbs choice. Its
one-site conditional score, defined by the complete finite-range
specification, is

\[
 \begin{split}
 S_i^{L,t,n}(y)
 &=(\log\rho)'(y_i)
       +\sum_{C\ni i}\partial_i\Phi_C^{L,t,n}(y_C)\\
 &=\frac1m\sum_{C\ni i}s_{i,C}^{P}(y_C)\\
 &=-\frac{y_i}{t}
   +\frac1{mt}\sum_{C\ni i}E_P[X_i\mid Y_C=y_C].
 \end{split}
 \tag{CA9}
\]

Every overlapping cube contributes. Since there are exactly `m` of
them, all reference-density derivatives cancel. Thus (CA9) is the
gradient of the complete action, rather than a collection of
individually truncated scores. It also gives
`|S_i(y)+y_i/t|<=K_L/t` at every record, uniformly in `n`.

Integrating this derivative bound from zero and normalizing the
one-site conditional density gives explicit envelopes. Set

\[
 \begin{split}
 I_\pm&:=\int_{\mathbb R}
      e^{-u^2/(2t)\,\pm\,K_L|u|/t}\,du,\\
 \ell_{L,t}(u)&:=I_+^{-1}e^{-u^2/(2t)-K_L|u|/t},\qquad
 U_{L,t}(u):=I_-^{-1}e^{-u^2/(2t)+K_L|u|/t},\\
 \ell_{L,t}(u)&\le q_n(u\mid y_{i^c})\le U_{L,t}(u).
 \end{split}
 \tag{CA10}
\]

To see the normalization explicitly, write
`q(u|eta)=q(0|eta) exp(-u^2/(2t)+g(u,eta))`, where
`|g(u,eta)|<=K_L|u|/t`. Then `1/I_+<=q(0|eta)<=1/I_-`.
These Gaussian-tail envelopes hold for every exterior record and
every `n`; their constants depend on `L,t`. Mixtures over unobserved
exterior variables preserve the envelopes. In particular, all fixed
exponential moments of any fixed number of coordinates are bounded
uniformly in `n`.

## 5. Heat-flow Fisher localization of this complete action

Let `s_i^P` be the true full two-sided conditional score of `P`, as
defined in TH. Define the actual-law relative Fisher error per site
by

\[
 \begin{split}
 J_{L,n}(t)&:=E_{P_{L,t}}|S_0^{L,t,n}-s_0^P|^2,\\
 J_{L,n}(t)&\le\frac1m\sum_{C\ni0}
          E_P|s_{0,C}^P-s_0^P|^2
   =\frac{F_{L,C_n}(t)}{n^3}
   \le\min\{t^{-1},t^{-2}\}.
 \end{split}
 \tag{CA11}
\]

The inequality is Jensen; stationarity converts the sum over cubes
containing zero into the sum over sites in one cube. Thus TH11
applies to a complete Gibbs action:

\[
 \boxed{\qquad
 \int_0^\infty J_{L,n}(t)\,dt
       \le\frac{C_0L^2}{n},\qquad C_0=12\log2.
 \qquad}
 \tag{CA12}
\]

The error is evaluated under the true law `P`, rather than under
`Q_n`. This distinction remains in force in all Fisher statements.

For every `epsilon>0`, Tonelli gives a finite integrated series, and
hence for almost every common fixed noise variance

\[
 \begin{split}
 &\sum_{k\ge0}\frac{2^k}{(k+1)^{1+\epsilon}}
                    J_{L,2^k}(t)<\infty,\\
 &J_{L,2^k}(t)
       =o_{L,t,\epsilon}\big((k+1)^{1+\epsilon}2^{-k}\big).
 \end{split}
 \tag{CA13}
\]

The integrated series is at most `C_0 L^2 zeta(1+epsilon)`. A
countable intersection over integer `L` and rational positive
`epsilon` yields one full-measure set of noises for all those
statements. There is no need to assume monotonicity of `J_{L,n}` in
`n`. If a radius parameter is needed, use a dyadic interaction with
comparable range; (CA13) is not a claim about every prescribed `n`
with a uniform constant.

A more explicit common-noise statement allows the physical block
scale to grow. For any prescribed integer sequence `L_j`, and
`eta,epsilon>0`, set

\[
 \begin{split}
 \mathcal B(t)&:=\sum_{j,k\ge0}
 \frac{2^kJ_{L_j,2^k}(t)}
      {L_j^2(j+1)^{1+\eta}(k+1)^{1+\epsilon}},\\
 \int_0^\infty\mathcal B(t)\,dt
 &\le C_0\zeta(1+\eta)\zeta(1+\epsilon),\\
 J_{L_j,2^k}(t)
 &\le\mathcal B(t)
       \frac{L_j^2(j+1)^{1+\eta}(k+1)^{1+\epsilon}}{2^k}.
 \end{split}
 \tag{CA14}
\]

The last line holds simultaneously for all `j,k` whenever
`mathcal B(t)<infinity`, which occurs at almost every `t`. The
constant is explicit as a random-noise functional and is not
uniformly bounded over every fixed noise.

For arbitrary prescribed `L_j,n_j`, one also has

\[
 \int_a^b\sum_j\sqrt{J_{L_j,n_j}(t)}\,dt
 \le\sqrt{C_0(b-a)}\sum_j\frac{L_j}{\sqrt{n_j}},
 \qquad 0<a<b<\infty.
 \tag{CA15}
\]

If the right-hand series is finite, a single fixed noise makes the
complete sequence of actual-law force errors summable. The same
noise is compatible with GF's exact fixed-noise block map and reset.
These statements display the scale dependence instead of replacing
`L_j^2` by a uniform constant.

## 6. A telescope of complete actions in an assembled-force seminorm

Write `Phi^(k)=Phi^(L,t,2^k)` and `S^(k)=S^(L,t,2^k)`. Each
difference is a complete finite-range interaction, and its assembled
force is

\[
 \Psi^{(k)}=\Phi^{(k)}-\Phi^{(k-1)},\qquad
 \delta S_k=\sum_{A\ni0}\partial_0\Psi_A^{(k)}
            =S_0^{(k)}-S_0^{(k-1)},
 \qquad
 \|\delta S_k\|_{L^2(P)}
       \le\sqrt{J_{L,2^k}(t)}+\sqrt{J_{L,2^{k-1}}(t)}.
 \tag{CA16}
\]

Applying (CA12), Cauchy--Schwarz in `t`, and Tonelli shows that for
almost every fixed noise, simultaneously for every fixed `L`,

\[
 \begin{split}
 &\sum_{k\ge1}2^{\gamma k}
                 \|\delta S_k\|_{L^2(P_{L,t})}<\infty,
                  &&0\le\gamma<\tfrac12,\\
 &\sum_{k\ge1}\frac{2^{k/2}}{(k+1)^{1+\epsilon}}
                 \|\delta S_k\|_{L^2(P_{L,t})}<\infty,
                  &&\epsilon>0,\\
 &S_0^{(0)}+\sum_{k\ge1}\delta S_k=s_0^P
                  &&\text{in }L^2(P)\text{ and }P\text{-a.s.}
 \end{split}
 \tag{CA17}
\]

For example, integrating the first series over a fixed positive
interval is bounded by a constant times
`L sum_k 2^((gamma-1/2)k)`. The endpoint weight is integrable because
`sum_k (k+1)^(-1-epsilon)<infinity`. Absolute `L^2` convergence gives
almost-sure absolute convergence, while `J_{L,2^k}(t)->0` identifies
the limit as the true score.

The seminorm used here is
`||sum_(A contains 0) partial_0 Psi_A||_(L^2(P))`. It permits
cancellations among the complete potentials within a level. It is
not `sum_A ||partial_0 Psi_A||`, and it does not bound the
supremum-norm interaction series. Therefore (CA17) alone is not a
uniform Gibbs or non-Gibbs assertion about the output law.

## 7. Actual-law source and integration-by-parts interfaces

For a smooth cylinder function `f` with the required integrability,
the actual conditional score obeys integration by parts. The complete
action has the controlled residual

\[
 \left|E_P[\partial_i f+fS_i^{L,t,n}]\right|
       \le\|f\|_{L^2(P)}\sqrt{J_{L,n}(t)}.
 \tag{CA18}
\]

For a genuine finite physical spin source, set
`F=sum_x w_x sigma_x`,
`A_F=sum_(x,y)|w_x w_y| G_0(x,y)`, where `G_0` is the original
zero-field critical two-point function, and define

\[
 R_h(Y):=\frac{E[e^{hF}\mid Y]}{Ee^{hF}},\qquad
 \|R_h\|_{L^p(P)}\le e^{p h^2A_F/2},\qquad
 \|S_i-s_i^P\|_{L^p(P)}
                 \le\frac{2\|Z\|_{L^p}}{\sqrt t},
 \quad p\ge1.
 \tag{CA19}
\]

The likelihood estimate is FE8--FE12: original-model DSS covariance
domination and FKG give the stated sub-Gaussian bound for signed
linear spin sources, and conditional Jensen gives the displayed
likelihood norm. The score bound follows directly from Gaussian
conditional expectation: both the true score and the averaged cube
score have `L^p` norm at most `||Z||_p/sqrt(t)`. It is uniform in
`L,n`.

Let `P_h=R_h P` be the true observed law of the physically tilted
spins. Hölder with exponents `3,3/2`, followed by interpolation between
`L^2` and `L^6`, gives

\[
 \begin{split}
 E_{P_h}|S_i-s_i^P|^2
 &\le\|R_h\|_3\|S_i-s_i^P\|_3^2\\
 &\le2\|Z\|_6 e^{3h^2A_F/2}t^{-1/2}
                          \sqrt{J_{L,n}(t)}.
 \end{split}
 \tag{CA20}
\]

The actual score under the physical source is
`s_i^P+partial_i log R_h`; that correction must not be omitted.
Formula (CA20) controls the unchanged force error under the true
source law, and does not identify a sourced approximating Gibbs law
with that law. For a summed direction, the available direct estimate
costs `||v||_1 sqrt(J)`; no unproved cross-coordinate covariance
cancellation is used.

## 8. A reverse cube entropy bound for every fixed noise

The remaining argument works at every fixed `L,t`, without choosing
a good noise from the heat-flow theorem. All Gibbs states `Q_n`
below are translation invariant.

The Gaussian envelopes make their finite differential entropies and
the relevant logarithmic moments finite. The fixed-range boundary
comparison in Section 2, now integrated against `Q_n` itself, gives
the entropy identity

`p_n=h(Q_n)+(1/m) E_(Q_n) log p_(C_n)`.

This follows directly from its finite-volume Gibbs densities and
the vanishing boundary density. It does not apply any generalized
Gibbs variational principle to the unknown output law `P`.
Subadditivity gives `h((Q_n)_(C_n))>=m h(Q_n)`, and therefore

\[
 \boxed{\begin{split}
 D((Q_n)_{C_n}\Vert P_{C_n})
 &=-h((Q_n)_{C_n})-E_{Q_n}\log p_{C_n}\\
 &\le-mp_n\le m a_n\le6L^2n^2\log2.
 \end{split}}
 \tag{CA21}
\]

The direction of relative entropy has changed from (CA8). This
reverse, cube-sized bound is the input to a lift to the original
finite-alphabet spin system.

## 9. Lift the cube law using the actual finite posterior

Let `Pi_C` be the actual joint law of all physical spins in the
blocks indexed by `C=C_n` and of their outputs `Y_C`. Its output
marginal is `P_C`. Form a new finite joint law by retaining the
actual posterior of those spins:

\[
 T_C(d\sigma_C,dy_C)
   :=(Q_n)_C(dy_C)\,\Pi_C(d\sigma_C\mid y_C),\qquad
 D(T_C\Vert\Pi_C)=D((Q_n)_C\Vert P_C).
 \tag{CA22}
\]

The entropy identity is exact: the Radon--Nikodym derivative is
`q_C(y_C)/p_C(y_C)`, independent of the retained spin coordinate.
Here `sigma_C` denotes all `L^3 n^3` original spins, not a block
summary. The full finite posterior is retained, including its
within-block terms.

Group the original spins into a finite-alphabet vector at each coarse
site. Let `u_L` be the uniform law on its `2^(L^3)` configurations,
and let `K_t(dy|sigma)` be the true one-block Gaussian channel.
Use the normalized one-site joint reference

\[
 \varrho_{L,t}(d\sigma,dy)
       :=u_L(d\sigma)K_t(dy\mid\sigma),\qquad
 \Pi_C^{\rm f}
       =\frac{e^{\mathcal E_C(\sigma)}}{Z_{L,C}^{\rm f}}
            \varrho_{L,t}^{\otimes C}.
 \tag{CA23}
\]

The positive log weight `mathcal E_C` is the original
`beta_c sum sigma_x sigma_y` over physical nearest-neighbor bonds
entirely inside the physical cube of side `Ln`. On the coarse lattice
this is a bounded finite-range spin interaction: internal block
bonds are one-site terms and crossing block bonds connect neighbors.
The output kernel is already part of the reference. Its normalization
means `Z_(L,C)^f` and the joint pressure equal the corresponding spin
partition function and pressure relative to `u_L`.

The actual marginal of a physical cube and its free-boundary spin
law differ by a log density ratio bounded by twice the strength of
the crossing bonds. Adding the same observation kernel preserves
this bound, so

\[
 \begin{split}
 \left|\log\frac{d\Pi_C}{d\Pi_C^{\rm f}}\right|
       &\le12\beta_c L^2n^2,\\
 D(T_C\Vert\Pi_C^{\rm f})
       &\le(6\log2+12\beta_c)L^2n^2.
 \end{split}
 \tag{CA24}
\]

The comparison concerns the finite original joint laws. It neither
assumes nor proves that `P` itself has a uniformly local potential.

## 10. A stationary tiled lift has nearly minimal original free energy

Tile the coarse lattice by disjoint translates of `C_n`, place
independent copies of `T_C` in the tiles, and average over the `n^3`
possible origins modulo `n`. Denote this stationary joint law by
`bar T_n`. It contains both the physical spins and the Gaussian
output coordinate at every coarse site.

For a stationary joint law `T`, define its specific relative entropy
and positive-energy free energy by

`r(T)=lim_N |C_N|^(-1) D(T_(C_N)||varrho^(C_N))`,

`f(T)=r(T)-E_T mathcal E_0`,

where `mathcal E_0` allocates each original bond once to a coarse
site. Let `p_(Ising,L)` be the infinite-volume original spin pressure
per coarse site relative to the uniform spin reference.

The entropy density of an independent tiling equals
`D(T_C||varrho^C)/m`. Averaging its finitely many origins leaves that
density unchanged: finite-volume relative entropy of the mixture
differs from the average relative entropy by at most `log(n^3)`.
Incomplete boundary tiles also have vanishing density at fixed `n`.

There are `3L^2/n` physical bonds crossing tile faces per coarse
site, in the large-volume limit. Consequently their mean log-energy
contribution has absolute value at most `3 beta_c L^2/n`. Tiling
large free spin boxes with the same cubes also proves

\[
 \left|p_{\rm Ising,L}-\frac1m\log Z_{L,C_n}^{\rm f}\right|
       \le\frac{3\beta_cL^2}{n},\qquad
 |\mathcal E_{\rm cross}(\bar T_n)|
       \le\frac{3\beta_cL^2}{n}.
 \tag{CA25}
\]

For example, the logarithm of a partition function changes by at
most `beta_c` times the number of cut bonds when those bonds are
removed. Dividing the cut-bond count by the number of coarse sites
gives the first bound. No sign of a cross-tile correlation is needed.

Using (CA23), the free energy of the tiled lift satisfies

\[
 \begin{split}
 f(\bar T_n)+p_{\rm Ising,L}
 &=\frac1mD(T_C\Vert\Pi_C^{\rm f})
   +p_{\rm Ising,L}-\frac1m\log Z_{L,C_n}^{\rm f}
   -\mathcal E_{\rm cross}(\bar T_n),\\
 0\le f(\bar T_n)+p_{\rm Ising,L}
 &\le\frac{(6\log2+18\beta_c)L^2}{n}.
 \end{split}
 \tag{CA26}
\]

The upper bound combines (CA24) and the two separate surface costs
in (CA25). The lower bound follows from the spin-and-channel
entropy decomposition below, or directly from finite-volume
relative entropy to (CA23) and passage to the pressure.

The uniform-in-`n` Gaussian envelope (CA10) gives tightness of the
output marginals of `bar T_n`; their one-site marginals are exactly
those of `Q_n`. The spin alphabet is finite. Thus these joint laws
have subsequential weak limits on the countable product space.
For stationary laws and the product reference,

\[
 r(T)=\sup_{N\ge1}\frac1{|C_N|}
           D(T_{C_N}\Vert\varrho^{\otimes C_N}).
 \tag{CA27}
\]

Superadditivity of relative entropy against a product reference and
cube tiling prove this formula; the limit along large cubes equals
the supremum. Each finite term is lower semicontinuous under weak
convergence, and the energy density is a bounded continuous local
spin function. Hence `f` is lower semicontinuous. Any subsequential
limit `T_*` of `bar T_n` therefore minimizes the original joint free
energy, with `f(T_*)=-p_(Ising,L)`.

## 11. Identify the minimizer using only the finite-alphabet spin principle

This step is deliberately performed before projecting out the
original spins. No generalized Gibbs variational principle is
applied to the Gaussian output.

For a finite coarse cube `D`, the ordinary relative-entropy chain
rule gives

\[
 \begin{split}
 D(T_D\Vert\varrho^{\otimes D})
 &=D(T_{\sigma,D}\Vert u_L^{\otimes D})+c_D(T),\\
 c_D(T)
 &:=E_{T_{\sigma,D}}
 D\big(T(dy_D\mid\sigma_D)\Vert K_t^D(dy_D\mid\sigma_D)\big)
 \ge0.
 \end{split}
 \tag{CA28}
\]

The channel discrepancy `c_D` is superadditive over disjoint sets.
One way to see this is to condition on all spins in the union,
use the chain rule for the two output sets, drop their nonnegative
conditional mutual information, and then average over the additional
spins. Convexity of relative entropy gives the two separate terms.
Equivalently, the channel cross entropy is additive, while adding
conditioning and joining output variables can only decrease the
corresponding conditional entropy. The argument may be written
entirely with relative entropies, so it remains valid if an intermediate
differential entropy is not finite.

For stationary `T`, the entropy-density chain rule and this
superadditivity give

\[
 \begin{split}
 r(T)&=r_{\rm spin}(T_\sigma)+c_{\rm rate}(T),\qquad
 c_{\rm rate}(T)=\lim_{N\to\infty}\frac{c_{C_N}(T)}{|C_N|},\\
 c_{\rm rate}(T)&\ge\frac{c_D(T)}{|D|}\ge0
       \quad\text{for every coarse cube }D,\\
 f(T)&=f_{\rm spin}(T_\sigma)+c_{\rm rate}(T).
 \end{split}
 \tag{CA29}
\]

At a finite-energy minimizer all these rates are finite; the spin
entropy density is always finite because its alphabet is finite.
The lower bound for any fixed cube follows by packing a large cube
with its translates and discarding the nonnegative remainder.

The standard finite-alphabet, finite-range Ising variational
principle says that
`f_spin(nu)>=-p_(Ising,L)`, with equality precisely for Gibbs states
of that original spin interaction. This is Georgii's statement
(6.5); the corresponding relative-entropy characterization is also
Theorem 4.1 of Kulske--Le Ny--Redig. Grouping finitely many original
spins into one coarse finite-alphabet site does not change the
original DLR class.

For the nearest-neighbor critical three-dimensional Ising model,
the original Gibbs state is unique. This is the consequence of
Aizenman--Duminil-Copin--Sidoravicius, Theorem 1.2 and Corollary 1.5
(with the equivalence stated explicitly in their Proposition B.1).
The uniqueness input is about the original spins, not about `Q_n`.

At the joint minimizer, (CA29) therefore forces

\[
 T_{*,\sigma}=\mu,\qquad c_{\rm rate}(T_*)=0,
 \qquad c_D(T_*)=0\text{ for every cube }D,
 \qquad T_* =\Pi:=\mu(d\sigma)K_t^{\mathbb Z^3}(dy\mid\sigma).
 \tag{CA30}
\]

The last implication is finite-dimensional: zero `c_D` says exactly
that the joint marginal on `D` is its spin marginal followed by the
true product channel. Once the spin marginal is `mu`, every finite
joint marginal equals that of `Pi`. Thus all subsequential limits
of `bar T_n` coincide, and `bar T_n` converges to `Pi` along the
full sequence.

## 12. Return to the output: fixed-window convergence for all n

For a finite coarse window `A`, put
`span_j(A)=max_(i in A) i_j-min_(i in A) i_j`. Under the uniform
tile origin, the probability that `A` crosses a tile face is at most
`sum_j span_j(A)/n`. On the complementary event it lies entirely
inside one tile. The output marginal in that tile is `(Q_n)_(C_n)`,
so translation invariance of `Q_n` makes the marginal on `A` exactly
`(Q_n)_A`. With total variation defined as the supremum over events,

\[
 \| (\bar T_n)_{Y_A}-(Q_n)_A\|_{\rm TV}
       \le\min\left\{1,\frac{\sum_{j=1}^3\operatorname{span}_j(A)}{n}
             \right\}.
 \tag{CA31}
\]

Combining this explicit geometric comparison with (CA30) proves

\[
 \boxed{\qquad
 (Q_{L,t,n})_A\ \Longrightarrow\ (P_{L,t})_A
 \quad\text{as all integers }n\to\infty,
 \quad L,t,A\text{ fixed}.
 \qquad}
 \tag{CA32}
\]

It holds for every sequence of translation-invariant Gibbs choices
at the successive `n`, at every `t>0`. In particular it does not
rely on the almost-every-noise Fisher argument. The estimate (CA31)
is only the tiling correction; no quantitative rate for the joint
free-energy minimizers has been inferred from it.

There is a stronger density conclusion. Taking mixtures of the
full one-site conditionals preserves (CA10). Finite conditional
densities and their marginals consequently satisfy

\[
 \prod_{i\in A}\ell_{L,t}(y_i)
       \le q_{n,A}(y_A)\le\prod_{i\in A}U_{L,t}(y_i),\qquad
 \left|\partial_i\log q_{n,A}(y_A)+\frac{y_i}{t}\right|
       \le\frac{K_L}{t},\quad i\in A.
 \tag{CA33}
\]

For the derivative assertion, differentiate a finite DLR density
before averaging its exterior. Its logarithmic derivative is
`S_i`; the bound in (CA9) is independent of the exterior and
justifies differentiation under the integral on compact sets.
The marginal logarithmic derivative is the conditional average
of `S_i`, so the same bound holds. The Gaussian envelopes also
justify all finite-coordinate integrations in this argument.

Thus the densities `q_(n,A)` are bounded and equicontinuous on every
compact set. Any locally uniform subsequential limit must, by
(CA32), be the actual positive smooth density `p_A`. It follows
that the whole sequence converges locally uniformly. Both `p_A`
and every `q_(n,A)` have the upper envelope in (CA33), and dominated
convergence now yields, for every finite `H>=0`,

\[
 \boxed{\qquad
 \int_{\mathbb R^A}
       e^{H\sum_{i\in A}|y_i|}
       |q_{n,A}(y_A)-p_A(y_A)|\,dy_A\longrightarrow0.
 \qquad}
 \tag{CA34}
\]

The envelope is integrable after multiplication by any fixed such
exponential weight. Formula (CA34) implies convergence of all
fixed mixed moments and of moment-generating functions and their
fixed derivatives, uniformly on each compact finite-source box.
Normalized finite output tilts converge as well: their normalizing
constants converge uniformly and are bounded away from zero on
such a box.

In particular, the corresponding corrected weighted Hellinger
quantity is controlled by the weighted `L^1` error:

\[
 \int e^{H\sum|y_i|}(\sqrt{q_{n,A}}-\sqrt{p_A})^2\,dy_A
 \le\int e^{H\sum|y_i|}|q_{n,A}-p_A|\,dy_A
 \longrightarrow0.
 \tag{CA35}
\]

This supplies the fixed-window source metric used in GT. A fixed
number of exact Gaussian RG steps preserves convergence through
that metric's contraction, with their fixed parent windows. It
does not give a bound when the number of steps, the block side,
or the observation window grows with `n`.

## 13. Positive source surrogates and the remaining macroscopic gap

For a finite block source `h`, let `mathcal E_h Q` denote the
normalized output tilt by `exp(h dot Y)`, and let `T_(-th)` be
translation of the output by the vector `-t h`. Define

\[
 \mathcal C_hQ:=(T_{-th})_\#(\mathcal E_hQ).
 \tag{CA36}
\]

This is a positive probability law for every `Q_n`. For the true
Gaussian output `P`, completing the Gaussian square shows that
`mathcal C_hP` is exactly the observation law with the original
spin law tilted by `exp(h dot X)` and the same centered Gaussian
noise. The source `h dot X` is a genuine physical spin source,
constant within each of the selected blocks.

A finite-range approximant `Q_n` need not possess a positive
Gaussian deconvolution into hidden spins. Hence `mathcal C_hQ_n`
is called a **source surrogate**; it is not assigned an unsupported
hidden-spin interpretation. Nevertheless, (CA34) on the fixed
window together with the finite source support shows that its
fixed-window limit is the true physically sourced law
`mathcal C_hP`, uniformly for `h` in compact finite-source boxes.

This is a positive local-law theorem, stronger than a statement
about small entropy or Fisher density alone. Its proof uses the
particular overlapping-marginal action, the reverse cube entropy
bound, the retained original spins, and critical Ising uniqueness.
It does not establish a uniform rate as the physical scale or the
source support grows. In particular, the near-minimal free-energy
bound in (CA26) is not inverted into an unproved modulus of
macroscopic response.

The proven interaction norms (CA4) grow with both `L` and `n`.
The force telescope (CA17) is a seminorm statement in the actual
law and permits cancellations. The good-noise constants need not
be uniform in `L`. Reflection positivity of the approximants has
not been established. A uniformly controlled critical action,
transport of growing source windows, and the non-Gaussian and
conformal scaling-limit conclusions remain open requirements.

The companion [conditional-emission compression](conditional-emission-compression.md)
obtains a quantitative growing-window source metric for a different
approximation: it retains the exact correlated boundary-code prior
and compresses its local emission kernels. SC74--SC76 propagate that
error through the exact Gaussian RG, even when the finite depth
varies with scale. Its remaining uncontrolled object is the code
prior's interaction. This does not supply the missing growing-window
rate for the local Gibbs actions constructed here. Conversely,
[GT27--GT43](gaussian-source-transport.md) show why the present weak
information densities cannot supply that rate by themselves.

## Sources and dependencies

1. Own-unit `work/collective-channel-curvature.md` (PC): actual
   Gaussian output densities, exact conditional scores, and the
   retained posterior block quadratic terms.
2. Own-unit `work/spatial-information-localization.md` (SI),
   particularly SI10--SI13 and SI18: original-spin boundary
   information, entropy rates, and the isolated-block comparison.
3. Own-unit `work/two-sided-heat-localization.md` (TH), especially
   TH10--TH12: the simultaneous-noise cube Fisher integral and its
   finite-to-infinite derivation. Those identities are reused here,
   without an additional review of unchanged arguments.
4. Own-unit `work/gaussian-field-equivalence.md` (FE), FE8--FE12:
   original-model covariance domination and source moment bounds.
5. Own-unit `work/gaussian-block-renormalization.md` (GF) and
   `work/gaussian-source-transport.md` (GT): exact fixed-noise block
   maps, positive source operations, and the corrected finite-window
   source metric. Only a fixed number of transformations is used in
   the convergence claim here.
6. Hans-Otto Georgii, *Probabilistic aspects of entropy*,
   [author manuscript](https://www.mathematik.uni-muenchen.de/~georgii/papers/Dresden.pdf),
   Section 6, especially (6.5). The state space in that section is
   finite; it is applied here only to the original grouped spins.
7. Christof Kulske, Arnaud Le Ny, and Frank Redig, *Variational
   principle for generalized Gibbsian measures*,
   [arXiv:math/0211250](https://arxiv.org/abs/math/0211250),
   Theorem 4.1, for the finite-alphabet quasilocal relative-entropy
   characterization. No generalized-Gibbs conclusion about the
   Gaussian output is imported from this source.
8. Michael Aizenman, Hugo Duminil-Copin, and Vladas Sidoravicius,
   *Random Currents and Continuity of Ising Model's Spontaneous
   Magnetization*,
   [arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3),
   Theorem 1.2, Corollary 1.5, and Proposition B.1, for uniqueness
   of the original critical nearest-neighbor three-dimensional
   Ising state.

The finite-alphabet variational principle and critical Ising
uniqueness are established inputs, not new claims of this note.
The original full conformal-limit problem is not resolved here.
