# Finite-energy bounds for the actual endpoint response

Date: 2026-10-29, America/Los_Angeles. Nineteenth exploration batch.
Starting main: be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1.
Status: author derivations from the inherited inputs identified
below; not independently reviewed or formally verified. No priority
claim. The root guide and complete unit ENTRY were read in full.

## 1. A new response-density bound and an actual fixed-threshold result

The shrinking central-response interval in CRB27 concerns an
endpoint response measure, not the ordinary magnetization law.
This note derives an anti-concentration estimate for that precise
response. For a uniform average over any N distinct sampling
sites, away from the fixed aligned anchor, its unstandardized
endpoint response has a density bounded by
\[
                       \|f_D\|_\infty\le C\sqrt N.
 \tag{DRA1}
\]
The constant depends only on the nearest-neighbor coupling.
It is uniform in the sampling geometry and in the remote
endpoint before its limit is taken. The response bias is handled
explicitly: its FK root cluster is sampled with weight equal to
the number of sampled sites in that cluster, and the root color
is replaced by an independent uniform variable on \([-1,1]\).

DRA1 closes the fixed standardized atomic threshold whenever
\(\sqrt N(w_D+c_D)\to0\), with the notation below. An
explicit receding sparse cubic sample in the original critical
three-dimensional Ising law satisfies
\(w_D+c_D=O(N^{-1})\). Its clipping coefficient at the
prescribed constant \(K_*\) therefore has exactly the half-jump
limit identified by CRB at the centered physical height.
The central-response error is \(O(N^{-1/2})\).
Section 7 extends the necessary odd-anchor endpoint estimate
and realizes this conclusion at **every prescribed \(K>1\)**,
using ERR's finite-anchor construction and the same sparse
sampling geometry.

Without the fixed anchor, the same sparse samples have uniformly
bounded standardized response densities. Section 8 therefore
proves their prescribed sharp-clipping projection throughout
SOC's larger support-radius regime \(L_R=o(T_R)\).
The anchored half-jump field statement retains GOP's smaller
paid regime; the two conclusions use different response laws.

For CRB's original solid cubes, the available estimates do not
make DRA1 sufficient. A separate exact conditional-color bound
gives a new geometric route there: the response-biased root
must contain many more than \(n^2\) sampled sites, or there
must be many unmarked clusters each containing more than a
constant times \(n^2\) sampled sites. A quantitative bad-event
criterion is stated in DRA25. No such solid-cube geometry is
assumed or proved here.

## 2. Model, endpoint normalizer, and the root-cluster law

Use precisely the original critical nearest-neighbor Ising free
law \(\mu\), its two-point function G, and the inherited
physical endpoint functional
\(\ell(F)=\lim_{|y|\to\infty}\mu(F\sigma_y)/G(0,y)\)
for fixed local odd F. As in [CRB], fix
\[
 A=(\sigma_0+\sigma_d)/2,\quad
 I=A^2,\quad v_r=\mu I=(1+G(0,d))/2,\quad
 \mu^I(F)=\mu(IF)/v_r,
 \qquad d\ne0.
 \tag{DRA2}
\]
The law \(\mu^I\) is obtained by adding a positive bond
between the two anchor sites and sending its coupling to
infinity. It remains a zero-field ferromagnetic law. The
sampling sites below are outside the fixed anchor window W;
their incident couplings are the original bounded couplings.

For a finite set \(D\subset W^c\), let
\[
 N=|D|,\quad B_D=N^{-1}\sum_{u\in D}\sigma_u,\quad
 w_D=\mu B_D^2,\quad
 c_D=\max_{x\in W}\mu(\sigma_xB_D),\quad
 \beta_D=\ell(IB_D)\ge1/2.
 \tag{DRA3}
\]
The last inequality follows as in CRB16 by expanding I and
retaining nonnegative even-spin correlations. The exact
unstandardized response probability \(\eta_D^I\) satisfies
\[
 \frac{\ell(IF(B_D))}{\beta_D}
         =\int F'(t)\eta_D^I(dt)
 \tag{DRA4}
\]
for every odd Lipschitz F. CRB21's standardized measure is
the image of \(\eta_D^I\) under
\(t\mapsto t/\sqrt{w_D^I}\), where
\(w_D^I=\mu^I B_D^2\).

The model inputs used below are the elementary Edwards--Sokal
coupling, bounded local Ising fields after conditioning, the
inherited endpoint existence, and CRB's nonsmooth endpoint
estimate. Infrared decay and PR26 are used for the explicit
receding examples. No Gaussian magnetization limit is used.

### 2.1 Exact finite-endpoint representation

First work in a finite free volume, with a finite additional
anchor bond. Under its FK law let \(C_y\) be the cluster
of the endpoint y, and put
\[
 m=m_y(D)=|C_y\cap D|,\qquad
 S=\sum_{u\in D\setminus C_y}\sigma_u,
 \qquad d_{D,y}=\mu^I(B_D\sigma_y)=\mathbb E(m/N)>0.
 \tag{DRA5}
\]
In this finite-volume formula the notation \(\mu^I\) can
first denote the finite-bond approximation; its infinite-bond
limit is taken below. Conditional on the bonds, the root color
is independent of the other cluster colors. Therefore
\[
 \begin{split}
 \mu^I(F(B_D)\sigma_y)
 &=\mathbb E\left[
       \frac{F((S+m)/N)-F((S-m)/N)}2\right]\\
 &=\mathbb E\left[\frac mN\,
       \frac12\int_{-1}^1F'((S+um)/N)\,du\right].
 \end{split}
 \tag{DRA6}
\]
The terms with m=0 vanish. Introduce the positive bond law
\[
 \widehat{\mathbb P}_{D,y}^I(d\omega)
       =\frac{m_y(D)}{N d_{D,y}}
                              \mathbb P_{\mathrm{FK}}^I(d\omega).
 \tag{DRA7}
\]
Sample the other cluster colors fairly and independently,
and let U be an additional independent uniform variable on
\([-1,1]\). The finite-endpoint response is exactly
\[
                    X_{D,y}=\frac{S+mU}{N}.
 \tag{DRA8}
\]
Thus the endpoint response is not identified with an ordinary
zero-bias law of \(B_D\). Its bond law has the particular
root weight DRA7, and that weight is generally different from
the variance weights used in ordinary zero-bias constructions.

### 2.2 Conditioning the entire root cluster pays the bias

Condition on \(C_y=C\), including its vertex set. In a
finite free FK volume, all edges from C to its complement
are closed. The FK weight factors into an internal connected
weight on C and an ordinary FK weight on the induced graph
outside C. Crucially, the extra weight m in DRA7 is constant
under this conditioning. It does not change the conditional
law on the complement.

After coloring the complementary clusters, the remaining spins
therefore have the ordinary zero-field Ising law on the graph
with C removed. This graph may retain the extra anchor bond,
but every sampled site still has at most six incident original
bonds. This conditional statement is the step that allows
finite energy to be used under the response-biased law.

All estimates below are uniform in volume, endpoint, and anchor
bond strength. First pass to the infinite-volume free law at
fixed anchor strength and then to the infinite-strength anchor
bond. Its bounded-density formula gives \(\mu^I\). At fixed
D,y, the response density is constant on finitely many intervals
between B-levels, so convergence of the finite spin expectations
passes DRA6 and the density bounds to the actual infinite-volume
law. Finally take \(|y|\to\infty\) with D fixed. Again the
finite set of B-levels and the endpoint limits in DRA4 pass
the density bound without a pointwise-density-continuity premise.

## 3. Finite energy gives the response density bound

The elementary anti-concentration input is as follows. If
\(\xi_1,\ldots,\xi_k\) are independent signs with
\(\kappa\le\mathbb P(\xi_i=1)\le1-\kappa\), then
\[
 \sup_s\mathbb P\left(\sum_{i=1}^k\xi_i=s\right)
                    \le C_\kappa(k+1)^{-1/2}.
 \tag{DRA9}
\]
Indeed their characteristic function has absolute value at
most \(\exp[-2\kappa(1-\kappa)k\sin^2 t]\).
Fourier inversion and integration near the two zeros of
\(\sin t\) give DRA9. An interval of length \(2r\)
contains at most \(r+2\) values in the spacing-two support.

Apply this after fixing the root cluster C. If
\(m\le N/2\), at least \(N/2\) sampled sites remain.
One checkerboard class contains a set J of at least \(N/4\)
of them, with no nearest-neighbor edge joining two sites of J.
Condition on every other spin in the complementary graph.
The spins in J are then independent, and their conditional
fields satisfy \(|h_x|\le6\beta_c\). Consequently their
conditional sign probabilities lie in
\([\kappa,1-\kappa]\), with
\(\kappa=(1+e^{12\beta_c})^{-1}>0\).
The additional anchor bond has no endpoint in J.
Integrating DRA9 over the conditioned spins gives, uniformly
in the root set C,
\[
 \sup_s\mathbb P(S\in[s-r,s+r]\mid C_y=C)
             \le C\min\{1,(r+2)/\sqrt N\},
                  \qquad m\le N/2.
 \tag{DRA10}
\]

Convolution with the uniform root color in DRA8 gives the
conditional response density, for almost every t,
\[
 f_{D,y}(t\mid C)
    =\frac{N}{2m}
       \mathbb P(S\in[Nt-m,Nt+m]\mid C_y=C).
 \tag{DRA11}
\]
The response law has m at least one. For \(m\le N/2\),
DRA10 and \((m+2)/m\le3\) bound DRA11 by \(C\sqrt N\).
For \(m>N/2\), the trivial density bound
\(N/(2m)\le1\) is stronger. Averaging over the root set
under DRA7 proves DRA1, first at finite endpoint and then
for \(\eta_D^I\). In particular
\[
 \boxed{\quad
 \eta_D^I(J)\le C\sqrt N\,|J|
 \quad\hbox{for every real interval }J,
 \qquad
 \left\|\frac{d\rho_D^I}{ds}\right\|_\infty
                    \le C\sqrt{Nw_D^I}.
 \quad}
 \tag{DRA12}
\]

For comparison, Chang's Theorem 1.1 proves ordinary Ising
Littlewood--Offord bounds under bounded coupling and field
budgets [Chang]. DRA9--DRA11 give the required uniform-average
argument directly. The passage to the endpoint response comes
from conditioning its entire biased root cluster; an ordinary
spin anti-concentration statement alone would not justify it.

The \(\sqrt N\) order in DRA1 cannot be improved using
bounded local fields alone. Consider N independent sampled
spins and a separate endpoint attached by one positive bond to
one sampled site. Under the response bias the root contains
that single sampled site, and all other sampled spins remain
independent. For odd N the density at zero is
\(N\mathbb P(S=0)/2\asymp\sqrt N\).
This finite-volume bounded-coupling example establishes the
scale of the general finite-energy estimate. It is not a
counterexample in the original critical model.

## 4. A sufficient criterion that determines the fixed atomic threshold

Let \(D_j\) be uniform sampling sets with cardinalities
\(N_j\to\infty\), all at distance at least \(r_j\to\infty\)
from the fixed anchor window. Retain \(1/2<a<1\),
\(b=1-a\), and define in the original law
\[
 M_j=aA+bB_{D_j},\qquad
 v_j=a^2v_r+2ab\mu(AB_{D_j})+b^2w_{D_j},\qquad
 K_*=v_r^{-1/2},\qquad
 \lambda_{\mathrm{mid}}=1-bv_r/2.
 \tag{DRA13}
\]
The physical clipping height at the prescribed standardized
threshold is \(a+\delta_j=K_*\sqrt{v_j}\), where
\[
 \delta_j=
 \frac{2ab\mu(AB_{D_j})+b^2w_{D_j}}
      {\sqrt{v_r}(\sqrt{v_j}+a\sqrt{v_r})}
 \ge0,\qquad \delta_j\le C_{a,b,r}(w_{D_j}+c_{D_j}).
 \tag{DRA14}
\]
This variance shift is retained. The exact central response
in CRB26 is now bounded by DRA12:
\[
 \boxed{\quad
 \rho_{D_j}^I\left(
    \left(-\frac{\delta_j}{b\sqrt{w_{D_j}^I}},
             \frac{\delta_j}{b\sqrt{w_{D_j}^I}}\right)\right)
  =\eta_{D_j}^I((-\delta_j/b,\delta_j/b))
  \le C\sqrt{N_j}(w_{D_j}+c_{D_j}).
 \quad}
 \tag{DRA15}
\]

The geometric shape of a solid cube was not used in CRB5's
convex-kink proof: it used positivity of the averaging weights,
\(w_D+c_D\to0\), and recession of D from the fixed anchor.
For the sets here, its comparison term is
\(\alpha_m+C_{m,\eta}r_j^{-\eta}\), with
\(\alpha_m=\mathbb P(W\leftrightarrow\partial B_m)\to0\).
Likewise PR26 gives
\(\beta_{D_j}=v_r+O(r_j^{-\eta})\).
Apply CRB15's exact clipping identity with this averaging set
and then DRA15. For every fixed m and \(0<\eta<1/3\),
\[
 \begin{split}
 &\left|\ell\left(\sqrt{v_j}
                 C_{K_*}(M_j/\sqrt{v_j})\right)
                         -\lambda_{\mathrm{mid}}\right|\\
 &\qquad\le C\sqrt{N_j}(w_{D_j}+c_{D_j})
                   +C\alpha_m+C_{m,\eta}r_j^{-\eta}.
 \end{split}
 \tag{DRA16}
\]
For the displayed simplification, use
\(N_jw_{D_j}\ge1\), since all diagonal covariances equal
one and all other covariances are nonnegative. Thus
\(\sqrt{w_D+c_D}\le\sqrt N(w_D+c_D)\); it also pays
the smaller unscaled variance-shift error.

It follows that
\[
 \boxed{\quad
 \sqrt{N_j}(w_{D_j}+c_{D_j})\longrightarrow0
 \quad\Longrightarrow\quad
 \ell\left(\sqrt{v_j}C_{K_*}(M_j/\sqrt{v_j})\right)
       \longrightarrow
       1-\frac{(1-a)(1+G(0,d))}{4}.
 \quad}
 \tag{DRA17}
\]
The order is endpoint first, then j with m fixed, then m.
No rate for the arm probability \(\alpha_m\) is asserted.

## 5. Explicit sparse cubes in the original critical Ising model

For integers \(k\to\infty\), take
\[
 D_k=3k^3e_1+k^2\{1,\ldots,k\}^3,
 \qquad N_k=k^3,\qquad q_k=\mathbf1_{D_k}/N_k.
 \tag{DRA18}
\]
These are k by k by k arrays of sampled sites with spacing
\(k^2\), at distance comparable to \(k^3\) from the
anchor. Their supports lie in \(B_{5k^3}\).

The inherited infrared bound gives, for each sampled u,
\[
 \sum_{v\in D_k\setminus\{u\}}G(u,v)
   \le C k^{-2}\sum_{0<|z|_\infty\le k}|z|_\infty^{-1}
   \le C.
 \tag{DRA19}
\]
Therefore
\[
 N_k^{-1}\le w_{D_k}\le C N_k^{-1},\qquad
 c_{D_k}\le C N_k^{-1},\qquad
 \delta_k=O(N_k^{-1}).
 \tag{DRA20}
\]
In particular the exact central response in DRA15 is
\(O(N_k^{-1/2})\), and DRA17 gives the fixed-\(K_*\)
half jump unconditionally for this actual kernel family.
PR26 also gives \(w_{D_k}^I=w_{D_k}(1+O(N_k^{-\eta}))\),
so the corresponding standardized central interval has width
\(O(N_k^{-1/2})\). Every variance here is the actual
interacting variance.

ERR's response-limit proof uses the same recession and
\(w_D+c_D\to0\) inputs, so for
\(p_k=ar+bq_k\) it still gives
\[
 \nu_{p_k}\Rightarrow
       a\nu_r+b\operatorname{Law}_\mu(A/\sqrt{v_r}).
 \tag{DRA21}
\]
The total atomic mass at \(\{-K_*,K_*\}\) remains
\(bv_r>0\). Thus SOC19 continues to fail on this family.
DRA17 determines the clipping coefficient at that exact
atomic threshold nevertheless.

For completeness this also gives fields and full source
experiments at a deterministic prescribed coefficient.
Let \(k_R\to\infty\) with \(k_R^9=o(T_R)\),
\(T_R=\log\log\log(e^{e^e}+R)\).
For example \(k_R=\lfloor T_R^{1/12}\rfloor\) works
after adjusting the first finitely many values. Use exactly
the physical reference variance \(V_R\), field space,
and translated observations in CRB28, with DRA18 replacing
the solid cube and height \(K_*\sqrt{v_{k_R}}\).
The support radius is \(O(k_R^3)\), and the common spin
half-oscillation sum is at most one. GOP/CRB29 then give
\[
 \|\Phi_R^{K_*}-\lambda_{\mathrm{mid}}\Phi_R^\sigma\|
                 _{L^q(\mu;\mathscr H_{-6})}\longrightarrow0
                         \qquad(q<\infty).
 \tag{DRA22}
\]
The source error is the sum of GOP's projection error and
the scalar error DRA16. CRB30 consequently compares the
normalized full-configuration real-source laws and their
log normalizers in total variation at that error, and their
sum of relative entropies at its squared higher-moment error.
Compact complex generating functions and each fixed mixed
derivative follow with the same Gaussian source envelopes.
Own-variance normalization gives \(\Phi_R^\sigma\), since
\(\lambda_{\mathrm{mid}}>0\). This is the inherited
\(L_R^3=o(T_R)\) field regime; no larger sharp-clipping
radius is claimed.

## 6. A geometric criterion at the solid-cube scale

Return to CRB's solid cube
\(D_n=3ne_1+\{-n,\ldots,n\}^3\), with
\(N_n=(2n+1)^3\). Write
\(h_n=\delta_n/b\) and \(H_n=N_nh_n\).
The available bounds give \(H_n\le C_0n^2\).
DRA12 alone gives an upper bound of order
\(\delta_n\sqrt{N_n}\le Cn^{1/2}\), which provides
no vanishing estimate. This is a limitation of the available
finite-energy bound, not evidence that the gate fails.

There is a second useful consequence of the exact root
representation. At fixed FK bonds let
\(m_C=|C\cap D_n|\), let m be the marked root mass, and
let
\(K_H=\#\{C\ne C_y:m_C>H\}\).
For H positive, condition on the root uniform variable and
all colors except these \(K_H\) cluster colors. The subsets
of those positive coefficients that put the signed sum in an
open interval of length \(2H\) form an antichain: strict
inclusion changes the sum by more than \(2H\).
The elementary Sperner bound therefore gives concentration
at most \(C(1+K_H)^{-1/2}\). Independently, conditioning
all other colors and integrating U gives at most \(H/m\).
Combining the two estimates,
\[
 \mathbb P(|S+mU|<H\mid\omega)
     \le\min\left\{1,\frac Hm,
                          \frac C{\sqrt{1+K_H}}\right\}.
 \tag{DRA23}
\]
This is a bondwise estimate; the expectation must be taken
under the response-biased law DRA7, not the ordinary FK law.
After the fixed-n endpoint limit it gives
\[
 \eta_{D_n}^I((-h_n,h_n))
 \le\limsup_{|y|\to\infty}
    \widehat{\mathbb E}_{D_n,y}^I
       \min\left\{1,\frac{H_n}{m},
                         \frac C{\sqrt{1+K_{H_n}}}\right\}.
 \tag{DRA24}
\]
No convergence of the entire marked FK geometry is needed
to formulate or prove this inequality.

For an integer L at least one define the specific bad event
\[
 \mathcal B_{n,y}(L)=
 \left\{m\le L n^2,\quad
       \#\{C\ne C_y:m_C>C_0n^2\}\le L^2\right\}.
\]
On its complement, one of the last two bounds in DRA23 is
at most \(C'/L\). Consequently
\[
 \boxed{\quad
 \eta_{D_n}^I((-h_n,h_n))
 \le\limsup_{|y|\to\infty}
              \widehat{\mathbb P}_{D_n,y}^I(\mathcal B_{n,y}(L))
                      +\frac{C'}L.
 \quad}
 \tag{DRA25}
\]
Thus a sufficient solid-cube theorem would say that the bad
probability tends to zero as n grows for each fixed L.
More quantitatively one may take \(L=L_n\to\infty\)
and prove that the corresponding bad probability vanishes.
Either statement closes CRB27, and hence the exact
fixed-standardized-threshold half jump, by this new reduction.

The two alternatives in this criterion have different roles.
A large root supplies a long continuous uniform interval.
Many other large clusters supply many independent fair colors.
The criterion does not require the root alternative on every
configuration; it also pays configurations with a small root
and many sufficiently large unmarked clusters.

### 6.1 The geometric bias is explicit and accessible to source laws

For any bond event E the marked law is the exact mixture
\[
 \widehat{\mathbb P}_{D,y}^I(E)
  =\sum_{u\in D}
      \frac{G_I(u,y)}{\sum_{v\in D}G_I(v,y)}
       \mathbb P_{\mathrm{FK}}^I(E\mid u\leftrightarrow y),
 \quad G_I(u,y)=\mu^I(\sigma_u\sigma_y).
 \tag{DRA26}
\]
At fixed D the endpoint weights converge to
\(\ell(I\sigma_u)/(N\beta_D)\).
If D is at distance at least r from W, PR26 makes them
\((1+O(r^{-\eta}))/N\), uniformly over u in D.
The conditional laws in DRA26 are positive pair-source
FK laws. This gives a concrete target for a source-cluster
volume estimate, while retaining the aligned-anchor law.

A one-variable version of DRA24 is sometimes convenient.
For any \(t>0\),
\[
 \eta_D^I((-h,h))
 \le\limsup_{|y|\to\infty}
              \widehat{\mathbb P}_{D,y}^I(m\le t)
                         +\frac{Nh}{t}.
 \tag{DRA27}
\]
Hence, for the solid cubes, root mass \(m/n^2\to\infty\)
in this precise endpoint-response sense would suffice on its
own. For example a bound on the small-root probability at
\(t=n^{2+\zeta}\) by \(Cn^{-\gamma}\) would give
\(O(n^{-\gamma}+n^{-\zeta})\) central response.

There is also the exact reciprocal-mass identity
\[
 \widehat{\mathbb E}_{D,y}^I\frac1m
  =\frac{\mathbb P_{\mathrm{FK}}^I(C_y\cap D\ne\varnothing)}
          {N\mu^I(B_D\sigma_y)}.
 \tag{DRA28}
\]
Thus a sufficiently small set-to-endpoint connection ratio
would be another sufficient route. Neither such a ratio bound
nor DRA25 follows from the already available fixed-window
source comparison: these events inspect a growing block at
the location of one of the sources. The hypothesis that every
fixed-n response has a density does not settle them either.

## 7. Every prescribed threshold above one can receive the exact half jump

The two-spin anchor is convenient but not essential. The
following extension of CRB5, suggested by the coordinating
agent and derived here, removes the linear-anchor restriction
at the step needed for clipping.

### 7.1 Absolute endpoint bound for an arbitrary fixed odd anchor

Let H be a fixed bounded odd function of spins in W, and
let g be any even Lipschitz function with g(0)=0. Convexity
is not required. Let D be a positive averaging set at distance
at least r from W, with variance w and
\(c_x=\mu(\sigma_xB_D)\). For fixed m containing W and
r sufficiently large,
\[
 \boxed{\quad
 |\ell(Hg(B_D))|
 \le\|H\|_\infty\operatorname{Lip}(g)
 \left[\sum_{x\in W}\sqrt{w+2c_x}
             +\alpha_m+C_{W,m,\eta}r^{-\eta}\right].
 \quad}
 \tag{DRA29}
\]
Here \(\alpha_m=\mathbb P_{\mathrm{FK}}
 (W\leftrightarrow\partial B_m)\to0\), and the original
unconditioned critical FK law is used.

To prove it, split according to whether \(C_y\) meets W.
On that event,
\(|H\sigma_y g(B_D)|\le\|H\|_\infty
 \operatorname{Lip}(g)|B_D|\).
Use the union over \(x\in W\) with \(C_x=C_y\).
The connected-cluster Cauchy--Schwarz and Wick argument
CRB8--CRB9 bounds each resulting endpoint contribution by
\(\|H\|_\infty\operatorname{Lip}(g)
 \sqrt{w+2c_x}\).

On \(C_y\cap W=\varnothing\), average the root color first.
H does not depend on that color, and the absolute first
difference of g is at most
\(\operatorname{Lip}(g)b_{C_y}\), where
\(b_C=\sum_{u\in C}q_D(u)\). If no cluster meeting W
also meets D, this first difference depends on none of the
W-cluster colors. Their independent fair colors give
\(\mathbb E(H\mid\text{bonds, other colors})=0\), because
H is globally odd. Thus the remaining contribution is bounded
by
\(\|H\|_\infty\operatorname{Lip}(g)
 \mathbb E[b_{C_y}\mathbf1_{\{W\leftrightarrow D\}}]\).
Expand \(b_{C_y}\) as the q-average of
\(\mathbf1_{\{u\leftrightarrow y\}}\). The fixed-window
arm estimate under this positive pair-source FK law, exactly
as in CRB11--CRB12, pays it by the last two terms of DRA29.
The endpoint limit is taken at fixed D,m. This proves the
absolute bound without a positive physical spin insertion.

### 7.2 Only the outer anchor levels clip

Fix an arbitrary prescribed \(K>1\). ERR19 supplies a
fixed finite strictly positive probability kernel r on W
such that, with \(A=M_r\),
\[
 v_r=\mu A^2=K^{-2},\quad
 r_{\min}=\min_{x\in W}r(x)>0,\quad
 \pi_r=\mu(A=1)=\mu(A=-1)>0.
 \tag{DRA30}
\]
Choose a fixed a in \((0,1)\) sufficiently close to one
that \(b=1-a<2a r_{\min}\). Define
\(I=\mathbf1_{\{|A|=1\}}\) and
\(S=\mathbf1_{\{A=1\}}-\mathbf1_{\{A=-1\}}\).
Every nonextreme anchor value satisfies
\(|A|\le1-2r_{\min}\). Consequently at physical height
\(a+e\), for sufficiently small \(|e|\), all the interior
anchor branches remain unclipped even after adding bB.
The two outer branches have the same algebra as in CRB15:
\[
 \begin{split}
 C_{a+e}(aA+bB_D)
  ={}&aA+b(1-I/2)B_D+\min(e,0)S\\
     &+\tfrac12\operatorname{sgn}(e)I C_{|e|}(bB_D)
       -\tfrac12 S(|bB_D|-|e|)_+.
 \end{split}
 \tag{DRA31}
\]
This is an identity on every spin configuration. On the
interior branches I and S both vanish. On the outer branches
S equals A, so it reduces to CRB15.

The positive law \(\mu^I=I\mu/\mu I\) is obtained by
adding a fixed tree of positive bonds on W and sending
their couplings to infinity. These bonds enforce equality
of all anchor spins and have no endpoints in D. Sections
2--3 therefore prove the same response-density bound
\[
 \frac{\ell(IF(B_D))}{\beta_D}
      =\int F'(t)\eta_D^I(dt),\qquad
 \|d\eta_D^I/dt\|_\infty\le C\sqrt N,
 \quad \beta_D=\ell(IB_D)\ge2^{1-|W|}.
 \tag{DRA32}
\]
For the last bound, the exact Walsh expansion is
\(I=2^{1-|W|}\sum_{J\subset W,\ |J|\ {\rm even}}\sigma_J\).
Its constant term contributes \(2^{1-|W|}\ell(B_D)\),
and all other endpoint correlations are nonnegative.
PR26 gives \(\beta_D=\mu I+O(r_D^{-\eta})
 =2\pi_r+O(r_D^{-\eta})\).

Retain the actual variance
\(v_D=\mu(aA+bB_D)^2\) and the exact nonnegative shift
\(\delta_D=K\sqrt{v_D}-a=O(w_D+c_D)\).
In DRA31 use e equal to \(\delta_D\). DRA29 with H=S
pays the even kink uniformly, and DRA32 pays the positive
central-response term by \(C\sqrt N(w_D+c_D)\).
Since \(\ell(A)=\ell(B_D)=1\), the resulting fixed-K
coefficient satisfies
\[
 \begin{split}
 &\left|\ell\left(\sqrt{v_D}
           C_K((aA+bB_D)/\sqrt{v_D})\right)
                    -(1-b\pi_r)\right|\\
 &\qquad\le C_{W,a,r}\sqrt N(w_D+c_D)
                 +C_{W,a,r}\alpha_m
                 +C_{W,m,a,r,\eta}r_D^{-\eta}.
 \end{split}
 \tag{DRA33}
\]
The constants may depend on the fixed anchor, as they should
when K is prescribed. No uniform statement as K tends to
infinity or as the anchor size grows is being made.

Apply DRA33 to the sparse samples DRA18, adjusting their
first finitely many locations to lie outside the fixed W.
Then for **each prescribed \(K>1\)** there is an explicit
actual original-Ising kernel path \(p_k=ar+bq_k\) such that
\[
 \boxed{\quad
 \ell\left(\sqrt{v_k}C_K(M_{p_k}/\sqrt{v_k})\right)
                      \longrightarrow1-b\pi_r,
 \qquad
 \nu_{p_k}\Rightarrow
       a\nu_r+b\operatorname{Law}_\mu(A/\sqrt{v_r}).
 \quad}
 \tag{DRA34}
\]
The two boundary atoms in the second display have combined
mass \(2b\pi_r>0\). Since the response of the fixed
anchor is supported on \([-K,K]\) and has a density,
the one-sided clipping-coefficient limits at K are
\(1-2b\pi_r\) and 1. The determined value
\(1-b\pi_r\) is exactly their midpoint. Thus the failure
of SOC19 at the prescribed threshold coexists with an exact
fixed-threshold coefficient, not just a selected-threshold
or unspecified-coefficient projection.

For \(k_R^9=o(T_R)\), the common influence bound and fixed
anchor radius allow DRA22 and its complete-source consequences
with \(\lambda_{\mathrm{mid}}\) replaced by
\(\lambda_r=1-b\pi_r>0\). Explicitly, in CRB28's actual
reference normalization,
\[
 \|\Phi_R^K-\lambda_r\Phi_R^\sigma\|
       _{L^q(\mu;\mathscr H_{-6})}\longrightarrow0,
 \qquad
 \frac{\Phi_R^K}
      {\sqrt{\mu[\Phi_R^K(f_0)^2]}}
                 -\Phi_R^\sigma\longrightarrow0
        \quad\hbox{in the same norm}.
 \tag{DRA35}
\]
For a fixed finite family of tests and compact real source
parameters, use \(\sum_jt_j\Phi_R^K(f_j)\) and
\(\lambda_r\sum_jt_j\Phi_R^\sigma(f_j)\) as the exact
actions. Their normalized full-spin laws, normalizers,
relative entropies, complex generating functions, and fixed
derivatives have the comparisons described after DRA22,
with DRA33 included in the scalar error. Own-variance
normalization uses coefficient one. The anchor and a are
chosen once for K, before the sparse-block or field limits.

## 8. Unanchored sparse clipping on the larger SOC radius range

The density proof in Sections 2--3 also applies to the original
law \(\mu\) with no anchor conditioning: simply omit the
extra anchor bond. For a uniform sampling set D the endpoint
normalizer is then exactly \(\ell(B_D)=1\). Its standardized
response probability \(\nu_D\), in the notation of SBR/SOC,
satisfies
\[
 \left\|\frac{d\nu_D}{ds}\right\|_\infty
                         \le C\sqrt{Nw_D}.
 \tag{DRA36}
\]
This gives a concrete class with uniformly regular response:
uniform sampling sets with \(Nw_D\le C_1\). It includes
the sparse cubic arrays DRA18, by DRA20.

For every fixed \(K>1\) and every \(\epsilon>0\), this
class has the uniform bound
\[
 \nu_D\{s:||s|-K|\le2\epsilon\}
                       \le8C\sqrt{C_1}\,\epsilon.
 \tag{DRA37}
\]
Thus SOC19 holds for every path in this class. Let
\(D_R\subset B_{L_R}\) with \(L_R=o(T_R)\), and use
the original actual variances
\(w_R=\mu B_{D_R}^2\) and \(V_R\). For the unanchored
clipped observable
\(O_{R,K}=\sqrt{w_R}C_K(B_{D_R}/\sqrt{w_R})\),
write \(\gamma_{R,K}=\ell(O_{R,K})\). SOC's field and
source completion gives
\[
 \boxed{\quad
 \|\Phi_R^{O_{R,K}}-\gamma_{R,K}\Phi_R^\sigma\|
        _{L^q(\mu;\mathscr H_{-6})}\longrightarrow0,
 \qquad 1-K^{-2}\le\gamma_{R,K}\le1,
 \quad q<\infty.
 \quad}
 \tag{DRA38}
\]
The lower bound is SBR's response second-moment estimate.
The conclusions are uniform for K in a fixed compact
subinterval of \((1,\infty)\). No convergence of
\(\gamma_{R,K}\) is required or inferred.

For the explicit sparse cubes this requires only
\(k_R^3=o(T_R)\), a larger range than
\(k_R^9=o(T_R)\) used by GOP for arbitrary growing
observations. For example
\(k_R=\lfloor T_R^{1/4}\rfloor\) satisfies the former
and not the latter. All radii refer to the full span of
DRA18, including its recession from the origin.

The complete-source comparisons keep the actual coefficient
\(\gamma_{R,K}\) in the physical linear action. The
full-configuration normalized tilt and log-normalizer errors
are controlled by the field error in DRA38; the sum of the
two relative entropies is controlled by its squared
higher-moment error. Compact complex generating functions
and fixed mixed derivatives follow from SOC25's Gaussian
source argument. Own-variance normalization has coefficient
one, because \(\gamma_{R,K}\ge1-K^{-2}>0\).

This larger-radius conclusion concerns \(q_k\) alone.
For the anchored mixture \(ar+bq_k\), its limiting response
still has the atoms in DRA34, so DRA37 does not apply to that
mixture. Its exact half-jump field result remains DRA35 on
the explicitly paid GOP paths.

## 9. What is completed and what remains

The new response-density theorem is proved uniformly before
the endpoint limit, with the root bias and subsequent order
of limits specified. It yields an actual class of anchored
critical-Ising kernels, for every prescribed \(K>1\), for
which the fixed atomic clipping threshold receives exactly
half the response jump, despite the failure of SOC19.
Their fields and complete source experiments are compared
on the paid GOP paths. Separately, the unanchored sparse
class has prescribed sharp-clipping comparison on SOC's
larger \(L_R=o(T_R)\) radius range.

For solid cubes, the remaining question has a concrete FK
form: prove that response-biased configurations cannot have
both a root of only order \(n^2\) and only a bounded number
of other clusters above that scale with nonvanishing
probability. This is a statement about a growing neighborhood
of a source.
The finite-energy argument alone works at the independent-spin
scale and does not establish that critical cluster geometry.
No fixed-standardized-threshold half-jump theorem for the
original solid cube, no
\(L_R=o(T_R)\) sharp-field theorem for anchored mixtures,
and no full original conformal-limit conclusion are asserted
here.

## References

* [CRB](clipping-response-boundary-layer.md), especially
  CRB5--CRB6, CRB15--CRB27, and CRB28--CRB30.
* [ERR](endpoint-response-regularity.md), ERR1--ERR10 and
  the fixed anchor plus receding-average construction.
* [SBR](standardized-block-response.md), the exact positive
  finite-endpoint and endpoint response measures.
* [PR](pinned-current-physical-response.md), PR26 at the
  original Ising endpoint.
* [GOP](global-growing-odd-projection.md), GOP8--GOP13.
* [SOC](standardized-observable-completion.md), SOC19.
* [Chang] Yinshan Chang, *Littlewood--Offord problems for
  Ising models*, Theorem 1.1 and Section 4,
  [arXiv:2408.05720v2](https://arxiv.org/html/2408.05720v2)
  (15 January 2026).
  The result is cited for the ordinary finite-energy
  anti-concentration context; the response-biased argument
  needed here is supplied in Sections 2--3.
