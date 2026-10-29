# Boundary penetration and uniqueness of the good-chart nonlinear kernel

Date: 2026-10-28 (America/Los_Angeles). Forward continuation from
main 9d328408537c028a3687382f527a8eb20de97dbd, after the published
bf302bbe batch. The complete unit ENTRY and root instructions were
reread. This is a new author derivation, not an independent review
of the inherited ordinary-pair estimate.

## 1. Conclusion

The BPG/BNK positive insertion model has a unique hidden-spin DLR
kernel, at every fixed retained record, under the BPG activity
condition and one additional protected-path smallness condition.
All arbitrary raw boundary conditions in growing ownership boxes
converge uniformly on complete finite spin outputs to the BNK
canonical kernel.

The earlier factor-exhaustion argument did not by itself control
boundary-attached insertion components. Here those components are
kept exactly, together with their raw separator values. Their
penetration into the protected interior is bounded by the original
joint rare-event chart, applied to active paths. Conditioning on
their complete marked family then leaves ordinary raw pins, and
the BPG column coupling controls every remaining insertion shape.

The estimate does not carry a boundary-area prefactor. It is a
uniform complete-target boundary-mixing result in ownership boxes.
It is not a disagreement-set strong spatial mixing theorem on
arbitrary perforated domains. The strong retained interior law
remains unchanged and is not asserted to be unique or contracting.

## 2. Fixed model and explicit condition

Retain the original open-cell interiors tau and their exact strong
marginal. Conditional on tau, the ordinary separator pair kernel
is K^tau, on the separator of period m=n+1. Keep the original
zero-source flags b_x and the original local retained-good set
G(tau). The coefficient field is fixed and satisfies
\[
 0\le z_x\le Z_*\mathbf1_{\{x\in G(\tau)\}},
 \qquad U=\log(1+Z_*),\qquad 0<Z_*<\infty.
 \tag{BBP1}
\]
The zero-fugacity case is just the inherited ordinary pair kernel.
The flags and coefficients are not redefined at a new boundary.

Use the BPG/BNK notation
\[
 \begin{gathered}
 \Delta=6,\quad\chi=105,\quad\rho=2895/2956,\quad
 \epsilon=432\beta_c^2\chi n^2\rho^{m-2},\\
 t=Z_*Qe^{2\epsilon},\qquad
 A_1(q)=\frac{q}{(1-676q)^2},\qquad
 \theta_a=\rho e^{a/m},\\
 H_a=24\beta_c^2\Delta^2(8)\chi n^2
       e^{a(1+2/m)}
       \frac{\theta_a^{m-2}}{1-\theta_a},\qquad
 \kappa_a=2(27+H_a)A_1(te^a).
 \end{gathered}
 \tag{BBP2}
\]
Assume
\[
 a>0,\qquad \theta_a<1,\qquad te^a<1/676,\qquad\kappa_a<1.
 \tag{BBP3}
\]
These are exactly the existing activity-weighted column conditions,
with no insertion-size cutoff.

Let delta and eta_r be the original posterior-chart threshold and
buffer error. BIS11 supplies the protected positive-weight parameter
\[
 Q_U=\left[\delta
       e^{3\epsilon+\eta_r+27U}\right]^{1/8},
 \qquad
 q_\partial=\frac{Z_*}{1+Z_*}\min\{1,Q_U\}.
 \tag{BBP4}
\]
The additional condition is
\[
 \boxed{\gamma:=26q_\partial<1.}
 \tag{BBP5}
\]
Only the protected interior will be assigned this joint bound.
Boundary-adjacent flags can have arbitrary probabilities.

At any fixed finite Z_*, the logarithmic-threshold schedule of BPG
makes t and Q_U tend to zero as n grows. Thus BBP3 and BBP5 hold
eventually with fixed positive spatial rates. This is an order-one
amplitude result, distinct from BAG's rarity-free small-amplitude
criterion.

## 3. An ownership box and its finite boundary cylinder

Let S_y be the separator sites in the ownership cube
my+[0,m-1]^3, and U_D their union over a coarse set D. Its cardinality
per cell is
\[
 w_n=|S_y|=m^3-(m-1)^3=3n^2+3n+1\le6n^2.
 \tag{BBP6}
\]
For R>=4, put
\[
 \begin{split}
 \Omega_R&=U_{N_R(0)},\\
 \Lambda_R&=\{x:\Gamma_x\cap\Omega_R\ne\varnothing\},\\
 P_R&=U_{N_{R+2}(0)\setminus N_R(0)},\\
 A_R&=N_{R-3}(0),\qquad
 B_R=\Lambda_R\setminus A_R,\qquad
 E_R=N_{R+2}(0)\setminus N_R(0).
 \end{split}
 \tag{BBP7}
\]
Here A_R is a protected cell region, B_R is a deliberately enlarged
unsafe factor collar, and E_R is the ownership set of the external
raw pins. All distances and neighborhoods on cells use the
ell-infinity metric.

The face boxes Gamma_x subset mx+[0,m]^3 imply
\[
 N_{R-1}(0)\subset\Lambda_R\subset N_{R+1}(0),\qquad
 \Gamma_{\Lambda_R}\subset\Omega_R\cup P_R,\qquad
 \operatorname{dist}_1(\Gamma_{A_R},P_R)\ge m.
 \tag{BBP8}
\]
The conservative three-cell protected collar is more than needed.
Its purpose is to make all subsequent raw separations unambiguous.
The external set P_R contains every ordinary separator neighbor of
Omega_R and every exterior raw value entering a crossing nonlinear
factor.

For arbitrary exterior raw spins xi, the nonlinear conditional
measure in Omega_R is
\[
 K_{R,z}^{\tau,\xi}(dS_{\Omega_R})
 \ \propto\
 K_{\Omega_R}^{\tau,\xi}(dS_{\Omega_R})
       \prod_{x\in\Lambda_R}(1+z_xb_x(S_{\Omega_R}\xi)).
 \tag{BBP9}
\]
No crossing factor is omitted. It can equivalently be obtained by
conditioning the original infinite ordinary kernel on the finite
cylinder S_{P_R}=xi_{P_R}, applying this same positive product, and
then projecting to Omega_R. The ordinary pair Markov property
justifies that representation. The finite cylinder has positive
probability for every assignment xi.

## 4. Protected joint rarity at every raw boundary

For a finite I subset A_R, split the positive product in BBP9 into
factors centered in N_1(I) and all other factors. The first group
has total log amplitude at most 27U|I|. The second group's full raw
support, together with P_R, is at least m from Gamma_I.

Apply BIS's near/far proof in the original K^tau, taking the remote
weight to include the boundary cylinder indicator. Its probability
is never placed in a separate denominator estimate. The one-parity
comparison and largest-parity-class step give
\[
 K_{R,z}^{\tau,\xi}(b_I)
 \le \min\{1,Q_U\}^{|I|}
 \quad\hbox{if }I\subset A_R\cap G(\tau).
 \tag{BBP10}
\]
The insertion factors in the near/far proof may include all boundary
factors. They need not themselves lie in the protected region; only
the target supports use BBP8. In particular this estimate is uniform
in the arbitrary exterior xi.

Use the exact auxiliary activation lift of the positive product.
Conditioned on the full raw spin configuration, its bits eta_x are
independent with
\[
 \Pr(\eta_x=1\mid S)=\frac{z_x}{1+z_x}b_x(S).
 \tag{BBP11}
\]
Hence every finite protected cell set has the joint bound
\[
 \boxed{\Pr^\xi(\eta_x=1\ \hbox{for every }x\in I)
                 \le q_\partial^{|I|},\qquad I\subset A_R.}
 \tag{BBP12}
\]
If any cell in I has zero coefficient, the left side is zero.
Otherwise all target cells are in the fixed G(tau), so BBP10 applies.
No stochastic domination or independence of the activation bits
after integrating S is inferred.

## 5. Boundary-attached components cannot penetrate deeply

Decompose the active cell subset into its 26-connected insertion
components. Let L be the union of all components meeting B_R.
It is the entire boundary-attached insertion set, not a selected
subset of components. For every cell z in Lambda_R,
\[
 \boxed{\Pr^\xi(z\in L)\le
                    \gamma^{d_\infty(z,B_R)}.}
 \tag{BBP13}
\]
At a cell of B_R the right side is one. If d=d(z,B_R)>=1 and
z belongs to a boundary-attached component, there is a simple active
path from z to B_R. Its first d vertices are protected. There are
at most 26^{d-1} possible such path prefixes, each with probability
at most q_partial^d by BBP12. Thus the probability is at most
q_partial gamma^{d-1}<=gamma^d. This counts paths from the target
cell and introduces no boundary-area factor.

For a finite raw target F let
\[
 v_F(y)=\sum_{i\in F}e^{-a\|y-o(i)\|_\infty},\qquad
 m_{v_F}(D)=\sum_{y\in D}v_F(y),\qquad
 \mathcal V(c)=\sum_{y\in\mathbb Z^3}e^{-c\|y\|_\infty}.
 \tag{BBP14}
\]
Here o(i) is its ownership cell. Fix any
\[
 0<s<\min\{a,-\log\gamma\}.
 \tag{BBP15}
\]
For a target cell x, the triangle inequality gives
d(x,B_R)<=||x-z||+d(z,B_R). Therefore
\[
 \begin{split}
 \mathbb E^\xi m_{v_F}(L)
 &\le\sum_{i\in F}\sum_z
           e^{-a\|z-o(i)\|_\infty}\gamma^{d(z,B_R)}\\
 &\le\mathcal V(a-s)
           \sum_{i\in F}e^{-s d(o(i),B_R)}.
 \end{split}
 \tag{BBP16}
\]
The bound is uniform in R and xi. The boundary may be arbitrarily
large. It is its possible penetration toward the target that is paid.

## 6. Conditioning the whole boundary-attached marked family

Augment BBP9 further by the complete raw value on every occupied
insertion core, as in BPG6. Condition jointly on the entire family
of boundary-attached shapes, denoted script L, and all its raw
values. The values outside Omega_R agree with xi automatically.
Every realized mark has positive probability in the original
ordinary kernel.

The conditional law of all remaining shape coordinates is exact:

* every coordinate in script L is fixed to its realized occupied
  raw value;
* every other shape meeting B_R is forced vacant;
* all remaining candidate shapes lie in A_R and must be compatible
  with the fixed family;
* their complete conditional subweights are those of the ordinary
  kernel K^tau with P_R and the other occupied raw cores pinned.

This conditioning does not say that uninserted bad flags are absent.
It has kept the original positive activation expansion intact.

Compare this conditional marked law with the canonical finite-factor
marked law from K^tau with the same factor set Lambda_R and the same
coefficients, but without the external cylinder pins. The latter is
the BPG reference law. Its conditional kernels are defined on every
outside configuration occurring in the conditional target law:
compatibility is unchanged, zero-activity occupied states are
omitted, and every finite supported raw assignment has positive
ordinary pair probability.

At a same outside configuration, the discrepancy at a shape D has
the following upper bounds:
\[
 b_D\le
 \begin{cases}
  1,&D\in\mathcal L,\\
  t^{|D|},&D\notin\mathcal L,\ D\cap B_R\ne\varnothing,\\
  t^{|D|}\min\{1,K(\Gamma_D,P_R)\},
       &D\subset A_R.
 \end{cases}
 \tag{BBP17}
\]
The first is trivial and is paid later by actual boundary penetration.
In the second case the target coordinate is forced vacant, while the
reference occupied mass is at most t^{|D|}.

For the third case, either both kernels are forced vacant by a common
incompatible occupied core or D is separated by at least m from every
other occupied raw support and from P_R. Applying ML directly in
K^tau gives the same bound t^{|D|} on both occupied submeasures.
The raw four-weight comparison controls their ratio by
K(Gamma_D,P_R). BPG's geometric interpolation and common-vacancy
argument then give the displayed bound. This is an ordinary raw-pin
calculation, not a statement about a hard-label posterior.

There is no additional discrepancy for shapes incompatible with
script L. Their reference conditional kernel is already forced
vacant when the common outside configuration contains those fixed
occupied coordinates. The BPG compatible path takes care of changes
between the two outside configurations in the full coupling.

## 7. Summing the boundary forcing

The root count BPG19 gives
\[
 \sum_{D:D\cap B_R\ne\varnothing}m_v(D)t^{|D|}
       \le e^{-a}A_1(te^a)\sum_{y\in B_R}v(y).
 \tag{BBP18}
\]
The raw-pin contribution in BBP17 obeys
\[
 \sum_{D\subset A_R}
          m_v(D)t^{|D|}K(\Gamma_D,P_R)
       \le H_a A_1(te^a)\sum_{y\in E_R}v(y).
 \tag{BBP19}
\]
To verify this adaptation of BPG22, assign an outgoing edge of P_R
to its ownership cell y. Such a cell contains w_n<=6n^2 pins and
has at most Delta w_n outgoing edges. The face-versus-ownership-box
geometry obeys the same bound used there,
||z-y||<=2+2/m+d_Sigma(u,v)/m. The endpoint multiplicity on the
target faces is at most Delta times eight. The protected separation
ensures every contributing endpoint distance is at least m-2.
Thus precisely the larger constant H_a in BBP2 suffices.
P_R need not itself be a connected core or a union of face supports.

Let X and Y denote the reference and conditional-target complete
marked families. The BPG weighted column coupling now gives, for
each realized boundary family and its raw values,
\[
 \begin{split}
 \sum_Dm_v(D)\Pr(X_D\ne Y_D)
 \le\frac1{1-\kappa_a}\bigg[
       m_v(L)+A_1(te^a)\bigg(
       e^{-a}\sum_{y\in B_R}v(y)
              +H_a\sum_{y\in E_R}v(y)\bigg)\bigg].
 \end{split}
 \tag{BBP20}
\]
Here m_v(L) is the sum over its disjoint occupied shapes, equal to
the sum over their cell union. Averaging conditional couplings
against the actual boundary-law distribution of script L and its
marks keeps the first marginal equal to the fixed canonical
reference law. Thus BBP16 can be used on the right side.

Set R_F=max_{i in F}||o(i)||_infinity and
\[
 d=R-R_F-3\ge1.
 \tag{BBP21}
\]
The distance from every target ownership cell to either B_R or E_R
is at least d. For any set B at such a distance,
sum_{y in B}exp(-a||y-o(i)||)<=V(a-s)exp(-sd).
Equations BBP16--BBP20 therefore imply
\[
 \boxed{
 \sum_Dm_{v_F}(D)\Pr(X_D\ne Y_D)
 \le
 \frac{|F|\mathcal V(a-s)}{1-\kappa_a}
 \left[1+(e^{-a}+H_a)A_1(te^a)\right]e^{-sd}.
 }
 \tag{BBP22}
\]
The target marginal in this coupling is the full boundary-law
marked family, including its fixed-then-averaged boundary components.
No boundary-area factor or maximum component size is present.

## 8. Transfer to the complete raw-spin output

Let the ordinary raw-pin influence be the BNK majorant
\[
 \mathsf J(i,j)=\mathbf1_{\{i=j\}}
       +\beta_c\sum_{k\sim j}R(i,k),\qquad
 J_0=1+\beta_c\Delta\chi,\qquad
 C_{\rm spin,a}=J_0e^{a+|\log\rho|}.
 \tag{BBP23}
\]
The reference decoder conditional on X is the original ordinary
kernel with its occupied raw values pinned. The target decoder
conditional on Y additionally pins P_R to xi.

First change X into Y by removing noncommon pins and then adding
their target values. BNK11 bounds its complete F-marginal TV cost
by 2 C_spin,a times the marked discrepancy in BBP22. Next add the
pins P_R. They agree with any values of Y already on those sites.
Every intermediate law is still an ordinary pair kernel, and its
additional cost is at most
\[
 \sum_{i\in F}\sum_{j\in P_R}\mathsf J(i,j)
       \le\beta_c\Delta\chi\,|F|\,\rho^{md}.
 \tag{BBP24}
\]
The ownership boxes give raw distance at least md+1 from F to P_R;
the last inequality is the ordinary pin-influence tail BNK9.

Consequently, if K_{Lambda_R,z}^tau is the canonical finite-factor
kernel without exterior raw pins,
\[
 \boxed{
 \|K_{R,z}^{\tau,\xi}|_F-K_{\Lambda_R,z}^\tau|_F\|_{\rm TV}
 \le |F|\left[C_\partial e^{-sd}
                   +\beta_c\Delta\chi\,\rho^{md}\right],
 }
 \tag{BBP25}
\]
where
\[
 C_\partial=
 \frac{2C_{\rm spin,a}\mathcal V(a-s)}{1-\kappa_a}
       \left[1+(e^{-a}+H_a)A_1(te^a)\right].
 \tag{BBP26}
\]
The bound may be capped by one. It is uniform over the arbitrary
raw boundary xi, the complete retained record tau, and all allowed
coefficient patterns with the stated common constants.

The added boundary pins may overlap a noncommon mark of X. The
specified order, X to Y first and exterior pins afterwards, is why
no inconsistent pin assignment occurs in this comparison.

## 9. The canonical state is the unique DLR state

Recall the BNK canonical infinite kernel K_z^tau and its factor
localization tail
\[
 \mathcal Q_d=
 \frac{B_\infty\mathcal T_a(\lfloor d/2\rfloor)
       +\mathcal V(a)T_{\lfloor d/2\rfloor}}{1-\kappa_a},
 \quad
 B_\infty=\frac{t}{1-676t},\quad
 T_j=B_\infty(676t)^j.
 \tag{BBP27}
\]
The factor set Lambda_R contains the d-neighborhood of o(F).
Restrict the canonical infinite law and the finite-factor law to
that common neighborhood and apply BNK12 and BNK15. This gives
\[
 \|K_{\Lambda_R,z}^\tau|_F-K_z^\tau|_F\|_{\rm TV}
                  \le4C_{\rm spin,a}|F|\mathcal Q_d.
 \tag{BBP28}
\]
Combining the two comparisons proves
\[
 \boxed{
 \sup_\xi\|K_{R,z}^{\tau,\xi}|_F-K_z^\tau|_F\|_{\rm TV}
 \le |F|\left[
       C_\partial e^{-sd}
       +\beta_c\Delta\chi\,\rho^{md}
       +4C_{\rm spin,a}\mathcal Q_d\right].
 }
 \tag{BBP29}
\]
This tends to zero exponentially, up to the explicit polynomial
shell factor in Q_d. In particular two arbitrary raw boundary
conditions differ on F by at most twice the same bound.

For completeness, let mu be any DLR state of this fixed-tau
nonlinear finite-range specification. Its conditional law inside
Omega_R, given the exterior, is exactly BBP9, including crossing
factors. Hence its F marginal is a mixture of those finite-boundary
marginals. The uniform bound BBP29 yields
||mu|_F-K_z^tau|_F||_TV no greater than its right side. Let R tend
to infinity. Every finite marginal agrees with the canonical state.
Therefore
\[
 \boxed{\text{The nonlinear hidden-spin DLR state at fixed tau
 is unique under BBP3 and BBP5.}}
 \tag{BBP30}
\]
The proof upgrades factor-exhaustion canonicity using an actual
boundary-penetration estimate. It does not infer uniqueness just
from one construction or from the pressure action.

## 10. Uniformity, source scope, and the remaining critical issue

All estimates are conditional on one retained interior record and
uniform in that record. They can be integrated against any one
common retained probability law. A separately changed retained
distribution still requires its own comparison.

The constants are independent of R, its raw boundary assignment,
and the total number of positive factors. The protected event bound
uses the full nonlinear positive law before conditioning on the
boundary-attached marked family. Its rarity is averaged only after
the deterministic conditional coupling. No joint rare-event bound
is asserted after the raw marks of that family have been fixed.

The fixed-amplitude conclusion includes a growing-cell schedule:
for K_n=kappa log n+O(1) and a fixed finite U, Q_U and t both tend
to zero, while H_a=O_a(n^2 rho^n). Thus one may choose fixed a>0,
fixed s in (0,a), and a uniform contraction gap for sufficiently
large n. The depth required in BBP29 then grows logarithmically
with a prescribed inverse error and target cardinality. On a
logarithmic physical cell mesh this remains a shrinking physical
collar.

A magnetic or other new hidden source must provide its own version
of BBP10. The arbitrary-field scope of the ordinary pair envelope
does not by itself preserve the original rare chart. No such
source extension is implicit here.

The theorem controls complete finite outputs at distance from the
entire boundary of growing ownership boxes. It does not yet give
a bound solely in terms of the changed subset of an irregular
boundary, nor a new critical-scale contraction of the strong
retained law. The original non-Gaussian full-mesh conformal-limit
proposition remains open.

## Derivation source

* [balaban-insertion-stability.md](balaban-insertion-stability.md),
  BIS6--BIS11: complete near/far comparison, including a remote
  nonnegative selection and the protected joint parameter.
* [balaban-core-propagation.md](balaban-core-propagation.md),
  BPG9--BPG25: raw-marked conditional activity, compatible
  coordinate comparison, spatial column norm and finite coupling.
* [balaban-nonlinear-kernel.md](balaban-nonlinear-kernel.md),
  BNK8--BNK15: ordinary raw-pin decoder influence, complete spin
  transfer, and the canonical positive-factor kernel.
* [balaban-core-localization.md](balaban-core-localization.md),
  BCL2--BCL5: ownership and face-support geometry.

The arbitrary-boundary embedding, protected activation path bound,
conditioning of the full boundary-attached family, summed boundary
forcing, and uniqueness deduction are derived here. No new
correlation theorem is applied directly to the nonlinear posterior.
