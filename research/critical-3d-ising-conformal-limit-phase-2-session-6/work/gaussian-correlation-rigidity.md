# One mixed Gaussian correlation selects the radial scaling index

Date: 2026-10-28, America/Los_Angeles. Seventh exploration batch,
starting at main bf302bbe86c31ecef94fc7b8ae8ce0ceb0f332eb.
The complete unit entry was reread. Other units are read-only.
These are author derivations, without independent review or a
claim of literature priority.

## 1. A single observable, and the obligations it does not remove

Throughout, the state is the prescribed critical free
nearest-neighbor Ising state on the original cubic lattice. Put
\[
 G(z)=\langle\sigma_0\sigma_z\rangle,\qquad
 F(R)=\sum_zG(z)e^{-|z|^2/(4R^2)},\qquad
 C(R)=\sum_{|z|_2\le R}G(z),
 \tag{GC1}
\]
and define the Gaussian-source linear observables with positive weights
\[
 M_R=\sum_xe^{-|x|^2/(2R^2)}\sigma_x,\qquad
 V_R=\mathbb E M_R^2,\qquad
 \mathcal R(R)=
 \frac{\mathbb E(M_RM_{2R})}{\sqrt{V_RV_{2R}}}.
 \tag{GC2}
\]
The sums are absolutely convergent. The means vanish, so the
last expression is their correlation coefficient. Multiplying
both probes by any positive field normalizer does not change it.
This observable concerns Gaussian test functions, not a Gaussian
law for the spins or their limit.

The following conditions are equivalent:

1. \(\mathcal R(R)\) has a limit as all real \(R\to\infty\).
2. \(F\) is regularly varying.
3. The original Euclidean cumulative mass \(C\) is regularly varying.

Any such limit and index necessarily satisfy
\[
 \boxed{
 \mathcal R_*=(4/5)^{(3-\rho)/2},\qquad
 \frac32\le\rho\le2,\qquad
 \rho=3-\frac{2\log\mathcal R_*}{\log(4/5)}.}
 \tag{GC3}
\]
In particular the limiting correlation must belong to
\([(4/5)^{3/4},(4/5)^{1/2}]\).
Convergence just at integer \(R\) is already sufficient; no
convergence of \(\mathcal R\), its index, or its fixed amplitude
is proved here.

The mechanism is specific to the mixed Gaussian convolution:
the two probes expose the third radius \(\sqrt{5/2}R\).
The logarithms of \(2\) and \(\sqrt{5/2}\) are incommensurate.
A bounded harmonic-increment argument then rules out a
nonconstant limiting scale profile. It is a two-step instance
of the classical bounded harmonic-function rigidity associated
with Choquet--Deny; the elementary proof needed here is included.

The same one observable also gives a fixed-amplitude criterion.
For a candidate \(\rho\in[3/2,2]\),
\[
 \boxed{
 \frac{C(R)}{R^\rho}\longrightarrow A\in(0,\infty)
 \quad\Longleftrightarrow\quad
 \int_1^\infty
 \log\frac{\mathcal R(R)}{(4/5)^{(3-\rho)/2}}
 \,\frac{dR}{R}
 \text{ converges to a finite real number}.}
 \tag{GC4}
\]
This is ordinary signed improper convergence. Absolute
integrability is a stronger sufficient condition. The right
side itself forces the correlation limit; it does not need that
limit as an additional premise. No angular covariance,
non-Gaussianity, or higher-law uniqueness follows from (GC3)--(GC4).

## 2. Mixed convolution retains the exact lattice error

For \(r>0\), completion of the square gives
\[
 \begin{split}
 \mathbb E(M_RM_{rR})
 &=
 \sum_zG(z)e^{-|z|^2/[2(1+r^2)R^2]}
 \sum_x
 e^{-(1+r^2)|x+z/(1+r^2)|^2/(2r^2R^2)}.
 \end{split}
 \tag{GC5}
\]
Set
\[
 s_r=\sqrt{(1+r^2)/2},\qquad
 A_{r,R}=(1+r^2)/(2r^2R^2).
 \tag{GC6}
\]
Poisson summation for the inner Gaussian, with its actual
possibly fractional center, gives
\[
 \sum_xe^{-A_{r,R}|x+z/(1+r^2)|^2}
 =(\pi/A_{r,R})^{3/2}(1+E_{r,R}(z)),
 \tag{GC7}
\]
where
\[
 E_{r,R}(z)=
 \sum_{k\ne0}
 e^{-\pi^2|k|^2/A_{r,R}}
 e^{2\pi i k\cdot z/(1+r^2)}.
 \tag{GC8}
\]
Paired terms make the expression real. For \(r=1,2\) and
\(R\ge1\), the product of three one-dimensional theta sums
bounds the absolute sum by
\[
 |E_{r,R}(z)|
 \le 7\exp\!\left[-\frac{2\pi^2r^2}{1+r^2}R^2\right].
 \tag{GC9}
\]
For example, for \(c\ge\pi^2\),
\(\sum_{m\ge1}e^{-cm^2}\le e^{-c}/(1-e^{-3c})\);
expanding the cube proves the constant seven.
Spatial positivity allows the same relative error after the
outer sum. Consequently
\[
 \mathbb E(M_RM_{rR})=
 (2\pi)^{3/2}R^3
 \left(\frac{r^2}{1+r^2}\right)^{3/2}
 F(s_rR)(1+\varepsilon_{r,R}),
 \tag{GC10}
\]
with \(\varepsilon_{r,R}\) bounded by (GC9).
The self-variance formula is the already established GP12:
\[
 V_R=\pi^{3/2}R^3F(R)(1+\varepsilon_{1,R}).
 \tag{GC11}
\]
Using (GC10) at \(r=2\), together with (GC11) at \(R,2R\),
there is a continuous real function \(\zeta\) such that
\[
 \log\mathcal R(e^t)
 =\frac32\log(4/5)+
 g(t+\alpha)-\frac12g(t)-\frac12g(t+\beta)+\zeta(t),
 \tag{GC12}
\]
where
\[
 g(t)=\log F(e^t),\quad
 \alpha=\tfrac12\log(5/2),\quad
 \beta=\log2,\quad
 d=\alpha-\beta/2=\tfrac12\log(5/4)>0,
 \qquad
 |\zeta(t)|\le K e^{-\pi^2e^{2t}}\quad(t\ge0).
 \tag{GC13}
\]
Thus the lattice error is absolutely integrable in logarithmic
radius. Its finite integral contributes to an amplitude
constant and must not be declared identically zero.

The established spatial/Fourier heat positivity GP6--GP8 gives
the exact bounds
\[
 0\le g'(t)\le3,\qquad t\in\mathbb R.
 \tag{GC14}
\]
No scaling limit is needed. In particular the heat part of
(GC12) is globally Lipschitz. The correlation is bounded away
from zero for large \(R\), since
\(1\le F(vR)/F(R)\le v^3\), and is at most one by
Cauchy--Schwarz.

## 3. An elementary bounded harmonic-increment lemma

Let \(f:\mathbb R\to\mathbb R\) be globally Lipschitz and suppose
\[
 f(t+\alpha)-\tfrac12f(t)-\tfrac12f(t+\beta)=D
 \quad\text{for every }t\in\mathbb R,
 \tag{GC15}
\]
where \(\alpha/\beta\) is irrational and \(\beta>0\).
Then \(f(t)=\rho t+c\), with
\(\rho(\alpha-\beta/2)=D\).

Here is a proof that does not require differentiating \(f\).
For each fixed \(h\), its increment
\[
 u_h(t)=f(t+h)-f(t)
 \tag{GC16}
\]
is bounded and continuous and obeys
\[
 u_h(t)=\tfrac12u_h(t-\alpha)
             +\tfrac12u_h(t+\beta-\alpha).
 \tag{GC17}
\]
Iterating \(n\) times gives
\[
 u_h(t)=\sum_{k=0}^n p_n(k)
                   u_h(t-n\alpha+k\beta),\qquad
 p_n(k)=2^{-n}\binom nk.
 \tag{GC18}
\]
Compare the same expression for \(u_h(t+\beta)\).
Extend \(p_n\) by zero outside \(\{0,\ldots,n\}\). Its
unimodality yields
\[
 \begin{split}
 |u_h(t+\beta)-u_h(t)|
 &\le \|u_h\|_\infty
       \sum_{k\in\mathbb Z}|p_n(k-1)-p_n(k)|\\
 &=2\|u_h\|_\infty\max_k p_n(k)
 \le K\|u_h\|_\infty n^{-1/2}.
 \end{split}
 \tag{GC19}
\]
The final bound is the elementary central binomial coefficient
estimate, also obtained by Stirling's inequalities.
Letting \(n\to\infty\) proves that \(\beta\) is a period.
Equation (GC17) then makes \(\alpha\) a period as well.
The group generated by these periods is dense, so continuity
makes \(u_h\) constant.

Thus every increment of \(f\) is independent of its base
point. These increments are continuous and additive in \(h\),
so equal \(\rho h\). This proves the lemma. For the constants
in (GC13), irrationality follows directly from unique prime
factorization: a rational relation between
\(\tfrac12\log(5/2)\) and \(\log2\) would equate a nontrivial
power of five with a power of two.

## 4. A correlation limit selects every heat ratio

Assume \(\mathcal R(R)\to r_*>0\). For any sequence
\(t_j\to\infty\), the functions
\[
 f_j(s)=g(t_j+s)-g(t_j)
 \tag{GC20}
\]
vanish at zero and have Lipschitz constant at most three.
Arzela--Ascoli and a diagonal argument give a subsequence
converging uniformly on every compact interval to a globally
Lipschitz \(f\).

Apply (GC12) at \(t_j+s\), for each fixed real \(s\).
The full correlation limit and the vanishing lattice error give
\[
 f(s+\alpha)-\tfrac12f(s)-\tfrac12f(s+\beta)
 =D,\qquad
 D=\log r_*-\tfrac32\log(4/5).
 \tag{GC21}
\]
The lemma makes \(f(s)=\rho s\), with \(\rho=D/d\).
This value is independent of both the sequence and the
subsequence. Compactness therefore implies convergence of the
whole family of translates:
\[
 \sup_{|s|\le L}|g(t+s)-g(t)-\rho s|
 \longrightarrow0
 \quad\text{for every }L<\infty.
 \tag{GC22}
\]
Exponentiating proves regular variation of \(F\). Solving
\(D=\rho d\) gives the relation in (GC3).

Initially (GC14) only puts \(\rho\in[0,3]\). The actual
infrared bound gives \(F(R)\le KR^2\), hence \(\rho\le2\).
The susceptibility record theorem SH4 supplies arbitrarily
large dyadic \(R\) with
\[
 F(R)\ge e^{-3/4}\chi_R\ge cR^{3/2}.
 \tag{GC23}
\]
If \(\rho<3/2\), regular variation implies
\(F(R)=o(R^{3/2})\), contradicting these scales. To see the
last implication without a separate Tauberian assumption,
choose \(\rho<s<3/2\), use
\(F(2R)/F(R)\le2^s\) eventually, and iterate, with
monotonicity between dyadic radii. Thus \(\rho\ge3/2\).

The already proved RM25--RM32 now apply with positive index:
\[
 C\text{ is regularly varying with index }\rho,\qquad
 \frac{F(R)}{C(R)}\longrightarrow
 K_\rho:=2^\rho\Gamma(1+\rho/2).
 \tag{GC24}
\]
Conversely regular variation of \(C\) gives that of \(F\) by
the same positive-measure result. Substitution in (GC12)
gives the correlation limit. This proves all equivalences
and the actual index interval in Section 1.

The interpolation needed to use integer radii is finite:
\[
 |\log\mathcal R(R)-\log\mathcal R(S)|
 \le6|\log(R/S)|
      +K e^{-\pi^2\min(R,S)^2},\qquad R,S\ge1.
 \tag{GC25}
\]
This follows from (GC12)--(GC14); the coefficients of the
three \(g\) terms have total absolute value two. Take
\(S=\lfloor R\rfloor\) to pass an integer-radius limit to
all real radii. Fixed-ratio subsequences, including dyadic
ones, do not have vanishing logarithmic gaps and are not
covered by this step.

## 5. The same observable retains the signed amplitude drift

Fix a prospective \(\rho\), and write
\[
 u(t)=g(t)-\rho t,\qquad
 e_\rho(t)=
 \log\frac{\mathcal R(e^t)}
                 {(4/5)^{(3-\rho)/2}},
 \qquad
 \mathcal H_\rho(t)=
 \int_0^\alpha u(t+s)\,ds
 -\frac12\int_0^\beta u(t+s)\,ds.
 \tag{GC26}
\]
The symbol \(\mathcal H_\rho\) here is a deterministic
log-radius average; it is unrelated to FK relative entropy.
By (GC12) and ordinary differentiation of these integrals,
\[
 \mathcal H_\rho'(t)
 =u(t+\alpha)-\tfrac12u(t)-\tfrac12u(t+\beta)
 =e_\rho(t)-\zeta(t).
 \tag{GC27}
\]
This is an exact identity with the actual lattice correction.

First suppose \(F\) is regularly varying with index \(\rho\).
Uniform convergence of its logarithmic ratios on fixed compact
intervals follows here from (GC14), or directly from (GC22).
Therefore
\[
 \mathcal H_\rho(t)-d\,u(t)\longrightarrow0.
 \tag{GC28}
\]
Indeed each integral in (GC26) may replace \(u(t+s)\) by
\(u(t)+o(1)\) uniformly over its fixed interval.
Integrating (GC27) gives the explicit drift formula
\[
 \begin{split}
 \log\frac{F(e^T)}{e^{\rho T}}
 &=
 \frac1d\left[
 \mathcal H_\rho(0)
 +\int_0^T e_\rho(t)\,dt
 -\int_0^\infty\zeta(t)\,dt
 \right]+o(1).
 \end{split}
 \tag{GC29}
\]
Thus a limiting correlation chooses the exponent, while the
signed accumulation of its error still determines the slow
amplitude. A small error at each scale need not have a
convergent integral.

Now suppose only that the integral of \(e_\rho\) converges
as a finite signed improper integral. Since \(\zeta\) is
integrable, so does the integral of
\[
 q_\rho(t)=
 u(t+\alpha)-\tfrac12u(t)-\tfrac12u(t+\beta).
 \tag{GC30}
\]
This function is uniformly Lipschitz by (GC14).
It follows that \(q_\rho(t)\to0\). Explicitly, if its
absolute value exceeded a fixed \(\epsilon\) at arbitrarily
late times, the Lipschitz bound would preserve its sign
and magnitude at least \(\epsilon/2\) on a one-sided interval
of fixed positive length. The corresponding integral would
violate the Cauchy property of the convergent improper
integral. Hence \(e_\rho(t)\to0\) as well.

Section 4 then gives regular variation with precisely this
\(\rho\). Equation (GC29) implies that \(u(T)\) converges
to a finite real number. Conversely, if
\(F(R)/R^\rho\to A_F\in(0,\infty)\), then
\(\mathcal H_\rho(T)\to d\log A_F\), and (GC27) gives
convergence of the signed integral. Finally (GC24), including
its amplitude form, proves (GC4).

When the integral converges, the constant is explicitly
\[
 A_F=\exp\!\left\{\frac{
 \mathcal H_\rho(0)+\int_0^\infty e_\rho(t)\,dt
                    -\int_0^\infty\zeta(t)\,dt}{d}\right\},
 \qquad
 A=A_F/K_\rho.
 \tag{GC31}
\]
This formula is a criterion using the actual infinite-state
observables. It is not a computed amplitude.

The slowly oscillating positive-definite covariance example
in RM40--RM41 has a convergent correlation (GC2) but a
nonconvergent amplitude. That example is not an Ising state.
It illustrates the necessity of the signed integral, which
has not been controlled in the actual model.

## 6. Pressure V3 reduces to one variance and this one correlation

Retain the original pressure normalizer
\[
 b(a)=P^{-1}(a^3),\qquad
 v_a(r)=
 \operatorname{Var}\!\left[
 b(a)\sum_xe^{-|ax|^2/(2r^2)}\sigma_x\right].
 \tag{GC32}
\]
There is an equivalent replacement for the existing V3
assumption:
\[
 \boxed{
 v_a(1)\longrightarrow v_1\in(0,\infty)
 \quad\text{and}\quad
 \mathcal R(1/a)\text{ has a limit}.}
 \tag{GC33}
\]
To prove sufficiency, Section 4 gives the index \(\rho\).
The exact variance ratio from (GC11) then yields, for
every fixed \(r>0\),
\[
 \frac{v_a(r)}{v_a(1)}
 \longrightarrow r^{3+\rho}=r^{2q},
 \qquad q=(3+\rho)/2.
 \tag{GC34}
\]
In particular V3 follows at radii \(1,2,3\).
The absolute radius-one variance identity also gives
\[
 b(1/R)^2
 \sim\frac{v_1}{\pi^{3/2}R^3F(R)},
 \tag{GC35}
\]
so \(b\) is regularly varying at zero with index \(q\).
Conversely, V3 gives regular variation of \(b\) by the
existing elementary PD7--PD13 two-ratio argument.
Using its positive radius-one limit in (GC11) then makes
\(F\) regularly varying, and Section 4 gives (GC33).
Only that scalar part of the prior PD theorem is used;
its separate rotation and endpoint premises are not adopted.

More generally, for fixed centered Gaussian radii \(r,s>0\),
the same convolution calculation gives
\[
 \mathbb E\big[\Psi_a(\psi_r)\Psi_a(\psi_s)\big]
 \longrightarrow
 v_1 (rs)^q
       \left(\frac{2rs}{r^2+s^2}\right)^\Delta,
 \qquad
 \Delta=3-q=(3-\rho)/2.
 \tag{GC36}
\]
This determines this centered radial family of second
moments. It does not determine displaced or angular
covariances, nor joint laws from their second moments.
The scalar pressure index, under these premises, is
\(p=3/q\) by monotone inversion, exactly as in PD.

If additionally the signed integral in (GC4) converges,
then (GC35) fixes the amplitude:
\[
 \frac{b(a)}{a^q}\longrightarrow
 \left(\frac{v_1}{\pi^{3/2}A_F}\right)^{1/2}
 \in(0,\infty).
 \tag{GC37}
\]
Alternatively, without pressure normalization, (GC4) is
equivalent to a finite positive limit of
\(\operatorname{Var}(a^qM_{1/a})=\pi^{3/2}A_F+o(1)\)
for \(q=(3+\rho)/2\).
The actual correlation limit, positive pressure variance,
and signed integral are distinct unproved targets.

## 7. Sources, scope, and the next actual estimate

* [gaussian-variance-phase.md](gaussian-variance-phase.md),
  blob 0a994dffdc2a1ed813644bd864d456008da95671,
  GP3--GP12: positive spatial/Fourier heat bounds and the
  original lattice self-convolution. Section 2 extends
  that computation to mixed widths.
* [radial-mass-normalization.md](radial-mass-normalization.md),
  blob 3bb1e2c10b00ee658e79d4d845d137c095d43ffb,
  RM25--RM32: the already proved positive-measure
  Tauberian equivalence and its exact constants;
  RM40--RM41: the explicitly non-Ising amplitude example.
* [susceptibility-history-records.md](susceptibility-history-records.md),
  blob 4c19736b33f600e1bc1d1c208953879679452b04:
  the actual critical mass record floor used solely to
  restrict the index in (GC23). A positive-density
  improvement is unnecessary for this implication.
* Session 2,
  [pressure-dilation.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-dilation.md),
  blob bc76f3acf0a65e1aeb5bafbab5239ff8e503b251,
  PD7--PD13: V3 implies scalar regular variation by
  exact dilation and two independent ratios.
  Its separate angular-covariance claims are not inputs.
* The bounded harmonic-function principle is classical.
  Frisch--Hartman--Tamuz--Vahidi Ferdowsi,
  [Choquet--Deny groups and the infinite conjugacy class property](https://tamuz.caltech.edu/papers/choquet.pdf),
  introduction and Section 1.1, records the classical
  abelian rigidity and the relevant adapted-measure
  distinctions. No group-classification theorem is
  needed here: (GC16)--(GC19) prove the complete
  two-step real-variable lemma directly.

The new task is concrete: prove Cauchy control for the
single actual normalized mixed Gaussian correlation,
and then control the signed integral of its logarithmic
defect. Integer radii suffice for the first task. Its
solution would establish radial regular variation; a
positive pressure variance is still required for V3,
and the signed integral is still required for fixed
amplitude. These statements do not solve either task
by assuming an isotropic continuum prior.

## Eighth-batch continuation

[Finite Gaussian correlation certificates](finite-gaussian-correlation-certificates.md)
now replaces the actual correlation by finite free-box observables
on a sparse logarithmic radius schedule. Explicit source tails,
free/wired variance gaps and midpoint quadrature give a summable
total replacement error. The signed amplitude integral is therefore
equivalent to a signed series of those finite observables.
The series' convergence and a positive pressure-variance limit remain
unproved; no numerical or polynomial-complexity certificate is claimed.

## Thirteenth-batch continuation

[Gaussian renewal and drift](gaussian-renewal-drift.md) quantifies
the stronger absolute-error branch. If the actual logarithmic
mixed-correlation error is in \(L^1(d\log R)\), an explicit
nonvanishing Fourier multiplier pays absolutely integrable drift
after every fixed Gaussian smoothing in log radius, and GD20
gives a modulus for the actual unsmoothed amplitude. GD23--GD27
give an equivalent absolute finite-certificate series on
\(t_k=k^{1/3}\). The original-model premise is not proved.
GD28--GD53 also construct a fixed positive, coordinate covariance
reflection-positive Gaussian example with fixed amplitude and
integrable error and error derivative, but infinite unsmoothed
absolute drift. This is a different model and only blocks that
structural shortcut; the signed criterion above is unchanged.
