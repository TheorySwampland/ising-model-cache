# Observable transport on arbitrary finite free graphs

Date: 2026-10-28 (America/Los_Angeles). Status: author exploration with
derivations below; not independently reviewed or a novelty claim.

This note removes the translation-invariance hypothesis from the relative
source and Binder estimates of [quartic-transfer.md](quartic-transfer.md).
The replacement is a uniform insertion bound for the exact soft-spin FK
measure, followed by a path transport inequality for all even sign
moments. The new statements are uniform in the shape and size of a finite
free graph, including observation sources next to its boundary.

The result still compares the soft field with its **own** sign marginal.
It does not compare two different critical sign interactions, supply a
positive macroscopic fourth defect, or prove the original conformal limit.

## 1. Main statements

Let \(G=(V,E)\) be a finite simple graph of maximum degree at most \(D\).
Each present edge has coupling

\[
 0<j\le J_e\le B<\infty.
 \tag{BO1}
\]

Absent edges are simply omitted. Work at zero source with the free measure

\[
 d\mu_{g,J}(\phi)\propto
 \exp\left\{\sum_{e=xy\in E}J_e\phi_x\phi_y
                -g\sum_{x\in V}(\phi_x^2-1)^2\right\}d\phi .
 \tag{BO2}
\]

The graph may be disconnected. Constants depend on \(D,B,j\), but not
on \(|V|\), the graph shape, or the support of a source. Write
\(s_x=\operatorname{sign}\phi_x\), and use

\[
 X_w=\sum_xw_x\phi_x,\quad S_w=\sum_xw_xs_x,\quad
 M_w=\mathbb E[X_w\mid s],\quad
 Y_w=S_{\widetilde w},
\]

\[
 \widetilde w_y=
 \left(1-\frac3{16g}\right)w_y
       +\frac1{8g}\sum_{x:xy\in E}J_{xy}w_x .
 \tag{BO3}
\]

For all sufficiently large \(g\), every even integer \(q\ge2\), and every
real source \(w\),

\[
 \boxed{
 \begin{aligned}
 \|M_w-Y_w\|_q&\le Cg^{-2}\|S_{|w|}\|_q,\\
 \|M_w-S_w\|_q&\le Cg^{-1}\|S_{|w|}\|_q .
 \end{aligned}}
 \tag{BO4}
\]

The coefficient \(C\) and the lower threshold on \(g\) can be chosen
independently of \(q\). For a nonzero nonnegative \(w\), put
\(V_w=\operatorname{Var}(S_w)\). Then

\[
 \|w\|_2^2\le V_w,\qquad
 \|S_w\|_p\le C_p\sqrt{V_w}\quad(p\ge1),
 \qquad
 \left|\frac{\operatorname{Var}(X_w)}{V_w}-1\right|\le C/g .
 \tag{BO5}
\]

In particular, with \({\cal B}(Z)=-\kappa_4(Z)/\operatorname{Var}(Z)^2\),

\[
 |{\cal B}(X_w)-{\cal B}(S_w)|\le C/g,
 \tag{BO6}
\]

and

\[
 \begin{aligned}
 \operatorname{Var}(X_w)
   &=\operatorname{Var}(Y_w)+\frac{\|w\|_2^2}{8g}
                                      +O(g^{-2}V_w),\\
 \kappa_4(X_w)&=\kappa_4(Y_w)+O(g^{-2}V_w^2).
 \end{aligned}
 \tag{BO7}
\]

Thus QT8's contact-corrected Binder estimate also holds with no
translation-invariance assumption; its denominator is positive at
sufficiently large \(g\), because both variances in BO7 are comparable
to \(V_w\).

A joint form is available. For four nonzero nonnegative sources \(w_i\),
let \(X_i=X_{w_i}\), \(Y_i=Y_{w_i}\), and \(V_i=V_{w_i}\). Then

\[
 \left|\operatorname{Cov}(X_i,X_j)-\operatorname{Cov}(Y_i,Y_j)
              -\frac{\langle w_i,w_j\rangle_{\ell^2}}{8g}\right|
       \le Cg^{-2}\sqrt{V_iV_j},
 \tag{BO8}
\]

\[
 \boxed{
 |\kappa_4(X_1,X_2,X_3,X_4)
       -\kappa_4(Y_1,Y_2,Y_3,Y_4)|
       \le Cg^{-2}\prod_{i=1}^4\sqrt{V_i}.}
 \tag{BO9}
\]

For signed sources the same bounds hold with
\(V_i=\operatorname{Var}(S_{|w_i|})\), provided these nonnegative envelope
sources are nonzero. The normalization then measures their envelope
variances, rather than the possibly much smaller variances of cancelling
signed observables.

## 2. An exact amplitude--FK representation

Write \(\phi_x=s_xr_x\), \(r_x>0\). For \(t\ge0\),

\[
 e^{t s_xs_y}
 =e^{-t}\left[1+(e^{2t}-1)\mathbf1_{\{s_x=s_y\}}\right].
 \tag{BO10}
\]

Expanding each factor introduces a bond configuration
\(\omega\in\{0,1\}^E\). Summing the compatible signs gives the exact joint
weight

\[
 \begin{aligned}
 dP_g(r,\omega)\ \propto\ 
 &2^{k(\omega)}
   \prod_x e^{-g(r_x^2-1)^2}\,dr_x\\
 &\times\prod_{e=xy:\,\omega_e=0}e^{-J_er_xr_y}
   \prod_{e=xy:\,\omega_e=1}2\sinh(J_er_xr_y),
 \end{aligned}
 \tag{BO11}
\]

where \(k(\omega)\) counts connected components, including isolated
vertices. Conditional on \(\omega,r\), each bond cluster is assigned an
independent uniform sign. This coloring law does not depend on \(r\),
so it remains valid conditional on \(\omega\) alone.

For an indexed list \(A=(x_1,\ldots,x_{2p})\), with repetitions permitted,
let \({\cal E}_A\) be the event that each bond cluster contains an even
number of occurrences from the list. Then

\[
 \mathbb E_\mu\prod_{\ell=1}^{2p}s_{x_\ell}
                  =P_g({\cal E}_A)\ge0.
 \tag{BO12}
\]

The event \({\cal E}_A\) is increasing in the bonds: merging clusters
whose source counts are all even preserves that property. This simple
monotonicity, rather than an FKG inequality for the bond marginal, will
be used below.

## 3. Uniform finite energy for the bond marginal

Here is an elementary estimate sufficient for observable transport.
It does not need a near-critical correlation bound or the stronger
critical-temperature comparison being explored elsewhere.

Fix a complete bond record \(\omega\), and let \(\pi_\omega\) be the radial
law in BO11 conditional on that record. For every integer \(p\ge1\),

\[
 \sup_{\omega,x}\mathbb E_{\pi_\omega}r_x^{2p}
 \le
 \left[1+\frac{2p-1+D+DB}{4g}\right]^p .
 \tag{BO13}
\]

**Proof.** Integrate the derivative of
\(r_x^{2p-1}\) times the density. The zero and infinity boundary terms
vanish. An open incident edge contributes
\(J_er_xr_y\coth(J_er_xr_y)\) after the common factor
\(r_x^{2p-2}\) is removed; a closed edge contributes
\(-J_er_xr_y\). For \(t>0\),
\(t\coth t\le t+1\). Thus, if
\(M=\max_z\mathbb E_{\pi_\omega}r_z^{2p}\), integration by parts at a
maximizing site, Hölder, and monotonicity of \(L^p\) norms give

\[
 4g(M^{1+1/p}-M)
 \le (2p-1+D)M^{(p-1)/p}+DBM .
\]

Putting \(u=M^{1/p}\) gives
\(4g u^2-(4g+DB)u-(2p-1+D)\le0\).
The positive root is at most the bracket in BO13, since substituting
that bracket makes the left side nonnegative. This proves the bound.
The factor \(2^{k(\omega)}\) is constant in the conditional radial law.

For a concrete uniform lower-tail bound, set

\[
 M_*:=1+\frac{1+D+DB}{4},\quad
 K:=4\sqrt{DM_*},\quad T_*:=DBK,\quad
 g_{\rm rad}:=64(1+T_*).
 \tag{BO14}
\]

Take \(D\ge1\); isolated vertices cause no difficulty. By BO13 at \(p=1\)
and a union bound, for \(g\ge1\),

\[
 \pi_\omega(\exists y\sim x:\ r_y>K)\le D M_*/K^2=1/16.
 \tag{BO15}
\]

Condition on the other radii with every neighbor at most \(K\).
The conditional one-site density is proportional to

\[
 e^{-g(r^2-1)^2-T_{\rm cl}r}
             \prod_{xy:\,\omega_{xy}=1}2\sinh(J_{xy}r_yr),
 \qquad 0\le T_{\rm cl}\le T_* .
\]

The product of the open-edge factors is increasing in \(r\).
Consequently this law stochastically dominates the one-dimensional law
proportional to \(e^{-g(r^2-1)^2-T_*r}\,dr\) on \(r>0\).
This comparison follows directly from the nonnegative covariance of
increasing functions on a totally ordered space, applied to the
increasing density ratio.

For that reference law,

\[
 P(r<1/2)\le
 \frac{\frac12e^{-9g/16}}
      {g^{-1/2}e^{-9-2T_*}}
 =\frac{\sqrt g}{2}\exp(9+2T_*-9g/16)\le1/16
                         \quad(g\ge g_{\rm rad}).
 \tag{BO16}
\]

The denominator was restricted to \(1\le r\le1+g^{-1/2}\), where
\(g(r^2-1)^2\le9\) and \(r\le2\). The displayed function decreases for
\(g\ge1\), and the explicit threshold BO14 is more than sufficient for
the last inequality. Combining BO15--BO16 yields

\[
 \sup_{\omega,x}\pi_\omega(r_x<1/2)\le1/8,\qquad
 \inf_{\omega,xy}\pi_\omega(r_x,r_y\ge1/2)\ge3/4 .
 \tag{BO17}
\]

Now fix all bonds except \(e=xy\). Conditional on these bonds and all
radii, the probability of opening \(e\) is

\[
 \begin{cases}
 1-e^{-2J_er_xr_y},&x,y\text{ are already connected},\\
 \tanh(J_er_xr_y),&x,y\text{ are disconnected}.
 \end{cases}
 \tag{BO18}
\]

The conditional radial distribution given the incomplete bond record
is a mixture of the two complete-record laws. Thus BO17 holds for it
as well. Averaging BO18 gives the uniform finite-energy inequality

\[
 \boxed{P_g(\omega_e=1\mid\omega_{E\setminus\{e\}})
       \ge \varepsilon,\qquad
       \varepsilon:=\tfrac12\tanh(j/4)>0.}
 \tag{BO19}
\]

The factor \(1/2\) leaves slack relative to BO17. All bounds apply to
every bond record with positive probability, uniformly in the finite
graph. There is no claim that the constants stay bounded as \(j\downarrow0\).

## 4. Moving the source labels along paths

For any increasing bond event \(A\), BO19 implies

\[
 P_g(A\cap\{\omega_e=1\})\ge\varepsilon P_g(A).
 \tag{BO20}
\]

To see this, condition on the other bonds. If \(A\) allows both values
of \(\omega_e\), the conditional opening probability is at least
\(\varepsilon\); if \(A\) allows only one value, increasingness makes
that value \(1\). Iterating this argument gives

\[
 P_g(A\cap\{\omega_e=1\ \forall e\in F\})
                    \ge\varepsilon^{|F|}P_g(A)
 \tag{BO21}
\]

for every finite edge set \(F\).

Let \(x_i,y_i\) be in the same component for \(i=1,\ldots,2p\), and choose
paths from \(x_i\) to \(y_i\). When every edge of those paths is open,
the parity events for the two indexed source lists agree. Apply BO21
to the increasing event \({\cal E}_{(y_1,\ldots,y_{2p})}\), then use
shortest paths and BO12:

\[
 \boxed{
 \mathbb E\prod_{i=1}^{2p}s_{y_i}
 \le\varepsilon^{-\sum_i d_G(x_i,y_i)}
                          \mathbb E\prod_{i=1}^{2p}s_{x_i}.}
 \tag{BO22}
\]

Repeated source labels are allowed. In particular the inequality
controls diagonal terms automatically. The statement concerns
nonnegative even sign moments, not a pointwise ordering of sign
specifications or a stochastic ordering between different temperatures.

Let \(K_{xy}\ge0\), with \(K_{xy}=0\) across disconnected components, and
define

\[
 \|K\|_\varepsilon:=
 \sup_x\sum_y K_{xy}\varepsilon^{-d_G(x,y)}.
 \tag{BO23}
\]

For \(w\ge0\), set \(c_y=\sum_xw_xK_{xy}\). Expanding the even moment,
using BO22 term by term, and then summing over each endpoint gives

\[
 \boxed{\|S_c\|_{2p}\le\|K\|_\varepsilon\|S_w\|_{2p}.}
 \tag{BO24}
\]

Every coefficient in this expansion is nonnegative. The kernel needs
only the weighted **row** bound BO23; no transitivity, convolution
structure, column bound, or summability of the two-point function is
required.

## 5. Applying transport to the complete local observable remainder

The conditional source expansion SM8--SM11 gives BO3's conditional mean
with remainder \(r_x(s)\), as in QT12. Its coordinate half-oscillations
obey the strengthened version of QT13:

\[
 \sup_x\sum_y e^{\lambda d_G(x,y)}\delta_y r_x\le C_\lambda/g^2
                                      \quad(\lambda<\infty).
 \tag{BO25}
\]

Indeed
\(\delta_y r_x\le C\sum_{S\ni x,y}\|\mathcal R_{g,S}\|_{\rm hol}\).
Connectedness of \(S\) gives \(d_G(x,y)\le |S|-1\), so the left side
is bounded by
\(C\sum_{S\ni x}|S|e^{\lambda|S|}\|\mathcal R_{g,S}\|_{\rm hol}\).
SM8 controls this by choosing its support exponent larger than
\(\lambda\). All generated interactions are included.

Take \(\lambda=\log(1/\varepsilon)\). For
\(R_w=\sum_xw_xr_x(s)\), its half-oscillation at \(y\) is at most
\(c_y=\sum_x|w_x|\delta_y r_x\). The exact sign law is symmetric and
associated, as the increasing image of the zero-field soft FKG law.
QT10's convex comparison therefore gives
\(\|R_w\|_{2p}\le\|S_c\|_{2p}\).
Apply BO24 to \(K_{xy}=\delta_y r_x\), using BO25:

\[
 \|R_w\|_{2p}\le Cg^{-2}\|S_{|w|}\|_{2p}.
 \tag{BO26}
\]

For the explicit linear correction, use the nonnegative kernel

\[
 K^{(1)}_{xy}=
 \frac3{16g}\mathbf1_{\{x=y\}}
       +\frac{J_{xy}}{8g}\mathbf1_{\{xy\in E\}}.
\]

Its BO23 norm is at most
\(3/(16g)+DB/(8g\varepsilon)\).
The convex comparison also bounds a linear observable with arbitrary
coefficient signs by the observable with absolute coefficients.
BO24 and the triangle inequality thus give the second line of BO4.
This establishes the claimed \(q\)-independent coefficients.

For \(w\ge0\), sign association gives \(V_w\ge\|w\|_2^2\).
The variance decomposition
\(\operatorname{Var}(X_w)=\operatorname{Var}(M_w)
 +\mathbb E\operatorname{Var}(X_w\mid s)\), together with SM2 and BO4 at
\(q=2\), gives variance comparability and its \(O(g^{-1})\) relative
error. The soft-model GHS moment bound QT16--QT17 then gives

\[
 (1-C/g)\|S_w\|_{2p}
 \le\|M_w\|_{2p}\le\|X_w\|_{2p}
 \le C_{2p}\sqrt{\operatorname{Var}(X_w)}
 \le C'_{2p}\sqrt{V_w}.
 \tag{BO27}
\]

Increase the lower threshold on \(g\) until \(C/g\le1/2\).
For any real \(p\ge1\), choose an even integer above \(p\) and use
monotonicity of \(L^p\) norms. This proves BO5 and, in particular, all
variance-normalized moments needed in the fourth-cumulant estimates.
No GHS property is assumed for the sign marginal itself.

QT21--QT26 now apply without modification, since those conditional
cumulant identities did not use translation invariance. Together with
BO26--BO27 they prove BO6--BO7.

## 6. The joint fourth-cumulant tensor

Here are details for BO8--BO9, including their signed-source version.
Put \(M_i=\mathbb E[X_i\mid s]\), \(N_i=X_i-M_i\), and

\[
 Q_{ij}(s)=\mathbb E[N_iN_j\mid s],\qquad
 K_{ijk}(s)=\kappa(N_i,N_j,N_k\mid s),
\]

and likewise \(K_{1234}\). The holomorphic remainder bound gives

\[
 \left|Q_{ij}(s)-\frac{\langle w_i,w_j\rangle}{8g}\right|
       \le Cg^{-2}\|w_i\|_2\|w_j\|_2,
 \qquad
 |K_{i_1\cdots i_k}(s)|
       \le C_k g^{-2}\prod_{\ell=1}^k\|w_{i_\ell}\|_2
       \quad(k\ge3).
 \tag{BO28}
\]

For the covariance bound this is the operator-norm consequence of SM10.
For \(k\ge3\), QT21 gives the scalar directional bound
\(|K_k(w,\ldots,w)|\le C_k g^{-2}\|w\|_2^k\); the usual polarization
identity, after rescaling each nonzero \(w_i\) to unit \(\ell^2\) norm,
gives BO28. This step works for arbitrary real coefficients.

Write \(V_i=\operatorname{Var}(S_{|w_i|})\). BO4--BO5 imply
\(\|M_i\|_p+\|Y_i\|_p\le C_p\sqrt{V_i}\) and
\(\|M_i-Y_i\|_p\le C_p g^{-2}\sqrt{V_i}\), first at even \(p\) and then
at all fixed \(p\). Also \(\|w_i\|_2\le\sqrt{V_i}\).
The variance decomposition with two different sources and BO28 prove
BO8.

For four centered sources, conditional expansion gives the exact
multilinear counterpart of QT23:

\[
 \begin{aligned}
 &\kappa_4(X_1,X_2,X_3,X_4)
             -\kappa_4(M_1,M_2,M_3,M_4)\\
 &\quad=
 \sum_{\substack{\{i,j\}\subset\{1,2,3,4\}\\
                  \{k,l\}=\{1,2,3,4\}\setminus\{i,j\}}}
       \operatorname{Cov}(M_iM_j,Q_{kl})
       +\sum_{i=1}^4\mathbb E[M_iK_{\{1,2,3,4\}\setminus\{i\}}]\\
 &\qquad\quad+\mathbb E K_{1234}
       +\sum_{\{ij\,|\,kl\}}\operatorname{Cov}(Q_{ij},Q_{kl}).
 \end{aligned}
 \tag{BO29}
\]

The first sum has six terms; the last runs over the three pair
partitions. Each deterministic contact covariance
\(\langle w_i,w_j\rangle/(8g)\) cancels from the covariances in BO29.
BO28, Cauchy--Schwarz, and \(\|w_i\|_2\le\sqrt{V_i}\) bound the first
three groups by \(Cg^{-2}\prod_i\sqrt{V_i}\); the last is
\(O(g^{-4}\prod_i\sqrt{V_i})\).

Finally telescope the four factors in the fourth moment of the \(M_i\)
and \(Y_i\), using Hölder with their \(L^4\) bounds. The analogous
second-moment comparison controls the three subtracted covariance
products. The resulting error is again
\(Cg^{-2}\prod_i\sqrt{V_i}\), proving BO9.

This tensor estimate covers four different spatial bumps and cancelling
signed sources, with their positive-envelope normalization stated
explicitly. It supplies no lower bound on the tensor and no sign for
individual mixed components.

## 7. Consequences for the boundary and the joint window

For any fixed \(p\ge1\), BO4--BO5 and SM4 imply, with
\(V_{|w|}=\operatorname{Var}(S_{|w|})\),

\[
 \begin{aligned}
 \|X_w-S_w\|_p
 &\le C_p g^{-1}\sqrt{V_{|w|}}
       +C_p\left(\|w\|_2/\sqrt g+\|w\|_\infty\right),\\
 \|X_w-Y_w\|_p
 &\le C_p g^{-2}\sqrt{V_{|w|}}
       +C_p\left(\|w\|_2/\sqrt g+\|w\|_\infty\right).
 \end{aligned}
 \tag{BO30}
\]

For non-even \(p\), use an even order above \(p\) in BO4 and BO27.
If positive-envelope variances stay bounded on a chosen family of
finite free boxes and physical sources, **every** \(g(a)\to\infty\)
gives the observable and mixed-moment transfer of QT29. The field
normalization need not be adjusted to the boundary, and no distance
between the source and the boundary is imposed. BO6's normalized Binder
transfer does not require those variances to stay bounded.

This removes an observable-level boundary restriction. It does not show
that a finite free box approximates the required infinite-volume critical
field at its growing physical observation scale. Such a statement still
requires a boundary-response or volume-limit estimate.

The assumption BO1 is natural for nearest-neighbor free subgraphs at
couplings in a fixed compact interval bounded away from zero, which
includes \(\beta_c(g)\) for all sufficiently large \(g\) by the preceding
critical-parameter convergence. Removing an edge completely is allowed
and changes the graph. A continuous interpolation that makes some
present couplings arbitrarily small is not covered with the same
constants: \(\varepsilon\) in BO19 deteriorates as \(j\downarrow0\).
Fixed plus boundary values and nonzero magnetic fields are also not
included, since the symmetry used in QT10 would then require a
different argument.

## Dependencies and separation from other work

- [quartic-transfer.md](quartic-transfer.md): QT10's proved convex
  comparison for a symmetric associated sign law; QT16--QT17's
  GHS-derived soft moment bound; QT21--QT26's conditional cumulant
  ledger. Their primary inputs are precisely identified there:
  [GPPS, arXiv:2211.00319v2](https://arxiv.org/html/2211.00319v2),
  Propositions B.1 and 3.24, and
  [Lebowitz, GHS and other inequalities (1974)](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf).
- [source-matching.md](source-matching.md), SM8--SM14, and
  [local-effective-action.md](local-effective-action.md), LE3--LE4:
  the complete connected-support remainder and its source derivatives.
- BO10--BO24, including the amplitude--FK expansion, uniform insertion
  bound, parity-event transport, and positive-kernel moment inequality,
  are derived in this note. They require no imported comparison between
  the soft FK measure and an Ising random-cluster measure.

The elementary insertion bound is deliberately coarse. A sharper
all-record amplitude or FK comparison can improve its constants, but
is not needed for the graph-uniform observable theorem.
