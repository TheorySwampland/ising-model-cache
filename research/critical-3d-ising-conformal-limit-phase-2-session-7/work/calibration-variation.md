# Uniform critical calibration and weighted temperature variation

**Eleventh-batch continuation.** [bond-parameter-comparison.md](bond-parameter-comparison.md), BP1–BP28, strengthens the actual critical curve near the hard endpoint to a Lipschitz function, so its derivative measure is absolutely continuous with bounded density. It also constructs separate sign-variance calibration roots with uniformly bounded slopes and uniform critical selection. The original physical-variance roots below retain their proved CV bounds; they are not silently replaced by the new roots.

Date: 2026-10-29, UTC. Tenth exploration batch.
The complete unit ENTRY was reread. These are author derivations from
the stated inherited and published inputs, without independent review
or a literature-priority claim.

The actual quartic family admits a useful order after an exact field
rescaling. Together with TC's lower thermal response, this supplies
uniform weighted variation of the **actual finite calibration curves**.
Finite subcritical and supercritical witnesses prove continuity of the
critical curve. These facts upgrade HF's iterated, pointwise critical
selection to uniform selection on the whole softness interval.

There are two consequences. Actual finite observation quantities can
be kept in arbitrarily small critical tubes at every softness, with no
growth rate claimed for the separate calibration boxes. Also critical
susceptibility diverges uniformly over the compact family including
the hard-spin endpoint. The latter removes CK32's fixed-hardness
restriction and pays shrinking-source pressure calibration at moving
hardness.

None of these conclusions controls the remaining low-color bulk
response or proves the original conformal limit. In particular,
weighted variation is not a uniform bound on the unweighted slope,
and convergence of derivative measures is not convergence of slopes.

## 1. Model and the inherited finite curves

Every unordered nearest-neighbor edge is counted once. On a finite
free graph \(D\subset\mathbb Z^3\), use
\[
 d\mu_{D,\beta,\tau}(\phi)\ \propto\
 \exp\!\left\{\beta\sum_{\{x,y\}\in E(D)}\phi_x\phi_y
       -\tau^{-1}\sum_{x\in D}(\phi_x^2-1)^2\right\}\,d\phi ,
 \qquad 0<\tau\le T .
 \tag{CV1}
\]
The endpoint \(\tau=0\) is the ordinary Ising law. Here \(T>0\)
is sufficiently small for the uniform hardening, TC, and HF results;
it is fixed throughout. Put
\[
 b(\tau)=\beta_c(1/\tau)\quad(\tau>0),\qquad b(0)=\beta_I.
 \tag{CV2}
\]
The definition of \(\beta_c\) is the infinite free-state physical
susceptibility threshold. The known hardening comparison puts every
\(b(\tau)\), \(0\le\tau\le T\), in one positive compact interval
\([b_-,b_+]\), and gives \(|b(\tau)-\beta_I|\le C\tau\).

For a nonnegative finite source \(w\), write
\[
 X_w=\sum_xw_x\phi_x,\quad
 V_D(\beta,\tau;w)=E_{D,\beta,\tau}X_w^2,\quad
 Q_D=\sum_{x\in D}\phi_x^2 .
 \tag{CV3}
\]
For the HF calibration take \(w_N=\mathbf1_{\Lambda_N}\), with a
separate free ambient cube \(\Lambda_H\), \(H>N\). Its reference and
target are
\[
 \begin{split}
 V_{0,N,H}&=E^{\rm f}_{\Lambda_H,\beta_I}S_{w_N}^2,\\
 q_N&=\|w_N\|_2^2/8,\qquad z_I=(12\beta_I-3)/16,\\
 \mathcal T_{N,H}(\tau)
      &=e^{2z_I\tau}(V_{0,N,H}+\tau q_N).
 \end{split}
 \tag{CV4}
\]
HF-C constructs the unique smooth root
\[
 V_{\Lambda_H}(\beta_{N,H}(\tau),\tau;w_N)
        =\mathcal T_{N,H}(\tau),\qquad
 |\beta_{N,H}(\tau)-\beta_I|\le K\tau,\qquad
 \beta_{N,H}(0)=\beta_I .
 \tag{CV5}
\]
Constants in this note may depend on \(T\), the positive coupling
interval and dimension, but not on \(N,H\). We increase a fixed lower
cutoff \(N_0\) when needed. No comparison of different calibration
ambient volumes is presumed monotone.

## 2. Exact rescaling and a one-sided derivative inequality

Set \(\phi=\tau^{1/4}\psi\). The constant part of the potential and
the Jacobian cancel in normalized expectations. The resulting law is
\[
 d\nu_{D,K,t}(\psi)\ \propto\
 \exp\!\left\{K\sum_{\{x,y\}\in E(D)}\psi_x\psi_y
                -\sum_x\psi_x^4+t\sum_x\psi_x^2\right\}\,d\psi,
 \quad K=\beta\sqrt\tau,\quad t=2/\sqrt\tau .
 \tag{CV6}
\]
For its source variance \(\widetilde V_D\),
\[
 V_D(\beta,\tau;w)
       =\sqrt\tau\,\widetilde V_D(\beta\sqrt\tau,2/\sqrt\tau;w).
 \tag{CV7}
\]
Physical GKS gives
\(\partial_t\widetilde V_D
 =\operatorname{Cov}_\nu(X_w(\psi)^2,\sum_x\psi_x^2)\ge0\).
This uses nonnegative coefficients of \(X_w^2\), including its
diagonal terms. It is valid for every quartic quadratic coefficient;
GPPS, Proposition 3.20, records the relevant monotonicity.

Differentiating CV7 at fixed \(\beta,w,D\) gives the exact identity
\[
 \boxed{
 \partial_\tau V_D
  =\frac{V_D+\beta\,\partial_\beta V_D}{2\tau}
       -\frac1{\tau^2}\operatorname{Cov}_{D,\beta,\tau}(X_w^2,Q_D)
  \ \le\ \frac{V_D+\beta\,\partial_\beta V_D}{2\tau}.}
 \tag{CV8}
\]
The factor \(\tau^{-2}\) is essential: both quadratic observables
in the covariance acquire a factor \(\sqrt\tau\) under CV6.
There is no truncated hardening expansion in CV8.

### 2.1 The calibration source has a uniform thermal denominator

TC7 gives, with uniform constants,
\[
 \partial_\beta V_D(\beta,\tau;w)
      \ge c\{V_D(\beta,\tau;w)-M\|w\|_2^2\}.
 \tag{CV9}
\]
For the critical Ising reference,
\[
 \inf_{H>N}\frac{V_{0,N,H}}{\|w_N\|_2^2}
                  \longrightarrow\infty\qquad(N\to\infty).
 \tag{CV10}
\]
Here is the uniform-in-\(H\) point. First use GKS to lower-bound the
ambient variance by the free variance in \(\Lambda_N\). For a fixed
microscopic radius \(r\), every site in the middle half of
\(\Lambda_N\) has its translated \(\Lambda_{2r}\) inside
\(\Lambda_N\), once \(N\) is large. Delete all couplings outside
that translated box and sum its positive correlations with sites
at distance at most \(r\). The variance divided by \(|\Lambda_N|\)
is bounded below by a fixed positive fraction of
\(\sum_{y\in\Lambda_r}G^{\rm f}_{\Lambda_{2r},\beta_I}(0,y)\).
Let \(N\) grow first and then \(r\) grow. Free exhaustion and the
divergent critical Ising susceptibility prove CV10.

CV4 differs from \(V_{0,N,H}\) by bounded positive factors.
Consequently, for all \(N\ge N_0\), every \(H>N\), and
\(0<\tau\le T\), the calibrated variance satisfies
\[
 V_{\Lambda_H}(\beta_{N,H}(\tau),\tau;w_N)
       \ge2M\|w_N\|_2^2,\qquad
 \partial_\beta V_{\Lambda_H}\ge c_* V_{\Lambda_H},
 \quad c_*=c/2>0 .
 \tag{CV11}
\]
Also
\[
 \left|\frac{\mathcal T'_{N,H}}{\mathcal T_{N,H}}\right|
 =\left|2z_I+\frac{q_N}{V_{0,N,H}+\tau q_N}\right|
 \le |2z_I|+1/8=:A_0,
 \tag{CV12}
\]
since the Ising variance is at least \(\|w_N\|_2^2\).

Differentiating the **actual** root equation CV5 and using
CV8–CV12 yields
\[
 \begin{split}
 \beta'_{N,H}
 &=\frac{\mathcal T'_{N,H}-\partial_\tau V}{\partial_\beta V}\\
 &\ge-\frac{\beta_{N,H}}{2\tau}
       -\frac1{2c_*\tau}-\frac{A_0}{c_*}
 \ge-\frac C\tau .
 \end{split}
 \tag{CV13}
\]
Thus \(\tau\mapsto\beta_{N,H}(\tau)+C\log\tau\) is
nondecreasing. The slope can still have positive spikes; CV13 alone
does not provide a two-sided Lipschitz estimate.

### 2.2 Uniform weighted variation, including the hard endpoint

For every \(a>0\), \(0<s\le T\), and every curve in CV13,
\[
 \boxed{\quad
 \int_0^s\tau^a|\beta'_{N,H}(\tau)|\,d\tau
                       \le C_a s^a .
 \quad}
 \tag{CV14}
\]
To prove this without assuming an unweighted variation bound, first
integrate on \([\varepsilon,s]\). The negative derivative part is at
most \(C/\tau\), so
\[
 \int_\varepsilon^s\tau^a|\beta'|
 =\int_\varepsilon^s\tau^a\beta'
              +2\int_\varepsilon^s\tau^a(\beta')_-
 \le b_+s^a+\frac{2C}{a}s^a .
 \tag{CV15}
\]
Integration by parts gives the last estimate: the lower endpoint
and \(-a\int\tau^{a-1}\beta\,d\tau\) have nonpositive signs.
Increase \(b_+\) to contain the finite calibration corridor, and let
\(\varepsilon\downarrow0\). In particular,
\[
 \int_0^s\{\tau^2+\tau^3|\beta'_{N,H}(\tau)|\}\,d\tau
                   \le C s^3 .
 \tag{CV16}
\]
This is the weighted variation appearing in SS's complete
higher-color score remainder. The weight is not optional.

## 3. Order and continuity of the actual critical curve

### 3.1 A monotone critical coordinate

Let \(K_c(t)\) be the infinite susceptibility threshold of the
canonical quartic model in CV6. Increasing \(t\) increases every
finite physical two-point function by GKS, and hence increases the
infinite susceptibility. Therefore \(K_c(t)\) is nonincreasing in
\(t\). Scaling the physical susceptibility by \(\sqrt\tau\) does not
change whether it is finite, so
\[
 \boxed{\quad u(\tau):=\sqrt\tau\,b(\tau)
       =K_c(2/\sqrt\tau)\quad\hbox{is nondecreasing in }\tau>0.\quad}
 \tag{CV17}
\]
The order argument itself holds for every positive softness, not
only the hardening interval. On \((0,T]\), it implies
\[
 b(t)\ge b(s)\sqrt{s/t}\quad(0<s<t\le T),\qquad
 b(t)-b(s)\ge-\frac{b_+}{2}\log(t/s).
 \tag{CV18}
\]
In particular \(b\) has bounded variation on every compact
subinterval of \((0,T]\), and is differentiable almost everywhere
there, with \(b'(\tau)\ge-b(\tau)/(2\tau)\).
This does not yet rule out jumps or a singular continuous derivative.

### 3.2 Subcritical finite certificates give lower semicontinuity

Fix \(0<\tau_0\le T\) and \(0<\beta<b(\tau_0)\).
Its actual quartic susceptibility is finite. By positivity,
free-volume GKS, and summability, one can choose a cube \(S\ni0\)
such that
\[
 q_{\tau_0,\beta}(S):=
 \beta\!\sum_{\substack{x\in S,\ y\notin S\\x\sim y}}
       G^{\rm f}_{S,\beta,\tau_0}(0,x)<1/4.
 \tag{CV19}
\]
For example the boundary sum is at most
\(6\beta\sum_{|x|_\infty=R}G_{\infty,\beta,\tau_0}(0,x)\),
which tends to zero. At this fixed graph, its moments are continuous
in \(\tau\) near \(\tau_0\), by a common quartic-tail majorant.
Thus \(q_{\tau,\beta}(S)<1/2\) for all nearby \(\tau\).

The actual quartic Simon–Lieb finite-set criterion, in exactly the
scope recorded in subcritical-stability.md and DP (1.9)–(1.11),
then gives \(\beta<b(\tau)\). This proves
\[
 \liminf_{\tau\to\tau_0}b(\tau)\ge b(\tau_0).
 \tag{CV20}
\]
No such criterion is being applied here to a positive quadrature
prior or another non-Griffiths–Simon law.

### 3.3 Ordered finite witnesses give upper semicontinuity

The inherited infrared/MMS estimates, with the critical couplings
in a positive compact interval and the one-site moments uniformly
bounded, give one \(C_{\rm IR}\) for which
\[
 G_{\infty,b(\tau),\tau}(x,y)
       \le \frac{C_{\rm IR}}{1+|x-y|_\infty}
       \quad(0\le\tau\le T).
 \tag{CV21}
\]
The diagonal is included by the uniform one-site moment bound.
Only the usual upper bound is needed in this section, not QB's
reflected-current boundary estimate.

For \(w_R=\mathbf1_{\Lambda_R}\), summing CV21 gives
\[
 V_D(\beta,\tau;w_R)\le C_1R^5
       \quad\hbox{whenever }D\supset\Lambda_R,\quad
                       \beta\le b(\tau),\quad R\ge1.
 \tag{CV22}
\]
Free-volume monotonicity and thermal GKS justify the two comparisons
to the infinite critical covariance.

Now fix \(\beta>b(\tau_0)\). GPPS's translation-invariant state
classification and the ordered phase imply
\[
 G_{\infty,\beta,\tau_0}(x,y)
        =G^+_{\infty,\beta,\tau_0}(x,y)
        \ge m(\beta,\tau_0)^2>0 .
 \tag{CV23}
\]
Choose \(R\) so large that
\(m(\beta,\tau_0)^2|\Lambda_R|^2>4C_1R^5\).
With this source fixed, then choose a separate finite free ambient
box \(D\) capturing variance greater than \(2C_1R^5\).
Continuity of that fixed-graph moment preserves a strict
\(C_1R^5\) gap for all nearby \(\tau\). CV22 excludes
\(\beta\le b(\tau)\) there. Letting \(\beta\downarrow b(\tau_0)\)
proves upper semicontinuity.

Together with CV20 and the inherited \(O(\tau)\) hardening shift,
\[
 \boxed{\quad b:[0,T]\longrightarrow[b_-,b_+]
                           \text{ is continuous.}\quad}
 \tag{CV24}
\]
All witnesses in this proof are finite, chosen before perturbing
softness. No rate for the continuity modulus, ordered magnetization
or ambient capture scale is claimed.

## 4. Uniform critical selection of the finite HF curves

HF37 originally gives, at every fixed \(0<\tau\le T\),
\[
 \lim_{N\to\infty}\limsup_{H\to\infty}
             |\beta_{N,H}(\tau)-b(\tau)|=0.
 \tag{CV25}
\]
It now upgrades to
\[
 \boxed{\quad
 \lim_{N\to\infty}\limsup_{H\to\infty}
       \sup_{0\le\tau\le T}|\beta_{N,H}(\tau)-b(\tau)|=0 .
 \quad}
 \tag{CV26}
\]
The eventual quantifiers are retained: for each accuracy, every
sufficiently large \(N\) admits a threshold in \(H\), after which
every ambient box meets the uniform accuracy.

Here is the proof. Given \(\epsilon>0\), choose a small
\(\delta>0\) so that the two hardening corridors in CV2 and CV5
give error at most \(\epsilon\) on \([0,\delta]\), uniformly in
\(N,H\). On \([\delta,T]\), increase \(C\) in CV13 if needed.
Both
\[
 f_{N,H}(\tau)=\beta_{N,H}(\tau)+C\log\tau,\qquad
 f(\tau)=b(\tau)+C\log\tau
 \tag{CV27}
\]
are nondecreasing, and \(f\) is continuous. Choose a finite
partition of \([\delta,T]\) on whose intervals \(f\) varies by
less than \(\epsilon\). CV25 gives simultaneous errors at its
finitely many endpoints below \(\epsilon\), for all sufficiently
large \(N\) and then all sufficiently large \(H\). Sandwich each
\(f_{N,H}(\tau)\) between its adjacent endpoint values. The error
is at most \(2\epsilon\) throughout the interval. Subtracting
\(C\log\tau\) proves CV26.

For any prescribed observation scales, any positive sequence
\(\epsilon_j\downarrow0\), and any prescribed finite endpoint
accuracies, one may therefore choose increasing \(N_j,H_j\) with
\[
 \sup_{\tau\in[0,T]}|\beta_j(\tau)-b(\tau)|\le\epsilon_j,\qquad
 \int_0^s\tau^a|\beta'_j(\tau)|\,d\tau\le C_as^a,\quad a>0,
 \tag{CV28}
\]
while meeting all those endpoint accuracies. These are the same HF
roots, not newly interpolated or smoothed temperature functions.

### 4.1 Finite observation tubes can be selected before calibration

Fix at observation scale \(j\) a finite free graph \(D_j\), finite
sources, and a finite list of quantities
\(\mathcal A_{j,\ell}(\tau,\beta)\) continuous on a compact
neighborhood of the critical graph
\(\{(\tau,b(\tau)):0\le\tau\le T\}\).
Then for any prescribed \(r_j>0\), uniform continuity and CV26
allow the **separate** calibration boxes to be chosen so that
\[
 \sup_{\tau\in[0,T]}\max_\ell
 |\mathcal A_{j,\ell}(\tau,\beta_j(\tau))
             -\mathcal A_{j,\ell}(\tau,b(\tau))|\le r_j.
 \tag{CV29}
\]
Finite physical and sign moments, their normalized source diagrams,
and finite physical source MGFs on a compact source set meet this
continuity condition. At \(\tau=0\) the finite hardening estimates
give the required uniform Ising limits. Normalized quantities need
a positive denominator; for a nonzero positive source the physical
variance is uniformly at least \(c\|w\|_2^2\). A finite list of
derivatives or additional functions is admissible when its continuity
at the hard endpoint has separately been paid.

The choice of calibration radii can depend arbitrarily on the
observation graph and the requested tube. CV29 gives no polynomial
bound for those radii and does not assert that a preassigned curve
of comparable calibration and observation size works.

### 4.2 Derivative measures, rather than an assumed critical tangent

CV17 defines the locally finite signed Stieltjes measure \(db\).
It has negative part bounded by \(b(\tau)/(2\tau)\,d\tau\).
The argument of CV15 gives
\[
 \int_{(0,s]}\tau^a|db|(\tau)\le C_as^a,\qquad a>0.
 \tag{CV30}
\]
Extend this weighted measure by zero at \(\tau=0\). For every
continuous test \(F\) on \([0,T]\), uniformly selected curves obey
\[
 \boxed{\quad
 \int_0^T F(\tau)\tau^a\beta_j'(\tau)\,d\tau
       \longrightarrow
 \int_{(0,T]}F(\tau)\tau^a\,db(\tau),\qquad a>0 .
 \quad}
 \tag{CV31}
\]
First integrate by parts for a smooth test supported away from zero,
using uniform convergence in CV28. Approximate continuous tests by
smooth ones using the uniform total-variation bound there. Finally
CV14 and CV30 make the contribution of \([0,\delta]\) uniformly
at most \(C\|F\|_\infty\delta^a\), and let \(\delta\downarrow0\).

Continuity in CV24 removes atoms of \(db\) on \((0,T]\), but does
not prove absolute continuity. Pointwise convergence of the finite
slopes, or the identification of a finite covariance quotient with
an everywhere defined critical derivative, is not a consequence.
Likewise an almost-everywhere small observation error cannot simply
be multiplied by a varying derivative measure; CV29's uniform
finite observation tubes address that different requirement.

## 5. Uniform critical susceptibility divergence

For integer \(r\ge1\), set
\[
 a_r(\tau)=\sum_{y\in\Lambda_r}
       G^{\rm f}_{\Lambda_{2r},b(\tau),\tau}(0,y).
 \tag{CV32}
\]
Each \(a_r\) is continuous on \([0,T]\), including the Ising
endpoint, by CV24 and finite-volume hardening convergence.
At each fixed \(\tau\), it is nondecreasing in \(r\), by GKS and
positivity, and tends to the infinite critical susceptibility,
which is infinite.

For each \(M<\infty\), the increasing open sets
\(\{\tau:a_r(\tau)>M\}\) cover the compact interval \([0,T]\).
A finite subcover, and then the largest of its radii, give
\[
 \boxed{\quad\inf_{\tau\in[0,T]}a_r(\tau)\longrightarrow\infty.
       \quad}
 \tag{CV33}
\]
This is a compactness argument with no rate.

Let \(w_R\) be a uniformly bounded nonnegative source, positive by a
fixed constant on a cube of radius proportional to \(R\), and
\(\|w_R\|_2^2\asymp R^3\). Let its finite free observation graph
contain that cube and its fixed-fraction interior neighborhoods.
The translated-subbox argument used for CV10, now with CV32,
implies
\[
 \inf_{\tau\in[0,T]}
  \frac{V_{D_R}(b(\tau),\tau;w_R)}{\|w_R\|_2^2}
                   \longrightarrow\infty .
 \tag{CV34}
\]
In particular this holds for the full positive block source in
its own free box. Selecting the finite variance as one of the
quantities in CV29 transfers CV34 to the actual calibrated curves.
For example prescribe error at most \(\|w_R\|_2^2\).
Then
\[
 \sup_{\tau\in[0,T]}\chi_{{\rm eff},R}(\tau)^{-1}\to0,\qquad
 \int_0^T\tau^a|\beta_R'(\tau)|
                       \chi_{{\rm eff},R}(\tau)^{-1}\,d\tau\to0
                 \quad(a>0).
 \tag{CV35}
\]
This strengthens QG70's Lebesgue-integrated, almost-everywhere
contact control. It supplies no positive anomalous exponent:
uniform divergence can be arbitrarily slow in this argument.

## 6. Arbitrarily moving hardness and shrinking pressure sources

Let \(D_L\) be a free cube, \(n_L=|D_L|\), and
\[
 F_L(\tau,h)=n_L^{-1}
  \log E_{D_L,b(\tau),\tau}\exp\!\left(h\sum_{x\in D_L}\phi_x\right).
 \tag{CV36}
\]
The critical coupling is the actual one at that softness. The
following uniform version of CK32 now holds:
\[
 \boxed{\quad
 \inf_{\tau\in[0,T]}\frac{F_L(\tau,h_L)}{h_L^2}
             \longrightarrow\infty
 \quad\text{for every }h_L>0,\quad h_L\to0.
 \quad}
 \tag{CV37}
\]

Fix \(M<\infty\). CV34 gives a single fixed box \(D_R\) for which
the critical total variance divided by \(4n_R\) exceeds \(4M\)
at every softness. That fixed-box variance also has a finite
uniform upper bound \(U_R\). Spin-flip symmetry and positivity
of the even terms in the exponential series give
\[
 F_R(\tau,h)\ge
   n_R^{-1}\log\{1+h^2V_R(\tau)/2\}
 \ge \frac{h^2V_R(\tau)}{4n_R}
              \quad\text{if }h^2U_R\le1 .
 \tag{CV38}
\]
Tile \(D_L\) by disjoint translates of \(D_R\), deleting the
interbox edges first. Their source partition functions multiply.
Restoring those edges increases the physical log-MGF by GKS,
at nonnegative physical field. The uncovered sites contribute a
nonnegative pressure increment. The covered fraction tends to one,
uniformly in \(\tau\), since the geometry is fixed. For every
eventually small \(h_L\), this proves a lower bound \(M h_L^2\)
uniformly over \([0,T]\). Let \(M\) grow to obtain CV37.
No Taylor expansion is used on a growing box.

### 6.1 Uniformly calibrated positive physical completions

Choose the uniform constants \(g_0,A\) from UQ and CK so that
\(g_0>A\) and \(1/g_0\le T\). For **any** sequence
\(g_L\ge g_0\), put
\[
 h_L=L^{-q},\quad 0<q\le1/2,\qquad
 \epsilon_L=(A/g_L)^{N_L},\qquad
 N_L=\max\left\{1,
  \left\lceil\frac{(5/2+\zeta)\log L}{\log(g_L/A)}\right\rceil
                   \right\},\quad \zeta>0.
 \tag{CV39}
\]
CV37 supplies TC34's finite pressure criterion uniformly for all
large \(L\). TC and CK then construct the unique positive
quadrature pressure root in their prescribed coupling interval:
\[
 F^Q_{D_L,g_L,N_L}(\widehat\beta_L,h_L)
       =F_{D_L,g_L}(b(1/g_L),h_L),\qquad
 |\widehat\beta_L-\beta_c(g_L)|
          \le C\epsilon_LL^q\le C L^{-5/2-\zeta+q}.
 \tag{CV40}
\]
Here \(b(1/g_L)=\beta_c(g_L)\). For \(q=1/2\), the root error
is \(O(L^{-2-\zeta})\), with constants independent of the moving
hardness.

The actual quartic finite thermal resolvent is applied before
changing the prior. Its parameter is at most
\(C\epsilon_LL^{2+q}\). CK's conditional-kernel transport then
gives, for fixed normalized mixed degree \(p\), the same complete
ledger
\[
 C_p\!\left[
  \epsilon_L+
  \epsilon_LL^{5/2}
       \{1+\log(1/(\epsilon_LL^{5/2}))\}^{p/2}
       +\epsilon_LL^{2+q}\right]
       \le C_{p,\zeta}L^{-\zeta}(1+\log L)^{p/2}.
 \tag{CV41}
\]
This compares the finite physical completion to the actual
critical quartic field, with the common reference variance.
The first inequality is interpreted for the eventually small
positive entropy parameter. For the second, the function
\(x(1+\log(1/x))^{p/2}\) is increasing near zero; the choice
\(\epsilon_L\le L^{-5/2-\zeta}\) suffices even when \(g_L\)
grows much faster.

If \(n=\lceil a^{-1}\rceil\), choose any outer radius \(L(a)\)
with \(L(a)/n\to\infty\), and any hardness \(g(a)\ge g_0\).
Use CV39 at that outer radius with \(g_L=g(a)\).
The uniform QB boundary estimate and CK's cube/Hermite moment
bounds give matching possible full \(\mathcal S'\) limits,
all mixed Schwartz-moment differences tending to zero, and
matching compact source generating functions between these
calibrated completions and the moving-hardness critical quartic
fields. The reference normalization is their common actual
quartic positive-bump variance.

This removes the moving-hardness pressure-criterion obligation
left at the end of CK Section 7. It does not identify the finite
pressure root with the completion's own critical temperature,
nor construct a fixed-exponent limit for either side.

## 7. Consequences for response work and remaining costs

CV26 and CV29 pay the previously separate requirement of selecting
actual finite calibration curves inside observation-dependent
critical tubes throughout softness. CV16 pays the complete
\(\tau^2+\tau^3|\beta'|\) score-variation factor. Their use for
SS's high even-color diagrams is developed in the companion
[low-color-transport.md](low-color-transport.md).
This application still uses the genuine finite observation law,
with its own captured source variance.

The low even-color response, the complete one-color magnetic
coefficient, and a compatible homogeneous infrared construction
remain unresolved. Uniform critical selection does not cancel
any of those responses. It also gives no practical upper bound
on the calibration radii chosen after the observation scale.

### Dependencies and provenance

- [critical-hardening-flow.md](critical-hardening-flow.md),
  HF24–HF28 and HF36–HF39: the actual finite roots, corridor and
  ambient-first pointwise critical selection.
- [thermal-completion-response.md](thermal-completion-response.md),
  TC7: the uniform physical lower thermal response. CV8 is an exact
  rescaling calculation; CV13–CV16 apply TC7 to the existing roots.
- [subcritical-stability.md](subcritical-stability.md), Section 2,
  and **[DP]** H. Duminil-Copin and R. Panis, *New lower bounds for
  the (near) critical Ising and phi4 models' two-point functions*,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
  Definition 1.1 and (1.9)–(1.11): the finite-set criterion for
  the actual quartic/GS family, with the stated unordered-edge
  convention and divergent critical susceptibility.
- **[GPPS]** T. S. Gunaratnam, C. Panagiotis, R. Panis and
  F. Severo, *Random tangled currents for phi4: translation
  invariant Gibbs measures and continuity of the phase transition*,
  [arXiv:2211.00319v2](https://arxiv.org/html/2211.00319v2),
  Theorems 1.2–1.3, Proposition 3.20 and Appendix C:
  GKS monotonicity in quadratic mass, the actual ordered phase and
  the identification of free even correlations. These precise
  primary-source scopes were reopened for this derivation.
- [quartic-boundary-capture.md](quartic-boundary-capture.md),
  Section 4, and the retained critical moment bounds: uniform
  infrared/MMS control along hardening. Its reflected-current
  boundary theorem is used only in the stated full-field
  application and retains its inherited author-proof status.
- [conditional-completion-transport.md](conditional-completion-transport.md),
  CK18–CK21 and CK34–CK37, together with UQ14: the conditional
  transport and finite calibrated-completion error ledger.
  CV37 supplies their new uniform-in-hardness pressure premise.

The results of this note are exact comparison, compactness, and
selection statements. They introduce no critical-curve derivative
assumption, quadrature GHS assertion, or unproved infrared limit.
