# Original-current survival, an interaction clock, and fractional stopping moments

Date: 2026-10-29 (UTC). Continuation baseline: main at 9d328408.
The complete ENTRY was reread. These are exploratory author derivations,
not independent verification or a literature-priority claim.

## 1. Outcome

The original sourced-plus-vacuum component can be retained in a causal
realization of the full covariance-drop response. Sample that original
component, the entire ordinary iid pin history, and an exponential
threshold independently. The selected visit is the first at which the
actual complement agreement ratio crosses the threshold, or the first
direct hit on the component. This gives an exact probability law.
The compensated nonlinear response is a literal thinning of it, with
the already paid vanishing regression cost.

The direct-hit stopping probability tends to zero in the original
critical family. Over the complete remaining history, the accumulated
**true conditional magnetization deficit caused by deleting the
component** converges in an explicit \(L^1\) coupling to the independent
mean-one exponential threshold. Its predictable source-weighted clock
has the same limit. This uses response-site isolation at selected jumps;
it does not assume that all sites in the prehistory are uniformly
isolated. The clock also has an exact positive physical cut-edge
representation.

There is a new count identity. If \(s_C\) is the original source mass
inside the retained component, \(v\) is the original source variance,
and \(J\) is the selected visit, then

\[
 E\left[\frac{Ws_C}{v}\frac{vJ}{W^2}\right]
       =\Pr(\text{the stop is a direct component hit}).
\]

The left-hand factors have means bounded below by one, while the
right-hand side tends to zero. Thus the order-\(W_R^2\) first moment
of the selected count is concentrated on components with unusually
small original source mass. The finite weighted-clock theorem of old
unit 3.3.2 makes this a quantitative rare-component statement and
proves failure of uniform integrability at its reciprocal first-moment
endpoint.

Finally every fractional count moment below order one vanishes at
the \(W_R^2\) scale. The simplest proof uses a new elementary first-
moment bound and the already proved capturing prefix. These moments
transfer to the compensated and uncompensated independent nonlinear
responses by domination, and to the FC curvature law by an exact tail
comparison. No moment is transferred through total variation alone.
A fixed positive response fraction, uniformly in \(R\), within
\(O(W_R)\) visits remains open.

### Continuation — 2026-10-28 (America/Los_Angeles)

[early-marked-current.md](early-marked-current.md) extends the
concurrent first-hit regression identity to each observed pair and
constructs an exact marked nonlinear lift which rejects regression
only at direct hits. Its early selected law is relatively close in
TV to terminal-avoiding complement feedback, retaining the original
current, full visit history and selected index. The comparison is
paid through the nearest-zero window \(b_RT_R^2\le c^2\): the pure
nonlinear mass has order \(B_RT_R^2\), and the selected component's
source occupation is tight at scale \(M_R\). This uses the concurrent
Binder-relative lower bound and does not prove a positive Binder
floor or a fixed positive response fraction at bounded normalized
time uniformly in \(R\).

## 2. Finite original experiment

Let \(H\) be a finite free zero-field ferromagnetic Ising graph, with
finite nonnegative couplings. Fix a nonzero source, with zero weights
omitted:

\[
 X=\sum_{i\in S}w_i\sigma_i,\quad w_i>0,\quad
 v=\mu_HX^2,\quad W=\sum_iw_i,\quad
 G_{xy}=\mu_H(\sigma_x\sigma_y),\quad
 c_i=\mu_H(X\sigma_i),\quad M=\max_{i\in S}c_i.
 \tag{CS1}
\]

Choose an ordered source pair with probabilities
\(w_xw_yG_{xy}/v\), then sample the two original full currents with
sources \(x\triangle y\) and \(\varnothing\). Let \(C\) be the complete
positive-support component of the first marked endpoint in their
union, and \(D=H\setminus C\). Denote this complete marked-current law
by \(\mathbb Q_{H,w}\). Repeated marks \(x=y\) retain their marked
component. This is the same law as PF and QD, and is not a native
odd-edge component or a current at a different coupling.

Independently sample an infinite iid list with probabilities
\(\varrho(i)=w_i/W\), its sets \(A_n=\{I_1,\ldots,I_n\}\), and
\(E\sim\operatorname{Exp}(1)\). The base law is

\[
 P_*=\mathbb Q_{H,w}\otimes
           \varrho^{\otimes\mathbb N}\otimes\operatorname{Exp}(1).
 \tag{CS2}
\]

In particular the component, including its observed pair, the complete
iid history and the exponential threshold are mutually independent
under this law. A stopping index will be a function of these variables,
not an additional independent random coordinate.

For \(A\cap C=\varnothing\), use the genuine hard-plus conditionals
on the full graph and induced free complement, and set

\[
 a_H(A)=\mu_H(\sigma_A=+),\quad
 a_D(A)=\mu_D(\sigma_A=+),\quad
 R_C(A)=a_D(A)/a_H(A),\quad
 Z_C(A)=\mathbf1_{\{A\cap C=\varnothing\}}R_C(A)^2.
 \tag{CS3}
\]

After a hit, define \(Z_C(A)=0\). No remaining source is renormalized.
The previously adopted finite PF identity is

\[
 C_{xy}^H(A):=\operatorname{Cov}_{\mu_{H,A}}(\sigma_x,\sigma_y)
   =G_{xy}\,
     E_{\mathbb Q^{xy}_{H}}\! Z_C(A).
 \tag{CS4}
\]

Only this original-component identity and its explicit conditioning
prescription are used here.

## 3. A causal survival law with the actual complement likelihood

For \(A\subset D\), write \(m_i^H(A)=\mu_{H,A}\sigma_i\) and
\(m_i^D(A)=\mu_{D,A}\sigma_i\). Turning off the cut couplings and
using GKS with the same nonnegative pin fields gives

\[
 0\le m_i^D(A)\le m_i^H(A)\le1\qquad(i\in D).
 \tag{CS5}
\]

Binary conditioning therefore gives the exact ratio

\[
 \frac{R_C(A+i)}{R_C(A)}
   =\frac{1+m_i^D(A)}{1+m_i^H(A)}\le1
       \qquad(i\in D).
 \tag{CS6}
\]

An already pinned \(i\) has ratio one. Thus \(Z_C(A_n)\) is
nonincreasing, initially one. It becomes zero no later than the first
visit to \(C\), which occurs almost surely because the component
contains a positive-weight observed endpoint.

Define the stopping index

\[
 \boxed{J=\inf\{n\ge1:Z_C(A_n)\le e^{-E}\}.}
 \tag{CS7}
\]

It is a stopping time for the successive iid visits when \(C,E\) are
revealed initially. Its conditional atom, given the original component
and the whole iid history, is

\[
 P_*(J=n\mid C,I_1,I_2,\ldots)
       =Z_C(A_{n-1})-Z_C(A_n).
 \tag{CS8}
\]

The atoms sum to one on every such complete history. The independence
in CS2 is therefore unchanged when the selected index is appended.

Averaging CS8 over the original current law and using CS4 proves

\[
 \boxed{
 P_*(d\omega,J=n,x,y)
 =\varrho^{\otimes\mathbb N}(d\omega)\,
       \frac{w_xw_y}{v}
       [C_{xy}^H(A_{n-1})-C_{xy}^H(A_n)].}
 \tag{CS9}
\]

This is exactly the normalized total covariance-drop response, now
lifted to its original component. The arriving third site is retained
as \(I_n\). The index remains correlated with the component and the
history even though their full initial marginals are independent.

## 4. Nonlinear response is obtained by positive thinning

At a visit of \(k\) after \(A\), put
\(\delta_x=C_{xk}^H(A)/(1+m_k^H(A))\). The exact one-spin identity is

\[
 C_{xy}^H(A)-C_{xy}^H(A+k)
 =\frac{-\kappa_{3,\mu_{H,A}}(\sigma_x,\sigma_y,\sigma_k)}
            {1+m_k^H(A)}
       +\delta_x\delta_y.
 \tag{CS10}
\]

All terms are nonnegative, including repeated marks. Where the left
side is positive, define \(\theta(A,x,y,k)\) as the first term divided
by the left side; otherwise put \(\theta=0\). Then \(0\le\theta\le1\).
Weight the complete stopped experiment in CS2--CS7 by
\(\theta(A_{J-1},x,y,I_J)\). Its projection is precisely the
compensated independent nonlinear response, divided by the original
variance \(v\). Call this lifted finite measure \(\mathsf I\).

\[
 \mathsf I\le P_*,\qquad
 \mathsf I(1)=1-a^0,\qquad
 a^0=\frac1v E_{\rm iid}\sum_{n\ge1}
       [\mu_{H,A_n}X-\mu_{H,A_{n-1}}X]^2.
 \tag{CS11}
\]

The product variables \(C,\omega,E\) have not been redefined. Their
marginal under the normalized thinning is within \(a^0\) in probability
TV of their original product law, by the elementary rejection coupling.

The uncompensated independent response has the lifted density
\((1+m_{I_J}^H(A_{J-1}))\theta\) relative to \(P_*\). Hence

\[
 0\le\mathsf U-\mathsf I,\qquad
 \mathsf U\le2P_*.
 \tag{CS12}
\]

RI pays the total mass of \(\mathsf U-\mathsf I\) in the critical
family. These are positive-measure comparisons on the full history,
selected count, original current and all three sites. They do not
identify this experiment with the actual magnetic record \(\pi_t\).

## 5. Critical direct hits and the selected-site mean are paid

Now use the prescribed variance-one compact smooth critical source.
Retain the notation of RI:

\[
\begin{gathered}
 M_RW_R\le A_f,\qquad
 \eta_R=m_c(W_R\|w_R\|_\infty)\longrightarrow0,\qquad
 a_R^0\le e_R=(2A_f+1)\eta_R,\\
 \gamma_r=E_{B_r,+}\sigma_0,\qquad
 \delta_R(r)=\eta_R+
       20|B_r|W_R^2\|w_R\|_\infty\sqrt{\log(eW_R)}.
\end{gathered}
 \tag{CS13}
\]

For \(r_R=\lfloor R^\alpha\rfloor\), \(0<\alpha<1/6\), RI proves
\(\gamma_{r_R}+\delta_R(r_R)\to0\), using the actual
\(\chi_R\ge cR^{4/3}\) input. Its selected-jump estimate and CS11 give

\[
 \boxed{
 E_{P_*}m_{I_J}^H(A_{J-1})
 \le\gamma_r+\delta_R(r)+e_R=:\epsilon_R(r)\longrightarrow0.}
 \tag{CS14}
\]

The regression part costs at most its total mass \(e_R\); the
nonlinear part is exactly the response measure to which RI applies.
No uniform bound over the preceding pins is being asserted.

Append independent rate-\(W_R\) arrival times \(S_n\). CS4 and CS8
give the exact time tail

\[
 P_*(S_J>T)=E_{\nu_T}v_A,\qquad
 \nu_T=\bigotimes_i\operatorname{Bernoulli}(1-e^{-Tw_i}).
 \tag{CS15}
\]

The original current visit identity is
\(\mathbb Q(i\in C)=c_i^2\) at unit variance. Therefore the probability
of any direct component hit by time \(T\), before response selection,
is at most \(TM_R\). Use the already proved capture horizon
\(T_R=2W_R\sqrt{\eta_R}\), where \(E_{\nu_{T_R}}v_A\le\sqrt{\eta_R}\).
If the selected stop is direct, either its time is at most \(T_R\)
or the selected response is in the paid tail. Thus

\[
 \boxed{
 p_R:=P_*(I_J\in C)
 \le T_RM_R+E_{\nu_{T_R}}v_A
 \le(2A_f+1)\sqrt{\eta_R}\longrightarrow0.}
 \tag{CS16}
\]

The original component is avoided until the selected visit, apart
from this vanishing direct-hit exception.

## 6. The whole-history complement magnetization clock

Let \(\tau_C=\inf\{n:I_n\in C\}\), so \(J\le\tau_C\).
For \(k<\tau_C\), define the actual conditional deficit and its
logarithmic survival cost:

\[
\begin{split}
 d_k&=m_{I_k}^H(A_{k-1})-m_{I_k}^D(A_{k-1})\ge0,\\
 g_k&=2\log\frac{1+m_{I_k}^H(A_{k-1})}
                       {1+m_{I_k}^D(A_{k-1})},\qquad
 h_k=1-e^{-g_k}.
\end{split}
 \tag{CS17}
\]

Put \(d_k=g_k=0\) at the direct hit and afterward. Before the direct
hit, \(Z_C(A_n)=\exp(-\sum_{k\le n}g_k)\). Define the finite
physical clocks at the selected visit:

\[
 \mathcal H_J=\sum_{\substack{k\le J\\k<\tau_C}}g_k,\qquad
 \mathcal L_J=2\sum_{\substack{k\le J\\k<\tau_C}}d_k.
 \tag{CS18}
\]

The first omits the infinite killing cost of a direct hit.
For \(0\le b\le a\le1\), writing \(d=a-b\), the elementary bounds are

\[
 g=2\log\frac{1+a}{1+b}\le2a,\qquad
 h=1-\left(\frac{1+b}{1+a}\right)^2\ge d/2,\qquad
 0\le2d-g\le2ad\le4ah.
 \tag{CS19}
\]

### Survival weighting pays the entire accumulated error

For a fixed component and complete iid history, the probability that
the exponential threshold has not killed the process before visit
\(k<\tau_C\) is \(Z_C(A_{k-1})\). The probability of stopping at that
non-hit visit is \(Z_C(A_{k-1})h_k\). Thus, for nonnegative increments,
the sum up to the stop is integrated with the former survival weight,
while the selected-jump expectation has the latter weight.

Apply the last inequality in CS19 term by term. After averaging all
three independent inputs in CS2, it gives

\[
 0\le E_{P_*}(\mathcal L_J-\mathcal H_J)
 \le4E_{P_*}[m_{I_J}^H(A_{J-1});\,J<\tau_C]
 \le4\epsilon_R(r).
 \tag{CS20}
\]

This is the required whole-history payment. RI is used only in the
selected-jump expectation on the right.

On a non-hit stop, \(0\le\mathcal H_J-E\le g_J\).
On a direct stop, \(\mathcal H_J<E\). Conditional on the component
and the list, exponential memorylessness gives exactly

\[
 E_{P_*}[(E-\mathcal H_J)\mathbf1_{\{J=\tau_C\}}]=p_R.
 \tag{CS21}
\]

Indeed the direct-hit event is \(E>\mathcal H_{\tau_C-1}\), and
\(\int_a^\infty(u-a)e^{-u}du=e^{-a}\).
Combining CS14 and CS19--CS21 proves

\[
 \boxed{
 E_{P_*}|\mathcal H_J-E|
       \le2\epsilon_R(r)+p_R,\qquad
 E_{P_*}|\mathcal L_J-E|
       \le6\epsilon_R(r)+p_R\longrightarrow0.}
 \tag{CS22}
\]

The threshold \(E\) in this coupling remains independent of the
entire original component and complete iid history. The statement is
an \(L^1\) coupling, and consequently a joint bounded-Lipschitz
comparison in the clock coordinate. It is not a TV claim between a
finite-source discrete clock and a continuous exponential distribution.

### A predictable source-weighted version

For \(A\subset D\), set

\[
 \mathcal M_C(A)=
   \sum_{i\in S\cap D}w_i[m_i^H(A)-m_i^D(A)]\ge0,\qquad
 \mathcal P_J=\frac2W\sum_{k=0}^{J-1}\mathcal M_C(A_k).
 \tag{CS23}
\]

Conditional on the previous visits and on the initially revealed
\(C,E\), the next linear increment has mean
\(2\mathcal M_C(A_k)/W\). Thus \(\mathcal L_J-\mathcal P_J\) is
a stopped iid martingale. Its expected quadratic variation is at
most the expected sum of the squares of its actual increments.
Since \(4d_k^2\le8m_{I_k}^H(A_{k-1})h_k\), the same survival
calculation as in CS20 gives

\[
 E_{P_*}|\mathcal L_J-\mathcal P_J|^2
       \le8\epsilon_R(r).
\]

At each fixed finite source, \(J\le\tau_C\) and the latter has a
geometric tail, so stopped martingale integrability is paid before
the critical limit. Therefore

\[
 \boxed{
 E_{P_*}|\mathcal P_J-E|
 \le\sqrt{8\epsilon_R(r)}+6\epsilon_R(r)+p_R
 \longrightarrow0.}
 \tag{CS24}
\]

Equivalently, with the independent Poisson arrival times, the
continuous predictable clock
\(2\int_0^{S_J}\mathcal M_C(A_t)\,dt\) satisfies the same bound.
Poisson compensation gives the same quadratic-variation estimate.

### The clock is an actual interaction-cut response

Fix \(C\) and \(A\subset D\). Multiply only the original physical
couplings crossing from \(C\) to \(D\) by \(\lambda\in[0,1]\),
leaving all other couplings and the actual plus pins \(A\) fixed.
Let \(\mu_{\lambda,A}\) denote that conditional model and
\(X_D=\sum_{i\in D}w_i\sigma_i\). Then

\[
 \boxed{
 \mathcal M_C(A)=
 \int_0^1\sum_{e\in\partial_E C}J_e\,
       \operatorname{Cov}_{\mu_{\lambda,A}}
                  (X_D,\sigma_{e_-}\sigma_{e_+})\,d\lambda
 \ge0.}
 \tag{CS25}
\]

At \(\lambda=0\), the detached component has no pins and does not
affect the complement mean. Each integrand is nonnegative by GKS.
This retains the physical cut and original conditional interaction.
The interpolation is the same physical-cut construction as QD21;
the new conclusion is its stopped whole-time budget CS24.
It is not the homogeneous magnetic pressure clock \(J_C(t)\) of
QD/PC, and no entropy-window comparison between those clocks is
assumed at this stopping time.

The thinning in CS11 transfers CS22--CS24 to the compensated
nonlinear lift: its expectation of the coupling error is at most
the displayed error divided by \(1-a_R^0\), while the retained
threshold-current-history marginal changes by at most \(a_R^0\)
in TV. CS12 and RI's vanishing mass difference give the same
limiting bounded-Lipschitz conclusion for the uncompensated
independent nonlinear lift. No actual-\(\pi_t\) full-history
comparison is inferred.

## 7. Exact count mean and the source-mass weighted Wald identity

The marginal count tail of the total covariance-drop lift is

\[
 P_*(J>n)=\frac{E_{\rm iid}v_{A_n}}v.
 \tag{CS26}
\]

At a fixed pin background,
\[
 E[m_{A_{n+1}}-m_{A_n}\mid A_n=A]
   =\frac1W\sum_i\frac{w_i d_i^A}{1+m_i^A},
 \quad d_i^A=\operatorname{Cov}_{\mu_{H,A}}(X,\sigma_i),
 \quad \sum_iw_i d_i^A=v_A.
\]
This conditional mean increment lies between \(v_A/(2W)\) and
\(v_A/W\). The complete source mean increases from zero to \(W\).
Summing, and then using CS26, proves the finite theorem

\[
 \boxed{\frac{W^2}{v}\le E_{P_*}J\le\frac{2W^2}{v}.}
 \tag{CS27}
\]

Now define the actual component source mass and the scale-invariant
variables

\[
 s_C=\sum_{i\in C}w_i>0,\qquad
 Y=\frac{Ws_C}{v},\qquad Z=\frac{vJ}{W^2},\qquad
 p_C=P_*(J=\tau_C\mid C),\quad p=Ep_C.
 \tag{CS28}
\]

Here conditioning on \(C\) can retain its original pair and both
current records. There is exactly one hit of \(C\) among the visits
up to \(J\) on a direct stop, and zero on every other stop. The
conditional iid probability of a hit at the next visit is \(s_C/W\).
Optional stopping, justified by \(J\le\tau_C\), gives

\[
 \boxed{
 E[J\mid C]=\frac{W}{s_C}p_C,\qquad
 E[Z\mid C]=\frac{p_C}{Y},\qquad
 E(YZ)=p.}
 \tag{CS29}
\]

This is a count-space identity with the actual component retained;
it is not an application of Wald to a response-selected list
incorrectly treated as iid. The underlying product law is exactly
CS2 and the selected index is its causal stopping time.

The visit identity also gives
\(EY=(W/v^2)\sum_iw_i c_i^2\ge1\), by weighted Cauchy--Schwarz.
Together with \(1\le EZ\le2\), CS29 implies
\[
 \operatorname{Cov}(Y,Z)\le p-1.
 \tag{CS30}
\]
In the critical family \(p_R\to0\). Independence of the component
and the selected index would therefore be incorrect, even though
the component and entire input history are independent.

For every \(\varepsilon>0\), an immediate unbounded-moment
consequence of CS29 is

\[
 \boxed{
 E[Z\mathbf1_{\{Y\ge\varepsilon\}}]\le p/\varepsilon,
 \qquad
 E[Z\mathbf1_{\{Y<\varepsilon\}}]\ge EZ-p/\varepsilon
                                      \ge1-p/\varepsilon.}
 \tag{CS31}
\]

## 8. A paid finite old input makes the exceptional components rare

Only the finite WC1--WC9 theorem of old unit 3.3.2's
[weighted-clock-source-mass.md at 047b2744][WC] is adopted here.
Its proof was read in full, including the original component law and
weighted clearing experiment. For the exact \(\mathbb Q_{H,w}\) in
CS1--CS2 it gives

\[
 E_{\mathbb Q}e^{-uY}\le\frac1{1+u},\qquad
 \mathbb Q(Y\le\varepsilon)\le
       \varepsilon e^{1-\varepsilon}\le e\varepsilon
                  \quad(0<\varepsilon\le1),
 \qquad
 E_{\mathbb Q}Y^{-q}\le\Gamma(1-q)\quad(0<q<1).
 \tag{CS32}
\]

For clarity, the finite mechanism is a separate experiment with one
double-vacuum current record. Source-proportional clocks clear every
complete component they touch. Complete-component partition
factorization identifies its remaining expected source variance,
divided by \(v\), with \(E_{\mathbb Q}e^{-t s_C}\).
The rooted clearing identity makes its variance derivative
\(-E\sum_iw_i(c_i^{\rm remainder})^2\). Weighted Cauchy--Schwarz
then gives \(y'\le-(v/W)y^2\), hence the first inequality in CS32.
Exponential Markov and the gamma integral give the other two.
This auxiliary clearing process is not substituted for the present
pin history. No historical infinite-component construction is adopted.

Combining CS31--CS32 with \(\varepsilon=\sqrt p\), for \(0<p<1\),
proves

\[
 \boxed{
 \mathbb Q(Y<\sqrt p)\le e\sqrt p,\qquad
 E[Z\mathbf1_{\{Y\ge\sqrt p\}}]\le\sqrt p,\qquad
 E[Z\mathbf1_{\{Y<\sqrt p\}}]\ge EZ-\sqrt p.}
 \tag{CS33}
\]

Thus an original-component event of probability at most \(e\sqrt p\)
carries all but \(\sqrt p\) of the normalized count first moment.
For the original critical source one may instead take
\(\varepsilon=\eta_R^{1/4}\): the exceptional component probability
and the first moment left outside it are both \(O_f(\eta_R^{1/4})\),
by CS16.
The exceptional components have small weighted occupation of the
source; this does not assert that their physical diameters are small.

There is an endpoint consequence for the original current geometry
alone. Since \(p_C\le1\), CS29 and CS31 give

\[
 \boxed{
 E_{\mathbb Q}[Y^{-1}\mathbf1_{\{Y<\varepsilon\}}]
       \ge1-p/\varepsilon.}
 \tag{CS34}
\]

For every fixed \(\varepsilon>0\), its lower limit in the critical
family is at least one. Hence the reciprocal normalized source mass
\(Y_R^{-1}\) is not uniformly integrable at its first-moment endpoint,
although all the negative moments strictly below one in CS32 are
uniformly bounded. This does not assert that \(EY_R^{-1}\) itself
must diverge. The statement concerns the unchanged original
sourced-plus-vacuum law, not a response-biased component distribution.

## 9. Every fractional count moment below one is paid

For the variance-one critical source, retain the already proved
ordinary iid prefix

\[
 L_R=\lceil4W_R^2\sqrt{\eta_R}\rceil,\qquad
 E_{\rm iid}v_{A_{L_R}}\le
 b_R^{\rm tail}:=\sqrt{\eta_R}
            +e^{-cW_R^2\sqrt{\eta_R}}.
 \tag{CS35}
\]

This symbol \(b_R^{\rm tail}\) is unrelated to the square-correlation
budget \(\mathfrak b_R\). By CS26,
\(P_*(J>L_R)\le b_R^{\rm tail}\).
For \(0<q<1\), split the fractional moment at \(L_R\) and apply
Hölder on its tail, using the **new count first-moment bound**
CS27:

\[
\begin{split}
 E_{P_*}(J/W_R^2)^q
 &\le(L_R/W_R^2)^q
       +(E_{P_*}J/W_R^2)^q
                        P_*(J>L_R)^{1-q}\\
 &\le(L_R/W_R^2)^q+2^q(b_R^{\rm tail})^{1-q}.
\end{split}
 \tag{CS36}
\]

The existing \(W_R^2\eta_R^2\ge c_f>0\) pays the rounding and
exponential terms. Thus

\[
 \boxed{
 E_{P_*}(J/W_R^2)^q
 \le C_{f,q}\!
     \left[\eta_R^{q/2}+\eta_R^{(1-q)/2}\right]
 \longrightarrow0\qquad(0<q<1).}
 \tag{CS37}
\]

This proof does not require WC. Its inputs are CS27 and the existing
prefix theorem, not an illicit transfer of moments through TV.
For \(q<1/2\), it also bounds the \(q\)-th moment at the capturing
scale \(W_R^2\sqrt{\eta_R}\).

WC and the exact direct-hit probability give an optional refinement
in terms of the actual \(p_R\). For \(0<q<1/2\), Jensen conditional
on \(C\), CS29, and Hölder imply

\[
 \boxed{
 E Z^q\le E(p_C/Y)^q
 \le p^q
       \left[\Gamma\!\left(\frac{1-2q}{1-q}\right)\right]^{1-q}.}
 \tag{CS38}
\]

This may be useful if \(p_R\) is bounded more sharply than CS16.
The role of WC here is explicit; it is not needed for CS37.

### Safe transfer to nonlinear response and to FC

The normalized compensated and uncompensated independent nonlinear
laws satisfy, by CS11--CS12,

\[
 E_{\widehat{\mathsf I}}Z^q
       \le\frac{E_{P_*}Z^q}{1-a_R^0},\qquad
 E_{\widehat{\mathsf U}}Z^q
       \le\frac{2E_{P_*}Z^q}{\mathsf U(1)}.
 \tag{CS39}
\]

Both denominators tend to one by the adopted independent-flow and
RI results. These are domination bounds for positive observables.
No first-moment lower bound for these thinned laws is inferred.

For the FC curvature law, use its exact tail formula rather than
its TV comparison:

\[
 P_{\widehat{\mathsf C}}(J>n)
   =\frac{E\kappa(A_n)}{\kappa_*}
   \le\frac{E v_{A_n}}{\kappa_*}
   =\frac v{\kappa_*}P_*(J>n).
 \tag{CS40}
\]

The positive tail-sum formula therefore transfers every increasing
moment for which the right side is finite. In particular CS37 holds
for the FC law with an extra factor \(v/\kappa_*\le1/\log2\).
Its exact nonvanishing first moment from FC28 remains consistent
with convergence of every fractional moment below one.
No original-component marking of the FC law is required or asserted
for this step.

Appending the unchanged Gamma arrival clock also gives
\(E(S_J/W_R)^q\le E(J/W_R^2)^q\), by conditional Jensen.
This is control at a growing time scale. It does not supply a fixed
positive response fraction uniformly in \(R\) at bounded magnetic
time or within \(O(W_R)\) visits.

## 10. Exhaustion, provenance and the remaining estimate

### Concurrent continuation — 2026-10-29 (UTC)

Session 3's [pin-driver-onset at f76b3397][PO], read in full after this
derivation, now proves the genuine early pure nonlinear bound
\[
 \mathscr I_R(\lceil W_R\rceil)
 \ge c_f\min\{B_R^{5/4},\,B_R^{5/2}/M_R^2\},
 \qquad B_R=-\kappa_4(X_R).
\]
Here \(\mathscr I_R\) is the expected sum of the actual compensated
nonlinear jumps along the ordinary iid list. By CS11 it is exactly
the accepted mass of our thinning before that count, and is also a
lower bound for \(P_*(J\le\lceil W_R\rceil)\). Thus a positive
finite-scale \(O(W_R)\) response bound is already paid; the missing
claim is a fixed positive fraction uniformly in \(R\).
The same batch's [relative-complement-response][RR], also read in
full, controls soft component feedback relative to its actual
variance-loss mass. On horizons \(b_RT_R^2\to0\), its
pure-interaction selected law is within
\(q(b_RT_R^2)+O_f(\eta_R^2)\) in TV of the zero-field
variance-loss-selected component law, where \(b_R\) is the largest
inverse squared Lee--Yang zero and \(q(r)=O(r)\). This retains all
current labels and permits a vanishing response mass. It does not supply
the missing relative hard-pin comparison or a uniform response
amplitude. The whole-time clocks and fractional moments above retain
their separate scopes.

All original-current assertions are first finite free-graph
statements. At fixed source scale \(R\), use its infinite-state
weights and exhaust free outer boxes \(H\). Keep the exact finite
variance \(v_H\), the finite \(\mathbb Q_{H,w}\), and the normalizations
\(Y_H=Ws_C/v_H\), \(Z_H=v_HJ/W^2\) until \(v_H\to1\).
The finite formulas CS3--CS12, CS26--CS34 and CS38--CS40 remain
exact with these factors.

At fixed \(R\) there are finitely many pin masks, and their conditional
spin moments converge. The count is bounded by the full iid source
cover time, which has all finite moments for the fixed positive
weights. This passes count marginals and their moments under the
total, compensated, uncompensated and FC laws. The current-component
statements are retained as ordered free-box bounds; there is no
assumption that a complete infinite-volume current component has
already been constructed.

The quantitative critical errors mean the corresponding
\(\limsup_{H\uparrow\mathbb Z^3}\) bounds at each \(R\), followed
by \(R\to\infty\). For example CS34 gives the unambiguous statement

\[
 \lim_{\varepsilon\downarrow0}\liminf_{R\to\infty}
 \liminf_{H\uparrow\mathbb Z^3}
 E_{\mathbb Q_{H,w_R}}
       [Y_H^{-1}\mathbf1_{\{Y_H<\varepsilon\}}]\ge1.
 \tag{CS41}
\]

One may also take subsequential joint laws of the finitely many
source-membership and conditional-spin data at a fixed \(R\);
none of the conclusions requires a full-component limit.
In the thermal identity, the entire physical finite component and
its cut are kept before exhaustion.

Inputs and exact scopes:

- [pin-component-feedback.md](pin-component-feedback.md), PF6--PF12:
  the original finite component identity CS4 and its visit law.
  The Phase-1 GG7--GG8 attribution is retained. The new step here is
  the monotone survival realization with an independent threshold
  and its causal current-preserving stopping law.
- Session 3 [independent-pin-flow at c2dee357][IP], already read in
  full: the exact compensated independent response, whole-time
  regression bound, capture horizon and ordinary iid prefix.
  CS27 is a separate elementary first-moment consequence of the
  source-mean increments; CS29 keeps the original component and
  identifies the additional source-mass weighted moment.
- [response-site-isolation.md](response-site-isolation.md), read in
  full: the response-weighted mean estimate, its original
  \(\chi_R\ge cR^{4/3}\) premise, and whole-time removal of the birth
  compensator. These inputs pay CS14 and the accumulated errors
  only through survival weighting, as shown in CS20.
- [iid-formation-curvature.md](iid-formation-curvature.md):
  its exact tail and \(\kappa(A)\le v_A\) prove CS40. Its ordinary
  TV comparison is not used to transfer the fractional moments.
- Old unit 3.3.2 [weighted-clock-source-mass at 047b2744][WC]:
  only the finite graph WC1--WC9 law, proof, Laplace lower-tail and
  negative moments are adopted. Its auxiliary double-vacuum
  clearing process and its later deletion chain remain distinct
  from the present iid plus-pin process. No historical infinite
  component-finiteness assertion is adopted.
- [quenched-deletion-pressure.md](quenched-deletion-pressure.md),
  QD21, and concurrent session 3 [pin-complement-scale at d544628b][PC]:
  their physical-cut and genuine-complement conventions were read.
  PC's polynomial-window likelihood approximation is stronger
  than the earlier QD bound, but no step here extends that entropy
  window to the full stopping horizon.

The new clock controls accumulated interaction feedback, and the new
Wald identity locates the nonuniform count tail in actual small-source
current components. Neither provides a lower bound for the predictable
rate \(\mathcal M_C(A_k)\) during the first \(O(W_R)\) visits.
Such a geometric rate estimate could turn CS24 into a time-localized
response theorem. The positive physical cut formula CS25 alone does
not supply it. The complete fixed-model non-Gaussian conformal-limit
proposition remains open.

[WC]: https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/weighted-clock-source-mass.md
[IP]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/independent-pin-flow.md
[PC]: https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-complement-scale.md
[PO]: https://github.com/TheorySwampland/ising-model-cache/blob/f76b3397dc11a6b3e66f22441d6054db5b4dd5e0/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-driver-onset.md
[RR]: https://github.com/TheorySwampland/ising-model-cache/blob/f76b3397dc11a6b3e66f22441d6054db5b4dd5e0/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/relative-complement-response.md
