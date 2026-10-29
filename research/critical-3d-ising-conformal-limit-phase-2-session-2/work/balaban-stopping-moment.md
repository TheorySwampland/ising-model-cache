# Local pressure extraction and exponential control of the stopping remainder

Date: 2026-10-28 (America/Los_Angeles). Continuation from main
`ab8d2bbfa87bde96c8da181ec60da16875abf0a5`, whose session-2 content
is unchanged after `0576d407b26890734014f58d8faff8e5e15fffc7`.
The complete unit ENTRY and root AGENTS were read. This is a forward
author derivation, with no independent proof audit.

## 1. Result and reason for changing the reference

BSA integrates the stationary stopping record exactly. Its complete
component correction obeys
\(0\le\Psi_D\le B_n|D|\mathbf1_D\), where
\(B_n=6\beta_c w_n=O(n^2)\). The actual joint selected-domain bound
pays its first moment and its one-sided deletion. It does not pay an
order-one positive perturbation when the only available tail exponent
per domain site is a fixed constant.

This note extracts an additional **finite-range strong action** from
\(\Psi_D\). It is an exactly defined finite-patch pressure expression,
using one global lexicographic order and the all-plus configuration of
the erased spins. The remaining signed component interaction satisfies
\[
 |\mathcal E_{D,R}|\le b_R|D|\mathbf1_D,
 \qquad b_R=w_n e_R,
 \qquad e_R=2\Delta^2\beta_c^2\chi\rho^{R-1}.
 \tag{BSM1}
\]
The complete exact weight is the new finite-range strong reference
plus \(\sum_D\mathcal E_{D,R}\). Neither the strong reference nor its
true law is replaced by an independent measure.

The joint selected-domain estimate then pays a full positive
exponential moment of \(\sum_D|\mathcal E_{D,R}|\), and consequently
both signs of a complete finite-window perturbation. The condition is
\(t b_R<\vartheta-2\log124\), which can hold for fixed positive \(t\)
by increasing the microscopic patch radius logarithmically in \(n\).
The denominator and observation-window volume are kept explicitly.
An exterior-preserving version gives the same entropy budget for
resampling a finite record window from the local strong reference,
while retaining its actual critical exterior marginal.

These are fixed-scale, actual-law results. No uniqueness or contraction
of the strong retained law, complex analyticity, or critical-scale
closure is deduced.

## 2. Fixed record and inherited input

Use exactly the stationary timed record \(\mathcal R\) of BSC and BSA.
It retains all original interiors, all reveal and certificate times,
and each raw ownership block precisely when that block was revealed.
Write \(H\) for its erased separator spins and \(\nu\) for its true
zero-source marginal. Set
\[
 \begin{gathered}
 m=n+1,\quad n\ge2,\quad
 w_n=m^3-(m-1)^3,\quad s=r+1,\quad r\ge1,\\
 v=(2s+1)^3,\quad D_0=124,\quad c_0=D_0^2,
 \quad a_s=(2s+5)^3,\\
 \chi=105,\quad\rho=2895/2956,\quad\Delta=6.
 \end{gathered}
 \tag{BSM2}
\]
Selected domains \(D\) are finite almost surely, mutually separated
by coarse distance at least three, and have \(|D|\ge v\).
Their hidden sets \(H_D=H\cap U_D\) partition \(H\). Their complete
pair kernels are those of BSC21, and the joint event estimate is
\[
 \nu(D_1,\ldots,D_k\text{ selected})
       \le\zeta^{\sum_i|D_i|},\qquad
 \zeta=e^{-\vartheta},\qquad \vartheta>\log c_0.
 \tag{BSM3}
\]
This is the actual critical-record law. In particular it is not
assumed after conditioning on an arbitrary exterior record, and is
not asserted uniformly for arbitrary fixed-boundary Ising volumes.

The exact finite pushforward identity and its infinite finite-
modification counterpart are BSA9 and BSA14:
\[
 W(\mathcal R)
 =\mathbf1_{\rm adm}(\mathcal R)
      \exp\left\{E_0(\mathcal R)+\sum_D\Psi_D(\mathcal R)\right\}.
 \tag{BSM4}
\]
Here \(E_0\) includes every visible-visible edge and the local counting
entropy \(w_n\log2\) of every erased ownership block. Each selected
\(\Psi_D\) is the log partition function relative to fair independent
spins on \(H_D\). It is measurable on
\(D^+=N_{s+2}^{\infty}(D)\), including the exact selector of \(D\),
and \(|D^+|\le27|D|\).

## 3. One order and a local all-plus patch probability

Fix the ordinary lexicographic order on microscopic \(\mathbb Z^3\).
It is a total order, and its restriction to every finite \(H_D\) is a
finite sampling order. No sequential procedure indexed by the entire
infinite lexicographic lattice is used.

For a hidden site \(x\), consider the patch
\[
 V_{x,R}(\mathcal R)
   =\{y\in H\cap B_1(x,R):y\succeq x\},\qquad R\ge1.
 \tag{BSM5}
\]
On this finite ordinary separator subgraph keep all original internal
edges. At each \(y\in V_{x,R}\), keep the actual fields from every
visible original neighbor. Give every hidden neighbor \(z\prec x\)
the pinned value \(+1\), whether that neighbor lies inside or just
outside the patch. Omit only edges to unpinned hidden sites outside
\(V_{x,R}\). Thus the boundary is free only toward remaining unpinned
spins. Let
\[
 q_{x,R}(\mathcal R)
    =\Pr_{V_{x,R}}\{\sigma_x=+1\}
 \tag{BSM6}
\]
be the exactly normalized finite partition ratio. It is strictly
positive. Its input consists only of the hidden mask and retained raw
values within microscopic distance \(R+1\) of \(x\). The local phase
and time variables already tell which raw separator values are
retained. A safe coarse dependency radius is
\[
 \ell_R=\left\lceil\frac{R+1}{m}\right\rceil+2.
 \tag{BSM7}
\]

There is no dependence on the requested output window. There is also
no need to discover the complete domain containing \(x\) in order to
compute (BSM6). Different \(H_D\)'s have no joining original edge.
If the patch meets another domain, its variables form a disconnected
factor, which cancels from this one-site probability. Consequently
(BSM6) equals the same patch ratio constructed using only the finite
hidden set \(H_D\) containing \(x\), with its actual visible boundary.
This equality is on the admissible record support; no mass statement
is made for inconsistent formal records.

For a selected finite \(D\), define the exact all-plus prefix
probability
\[
 p_{x,D}(\mathcal R)
 =K_{\mathcal R,D}
    (\sigma_x=+1\mid\sigma_y=+1\text{ for all }y\in H_D,\ y\prec x).
 \tag{BSM8}
\]
Every prefix has positive probability. BLD9 applies to precisely
these ordinary raw pins and the patch convention above. It gives
\[
 \left|\log\frac{p_{x,D}}{1-p_{x,D}}
       -\log\frac{q_{x,R}}{1-q_{x,R}}\right|\le e_R,
 \qquad
 |\log p_{x,D}-\log q_{x,R}|\le e_R.
 \tag{BSM9}
\]
The second inequality follows because the log of the plus probability
has derivative between zero and one as a function of log odds.
It has no inverse rare-prefix denominator.

## 4. Exact pressure identity and finite-range strong action

Let \(h_x=\beta_c\sum_{y\sim x,\ y\notin H}\sigma_y\) be the actual
visible-neighbor field of a hidden site. Denote by \(E_D(+)\) the
original hidden-plus energy: it includes every hidden-hidden edge
inside \(H_D\), evaluated at plus, and every hidden-visible edge with
its actual visible value. The elementary all-plus identity is
\[
 \prod_{x\in H_D}p_{x,D}
 =K_{\mathcal R,D}(\sigma_{H_D}\equiv+1)
 =\frac{\exp E_D(+)}{2^{|H_D|}\exp\Psi_D}.
 \tag{BSM10}
\]
For this equation \(D\) is selected; empty hidden sets have unit
products and zero energies. Define
\[
 \begin{aligned}
 A_{D,R}
 &=E_D(+)-|H_D|\log2
                 -\sum_{x\in H_D}\log q_{x,R},\\
 \mathcal E_{D,R}
 &=\mathbf1_{\{D\text{ selected}\}}
       \sum_{x\in H_D}(\log q_{x,R}-\log p_{x,D}).
 \end{aligned}
 \tag{BSM11}
\]
Extend \(A_{D,R}\) by zero off the selected event. Then
\(\Psi_D=A_{D,R}+\mathcal E_{D,R}\) for every candidate domain.
Equation (BSM9) gives exactly (BSM1).

The sum of the \(A_{D,R}\)'s is a finite-range transcript action.
An explicit microscopic site contribution is
\[
 \mathfrak a_{x,R}(\mathcal R)
 =\mathbf1_{\{x\in H\}}
  \left[
     h_x+\frac{\beta_c}{2}\#\{y\sim x:y\in H\}
          -\log2-\log q_{x,R}(\mathcal R)
  \right].
 \tag{BSM12}
\]
Each hidden-hidden edge is counted twice with weight \(\beta_c/2\);
each hidden-visible edge is counted once in \(h_x\). Hence
\[
 \sum_D A_{D,R}=\sum_x\mathfrak a_{x,R},
 \qquad
 E_R=E_0+\sum_x\mathfrak a_{x,R}.
 \tag{BSM13}
\]
The entropy terms in \(E_0\) and (BSM12) cancel, as required by the
all-plus identity; retaining them separately makes the change from
BSA transparent. The terms in (BSM12) are bounded at fixed parameters.
For example the one-site plus probability of any such ordinary Ising
patch is bounded below by \((1+e^{12\beta_c})^{-1}\), because its degree
is at most six and all its contributing original neighbor fields have
magnitude at most \(6\beta_c\). The same follows by conditioning on
its other spins and then averaging. This bound is used only to note
that the local reference is finite, not to prove (BSM9).

Consequently the exact finite record weight becomes
\[
 \boxed{
 W(\mathcal R)=\mathbf1_{\rm adm}(\mathcal R)
        \exp\left\{E_R(\mathcal R)
                   +\sum_D\mathcal E_{D,R}(\mathcal R)\right\}.
 }
 \tag{BSM14}
\]
Grouping site contributions by their ownership cells gives a finite-
range interaction, of coarse range at most \(\ell_R\), in addition to
the inherited local admissibility constraints. It retains all
multispin dependence of the finite patch probabilities. There is no
pair truncation or replacement of a partition denominator.

The residual \(\mathcal E_{D,R}\) still has support \(D^+\). To verify
this, evaluate (BSM11) using only the finite \(H_D\) and its visible
boundary; all those data and the selector are known on \(D^+\). The
local-global equality following (BSM7) identifies its patch terms
with (BSM12). The patch may be larger than the component, but adds
no unknown neighboring component to that finite expression.

On the full-measure set of finite certificate components, BSA14 also
gives the exact finite-modification ratio
\[
 \log\frac{\nu(\mathcal R_W\mid\mathcal R_{W^c})}
                {\nu(\mathcal R'_W\mid\mathcal R_{W^c})}
 =E_R(\mathcal R)-E_R(\mathcal R')
  +\sum_D\bigl[\mathcal E_{D,R}(\mathcal R)
                 -\mathcal E_{D,R}(\mathcal R')\bigr]
 \tag{BSM15}
\]
for admissible finite fillings. The first difference is local and
finite. Only finitely many finite domains can change in the second
sum, by the same empty-collar argument used in BSA. Thus (BSM14) is
not merely a collection of unrelated finite-window approximations.
It supplies one local reference and one exact residual specification.

No unique infinite Gibbs law for the reference \(E_R\) is identified
here. In particular the following comparison uses finite perturbations
of the actual \(\nu\), rather than substituting an arbitrarily chosen
infinite-volume reference state.

## 5. Joint residual activity and the exponential moment

For \(c_0 t<1\), keep the rooted shape sums
\[
 F_v(t)=\frac{t(c_0t)^{v-1}}{1-c_0t},
 \qquad
 G_v(t)=tF_v'(t)
       =F_v(t)\left[v+\frac{c_0t}{1-c_0t}\right].
 \tag{BSM16}
\]
For a finite coarse window \(W\), let
\[
 \mathscr D_W=\{D:D^+\cap W\ne\varnothing\},
 \qquad
 T_W=\sum_{D\in\mathscr D_W}|\mathcal E_{D,R}|,
 \qquad
 M_W=b_R a_s|W|G_v(\zeta).
 \tag{BSM17}
\]
There are finitely many nonzero terms at every actual record: selected
domains are disjoint and each such domain meets the finite set
\(N_{s+2}(W)\). The joint bound implies \(\nu T_W\le M_W\).

More generally let \(u_D\) be any measurable complete real component
perturbation, zero off the selected event, with
\(|u_D|\le t b_R|D|\mathbf1_D\). For specified distinct domains,
\[
 \nu\prod_{i=1}^k|e^{u_{D_i}}-1|
 \le\prod_{i=1}^k
       \left[(e^{t b_R|D_i|}-1)\zeta^{|D_i|}\right].
 \tag{BSM18}
\]
If the domains cannot be simultaneously selected the left side is
zero. Otherwise they are disjoint and (BSM3) proves the assertion.
This is a bound on full products under one actual law, not a
factorization identity.

For \(t\ge0\) define
\[
 L_W(t)
   =a_s|W|\,[F_v(\zeta e^{t b_R})-F_v(\zeta)],
 \qquad t b_R<\vartheta-\log c_0.
 \tag{BSM19}
\]
Then
\[
 \boxed{\log\nu(e^{tT_W})\le L_W(t).}
 \tag{BSM20}
\]

Here is the full positive-expansion proof. First keep only finitely
many candidate domains and write
\(e^{t\sum_D|\mathcal E_D|}
 =\prod_D[1+(e^{t|\mathcal E_D|}-1)]\).
Expand the product into families. Apply (BSM18) with
\(u_D=t|\mathcal E_D|\). Dropping incompatibility restrictions only
increases this positive sum, which is at most
\[
 \prod_{D\in\mathscr D_W}
   [1+(e^{t b_R|D|}-1)\zeta^{|D|}]
 \le\exp\sum_{D\in\mathscr D_W}
                (e^{t b_R|D|}-1)\zeta^{|D|}.
 \tag{BSM21}
\]
A domain touching \(W\) through \(D^+\) contains a root in
\(N_{s+2}(W)\), with at most \(a_s|W|\) choices. The count of rooted
\(d\)-site domains is at most \(c_0^{d-1}\). Summing the last
expression gives (BSM19). Monotone convergence removes the finite
candidate cutoff. This proves finiteness as well as the estimate.

In particular the full product expansion for any finite-window signed
perturbation dominated as in (BSM18) is absolutely integrable. This
statement by itself does not produce a connected, volume-uniform
cluster expansion of its logarithm: cross-domain correlations of the
retained law have not been localized.

The actual-law complete interaction norm also improves to
\[
 \sup_z\sum_{D:z\in D^+}e^{a|D^+|}
       \|\mathcal E_{D,R}\|_{L^p(\nu)}
 \le b_R a_s G_v(e^{27a-\vartheta/p}),
 \quad p\ge1,\quad 27a+\log c_0<\vartheta/p.
 \tag{BSM22}
\]
It is the BSA joint estimate with the paid coefficient \(b_R\),
in place of the surface-size coefficient \(B_n\).

## 6. A normalized two-sided perturbation bound

Let \(V_W\) be any complete real record function satisfying
\[
 |V_W|\le\lambda T_W,
 \qquad
 \nu_{V_W}=\frac{e^{V_W}\nu}{Z_W},
 \qquad Z_W=\nu(e^{V_W}),\qquad\lambda\ge0.
 \tag{BSM23}
\]
This includes either sign of the full residual, arbitrary bounded
signed component multipliers, and the deletion
\(V_W=-\sum_{D\in\mathscr D_W}\mathcal E_{D,R}\).
Jensen and (BSM20) give the denominator bounds
\[
 -\lambda M_W\le\log Z_W\le L_W(\lambda).
 \tag{BSM24}
\]
For any \(u>1\) with \(u\lambda b_R<\vartheta-\log c_0\),
\[
 \boxed{
 D(\nu\Vert\nu_{V_W})+D(\nu_{V_W}\Vert\nu)
 \le\frac{L_W(u\lambda)+u\lambda M_W}{u-1}.
 }
 \tag{BSM25}
\]
To prove this, set \(f(t)=\log\nu(e^{tV_W})\). Its exponential
moment exists past \(t=1\), so differentiation is justified there.
The exact symmetric entropy is \(f'(1)-f'(0)\). Convexity gives
\(f'(1)\le[f(u)-f(1)]/(u-1)\); also
\(f(u)\le L_W(u\lambda)\), \(f(1)\ge-\lambda M_W\), and
\(f'(0)\ge-\lambda M_W\). Substitution proves (BSM25).
In particular
\[
 D_{\rm sym}(\nu,\nu_{V_W})
 \le L_W(2\lambda)+2\lambda M_W,
 \qquad
 \|\nu-\nu_{V_W}\|_{\rm TV}
 \le\min\left\{1,\frac12
          \sqrt{L_W(2\lambda)+2\lambda M_W}\right\}.
 \tag{BSM26}
\]
Both directions are paid using the actual finite-window denominator;
there is no unproved quadratic-in-\(\lambda\) assertion. If the
perturbation is nonnegative, the same proof improves (BSM25) to
\(D_{\rm sym}\le L_W(u\lambda)/(u-1)\).

The common exact BSC decoder may be appended to both record laws.
This preserves the joint entropies; taking the full original-spin
marginal or any complete observable decreases them. The same applies
to any other common normalized channel. This does not replace an
actual sourced decoder by a zero-source decoder.

There is a useful explicitly linear majorant when the shifted
component exponent is bounded away from zero. Since
\(F_v(\zeta e^{t b_R})-F_v(\zeta)
 =\int_0^{t b_R}G_v(\zeta e^y)\,dy\),
\[
 L_W(t)\le t b_R a_s|W|G_v(\zeta e^{t b_R}).
 \tag{BSM27}
\]
For fixed \(\lambda\), any schedule with a uniform gap and
\(b_R a_s|W|G_v(\zeta e^{2\lambda b_R})\to0\) therefore gives a
vanishing complete-law comparison. Smallness per coarse site is not
silently substituted for this window condition.

## 7. What normalized rare-domain control does and does not follow

For specified mutually compatible selected domains \(D_1,\ldots,D_k\),
let \(S=\sum_i|D_i|\) and
\(S_W=\sum_{i:D_i\in\mathscr D_W}|D_i|\). Expanding the positive
moment after inserting their joint indicator proves
\[
 \nu_{V_W}(D_1,\ldots,D_k\text{ selected})
 \le\exp\{L_W(\lambda)+\lambda M_W\}
              \zeta^S e^{\lambda b_R S_W}.
 \tag{BSM28}
\]
The forced domains contribute at most \(e^{\lambda b_R S_W}\).
For every other selected domain apply the joint bound once to the
union of forced and newly expanded domains. Sum as in (BSM21), and
divide using (BSM24). For a nonnegative \(V_W\), the term
\(\lambda M_W\) may be omitted because its denominator is at least
one. Equation (BSM28) retains the volume-dependent prefactor.

This loss cannot be eliminated using absolute joint rarity alone.
For a concrete finite probabilistic example, let \(B\) be Bernoulli
with probability \(q\in(0,1)\). Put \(X_0=B\), and conditional on
\(B=1\) let \(X_1,\ldots,X_N\) be independent Bernoulli variables
with parameter \(q\); conditional on \(B=0\) set them all to zero.
Every specified set \(I\subset\{0,\ldots,N\}\) obeys
\(\Pr(X_i=1\ \forall i\in I)\le q^{|I|}\). Yet a remote positive tilt
by \(e^{h\sum_{i=1}^N X_i}\), for any fixed \(h>0\), gives
\[
 \Pr_h(X_0=1)
 =\frac{q(1-q+qe^h)^N}
        {1-q+q(1-q+qe^h)^N}\longrightarrow1.
 \tag{BSM29}
\]
The indicators may be assigned to mutually separated candidate domains.
Thus neither uniform conditional rarity nor a volume-independent
normalized tilt theorem follows from the joint estimate alone.
This is an abstract limitation of that input, not a counterexample
constructed in the original Ising record law.

## 8. Patch scale and the limitation of raising the bad threshold

Under the BSA schedule \(K_n=\kappa\log n+O(1)\) and
\(v_n\sim c\log n\), the domain exponent tends to
\(\vartheta_*=\kappa/(8192c)\). Suppose it exceeds \(\log c_0\).
For any fixed \(\alpha>0\), choose
\[
 R_n=1+\left\lceil
      \frac{(2+\alpha)\log n}{|\log\rho|}\right\rceil.
 \tag{BSM30}
\]
Then \(b_{R_n}=O(n^{-\alpha})\), while
\(\ell_{R_n}\) is bounded for all sufficiently large \(n\).
Thus a fixed \(\lambda\) and a fixed entropy moment parameter \(u>1\)
satisfy the exponential-moment gap eventually. The additional pressure
term has bounded coarse range; the complete strong reference still
includes the transcript constraints of range \(r_n+1\). Its microscopic
pressure-patch radius grows only logarithmically. This changes neither the original bad
flag nor the threshold used to construct the record.

For comparison, repeating (BSM19)--(BSM20) directly with
\(T_W=\sum_{D\in\mathscr D_W}\Psi_D\) replaces \(b_R\) by
\(B_n=O(n^2)\). On the same schedule it pays only perturbations of
size \(O(n^{-2})\). Taking \(K\) of order \(v n^2\) would formally
make that tail exponent large, but is not a nontrivial repair for
the original score once its deterministic range is charged.

Indeed let \(\sigma_{\rm reg}>1/2\) denote the BM source regularity
parameter, to distinguish it from the geometric radius \(s\).
The six-face vector \(B_u=\beta_c\sigma_{x(u)}\) has exactly
\(\|B\|_2^2=6\beta_c^2n^2\), with repeated corner/edge spin values
counted as separate face coordinates. The orthonormal detail basis
and Parseval give, pointwise,
\[
 \sum_{j\ge J,k}2^{-2\sigma_{\rm reg}j}Z_{j,k}^2
 \le6\beta_c^2 n\,2^{-2\sigma_{\rm reg}J}.
 \tag{BSM31}
\]
The inequality remains true after any conditional expectation.
Dividing by BE18's actual score normalization gives
\[
 \widetilde V_Q
 \le C_{p,\sigma_{\rm reg},\beta_c}\,n2^{-J},
 \qquad
 C_{p,\sigma_{\rm reg},\beta_c}
 =\frac{4\beta_c(1-2^{1-2\sigma_{\rm reg}})}{15r_p}.
 \tag{BSM32}
\]
Here \(r_p=(p+1)(p+2)/2\). Therefore a threshold above this bound
makes every original bad flag zero, hence every conditional bad risk
and every stopping correction zero. Such a parameter choice yields
no nontrivial exceptional-region integration. The local pressure
extraction instead improves the correction coefficient at the fixed
nontrivial chart, without increasing \(K\).

## 9. Source scope and remaining task

All geometry, plus-reference pressure factors and residual functions
are fixed at zero source. If an original source \(X\) has the stated
BSA amplitude
\(A_X=\mu(e^{2X})^{1/2}/\mu(e^X)\), its actual record marginal obeys
joint selected-domain bounds \(A_X\zeta^{S/2}\). The same positive
expansion therefore gives
\[
 \nu_X(e^{tT_W})
 \le1+A_X\{\exp L_{W,X}(t)-1\}
 \le\exp\{A_X L_{W,X}(t)\},
 \quad
 L_{W,X}(t)=a_s|W|[F_v(\sqrt\zeta e^{t b_R})-F_v(\sqrt\zeta)].
 \tag{BSM33}
\]
The required gap is now \(t b_R<\vartheta/2-\log c_0\), and
\(\nu_X T_W\le A_X b_Ra_s|W|G_v(\sqrt\zeta)\).
To verify the second inequality in (BSM33), use \(A_X\ge1\) and
\(1+A_X(e^x-1)\le e^{A_Xx}\) for \(x\ge0\).
The single \(A_X\) multiplies the entire nonempty expansion; it is
not erroneously charged once per component. The signed entropy
argument then applies to this actual sourced record law with these
budgets. This is a comparison of the fixed zero-source residual under
a source tilt, not a newly asserted source-dependent action identity.

The delivered object is one exact finite-range strong reference for
the timed record, plus a component remainder with paid positive
exponential moments and both perturbation signs at finite windows.
The strong interior/visible law and the transcript constraints remain.
Uniform long-distance response of that reference, removal of its
extra retained raw variables, and critical cross-scale propagation
are not consequences of the moment estimate.

## 10. A common physical-mesh window

Fix \(r\ge1\), so \(v\) and \(a_s\) are fixed, and fix
\(c,\kappa,\epsilon>0\) and a nonzero finite perturbation bound
\(\lambda>0\). For every sufficiently small real lattice spacing
\(a_{\rm lat}>0\), set
\[
 \begin{aligned}
 n(a_{\rm lat})
 &=2^{\lceil\log_2(c\log(1/a_{\rm lat}))\rceil},
 &K_n&=\kappa\log n+O(1),\\
 R_a
 &=1+\left\lceil
    \frac{2\log n+(3+\epsilon)\log(1/a_{\rm lat})}
         {|\log\rho|}\right\rceil,
 &b_{R_a}&=O(a_{\rm lat}^{3+\epsilon}),\\
 L_W(2\lambda)+2\lambda M_W
 &=O(a_{\rm lat}^{\epsilon}n^{-3}),
 &a_{\rm lat}R_a&=O(a_{\rm lat}\log(1/a_{\rm lat}))\longrightarrow0.
 \end{aligned}
 \tag{BSM34}
\]
Here \(W\) is the coarse-cell cover of a fixed bounded physical
box, so \(|W|=O(a_{\rm lat}^{-3}n^{-3})\). The complete signed
perturbation in (BSM23), including deletion of the residual, is
compared with the actual record law at this same physical mesh.

To verify the estimates, the choice of \(R_a\) makes
\(e_{R_a}=O(n^{-2}a_{\rm lat}^{3+\epsilon})\), cancelling
\(w_n=O(n^2)\). At fixed \(r\), the explicit BSA4 exponent is
\(\vartheta_n=\kappa\log n/(8192v)+O(1)\), so it tends to infinity.
Consequently \(\zeta_n e^{2\lambda b_{R_a}}\) eventually lies in
one fixed compact subinterval below \(1/c_0\), and the relevant
\(G_v\) terms are uniformly bounded. Apply (BSM27) and (BSM17) to
obtain the entropy budget in (BSM34). By (BSM26), the full-law TV
error is \(O(a_{\rm lat}^{\epsilon/2}n^{-3/2})\), including after
any common normalized reconstruction or observation channel.

Since \(n\) is comparable to \(\log(1/a_{\rm lat})\), the added
pressure range \(\ell_{R_a}\) is bounded. The protocol constraint
range and transcript dependency radius are fixed because \(r\)
is fixed. Their physical ranges and that of the pressure patch
therefore vanish. This construction is available for every sufficiently
small real \(a_{\rm lat}\); the dyadic choice concerns the auxiliary
cell size and imposes no subsequence on the original physical mesh.

This is compatibility of the fixed-scale residual comparison with a
growing observation window on one common mesh. It supplies no
composition estimate between independently tilted retained laws and
no critical RG contraction.

## 11. Local-reference resampling with the actual exterior preserved

There is a stronger use of the same exponential-moment budget which
keeps the entire outside record marginal unchanged. Let \(W\) be a
finite set of coarse record coordinates; the public phase, if present,
is held fixed as part of the exterior. Write \(x=\mathcal R_W\),
\(y=\mathcal R_{W^c}\), and disintegrate
\[
 \nu(dx,dy)=\nu_{\rm out}(dy)K_y(dx),
 \qquad
 \mathscr E_W(x,y)
   =\sum_{D:D^+\cap W\ne\varnothing}\mathcal E_{D,R}(x,y).
 \tag{BSM35}
\]
The conditional alphabet of \(x\) is finite. For
\(\nu_{\rm out}\)-almost every \(y\), all admissible finite fillings
have finite certificate components: a filling can join only finitely
many of the finitely many finite exterior components adjacent to
\(W\). The BSA finite-modification argument also gives strictly
positive conditional weight to every such filling. Thus
\(\mathscr E_W\) is finite for every supported filling, and all the
conditional sums below exist.

Terms \(\mathcal E_{D,R}\) whose support \(D^+\) misses \(W\) are
constant across these fillings. It follows from (BSM15) that
\[
 \mathcal L_{R,W}(dx\mid y)
   =\frac{e^{-\mathscr E_W(x,y)}K_y(dx)}
          {K_y(e^{-\mathscr E_W(\cdot,y)})}
 \tag{BSM36}
\]
is exactly the conditional law in \(W\) of the **local strong
reference** with action \(E_R\) and the original hard admissibility
constraints. Explicitly its weight on a filling is proportional to
\(\mathbf1_{\rm adm}(x,y)\exp E_{R,W}(x;y)\), where
\(E_{R,W}\) is the finite sum of local terms of \(E_R\) whose supports
meet \(W\). Only hard constraints whose supports meet \(W\) need be
checked; the others are fixed by \(y\). The finite normalizing sum
is positive because there is at least one admissible filling.

Although (BSM36) was derived by canceling the exact residual, this
reference kernel is computed directly from that finite local weight.
It only inspects a finite neighborhood of \(W\), determined by
\(r\) and \(\ell_R\). It does not require exploring the complete
exceptional domains attached to the exterior. No conditional rarity
bound is required for this identification.

More generally suppose \(|V_W(x,y)|\le\lambda T_W(x,y)\), and define
an exterior-preserving conditional change of law by
\[
 K_y^{V_W}(dx)
   =\frac{e^{V_W(x,y)}K_y(dx)}{K_y(e^{V_W(\cdot,y)})},
 \qquad
 \overline\nu_{V_W}(dx,dy)
   =\nu_{\rm out}(dy)K_y^{V_W}(dx).
 \tag{BSM37}
\]
This uses a separate normalization on each actual exterior fiber;
it is different from the globally normalized tilt in (BSM23).
For any \(u>1\) with
\(u\lambda b_R<\vartheta-\log c_0\), the same final budget holds:
\[
 \boxed{
 D_{\rm sym}(\nu,\overline\nu_{V_W})
 \le\frac{L_W(u\lambda)+u\lambda M_W}{u-1}.
 }
 \tag{BSM38}
\]

The proof keeps the conditional denominator throughout. Put
\(M_y=K_y(T_W)\),
\(\ell_y(t)=\log K_y(e^{tT_W})\), and
\(f_y(t)=\log K_y(e^{tV_W})\). These are finite on almost every
finite filling alphabet. The conditional convexity argument used for
(BSM25) gives
\[
 D_{\rm sym}(K_y,K_y^{V_W})
 =f_y'(1)-f_y'(0)
 \le\frac{\ell_y(u\lambda)+u\lambda M_y}{u-1}.
 \tag{BSM39}
\]
No replacement of \(\ell_y\) by a uniform exterior bound is made.
Average over the **actual** \(\nu_{\rm out}\). The chain rule for
relative entropy in both directions gives the left side of (BSM38),
because the two outside marginals agree. Jensen's inequality and
(BSM20) give precisely
\[
 \int\ell_y(t)\,\nu_{\rm out}(dy)
 \le\log\int K_y(e^{tT_W})\,\nu_{\rm out}(dy)
 =\log\nu(e^{tT_W})\le L_W(t),
 \qquad
 \int M_y\,\nu_{\rm out}(dy)\le M_W.
 \tag{BSM40}
\]
These integrable upper bounds justify the entropy average and prove
(BSM38). The reasoning does not assume the selected-domain estimate
(BSM3) after conditioning on \(y\).

Taking \(V_W=-\mathscr E_W\), \(\lambda=1\), and \(u=2\) yields the
explicit local-reference resampling law
\[
 \overline\nu_{R,W}(dx,dy)
     =\nu_{\rm out}(dy)\mathcal L_{R,W}(dx\mid y),
 \qquad
 D_{\rm sym}(\nu,\overline\nu_{R,W})
       \le L_W(2)+2M_W.
 \tag{BSM41}
\]
Its exterior marginal is exactly that of the original critical
record, and its conditional resampling inside \(W\) is a finite
local partition calculation. On the physical-window schedule
(BSM34), its full-law entropy is \(O(a_{\rm lat}^{\epsilon}n^{-3})\)
and its TV error is \(O(a_{\rm lat}^{\epsilon/2}n^{-3/2})\).
Appending the common exact BSC reconstruction kernel preserves the
joint entropy estimate. The replacement remains on the same
admissible transcript support; finite changes preserve the
finite-component property needed by that decoder.

For different windows \(W\), these exterior-preserving replacements
are not asserted to be marginals of one new global reference law.
Their exterior is supplied by the actual \(\nu\) separately in each
comparison. The local reference specification can be written
consistently, but neither uniqueness of an infinite reference state
nor convergence of repeated reference resampling follows from the
averaged one-step bound. Those claims would require control of the
changed retained law after the first step.

## Provenance

The exact selected-domain fiber, ordinary finite component kernel,
and joint tail are BSC19--BSC24 in
[balaban-stationary-cover.md](balaban-stationary-cover.md).
The complete record weight, finite-modification action, selector
support, and rooted count are BSA8--BSA19 in
[balaban-stopping-action.md](balaban-stopping-action.md).
The only local probability estimate imported into the pressure
identity is BLD4--BLD9 in
[balaban-local-decoder.md](balaban-local-decoder.md), with its exact
raw-pinning and free-unpinned-boundary conventions.
The score cap uses BM13--BM17 in
[balaban-boundary-mode.md](balaban-boundary-mode.md) and the explicit
normalization BE17--BE18 in
[balaban-exceptional-response.md](balaban-exceptional-response.md).
All subsequent pressure extraction, positive expansions, normalized
entropy bounds, and the input-only obstruction above are derived in
this note. No unchanged numerical certificate or old proof was rerun.
