# Matching upper response bounds on the original pin clocks

Date: 2026-10-29, UTC. Tenth exploration batch, starting from
main `89a25c04e947ccdd0e4eee49ca8d233b15c1842e`.
The research lead reread the root guide and the complete unit
ENTRY.md. Other units are read-only. These are author derivations,
not an independent review or a literature-priority claim.

## 1. Result and relation to the preceding lower profile

Keep the original critical free Ising state and its variance-one
nonnegative compact smooth source
\[
 X_R=\sum_iw_{R,i}\sigma_i,\qquad
 W_R=\sum_iw_{R,i},\qquad
 \mathfrak B_R=-\kappa_4(X_R).
 \tag{UP1}
\]
Use exactly [RC2][RC]'s ordinary iid pin law and nonlinear rate
\[
 \begin{split}
 \mathcal K_R(A)
 &=\sum_iw_{R,i}
   \frac{-\kappa_{3,\mu_A}(X_R,X_R,\sigma_i)}
        {1+\mu_A\sigma_i},\\
 k_{R,n}&=E_{\rm iid}\mathcal K_R(A_n),\qquad
 r_R(t)=E\mathcal K_R(A_t^0).
 \end{split}
 \tag{UP2}
\]
Here \(A_t^0\) is the independent Poisson pin set with rates
\(w_{R,i}\). Repeated visits remain in the count histories and
have zero pin increment.

The new upper estimate is
\[
 \boxed{\quad
  r_R(t)\le e^{t^2/2}\mathfrak B_R\,t
  \qquad(t\ge0).
 \quad}
 \tag{UP3}
\]
It is relative to the original Binder amplitude, with no additive
\(M_R\), \(M_R^2\), or total-variation error. Together with the
previous lower profile RC3--RC4 it gives, for each fixed \(T>0\),
\[
 \boxed{
 \begin{aligned}
 c'_{f,T}\mathfrak B_Rt
 &\le r_R(t)\le e^{T^2/2}\mathfrak B_Rt,
 &&0\le t\le T,\\
 c_{f,T}\mathfrak B_R\frac n{W_R}
 &\le k_{R,n}\le C_{f,T}\mathfrak B_R\frac n{W_R},
 &&1\le n\le\lfloor TW_R\rfloor,
 \end{aligned}}
 \tag{UP4}
\]
for sufficiently large \(R\). One explicit upper constant is
\[
 C_{f,T}
 =4\exp\!\left[2T^2+4A_f(3T+1)^2\right],
 \qquad M_RW_R\le A_f.
 \tag{UP5}
\]
No claim of optimal constants is made.

During completion, main advanced to
b2c4eaf1beab10d122b1e41e585ef6ad4ede2864. Session 3's newly
published [pin-production-measure.md][PM], read through its
complete PM1--PM24 proofs, already supplies a relative upper
bound for the accumulated ordinary response, an
\(o(\mathfrak B_Rt^2)\) response/terminal-feedback comparison,
and a fixed-\(T\) rate bound \(r_R(T)=O_{f,T}(\mathfrak B_R)\).
Those results are credited, not claimed here as missing or new.
UP3 is the sharper explicit pointwise rate bound furnished by a
different exact mechanism; its finite-graph version has no
\(Mt\) restriction and no additive relative error.

The mechanism is an exact supermartingale for the negative third
cumulant along the *actual terminal-field record*. Its compensator
has two explicitly nonnegative terms. A one-sided density bound
then sends the upper estimate to the ordinary Poisson record.
This differs from identifying those two record laws, or paying an
absolute approximation error and then dividing by \(\mathfrak B_R\).

The same calculation gives a first-order profile for the fully
contracted conditional third cumulant under the actual field record
when \(\mathfrak B_R\to0\). It does not identify the first-order
profile under the ordinary record; Section 8 isolates that remaining
weighted comparison. The Binder floor and the original non-Gaussian
conformal-limit goal remain open.

## 2. Finite setup and the two record laws

Work first on a finite free zero-field ferromagnetic pair Ising
graph \(H\). Fix a nonnegative source, with zero-weight sites
omitted from its support:
\[
 X=\sum_iw_i\sigma_i,\qquad
 v=\mu X^2>0,\quad K=-\kappa_4(X)>0,\quad
 W=\sum_iw_i,\quad
 c_i=\mu(X\sigma_i),\quad M=\max_i c_i.
 \tag{UP6}
\]
The bounds below allow any \(v>0\); the application uses \(v\le1\)
before fixed-source exhaustion and \(v=1\) afterwards.
Set \(F(t)=\log\mu e^{tX}\).

The ordinary law \(Q_t^0\) is the full record of independent
Poisson processes of rates \(w_i\), through time \(t\).
The actual terminal-field law \(P_t\) is different:
first sample \(\sigma\) from \(\mu_t\propto e^{tX}\mu\);
given that spin configuration, run independent Poisson processes
of rates \(2w_i\mathbf1_{\{\sigma_i=+\}}\), through the same time.

Let \(N\) be the total count and \(A\) the visited set.
The exact full-record density from RP7 is
\[
 L_t:=\frac{dP_t}{dQ_t^0}
   =2^N a_H(A)e^{-F(t)},\qquad
 a_H(A)=\mu(\sigma_A=+).
 \tag{UP7}
\]
Indeed the absence-of-events factor in the spin-conditioned
record is \(e^{-t(W+X)}\); multiplying by the initial
\(e^{tX-F(t)}\) leaves \(e^{-tW-F(t)}\), while each event
contributes \(2\mathbf1_{\{\sigma_i=+\}}\).

GKS, or FKG applied to the zero-field plus events, gives
\(a_H(A)\ge2^{-|A|}\). Since \(N\ge|A|\), including repeated
visits,
\[
 \boxed{\quad L_t\ge e^{-F(t)},\qquad
 E_{Q_t^0}Y\le e^{F(t)}E_{P_t}Y
 \quad\text{for every }Y\ge0.\quad}
 \tag{UP8}
\]
This is an exact one-sided domination, not a claim that \(L_t\)
converges uniformly to one.

At record time \(s\in[0,t]\), the posterior spin law is
\[
 \mu_{A_s,t-s}(\,\cdot\,)
 \propto \mathbf1_{\{\sigma_{A_s}=+\}}e^{(t-s)X}\mu(\,\cdot\,).
 \tag{UP9}
\]
Thus the remaining nonnegative magnetic field is \((t-s)w\).
At a fixed horizon \(t\), the next-event intensity at \(i\) is
\[
 w_i\{1+\mu_{A_s,t-s}\sigma_i\}.
 \tag{UP10}
\]
These are the actual-field posterior bridge and intensity already
established in RP8--RP10. Different terminal horizons define
different bridges; they are not a single evolving field-record law.

## 3. The exact conditional third-cumulant supermartingale

For a pin background \(A\) and residual field \(\theta w\),
\(\theta\ge0\), use the following state quantities:
\[
 \begin{gathered}
 m_i=\mu_{A,\theta}\sigma_i,\qquad a_i=1+m_i,\\
 d_i=\operatorname{Cov}_{A,\theta}(X,\sigma_i),\\
 k_i=-\kappa_{3,A,\theta}(X,X,\sigma_i),\qquad
 q_i=\kappa_{4,A,\theta}(X,X,X,\sigma_i),\\
 \mathfrak k(A,\theta)
   =-\kappa_{3,A,\theta}(X)
   =\sum_iw_i k_i,\qquad
 \mathcal K(A,\theta)=\sum_iw_i k_i/a_i.
 \end{gathered}
 \tag{UP11}
\]
FKG and GHS, including the hard-pin limit, give
\(d_i,k_i,\mathfrak k\ge0\), \(1\le a_i\le2\), and
\[
 0\le\mathcal K(A,\theta)\le\mathfrak k(A,\theta).
 \tag{UP12}
\]
No sign is assigned to \(q_i\).

Here is the exact hard-pin update, before any averaging:
\[
 \boxed{
 \mathfrak k(A+i,\theta)-\mathfrak k(A,\theta)
 =-\frac{q_i}{a_i}
  -\frac{3d_i k_i}{a_i^2}
  -\frac{2d_i^3}{a_i^3}.
 }
 \tag{UP13}
\]
To verify it, tilt the current posterior by \(e^{zX}\), and
write \(m_i(z)\) for its spin mean. Conditioning on \(\sigma_i=+\)
adds
\(\log(1+m_i(z))-\log(1+m_i(0))\)
to its cumulant generating function. At \(z=0\),
\[
 m_i'=d_i,\qquad m_i''=-k_i,\qquad m_i'''=q_i.
\]
Three derivatives of the logarithm give
\(q_i/a_i+3d_i k_i/a_i^2+2d_i^3/a_i^3\)
for the change of \(\kappa_3(X)\), which is UP13 after negation.
For an already pinned \(i\), all mixed cumulants and \(d_i\)
vanish, so repeated visits satisfy the same identity.

Along the bridge UP9, \(\theta=t-s\). The time-dependent
generator acting on a state function is
\[
 \mathcal L f(A,\theta)
 =-\partial_\theta f(A,\theta)
   +\sum_iw_i a_i
      [f(A+i,\theta)-f(A,\theta)].
 \tag{UP14}
\]
Since
\[
 -\partial_\theta\mathfrak k
   =\kappa_{4,A,\theta}(X)
   =\sum_iw_i q_i,
\]
the possibly signed fourth cumulant cancels exactly against
the first term of UP13. Consequently
\[
 \boxed{
 \mathcal L\mathfrak k
 =-3\mathscr A-2\mathscr B\le0,
 \quad
 \mathscr A=\sum_iw_i\frac{d_i k_i}{a_i},\quad
 \mathscr B=\sum_iw_i\frac{d_i^3}{a_i^2}.
 }
 \tag{UP15}
\]
Both compensator terms are nonnegative in the actual posterior
law. This uses GHS only in nonnegative fields and positive pin
backgrounds.

Finite graphs and finite horizons make all quantities bounded.
Dynkin's identity therefore gives the exact budget
\[
 \boxed{
 E_{P_t}\mathfrak k(A,0)
 =-F'''(t)
  -\int_0^t
     E_{P_t}\{3\mathscr A(A_s,t-s)+
                    2\mathscr B(A_s,t-s)\}\,ds.
 }
 \tag{UP16}
\]
In particular
\[
 E_{P_t}\mathcal K(A,0)
 \le E_{P_t}\mathfrak k(A,0)\le-F'''(t).
 \tag{UP17}
\]
This is a statement about expectations of conditional cumulants,
not the cumulant of a mixture. The generator computation supplies
the necessary mixture correction explicitly.

## 4. Magnetic derivative and ordinary Poisson upper bound

Use the inherited physical-source Lee--Yang product
\[
 F(t)=\sum_\ell\log(1+\lambda_\ell t^2),\qquad
 2\sum_\ell\lambda_\ell=v,\qquad
 12\sum_\ell\lambda_\ell^2=K,\qquad
 b=\max_\ell\lambda_\ell.
 \tag{UP18}
\]
The convergent product is the one used in RR and RP20, for
the original nonnegative source. For \(t\ge0\),
\[
 -F'''(t)
 =12t\sum_\ell\lambda_\ell^2
   \frac{1-\lambda_\ell t^2/3}
        {(1+\lambda_\ell t^2)^3}
 \le Kt,\qquad
 F(t)\le vt^2/2.
 \tag{UP19}
\]
The sum on the left is nonnegative by GHS; no termwise
nonnegativity is asserted when \(\lambda_\ell t^2>3\).
The upper estimate uses only
\((1-x/3)/(1+x)^3\le1\) for \(x\ge0\).
Thus it holds at every real \(t\ge0\), without a
\(bt^2<1\) restriction or a truncated Taylor expansion.

Apply UP8 to the nonnegative \(\mathcal K(A,0)\) and then UP17:
\[
 \boxed{
 r_H(t):=E_{Q_t^0}\mathcal K(A,0)
 \le e^{F(t)}[-F'''(t)]
 \le e^{vt^2/2}Kt.
 }
 \tag{UP20}
\]
Integrating the ordinary rate gives
\[
 \boxed{
 \mathscr I_H^0(t)
 =\int_0^t r_H(s)\,ds
 \le\frac K v\bigl(e^{vt^2/2}-1\bigr).
 }
 \tag{UP21}
\]
In particular the upper estimate applies to the actual pure
nonlinear budget, before adding regression loss.

For the original infinite free state, first fix \(R\) and
its original source coefficients, then exhaust by finite free
outer boxes. The source support is finite. All source and
pin-conditioned moments converge; the plus-event denominators
are bounded below by \(2^{-|A|}\). There are only finitely many
terminal pin sets at fixed \(R\), so the ordinary Poisson
expectations also converge. The finite-graph \(v_H,K_H\) tend to
\(1,\mathfrak B_R\). Hence UP20--UP21 pass directly to
\[
 r_R(t)\le e^{t^2/2}\mathfrak B_Rt,\qquad
 \mathscr I_R^0(t)\le
 \mathfrak B_R(e^{t^2/2}-1).
 \tag{UP22}
\]
No infinite-volume current component, new current law, or
interchange of the scale limit with the outer-box limit is needed.

## 5. Transfer to every original iid count

The ordinary Poisson clock has exactly the original iid marks,
independent of its total count. Therefore
\[
 r_R(t)
 =E_{L\sim\operatorname{Pois}(tW_R)} k_{R,L}.
 \tag{UP23}
\]
For a fixed \(T>0\), the previous multiplicative persistence
estimate RC22, inherited from FP29--FP30, gives eventually
\[
 k_{R,\ell}\ge\Gamma_{f,3T} k_{R,n}
 \quad(0\le n\le\ell\le3TW_R),\qquad
 \Gamma_{f,3T}=e^{-4A_f(3T+1)^2}.
 \tag{UP24}
\]
The direction is important: to bound the rate at count \(n\)
from above, retain its guaranteed contribution to later counts.

For every integer \(n\ge1\), let \(L\sim\operatorname{Pois}(2n)\).
Outside the integer interval \([n,3n]\) one has
\(|L-2n|\ge n+1\). Since \(\operatorname{Var}L=2n\),
\[
 P(n\le L\le3n)
 \ge1-\frac{2n}{(n+1)^2}\ge\frac12.
 \tag{UP25}
\]
This includes the finitely small counts; no asymptotic
Poisson concentration estimate is used.
For \(1\le n\le\lfloor TW_R\rfloor\), UP23--UP25 and UP22 give
\[
 \frac{\Gamma_{f,3T}}2\,k_{R,n}
 \le r_R(2n/W_R)
 \le e^{2T^2}\mathfrak B_R\frac{2n}{W_R}.
 \tag{UP26}
\]
This proves UP5 and the upper iid bound in UP4. Its only
large-\(R\) requirement is the already proved persistence
estimate. The Poisson upper UP22 itself has no such
large-scale restriction.

## 6. Two-sided nonlinear budgets on bounded intervals

The lower bounds are the credited preceding result RC3--RC4,
not new outputs of the field-record comparison. Together with
UP4, for
\(0\le m<n\le\lfloor TW_R\rfloor+1\),
\[
 \begin{split}
 \frac{c_{f,T}\mathfrak B_R}{2W_R^2}
 [n(n-1)-m(m-1)]
 &\le \mathscr I_R(n)-\mathscr I_R(m)\\
 &\le
 \frac{C_{f,T}\mathfrak B_R}{2W_R^2}
 [n(n-1)-m(m-1)].
 \end{split}
 \tag{UP27}
\]
Here \(k_{R,0}=0\) by zero-field symmetry, and
\(\mathscr I_R(n)=W_R^{-1}\sum_{j<n}k_{R,j}\).
Thus the zero budget before the first visit is retained exactly.
For ordinary Poisson times \(0\le a<b\le T\),
\[
 \frac{c'_{f,T}\mathfrak B_R}{2}(b^2-a^2)
 \le \mathscr I_R^0(b)-\mathscr I_R^0(a)
 \le \mathfrak B_R
          \bigl(e^{b^2/2}-e^{a^2/2}\bigr).
 \tag{UP28}
\]
These comparisons determine the fixed-window rate and
cumulative *orders* on the original clocks even if
\(\mathfrak B_R\to0\). They do not select a limiting density
after division by \(\mathfrak B_R\).

The contemporaneously published PM14 gives the sharper
cumulative upper coefficient
\(\mathscr I_R^0(t_R)\le(1/2+o(1))\mathfrak B_Rt_R^2\)
when \(M_Rt_R\to0\), and its iid counterpart. UP28 is not
claimed as an improvement of that cumulative coefficient.
The present advance is the exact finite-graph pointwise
rate estimate and the posterior-cumulant mechanism proving it.

## 7. A paid first-order profile for the actual field record

UP16 additionally measures the loss incurred by revealing the
field-generated record. GHS gives \(d_i\le c_i\le M\) and
\(\operatorname{Var}_{A,\theta}X\le v\). Therefore
\[
 \mathscr A
 \le M\mathcal K(A,\theta)\le M\mathfrak k(A,\theta),
 \qquad
 \mathscr B\le
 M^2\sum_iw_i d_i
 =M^2\operatorname{Var}_{A,\theta}X\le vM^2.
 \tag{UP29}
\]
The supermartingale expectation at every prefix is at most
its initial value \(-F'''(t)\). Consequently UP16 yields
\[
 \boxed{
 0\le -F'''(t)-E_{P_t}\mathfrak k(A,0)
 \le3Mt[-F'''(t)]+2vM^2t.
 }
 \tag{UP30}
\]
The error is proportional to the third-cumulant response plus
an explicitly paid \(M^2t\), not an unweighted \(O(M)\).

For \(x\ge0\),
\[
 0\le1-\frac{1-x/3}{(1+x)^3}
 =\frac{(10/3)x+3x^2+x^3}{(1+x)^3}
 \le\frac{10}{3}x.
 \]
Thus UP19 also gives
\[
 0\le Kt-[-F'''(t)]
 \le\frac{10}{3}Kb\,t^3.
 \tag{UP31}
\]
Combining UP30--UP31, for \(t>0\),
\[
 \boxed{
 0\le1-\frac{E_{P_t}\mathfrak k(A,0)}{Kt}
 \le \frac{10}{3}bt^2+3Mt+\frac{2vM^2}{K}.
 }
 \tag{UP32}
\]
The estimate remains valid if its displayed upper side exceeds
one; its useful regime is explicit.

For the original critical source family, the inherited inputs are
\[
 M_R\to0,\qquad
 \frac{M_R^2}{\mathfrak B_R}\to0,\qquad
 b_R\le\sqrt{\mathfrak B_R/12}.
 \tag{UP33}
\]
On a branch \(\mathfrak B_R\to0\), UP32 therefore proves
\[
 \sup_{0<t\le T}
 \left|
 \frac{E_{P_{R,t}}
       [-\kappa_{3,\mu_A}(X_R)]}
      {\mathfrak B_Rt}-1
 \right|\longrightarrow0
 \quad\text{for every fixed }T<\infty.
 \tag{UP34}
\]
This is a new first-order statement for the indicated actual
field-record conditional cumulant. Its law label and its missing
single-pin denominators matter.

## 8. The still-unpaid ordinary first-order comparison

Write all expectations below on the full count histories. The
following is an exact identity, not an error estimate:
\[
 \begin{split}
 r_H(t)
 &=E_{P_t}\mathfrak k(A,0)
   -\Delta_{\rm den}(t)-\Delta_{\rm law}(t),\\
 \Delta_{\rm den}(t)
 &=E_{P_t}\sum_iw_i
           \frac{m_i(A)k_i(A)}{1+m_i(A)}\ge0,\\
 \Delta_{\rm law}(t)
 &=E_{Q_t^0}[(L_t-1)\mathcal K(A,0)].
 \end{split}
 \tag{UP35}
\]
UP34 would transfer to the ordinary response profile
\(r_R(t)\sim\mathfrak B_Rt\) if the combined signed difference
\(\Delta_{\rm den}+\Delta_{\rm law}\) were
\(o(\mathfrak B_Rt)\) on the claimed time range.
Paying each term separately at that scale is sufficient, but is
not asserted to be necessary.

The present argument pays neither such ordinary-record
comparison. The pointwise bound UP8 gives the finite factor
\(e^{F(t)}\), which approaches \(e^{t^2/2}\), rather than one,
on the variance-one small-Binder branch at a fixed nonzero time.
An absolute record distance of order \(M_R\) also does not pay
UP35, since the available relative input is
\(M_R^2/\mathfrak B_R\to0\), not
\(M_R/\mathfrak B_R\to0\).
This identifies a specific weighted-response budget for a
future refinement while keeping the established matching
upper bounds independent of it.

## 9. Source ledger, author checks, and status

The work uses the following pinned sources.

* [Session 3 relative-pin-transport.md][RP], read in full at
  the starting snapshot, blob
  `0a01230ea1766eef2bfb6fdf1ddae630dc8a819e`:
  RP7--RP10 supplies the exact full-count record density,
  posterior bridge, and its intensity. RP20 uses the physical
  Lee--Yang product and the same zero-source normalization.
  Its stochastic factor-two sandwich is not needed here.
* [Session 3 pin-forcing-persistence.md][FP], read in full,
  blob `5053c5e261140fbfa38368d1267b9303d30e3f28`:
  FP6 supplies the actual one-pin denominators and nonlinear
  rate; FP29--FP30 supplies the forward multiplicative
  persistence used in UP24. Its current-feedback first-hit
  bridge is not re-proved or needed for the new upper bound.
* [response-clock-stability.md][RC], preceding ninth batch,
  blob `6bebd3fef356d4d163f4f3743c3455f95e52cc7b`:
  RC3--RC4 is the already proved lower rate profile, and
  RC22 is the stated finite-window persistence constant.
  The original critical source bounds and their fixed-source
  exhaustion convention are retained.
* The Lee--Yang product and nearest-zero bookkeeping come
  from [session 3 relative-complement-response.md][RR],
  blob `2c6c0e6d039dfe40814d63030136a3627b60c0f9`,
  as incorporated in RP and RC. The derivative estimates
  UP19 and UP31 are computed explicitly above; no signed
  source extension or new zero theorem is invoked.
* After the remote advance, [session 3 pin-production-measure.md][PM],
  blob 6e145e66db52c39fab45df2c9d81a34486cec904 at
  b2c4eaf1beab10d122b1e41e585ef6ad4ede2864:
  the statements and complete proofs through Section 7,
  PM1--PM24, were read for attribution. PM8--PM15 already
  proves the ordinary cumulative upper and relative
  response/terminal-feedback closure. PM20--PM24 uses
  Poisson Mecke and persistence to bound fixed-window
  response and positive production. These are distinct
  from the terminal-field posterior generator UP15 and
  the conditional-cumulant leakage UP30. No new result
  on their current-labelled lift or production measure
  is claimed here.

As an author check, exact spin enumeration on four finite
two-to-four-spin ferromagnetic graphs tested all pin subsets
at residual fields \(0,0.2,1,2\), and the terminal laws at
five positive times. The 164 state/clock checks gave maximum
hard-pin identity residual \(6.4\cdot10^{-16}\) and generator
residual \(1.2\cdot10^{-15}\), with no positive violation of
the upper or leakage bounds. The computation used
`UV_CACHE_DIR=/tmp/unit6-uv-cache uv run python`.
These finite checks are an algebra sanity check; the proof
is UP13--UP20 and does not infer a critical theorem from
small graphs.

The new contributions are the exact compensated
third-cumulant bridge UP13--UP17, the error-free all-time
finite-graph pointwise upper UP20 and its explicit iid
consequence UP26, and the field-record relative
leakage/profile UP30--UP34. The two-sided bounded-window
budgets collect these bounds with the preceding RC lower
profile; PM's stronger cumulative upper coefficient is
retained above. No positive Binder
floor, unique ordinary response profile, growing-time
rate profile, pure power normalization, or conformal
scaling limit has been established.

[RC]: response-clock-stability.md
[RP]: https://github.com/TheorySwampland/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/relative-pin-transport.md
[FP]: https://github.com/TheorySwampland/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-forcing-persistence.md
[RR]: https://github.com/TheorySwampland/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/relative-complement-response.md
[PM]: https://github.com/TheorySwampland/ising-model-cache/blob/b2c4eaf1beab10d122b1e41e585ef6ad4ede2864/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-production-measure.md

## Eleventh-batch continuation: the ordinary profile is paid

[Ordinary pin asymptotics](ordinary-pin-asymptotics.md) pays both
weighted errors in UP35. An exact ordinary residual-field variance
balance and a mixed-cumulant product drift give
\(\mathscr I_R^0(t)=1-F_R''(t)+o(\mathfrak B_Rt^2)\).
One-sided persistence and response-weighted count tails then yield
\(r_R(t)=-F_R'''(t)+o(\mathfrak B_Rt)\) and the corresponding
exact-count profile, uniformly on every fixed normalized window.
On \(\mathfrak B_R\to0\), the ordinary profiles are first-order
linear. The previous proof above is unchanged; its formerly
unpaid ordinary-record interface is resolved by OA43--OA44.
No positive Binder floor or natural growing-window capture follows.
