# Completing standardized block observations beyond analytic nonlinearities

Date: 2026-10-29, America/Los_Angeles. Sixteenth exploration batch.
Starting main: 63f1f2ecbcafe84f1d4dcbc75f06dc486e6cc676.
Status: author derivations from the inherited inputs specified below;
not independently reviewed or formally verified. No priority claim.
The root guide and complete unit ENTRY were read.

## 1. The additional completion mechanism

[SBR] proves standardized-erf projection for block radii
\(L_R=o(T_R)\), where
\(T_R=\log\log\log(e^{e^e}+R)\). Its fixed-degree packet theorem
is considerably more general than that particular nonlinearity.
This note completes it in two steps.

First, a positive bandlimited approximate identity approximates
bounded uniformly continuous derivatives. Its entire extension
has an explicit absolute Taylor budget, so the existing sparse
packet theorem applies. Second, conditional FK martingales
compare the field of an observation error with the field of a
monotone primitive dominating its derivative. The latter field
is controlled by its *actual endpoint response integral*.
This pays a tail cutoff and extends the theorem to every odd
\(C^1\), globally Lipschitz real function, including derivatives
that are not uniformly continuous on the entire real line.

Nonsmooth clipping requires a further distinction. A condition
excluding response mass near its clipping threshold suffices
for that fixed threshold. Without such a condition, averaging
the threshold pays the discontinuity directly. Sharp clipped
observations on the larger \(o(T_R)\) blocks therefore have
unconditional whole-field and complete-source comparison when
the external threshold is sampled from a fixed interval in
\((1,\infty)\). There are also deterministic good thresholds,
and they can be selected to approach any prescribed threshold
greater than one. This does not prove the assertion at every
prescribed fixed threshold.

All conclusions are within one actual critical free law.
The uniform range is the normalized family of [GOP]/session 7
[CIP], \(g\in[0,\infty]\), with the pure-quartic endpoint at zero
and the original critical nearest-neighbor Ising law at infinity.
Write \(z,G_g,\mu_g,\ell_g\) for its normalized physical spin,
covariance, law, and endpoint functional. For a nonnegative
probability kernel p supported in \(B_L\), put
\[
 M_x=\sum_up(u)z_{x+u},\quad v=\mu_g(M_0^2),\quad
 O_{p,\psi,x}=\sqrt v\,\psi(M_x/\sqrt v),\quad
 \Phi_R^\psi=V_{R,g}^{-1/2}\sum_xO_{p,\psi,x}\delta_{x/R}.
 \tag{SOC1}
\]
The actual physical reference variance \(V_{R,g}\) and
\(\mathscr H_{-6}\) are those of SBR17 and [LD].
The calibrated scalar is
\(a_{g,p,\psi}=\ell_g(O_{p,\psi,0})\).
It can vary with all parameters.

The adopted inputs are SBR5--SBR7's positive response measure
\(\nu_{g,p}\), SBR18--SBR20's fixed-degree field projection,
and OSC8--OSC14's color contraction and Gaussian source bounds.
In particular \(\nu_{g,p}\) is a symmetric probability with
\(\int s^2\nu_{g,p}(ds)\le1\), and for odd Lipschitz \(\psi\)
\[
 a_{g,p,\psi}=\int\psi'(s)\nu_{g,p}(ds),\qquad
             |a_{g,p,\psi}|\le\|\psi'\|_\infty.
 \tag{SOC2}
\]
Its density makes the almost-everywhere derivative meaningful.
The physical block law is not replaced by a Gaussian law.

## 2. Bandlimited approximation gives a uniform Taylor budget

Let h be a real bounded even uniformly continuous function,
\(\|h\|_\infty\le D\), and let \(\psi(s)=\int_0^sh(t)\,dt\).
Use the positive even kernel
\[
 K(s)=c\left(\frac{\sin(s/4)}{s/4}\right)^4,\quad
 \int_{\mathbb R}K(s)\,ds=1,\qquad
 K_B(s)=B K(Bs),\quad h_B=K_B*h .
 \tag{SOC3}
\]
The value at zero is defined by continuity. All assertions
needed here follow directly from this formula.
The kernel is nonnegative and \(K(s)\le C(1+|s|)^{-4}\).
If \(\omega\) is a common derivative modulus, truncated above
by \(2D\), then
\[
 \|h_B-h\|_\infty\le
 \eta_\omega(B):=\int K(t)\omega(|t|/B)\,dt
                    \longrightarrow0 .
 \tag{SOC4}
\]
For example a common Hölder modulus of exponent
\(0<\alpha\le1\) gives \(C B^{-\alpha}\).
Positivity also gives \(\|h_B\|_\infty\le D\), and h_B is even.

Here is a direct entire-function bound, avoiding a Fourier
representation premise on h. The elementary sine estimate gives
\[
 |K(x+iy)|\le C e^{|y|}(1+|x|)^{-4}.
\]
Consequently \(h_B(z)=\int K_B(z-t)h(t)\,dt\) defines an entire
function with
\[
 |h_B(x+iy)|\le C D e^{B|y|},\qquad
 h_B(s)=\sum_{j\ge0}c_{2j}s^{2j},\quad
 |c_{2j}|\le C D\frac{(eB)^{2j}}{(2j)!}.
 \tag{SOC5}
\]
Holomorphy follows by local domination of the integral.
For the coefficient bound use Cauchy's estimate on the circle
of radius \(n/B\), then \(n!\le n^n\); the constant term is
bounded separately. These estimates are common for the entire
bounded h-class, not just for Fourier transforms of measures.

Let \(\psi_B(s)=\int_0^s h_B(t)\,dt\), and truncate its Taylor
series at degree \(2J+1\). In physical variables the truncation is
\[
 P_{B,J}(M)=
 \sum_{j=0}^J\frac{c_{2j}}{2j+1}\frac{M^{2j+1}}{v^j}.
 \tag{SOC6}
\]
For every fixed Gaussian exponent r its absolute derivative
tail is bounded by
\[
 C D\,\Delta_r(eB,J),\qquad
 \Delta_r(b,J)=
 \left\|\sum_{j>J}\frac{(bN)^{2j}}{(2j)!}\right\|_{L^r(N)},
                 \quad N\sim N(0,1).
 \tag{SOC7}
\]
It tends to zero at fixed B by domination with \(\cosh(eBN)\).
This auxiliary Gaussian calculation pays the actual interacting
moments through MBO5--MBO9, exactly as in SBR24.
The polynomial approximants are never exponentiated.

SBR20, the real derivative error SOC4, and SOC7 therefore give
for every fixed \(q<\infty\)
\[
 \begin{split}
 &\|\Phi_R^\psi-a_{g,p,\psi}\Phi_R^z\|_
                                      {L^q(\mathscr H_{-6})}\\
 &\quad\le C_q\{\eta_\omega(B)+D\Delta_{r(q)}(eB,J)\}
       +C_{B,J,q,D}e^{C_{J,q}(1+L)-c_qT_R}.
 \end{split}
 \tag{SOC8}
\]
Here \(r(q)\) is a fixed even integer at least \(\max(q,2)\);
the final term is used in SBR20's admitted fixed-J range.
First choose B, then J, then R. Thus \(L_R=o(T_R)\) gives
projection uniformly over a bounded derivative class with one
global modulus of continuity. The coefficients of h_B may
change with g, p, R, or the chosen member of that class.
Their common SOC5 bounds are all that the finite polynomial
step uses.

## 3. A response-weighted domination principle

The next comparison is independent of analytic approximation.
Let \(\psi,\widetilde\psi\) be odd Lipschitz functions and let
b be a nonnegative even bounded measurable function satisfying
\[
 |\psi'(s)-\widetilde\psi'(s)|\le b(s)
       \quad\hbox{for almost every }s,\qquad
                       H(s)=\int_0^s b(t)\,dt .
 \tag{SOC9}
\]
The primitive H is odd and nondecreasing. Absolute continuity
gives
\[
 |(\psi-\widetilde\psi)(t)-(\psi-\widetilde\psi)(s)|
                         \le H(t)-H(s),\qquad s\le t.
 \tag{SOC10}
\]

Condition on the actual radii and FK bonds and reveal the
independent fair cluster colors in a fixed order. The block
average is an affine function of those colors, with nonnegative
cluster coefficients
\(b_{x,C}^{\,p}=\sum_{u:x+u\in C}p(u)r_{x+u}\).
For an odd block function F write its Doob difference as
\(D_CF_x=\epsilon_C A_{x,C}^F\), where the amplitude is
predictable. Conditional expectation over unrevealed colors
and SOC10 show
\[
 |A_{x,C}^{\,O_{p,\psi}-O_{p,\widetilde\psi}}|
                  \le A_{x,C}^{\,O_{p,H}},\qquad
              A_{x,C}^{\,O_{p,H}}\ge0.
 \tag{SOC11}
\]
Global color reversal makes the conditional means of all
these odd functions zero. Martingale orthogonality therefore
gives, for finite arbitrary real weights w,
\[
 \mu_g\left|\sum_xw_x
       (O_{p,\psi,x}-O_{p,\widetilde\psi,x})\right|^2
 \le
 \mu_g\left|\sum_x|w_x|O_{p,H,x}\right|^2 .
 \tag{SOC12}
\]
There is no FKG assumption on the error, and its derivative
can change sign. Positivity is used for the dominating
primitive and the nonnegative averaging kernel.
Finite sums followed by the OSC moment bound pay infinite
Schwartz sums and infinite-volume limits.

For completeness this controls the same whole-field space.
The Hermite functions satisfy
\[
 |h_\alpha(x)|\le
 C(1+|\alpha|)^4\langle x\rangle^{-6},\qquad
 \sum_\alpha(1+|\alpha|)^{-12}(1+|\alpha|)^8<\infty .
 \tag{SOC13}
\]
The first inequality follows from Sobolev embedding applied
to \(\langle x\rangle^6h_\alpha\), whose \(H^2\) norm is at
most \(C(1+|\alpha|)^4\); the second uses the \(O(n^2)\)
multiplicity in dimension three. The positive profile
\(f_*=\langle x\rangle^{-6}\) belongs to the weighted test
space of OSC13. Projection for it follows from smooth cutoff
approximation in that norm. SOC12 and SOC13 imply
\[
 \|\Phi_R^\psi-\Phi_R^{\widetilde\psi}\|_
                                  {L^2(\mathscr H_{-6})}
                    \le C\|\Phi_R^H(f_*)\|_2,\qquad
 |a_{g,p,\psi}-a_{g,p,\widetilde\psi}|
                         \le\int b\,d\nu_{g,p}.
 \tag{SOC14}
\]

If b is bounded and uniformly continuous, SOC8 projects H.
Thus its field can be made small when its *response integral*
\(\int b\,d\nu_{g,p}\) is small, even when \(\|b\|_\infty\)
is not small. More precisely, along \(L_R=o(T_R)\), for
fixed bounded smooth approximation data,
\[
 \limsup_R
 \|(\Phi_R^\psi-a_{g,p,\psi}\Phi_R^z)
       -(\Phi_R^{\widetilde\psi}
                         -a_{g,p,\widetilde\psi}\Phi_R^z)\|_
                                  {L^2(\mathscr H_{-6})}
 \le C\limsup_R\int b\,d\nu_{g,p}.
 \tag{SOC15}
\]
This also holds uniformly over approximation classes with
common derivative bounds and continuity moduli.
All fixed higher field moments are uniformly bounded by OSC.
Interpolation consequently upgrades a vanishing SOC15
bound to every fixed \(L^q(\mathscr H_{-6})\).

The useful completion criterion is now explicit: find odd
approximants with bounded uniformly continuous derivatives
and nonnegative even uniformly continuous majorants b for
their derivative errors, with response integrals tending
uniformly to zero in the order of limits just described.
This is weaker than convergence in the global Lipschitz norm.
It is not merely convergence of the ordinary physical
expectation of the derivative.

## 4. Every odd \(C^1\) globally Lipschitz observation is covered

Suppose \(\psi\) is odd and \(C^1\), with
\(\|\psi'\|_\infty\le D\). Let \(\chi_A\) be an even smooth
cutoff equal to one on \([-A,A]\), equal to zero outside
\([-A-1,A+1]\), and taking values in \([0,1]\).
Set
\[
 \psi_A'(s)=\chi_A(s)\psi'(s),\quad \psi_A(0)=0,\qquad
 b_A(s)=D(1-\chi_A(s)),\qquad
            \int b_A\,d\nu_{g,p}\le D A^{-2}.
 \tag{SOC16}
\]
Both derivatives needed for SOC8 are bounded and uniformly
continuous. The last bound is SBR5, uniform in every model
and every block kernel. SOC15 pays the discarded tail.
Letting first R and then A tend to infinity proves
\[
 \boxed{\quad
 L_R=o(T_R)\ \Longrightarrow\
 \|\Phi_R^\psi-a_{g,p,\psi}\Phi_R^z\|_
                                 {L^q(\mathscr H_{-6})}
                      \longrightarrow0,\quad q<\infty .
 \quad}
 \tag{SOC17}
\]
The conclusion is uniform over g, positive kernels in
\(B_{L_R}\), and any class of odd \(C^1\) functions whose
derivatives are uniformly bounded and equicontinuous on
each compact interval. Their derivatives need not have
Fourier representations or one common global continuity
modulus. A single fixed odd globally Lipschitz \(C^1\)
function meets these hypotheses automatically.

The coefficient need not be nonzero. One useful sufficient
condition is \(0\le\psi'\le D\) everywhere and
\(\psi'\ge d>0\) on \([-K,K]\), with \(K>1\).
Then SOC2 gives \(a_{g,p,\psi}\ge d(1-K^{-2})\), uniformly.
This includes many fixed-strength smooth saturations and
permits calibration or own-variance normalization without
requiring convergence of their coefficients.

## 5. A precise fixed-threshold criterion for sharp clipping

Write
\[
 C_K(s)=\max\{-K,\min\{s,K\}\},\qquad K>1.
\]
Choose a nonnegative even smooth probability mollifier
\(\eta_\epsilon\), supported on \([-\epsilon,\epsilon]\), and
define
\[
 (C_{K,\epsilon})'
      =\eta_\epsilon*\mathbf1_{(-K,K)},\quad
 C_{K,\epsilon}(0)=0,\qquad
 |C_K'-C_{K,\epsilon}'|
          \le\mathbf1_{\{\,||s|-K|<\epsilon\,\}}
                  \quad\hbox{almost everywhere}.
 \tag{SOC18}
\]
The smoothed family has derivative between zero and one.
At each fixed \(\epsilon>0\) it has a common continuity
modulus, independently of K in a fixed compact interval.

A smooth even majorant of the indicator in SOC18 can be
chosen at most one and supported on
\(\{||s|-K|<2\epsilon\}\). SOC15 therefore proves sharp
clipping projection at a prescribed K along any model/kernel
path satisfying
\[
 \boxed{\qquad
 \lim_{\epsilon\downarrow0}\limsup_{R\to\infty}
 \nu_{g_R,p_R}\{s:||s|-K|\le2\epsilon\}=0 .
 \qquad}
 \tag{SOC19}
\]
The radius requirement remains \(L_R=o(T_R)\).
This condition concerns the endpoint response law, not the
ordinary magnetization distribution.

For example, if \(\nu_{g_R,p_R}\) converges weakly to \(\nu\)
and \(\nu\{-K,K\}=0\), then SOC19 follows by the closed-set
bound. The clipping coefficient also converges to
\(\nu((-K,K))\). SBR5 makes the response measures uniformly
tight, so every sequence has a response-convergent
subsequence. On that subsequence the conclusion holds at
every \(K>1\) except the at most countable set of absolute
values of atoms of its response limit. This is a subsequence
statement, not full-mesh convergence of the response law.

The moment bounds alone do not prove SOC19 at all K.
Uniform Gaussian moment domination of probability measures
allows atoms, and the finite-block response densities can
concentrate as the blocks change. No uniform density bound
or anti-concentration theorem is inserted here.

## 6. Averaging the threshold pays the discontinuity unconditionally

Fix \(I=[K_0,K_1]\) with \(1<K_0<K_1<\infty\), and
\(0<\epsilon<K_0/2\). Define the odd monotone band primitive
\[
 H_{K,\epsilon}(s)=
       \int_0^s\mathbf1_{\{K-\epsilon<|t|<K+\epsilon\}}\,dt .
\]
It dominates the derivative error in SOC18. In the same
conditional color filtration as Section 3 its Doob
amplitudes satisfy, pointwise in the revealed colors,
\[
 0\le A_{x,C}^{\,O_{p,H_{K,\epsilon}}}
                       \le b_{x,C}^{\,p},\qquad
 \int_I A_{x,C}^{\,O_{p,H_{K,\epsilon}}}\,dK
                       \le2\epsilon\,b_{x,C}^{\,p}.
 \tag{SOC20}
\]
Indeed, at each real t the set of thresholds whose band
contains t has length at most \(2\epsilon\).
Integrate the corresponding increment before averaging
the unrevealed colors. No block-density estimate is needed.

For finite weights w put \(B_C=\sum_x|w_x|b_{x,C}^{\,p}\).
By SOC11 and SOC20,
\[
 \begin{split}
 \int_I\left|\sum_xw_x
 A_{x,C}^{\,O_{p,C_K}-O_{p,C_{K,\epsilon}}}\right|^2dK
 &\le
 B_C\int_I\sum_x|w_x|
               A_{x,C}^{\,O_{p,H_{K,\epsilon}}}\,dK\\
 &\le2\epsilon B_C^2 .
 \end{split}
 \tag{SOC21}
\]
Summing martingale differences and averaging the environment
turns \(E\sum_CB_C^2\) into
\(\mu_g(\sum_x|w_x|M_x)^2\). Positive convolution and the
physical covariance envelope then give
\[
 \begin{split}
 \int_I\|\Phi_R^{C_K}-\Phi_R^{C_{K,\epsilon}}\|_
                                  {L^2(\mathscr H_{-6})}^2dK
                             &\le C\epsilon,\\
 \int_I|a_{g,p,C_K}-a_{g,p,C_{K,\epsilon}}|^2dK
                             &\le2\epsilon .
 \end{split}
 \tag{SOC22}
\]
The second line uses SOC2, the pointwise derivative bound
at most one, and Fubini over the same threshold band.
The first line holds at every R and every block radius;
only its subsequent projection step needs \(L_R=o(T_R)\).

Put \(Z_R^K=\Phi_R^{C_K}-a_{g,p,C_K}\Phi_R^z\).
Combining SOC22 with the smoothed theorem gives the explicit
two-stage bound
\[
 \left(\frac1{|I|}\int_I\|Z_R^K\|_
                      {L^2(\mathscr H_{-6})}^2dK\right)^{1/2}
 \le C\sqrt{\epsilon/|I|}
 +\sup_{K\in I}
 \|\Phi_R^{C_{K,\epsilon}}
       -a_{g,p,C_{K,\epsilon}}\Phi_R^z\|_
                                  {L^2(\mathscr H_{-6})}.
 \tag{SOC23}
\]
For the final term SOC8 supplies its frequency/degree
budget, with a derivative modulus depending on \(\epsilon\).
First fix \(\epsilon\), then take the observation-scale
limit, then let \(\epsilon\) tend to zero.
The uniform OSC higher moments permit interpolation on
the product of the threshold and physical probability spaces.
For every fixed \(q<\infty\),
\[
 \boxed{\quad
 L_R=o(T_R)\ \Longrightarrow\
 \sup_{\substack{g\in[0,\infty]\\p\subset B_{L_R}}}
 \left(\frac1{|I|}\int_I
    \mu_g\|Z_R^K\|_{-6}^q\,dK\right)^{1/q}
                                  \longrightarrow0 .
 \quad}
 \tag{SOC24}
\]
The supremum is *outside* the threshold integral.
This does not produce one threshold that works uniformly
for all possible changing models and kernels.

## 7. Complete experiments retain the external threshold

Sample K uniformly from I, independently of the actual
physical law. Keep K as part of the observed experiment.
For finitely many fixed Schwartz profiles and source
parameters in a compact real set, let
\[
 A_K=\sum_jt_j\Phi_R^{C_K,p_j}(f_j),\qquad
 B_K=\sum_jt_j a_{g,p_j,C_K}\Phi_R^z(f_j).
\]
The same threshold can be shared by all the observations;
independently sampled thresholds are paid in the same way.
Normalize the physical law exactly conditional on K:
\[
 Q_A(dK,dz)=\frac{\mathbf1_I(K)dK}{|I|}
       \frac{e^{A_K(z)}\mu_g(dz)}{\mu_g e^{A_K}},
 \qquad Q_B\ \hbox{defined in the same way}.
\]
Clipping and its smoothed version have coordinate Lipschitz
constants at most p, and \(0\le a_{g,p,C_K}\le1\).
OSC therefore gives a common Gaussian likelihood envelope
for every K, every block radius, and every fixed source
compact. If
\(e_q=\|A_K-B_K\|_{L^q(dK/|I|\otimes\mu_g)}\), then
the exact normalization calculation of SBR27 gives
\[
 \begin{split}
 \|Q_A-Q_B\|_{\rm TV}
 +\frac1{|I|}\int_I
      |\log\mu_g e^{A_K}-\log\mu_g e^{B_K}|\,dK
                                  &\le C e_2,\\
 D(Q_A\Vert Q_B)+D(Q_B\Vert Q_A)&\le C e_4^2 .
 \end{split}
 \tag{SOC25}
\]
For the second line apply the conditional interpolation
identity at each K, then Cauchy--Schwarz over K.
SOC24 makes both errors vanish. These are full
configuration laws jointly with the retained threshold,
not just magnetic-coordinate marginals.
If instead the entire joint experiment is normalized
after multiplication by \(e^{A_K}\), the same bounds follow
directly from its common exponential moments.

The finite generating functions and every fixed source
derivative converge on compact complex sets in threshold
\(L^1\). Domination uses the real Gaussian envelope and
Cauchy's formula; complex logarithms across zeros are not
used. Hölder transfers the whole-field comparison to
the actual real-source tilted experiments. The same
arguments apply without threshold averaging to SOC17,
and to fixed sharp clipping when SOC19 is supplied.

## 8. Own variance and deterministic choices of sharp threshold

The coefficient lower bound is uniform:
\(a_{g,p,C_K}\ge c_I:=1-K_0^{-2}>0\).
For own-variance normalization a finite-R lower bound
can also be paid. SBR4--SBR5, before the remote endpoint
limit, give
\[
 \mu_g(O_{p,C_K,x}z_y)
              \ge c_I\sum_up(u)G_g(x+u,y).
\]
Because the reference profile \(f_0\) is nonnegative,
and the linear averaging error is \(O(L/R)\),
\[
 \begin{split}
 \operatorname{Cov}(\Phi_R^{C_K}(f_0),\Phi_R^z(f_0))
                              &\ge c_I(1-CL/R),\\
 \sigma_{R,K}:=\|\Phi_R^{C_K}(f_0)\|_2
                              &\ge c_I(1-CL/R),\\
 |\sigma_{R,K}-a_{g,p,C_K}|
                              &\le\|Z_R^K(f_0)\|_2 .
 \end{split}
 \tag{SOC26}
\]
The linear error follows from translation of \(f_0\) in
the exact physical field, using MBO18's uncentered version.
All constants are common. Thus \(\sigma_{R,K}\) stays
uniformly positive and SOC24 also holds with
\(\Phi_R^{C_K}/\sigma_{R,K}-\Phi_R^z\) in place of
\(Z_R^K\). The corresponding complete source and mixed
moment comparisons survive. No convergence of the
individual coefficients or pure-power normalization is
needed.

For each specified changing model/kernel path, the
threshold-averaged \(L^2\) bound supplies deterministic
thresholds \(K_R\in I\) with vanishing \(L^2\) residual.
One may minimize the sum of finitely many such losses,
so one threshold serves any fixed finite collection of
kernels. Uniform higher moments then give all fixed
field moments and the complete sources for those choices.
This is an existence selection, not an algorithm for
evaluating the infinite-volume error.

The thresholds can even be made to approach any prescribed
\(K_*>1\). Apply the uniform theorem successively to fixed
intervals \(I_n\subset(1,\infty)\) shrinking to \(K_*\).
Choose increasing scale cutoffs after which their averaged
loss is at most \(1/n\), and use \(I_n\) until the next
cutoff. Then select a good threshold inside that interval.
This yields
\[
 K_R\longrightarrow K_*,\qquad
 \|\Phi_R^{C_{K_R}}-a_{g_R,p_R,C_{K_R}}\Phi_R^z\|_
                            {L^q(\mathscr H_{-6})}\longrightarrow0
                     \quad\hbox{for every fixed }q.
 \tag{SOC27}
\]
The schedule is through all real R; the selected threshold
may depend on the actual model and kernel. A vanishing
threshold adjustment is not the same assertion as holding
the threshold exactly at \(K_*\).

## 9. What has and has not advanced

The standardized growing-block projection no longer
requires an analytic nonlinearity, an absolutely convergent
power series on typical block inputs, or a Fourier-measure
derivative. It covers every odd \(C^1\) globally Lipschitz
function at fixed standardized strength, uniformly on the
local equicontinuity classes stated in SOC17.

For nonsmooth clipping, SOC19 identifies a precise
response regularity condition for a prescribed threshold.
SOC24--SOC27 provide unconditional averaged-threshold and
deterministic-selection results on the larger \(o(T_R)\)
radius. The previous GOP/SBR theorem at every fixed
threshold on the smaller \(cT_R^{1/3}\) radius is unchanged.

Neither response moments nor the present completion remove
the possible concentration at a fixed clipping threshold.
Sharp majority is outside the uniformly Lipschitz class
and is not proved here. Polynomial block radii still need
SBR29's relative fixed-degree packet input; an improved
approximation theorem does not pay the factor
\(\exp(C_jL-cT_R)\) at \(L=R^\theta\).

The actual endpoint response measure can still depend on
the block and critical prior. Its full-scale limit,
cross-prior universality, the evolving extensive critical
action, same-model scale-Cauchy control, and the complete
original-Ising conformal-limit target remain open.

[SBR]: standardized-block-response.md
[GOP]: global-growing-odd-projection.md
[CIP]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/compactified-current-projection.md
[OSC]: odd-source-contraction.md
[MBO]: mesoscopic-odd-observations.md
[LD]: local-defect-field-decoupling.md
