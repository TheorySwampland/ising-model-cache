# Local radial actions with a surface cost for physical boundary amplitudes

Date: 2026-10-29, America/Los_Angeles. Seventeenth exploration batch.
Starting main: be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1.
The complete [ENTRY.md](../ENTRY.md) was read.
Status: author derivations from the scoped PTC/SCH/UQ/LE inputs;
not independent review, formal certification or a priority claim.

[PTC](parameter-tube-completion.md) left the integrated radial
action's localized oscillations unpaid. Its uniform supremum
bound cost the entire volume. The following decomposition pays
that gap without assuming a uniform radial mixing theorem at
arbitrary imposed fields.

First replace only the field **inside the radial correction**
by the field of the exterior signs. That field is bounded.
A weighted version of the actual radial polymer expansion then
gives a local half-oscillation envelope for the complete
correction, uniformly in all positive quadrature orders.
The difference caused by the physical exterior amplitudes has
an exact local-square insertion bound. Its averaged cost is a
surface hardness sum. The reference Ising law still has the
original, unbounded physical exterior field.

The full-density comparison now has a covariance quadratic
bulk cost plus that surface cost. A second, source-dependent
coupling has a bilinear bulk cost. In a homogeneous box these
give \(L^{5/2}/g\) and \(\|w\|_1L^2/g\), respectively.
The original Ising boundary modulus remains, but the radial
volume factor is removed from these comparisons.

## 1. Models and state class

Use PTC1's system on \(\mathbb Z^3\): at site \(x\), a positive
radial quadrature \(Q_{g_x,N_x}\), a hard prior at \(g_x=\infty\),
or a continuous radial prior in its stated free-limit scope.
The nearest-neighbor couplings satisfy \(0\le J_e\le B<\infty\).
There is no physical magnetic field. Put
\(\tau_x=g_x^{-1}\), \(u_x=|\phi_x|-1\), with \(\tau_x=u_x=0\)
at hard sites.

For the all-state conclusion, the combined finite site
alphabets have bounded support for each system, as in PTC.
The bound need not be common over systems and does not enter
the estimates. Continuous or mixed-prior free-boundary
accumulation states are also included. More generally the
argument applies whenever PTC1's two moment bounds are given.
It does not extend to arbitrary untempered continuous states
or arbitrary unbounded unions of site alphabets.

The retained prior and state inputs are
\[
 \begin{gathered}
 |Q_xu_x|\le C\tau_x,\qquad
 Q_xe^{u_x^2/(2\tau_x)}\le C,\\
 E_\nu e^{c u_x^2/\tau_x}\le C,\qquad
 E_\nu e^{b\sum_{x\in A}\phi_x^4}\le e^{C|A|}.
 \end{gathered}
 \tag{RLT1}
\]
A hard site's displayed exponential is interpreted as one.
The prior statements are UQ8--UQ9/SCH1; the state statements
are PTC1. No independence of the physical radii is assumed.
All constants below are uniform in the quadrature orders.
We increase a fixed lower bound \(g_0\) as needed, depending
only on \(B\) and the indicated fixed support weight.

## 2. The bounded-field radial action has local oscillations

Let \(D\) be a finite cubic subgraph, with maximum degree six.
For a fixed sign record \(s\), bounded fields \(|h_x^0|\le H_0\)
and a bounded quadratic insertion \(|\lambda_x|\le\lambda_0\),
write
\[
 \begin{split}
 b_x^0(s)&=s_xh_x^0+\sum_{\substack{y\in D\\y\sim x}}
                                      J_{xy}s_xs_y,\\
 Z_\lambda(s)&=
 E_{\otimes_{x\in D}Q_x}
 \exp\!\left\{\sum_x b_x^0u_x+\sum_x\lambda_xu_x^2+
          \sum_{\substack{xy\subset D\\x\sim y}}J_{xy}s_xs_yu_xu_y
       \right\},\\
 R_D^0(s)&=\log Z_0(s).
 \end{split}
 \tag{RLT2}
\]
The fields may depend on a frozen exterior sign record; their
common bound is the only fact used in this section.

### 2.1 Uniform tilted moments and weighted activities

Let \(z_x(b,\lambda)=Q_xe^{bu_x+\lambda u_x^2}\).
SCH2--SCH3, applied site by site, and RLT1 give, uniformly
for \(|b|\le H_0+6B\), \(|\lambda|\le\lambda_0\),
\[
 \begin{gathered}
 |\log z_x(b,\lambda)|\le C\tau_x,\\
 E_{\widehat Q_{x,b,\lambda}}
       [|u_x|^k e^{3B u_x^2}]
                   \le C_k\tau_x^{k/2},\qquad 1\le k\le6 ,
 \end{gathered}
 \tag{RLT3}
\]
where \(\widehat Q\) is the normalized tilted prior.
For the second statement, the denominator is bounded below by
Jensen, using \(Q_xu_x=O(\tau_x)\) and \(Q_xu_x^2=O(\tau_x)\).
Absorb the bounded linear and quadratic tilts into a strictly
smaller Gaussian exponent in RLT1, then integrate its tail.
No bound on the largest quadrature node is needed.

Factor the \(z_x\)'s and expand the radial bonds, exactly as
in LE14--LE15:
\[
 Z_\lambda(s)=\prod_xz_x(b_x^0,\lambda_x)\,\Xi_\lambda(s),
 \quad
 \zeta_{Q,\lambda}
 =\sum_{\substack{F\ {\rm connected}\\V(F)=Q}}
 E_{\otimes_{x\in Q}\widehat Q_x}
       \prod_{xy\in F}(e^{J_{xy}s_xs_yu_xu_y}-1).
 \tag{RLT4}
\]
Here \(|Q|\ge2\); radial polymers are incompatible when their
vertex sets intersect. Their sign supports lie in \(N_D[Q]\).
The expansion contains the complete radial integral.

If \(F\) has \(m\) edges, the same elementary estimate as LE16
and RLT3 gives
\[
 \left|E\prod_{e\in F}(e^{J_es_xs_yu_xu_y}-1)\right|
             \le\prod_{xy\in F}C_1\sqrt{\tau_x\tau_y}.
 \tag{RLT5}
\]
Constants for degrees one through six have been absorbed
into \(C_1^m\). Put \(\tau_*=\sup_x\tau_x\).
For a specified vertex \(x\in V(F)\), choose an edge \(xy\)
of \(F\) incident to it. Its weight is kept explicitly;
every other edge costs at most \(C_1\tau_*\).
The connected-edge count \(6^{2m}\) used in LE19 then gives,
for every fixed \(t>0\), once \(g_0\) is large enough,
\[
 \boxed{
 \sum_{Q\ni x}e^{t|Q|}
         \sup_{s,\,|\lambda|\le\lambda_0}|\zeta_{Q,\lambda}|
       \le C_t\sum_{\substack{y\in D\\y\sim x}}
                         \sqrt{\tau_x\tau_y}.}
 \tag{RLT6}
\]
Indeed one sums a geometric series with ratio
\(C_t\tau_*<1/2\), after marking the incident edge.
Multiple markings only increase this nonnegative upper bound.
For a hard site, all incident radial-bond factors vanish.

This proof deliberately uses the absolute edge estimate.
The extra signed-mean cancellation of LE18 is unnecessary:
the present objective is a complete \(O(\tau)\) local
oscillation bound, not a second-order remainder expansion.

Choose \(t\) large enough for any desired fixed sign-support
weight \(e^{\kappa|S|}\), and increase \(g_0\) so that the
supremum of the left side of RLT6 is at most one.
The hard-core cluster criterion with \(a(Q)=|Q|\) holds.
Ueltschi's Theorem 1, equations (3)--(4), gives the same
rooted absolute logarithm estimate as LE20--LE22:
\[
 \sum_{\mathcal C:\,x\in U(\mathcal C)}
 |c(\mathcal C)|\prod_{Q\in\mathcal C}
       \sup_{s,\lambda}|\zeta_{Q,\lambda}|
       e^{\kappa |N_D[U(\mathcal C)]|}
       \le C_\kappa
          \sum_{y\sim x,\ y\in D}\sqrt{\tau_x\tau_y}.
 \tag{RLT7}
\]
Mark a polymer containing \(x\), apply the rooted theorem
to its remaining cluster, then use RLT6. The sign-support
cardinality is at most seven times the sum of the radial
polymer cardinalities. This specifies the weighted
adaptation of the retained abstract cluster estimate.

### 2.2 Half-oscillations of the full logarithm

Write \(\delta_zF=\frac12\sup_s|F(s)-F(s^z)|\).
The factor \(\log z_x(b_x^0,0)\) can depend on \(s_z\)
only for \(x\in N_D[z]\); its norm is at most \(C\tau_x\).
A cluster can depend on that sign only if
\(U(\mathcal C)\cap N_D[z]\ne\varnothing\).
RLT7 and \(2\sqrt{\tau_x\tau_y}\le\tau_x+\tau_y\)
therefore prove the actual finite-volume bound
\[
 \boxed{
 \delta_zR_D^0\le
 C\!\left[\sum_{x\in N_D[z]}\tau_x+
     \sum_{x\in N_D[z]}\sum_{y\sim x,\ y\in D}
                            \sqrt{\tau_x\tau_y}\right]
 \le v_{D,z}:=C_2
       \sum_{\substack{x\in D\\d_1(x,z)\le2}}\tau_x .}
 \tag{RLT8}
\]
This is a bound on the integrated log density itself.
The interaction is not truncated. The radius-two
hardness envelope bounds the sizes of all sign
oscillations; it does not assert that the exact action
has finite range.

### 2.3 A local square insertion has a local cost

Let \(A\subset D\), and let \(\widehat\nu_D^{\,s,h^0}\)
be the complete radial law normalized by \(Z_0(s)\).
Set \(\lambda_x=\lambda\mathbf1_A(x)\), with a fixed
\(0\le\lambda\le\lambda_0\). In the difference of the two
logarithmic cluster expansions, every cluster whose
radial support avoids \(A\) cancels exactly. The one-site
factors change only at \(A\). Using RLT3 and marking one
vertex in \(A\) in RLT7 gives
\[
 \boxed{
 \log E_{\widehat\nu_D^{\,s,h^0}}
                   e^{\lambda\sum_{x\in A}u_x^2}
       \le C_{\lambda_0}
          \sum_{\substack{x\in D\\d_1(x,A)\le1}}\tau_x .}
 \tag{RLT9}
\]
For \(\lambda=1\), after fixing \(\lambda_0\ge1\), Jensen
also bounds the expectation of \(\sum_Au_x^2\) by the
same right side. Constants are independent of \(A,D\)
and the exterior signs. The bound retains the insertion's
location instead of paying the entire radial volume.

## 3. Physical exterior amplitudes cost only the boundary layers

Take \(D=\Lambda_L\). Let \(A=\partial_{\rm in}D\), let
\(A^{+1}=\{x\in D:d_1(x,A)\le1\}\), and let
\(A_{\rm out}=\{y\notin D:d_1(y,D)=1\}\).
For the actual exterior record write
\(\psi_y=\xi_y(1+u_y)\), where \(\xi_y=\operatorname{sign}\psi_y\).
Set
\[
 \begin{split}
 h_x&=\sum_{\substack{y\notin D\\y\sim x}}J_{xy}\psi_y,
 &h_x^0&=\sum_{\substack{y\notin D\\y\sim x}}J_{xy}\xi_y,\\
 d_x&=h_x-h_x^0
       =\sum_{\substack{y\notin D\\y\sim x}}J_{xy}\xi_yu_y,
 &R_D(s;h)&=R_D^0(s;h^0)+B_D(s;\psi).
 \end{split}
 \tag{RLT10}
\]
Both fields are supported on \(A\), and \(|h_x^0|\le6B\).
By exact division of the radial integrals,
\[
 B_D(s;\psi)=
 \log E_{\widehat\nu_D^{\,s,h^0}}
                         e^{\sum_{x\in A}d_xs_xu_x}.
\]
Use \(d_xs_xu_x\le(u_x^2+d_x^2)/2\) and RLT9 for the
upper bound. For the lower bound use Jensen, followed
by the same elementary inequality on the first moment.
Since \(\sum_{x\in A}d_x^2\le C_B\sum_{y\in A_{\rm out}}u_y^2\),
\[
 \boxed{
 \sup_s|B_D(s;\psi)|\le b_D(\psi):=
 C_3\!\left[\sum_{x\in A^{+1}}\tau_x+
                         \sum_{y\in A_{\rm out}}u_y^2\right].}
 \tag{RLT11}
\]
This is valid for every finite physical exterior record,
with no cutoff on its amplitudes. The split changes only
the radial correction; it does not change the reference
physical field \(h\) in the Ising kernel.

Define the deterministic surface budget
\[
 \beta_D=\sum_{x\in A^{+1}}\tau_x+
                           \sum_{y\in A_{\rm out}}\tau_y .
\]
For a sufficiently small fixed \(\beta_0>0\), RLT1
gives, when \(\beta_D\le\beta_0\),
\[
 \boxed{
 E_\nu e^{8b_D}\le C,\qquad
 E_\nu[b_D^2e^{4b_D}]\le C\beta_D^2.}
 \tag{RLT12}
\]
To prove this without independence, put
\(X_y=u_y^2/\tau_y\) at soft exterior sites.
The random part of \(b_D\) is a constant times
\(\sum_y\tau_yX_y\).
Normalize its weights by \(\beta_D\) and apply Jensen
to the common exponential bound in RLT1. Its second
exponentially weighted moment is bounded by increasing
that fixed exponential exponent. A zero budget means
that all these terms vanish.

## 4. Complete density transport with a quadratic bulk cost

Keep PTC's exact reference law
\(\pi_{I,D}^{h(\psi)}\) at internal coupling \(\beta_I\).
Its field is the original physical \(h\).
Put
\[
 \begin{gathered}
 F_D(s)=\sum_{e\subset D}(J_e-\beta_I)s_xs_y,\qquad
 a_{D,z}=\sum_{\substack{e\subset D\\e\ni z}}|J_e-\beta_I|,\\
 V_D^0=F_D+R_D^0,\qquad
 k_{D,z}=a_{D,z}+v_{D,z},\qquad
 \mathcal K_D=(k_D^\mathsf TG_Ik_D)^{1/2}.
 \end{gathered}
 \tag{RLT13}
\]
The half-oscillations of \(V_D^0\) are at most \(k_D\),
uniformly in the frozen exterior signs. PTC4--PTC5,
based on Ding--Song--Sun's arbitrary-field covariance
inequality, apply to this actual nonlinear tilt.

For the complete conditional sign-density ratio
\(r=e^{V_D^0+B_D}/\pi_{I,D}^he^{V_D^0+B_D}\), retain
the exterior in
\(\Pi(d\psi,ds)=\nu(d\psi)\pi_{I,D}^{h(\psi)}(ds)\).
Then
\[
 \boxed{\|r-1\|_{L^2(\Pi)}
                    \le C(\mathcal K_D+\beta_D)}
 \quad(\mathcal K_D\le1,\ \beta_D\le\beta_0).
 \tag{RLT14}
\]
Indeed, for \(r_0=e^{V_D^0}/\pi_{I,D}^he^{V_D^0}\),
PTC5 gives
\(\|r_0-1\|_2\le C\mathcal K_D\) and
\(\|r_0\|_2\le e^{2\mathcal K_D^2}\), uniformly in
the exterior. Pointwise,
\(e^{-2b_D}\le r/r_0\le e^{2b_D}\).
The difference is bounded in conditional \(L^2\) by
\(2b_De^{2b_D}\|r_0\|_2\); RLT12 pays its average.

This is the promised replacement of the radial
\(\sum_D\tau_x\) cost by local oscillations in the
Ising covariance form and a separate surface term.

Let \(q\) be supported in
\(\Lambda_K\subset D^-=\Lambda_{L-1}\), and put
\[
 \begin{gathered}
 w=|q|,\quad V_I(w)=w^\mathsf TG_Iw\le B_q^2,\quad
 B_D^{\rm Is}(w)=\sum_xw_xm_{D^-,I}^+(x)
                                      \le\epsilon_bB_q,\\
 \rho_q=\sum_x|q_x|\sqrt{\tau_x},\qquad
 \Theta_p(\epsilon)=
   \epsilon^{1/p}[\log(e/\epsilon)]^{(p-1)/(2p)}.
 \end{gathered}
 \tag{RLT15}
\]
Set \(\Theta_p(0)=0\), and suppose \(0\le\epsilon_b\le1\).
The conditional maximal coupling, SCB's boundary coupling
and the actual radial recovery give
\[
 \boxed{
 \left\|\sum_xq_x(\phi_x-\sigma_x)\right\|_p
 \le C_p\left\{
 B_q[(\mathcal K_D+\beta_D)^{1/p}
                     +\Theta_p(\epsilon_b)]+\rho_q\right\}.}
 \tag{RLT16}
\]
As in PTC13, the mismatch moment is weighted by the
density difference and the reference source moments,
rather than by the absolute maximum source size.
The two marginal sources have Gaussian envelopes
at scale \(C(B_q+\rho_q)\). One configuration coupling
works simultaneously for all supported coefficient
lists under the stated budgets.

## 5. A source-sensitive route needs no small global quadratic norm

Normalize the intermediate bulk law
\(\pi_{0,D}^{\psi}=e^{V_D^0}\pi_{I,D}^h/
                                  \pi_{I,D}^he^{V_D^0}\).
Its single-site conditional field differs from that
of ordinary Ising by at most \(k_{D,z}\).
The same common-clock heatbath construction as PTC3
couples this law and \(\pi_{I,D}^h\) between
\(\pi_{I,D}^{h-k_D}\) and \(\pi_{I,D}^{h+k_D}\).
The intermediate nonlinear law need not be attractive.

If \(T_w^0\) is half the weighted difference between
the two bounding configurations, arbitrary-field
covariance domination gives
\[
 \begin{gathered}
 \mathcal U_D(w)=w^\mathsf TG_Ik_D,\qquad
 ET_w^0\le\mathcal U_D(w),\\
 Ee^{tT_w^0}\le
 \exp\{t\mathcal U_D(w)+t^2V_I(w)/2\},\qquad t\ge0 .
 \end{gathered}
 \tag{RLT17}
\]
This holds conditionally on every exterior record.
For its centered exponential bound, apply the ordinary
Ising covariance inequality to linear sources at
\(h\pm k_D\), then use Cauchy--Schwarz for the coupled
difference. No correlation inequality is applied to
the nonlinear bulk tilt.

Assume \(\mathcal U_D(w)\le\epsilon_0B_q\),
\(0\le\epsilon_0\le1\).
The sandwich and the original boundary mean give
uniform Gaussian source moments under \(\pi_{0,D}^{\psi}\).
Compare the full completion kernel to this law by
the remaining density \(e^{B_D}/\pi_{0,D}^{\psi}e^{B_D}\).
Its \(L^2\) error in the augmented exterior/bulk law
is \(C\beta_D\), directly from RLT11--RLT12, without
using \(\mathcal K_D\).
Weighted maximal coupling, the sandwich and SCB's
boundary coupling therefore give
\[
 \boxed{
 \left\|\sum_xq_x(\phi_x-\sigma_x)\right\|_p
 \le C_p\left\{
 B_q[\beta_D^{1/p}+\Theta_p(\epsilon_0)
                     +\Theta_p(\epsilon_b)]+\rho_q\right\}.}
 \tag{RLT18}
\]
Gaussian marginal source envelopes hold here too.
Only the displayed source-specific bilinear cost and
surface budget need be small. This is a second
configuration coupling; RLT16 and RLT18 are not a
pointwise minimum realized by one coupling for
arbitrary unrelated sources.

The Gaussian bound remains valid after the boundary
correction: its density is at most \(e^{2b_D(\psi)}\),
the conditional bulk source bound is uniform in
\(\psi\), and RLT12 pays the exterior average.
Thus unbounded boundary amplitudes have not been
discarded from either the coupling or the source tail.

## 6. Homogeneous costs and larger original-Ising buffers

Suppose \(g_x=g\) at every soft site, allowing arbitrary
sitewise finite quadrature orders, and hard sites if
desired. Write
\(\delta=\sup_{e\subset D}|J_e-\beta_I|\).
The same estimates hold if merely \(g_x\ge g\).
The original Ising infrared variance bound and
translation invariance imply
\[
 \sup_{x\in D}\sum_{y\in D}G_I(x,y)\le C(1+L)^2.
 \tag{RLT19}
\]
Indeed \(V_I(\mathbf1_{\Lambda_{2L}})\le C(1+L)^5\);
each displacement in \(\Lambda_{2L}\) appears at
least \(c(1+L)^3\) times in that positive covariance
sum. Every displacement of two sites of \(D\) lies
there. No pointwise power law for \(G_I\) is assumed.

Consequently
\[
 \boxed{
 \begin{split}
 \beta_D&\le C(1+L)^2/g,\\
 \mathcal K_D&\le C(\delta+g^{-1})(1+L)^{5/2},\\
 \mathcal U_D(w)&\le
       C(\delta+g^{-1})(1+L)^2\|w\|_1.
 \end{split}}
 \tag{RLT20}
\]
For homogeneous order \(N\) at its own critical coupling,
the retained threshold bracket gives \(\delta\le C/g\).
The full-density comparison thus has cost \(L^{5/2}/g\).
The selected-source route has the stated \(L^2\) factor.

For a fixed finite observation cube \(\Lambda_K\),
use the same sandwich with indicator weights. In the
boundary maximal coupling, a failure event is paid once;
in the bulk and original-Ising boundary sandwich use
the union bound over the observed sites. This gives
\[
 \begin{split}
 \|\nu_s|_{\Lambda_K}-\mu_I|_{\Lambda_K}\|_{\rm TV}
 \le{}& C\beta_D+
       C\mathcal U_D(\mathbf1_{\Lambda_K})\\
      &+\sum_{x\in\Lambda_K}m_{D^-,I}^+(x).
 \end{split}
 \tag{RLT21}
\]
Here the first term only needs \(E_\nu b_D\le C\beta_D\),
so the estimate can always be capped at one.
It applies to any allowed state at the displayed coupling.

At a homogeneous completion's own critical point,
RLT20--RLT21 imply
\[
 \begin{gathered}
 \|\nu_s|_{\Lambda_K}-\mu_I|_{\Lambda_K}\|_{\rm TV}
       \le C_K\{(1+L)^2/g+m_I^+(L-K-1)\},\\
 L=\lfloor g^\theta\rfloor,\qquad 0<\theta<1/2 .
 \end{gathered}
 \tag{RLT22}
\]
Thus any fixed exponent below \(1/2\) is now available
for the buffer radius, compared with SCH20's \(1/3\).
If separately \(m_I^+(r)\le C_\kappa(1+r)^{-\kappa}\),
balancing the two costs gives, for fixed \(K\), the
conditional rate \(C_{K,\kappa}g^{-\kappa/(2+\kappa)}\).
The boundary power hypothesis is not proved here.

## 7. Improved full-field and entire-source schedules

Use PTC/SCB's original-Ising variance normalization,
Hermite spaces and Schwartz seminorms.
Let \(n=\lceil1/a\rceil\), \(0<\eta_n\le e^{-1}\),
\(\eta_n\to0\), and choose
\[
 \begin{gathered}
 K_n=\lceil4n/\eta_n\rceil,\qquad L_n>K_n+1,\qquad
 m_I^+(L_n-K_n-1)\le\eta_n/(C_0n),\\
 M_n=(1+L_n)^2\min\{\sqrt{1+L_n},\,n\}.
 \end{gathered}
\]
For a homogeneous finite-order completion, at a coupling
satisfying \(|J-\beta_c^{[N]}(g)|\le\epsilon_n\), it is
sufficient that
\[
 \boxed{
 g\ge C M_n/\eta_n,\qquad
 \epsilon_n\le c\eta_n/M_n,\qquad g\ge g_0.}
 \tag{RLT23}
\]
The same assertion holds for a spatial system with
\(g_x\ge g\) and
\(\sup_e|J_e-\beta_I|\le C/g+\epsilon_n\), in the state
class of Section 1. Its orders need not be homogeneous;
no critical threshold for that spatial system is being
asserted.

Here is the choice of coupling in RLT23.
A cutoff normalized Schwartz source has
\(\|q\|_1\le CnP(f)\),
\(V_I(|q|)^{1/2}\le CP(f)\), and the chosen boundary
mean at most \(C\eta_nP(f)\).
If \(\sqrt{1+L_n}\le n\), use RLT16:
its quadratic bulk cost is at most \(C\eta_n\).
Otherwise use RLT18:
\(\mathcal U_D(|q|)\le C\eta_nP(f)\).
This route selection depends only on \(n,L_n\), not
on the particular test function, so the full-field
construction uses one chosen configuration coupling.

The surface budget is small in either case, and
\[
 \rho_q\le Cn g^{-1/2}P(f)\le C\sqrt{\eta_n}P(f),
\]
because \(M_n\ge c n^2\).
The same estimates for arbitrary bounded coefficients
on translated radius-\(n\) cubes give the common
Gaussian cube envelope. The PTC cube-tail and Hermite
sums therefore give, with \(q=\max(p,2)\),
\[
 \boxed{
 \begin{gathered}
 \|\Psi_{\nu,a}-\Psi_{I,a}\|_{L^p(H_{-5})}
                       \le C_p\Theta_q(\eta_n),\\
 E_\nu e^{\|\Psi_{\nu,a}\|_{-19/4}^2/A^2}
       +E_{\mu_I}e^{\|\Psi_{I,a}\|_{-19/4}^2/A^2}\le4,\\
 \sup_{\|z\|_1\le H}
 |E_\nu e^{z\cdot Y_{\nu,a}}-E_{\mu_I}e^{z\cdot Y_{I,a}}|
       \le C_{\mathbf f}H\Theta_2(\eta_n)e^{C_{\mathbf f}H^2}.
 \end{gathered}}
 \tag{RLT24}
\]
All fixed source derivatives and mixed moments follow.
No vanishing Gaussian norm of the difference is claimed.
The cutoff choice still contains the inverse of the
original Ising boundary modulus.

### One smaller band for every admissible fixed pure power

Retain IHS8's necessary fixed-model range
\(1/2<\Delta\le3/4\). Put
\[
 t_n=\sqrt n\,\ell(n),\qquad \ell(n)\uparrow\infty,
 \qquad \eta_n=e^{-t_n}.
\]
The source conversion
\(d_a=ca^{3-\Delta}\sqrt{v_{I,a}}\)
satisfies \(d_a^2\le C_c\sqrt n=o(t_n)\).
Thus RLT24, at the smaller window RLT23, gives
\[
 \begin{gathered}
 \|\Phi_{\nu,a}-\Phi_{I,a}\|_{L^p(H_{-5})}
       \le C_{p,c}n^{\Delta-1/2}\Theta_{\max(p,2)}(e^{-t_n})
                        \longrightarrow0,\\
 \sup_{\|z\|_1\le H}
 |E_\nu e^{z\cdot\Phi_{\nu,a}(\mathbf f)}
       -E_{\mu_I}e^{z\cdot\Phi_{I,a}(\mathbf f)}|
 \le C_{\mathbf f,H}d_a e^{-t_n/2}(1+t_n)^{1/4}
                               e^{C_{\mathbf f,H}d_a^2}
                        \longrightarrow0 .
 \end{gathered}
 \tag{RLT25}
\]
This is uniform in the allowed orders and states,
for every fixed amplitude, admissible exponent,
finite source family and moment order.

If, separately, \(m_I^+(r)\le C_\kappa(1+r)^{-\kappa}\),
put \(r_\kappa=\max(1,\kappa^{-1})\).
One may take \(L_n\le C_\kappa(n/\eta_n)^{r_\kappa}\).
For the displayed superpolynomial accuracy,
\(L_n>n^2\) eventually, so the source-sensitive branch
in RLT23 applies. An explicit sufficient window is
\[
 \boxed{
 \begin{gathered}
 g\ge C_\kappa n^{1+2r_\kappa}
                    e^{(1+2r_\kappa)t_n},\\
 \epsilon_n\le c_\kappa n^{-(1+2r_\kappa)}
                    e^{-(1+2r_\kappa)t_n}.
 \end{gathered}}
 \tag{RLT26}
\]
Constants may be enlarged to cover the fixed initial
range. The retained boundary hypothesis is essential
for this explicit expression. Without it, RLT23 is
the proved inverse-boundary schedule.

PTC19 required \(g\gtrsim L_n^3/\eta_n\).
The new full-field requirement uses the smaller
\(M_n/\eta_n\), and its source branch permits a larger
thermal tolerance when \(L_n>n^2\).
These are finite-observation hardening improvements;
they do not prove universality at fixed nonzero
softness or mistuning.

## 8. Scope and remaining work

The new actual estimates are the full radial action's
local half-oscillations, the local square insertion,
the surface bound for physical exterior amplitudes,
and the resulting quadratic and source-specific
hardening comparisons. They hold on the stated
all-order/all-state class without replacing the
physical exterior by a bounded event or a truncated
effective action.

The pointwise radial estimate at arbitrary physical
fields is the bulk-plus-boundary decomposition
RLT10--RLT11. It is not a uniform small half-oscillation
claim for the entire \(R_D(s;h)\) at arbitrary imposed
\(h\). That stronger assertion is neither required
nor inferred.

The original Ising boundary decay is still
unquantified. The all-state moment gap for unbounded
unions of site alphabets remains. Fixed-hardness
critical universality, actual compatible homogeneous
infrared certificates, non-Gaussianity and the full
conformal-limit target remain open.

## Sources and read scope

- [PTC](parameter-tube-completion.md), read in full:
  its precise state class, arbitrary-field nonlinear
  concentration and heatbath sandwich, and source/field
  transport conventions.
- [SCH](static-completion-hardening.md), Sections 1--4:
  the complete radial integral, bounded-field prior
  estimates, physical-boundary reference and original
  Ising boundary coupling.
- [UQ](uniform-quadrature-completion.md), UQ8--UQ9:
  the order-uniform Gaussian prior envelope and exact
  first radial moment. Their hypotheses, rather than
  quadrature node bounds, are used in RLT3.
- [LE](local-effective-action.md), its exact polymer
  construction and LE16--LE22: the bounded-degree edge
  counting, sign-support enlargement and rooted
  cluster criterion. RLT5--RLT9 gives the new spatial
  hardness accounting and local insertion argument.
- D. Ueltschi, [*Cluster expansions and correlation
  functions*, arXiv:math-ph/0304003v3](https://arxiv.org/pdf/math-ph/0304003v3),
  Theorem 1, equations (3)--(4). The primary theorem
  was opened directly. Its hard-core rooted bound is
  used after verifying the weighted criterion above.
- Ding--Song--Sun's arbitrary-field covariance
  domination is inherited through PTC2--PTC5; no
  additional correlation inequality or critical
  mixing estimate is assumed.
- The retained source summation and fixed-model
  exponent restriction are PTC17--PTC21 and IHS8.
  Their unchanged parameter-free arguments are used
  with the new coupling costs, without re-auditing
  those proofs.

No result from the new session-8 auxiliary spatial
construction is needed for this radial proof.
