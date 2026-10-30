# A sharp two-edge response and the geometry of the critical tangent

Date: 2026-10-29, America/Los_Angeles. Fourteenth exploration batch,
starting from main `72fac8dfd3ce22046613bbb7708529c565556f4f`.
The unit entry was reread in full. Other units are read-only. The
results below are author derivations with their assumptions and
limit orders retained, not independent review or formal certification.
No claim of literature priority is made.

## 1. A sharper actual critical-curve bound

Use the ordinary finite-range pair family from CF4--CF5:

\[
 E_1=\sum_{\{x,y\}:|x-y|_1=1}\sigma_x\sigma_y,
 \qquad
 P_2=\sum_x\ \sum_{\{y,z\}\subset N(x)}\sigma_y\sigma_z,
 \qquad \mu_{a,q}\propto e^{aE_1+qP_2},
 \tag{CT1}
\]

where repeated range-two pairs have their actual common-neighbor
multiplicity. Thus axial distance-two pairs have weight one and
face-diagonal pairs have weight two. Let \(a_c(q)\) be its
nearest-neighbor critical threshold at fixed \(q\ge0\), and put
\(\beta_I=a_c(0)\).

The finite-graph result proved in Section 2 is

\[
\boxed{
 \operatorname{Cov}(F,\sigma_y\sigma_z)
 \le \coth(2a)\{
       \operatorname{Cov}(F,\sigma_x\sigma_y)
      +\operatorname{Cov}(F,\sigma_x\sigma_z)\},}
 \qquad y\sim x\sim z,
 \tag{CT2}
\]

when the two displayed path couplings are at least \(a>0\), all
other pair couplings and fields are nonnegative, and \(F\) is a
spin monomial. Nonnegative linear combinations of such monomials
are also allowed. The coefficient is optimal for this class of
finite systems. The earlier coefficient in CF13 was
\((1+\coth a)/2\); the improvement is

\[
 \frac{1+\coth a}{2}-\coth(2a)
       =\frac{1-\tanh a}{2}>0.
 \tag{CT3}
\]

Summing the actual cubic path multiplicities gives
\(\partial_q\mu_{a,q}(F)\le10\coth(2a)\partial_a\mu_{a,q}(F)\).
Its explicitly integrated characteristic yields, for sufficiently
small \(q\ge0\),

\[
\boxed{
 a_c(q)\ge
 \frac12\operatorname{arcosh}
       \bigl(e^{-20q}\cosh(2\beta_I)\bigr).}
 \tag{CT4}
\]

Consequently the lower endpoint for the **actual quartic critical
shift**, including the full effective-action error already paid in
CF7--CF8, improves to

\[
\boxed{
 \frac{3\beta_I}{8}
 -\frac{10\beta_I^2}{8}\coth(2\beta_I)-C\tau
 \le\frac{\beta_c(1/\tau)-\beta_I}{\tau}
 \le\frac{3\beta_I}{8}-\frac{c_*\beta_I^2}{8}+C\tau.}
 \tag{CT5}
\]

Here \(c_*>0\) is the same uniform Aizenman--Grimmett lower
response used in CF12, and \(\tau>0\) is sufficiently small.
The existence of a limiting critical tangent is still open. This
note supplies a strict geometric improvement to one endpoint,
not differentiability of the critical boundary.

## 2. The two-copy proof, including the sharp constant

Work first on a finite graph with Ising spins \(\sigma\),
nonnegative pair couplings \(J_{uv}\), and nonnegative fields
\(h_u\). Let \(\sigma'\) be an independent copy. Introduce the
agreement and disagreement variables

\[
 t_u=\frac{\sigma_u+\sigma'_u}{2},\qquad
 s_u=\frac{\sigma_u-\sigma'_u}{2},\qquad
 A=\{u:\sigma_u=\sigma'_u\},\quad D=A^c.
 \tag{CT6}
\]

Exactly one of \(t_u,s_u\) is nonzero, with value \(\pm1\).
Conditional on \((A,D)\), the nonzero \(t\)-spins form the
ferromagnetic model on the induced graph \(A\), with couplings
\(2J\) and fields \(2h\). Independently, the nonzero \(s\)-spins
form the zero-field ferromagnetic model on the induced graph
\(D\), with couplings \(2J\). Indeed, the doubled log weight is

\[
 \sum_{\{u,v\}}2J_{uv}(t_ut_v+s_us_v)+2\sum_u h_ut_u.
 \tag{CT7}
\]

All partition probabilities are nonnegative. Their values need
not be computed.

For a monomial \(F=\sigma_S\), write \(S_A=S\cap A\),
\(S_D=S\cap D\), cancelling repeated labels modulo two before
taking these intersections. If \(|S_D|\) is even, then
\(F(\sigma)-F(\sigma')=0\). If it is odd, the difference is
\(2t_{S_A}s_{S_D}\). Also

\[
 \sigma_u\sigma_v-\sigma'_u\sigma'_v
       =2(t_us_v+s_ut_v).
 \tag{CT8}
\]

Use the exact covariance identity
\(\operatorname{Cov}(F,H)=\tfrac12
  \mathbb E[(F-F')(H-H')]\).
For a fixed partition with \(|S_D|\) odd, a pair \(u\in A\),
\(v\in D\) therefore contributes

\[
 2\langle t_{S_A}t_u\rangle_A
   \langle s_{S_D}s_v\rangle_D
 \tag{CT9}
\]

to its conditional expectation. A pair whose endpoints have
the same color contributes zero. Every quantity in CT9 is
nonnegative by the first GKS inequality. This also proves
nonnegativity term by term in the partition, which is stronger
than merely knowing the final covariance is nonnegative.

The only transfer estimate needed within either color is

\[
 \langle \eta_B\eta_u\rangle
       \ge \tanh J\,\langle \eta_B\eta_v\rangle
 \quad\text{when an edge }\{u,v\}\text{ has coupling }J>0.
 \tag{CT10}
\]

To prove it, remove that edge and put \(r=\tanh J\).
With respect to the remaining ferromagnetic model, set
\(U=\langle\eta_B\eta_u\rangle_0\ge0\),
\(V=\langle\eta_B\eta_v\rangle_0\ge0\), and
\(W=\langle\eta_u\eta_v\rangle_0\ge0\).
The two expectations in CT10 are respectively
\((U+rV)/(1+rW)\) and \((V+rU)/(1+rW)\).
Their indicated difference is
\((1-r^2)U/(1+rW)\ge0\). This proof includes collisions of
\(B\) with either endpoint.

Now fix an agreement/disagreement partition. If \(y,z\) have
the same color, the left side of CT2 contributes zero and both
right-side terms have nonnegative contributions. Otherwise
\(x\) has the color of exactly one of \(y,z\). Suppose, for
example, \(x,y\in A\), \(z\in D\). The edge \(\{x,y\}\)
inside the agreement color has coupling at least \(2a\).
Applying CT10 inside that color gives

\[
 \langle t_{S_A}t_y\rangle_A
 \le\coth(2a)\langle t_{S_A}t_x\rangle_A.
 \tag{CT11}
\]

Multiplication by the nonnegative disagreement expectation in
CT9 transfers the \(y,z\) covariance contribution to that of
\(x,z\). The \(x,y\) contribution is zero. If \(x,z\) share
a color, use their internal edge instead; the same argument
works in the zero-field disagreement model. Thus CT2 holds
for every partition before averaging, and hence for the full
model. Additional nonnegative edges, including range-two
edges, stay in the induced color models throughout the proof.

Plus boundary conditions follow by imposing positive fields on
a finite exterior layer and letting them tend to infinity.
All finite-graph inequalities are uniform in those fields.
Terms supported entirely on fixed exterior spins have zero
covariance. This observation will permit exact boundary counting
in Section 3.

For optimality take just the path \(y-x-z\), put coupling \(a\)
on both edges, fix \(\sigma_z=+1\), and take \(F=\sigma_y\).
With \(t=\tanh a\), direct edge variables give

\[
\begin{aligned}
 \operatorname{Cov}(\sigma_y,\sigma_y\sigma_z)&=1-t^4,\\
 \operatorname{Cov}(\sigma_y,\sigma_x\sigma_y)
 =\operatorname{Cov}(\sigma_y,\sigma_x\sigma_z)
     &=t(1-t^2).
\end{aligned}
\qquad
 \frac{1-t^4}{2t(1-t^2)}=\coth(2a).
 \tag{CT12}
\]

Thus no smaller coefficient can hold for all the stated finite
ferromagnetic systems. This is a local optimality statement; it
does not assert that the resulting cubic critical-curve slope
bound is optimal.

## 3. Cubic multiplicities and the nonlinear comparison

In a finite box \(\Lambda\) with plus boundary, retain every
nearest-neighbor or range-two pair with at least one endpoint in
\(\Lambda\). The star formula CT1 must therefore include centers
just outside \(\Lambda\), whenever one of their neighbor pairs
has a nonconstant product. Equivalently one may sum all centers
in the infinite lattice and discard the constant terms.

Each incidence \((x,y)\), \(y\in N(x)\), occurs in exactly five
unordered neighbor pairs at the center \(x\). Each undirected
nearest-neighbor edge has two such incidences. Sum CT2 in the
complete star representation; all purely exterior terms are zero.
For a spin monomial or its nonnegative linear combination this
gives the exact, error-free response bound

\[
\boxed{
 \partial_q\langle F\rangle^+_{\Lambda,a,q}
 \le K_\sharp(a)\,
       \partial_a\langle F\rangle^+_{\Lambda,a,q},
 \qquad K_\sharp(a)=10\coth(2a).}
 \tag{CT13}
\]

For \(F=\sigma_0\), combine it with the unchanged positive
response comparison CF12 on a fixed compact parameter rectangle:

\[
 c_*\partial_a m_\Lambda
    \le\partial_q m_\Lambda
    \le K_\sharp(a)\partial_a m_\Lambda,
 \qquad m_\Lambda=\langle\sigma_0\rangle^+_{\Lambda,a,q}.
 \tag{CT14}
\]

No new lower-response constant is inferred from the two-color
argument.

The characteristic through \((a,q)\), parameterized by
\(0\le s\le q\), is

\[
 A(s)=\frac12\operatorname{arcosh}
           \bigl(e^{20(q-s)}\cosh(2a)\bigr),
 \quad A(q)=a,
 \quad A'(s)=-10\coth(2A(s)).
 \tag{CT15}
\]

Along it, CT13 implies
\(d\langle F\rangle^+_{\Lambda,A(s),s}/ds\le0\).
Consequently

\[
\boxed{
 \langle F\rangle^+_{\Lambda,a,q}
 \le\langle F\rangle^+_{\Lambda,a_{\rm eff},0},
 \qquad
 a_{\rm eff}=\frac12\operatorname{arcosh}
       \bigl(e^{20q}\cosh(2a)\bigr).}
 \tag{CT16}
\]

This finite-observable comparison is exact, with no omitted
boundary response. For local monomials one may then exhaust the
box. The same finite-graph proof works with a fixed nonnegative
field profile, held constant along the characteristic.

To obtain CT4, take \(a\) such that
\(e^{20q}\cosh(2a)<\cosh(2\beta_I)\). The right side of
CT16 for \(F=\sigma_0\) tends to zero in increasing plus boxes,
because \(a_{\rm eff}<\beta_I\). Thus \(a\le a_c(q)\).
Approach equality from below. This proof neither evaluates
magnetization exactly at its critical point nor differentiates
the critical boundary. The displayed lower bound is used only
for small \(q\) such that its arcosh argument exceeds one.

More generally, the same comparison between \(q_1\) and \(q_2\)
shows, locally where the expression is real,

\[
 a_c(q_2)\ge\frac12\operatorname{arcosh}
       \bigl(e^{-20(q_2-q_1)}\cosh(2a_c(q_1))\bigr),
 \qquad 0\le q_1<q_2.
 \tag{CT17}
\]

The upper critical comparison from CF12 remains
\(a_c(q_2)\le a_c(q_1)-c_*(q_2-q_1)\) on the same sufficiently
small compact rectangle. These are bounds on actual critical
secants, obtained after the finite-volume inequalities.

## 4. Complete soft-action consequence and the unresolved tangent

Adopt the error-accounted reduction CF8 at its established scope:

\[
 \beta_c(1/\tau)-\beta_I
 =\frac{3\beta_I}{8}\tau
   +a_c\!\left(\frac{\beta_I^2\tau}{8}\right)-\beta_I
   +O(\tau^2).
 \tag{CT18}
\]

It uses the full first-order pair action and the complete
remaining even interaction with connected-support norm
\(O(\tau^2)\). There is no additional truncation in the present
note. Taylor expansion of the explicitly smooth right side of
CT4 gives

\[
 a_c(q)\ge\beta_I-10\coth(2\beta_I)q-Cq^2.
 \tag{CT19}
\]

Together with \(a_c(q)\le\beta_I-c_*q\), this proves CT5.
Relative to the previous CF2 lower endpoint, the new limiting
lower endpoint increases by the strictly positive amount

\[
 \frac{\beta_I^2}{8}
     \{5(1+\coth\beta_I)-10\coth(2\beta_I)\}
 =\frac{5\beta_I^2}{8}(1-\tanh\beta_I).
 \tag{CT20}
\]

The exact missing scalar remains

\[
 r(q)=\frac{\beta_I-a_c(q)}q,
 \qquad
 c_*\le r(q)\le10\coth(2\beta_I)+O(q).
 \tag{CT21}
\]

Existence of \(\lim_{q\downarrow0}r(q)\) is still equivalent
to existence of the actual first hardening coefficient, by
CF19--CF20. The finite magnetization-level construction
CF22--CF28 remains valid with \(K_\sharp\) replacing its former
upper constant. In particular its necessary and sufficient
criterion still has the limit order

\[
 \lim_{q\downarrow0}\lim_{\epsilon\downarrow0}\lim_{L\to\infty}
   \frac1q\int_0^q
       \frac{\operatorname{Cov}^+_{L,\alpha_{L,\epsilon}(s),s}
                    (\sigma_0,P_2)}
            {\operatorname{Cov}^+_{L,\alpha_{L,\epsilon}(s),s}
                    (\sigma_0,E_1)}\,ds.
 \tag{CT22}
\]

Neither CT17 nor the local equality example CT12 determines that
average. A bound for a response ratio only at \(q=0\) also cannot
replace CT22 without uniform control on the small \(q\)-interval
and along its specified finite calibrations. The original pure-power,
non-Gaussian conformal-limit proposition remains open.

## 5. A separate endpoint variance tangent with an explicit lower response

There is a stronger explicit lower comparison for finite magnetic
variance responses **at \(q=0\)**. It uses source contacts and is
not a replacement for the uniform positive response in CT14.

For this section alone, take a finite free graph
\(H=\Lambda_L\subset\mathbb Z^3\). Its nearest-neighbor action
contains only edges with both endpoints in \(H\). Define the
range-two action by interior stars:

\[
 E_{1,H}=\sum_{\{x,y\}\subset H:\,x\sim y}\sigma_x\sigma_y,
 \qquad
 P_{2,H}=\sum_{x\in H}
       \sum_{\{y,z\}\subset N(x)\cap H}\sigma_y\sigma_z.
 \tag{CT23}
\]

This convention keeps every path used below inside the finite
graph. It differs near the boundary from simply restricting every
infinite-lattice range-two pair. Both exhaust the same bulk pair
interaction, but no boundary equivalence is needed in the proof.
In particular, these finite free variances are not the finite
plus-boundary magnetization levels used in CT22.

For a nonnegative finite source \(w\), supported in \(H\), put

\[
 V_H(w;a,q)=\left\langle
                 \Bigl(\sum_{z\in H}w_z\sigma_z\Bigr)^2
               \right\rangle^{{\rm free}}_{H,a,q},
 \quad
 \Gamma_H(w;a)=\left.\frac{\partial_aV_H}{V_H}\right|_{q=0},
 \quad
 \mathcal R_H(w;a)=
        \left.\frac{\partial_qV_H}{\partial_aV_H}\right|_{q=0}.
 \tag{CT24}
\]

The mean of the magnetic sum is zero. With at least two distinct
positive source weights, \(\partial_a V_H>0\) once the graph
connects them, so the displayed ratio is well defined.

Adopt the finite-current root-deletion inequality CG20--CG21 of
session 9. With
\(K_H(x,y;z,w)=\operatorname{Cov}_H
      (\sigma_x\sigma_y,\sigma_z\sigma_w)\) and
\(t=\tanh a\), it says

\[
 K_H(x,y;z,w)
 \le t\sum_{u\in N(x)\cap H}K_H(u,y;z,w),
 \qquad x\notin\{z,w\},\quad q=0.
 \tag{CT25}
\]

The original finite parity-deletion proof sums the incident
edges present in the finite graph. Thus the same statement holds
at its free boundary with precisely \(N(x)\cap H\). It requires
that no source be located at the deleted root; that exclusion is
retained here. All current normalizations are those in CG20, and
all couplings on the present edges equal \(a\).

For the excluded source contact \(x=z\), one has

\[
 0\le K_H(z,y;z,w)
   =G_H(y,w)-G_H(z,y)G_H(z,w)
   \le t^{-1}G_H(z,w),\qquad y\sim z.
 \tag{CT26}
\]

The last inequality is CT10 on the edge \(z,y\) with coupling
\(a\), not \(2a\). The analogous bound holds when \(x=w\).
There are at most twelve oriented nearest-neighbor edges whose
root is one of the two magnetic labels. Coincident magnetic
labels give zero covariance and satisfy the same upper bound.

Sum CT25 over all oriented nearest-neighbor pairs \((x,y)\),
use CT26 for the excluded roots, and enlarge the nonnegative
right-side sum to all roots. Each term in the interior-star
action is counted exactly twice. Terms with \(u=y\) are zero.
For every magnetic pair \(z,w\) this yields

\[
 2\partial_a G_H(z,w)
 \le 2t\,\partial_qG_H(z,w)+12t^{-1}G_H(z,w),
 \qquad q=0.
 \tag{CT27}
\]

Multiply by \(w_zw_w\ge0\) and sum. The degree of a vertex in
the free finite graph is at most six, so the upper comparison
from CT13 remains valid for its interior stars. We obtain the
fully explicit two-sided endpoint estimate

\[
\boxed{
 \coth a-\frac{6\coth^2 a}{\Gamma_H(w;a)}
 \le\mathcal R_H(w;a)
 \le10\coth(2a),}
\qquad
 \partial_qV_H\ge\coth a\,\partial_aV_H-6\coth^2a\,V_H.
 \tag{CT28}
\]

The additive term is a paid magnetic-source contact. Dropping
it before proving that \(\Gamma_H\) diverges would not be valid.
The proof of CT25 at \(q>0\) would include additional incident
range-two edges, so CT28 is asserted only at \(q=0\).

### 5.1 Nonsummable critical IIC contacts make the thermal response diverge

Choose a fixed \(f\in C_c^\infty(\mathbb R^3)\), \(f\ge0\),
which is bounded below by a positive constant on a ball about
the origin. Put \(w_{R,z}=f(z/R)\), and take \(L\) large enough
to contain its finite support. At the original critical point,

\[
\boxed{
 \lim_{R\to\infty}\ \liminf_{L\to\infty}
   \Gamma_{\Lambda_L}(w_R;\beta_I)=+\infty.}
 \tag{CT29}
\]

Here the inner liminf is allowed to be infinite for an individual
fixed \(R\). No finite infinite-volume thermal derivative is
postulated. The proof uses the finite derivative before either
limit.

Write \(G(d)\) for the original critical free correlation and
\(c_{e_i}(u)\) for the fixed-local contact density in session 9.
The two adopted original-model statements are CG1 and CG4:

\[
\begin{gathered}
 \sum_{u\in\mathbb Z^3}c_{e_i}(u)=\infty,\qquad
 c_{e_i}(u)\ge0,\\
 \frac{\operatorname{Cov}_\mu
          (\sigma_u\sigma_{u+e_i},\sigma_0\sigma_d)}{G(d)}
       \longrightarrow c_{e_i}(-u)
       \quad (|d|\to\infty),
 \quad u\text{ fixed}.
\end{gathered}
 \tag{CT30}
\]

The second limit is uniform in the direction of \(d\). The
translation and fixed-shift correlation ratio needed in this
form are already included in CG4/CG9. The nonsummability input
is proved there by comparing the original finite-cluster FK law
with its infinite root IIC under a monotone coupling. Neither a
magnetic exponent nor the convergence of the extensive energy
score is among its hypotheses.

Let \(V_R=\mu(\sum_z f(z/R)\sigma_z)^2\). Critical
susceptibility diverges, an unchanged original-model input used
in TP22. Consequently, for fixed \(D<\infty\),

\[
 V_R\ge c_fR^3\chi(c_fR),\qquad
 \frac{\sum_{|z-w|\le D}f(z/R)f(w/R)G(w-z)}{V_R}
 \le\frac{C_f\chi(D)}{\chi(c_fR)}\longrightarrow0,
 \quad
 \chi(s)=\sum_{|d|\le s}G(d).
 \tag{CT31}
\]

For the first inequality, restrict one label to a smaller ball
where \(f\) is positive and its displacement to a still smaller
ball. For the second, bound \(f\) above and count its
\(O_f(R^3)\) possible lattice positions. Thus the normalized
magnetic pair mass escapes every fixed separation.

Fix a finite set of energy edges
\(\mathcal B_K=\{\{u,u+e_i\}:|u|_\infty\le K,\,i=1,2,3\}\),
and let
\(S_K=\sum_{|u|_\infty\le K,i}c_{e_i}(-u)\).
By CT30, for every \(\eta>0\), all sufficiently large \(|d|\)
satisfy

\[
 \sum_{e\in\mathcal B_K}
    \operatorname{Cov}_\mu(\sigma_e,\sigma_0\sigma_d)
       \ge (S_K-\eta)G(d).
 \tag{CT32}
\]

For each magnetic pair \(z,w\), retain in its thermal response
only the translated energy edges \(z+\mathcal B_K\). Every
discarded term is nonnegative. At fixed \(R,K\), this is a
finite set of spin correlations and energies; hence it is the
limit of the corresponding finite-free quantities as
\(L\to\infty\). The denominator tends to \(V_R\). Apply CT32
when \(|w-z|\) exceeds its fixed threshold and then use CT31.
It follows that
\(\liminf_{R\to\infty}\liminf_{L\to\infty}\Gamma_{\Lambda_L}
  \ge S_K-\eta\).
Finally send \(K\to\infty\) and use CT30. This proves CT29
without moving a limit through an infinite, unsigned thermal
score, and without needing a rate for IIC contact growth.

### 5.2 The resulting finite variance-calibration slope bracket

Combining CT28 and CT29 gives

\[
\boxed{
 \liminf_{R\to\infty}\liminf_{L\to\infty}
      \mathcal R_{\Lambda_L}(w_R;\beta_I)\ge\coth\beta_I,
 \qquad
 \mathcal R_{\Lambda_L}(w_R;\beta_I)
                   \le10\coth(2\beta_I).}
 \tag{CT33}
\]

For each finite \(L,R\), calibrate the first-order pair family
by holding this finite variance fixed. The implicit equation is

\[
 V_{\Lambda_L}\!\left(
   w_R;\,b_{L,R}(\tau)(1-3\tau/8),\,
          b_{L,R}(\tau)^2\tau/8\right)
       =V_{\Lambda_L}(w_R;\beta_I,0),
 \quad b_{L,R}(0)=\beta_I,
\]
\[
 b'_{L,R}(0)
       =\frac{3\beta_I}{8}
        -\frac{\beta_I^2}{8}\,
              \mathcal R_{\Lambda_L}(w_R;\beta_I).
 \tag{CT34}
\]

Its local existence follows from \(\partial_aV>0\); the
derivative is computed before any limit. It obeys

\[
\boxed{
 b'_{L,R}(0)\ge
       \frac{3\beta_I}{8}
         -\frac{10\beta_I^2}{8}\coth(2\beta_I),
 \qquad
 \limsup_{R\to\infty}\limsup_{L\to\infty}b'_{L,R}(0)
       \le\frac{3\beta_I}{8}
         -\frac{\beta_I^2}{8}\coth\beta_I.}
 \tag{CT35}
\]

These are endpoint **finite variance-calibration slopes**. They
are not limits of critical secants, and the stronger explicit
upper endpoint in CT35 is not substituted for the upper endpoint
of CT5. No argument here identifies \(b_{L,R}(\tau)\) with the
critical threshold when the thermodynamic, source-scale, and
\(\tau\downarrow0\) limits are taken in a different order.
Nor is the \(q=0\) root-deletion bound uniform in the perturbed
critical family. Closing one of these uniformity and calibration
gaps would be additional work, not a consequence of CT29.

## 6. Sources and scope

- Own [critical-curve-first-shift.md](critical-curve-first-shift.md),
  starting blob `5ec040430276568ab60141a66ee8921ec9485ebf`:
  CF4--CF9 supply the pair convention and complete soft-to-pair
  reduction; CF12 supplies only the stated uniform positive
  Aizenman--Grimmett response; CF22--CF28 supply the unchanged
  finite magnetization-level construction and limit order.
- Own [weak-even-fk-comparison.md](weak-even-fk-comparison.md),
  starting blob `652da7e23c8885e821b6d099c050790f13cb8f11`,
  WE30--WE35: the complete effective-action error already adopted
  through CT18. It is not independently re-audited here.
- Session 9,
  [current-contact-growth.md](../../critical-3d-ising-conformal-limit-phase-2-session-9/work/current-contact-growth.md),
  blob `f7b9185e27a049d91aee4dfe47c1e1471399a2ce`:
  CG20--CG21 supply only the source-excluding finite-current
  root-deletion inequality used in CT25; CG1 and CG4/CG9 supply
  the nonnegative nonsummable critical contact density and its
  all-direction fixed-local limit used in CT30. That complete
  note was read at this unchanged blob. No global two-current
  IIC avoidance limit is needed here.
- Own [thermal-pressure-window.md](thermal-pressure-window.md),
  TP22 and its stated critical-free-state input: original critical
  susceptibility divergence, used only for the elementary source
  pair escape CT31. The stronger spatial bounds used elsewhere
  in the unit are unnecessary for this step.

The new estimates CT2--CT20 follow from the explicit two-copy,
edge-removal, multiplicity, and characteristic calculations given
above. They use only finite-volume GKS signs in addition to the
precisely cited unchanged inputs. In particular, no theorem about
differentiability of an Ising critical surface is imported or
asserted. CT25 adopts the named original-current comparison;
CT26--CT35 give the new explicit source-contact accounting,
thermal response divergence, and endpoint variance-calibration
consequences. All such endpoint consequences retain their
distinct limit order.

## Fifteenth-batch continuation: the actual critical secant is now paid

[Critical susceptibility characteristics](critical-susceptibility-characteristics.md)
extends root deletion to positive range-two coupling, pays the added
finite-range responses with constants uniform as \(q\downarrow0\), and
integrates a finite correlation inequality. A susceptibility contradiction
then gives \(a_c(q)\le\beta_I-\coth(\beta_I)q+O(q^2)\) for the actual
critical threshold. Thus the explicit upper endpoint formerly restricted
to CT35's finite variance slopes also bounds actual hardening secants,
by this new proof. No interchange of those calibration derivatives is
used. Convergence of the secants remains unproved.
