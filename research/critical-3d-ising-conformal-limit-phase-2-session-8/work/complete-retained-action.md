# A complete retained-action expansion after parity elimination

Date: 2026-10-28 (America/Los_Angeles). Fourth session-8 exploration
batch, starting from main
25ae21286e9a5065ea943f6226ae63ccbe300daf.
The complete unit ENTRY.md and root guide were reread. This is an
author derivation, not an independent review or a literature-priority
claim.

## 1. Result and its role

The preceding [conditional neighborhood][CT] controls the exact
hidden kernels of small complete perturbations. The [physical score
note][PS] identifies the leading retained hardening score. Here those
two statements are joined at the level of the **complete retained
action**, with an explicit quadratic remainder in an interaction
norm.

For the actual hardening sign action at its critical temperature,
one obtains, up to a configuration-independent scalar,
\[
 \boxed{
 V_g^{\rm ret}-V_I^{\rm ret}
 =
 \left(\beta_g-\beta_I-\frac{3\beta_I}{8g}\right)T_R
 +\frac{\beta_I^2}{16g}Q_R+\mathcal E_g,
 \qquad
 \|\mathcal E_g\|_{\kappa/14}\le C_\kappa g^{-2}.
 }
 \tag{RA1}
\]
The complete local functions \(T_R,Q_R\) are the earlier PS22--PS23
expressions and are recalled in §5. No term is discarded from the
action. The remainder is bounded per site in a specified complete
interaction representation, not by its total finite-volume
oscillation.

Session 5 already constructs complete retained interactions and
Lipschitz localization around product hidden references; see
[strong-core decimation][SC] and [local-core absorption][LA].
The increment here is a uniformly convergent cumulant representation
in an exponential support-cardinality norm, its quadratic remainder,
and its application to the precise retained hardening coordinates.
It is not a new general claim that exact integration produces an
effective action.

The coefficients in RA1 do not identify the critical thermal
projection of \(Q_R\), and the derivative of the action map is not
proved to contract. The construction is a single parity elimination
on the original metric; it includes no undeclared spatial rescaling.

## 2. Norm, support labels, and exact finite-volume action

Work first in a finite nearest-neighbor subgraph of \(\mathbb Z^3\),
with free boundary. Write \(I,R\) for its hidden and retained
checkerboard parities. At inverse temperature \(\beta\), the
conditional reference law is
\[
 K_{\beta,\eta}
 =\bigotimes_{i\in I}
   \frac{\exp\{\beta s_i\sum_{y\sim i}\eta_y\}}
        {2\cosh(\beta\sum_{y\sim i}\eta_y)},
 \qquad
 V_\beta(\eta)=
   \sum_{i\in I}\log\left(2\cosh
                    \left(\beta\sum_{y\sim i}\eta_y\right)\right).
 \tag{RA2}
\]
Let \(\Phi=(\Phi_S)\) be a complete labelled interaction, with
nonempty connected original-lattice support labels S. Functions
may depend on fewer sites than their labels. Distinct labels for
terms on the same set may be kept. Set
\[
 U_\Phi=\sum_S\Phi_S,\qquad
 M=\|\Phi\|_\kappa
 =\sup_x\sum_{S\ni x}e^{\kappa|S|}\|\Phi_S\|_\infty,\qquad
 \kappa>0.
 \tag{RA3}
\]
Configuration-independent input terms can be separated before
defining the norm.

The exact retained positive log weight is
\[
 V_{\beta,\Phi}=V_\beta+\mathcal A_\beta(\Phi),\qquad
 \mathcal A_\beta(\Phi)(\eta)
       =\log K_{\beta,\eta}e^{U_\Phi}.
 \tag{RA4}
\]
For a tuple \(\boldsymbol S=(S_1,\ldots,S_n)\), use the permitted
output label
\[
 C(\boldsymbol S)=
 \bigcup_{j=1}^n
 \left[S_j\cup\bigcup_{i\in S_j\cap I}N(i)\right].
 \tag{RA5}
\]
The resulting local function depends only on
\(\eta_{C(\boldsymbol S)\cap R}\), but its label is the full
connected hull in the original graph. In particular,
\[
 |C(\boldsymbol S)|\le7\sum_{j=1}^n|S_j|.
 \tag{RA6}
\]
Using such permitted labels avoids silently changing interaction
gauges. The output norm is
\[
 \|\Psi\|_\lambda
  =\sup_x\sum_{C\ni x}e^{\lambda|C|}\|\Psi_C\|_\infty
 \tag{RA7}
\]
in precisely this representation. If several tuple labels have the
same hull, merging them only decreases the norm upper bound.
Pure retained terms are included; constants in the resulting action
can either remain on their permitted labels or be separated at the
end.

## 3. A uniformly convergent complete cumulant representation

### The only external combinatorial estimate

For real bounded variables \(Y_1,\ldots,Y_n\) with dependency
graph G, the joint cumulant satisfies
\[
 |\kappa(Y_1,\ldots,Y_n)|
 \le 2^{n-1}
    \sum_{\mathcal T\ {\rm tree\ on}\ [n]}
       \prod_{\{i,j\}\in\mathcal T}
               \mathbf1_{\{i,j\}\in E(G)}
       \prod_{j=1}^n\|Y_j\|_\infty .
 \tag{RA8}
\]
This is the individual-cumulant inequality in Féray--Méliot--Nikeghbali,
*Mod-\(\phi\) convergence I*, §9.4.2, equation (47), after
normalizing the variables separately. The graph on repeated
occurrences is the induced graph defined in their §9.3.2. This
published combinatorial input is credited; its proof is not claimed
here.

For each fixed record, the hidden reference in RA2 is a product
law. Thus the supports in a tuple have dependency graph
\[
 i\sim j
 \quad\Longleftrightarrow\quad
 S_i\cap S_j\cap I\ne\varnothing.
 \tag{RA9}
\]
A term with no hidden variables is deterministic under the reference,
and every cumulant of order at least two containing it vanishes.
A nonzero higher cumulant therefore has a connected graph RA9.
Because each original support is connected, its permitted hull
RA5 is connected as well.

Define the degree-n labelled interaction
\[
 A_{\beta,n}(\Phi)
  =\frac1{n!}
    \sum_{S_1,\ldots,S_n}
        \kappa_{K_{\beta,\eta}}
             (\Phi_{S_1},\ldots,\Phi_{S_n}),
 \tag{RA10}
\]
assigning each displayed term to RA5. The notation denotes the
interaction representation as well as its finite-volume total.

### Rooted-tree majorant with all support costs retained

Put
\[
 s=\kappa/2,\qquad \lambda=\kappa/14,\qquad
 a_S=e^{\kappa|S|/2}\|\Phi_S\|_\infty .
\]
Then
\[
 \sup_x\sum_{S\ni x}a_Se^{s|S|}=M.
 \tag{RA11}
\]
For a complex scalar z, give a support weight
\(w_S=|z|a_S\). Consider the nonnegative rooted-tree sum with
root support S, factor 2 for every edge, and incidence rule RA9.
Its exponential generating function satisfies
\[
 F_S=w_S\exp\left(
               2\sum_{T:T\cap S\cap I\ne\varnothing}F_T
             \right).
 \tag{RA12}
\]
This is the ordinary decomposition of a rooted labelled tree into
its unordered collection of child trees: the \(1/k!\) from the
exponential charges the permutation of k children, and the total
coefficient for n occurrences is \(1/(n-1)!\).

The tree sums are first defined by increasing finite depth and
finite support families. If \(2|z|M\le s\), induction gives
\[
 F_S\le w_Se^{s|S|}.
 \tag{RA13}
\]
Indeed, substitution of this upper bound on the right of RA12
bounds its exponent by
\[
 2\sum_{T:T\cap S\cap I\ne\varnothing}
             |z|a_Te^{s|T|}
 \le2|z|M|S|\le s|S|.
\]
Monotone convergence removes both finite restrictions. This also
justifies the rooted generating-function enumeration used above.

If a site x belongs to the output hull of a tuple, at least one
support in that tuple contains a site of
\(\{x\}\cup N(x)\), a set of at most seven sites. Root the tree at
that occurrence. The choice of one of n roots changes \(1/n!\)
to \(1/(n-1)!\), with no missing factorial. Equations RA6, RA8,
and RA11--RA13 now give
\[
 \sup_x\sum_{n\ge1}|z|^n
       \sum_{C\ni x}e^{\lambda|C|}
          \|A_{\beta,n,C}(\Phi)\|_\infty
 \le7|z|M,\qquad 2|z|M\le s.
 \tag{RA14}
\]
Here C may include the tuple label as well as its hull, consistently
with RA7. The supremum is outside the degree sum. This is the norm
of the complete labelled majorant; cancellation between different
cumulants has not been used.

This bound is uniform in the record, graph, and \(\beta\).
It also holds when arbitrary real hidden one-site fields are
added to RA2: independence, the support RA5, and the bound
\(|\sigma_i|\le1\) are unchanged.

### Exactness and a quadratic remainder

For finite volume the cumulant series equals the analytic branch
of \(\log K e^{zU_\Phi}\) in a neighborhood of zero. RA14
continues it uniformly throughout the displayed disk. Exponentiating
the convergent series and using the analytic identity near zero
proves equality with the exact partition function everywhere in
that disk. In particular there are no partition-function zeros
there. This is an exact finite transformation, rather than a
formal power series.

For \(M\le\kappa/16\), take
\[
 \mathcal R=\frac{\kappa}{8M}\ge2.
\]
The disk \(|z|\le\mathcal R\) has a factor-two reserve in RA14.
The coefficient bound there is
\[
 \|A_{\beta,n}(\Phi)\|_{\kappa/14}
 \le7M\left(\frac{8M}{\kappa}\right)^{n-1}.
 \tag{RA15}
\]
Since \(A_{\beta,1}(\Phi)=K_{\beta,\eta}U_\Phi\), summing n≥2
gives the complete nonlinear estimate
\[
 \boxed{
 \left\|\mathcal A_\beta(\Phi)-K_\beta U_\Phi\right\|_{\kappa/14}
 \le\frac{112}{\kappa}M^2,\qquad
 \|\mathcal A_\beta(\Phi)\|_{\kappa/14}\le7M .
 }
 \tag{RA16}
\]
The first norm refers to the series representation RA10 with the
degree-one terms subtracted. The second bound follows directly
from RA14 at z=1.

This is real analyticity along every interaction ray, with
explicit uniform coefficient control. No analyticity of the
hardening action as a function of \(1/g\) is inferred. The
hardening remainder is used only at its proved order.

The same construction passes to infinite complete interactions by
absolute local summability. A fixed output term has its specified
finite support, and contributions whose hull reaches a distant
boundary are uniformly exponentially small in that distance.
The hidden uniqueness already proved in CT identifies the resulting
retained specification with the marginal of the original Gibbs
law. It does not select a unique retained Gibbs state.

If the input action is even at zero external field, every term in
RA10 is even under \(\eta\mapsto-\eta\). Translation or lattice
symmetries preserving the chosen parity and the input labels are
also preserved. No Walsh expansion or truncation of spin degree
is involved.

## 4. What has been controlled about the action map

The derivative at the product-reference point is the exact
conditional expectation:
\[
 D\mathcal A_\beta(0)[\Phi]=K_\beta U_\Phi.
 \tag{RA17}
\]
The complete first nonlinear coefficient is
\[
 A_{\beta,2}(\Phi)
   =\frac12\sum_{S,T}
       \operatorname{Cov}_{K_{\beta,\eta}}(\Phi_S,\Phi_T),
 \tag{RA18}
\]
with zero contribution from disjoint hidden supports. It is a
retained local interaction on the union of the enlarged supports;
it is not a source covariance taken under the retained critical law.

The output is a small complete perturbation of the strong local
reference \(V_\beta\). This is a concrete action neighborhood.
The estimates lose a support exponent and have a constant at
least seven; they give no strict RG contraction. The smallness
of this difference also says nothing by itself about criticality
of either retained state.

The output cardinality norm controls an exponential-diameter norm
on the same labels, because the labels are connected. This gives
an interface to the diameter-norm form of the companion
[robust terminal-kernel note][RT]. It is not an assertion that
an arbitrary radius-telescope representation from another
construction has an exponential-cardinality norm.

## 5. Applying the map to the complete hardening sign action

Adopt session 7's [complete local action][LE] in its original
connected-support representation:
\[
 H_g=\beta_g T+g^{-1}F_{\beta_g}+\mathcal R_g+\mathrm{constant},
 \qquad
 \|\mathcal R_g\|_\kappa\le C_\kappa g^{-2},
 \tag{RA19}
\]
where
\[
 F_\beta=\frac1{16}\sum_x
       \left(H_x^2-3\sigma_xH_x\right),
 \qquad H_x=\beta\sum_{y\sim x}\sigma_y.
\]
The nearest-neighbor star assignment in CT26--CT28 gives
\(\|g^{-1}F_{\beta_g}+\mathcal R_g\|_\kappa\le C_\kappa/g\)
when \(\beta_g\) lies in a fixed compact interval. RA16 then yields
\[
 V_g^{\rm ret}
 =V_{\beta_g}+g^{-1}K_{\beta_g}F_{\beta_g}
       +\mathcal E_g^{(1)},\qquad
 \|\mathcal E_g^{(1)}\|_{\kappa/14}
       \le C_\kappa g^{-2}.
 \tag{RA20}
\]
This contains the contribution \(K_{\beta_g}\mathcal R_g\);
it has not been dropped.

Put \(\delta\beta_g=\beta_g-\beta_I\). The function
\(V_\beta\) is a sum of fixed stars, and its second derivative on
each star is bounded by 36 on the cubic lattice. The local
function \(K_\beta F_\beta\) is differentiable in \(\beta\) with
a uniform complete finite-range derivative norm on a compact
temperature interval. Therefore
\[
 \begin{split}
 V_g^{\rm ret}-V_I^{\rm ret}
   &=\delta\beta_g\,T_R+g^{-1}K_{\beta_I}F_{\beta_I}
                        +\mathcal E_g^{(2)},\\
 \|\mathcal E_g^{(2)}\|_{\kappa/14}
   &\le C_\kappa
      \left(g^{-2}+|\delta\beta_g|g^{-1}
                         +|\delta\beta_g|^2\right).
 \end{split}
 \tag{RA21}
\]
This version does not need a rate for the chosen temperature.

For completeness, at \(\beta=\beta_I\), write
\[
 S_i=\sum_{y\sim i}\eta_y,\qquad
 m_i=\tanh(\beta_I S_i),\qquad
 M_y=\sum_{i\sim y}m_i .
\]
Then the earlier PS22--PS23 identity is
\[
 \begin{split}
 T_R&=\sum_{i\in I}S_i m_i,\\
 Q_R&=\sum_{i\in I}S_i^2+
      \sum_{y\in R}
        \left[M_y^2+\sum_{i\sim y}(1-m_i^2)\right],\\
 K_{\beta_I}F_{\beta_I}
       &=-\frac{3\beta_I}{8}T_R+\frac{\beta_I^2}{16}Q_R .
 \end{split}
 \tag{RA22}
\]
The last line follows by product expectation:
\(K H_y^2=\beta_I^2[M_y^2+\sum_{i\sim y}(1-m_i^2)]\)
on R, while \(\sum_xK(\sigma_xH_x)=2\beta_I T_R\).
Thus RA22 recalls the actual local functions, not an unnamed
relevant/irrelevant decomposition.

For the actual critical endpoint, session 7's
[critical-boundary comparison][BC] supplies
\(|\delta\beta_g|\le C/g\). Substitution in RA21--RA22 proves RA1.
Equivalently,
\[
 g(V_g^{\rm ret}-V_I^{\rm ret})
   =\left(g(\beta_g-\beta_I)-\frac{3\beta_I}{8}\right)T_R
        +\frac{\beta_I^2}{16}Q_R+O_{\|\cdot\|_{\kappa/14}}(g^{-1}).
 \tag{RA23}
\]
The bounded scalar sequence \(g(\beta_g-\beta_I)\) is not proved
to converge or to equal an explicitly calibrated coefficient.

## 6. Consequences and the remaining gap

RA1 pays the nonlinear action remainder that a tangent-only
calculation could not pay. It supplies an exact strong retained
reference plus a complete small perturbation, with its leading
thermal and additional even functions exposed. This can be used
as input to a declared next conditional transformation.

There is an explicit second-step interface. Identify the retained
parity with \(A\mathbb Z^3\), where the columns of A are
\((1,1,0),(1,0,1),(0,1,1)\). Since
\(\|A^{-1}\|_\infty=3/2\), a function with original permitted
connected hull C has coarse support diameter at most
\(3|C|/2\). Consequently its coarse diameter norm at exponent
\(\kappa/21\) is bounded by its original cardinality norm at
\(\kappa/14\), with no per-site factor. The companion RT theorem
lifts this perturbation back to exponent \(\kappa/42\); retaining
coarse \(M\mathbb Z^3\) pins a set containing \(2M\mathbb Z^3\)
in original coordinates. For each fixed M, RA1 therefore enters
the actual second-step conditional neighborhood once
\(C_\kappa/g\) is below that theorem's explicit threshold at
terminal period \(2M\). The strong coarse reference is the exact
critical Ising marginal, not a weakly coupled substitute.

The threshold depends on M. This is a finite second-step
conditional closure, not a period-uniform infrared invariant
class or a contraction of the retained state.

It does not estimate the response of \(Q_R\) under the retained
critical state. A \(g^{-2}\) local-action bound is not a
volume-free \(g^{-2}\) critical source-response bound: an extensive
sum may still amplify under the retained law. Nor does RA1 imply
that a direction is irrelevant because its coefficient is small
or because its local function has even parity.

The companion [true-law source comparison][TE] uses the new
session-7 hardening bridge to pay the actual retained-law
difference in the explicit regime \(a^2g\to\infty\). That is a
separate observable theorem with an observation-scale budget.
Neither that band nor RA1 constructs an invariant neighborhood
for the infrared critical Ising trajectory, proves a thermal
projection, or establishes O1.

## Sources and provenance

- Féray, Méliot, and Nikeghbali,
  [*Mod-\(\phi\) convergence I: Normality zones and precise deviations*,
  arXiv:1304.2934v4](https://arxiv.org/html/1304.2934v4),
  §9.3.2 and §9.4.2, especially equation (47): the sole external
  cumulant tree bound RA8. The rooted support summation,
  chosen exponent loss, and application above are derived here.
- [CT], CT4--CT28: the complete connected interaction conventions,
  hidden uniqueness, and the exact hardening input's norm assignment.
- [PS], PS22--PS23: the preexisting explicit \(T_R,Q_R\) calculation.
- [LE], LE3--LE4: the complete hardening sign action and its
  remainder, adopted at its stated exploratory scope.
- [BC]: the adopted \(O(g^{-1})\) critical shift.
- [SC] and [LA]: prior, more general complete-action localization
  and weak-tail control around a strong product hidden core.

[CT]: compensated-thermal-score.md
[PS]: physical-score-transport.md
[RT]: robust-terminal-kernels.md
[TE]: true-law-source-experiments.md
[LE]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/local-effective-action.md
[BC]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-boundary-comparison.md
[SC]: ../../critical-3d-ising-conformal-limit-phase-2-session-5/work/strong-core-decimation.md
[LA]: ../../critical-3d-ising-conformal-limit-phase-2-session-5/work/local-core-absorption.md

