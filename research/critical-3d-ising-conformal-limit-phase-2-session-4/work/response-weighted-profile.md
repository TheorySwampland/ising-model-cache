# Response-weighted transfer with the full pin record retained

Date: 2026-10-28 (America/Los_Angeles; 2026-10-29 UTC).
Starting baseline: main@0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12.
The unit ENTRY was reread in full. These are author derivations,
not an independent review or a literature-priority claim.

## 1. Outcome and concurrent scalar closure

**Continuation, 2026-10-30 (UTC).**
[Absolute response transfer](absolute-response-transfer.md),
AT15--AT34, now removes this note's extra ratio
\(M_R\mathfrak b_R/B_R\to0\) and its associated dyadic-scale
restriction. A monotone likelihood-shortfall covariance argument
retains the full record and proves an all-scale relative error
\(O_{f,T}(\sqrt{\mathfrak b_R+M_R}+M_R^2/B_R)\) on every fixed
normalized window. The denominator and magnetic three-mark
projection remain paid. No \(B_R\to0\) assumption is required.
WP's finite likelihood bound, no-log modulus and entrywise
posterior proof are unchanged inputs to that stronger theorem.
The new source ledger separately credits session 6's completed
growing scalar cumulative comparison and positive-mass capture;
AT does not yet extend the full record to those growing clocks.

The ordinary Poisson and iid scalar profiles are already paid by
the concurrently published session-6
[ordinary-pin-asymptotics.md][OA], read in full at
d114c32127d690f96d907e514caf86b5c4925922, blob
95d605e3d036ccf22b01aa50305e7b2de91ecd0a.
OA4 compares the ordinary rates with the physical magnetic response
on every fixed normalized window, for the full original critical
source family. OA5 gives the first-order linear profile on any
branch on which the original Binder deficit tends to zero.
Its assumptions do not include the additional overlap condition
used below. Those scalar conclusions are adopted and are not a
new result of this note.

The result here retains more information. It compares, in
unnormalized total variation at the Binder scale, the positive
three-mark response measures on time, the complete count record
through that time, and all three spin positions. One measure uses
the ordinary independent Poisson record and its actual one-pin
denominator. The other uses the actual terminal-field record and
the same terminal pinned third-cumulant kernel.

The additional sufficient condition is
\(M_R\mathfrak b_R/B_R\to0\), where \(M_R\) is the largest
original source-covariance row, \(\mathfrak b_R\) is the original
weighted two-point-square overlap, and \(B_R\) is the Binder
deficit. This condition is paid on every one of the fixed-threshold
positive-density sets supplied by [MD23][MD]. The retained-record
comparison itself does not require \(B_R\to0\).

Forgetting the record gives a further comparison with the actual
magnetic three-mark tensor. The latter step is proved by an
entrywise posterior-generator calculation; scalar mass agreement
alone would not justify it. This does not identify an initial
four-mark tensor or factor the response-selected record. The
four-mark onset conclusion of [IC23--IC25][IC] retains its
microscopic \(W_Rt_R\to0\) scope.

The proof supplies two finite-model estimates which are useful
independently: a full-record likelihood second-moment bound and
a mixed fourth-cumulant pin modulus without a logarithmic loss.
The positive-density statement concerns the stronger retained
record law, not a remaining restriction on OA's scalar theorem.

## 2. Finite original laws and notation

Begin in a finite free zero-field ferromagnetic pair Ising graph
\(H\). Couplings are finite and nonnegative. Fix a finite
nonnegative source, omitting its zero weights:

\[
\begin{gathered}
 X=\sum_{i\in S}w_i\sigma_i,\qquad
 0<v=\mu_HX^2\le1,\qquad K=-\kappa_{4,\mu_H}(X)>0,\\
 G_{ij}=\mu_H(\sigma_i\sigma_j),\qquad
 W=\sum_iw_i,\qquad c_i=\sum_jw_jG_{ij},\qquad
 M=\max_{i\in S}c_i,\\
 \alpha=\sum_iw_ic_i^2\le Mv,\qquad
 \mathfrak b=\sum_{i,j}w_iw_jG_{ij}^2\le v.
\end{gathered}
\tag{WP1}
\]

In particular \(c_i\le\sqrt v\), \(M\le1\), and
\(\sum_iw_ic_i=v\). The later uniform estimates assume \(MW\le A\)
for a fixed finite \(A\). The finite algebraic identities do not
need that assumption.

For a plus-pin set \(A_0\subset S\), use \(\mu_{A_0}\) for the
actual conditional Ising law. To avoid confusing this set with
the bound \(A\), the displays below use \(B_0\) for a generic
pin background:

\[
\begin{gathered}
 m=\mu_{B_0}X,\quad V=\operatorname{Var}_{\mu_{B_0}}X,\quad
 m_i=\mu_{B_0}\sigma_i,\quad a_i=1+m_i,\\
 C_{ij}=\operatorname{Cov}_{\mu_{B_0}}(\sigma_i,\sigma_j),\quad
 d_i=\operatorname{Cov}_{\mu_{B_0}}(X,\sigma_i),\quad
 k_i=-\kappa_{3,\mu_{B_0}}(X,X,\sigma_i),\\
 \zeta_i=k_i/a_i,\qquad
 K_0(B_0)=\sum_iw_i\zeta_i,\qquad
 \mathfrak k(B_0)=-\kappa_{3,\mu_{B_0}}(X)=\sum_iw_i k_i,\\
 a_0(B_0)=\sum_iw_i(d_i/a_i)^2.
\end{gathered}
\tag{WP2}
\]

FKG, GHS and the hard-pin limit give
\(C_{ij},d_i,k_i\ge0\), \(C_{ij}\le G_{ij}\),
\(d_i\le c_i\), \(V\le v\), \(1\le a_i\le2\), and
\(K_0\le\mathfrak k\le2K_0\). An already pinned slot has
zero covariance and zero mixed cumulants. Repeated visits
therefore remain in all records and have zero state increment.

Let \(Q_t\) be the full record of independent Poisson processes
of rates \(w_i\), through time \(t\). Its visited set is \(A_t\)
and its total count is \(N_t\). Let \(P_t\) be the actual
terminal-field record: sample
\(\sigma\sim\mu_t=e^{tX-F(t)}\mu_H\), where
\(F(t)=\log\mu_He^{tX}\), and then, conditional on that spin,
sample Poisson records of rates
\(2w_i\mathbf1_{\{\sigma_i=+\}}\), through time \(t\).
The exact density on counts, ordered labels and arrival times is

\[
 L_t=\frac{dP_t}{dQ_t}
    =2^{N_t}\mu_H(\sigma_{A_t}=+)e^{-F(t)},\qquad E_{Q_t}L_t=1.
\tag{WP3}
\]

This is the original RP/UP record. In particular \(P_t\) for
different terminal horizons is not asserted to be one evolving
field-record process. For a fixed terminal horizon \(t\), its
prefix posterior at time \(s\le t\) is
\(\mu_{A_s,t-s}\propto\mathbf1_{\{\sigma_{A_s}=+\}}
e^{(t-s)X}\mu_H\), with next-event intensity
\(w_i(1+\mu_{A_s,t-s}\sigma_i)\).

Write
\[
 r(t)=E_{Q_t}K_0(A_t),\qquad I(t)=\int_0^t r(s)\,ds.
\]
The preceding [UP20][UP] and [PM20--PM21][PM] give
\[
\begin{gathered}
 r(t)\le e^{vt^2/2}Kt,\qquad
 E_{Q_t}[N_tK_0(A_t)]=tWr(t)+tr'(t),\\
 (1+2Mt)r'(t)\ge-(2MWt+4M)r(t).
\end{gathered}
\tag{WP4}
\]
These are adopted finite-model inputs. The stronger scalar
comparison OA4 is kept separate from the retained-record proof.

## 3. A full-record likelihood second moment

Let \(\sigma,\sigma'\) be independent replicas and put
\(Y=\sum_iw_i\sigma_i\sigma'_i\). Summing the independent
Poisson counts in WP3 gives the exact identity

\[
 \boxed{\quad E_{Q_t}L_t^2
       =E_{\mu_t\otimes\mu_t}e^{tY}.\quad}
\tag{WP5}
\]

Indeed \(4\mathbf1_{\{\sigma_i=\sigma'_i=+\}}-1
=\sigma_i+\sigma'_i+\sigma_i\sigma'_i\).
The two linear terms produce the two \(\mu_t\) replicas, and
the factor \(e^{-2F(t)}\) normalizes them. Arrival times
conditional on the counts are the same under both laws, so
this is a statement for the full record, not just the visited set.

### 3.1 A two-layer zero-field comparison

Fix \(t\). Interpolate interlayer couplings \(s w_i\) between
the two copies of source site \(i\), for \(0\le s\le t\).
For the moment set all physical fields to zero, and let
\(\mathcal G_s\) be the two-point matrix on the source vertices
of both layers in this doubled graph. Differentiating an
interlayer bond and applying the zero-field Lebowitz pairing
bound gives the entrywise inequality
\(\mathcal G_s'\le\mathcal G_s\mathcal A\mathcal G_s\),
where \(\mathcal A\) has off-layer diagonal blocks
\(\operatorname{diag}(w_i)\).

Put
\[
 H_0=(\sqrt{w_i}G_{ij}\sqrt{w_j})_{ij},\quad
 \mathcal H_s=\mathcal D\mathcal G_s\mathcal D,\quad
 \mathcal D=\operatorname{diag}(\sqrt w,\sqrt w),\quad
 P=\begin{pmatrix}0&I\\I&0\end{pmatrix}.
\]
Then
\[
\begin{gathered}
 \mathcal H_s'\le\mathcal H_sP\mathcal H_s,\qquad
 \mathcal H_0=\operatorname{diag}(H_0,H_0),\\
 \|H_0\|_{\mathrm{op}}\le M,\qquad
 \|H_0\|_{\mathrm{HS}}^2=\mathfrak b.
\end{gathered}
\tag{WP6}
\]
The operator bound is the Schur test with positive vector
\((\sqrt{w_i})_i\): its weighted row ratio is \(c_i\le M\).
The matrix is positive semidefinite, as a weighted covariance.

The entrywise differential system is cooperative on nonnegative
matrices. Its equality solution, or its nonnegative Neumann
series followed by comparison, gives
\[
 0\le\mathcal H_s
 \le\mathcal H_0(I-sP\mathcal H_0)^{-1}
       \qquad (sM<1).
\tag{WP7}
\]
For example the comparison follows first with a strictly
enlarged initial matrix, by a first-crossing argument for the
entrywise polynomial vector field, then by decreasing the
enlargement. The equality solution exists up to \(sM<1\).
There are no unweighted exterior rows to control: the only
interpolated edges have endpoints in the two copies of \(S\).

The initial block matrix commutes with \(P\). Diagonalizing
the two-layer swap, or bounding its Neumann series, yields
\[
\begin{gathered}
 \|\mathcal H_s\|_{\mathrm{HS}}^2
       \le \frac{2\mathfrak b}{(1-sM)^2},\\
 \sum_{j,\ \text{both layers}}w_j
       \mathcal G_s(i,j)
       \le\frac{c_i}{1-sM}.
\end{gathered}
\tag{WP8}
\]
For the row estimate, successive powers of \(H_0\) applied
to \(\sqrt w\) are bounded by successive powers of \(M\)
times \(H_0\sqrt w\). All terms are nonnegative.

### 3.2 Restore the physical fields and bound the overlap variance

Now restore physical fields \(t w_i\) in both layers, keeping
interlayer coupling \(s w_i\). GHS covariance domination along
nonnegative fields and integration from zero field give
\[
 \operatorname{Cov}_{s,t}(\sigma_u,\sigma_v)
          \le\mathcal G_s(u,v),\qquad
 m_i(s,t)\le\frac{t c_i}{1-sM}.
\tag{WP9}
\]
Let \(u_i=\sqrt{w_i}m_i(s,t)\). Layer symmetry gives the same
vector in both layers and
\(\|u\|^2\le t^2\alpha/(1-sM)^2\).

Apply the zero-field Lebowitz bound on the finite graph with
its field ghost. Even products have the same expectations
before and after fixing the ghost. Consequently
\[
\begin{split}
 &\operatorname{Cov}_{s,t}
   (\sigma_i\sigma'_i,\sigma_j\sigma'_j)\\
 &\quad\le
 \langle\sigma_i\sigma_j\rangle_{s,t}
 \langle\sigma'_i\sigma'_j\rangle_{s,t}
 +\langle\sigma_i\sigma'_j\rangle_{s,t}
  \langle\sigma'_i\sigma_j\rangle_{s,t}.
\end{split}
\]
The weighted raw two-point blocks are bounded by the
corresponding blocks of \(\mathcal H_s\) plus \(uu^{\mathsf T}\).
Using \((a+b)^2\le2a^2+2b^2\) in both blocks and layer symmetry,
\[
 \operatorname{Var}_{s,t}Y
 \le\frac{2\mathfrak b}{(1-sM)^2}
       +\frac{4t^4\alpha^2}{(1-sM)^4}.
\tag{WP10}
\]
The raw correlations, rather than only their truncated parts,
are required in this ghost pairing inequality.

For \(\Psi_t(s)=\log E_{\mu_t\otimes\mu_t}e^{sY}\), one has
\(\Psi_t(0)=0\), \(\Psi_t'(0)=\sum_iw_im_i(t)^2\le t^2\alpha\),
and \(\Psi_t''(s)=\operatorname{Var}_{s,t}Y\).
Integrating WP10 twice proves the explicit finite bound
\[
 \boxed{
 \log E_{Q_t}L_t^2
 \le t^3\alpha+
       \frac{t^2\mathfrak b}{(1-tM)^2}
       +\frac{2t^6\alpha^2}{(1-tM)^4},
       \qquad tM<1.}
\tag{WP11}
\]

For every fixed \(T<\infty\), \(TM\le1/2\), and \(0\le t\le T\),
WP1 and \(E L_t=1\) imply
\[
 \boxed{\quad
 \operatorname{Var}_{Q_t}L_t
       \le C_Tt^2(\mathfrak b+Mt),\qquad
 \sup_{t\le T}\operatorname{Var}_{Q_t}L_t
       \le C_T(\mathfrak b+M).
 \quad}
\tag{WP12}
\]
The constant is independent of the graph and source size.
An entropy estimate alone would not imply this second-moment
bound. This proof keeps the doubled ferromagnetic graph and
its field normalization explicit.

## 4. A pin modulus without a logarithmic loss

The original current identities here are the finite identities
of [FP][FP], [ML][ML] and [EM3--EM7][EM]. No infinite complete
component is assumed. Let \(\mathbb Q\) choose the ordered
original source pair with weights \(w_xw_yG_{xy}/v\), then the
two original currents with boundaries \(x\triangle y\) and
\(\varnothing\). Retain their complete union component \(C\)
of \(x\), and let \(D=H\setminus C\).

For a background \(B_0\), let
\[
 \Lambda_{B_0}=vZ_C(B_0)\mathbb Q,\qquad
 Z_C(B_0)=\mathbf1_{\{B_0\cap C=\varnothing\}}
       \left(\frac{a_D(B_0)}{a_H(B_0)}\right)^2 .
\]
It has mass \(V\), and \(0\le Z_C(B_0)\le1\). On its support put
\[
 A_i=m_i-\mathbf1_{\{i\in D\}}\mu_{D,B_0}\sigma_i,\qquad
 A_X=m-\mu_{D,B_0}X_D=\sum_iw_iA_i.
\]
Both are nonnegative by the original domain GKS comparison.
The exact visit and switching identities give
\[
\begin{gathered}
 k_i=2\int A_i\,d\Lambda_{B_0},\\
 \int A_i^2\,d\Lambda_{B_0}
       =\Lambda_{B_0}(i\in C)-d_i^2
       \le c_i^2.
\end{gathered}
\tag{WP13}
\]
For the last bound use \(Z_C\le1\) and the original zero-field
switching contraction
\(v\mathbb Q(i\in C)=c_i^2\). Coincident source marks are included.

Add a soft field \(\theta X\) to this same background. The
finite component partition identity dresses the same original
measure by
\[
 \Lambda_{B_0,\theta}
  =e^{-2[F_{H,B_0}(\theta)-F_{D,B_0}(\theta)]}\Lambda_{B_0},
 \qquad
 \operatorname{Var}_{B_0,\theta}X=\Lambda_{B_0,\theta}(1).
\tag{WP14}
\]
Here the logarithmic moment generating functions vanish at
\(\theta=0\); the complement source is \(X_D\). Twice
differentiating at zero gives
\[
 \kappa_{4,\mu_{B_0}}(X)
 =4\int A_X^2\,d\Lambda_{B_0}
     -2\int(V-V_D)\,d\Lambda_{B_0}.
\tag{WP15}
\]

The inherited DSS arbitrary-real-field covariance bound, applied
after a further real tilt of \(X\), gives the centered MGF
\[
 \mu_{B_0}e^{z(X-m)}\le e^{vz^2/2}\quad(z\in\mathbb R).
\]
Its two-sided tail bound implies
\(\mu_{B_0}(X-m)^4\le16v^2\). Since \(V_D\ge0\),
WP15 therefore yields
\[
 4\int A_X^2\,d\Lambda_{B_0}
 \le\kappa_4(X)+2V^2
 =\mu_{B_0}(X-m)^4-V^2
 \le16v^2.
\tag{WP16}
\]
The cumulant in this display is in the conditional state; no
positive-field fourth-cumulant sign was used.

Differentiate the first identity in WP13 under \(\theta X\).
Writing \(q_i=\kappa_{4,\mu_{B_0}}(X,X,X,\sigma_i)\), and
\(d_i^D=\operatorname{Cov}_{D,B_0}(X_D,\sigma_i)\), set
\(d_i^D=0\) for \(i\in C\). Then
\[
 -q_i=2\int\{d_i-d_i^D-2A_iA_X\}\,d\Lambda_{B_0}.
\]
Both \(d_i,d_i^D\) lie in \([0,c_i]\). Cauchy--Schwarz,
WP13 and WP16 prove
\[
 \boxed{\quad
 |\kappa_{4,\mu_{B_0}}(X,X,X,\sigma_i)|
       \le10v c_i .
 \quad}
\tag{WP17}
\]

The exact UP13 pin update is
\[
 \Delta_i\mathfrak k
 =-\frac{q_i}{a_i}-\frac{3d_i k_i}{a_i^2}
                       -\frac{2d_i^3}{a_i^3}.
\]
WP13 also gives \(k_i\le2c_i\sqrt V\). Using
\(c_i\le\sqrt v\), \(d_i\le c_i\) and \(a_i\ge1\) proves
\[
 \boxed{\quad
 |\Delta_i\mathfrak k(B_0)|\le18v c_i.
 \quad}
\tag{WP18}
\]
All these statements are uniform in the actual plus-pin
background. They do not assume a typical pin set or small
conditional magnetization.

## 5. Integrated variance at the response scale

The finite mixed inequality [PO9][PO], with its full
disagreement-replica proof read, gives
\[
 \kappa_4(X,X,\sigma_i,\sigma_j)
       \le2(m_i k_j+m_j k_i).
\]
Contracting the \(j\) slot with the original \(w_j\) yields
\[
 q_i\le2m_i\mathfrak k+2m k_i.
\tag{WP19}
\]
This is an upper bound for a possibly signed fourth cumulant,
not a sign assertion. It holds in every nonnegative-field
and hard-plus-pin state used here.

For the total negative jump rate
\(V^-(B_0)=\sum_iw_i[-\Delta_i\mathfrak k(B_0)]_+\),
WP18's exact update and WP19 imply
\[
 V^-(B_0)\le(6m+3M)K_0(B_0)+2Ma_0(B_0).
\tag{WP20}
\]
For example the \(q_i\) contribution is at most
\(2m\mathfrak k+2mK_0\le6mK_0\).
The other two terms are bounded using \(d_i/a_i\le M\).

Each pin raises the source mean by at most \(M\), so
\(m(A_t)\le MN_t\). The exact Mecke identity WP4 therefore
gives
\[
 \int_0^t E_{Q_s}[m(A_s)K_0(A_s)]\,ds
 \le M\left[
       W\int_0^t sr(s)\,ds+tr(t)-I(t)\right].
\tag{WP21}
\]
For \(MW\le A\), \(v\le1\), \(t\le T\), the UP rate upper
bound and \(a_0\le\alpha\) imply
\[
 \int_0^t E_{Q_s}V^-(A_s)\,ds
       \le C_{A,T}Kt^2+2M\alpha t.
\tag{WP22}
\]
Starting with \(\mathfrak k(\varnothing)=0\), positive minus
negative jump variation telescopes to \(E\mathfrak k(A_t)\).
Since this expectation is at most \(2r(t)\),
\[
 \int_0^t E_{Q_s}\sum_iw_i
             |\Delta_i\mathfrak k(A_s)|\,ds
       \le C_{A,T}(K+M^2)t.
\tag{WP23}
\]

At a fixed \(s\), the pin set is a product Bernoulli set with
parameters \(q_i(s)=1-e^{-sw_i}\). Product Efron--Stein,
with \(\Delta_i=0\) when \(i\) is already pinned, gives
\[
\begin{split}
 \operatorname{Var}_{Q_s}\mathfrak k(A_s)
 &\le\sum_i q_i(s) E_{Q_s}(\Delta_i\mathfrak k)^2\\
 &\le18vMs\,
       E_{Q_s}\sum_iw_i|\Delta_i\mathfrak k|.
\end{split}
\tag{WP24}
\]
The first inequality follows by writing the usual
\(q_i(1-q_i)\) factor against the law with coordinate \(i\)
removed; \(E_{Q_s}(\Delta_i f)^2\) already contains \(1-q_i\).
Integrating and using WP23 proves
\[
 \boxed{\quad
 \int_0^t\operatorname{Var}_{Q_s}\mathfrak k(A_s)\,ds
       \le C_{A,T}M(K+M^2)t^2,\qquad 0<t\le T.
 \quad}
\tag{WP25}
\]
This is an integrated variance estimate. It does not assert
pointwise concentration of the response at each record time.

## 6. The actual one-pin denominator can be paid directly

The following payment is distinct from the likelihood estimate.
It also overlaps the scalar denominator payment of OA19/OA43,
which uses an actual posterior product drift. Here a terminal
Mecke calculation uses the existing PM overlap bound.

For the actual \(\zeta_i\) in WP2, put
\[
 \Gamma_{ij}(B_0)
 =\tfrac12[\zeta_i(B_0+j)-\zeta_i(B_0)
                  +\zeta_j(B_0+i)-\zeta_j(B_0)].
\]
PM17--PM18 defines a nonnegative compensated production
\(\widehat Q_{ij}\) with \(\Gamma_{ij}\le\widehat Q_{ij}\);
PM29 proves the deterministic, original-correlation overlap
bound
\[
 \sum_{ij}w_iw_jG_{ij}\widehat Q_{ij}(B_0)
       \le2M^2(v+2m(B_0)^2).
\tag{WP26}
\]
Its source is the zero-field ghost pairing upper bound
contracted with the original nonnegative \(X\).
No signed-source pairing upper bound is assumed.

Single-pin mean increments imply
\(m_i(A_t)\le\sum_jN_j(t)G_{ij}\).
Ordinary Poisson Mecke and symmetry of \(w_iw_jG_{ij}\)
then give, for the denominator discrepancy
\(\Delta_Q(t)=E_{Q_t}[\mathfrak k(A_t)-K_0(A_t)]\),
\[
\begin{split}
 \Delta_Q(t)
 &\le t\sum_{ij}w_iw_jG_{ij}
                   E_{Q_t}\zeta_i(A_t+j)\\
 &\le tMr(t)
       +tE_{Q_t}\sum_{ij}w_iw_jG_{ij}\Gamma_{ij}(A_t)\\
 &\le tMr(t)+2tM^2(v+2E_{Q_t}m(A_t)^2).
\end{split}
\tag{WP27}
\]
The unchanged PM26 product-record mean estimate is
\(E_{Q_t}m(A_t)^2\le t^2v^2+t\alpha\). Thus
\[
 \boxed{\quad
 \Delta_Q(t)
 \le tMr(t)+2tM^2(v+2t^2v^2+2t\alpha).
 \quad}
\tag{WP28}
\]

For completeness the full-count density WP3 has the exact
terminal Papangelou identity
\[
 E_{P_t}[N_j f(A_t)]
   =tw_jE_{P_t}[(1+m_j(A_t))f(A_t+j)].
\tag{WP29}
\]
It follows either directly from the count density or by
inserting one event into WP3. In particular, using
\(1+m_j\le2\), the same symmetric contraction as in WP27,
UP17, and posterior Jensen,
\[
\begin{gathered}
 E_{P_t}m(A_t)^2
       \le\mu_t X^2
       =F''(t)+F'(t)^2\le v+v^2t^2,\\
 0\le\Delta_P(t):=E_{P_t}[\mathfrak k-K_0]
 \le2tM[-F'''(t)]
       +4tM^2(3v+2v^2t^2).
\end{gathered}
\tag{WP30}
\]
OA43 is a sharper concurrent bound for this last scalar
quantity. The ordinary bound WP28 is sufficient below.
Both retain the exact single-pin denominator and all repeated
counts. No spatial exclusion event is needed in this step.

## 7. Full-record, time and three-mark transfer

Define the positive mixed kernel
\[
 D_{xyi}(B_0)
       =-\kappa_{3,\mu_{B_0}}(\sigma_x,\sigma_y,\sigma_i)\ge0.
\]
Let the record space at time \(s\) retain every count, its site
label and its arrival time in \([0,s]\). On the disjoint union
of these spaces over \(0<s\le t\), with three ordered marks,
define
\[
\begin{aligned}
 d\mathsf M_Q^t(s,\omega,x,y,i)
 &=ds\,Q_s(d\omega)\,
       w_xw_yw_i\frac{D_{xyi}(A_s)}{1+m_i(A_s)},\\
 d\mathsf M_P^t(s,\omega,x,y,i)
 &=ds\,P_s(d\omega)\,w_xw_yw_iD_{xyi}(A_s).
\end{aligned}
\tag{WP31}
\]
The first is the actual ordinary compensated nonlinear response
measure. The second is the terminal-field-record response with
its terminal pinned kernel. It is a family of terminal bridges,
not a claim about an unchanged physical field at all times.
Their total masses are \(I(t)\) and
\(\int_0^tE_{P_s}\mathfrak k(A_s)\,ds\), respectively.

Write \(\|\cdot\|_1\) for the variation norm of a signed finite
measure, without a factor \(1/2\). Since the common kernel
is nonnegative, WP3 gives the exact uncompensated comparison
cost
\[
 J(t):=\int_0^tE_{Q_s}[|L_s-1|\mathfrak k(A_s)]\,ds.
\tag{WP32}
\]
For a nonnegative random variable \(Z\) and \(E L=1\),
\[
 E[|L-1|Z]
 \le EZ\,\sqrt{\operatorname{Var}L}
       +\sqrt{\operatorname{Var}L\operatorname{Var}Z}.
\]
Apply this with \(Z=\mathfrak k(A_s)\). WP4 gives
\(EZ\le2e^{T^2/2}Ks\), WP12 controls the likelihood variance,
and WP25 controls the integrated response variance. Cauchy--Schwarz
in time yields, uniformly for \(0<t\le T\),
\[
 J(t)\le C_{A,T}t^2
 \left[
 K\sqrt{\mathfrak b+M}
 +\sqrt{M(\mathfrak b+M)(K+M^2)}
 \right].
\tag{WP33}
\]
For clarity, the second time integral has
\(\int_0^t\operatorname{Var}L_s\,ds
\le C_T(\mathfrak b+M)t^3\);
together with WP25 its square root has a factor \(t^{5/2}\),
bounded by \(\sqrt T\,t^2\). Thus the displayed bound remains
uniform as \(t\) tends to zero.

Integrating WP28 pays the missing denominator at cost at most
\(C_Tt^2(MK+M^2)\). Therefore the main finite-model estimate is
\[
 \boxed{
 \|\mathsf M_P^t-\mathsf M_Q^t\|_1
 \le C_{A,T}t^2
 \left[
 K\sqrt{\mathfrak b+M}
 +\sqrt{M(\mathfrak b+M)(K+M^2)}
 +MK+M^2
 \right],
 }
\tag{WP34}
\]
whenever \(v\le1\), \(MW\le A\), \(TM\le1/2\), and \(0<t\le T\).

This is an absolute response-weighted record estimate. OA44
controls a signed expectation
\(E_Q[(L-1)K_0]\). Such a signed bound can be smaller through
cancellation and does not alone imply WP34. Conversely, the
extra hypothesis needed to make WP34 relatively small is
not needed in OA's scalar theorem.

## 8. The magnetic three-mark projection is a separate step

At a posterior state with nonnegative residual field \(\theta w\),
write \(D_{abc}=-\kappa_3(\sigma_a,\sigma_b,\sigma_c)\) and
\(q_{abci}=\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_i)\).
Differentiating the actual pin factor
\(\log(1+m_i)\) in three separate spin fields gives
\[
\begin{split}
 \Delta_iD_{abc}
 ={}&-\frac{q_{abci}}{a_i}
 -\frac{C_{ai}D_{bci}+C_{bi}D_{aci}+C_{ci}D_{abi}}{a_i^2}\\
 &-\frac{2C_{ai}C_{bi}C_{ci}}{a_i^3}.
\end{split}
\tag{WP35}
\]
The formula includes coincident marks. The mixed OA14 is
its contraction in the first two slots; that concurrent
mixed supermartingale is credited.

On the actual bridge, the generator is
\(\mathcal L_{\rm fld}=-\partial_\theta+
\sum_iw_i a_i\Delta_i\).
Since
\(-\partial_\theta D_{abc}=\sum_iw_iq_{abci}\),
the potentially signed fourth cumulants cancel before any
estimate:
\[
 \boxed{
 \mathcal L_{\rm fld}D_{abc}
 =-\sum_iw_i
    \frac{C_{ai}D_{bci}+C_{bi}D_{aci}+C_{ci}D_{abi}}{a_i}
   -2\sum_iw_i\frac{C_{ai}C_{bi}C_{ci}}{a_i^2}
 \le0.
 }
\tag{WP36}
\]
FKG and GHS make each displayed factor nonnegative.
This proves, entrywise,
\[
 E_{P_t}D_{abc}(A_t)
       \le D_{abc}(\mu_t).
\tag{WP37}
\]
Contracting WP36 with the three original source weights
recovers the exact UP scalar drift, so UP30 bounds the
total loss:
\[
 0\le -F'''(t)-E_{P_t}\mathfrak k(A_t)
       \le3Mt[-F'''(t)]+2vM^2t.
\tag{WP38}
\]

Define the unpinned physical magnetic measure on time and
three positions by
\[
 d\mathsf M_{\rm mag}^t(s,x,y,i)
       =ds\,w_xw_yw_i
         [-\kappa_{3,\mu_s}(\sigma_x,\sigma_y,\sigma_i)].
\]
Let \(\operatorname{pr}\) forget only the record in WP31.
WP37 says
\(\operatorname{pr}_*\mathsf M_P^t\le\mathsf M_{\rm mag}^t\)
as finite measures. Integrating WP38 gives
\[
 \|\mathsf M_{\rm mag}^t
           -\operatorname{pr}_*\mathsf M_P^t\|_1
 \le MKt^3+vM^2t^2,
\tag{WP39}
\]
where UP19 supplies \(-F'''(s)\le Ks\).
Consequently WP34 also bounds
\(\|\mathsf M_{\rm mag}^t-
\operatorname{pr}_*\mathsf M_Q^t\|_1\), after adding
the explicitly paid right side of WP39.

There is no retained-record version of
\(\mathsf M_{\rm mag}^t\) specified by this projection.
In particular WP37 does not assert independence of a
response-selected record and its marks, and it does not
replace the finite-field third tensor by a zero-field fourth
tensor.

## 9. Ordered exhaustion and the critical source family

Now take the prescribed critical nearest-neighbor Ising free
state on \(\mathbb Z^3\), with a fixed nonzero nonnegative
compact smooth source \(f\), and its original normalization
\[
 X_R=\sum_iw_{R,i}\sigma_i,\qquad
 w_{R,i}=
 \frac{f(i/R)}
 {\sqrt{\mu(\sum_jf(j/R)\sigma_j)^2}},\qquad
 \mu X_R^2=1,\qquad B_R=-\kappa_4(X_R).
\tag{WP40}
\]
For fixed \(R\), retain these coefficients and first exhaust
finite free outer boxes. All finite-source conditional moments
converge; plus-event denominators are at least \(2^{-|A|}\).
There are finitely many terminal pin sets. The full-count
densities are bounded at fixed source and bounded time by
an exponential in the Poisson count, which has every required
finite moment. Thus WP3, WP11, WP25, WP28 and WP34 pass to
the original infinite free state.

The current argument WP13--WP18 is used at finite outer volume
only; its resulting spin-moment estimates pass by this same
limit. No complete infinite current component or interchange
with \(R\to\infty\) is needed.

The adopted all-scale critical inputs from PE/PM13,
[SS8--SS13][SS] and IC are
\[
\begin{gathered}
 M_R\to0,\quad \mathfrak b_R\to0,\quad
 1\le M_RW_R\le A_f,\quad
 \frac{M_R^2}{B_R}\to0,\\
 \eta_R=m_c(W_R\|w_R\|_\infty)\to0,\qquad
 B_RW_R^2\eta_R^2\ge3/8.
\end{gathered}
\tag{WP41}
\]
Here \(m_c(h)\) is the actual critical homogeneous
magnetization. No rate of its continuity is assumed.

Introduce the additional sufficient condition
\[
 \Theta_R:=\frac{M_R\mathfrak b_R}{B_R}\longrightarrow0.
\tag{WP42}
\]
Dividing WP34 by \(B_Rt^2\) leaves the explicit remainder
\[
 C_{f,T}\left[
 \sqrt{\mathfrak b_R+M_R}
 +\sqrt{
  \frac{M_R(\mathfrak b_R+M_R)}{B_R}
       \left(1+\frac{M_R^2}{B_R}\right)}
 +M_R+\frac{M_R^2}{B_R}\right],
\tag{WP43}
\]
which tends to zero under WP41--WP42.
For every fixed \(T\),
\[
 \boxed{
 \sup_{0<t\le T}
 \frac{\|\mathsf M_{P,R}^t-\mathsf M_{Q,R}^t\|_1}
      {B_Rt^2}\longrightarrow0,\qquad
 \sup_{0<t\le T}
 \frac{\|\mathsf M_{{\rm mag},R}^t
        -\operatorname{pr}_*\mathsf M_{Q,R}^t\|_1}
      {B_Rt^2}\longrightarrow0.
 }
\tag{WP44}
\]
The first statement retains the complete record through the
selected time and all three marks. The second has forgotten
the record and uses the actual unpinned magnetic three-mark
kernel.

The measures have paid positive denominators. From the
physical Lee--Yang product, with
\(2\sum_\ell\lambda_{R,\ell}=1\) and
\(12\sum_\ell\lambda_{R,\ell}^2=B_R\),
\[
\begin{split}
 \mathsf M_{{\rm mag},R}^t(1)
 &=1-F_R''(t)\\
 &=2t^2\sum_\ell\lambda_{R,\ell}^2
       \frac{3+\lambda_{R,\ell}t^2}
            {(1+\lambda_{R,\ell}t^2)^2}\\
 &\ge\frac{B_Rt^2}{2(1+T^2/2)^2},
       \qquad 0<t\le T.
\end{split}
\tag{WP45}
\]
WP39 and WP44 show that the other masses have the same
positive order, uniformly in this range. Hence WP44 also
implies convergence in total variation of the normalized
probability measures, using each measure's own mass. For example,
the probability-TV distance is at most the unnormalized
variation divided by either reference mass, up to a factor
which tends to one.

No Binder-vanishing hypothesis was used in WP44--WP45.
If \(B_R\to0\), the time marginal after division by a fixed
horizon \(t\) has density converging in \(L^1\) to \(2u\,du\)
on \(0<u<1\), by the Lee--Yang derivative estimate UP31
and WP44. This retains a comparison of the associated
three-mark measures, not independence between the rescaled
time and the marks. The corresponding scalar ordinary
profile is already OA5 on every scale, including those
outside WP42.

## 10. The extra condition is paid on actual good dyadic scales

The original source estimates are
\[
\begin{gathered}
 \chi_R=\sum_{|x|_\infty\le R}G(x),\qquad
 M_R\le C_f\frac{\sqrt{\chi_R}}{R^{3/2}},\qquad
 \mathfrak b_R\le C_f\chi_R^{-1/2},\\
 W_R^2\asymp_f R^3/\chi_R.
\end{gathered}
\tag{WP46}
\]
These are the adopted [SS8--SS13][SS] block/source estimates and IC17;
no new exponent is assumed. Combining them with WP41 gives
\[
 \boxed{\quad
 \Theta_R
 \le C_f\,\frac{R^{3/2}}{\chi_R}\eta_R^2.
 \quad}
\tag{WP47}
\]

The exact [MD23][MD] input is as follows. For every
\(1<s<3/2\), there are fixed \(c_s^*>0,C_s<\infty\) such that
\[
\begin{gathered}
 \#\{1\le j\le N:
       \chi_{2^j}\ge c_s^*2^{3j/2}\}
       \ge\delta_sN-C_s,\qquad N\ge1,\\
 \delta_s=\frac43\frac{3/2-s}{2-s}.
\end{gathered}
\tag{WP48}
\]
The complete MD proof was read at
1b5a50ee7d692275cce2f1408241dd0b99da4908, blob
6a8fe833e166e06dbfb56d5fa54e2ded3726c8a6.
Its ingredients are the original susceptibility-history
inequality and the sliding-scale infrared upper growth,
followed by the completed-excursion record estimate and
return to dyadic radii. No result about an auxiliary state
is substituted for the original \(\chi\).

Consequently, for every fixed \(0<\delta<2/3\), choose
the corresponding fixed threshold \(c_\delta>0\) and set
\[
 \mathcal G_\delta=
 \{2^j:\chi_{2^j}\ge c_\delta2^{3j/2}\}.
\]
It has dyadic lower density at least \(\delta\), and
\[
 \Theta_R\le C_{f,\delta}\eta_R^2\longrightarrow0
       \quad(R\to\infty,\ R\in\mathcal G_\delta).
\tag{WP49}
\]
Thus both retained-measure statements WP44 hold along
these actual good scales, without a Binder-vanishing
assumption. If a sequence within this one fixed-threshold
set also has \(B_R\to0\), it additionally has the linear
scalar and quadratic-time profiles already described.
This conditional sentence does not assert the existence
of a positive-density Binder-vanishing subsequence.

There is no assertion of one common threshold at density
exactly \(2/3\), an all-radius \(R^{3/2}\) floor, or bounded
gaps. Outside these sets the already paid all-radius
\(\chi_R\ge cR^{4/3}\) gives only
\(\Theta_R\le C_fR^{1/6}\eta_R^2\). Continuity
\(\eta_R\to0\) alone does not make this last expression
vanish. This is a limitation of the present retained-record
estimate; it is not an open qualification of OA4--OA5.

## 11. Provenance and precise remaining scope

The adopted and additional parts are separated as follows.

- [OA][OA], at d114c32127d690f96d907e514caf86b5c4925922,
  was read in full, including the positive ordinary residual-field
  variance balance, the mixed-cumulant product drift, the local
  averaging proof, and response-weighted iid tails. OA4 proves
  \(r_R(t)=-F_R'''(t)+o(B_Rt)\) and the analogous iid profile
  on every fixed window under WP41 and \(W_R\to\infty\);
  OA5 additionally assumes \(B_R\to0\) to obtain the coefficient
  \(B_Rt\). Its OA43--OA44 pays the signed scalar law and
  denominator discrepancies. The updated UP file at that same
  commit has its previous proof unchanged and adds only the
  continuation pointer to OA.
- [UP][UP], preceding blob
  75a327cbda4c6e8bb0407df9a2817df176158f40, supplies
  the exact record density and posterior bridge, the pin update,
  the finite ordinary upper, and the scalar actual-record leakage.
  The entrywise three-spin generator WP35--WP37 is written
  explicitly here, with OA14--OA15 credited for its mixed
  contraction. A scalar equality is not used to infer a marked law.
- [PM][PM], blob 6e145e66db52c39fab45df2c9d81a34486cec904
  at 48c9ff93dc64f880e7aa12d64d5528021dff930c, was read
  through its complete production, Mecke, mean-square, and
  overlap proofs. PM20--PM21 and PM26/PM29 are the precise
  unchanged inputs in WP21 and WP26--WP30.
- [PO][PO] supplies the actual conditional mixed fourth-cumulant
  upper bound used in WP19, with its disagreement-replica
  proof. [FP][FP], [ML][ML], and [EM][EM] supply the finite
  residual current and source-dressing identities at their
  original scopes. WP17--WP18 combine those identities with
  the DSS centered fourth-moment bound to obtain the displayed
  no-log modulus.
- [MD][MD] is adopted only at its original susceptibility and
  fixed-threshold density scope. WP47--WP49 are its application
  to the new full-record error. [IC][IC], [SS8--SS13][SS] and PM13 supply
  the original source estimates and continuity payment.
- The zero-field pairing inequality used in the two-layer and
  ghost calculations is the standard finite random-current
  Lebowitz bound; the primary current reference is
  [Aizenman--Duminil-Copin, Sections 3.1--3.2][ADC].
  The arbitrary-real-field covariance domination needed for
  the centered MGF in WP16 is the inherited
  [Ding--Song--Sun, Corollary 1.3][DSS] input, also recorded
  with its exact scope in [RI][RI]. Its hard-pin limit is taken
  after the finite-field inequality. The two-layer Riccati
  route was developed in collaboration with the sibling
  FK-boundary branch; its complete finite proof is WP5--WP12.

The new retained-record comparison does not prove a positive
Binder amplitude. It does not establish a growing-time window
with a fixed positive nonlinear mass, or identify an initial
four-mark law when \(W_Rt_R\) does not vanish. Its extra
overlap condition is a sufficient criterion for the absolute
response-weighted record variation; necessity is not claimed.
The fixed pure-power normalization, unique full scaling law
and conformal-limit goal remain unresolved.

[OA]: https://github.com/TheorySwampland/ising-model-cache/blob/d114c32127d690f96d907e514caf86b5c4925922/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/ordinary-pin-asymptotics.md
[UP]: https://github.com/TheorySwampland/ising-model-cache/blob/83b55f921701dceb94bec7b2797b804cd2b8f675/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/relative-pin-profile.md
[PM]: https://github.com/TheorySwampland/ising-model-cache/blob/48c9ff93dc64f880e7aa12d64d5528021dff930c/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-production-measure.md
[PO]: https://github.com/TheorySwampland/ising-model-cache/blob/f76b3397dc11a6b3e66f22441d6054db5b4dd5e0/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-driver-onset.md
[FP]: https://github.com/TheorySwampland/ising-model-cache/blob/e04d90de706a4a82e89c797d242ee8eb73fbcca2/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-forcing-persistence.md
[ML]: https://github.com/TheorySwampland/ising-model-cache/blob/48c9ff93dc64f880e7aa12d64d5528021dff930c/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/marked-pin-lift.md
[SS]: https://github.com/TheorySwampland/ising-model-cache/blob/0c4af499283e6d0e62f0a83a3a3ea7d336e8ea12/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/source-separation.md
[EM]: early-marked-current.md
[IC]: initial-response-clocks.md
[RI]: response-site-isolation.md
[MD]: https://github.com/TheorySwampland/ising-model-cache/blob/1b5a50ee7d692275cce2f1408241dd0b99da4908/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/mass-record-density.md
[ADC]: https://arxiv.org/html/1912.07973v4
[DSS]: https://arxiv.org/html/2107.09243v3
