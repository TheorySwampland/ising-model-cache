# Sparse positional reveals: source sufficiency without a contraction gain

Date: 2026-10-28 (America/Los_Angeles). Third direction-8 exploration
batch, based on main b83eb6c751a756325e393432cc83e0efe33dc5e1.
The root guide and the complete unit ENTRY.md were read. These are
author derivations, not an independent review, a literature-priority
claim, or a solution of the conformal-limit problem.

## 1. Outcome and prior scope

There is an explicit positive, law-independent observation channel
which records a subarea number of original spins in a fixed physical
window and preserves its entire bounded smooth-source experiment at
pressure normalization. It retains the sampled positions. Every
posterior is the original Ising law with actual spins pinned, so the
ferromagnetic specification survives. No uniform mixing theorem for
the randomly pinned graph is assumed.

The construction does not produce a contraction of the unknown
critical law. Its exact source transform is asymptotically the
identity after the compulsory sampling-amplitude correction.
Moreover critical block scores have nearly preserved Fisher norm,
including arbitrarily large finite spaces of even scores. These
facts quantify the distinction between sparse source sufficiency
and the missing O1 gain.

Independent exact reveal channels are already used in session 1's
[overlap-channel comparison][ER]. The elementary channel device is
not new. The present application is to the original one-replica
physical field, its complete source experiment, an explicit
subarea record, and the loss of a scale-uniform contraction margin.
Session 5's [collective-channel note][PC] proves a distinct
obstruction for magnetization-only channels preserving the posterior
FKG lattice condition. Positional reveals are outside that hypothesis.
Its exact Gaussian cumulant identity PC38 is also prior input, not
claimed again here.

## 2. A law-independent channel and its exact noise budget

Let \(\mu\) be the prescribed critical free nearest-neighbor Ising
state. Independently of all spins, choose
\(\delta_x\sim\operatorname{Bernoulli}(p)\), independently over x,
where \(0<p\le1\). The output is
\[
 \mathcal R=(\{\delta_x\},\{\sigma_x:\delta_x=1\}).
 \tag{OC1}
\]
For a finite observation window only its mask and reveals are output.
On the whole lattice this defines a countable product observation
kernel. Neither its choice nor the estimator below depends on the
law \(\mu\), an exterior record, or the physical source.

For absolutely summable coefficients \(w\), put
\[
 X(w)=\sum_xw_x\sigma_x,\quad
 Y_p(w)=p^{-1}\sum_xw_x\delta_x\sigma_x,\quad
 E_p(w)=Y_p(w)-X(w),\quad
 \alpha_p=p^{-1}-1.
 \tag{OC2}
\]
The estimator \(Y_p\) is output-measurable. Conditional on the full
original configuration, its noise is independent and centered, with
\[
 E[E_p(w)\mid\sigma]=0,\qquad
 E[E_p(w)E_p(v)\mid\sigma]=\alpha_p\sum_xw_xv_x.
 \tag{OC3}
\]
The covariance is deterministic. In particular, for every input law,
\[
 E|Y_p(w)-X(w)|^2=\alpha_p\|w\|_2^2,\qquad
 \operatorname{Var}Y_p(w)=\operatorname{Var}X(w)+\alpha_p\|w\|_2^2.
 \tag{OC4}
\]
There is no cancellation assumption about critical correlations in
these formulas.

For a fixed finite reveal record, conditioning the original finite
Ising law pins precisely the observed sites. The remaining pair
couplings stay ferromagnetic, and the pins induce ordinary real
fields. In infinite volume this refers to the actual regular
conditional law inherited from \(\mu\), not an assertion of
all-record uniqueness on every random hidden graph. This is the
positional information that the magnetization-only channel in PC
does not retain.

### Conditional exponential and moment bounds

Write
\[
 v(w)=\alpha_p\sum_xw_x^2,\qquad
 m(w)=p^{-1}\sup_x|w_x|.
\]
Each centered summand in \(E_p(w)\) has absolute value at most
\(m(w)\). Its conditional variance sums to \(v(w)\). Expanding each
exponential and using \(k!\ge2\,3^{k-2}\), \(k\ge2\), proves
\[
 E[e^{tE_p(w)}\mid\sigma]
 \le\exp\left\{\frac{t^2v(w)}
                         {2(1-|t|m(w)/3)}\right\},
 \qquad |t|m(w)<3.
 \tag{OC5}
\]
Indeed, the centered k-th moment is bounded by
\(m^{k-2}\) times the second moment, and
\(\log E e^{tZ}\le E e^{tZ}-1\); independence adds the bounds.
The exact fourth-moment expansion also gives
\[
 E[E_p(w)^4\mid\sigma]\le3v(w)^2+m(w)^2v(w).
 \tag{OC6}
\]
These bounds hold uniformly over every original spin configuration.

## 3. Smooth fields, a fixed distribution norm, and source reconstruction

For the original normalization \(b_a>0\), define
\[
 X_a(f)=b_a\sum_xf(ax)\sigma_x,\qquad
 Y_{a,p}(f)=\frac{b_a}{p}\sum_xf(ax)\delta_x\sigma_x,\qquad
 q_a=\alpha_p b_a^2a^{-3}.
 \tag{OC7}
\]
On a bounded Schwartz source family,
\(v(b_af(a\cdot))\le C q_a\) and
\(m(b_af(a\cdot))\le Cb_a/p\).
Thus \(q_a\to0\) and \(b_a/p\to0\) give convergence of the
coupled difference in every fixed scalar moment and uniform
exponential control at each fixed source strength. Existing
pressure-source moments then transfer all fixed mixed moments
between X and Y.

There is also a full random-distribution comparison. Use the same
fixed space as in [local-information-flow.md][LI]:
\[
 \mathcal H=\{f:\langle x\rangle^4f\in H^2(\mathbb R^3)\},
 \qquad \|f\|_{\mathcal H}=\|\langle x\rangle^4f\|_{H^2}.
\]
For an orthonormal basis \((e_j)\), the point-evaluation bound gives
\(\sum_j|e_j(x)|^2\le C\langle x\rangle^{-8}\). Equation OC3 and
Tonelli therefore prove the exact trace estimate
\[
 E\|Y_{a,p}-X_a\|_{\mathcal H^*}^2
 =\alpha_pb_a^2\sum_x\sum_j|e_j(ax)|^2
 \le Cq_a.
 \tag{OC8}
\]
Every fixed-mesh field is a well-defined element of this dual space:
the weight makes the spin sum absolutely summable in the point
evaluation norm. Consequently \(q_a\to0\) transfers tightness and
subsequential distributional laws in \(\mathcal S'\).
It does not establish tightness of the original field at a trial
normalization where that remains unknown.

### A source-independent zero-source decoder

Let \(\bar\mu(d\sigma,dr)=\mu(d\sigma)Q_p(dr\mid\sigma)\),
\(\nu=\mu Q_p\), and \(K_0(d\sigma,dr\mid r)\) be its exact
zero-source conditional kernel. For a source f, compare
\[
 P_X=e^{X_a(f)}\bar\mu/Z_X,\qquad
 P_Y=e^{Y_{a,p}(f)}\bar\mu/Z_Y=\nu^Y K_0.
 \tag{OC9}
\]
The decoder \(K_0\) is fixed before f is chosen. It depends on the
original law, and is not claimed to have a finite local description.

Put \(v_*=\sup_f v(b_af(a\cdot))\) and
\(m_*=\sup_f m(b_af(a\cdot))\) for a declared source family.
The exact mask noise gives the uniform symmetric-relative-entropy
bound
\[
 D(P_X\|P_Y)+D(P_Y\|P_X)
 \le\frac{2v_*}{1-2m_*/3},\qquad m_*<3/2.
 \tag{OC10}
\]
Here is the calculation. Set \(E=Y-X\) and
\(\phi_\sigma(t)=\log E_\delta[e^{tE}\mid\sigma]\).
Under \(P_X\), the mask is still independent of the original
spins, so \(E_{P_X}E=0\). Under \(P_Y\), its conditional law is
tilted by \(e^E\). Consequently
\[
 D(P_X\|P_Y)+D(P_Y\|P_X)
 =E_{P_Y}E=E_{(P_Y)_\sigma}\phi_\sigma'(1).
\]
Since \(\phi_\sigma(0)=\phi_\sigma'(0)=0\), convexity gives
\(\phi_\sigma'(1)\le\phi_\sigma(2)-\phi_\sigma(1)
\le\phi_\sigma(2)\). Equation OC5 at parameter two proves OC10.
This argument works for every input law with finite source
partition functions. It needs neither spin-flip symmetry, a
uniform source moment envelope, nor a random-pinned susceptibility
estimate. The same conditional bound guarantees that the estimator
partition function is finite whenever the original one is finite.

In the windows below \(m_*\to0\), so OC10 is \(O(v_*)\).
Data processing also compares the true sourced record marginal
\(\nu_X=(P_X)_r\) with the explicit estimator tilt \(\nu^Y\).
For the actual observed experiment, the relative-entropy chain
rule gives a sharper decoder estimate:
\[
 D(P_X\|\nu_XK_0)
 \le D(P_X\|\nu^YK_0)
 =\log(Z_Y/Z_X)
 \le\frac{v_*}{2(1-m_*/3)},\qquad
 \|P_X-\nu_XK_0\|_{\rm TV}=O(\sqrt{v_*}).
 \tag{OC11}
\]
Indeed, the chain rule subtracts the nonnegative marginal term
\(D(\nu_X\|\nu^Y)\), and
\(Z_Y/Z_X=E_{\mu^X}e^{\phi_\sigma(1)}\) lies between one and
the exponential of the displayed variance bound. Pinsker's
inequality gives the TV estimate, which also holds after keeping
only the reconstructed spins. The forward observation is exact,
and OC11 pays a source-independent reverse channel. A symmetric-KL
bound for \(\nu_XK_0\) itself is not asserted by this argument.

## 4. An explicit subarea record in a fixed physical window

Let a fixed bounded physical box contain \(N_a=O(a^{-3})\) lattice
sites. For sources supported there, observe only those sites.
The expected number of revealed spins is \(pN_a\).
With natural logarithms and
\(h_2(p)=-p\log p-(1-p)\log(1-p)\),
\[
 I(\sigma;\mathcal R)\le pN_a\log2,\qquad
 H(\mathcal R)\le N_a\{h_2(p)+p\log2\}.
 \tag{OC12}
\]
The mask is independent of the original spins. Conditional on the
mask, the output contains at most one bit per reveal, proving both
bounds. Thus the positions have been charged; they are not treated
as free shared randomness in the entropy statement.

At the pressure normalizer \(b_a=P^{-1}(a^3)\), the previously
established magnetic bound gives \(b_a\le Ca^{9/4}\).
Choose, explicitly,
\[
 p_a=a^{3/2-\varepsilon},\qquad0<\varepsilon<1/2.
 \tag{OC13}
\]
Then
\[
 q_a=O(a^\varepsilon),\quad
 b_a/p_a=O(a^{3/4+\varepsilon}),\quad
 p_aN_a=O(a^{-3/2-\varepsilon}),\quad
 H(\mathcal R)=O(a^{-3/2-\varepsilon}\log(1/a))=o(a^{-2}).
 \tag{OC14}
\]
The coupled field error in OC8 is \(O(a^{\varepsilon/2})\).
The source-experiment reverse-channel error is of the same order.
All these errors are summable on geometric meshes.
No unknown pressure exponent or amplitude is used.

At a trial \(b_a=ca^{3-\Delta}\), \(1/2<\Delta<1\), choose
\[
 p_a=a^{3-2\Delta-\varepsilon},\qquad
 0<\varepsilon<2-2\Delta.
 \tag{OC15}
\]
The corresponding estimates are
\(q_a=O(a^\varepsilon)\),
\(b_a/p_a=O(a^{\Delta+\varepsilon})\), and
\(H(\mathcal R)=O(a^{-2\Delta-\varepsilon}\log(1/a))=o(a^{-2})\).
Field-error statements are unconditional comparisons; transfer of
target-normalized mixed moments still needs the original moment
envelope. This does not construct \(\Delta\).

### A finite alphabet, not just an entropy bound

Cap the number of reveals at \(\lceil2pN_a\rceil\). On success,
output the positions and values; otherwise output one failure symbol.
A Chernoff estimate proved from the Bernoulli MGF gives
\(P(\mathrm{failure})\le e^{-c pN_a}\) when \(pN_a\to\infty\).
The number of possible successful records is at most
\(\sum_{j\le\lceil2pN_a\rceil}{N_a\choose j}2^j\); hence
\[
 \log|\mathcal Y_a|
 \le C pN_a\log(1/p)+O(\log N_a)=o(a^{-2})
 \tag{OC16}
\]
in OC13 or OC15. The code is selected independently of the spins
and the source. The physical estimator is set to zero on failure.

For every true source experiment, the failure probability remains
the same, because the mask is chosen independently after the spin
law is tilted. Forgetting a failed record adds at most
\(e^{-cpN_a}\) to the reverse-channel TV error. On failure the
zero-source posterior is simply \(\mu\); on success it is the
original pinned law. Thus this cap preserves the stated posterior
scope and source sufficiency.

For field moments, the uncapped estimator has the uniform moments
from OC5 and the original source envelope; Cauchy--Schwarz pays the
failure event. The finite-window distribution-norm error is also
negligible: the worst norm of either estimator is polynomial in
\(a^{-1},p^{-1}\), while the failure probability is exponentially
small in \(pN_a\). This supplies an explicit finite alphabet for
each fixed physical observation window. A finite total code for
the entire infinite spatial domain is not asserted.

This result does not contradict session 5's area lower bound for
reconstructing the complete microscopic boundary-conditioned law.
Here only a declared macroscopic source family is reconstructed,
and its decoder retains the full original conditional law.

## 5. The exact two-law source transform is nearly the identity

The source amplitude correction \(1/p\) is essential. For a single
spin s and scalar u,
\[
 E_\delta e^{u\delta s/p}
 =1-p+pe^{us/p}
 =\exp\{A_p(u)+B_p(u)s\},
 \tag{OC17}
\]
where
\[
 A_p(u)=\tfrac12\log[(1-p+pe^{u/p})(1-p+pe^{-u/p})],\qquad
 B_p(u)=\tfrac12\log\frac{1-p+pe^{u/p}}{1-p+pe^{-u/p}}.
\]
Thus for **any two input laws** \(\mu,\mu'\),
\[
 \Lambda_{\mu Q_p}(Y_p(w))-\Lambda_{\mu'Q_p}(Y_p(w))
 =\Lambda_\mu(B_p(w))-\Lambda_{\mu'}(B_p(w)),
 \quad \Lambda_\mu(w)=\log\mu e^{\sigma(w)}.
 \tag{OC18}
\]
The common contact term \(\sum_xA_p(w_x)\) cancels exactly.
This statement does not assume shared retained laws, a small
likelihood ratio, or any Ising property.

Let \(l_p(u)=\log(1-p+pe^{u/p})\). On \(|u|\le p\), derivatives
are controlled by the Bernoulli law of parameter
\(pe^{u/p}/(1-p+pe^{u/p})\). In particular its variance is at
most \(C p(1-p)\), which gives
\[
 |B_p(u)-u|\le C(1-p)p^{-2}|u|^3,\qquad
 |A_p(u)-\tfrac12\alpha_pu^2|
       \le C(1-p)p^{-3}|u|^4.
 \tag{OC19}
\]
These follow from Taylor's integral remainder:
\(B_p'(0)=1\), \(B_p''(0)=0\);
the second function is even with second derivative \(\alpha_p\).
The constants are absolute. At \(p=1\) both remainders vanish.

Every spin-law log MGF is 1-Lipschitz in the coefficient
\(\ell^1\) norm. Taking suprema over a bounded source family
therefore proves
\[
 \boxed{
 |d_{\rm obs}(\mu Q_p,\mu'Q_p)
       -d_{\rm obs}(\mu,\mu')|
 \le C(1-p)p^{-2}b_a^3a^{-3}
 =O(q_a b_a/p),
 }
 \tag{OC20}
\]
where the output uses the compensated estimator and the input uses
the same physical source family. The equality on the right is an
order comparison with its bounded-source constants.
The required pointwise condition \(\sup|b_af|/p\le1\) holds in
OC13--OC15.

Equation OC20 is an additive near-isometry between different laws.
It prevents this channel alone from reducing a nonvanishing
macroscopic contrast by a fixed factor. It does not assert a
relative bound when the contrast is already smaller than the
displayed error. An uncompensated estimator would instead shrink
the physical field and would not preserve the stipulated
normalization.

## 6. Actual critical scores quantify the price of Fisher contraction

The derivative of a fixed observation channel at the original
law sends a centered density score F to
\(C_pF=E[F\mid\mathcal R]\). Its Fisher norm is the ordinary
\(L^2\) norm. Conditional expectation is a contraction, but its
margin depends on the actual prior.

Let \(X=\sum_xw_x\sigma_x\), \(s^2=\operatorname{Var}_\mu X>0\),
and \(d=\alpha_p\sum_xw_x^2\). Since \(Y_p(w)\) is observed,
\(\operatorname{Cov}(X,Y_p)=s^2\) and
\(\operatorname{Var}Y_p=s^2+d\). Linear regression gives
\[
 \boxed{
 \left\|C_p(X/s)\right\|_2^2
 \ge\frac{s^2}{s^2+d}.
 }
 \tag{OC21}
\]
Thus a contraction at most \(\rho<1\) on this score requires
\(d/s^2\ge\rho^{-2}-1\): an order-one noise cost relative to its
actual variance. If the estimator is faithful at that variance
scale, the Fisher margin necessarily disappears.

For an actual cubic block \(B_R=\{-R,\ldots,R\}^3\), put
\[
 M_R=\sum_{x\in B_R}\sigma_x,\quad
 N_R=|B_R|,\quad V_R=E M_R^2,\quad
 \chi_R=\sum_{|z|_\infty\le R}G(z).
\]
Pair counting and nonnegative G give
\[
 V_R\ge(N_R/8)\chi_R,\qquad
 \|C_p(M_R/\sqrt{V_R})\|_2^2
 \ge[1+8\alpha_p/\chi_R]^{-1}.
 \tag{OC22}
\]
The actual critical susceptibility diverges, as already used in
PC40. Hence every fixed \(p>0\) has asymptotically unit Fisher
transmission on these growing magnetic scores. The estimate also
applies to \(p=p_R\) whenever \(\alpha_{p_R}/\chi_R\to0\);
no susceptibility power is assumed.

### Even scores and arbitrary fixed-rank projections

This obstruction need not be confined to one magnetic direction.
Fix an integer n. For each R choose 2n sufficiently separated
translates of \(B_R\), and group them in pairs. Critical uniqueness
and mixing of the actual state allow the joint moments of these
finitely many finite blocks, through degree four, to be as close
to their product-law values as desired. This only chooses their
separations; no uniform mixing rate is claimed.

For pair i define the even centered score
\(F_i=M_{2i-1}M_{2i}-E(M_{2i-1}M_{2i})\).
Choose separations so that their covariance matrix satisfies
\(\Sigma\ge V_R^2 I/2\). This is possible because the product-law
matrix is \(V_R^2 I\). Define the observed estimator T_i by
replacing both M's by their compensated reveal estimators and
subtracting the same centering constant.
Then \(E[T_i\mid\sigma]=F_i\). Distinct pairs have independent
channel noises conditional on \(\sigma\), and
\[
 \operatorname{Cov}(T-F)=d_R I,\qquad
 d_R=2D_RV_R+D_R^2,\qquad D_R=\alpha_pN_R.
\]
Here the identity follows by expanding
\((M_A+\zeta_A)(M_B+\zeta_B)-M_AM_B\):
the two block noises have conditional means zero and deterministic
variances D_R.

Regression on the vector T gives, for every \(F\) in the n-dimensional
span of the \(F_i\),
\[
 \|C_pF\|_2\ge
 [1+4r_R+2r_R^2]^{-1/2}\|F\|_2,\qquad
 r_R=D_R/V_R\le8\alpha_p/\chi_R.
 \tag{OC23}
\]
One can see this directly from
\(\operatorname{Cov}(F,T)=\Sigma\) and
\(\operatorname{Cov}T=\Sigma+d_RI\).

Let input and output critical projections have ranks at most r and s.
Choose \(n>r+s\). The map
\(F\mapsto(\Pi_{\rm in}F,\Pi_{\rm out}C_pF)\) on this span has a
nonzero kernel. Applying OC23 to such an F proves
\[
 \|(I-\Pi_{\rm out})C_p(I-\Pi_{\rm in})\|_{L^2\to L^2}
 \ge[1+4r_R+2r_R^2]^{-1/2}\longrightarrow1
 \tag{OC24}
\]
for fixed p, or whenever \(\alpha_p/\chi_R\to0\).
This holds even when the projections are not orthogonal.

The scores in this argument are finite-support macroscopic
magnetization products, with separation allowed to depend on R.
They are not a claimed bounded-range local-action tangent class
and are not all in one fixed compact physical source window.
OC24 is a Fisher-norm obstruction, not an unproved comparison of
Fisher and the observable norm in O1. Its role is to rule out
generic information-contraction shortcuts on unrestricted even
scores. OC20 separately addresses the actual source distance.

## 7. A nonzero sampling-noise budget gives a universal Gaussian contact

Suppose \(q_a\to\kappa\in[0,\infty)\) and \(b_a/p_a\to0\).
For a fixed real Schwartz F, conditional cumulant expansion of
the independent reveal noises, using their deterministic variance,
gives uniformly over every original spin configuration
\[
 \log E[e^{i(Y_{a,p}(F)-X_a(F))}\mid\sigma]
 =-\tfrac12\alpha_pb_a^2\sum_xF(ax)^2
       +O_F(q_a b_a/p_a).
 \tag{OC25}
\]
The cubic remainder follows either by the bounded third derivative
of the Bernoulli log characteristic function near zero, or by the
same variance-times-maximum bound as OC5. Thus the noise has
white-Gaussian cylinder limits of covariance
\(\kappa\int fg\), uniformly conditionally on the entire input.
It is asymptotically independent of every bounded input-measurable
observable. No Ising mixing rate is required for this particular
noise limit.

The exact source transform gives the corresponding all-law identity
\[
 \log E_{\mu Q_p}e^{Y_{a,p}(f)}
 =\log E_\mu e^{X_a(f)}
       +\tfrac12q_a\int f^2+o(1),
 \tag{OC26}
\]
uniformly on bounded Schwartz source families under the stated
budgets. The common contact remainder is
\(O(q_a(b_a/p_a)^2)\), and the input-source deformation costs
\(O(q_ab_a/p_a)\), by OC19 and the \(\ell^1\) Lipschitz bound.
At finite nonzero budget the contact therefore changes each
individual law but cancels from every two-law log-MGF contrast.

The existing scalar-anchor note [AS] proves a different sampling
threshold for a deterministic geometric mask, including a real
marginal variance defect. Here the noise budget and its contact
are exact for independent positional reveals and every input law.
Neither calculation establishes a non-Gaussian long-range limit.

## 8. What this construction leaves to the actual RG problem

The positive channel, its posterior pins, the finite-window
subarea alphabet, and the whole smooth-source experiment error
are explicit. They do not require computing exact conditional
means before selecting the channel, unlike the mean-matched
replacement in LI.

The zero-source Bayes decoder still contains the actual critical
conditional law. The output spins at random positions retain its
long-distance dependence. No complete uniformly local action,
critical projection, strong-law contraction, or invariant
neighborhood has been constructed for those records.
The all-record ferromagnetic posterior description provides
access to the correct inequalities; it does not give a uniform
mass or a gain in the retained-law comparison.

A next result would need to estimate the true evolution of this
random retained law in a declared physical tangent class.
Reducing the expected number of observed spins, or making their
observation noise large before restoring the source amplitude,
does not by itself supply that estimate. OC20--OC24 specify why.

## Sources and provenance

- [ER], first scalar-comparison and correlated-input sections:
  preexisting use of independent exact reveals and the standard
  conditional-expectation information geometry for the original
  two-replica overlap experiment. Here the physical one-replica
  field and the subarea/source-law conclusions are different.
- [PC], PC3--PC11 and PC38--PC41: the prior magnetization-only
  posterior-curvature obstruction, Gaussian contact identity,
  and the remaining strong-core issue. Positional information is
  explicitly retained in OC1, so the collective-channel hypothesis
  is not met.
- [LI]: earlier source-equivalent distinct microscopic laws with
  the same exact conditional means. Its weighted source space is
  reused in OC8; the forward channel here is law independent.
- [AS]: deterministic scalar-anchor threshold and the previously
  credited checkerboard-noise prototype.
- Aizenman--Duminil-Copin--Sidoravicius,
  [arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3),
  critical-continuity result, Proposition A.1(1), and Appendix B:
  the critical state equals the mixing plus state. This is used
  only to place the finitely many blocks in OC23.
- The actual critical susceptibility divergence and
  \(P(h)\ge c h^{4/3}\) are the already sourced inputs used in
  [session-2 pressure and decimation][BDP], BDP15, and PC40.
  No susceptibility exponent or new pressure theorem is asserted.

[ER]: ../../critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-13.md
[PC]: ../../critical-3d-ising-conformal-limit-phase-2-session-5/work/collective-channel-curvature.md
[LI]: local-information-flow.md
[AS]: anchor-noise-threshold.md
[BDP]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-decimation-pressure.md
