# Transport of screened means and a posterior bias budget

Date: 2026-10-29 (UTC). Continuation baseline: main 0c4af499.
The complete ENTRY.md was reread. These are exploratory author
derivations, not an independent review or a priority claim.

## 1. Outcome and conventions

**Continuation, 2026-10-30 (UTC).**
[Bond-score concentration](bond-score-concentration.md) develops
a lower-tail concentration bound for the actual FK coupling score.
The exponential tilt of that score is a genuine internal cooling,
so its variance is bounded using ordinary nonnegative-field spin
laws. It bounds the full thermal response, including the
alternative-connection sum left in ST15, by \(o(tV_R)\) at the
original critical box, uniformly for all \(t\ge0\) and the stated
active-edge profiles. The note also proves why ST9's calibration
defect alone cannot pay that thermal sum.
[Cooling mean envelope](cooling-mean-envelope.md) gives a
complementary finite-endpoint comparison through zero couplings,
with the ordinary mean difference and an explicit quadratic
source error. Neither result bounds the ordinary starting mean.

The calibrated physical comparison from SC/CC has a useful
nonnegative **mean bias**. Keeping this bias as a potential, rather
than bounding it separately at every endpoint, gives spatial
transport and entropy bounds for arbitrarily long further screens
with only an initial formation cost. Along the actual fixed-terminal
avoidance experiment, the same bias is a nonnegative supermartingale.
Its drift pays an explicit positive response integral.

A separate observation retains the wired endpoint probabilities in
TU's bridge-flux bound. In the critical bulk, this makes the direct
bridge contribution small relative to the volume-scale free-variance
budget. This direct-bridge argument leaves TF's nonnegative
alternative-connection remainder; the continuation above now
bounds that term as well. The ordinary boundary mean remains open.

Use the original finite physical graph of
[SC](screened-cluster-susceptibility.md) and
[CC](screening-concentration-and-cancellation.md): a finite induced
\(D\subset\mathbb Z^3\), nonnegative internal couplings, the ordinary
plus exterior represented by \(g_+\), and every physical exterior
edge retained with its multiplicity. Write \(C\) for the wired set
inside \(D\), \(I_x={\bf1}_{\{x\in C\}}\), and \(W_f=\sum_xf_xI_x\).
All sources below are nonnegative.

For \(A\subset D\), let \(\psi_{A,h}\) be the original FK law
conditioned on \(C\cap A=\varnothing\) and reweighted by
\(e^{-W_h}\). The coordinates \(h_x\) on \(A\) are irrelevant and
are set to zero. Define
\[
 \begin{gathered}
 u(h)_x=\operatorname{arctanh}(1-e^{-h_x})
       =\tfrac12\log(2e^{h_x}-1),\qquad
 u'(h_x)=\frac1{2-e^{-h_x}},\\
 C_A(f,k)=\sum_{x,y\in D\setminus A}
       f_xk_yG_{D\setminus A}^{\rm free}(x,y),\qquad
 V_f^A=C_A(f,f).
 \end{gathered}
 \tag{ST1}
\]
The free reference has the same remaining internal couplings.
It is a covariance reference, not a replacement of the original
screened bond law by a graph with holes.

Let \(\widehat\mu_{A,h}\) be the physical joint spin/FK law with
\(A\) pinned minus, the additional negative field \(-u(h)\), and
the unchanged ordinary plus exterior. Its plus-cluster marginal
is the calibrated reference of SC12 and CC13. Put
\[
 \begin{gathered}
 m_{A,h}(f)=E_{\psi_{A,h}}W_f,\qquad
 \widehat m_{A,h}(f)=E_{\widehat\mu_{A,h}}W_f^+,\\
 d_{A,h}(f)=m_{A,h}(f)-\widehat m_{A,h}(f)\ge0,\\
 \ell_{A,h}=\log\mathcal R_D(p^{A,h}),\qquad
 a(\ell)=\min\{\ell,\ell^2/8\},\\
 0\le d_{A,h}(f)
       \le\sqrt{2V_f^A\,a(\ell_{A,h})}.
 \end{gathered}
 \tag{ST2}
\]
The nonnegative sign and the last estimate are CC13--CC16.
The bias is linear in \(f\). Its entropy bound concerns the wired-set
marginals of the two laws, not their full physical joint laws.
Their unchanged proofs are adopted here.

## 2. A transport potential with only an initial cost

For every \(h,k,f\ge0\), zero on \(A\) when appropriate, the physical
response inequality SC9 and Ding--Song--Sun give
\[
 0\le
 \widehat m_{A,h}(f)-\widehat m_{A,h+k}(f)
 \le C_A(f,u(h+k)-u(h)).
\]
Indeed interpolate the negative physical field between \(u(h)\)
and \(u(h+k)\). The response is the joint covariance of the
fixed partial Edwards--Sokal plus mass with the spin source;
SC8 bounds it by the displayed free kernel.

Consequently
\[
 \boxed{
 \begin{aligned}
 0&\le m_{A,h}(f)-m_{A,h+k}(f)\\
 &\le C_A(f,u(h+k)-u(h))
       +d_{A,h}(f)-d_{A,h+k}(f)\\
 &\le C_A(f,k)+\sqrt{2V_f^A\,a(\ell_{A,h})}.
 \end{aligned}}
 \tag{ST3}
\]
The first nonnegative sign uses downward association of the wired
set under further negative screening. Full screened-bond FKG is
not assumed.

The important feature is the initial, rather than terminal,
formation cost. At fixed \(A\), the physical covariance terms and
the bias telescope along any deterministic sequence of increasing
screening profiles. There is no separate formation charge for each
intermediate screen. The actual shrinking difference
\(u(h+k)-u(h)\) can be retained; concavity gives
\[
 0\le u(h+k)-u(h)
       \le u'(h)k\le k,\qquad
 u(h+k)-u(h)\le u(k)
\]
coordinatewise.

For example, with \(A=\varnothing\), \(V_w^\varnothing\le1\),
and \(h=sw,\ k=tw\), the formation bound
\(\ell_{sw}\le s^2/2\) yields
\[
 \boxed{
 0\le m_{sw}(w)-m_{(s+t)w}(w)
       \le t+\min\{s,s^2/4\},\qquad s,t\ge0.
 }
 \tag{ST4}
\]
The increment \(t\) can be arbitrarily large. CC19's local
variance integral remains useful for very short increments; ST4
removes its growing endpoint-formation factor for long ones.
At the ordinary origin \(d_{\varnothing,0}=0\), ST3 recovers and
slightly refines TU's spatial source-displacement bound.

### 2.1 Entropy of a long screening increment

Let \(P_0=\psi_{A,h}\), \(P_1=\psi_{A,h+k}\), and put
\(d_0=d_{A,h}(k)\), \(d_1=d_{A,h+k}(k)\). The exact exponential-family
identity and ST3 give
\[
 \boxed{
 \begin{aligned}
 D(P_0\Vert P_1)+D(P_1\Vert P_0)
 &=m_{A,h}(k)-m_{A,h+k}(k)\\
 &\le C_A(k,u(h+k)-u(h))+d_0-d_1\\
 &\le V_k^A+\sqrt{2V_k^A\,a(\ell_{A,h})}.
 \end{aligned}}
 \tag{ST5}
\]
These are also the entropies of the full original bond laws:
their likelihood ratio is a function of \(C\), and their
conditional bond laws given \(C\) coincide.

There is a sharper reverse-entropy bound
\[
 D(P_0\Vert P_1)
 \le \tfrac12V_k^A+d_0.
\]
To see it, write \(m_s=m_{A,h+sk}(k)\). Then
\(D(P_0\Vert P_1)=\int_0^1(m_0-m_s)\,ds\), and ST3 bounds
the integrand by \(sV_k^A+d_0-d_{A,h+sk}(k)\).

For forward Rényi divergence, every \(\alpha>1\) satisfies
\[
 \boxed{
 D_\alpha(P_1\Vert P_0)
       \le \frac{\alpha+1}{2}V_k^A+d_0.
 }
 \tag{ST6}
\]
Here only nonnegative further screening profiles occur.
For completeness, put \(F(s)=\log E_{P_0}e^{-sW_k}\).
Its exact Rényi expression can be written
\[
 D_\alpha(P_1\Vert P_0)
 =\frac1{\alpha-1}\int_0^1\int_1^\alpha(m_s-m_t)\,dt\,ds.
\]
Splitting \(m_s=\widehat m_s+d_s\), the physical part is at most
\(\alpha V_k^A/2\), because
\(\widehat m_s-\widehat m_t\le(t-s)V_k^A\).
The bias part is at most \(\int_0^1d_s\,ds\). Since
\(m_s\le m_0\) and
\(\widehat m_0-\widehat m_s\le sV_k^A\), one has
\(d_s\le d_0+sV_k^A\). This proves ST6.

For the normalized example of ST4, ST5 costs at most
\(t^2+t\min\{s,s^2/4\}\), and ST6 costs at most
\((\alpha+1)t^2/2+t\min\{s,s^2/4\}\).
Thus the long-increment entropy cost is quadratic in \(t\), with
a fixed initial bias, rather than the endpoint-dependent quartic
bound obtained by integrating CC's large-formation variance bound.
No pointwise mixed-covariance inequality is inferred from this
integrated comparison.

## 3. Hard avoidance and the actual remaining free kernel

The same potential also keeps hard-avoidance steps coherent.
Let \(a\notin A\), and set
\[
 \widehat s_a=E_{\widehat\mu_{A,h}}\sigma_a,\qquad
 v_{f,a}=\operatorname{Cov}_{\widehat\mu_{A,h}}
                         (W_f^+,\sigma_a).
\]
SC8 gives \(0\le v_{f,a}\le C_A(f,{\bf1}_{\{a\}})\).
The physical reference after adding \(a\) to \(A\) is exactly
the preceding physical law conditioned on \(\sigma_a=-\).
The old field at \(a\) becomes a constant under that conditioning.
The partial Edwards--Sokal plus-cluster observable is unchanged.
Therefore the binary conditioning identity gives
\[
 \widehat m_{A,h}(f)-\widehat m_{A\cup\{a\},h}(f)
       =\frac{v_{f,a}}{1-\widehat s_a}.
\]
The ordinary FK screening law after this step is, separately,
conditioned on \(I_a=0\). It is not silently identified with
the physical minus-pin law.

Combining the two mean biases yields
\[
 \boxed{
 \begin{aligned}
 0&\le m_{A,h}(f)-m_{A\cup\{a\},h}(f)\\
 &\le
 \frac{C_A(f,{\bf1}_{\{a\}})}{1-\widehat s_a}
       +d_{A,h}(f)-d_{A\cup\{a\},h}(f).
 \end{aligned}}
 \tag{ST7}
\]
The denominator is positive for finite physical interactions.
Moreover \(\widehat s_a\) is at most the original ordinary-plus
spin mean at \(a\), by spin monotonicity under negative fields
and minus pins. In the critical bulk this pays the denominator
by \(1-\varepsilon_R\), with the qualitative \(\varepsilon_R\to0\)
used in CC9.

Along a sequence of such pins, the free reference in ST7 is
the actual \(D\setminus A\) at that step, and the biases telescope.
This retains the possibility of useful geometric variance reduction.
It does not yet bound the sum of those free source rows along
a separating set or an adaptive response-selected record.

## 4. The bias is a supermartingale in the actual avoidance posterior

Fix \(T<\infty\) and run independent ordinary Poisson marks at rates
\(w_x\), independently of the original FK configuration. Condition
the joint experiment on
\(\mathcal E_T=\{C\cap A_T=\varnothing\}\), exactly as in SC.
Call this fixed-terminal posterior law \(\mathbb Q_T\), and let
\(\mathcal F_t\) reveal the marks through \(t\).

At state \(A=A_t\), the wired-set posterior is exactly
\(\psi_{A,h(t)}\), with \(h(t)=(T-t)w\) off \(A\). Put
\[
 \rho_a=E_{\psi_{A,h(t)}}I_a,\qquad
 m_t(f)=m_{A,h(t)}(f),\qquad
 \widehat m_t(f)=\widehat m_{A,h(t)}(f),\qquad
 d_t(f)=m_t(f)-\widehat m_t(f).
\]
The actual intensity of a new visit at an unvisited \(a\) is
\(w_a(1-\rho_a)\). Repeated visits do not change this state.
Thus the generator on state functions is
\[
 \mathcal L_t H(A,t)=
   \partial_tH(A,t)
   +\sum_{a\notin A}w_a(1-\rho_a)
                     [H(A\cup\{a\},t)-H(A,t)].
 \tag{ST8}
\]

The true posterior mean \(m_t(f)\) is a martingale. Its generator
cancellation can also be checked directly: weakening the remaining
screen contributes
\(\operatorname{Cov}_{\psi_{A,h(t)}}(W_f,W_w)\);
conditioning on \(I_a=0\) changes its value by
\(-\operatorname{Cov}_{\psi_{A,h(t)}}(W_f,I_a)/(1-\rho_a)\).
The birth intensities cancel the denominators and the two terms
sum to zero.

### 4.1 Exact drift of the calibrated physical mean

In the physical reference \(\widehat\mu_{A,h(t)}\), let
\(\widehat\rho_a^+\) and \(\widehat\rho_a^-\) be the probabilities
that \(a\) belongs to the plus or minus distinguished cluster.
Write
\[
 p_a=1-e^{-(T-t)w_a}=\tanh u(h(t))_a,\qquad
 \widehat s_a=\widehat\rho_a^+-\widehat\rho_a^-,
\]
and, for \(a\notin A\), define
\[
 \delta_a=\rho_a-\widehat\rho_a^+\ge0,\qquad
 \zeta_a=\widehat\rho_a^-
                  -p_a(1-\widehat\rho_a^+)\ge0.
\]
The first sign is the calibrated comparison ST2 applied to a
single-site observation. For the second, condition on the physical
plus cluster. Its complement has only negative fields and minus
pins. After spin flip, GKS bounds its magnetization at \(a\) below
by the one-site field magnetization \(p_a\). Equivalently, the
conditional probability of belonging to the minus cluster is at
least \(p_a\). Averaging proves the stated sign. In particular
\[
 \widehat s_a
       \le(1+p_a)\widehat\rho_a^+-p_a
       \le(1+p_a)\rho_a-p_a.
\]

Let \(v_{f,a}\) be the physical joint covariance from Section 3.
The deterministic time derivative of \(\widehat m_t(f)\) is
\(\sum_{a\notin A}w_a u'(h_a)v_{f,a}\).
Its hard-pin jump is \(-v_{f,a}/(1-\widehat s_a)\), by ST7's
exact physical identity. Consequently
\[
 \boxed{
 \begin{aligned}
 \mathcal L_t\widehat m_t(f)
 &=\sum_{a\notin A}w_av_{f,a}
       \left[\frac1{1+p_a}
             -\frac{1-\rho_a}{1-\widehat s_a}\right]\\
 &=:\mathcal B_t(f)
   =\sum_{a\notin A}
       \frac{w_av_{f,a}}{1-\widehat s_a}
             \left[\delta_a+\frac{\zeta_a}{1+p_a}\right]
   \ge0 .
 \end{aligned}}
 \tag{ST9}
\]
Every quantity belongs to the actual state at time \(t\).
The signs use the physical two-ghost covariance and the negative
free-complement fields; no association of screened bonds is needed.

Since \(m_t(f)\) is a martingale, ST9 proves that
\(d_t(f)+\int_0^t\mathcal B_s(f)\,ds\) is a martingale.
All quantities are bounded at a fixed finite graph and horizon.
For every bounded stopping time \(\tau\le T\) in the revealed-mark
filtration, including independent initial randomization,
\[
 \boxed{
 \begin{gathered}
 E_{\mathbb Q_T}d_\tau(f)
       +E_{\mathbb Q_T}\int_0^\tau\mathcal B_s(f)\,ds
       =d_{\varnothing,Tw}(f),\\
 P_{\mathbb Q_T}\!\left(\sup_{t\le T}d_t(f)\ge L\right)
       \le\frac{d_{\varnothing,Tw}(f)}L,\qquad L>0.
 \end{gathered}}
 \tag{ST10}
\]
This is a source-dependent positive budget. In particular it pays
both the calibration-bias contribution and the extra minus-cluster
contribution in ST9 by the initial bias. It does not assert that
formation entropy itself is a supermartingale.

### 4.2 Further screening after a stopped revelation

Fix deterministic nonnegative observation and increment vectors
\(f,k\). At \(\tau\), compare the actual conditional law
\(\psi_{A_\tau,h_\tau}\) with the further-screened conditional law
\(\psi_{A_\tau,h_\tau+k}\), where \(h_\tau=(T-\tau)w\).
Apply ST3 and ST5 at that realized state and then ST10:
\[
 \boxed{
 \begin{aligned}
 E_{\mathbb Q_T}[m_{A_\tau,h_\tau}(f)
                  -m_{A_\tau,h_\tau+k}(f)]
 &\le
 E_{\mathbb Q_T}
 C_{A_\tau}(f,u(h_\tau+k)-u(h_\tau))
       +d_{\varnothing,Tw}(f)\\
 &\le C_\varnothing(f,k)+d_{\varnothing,Tw}(f),\\
 E_{\mathbb Q_T}\!\left[
 D(\psi_{A_\tau,h_\tau}\Vert\psi_{A_\tau,h_\tau+k})
 +D(\psi_{A_\tau,h_\tau+k}\Vert\psi_{A_\tau,h_\tau})
                    \right]
 &\le
 E_{\mathbb Q_T}
 C_{A_\tau}(k,u(h_\tau+k)-u(h_\tau))
       +d_{\varnothing,Tw}(k)\\
 &\le V_k^\varnothing+d_{\varnothing,Tw}(k).
 \end{aligned}}
 \tag{ST11}
\]
The first lines retain the actual shrinking free graph as a
reference. Neither bound contains the terminal formation factor
or an inverse probability of \(\mathcal E_T\).

The averaged conditional entropies also describe joint laws with
the **same** stopped-history marginal and the two indicated
conditional FK kernels. A global extra screen would in general
reweight the history marginal as well; ST11 does not silently
discard that change. The optional argument is for deterministic
\(f,k\), not arbitrary source vectors selected from the hidden FK
configuration. The stopping rule may not inspect that hidden
configuration or future marks.

## 5. A finite obstruction to a pointwise covariance shortcut

The bias need not be monotone along a deterministic increasing
soft-screen line. This distinguishes ST10's posterior process from
ordinary source interpolation.

Take \(D\) to consist of two adjacent lattice sites, with all
original ordinary-plus exterior edges retained and physical
coupling \(\beta>0\); \(\beta=\beta_c\) is allowed. Let
\(q_j=\phi(|C|=j)>0\), \(j=0,1,2\), and screen both sites by \(t\).
Put
\[
 Z_t=q_0+q_1e^{-t}+q_2e^{-2t},\qquad
 m_t=\frac{q_1e^{-t}+2q_2e^{-2t}}{Z_t},\qquad
 p(t)=1-e^{-t},\qquad \tau=\tanh\beta .
\]
If \(C=\varnothing\), the formation correction is
\(1+\tau p(t)^2\); otherwise its free complement has at most one
site and the correction is one. Hence the exact mean bias is
\[
 \boxed{
 d_t({\bf1}_D)
 =m_t\,\frac{\tau p(t)^2q_0/Z_t}
                   {1+\tau p(t)^2q_0/Z_t}>0
       \quad(0<t<\infty),\qquad
 d_0=0,\quad \lim_{t\to\infty}d_t=0 .
 }
 \tag{ST12}
\]
It is asymptotic to
\((q_1/q_0)\tau(1+\tau)^{-1}e^{-t}\) as \(t\to\infty\).
Thus its derivative is negative at sufficiently large finite \(t\).

Along this deterministic line,
\[
 d_t'=
 \sum_a u'(t)\operatorname{Cov}_{\widehat\mu_t}
                           (W_{{\bf1}_D}^+,\sigma_a)
       -\operatorname{Var}_{\psi_t}(W_{{\bf1}_D}).
\]
ST12 shows that the screened variance cannot always be bounded by
the displayed calibrated physical response. The potential term in
ST3 cannot be removed by asserting a derivative sign. This does
not disprove a different uniform free-variance bound; it identifies
the precise shortcut that fails in an original physical graph.

## 6. Localization of the remaining thermal cost

A useful part of the thermal upper can be sharpened without a new
comparison theorem. Retain the indicators in TU19:
\[
 \boxed{
 \begin{aligned}
 \Xi_e(t)
 &\le t\,E_{\psi_t}\!
   [I_x(1-I_y)b_f^J(y)+I_y(1-I_x)b_f^J(x)]\\
 &\le t[m_x(\psi_t)b_f^J(y)+m_y(\psi_t)b_f^J(x)]\\
 &\le t[m_x(\phi_J)b_f^J(y)+m_y(\phi_J)b_f^J(x)] ,
 \qquad e=xy.
 \end{aligned}}
 \tag{ST13}
\]
The last inequality uses the wired-set stochastic decrease under
the negative screen. The conditional free-cluster law used in
TU19 is unchanged by that screen.

For the original critical \(D=B_{2R}\), edges inside \(B_R\) have
both ordinary wired means at most
\(\varepsilon_R=\langle\sigma_0\rangle_{B_R,\beta_c}^{+}\to0\).
TF's exact decomposition
\(\Lambda_e(t)=(1+\tanh\beta_c)\Xi_e(t)+\mathcal R_e(t)\),
with its nonnegative alternative-connection remainder, therefore gives
\[
 \boxed{
 0\le\Lambda_e(t)-\mathcal R_e(t)
       \le(1+\tanh\beta_c)\varepsilon_R
                        t[b_f^{\beta_c}(x)+b_f^{\beta_c}(y)] .
 }
 \tag{ST14}
\]
This is uniform for all \(t\ge0\). It sums over every deterministic
nonnegative profile supported on these bulk edges. For
\(f={\bf1}_{B_R}\) and \(0\le r_e\le1\), its total right side is at
most \(6(1+\tanh\beta_c)\varepsilon_R tV_R\), where \(V_R\) is the
original infinite-volume critical free block variance. The degree
bound supplies six, and free volume comparison supplies the
variance reference.

ST14 isolates the unclosed term rather than discarding it:
the potential volume-scale cost is now in
\(\sum_e r_e\mathcal R_e(t)\), the edge-conditioned covariance with
alternative connection in TF. The positive adjacent fraction in
CC improves its available upper constants, but does not make this
remainder small relative to the free-variance budget. ST9 controls
a physical field/pin calibration defect; no identity has been proved
that bounds this thermal alternative-connection remainder by that
defect budget.

### The sum over the full physical box

The boundary layer can also be paid. This step additionally uses the
already adopted reflected-model estimates from session 2's
[boundary-load.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/boundary-load.md),
BL5--BL11: \(V_R\ge cR^{13/3}\), and the infrared/MMS consequence
\(G(x)\le C/(1+|x|_\infty)\). These are original-model bounds,
not assumed critical exponents.

Let \(f={\bf1}_{B_R}\), \(D=B_{2R}\), keep the physical exterior
couplings at \(\beta_c\), and allow every internal coupling to lie
in \([0,\beta_c]\). For \(1\le\ell\le R/4\), split off for
bookkeeping the boundary strip
\[
 S_\ell=\{x\in B_{2R}: |x|_\infty\ge2R-\ell\}.
\]
No interaction or law is changed by this split.
Outside \(S_\ell\), the original plus mean is at most
\(\varepsilon_\ell=\langle\sigma_0\rangle_{B_\ell,\beta_c}^{+}\).
For every deterministic internal-edge profile \(0\le r_e\le1\),
ST13, followed by a degree-six count, bounds its bridge sum by
\[
 6t\left[
    \varepsilon_\ell\sum_{x\in D}b_f^{\beta_c}(x)
       +\sum_{x\in S_{\ell+1}}b_f^{\beta_c}(x)\right].
\]
The first sum is at most \(8V_R\), by the fixed-box variance
comparison used in TU23 and Cauchy--Schwarz. The strip has
\(O((\ell+1)R^2)\) vertices, each at distance at least \(R/2\)
from \(B_R\) for large \(R\). The pointwise infrared/MMS upper
bound therefore gives
\[
 \sum_{x\in S_{\ell+1}}b_f^{\beta_c}(x)
 \le C(\ell+1)R^4
 \le C(\ell+1)R^{-1/3}V_R.
\]
Free volume and coupling comparison justify the use of the
critical reference throughout. Consequently

\[
 \boxed{
 \begin{aligned}
 0&\le\Lambda_{J,r}^{\,{\bf1}_{B_R}}(t)
                    -\sum_e r_e\mathcal R_{J,e}(t)\\
 &=\sum_e r_e(1+\tanh J_e)\Xi_{J,e}(t)\\
 &\le CtV_R\left[
       \varepsilon_\ell+\frac{\ell+1}{R^{1/3}}\right],
 \qquad 0\le J_e\le\beta_c,\quad 0\le r_e\le1,\quad t\ge0 .
 \end{aligned}}
 \tag{ST15}
\]

Zero couplings use the one-sided finite-graph limits already
included in TU. Taking \(\ell=\lfloor R^{1/6}\rfloor\) makes the
bracket tend to zero. Thus the direct bridge contribution over
**all** internal bonds is \(o(tV_R)\), uniformly through the
displayed cooling profiles. This is an absolute comparison with
the free-variance budget. It does not assert that the remainder
divided by the actual thermal response tends to one: that response
may itself be much smaller than \(tV_R\).

## 7. Remaining mean and spatial questions

At the ordinary origin the bias is zero because the physical
reference is the ordinary plus law itself. Thus ST3 controls how
far a subsequent screen can move that mean; it does not locate
the initial mean. The entropy bounds have the same limitation.
They remain compatible with an unbounded normalized ordinary
boundary load.

The actual remaining free kernel appears in ST7 and ST11, but a
scale-uniform bound for its sum along a useful separating geometry
has not been proved. Pointwise critical magnetization continuity
pays ST14's bridge factor; with the reflected variance input,
ST15 pays the full-box bridge sum. Neither pays the alternative-
connection remainder or the hard-avoidance free-kernel sum.
Centered fluctuation bounds
cannot substitute for either missing estimate.

The concrete next question is whether the original alternative-
connection remainder admits an upper bound by the paid positive
defect in ST9, or by a shrinking-domain free-kernel budget with a
usable spatial summation. Such a relation would require an actual
coupling or identity between those distinct quantities. It is not
an assumption of this note.

## Sources and adoption

- [Screened-cluster susceptibility](screened-cluster-susceptibility.md),
  SC8--SC9 and SC12: physical two-ghost joint covariance, response of
  the fixed partial plus-cluster observable, and exact calibration.
  SC30--SC32: actual terminal-avoidance posterior and intensities.
- [Screening concentration and cancellation](screening-concentration-and-cancellation.md),
  CC13--CC16: nonnegative mean bias, its formation-entropy bound,
  and the physical hard-pin covariance reference; CC9 supplies
  the qualitative critical bulk mean bound.
- [Thermal source comparison](thermal-source-comparison.md), TU19,
  and [thermal screening flow](thermal-screening-flow.md), TF10--TF12:
  the original free-cluster cut flux and exact alternative-connection
  remainder. ST13 retains their actual endpoint indicators.
- Session 2,
  [boundary-load.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/boundary-load.md),
  BL5--BL11, with its adopted Duminil-Copin--Panis
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
  Theorem 1.3/(1.13), infrared estimate and MMS comparisons.
  The resulting original \(V_R\ge cR^{13/3}\) and pointwise
  \(G(x)\le C/(1+|x|_\infty)\) are used only for the full-box
  geometric summation ST15. ST1--ST14 do not require that reflected
  lower-variance input.
- van den Berg--Häggström--Kahn,
  [arXiv:math/0408176v1](https://arxiv.org/pdf/math/0408176v1),
  Theorem 2.1, and Ding--Song--Sun,
  [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
  Corollary 1.3/(1.4), at the finite inhomogeneous and arbitrary-field
  scopes already adopted in SC/CC. No new external correlation
  inequality is invoked. All new transport, entropy, generator,
  stopping, and two-site calculations are supplied above.

The ordinary-boundary mean target and full fixed-model conformal-limit
problem remain open.

