# Actual-law activity bounds for complete exceptional-component kernels

Date: 2026-10-28 (America/Los_Angeles). Continuation from main
`9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`. The root guide, complete
unit ENTRY, and direction 2 were read. This is an exploratory author
derivation, not an independent review or a solution of the original
conformal-limit problem.

## 1. Result and retained object

The zero-source object is the ordinary separator-spin marginal
\(\nu\) of the prescribed critical free state. All response labels,
including the exact low-mode mean and the full raw record on a bad
cell, are those fixed at zero source in BM40--BM47 and BE18--BE22.
They are not recomputed after introducing a source.

The complete conditional integration of an exceptional component
has a useful norm **after averaging over its actual common exterior
law**. Its output can be a measure on all response labels, so the
norm does not discard generated many-spin dependence or divide by
the probability of a particular response label. Several separated
components obey a joint bound under one exterior law, including
their correlations. Connected-set summation then pays a local
activity norm and its size tail.

This result keeps the strong local conditional action in the
normalizing denominator. It does not estimate an activity relative
to a product measure or construct a volume-uniform analytic
expansion for the logarithm of the compressed response law. A
separate example in Section 8 shows exactly why the exceptional
probability input alone cannot imply that stronger conclusion.

Two consequences go beyond a statement of exceptional probability:

* Arbitrary real, complete interaction changes of size at most
  \(b\) per bad cell have an explicit actual-law free-energy and
  relative-entropy budget.
* Deleting the integrated sector containing a component larger
  than a specified cutoff, and normalizing, has an exact total
  variation cost. The same statement composes with the existing
  source-chart approximation and its required sourced decoder.

## 2. Geometry and the joint input

Use the explicit geometry of
[balaban-component-weight.md](balaban-component-weight.md). An
interior cube has side \(n\), the period is \(m=n+1\), and separator
sites are partitioned into disjoint sets
\[
 S_z=mz+\{0,\ldots,n\}^3
       \setminus\bigl(mz+\{1,\ldots,n\}^3\bigr).
 \tag{WA1}
\]
The nearest separator neighborhood \(\Gamma_z\) of the interior
cube is contained in separator blocks indexed by
\(z,z+e_1,z+e_2,z+e_3\). For a finite cell set \(C\), integrate
\(U_C=\bigcup_{z\in C}S_z\). The exact conditional weight
\(W_C(u;\xi)>0\) includes every affected original separator bond
and every affected interior partition function. Its normalized
kernel is
\[
 P_C(du\mid\xi)
   =\frac{W_C(u;\xi)}{\sum_vW_C(v;\xi)}.
 \tag{WA2}
\]
Here \(\xi\) is the raw separator exterior. Dependence of this
kernel and the relevant local labels is confined to a fixed coarse
collar, as proved in the companion note. The bound on the
unnormalized weight there has surface cost \(O(\beta_c n^2|C|)\);
that action is retained exactly in (WA2).

Give cell labels the graph \(\mathcal G\) with an edge whenever
their coarse \(\ell^1\) distance is one or two. Its degree is
\(D=24\). Distinct connected components of bad cells in this graph
have mutual distance greater than two. No original marginal factor
and no individual local response label can depend on integrated
variables in two such separated components.

Write \(B_z\) for the zero-source bad event and
\(E_I=\bigcap_{z\in I}B_z\). The sole exceptional-probability input
used below is BE14, with its fixed-zero-source-label extension
BE13a:
\[
 \mu_X(E_I)\le A_X q^{|I|},\qquad
 q=\bigl(\sqrt2 e^{-K/8}\bigr)^{1/64}<1,
 \qquad
 A_X=\frac{\mu(e^{2X})^{1/2}}{\mu(e^X)}.
 \tag{WA3}
\]
For \(X=0\), \(A_X=1\). One can improve \(K/8\) to \(K/4\)
in that case, but the common value of \(q\) is enough here.
Equation (WA3) is a bound under the actual state, not uniformly
under every prescribed exterior or every hard response posterior.

The zero-source theorem applies without a source qualification.
For the sourced conditional-kernel version take an original real
linear spin source, or more generally a source whose exact weight
factorizes over the separated integrated sets after conditioning
on their common raw exterior. An arbitrary nonlocal \(X\) with a
finite Laplace budget still satisfies (WA3), but need not preserve
that conditional factorization.

## 3. A complete label kernel and its joint norm

Fix deterministic finite sets \(C_1,\ldots,C_r\) with pairwise
coarse distance greater than two. Put
\(U=\bigcup_iU_{C_i}\). Conditional on the **same** exterior
\(\xi=S_{U^c}\), the true separator marginal has kernel
\[
 \nu(du_1\cdots du_r\mid\xi)
       =\prod_{i=1}^rP_{C_i}(du_i\mid\xi).
 \tag{WA4}
\]
This is ordinary finite-range conditional factorization. The
exterior marginal \(\nu_{U^c}\) is neither a product measure nor
replaced by a chosen reference boundary.

Let \(L_i(u_i,\xi)\) denote every output label assigned to
component \(C_i\). Its codomain may include discrete labels,
exact real mean coordinates, and raw separator spins. Let
\(H_i(u_i,\xi)\in[0,1]\) impose any additional local selection,
such as response-fiber restrictions or the good halo making the
component maximal. Define the subprobability kernel
\[
 \mathsf K_i^\xi(dt)
   =\sum_{u_i}P_{C_i}(u_i\mid\xi)
      {\bf1}_{E_{C_i}}(u_i,\xi) H_i(u_i,\xi)
      \delta_{L_i(u_i,\xi)}(dt).
 \tag{WA5}
\]
The existence of the assignment is the relevant locality fact:
each individual response-label or halo indicator depends on
\(\Gamma_z\), whose block-index support has diameter at most two.
It therefore touches at most one integrated set. Indicators that
touch none remain functions of the common exterior. In particular,
a shared geometric halo does not justify an independent probability
assumption, but it does not create a factor touching two separated
integrated sets either.

Let
\[
 k_i(\xi)=\|\mathsf K_i^\xi\|_{\rm TV}
          =\mathsf K_i^\xi(1),\qquad
 p_i(\xi)=P_{C_i}(E_{C_i}\mid\xi).
 \tag{WA6}
\]
Here total variation norm of a measure means its total mass for a
positive measure; distance between probability measures below uses
the conventional factor one half. Positivity gives
\(0\le k_i\le p_i\le1\). Summing all output labels takes place
before any division by an output-fiber probability.

By (WA4), the conditional product of the full all-bad masses is
the true conditional probability of the joint event. Hence
\[
 \boxed{
  \int\prod_{i=1}^r k_i(\xi)\,\nu_{U^c}(d\xi)
  \le\int\prod_{i=1}^rp_i(\xi)\,\nu_{U^c}(d\xi)
  =\nu(E_{\cup_iC_i})\le q^{\sum_i|C_i|}.
 }
 \tag{WA7}
\]
The same proof under a source allowed in Section 2 gives the right
side \(A_Xq^{\sum_i|C_i|}\), using the **sourced** conditional
kernels and sourced common exterior marginal, while keeping the
bad labels defined at zero source.

Let \(v=\sum_i|C_i|\) and \(Y=\prod_i k_i\). Since
\(0\le Y\le1\), for every \(\alpha>0\),
\[
 \int Y^\alpha\,d\nu_{U^c}
 \le q^{\min\{1,\alpha\}v}.
 \tag{WA8}
\]
For \(0<\alpha\le1\), this is Jensen applied to (WA7);
for \(\alpha\ge1\), use \(Y^\alpha\le Y\). In particular,
for every finite \(p\ge1\),
\[
 \|\textstyle\prod_i k_i\|_{L^p(\nu_{U^c})}
       \le q^{v/p}.
 \tag{WA9}
\]
With a source, multiply the right side of (WA8) by
\(A_X^{\min\{1,\alpha\}}\), and that of (WA9) by
\(A_X^{1/p}\). These estimates do not assert a small essential
supremum; an exceptional exterior can have \(p_i(\xi)=1\).

## 4. Nonlinear activity and connected-set summation

Let \(V_i(u_i,\xi,t)\) be any possibly complex local interaction,
including all multispin terms one wishes to retain together, with
\(|V_i|\le b|C_i|\). Insert \(e^{V_i}\) in (WA5), or insert
\(e^{V_i}-1\) for its interaction difference. The resulting signed
or complex measure satisfies, respectively,
\[
 \|\mathsf K_{i,V_i}^\xi\|_{\rm TV}
       \le e^{b|C_i|}p_i(\xi),\qquad
 \|\delta\mathsf K_{i,V_i}^\xi\|_{\rm TV}
       \le(e^{b|C_i|}-1)p_i(\xi).
 \tag{WA10}
\]
This uses the complete exponential, not a finite Walsh or Taylor
truncation. Combining (WA7)--(WA10) pays joint products of these
norms, with \(e^{bv}\) as the only added cost.

For \(p\ge1\), \(a\ge0\), and connected \(C\) containing a fixed
root \(z\), define the actual-law activity sum
\[
 \mathfrak A_{p,a,b}(z)
   =\sum_{C\ni z\,\mathrm{connected}}
      e^{a|C|}
      \big\|\|\mathsf K_{C,V_C}^{\xi}\|_{\rm TV}
                \big\|_{L^p(\nu_{U_C^c})}.
 \tag{WA11}
\]
Different supports carry their corresponding actual exterior
marginals. Thus (WA11) is a collection-of-kernels norm, not a norm
relative to one artificially independent exterior law.

A connected set of size \(k\) through \(z\) is encoded by a fixed
depth-first walk of length \(2(k-1)\). Consequently there are at
most \(D^{2(k-1)}\) such sets. With
\(t=e^{a+b}q^{1/p}\), (WA9)--(WA10) give
\[
 \boxed{
 \mathfrak A_{p,a,b}(z)\le\frac{t}{1-D^2t},
 \qquad D^2t<1.
 }
 \tag{WA12}
\]
The part with \(|C|>L\) is at most
\[
 \frac{t(D^2t)^L}{1-D^2t}.
 \tag{WA13}
\]
The sourced bound has the additional factor \(A_X^{1/p}\).
The sufficient threshold in the common convention (WA3) is
\[
 K>512p\,[a+b+2\log24]+4\log2.
 \tag{WA14}
\]

There is also a simultaneous family bound. For a finite set of
possible roots \(\Lambda\), sum over unordered families of
pairwise separated connected subsets of \(\Lambda\). At zero
source, (WA7) and the exponential formula for an unconstrained
collection give
\[
 \sum_{\mathcal F\,\mathrm{compatible}}
  \int\prod_{C\in\mathcal F}
     e^{a|C|}\|\mathsf K_{C,V_C}^{\xi}\|_{\rm TV}
       \,d\nu_{(\cup_CU_C)^c}(\xi)
 \le\exp\left\{|\Lambda|
       \frac{e^{a+b}q}{1-D^2e^{a+b}q}\right\}.
 \tag{WA15}
\]
The empty family contributes one. To prove the bound, apply (WA7)
separately to each family, drop its incompatibility restriction,
and bound \(\sum_Ct^{|C|}\) by \(|\Lambda|t/(1-D^2t)\).
With a source the right side can be replaced by
\(1+A_X(\exp\{\cdots\}-1)\). No multiplication of unconditional
component probabilities occurs.

Equations (WA12) and (WA15) are positive or absolute-mass activity
bounds. They are not claims about a convergent connected expansion
for a logarithm. The common exterior law depends on the family;
that dependence is retained exactly.

## 5. A zero-source interaction and entropy budget

The following estimate applies even when a perturbation is not
already presented as separated conditional kernels. In a finite
cell window \(\Lambda\), put
\(N_B=\sum_{z\in\Lambda}{\bf1}_{B_z}\), and take a real complete
interaction change \(U\) satisfying
\[
 |U|\le bN_B.
 \tag{WA16}
\]
For example, \(U=\sum_CV_C\) over the actual maximal bad
components, with \(|V_C|\le b|C|\), has exactly this property.
Each \(V_C\) can retain arbitrary many-body dependence inside its
component and collar.

The generating identity
\[
 \nu(e^{tN_B})
 =\sum_{I\subseteq\Lambda}(e^t-1)^{|I|}\nu(E_I)
 \le[1+q(e^t-1)]^{|\Lambda|},\qquad t\ge0,
 \tag{WA17}
\]
uses positive coefficients and (WA3). Jensen and
\(\nu N_B\le q|\Lambda|\) then prove the complete normalized
partition-function estimate
\[
 \boxed{
 -bq|\Lambda|
 \le\log\nu(e^U)
 \le|\Lambda|\log[1+q(e^b-1)].
 }
 \tag{WA18}
\]
Thus the free-energy change per cell is paid in the actual law,
even for a strong real nonlinear activity on every bad component.
The bound does not replace the retained critical reference law.

Let \(d\nu_U=e^U d\nu/\nu(e^U)\), and write
\(F(t)=\log\nu(e^{tU})\). Convexity gives
\(F'(1)\le F(2)-F(1)\). Since
\(F(1)\ge-bq|\Lambda|\) and \(F'(0)\ge-bq|\Lambda|\),
\[
 \boxed{
 D(\nu_U\|\nu)+D(\nu\|\nu_U)
 =F'(1)-F'(0)
 \le|\Lambda|\{
   \log[1+q(e^{2b}-1)]+2bq\}.
 }
 \tag{WA19}
\]
This is an entropy-density estimate; total variation in an
arbitrarily large window is not made small by dividing by volume.

If a proposed reference replacement has a proved bound
\(b_n=O(n^2)\), substituting it into (WA18)--(WA19) exposes a cost
\(q e^{O(n^2)}\). A fixed \(K\) does not control that expression
as \(n\) grows. The normalized kernels (WA2)--(WA7) avoid this
cost by retaining the strong action exactly; they do not prove
that the action is perturbatively small. This distinction is
essential for the later critical RG problem. CW10--CW15 give an
explicit surface-order comparison with the specified combinatorial
fiber reference. They do not supply a bound for an arbitrary
hard-posterior or product-alphabet reference.

## 6. Source approximation after component integration

Suppose the exact local sourced weight and its chart approximation
satisfy
\[
 \widehat W_C(u;\xi)=W_C^X(u;\xi)e^{d_C(u,\xi)},
 \qquad |d_C|\le\varepsilon_C.
 \tag{WA20}
\]
For the existing source construction,
\(\varepsilon_C\) is the sum of the BM47 cell errors over the
affected interior factors. There are at most \(4|C|\) such factors
in the stated geometry. The exact and approximate conditional
normalizers differ by a factor in
\([e^{-\varepsilon_C},e^{\varepsilon_C}]\). Therefore their
normalized raw kernels and every restricted label pushforward obey
the inequalities of positive measures
\[
 e^{-2\varepsilon_C}\mathsf K_C^X
 \le\widehat{\mathsf K}_C^X
 \le e^{2\varepsilon_C}\mathsf K_C^X.
 \tag{WA21}
\]
In particular,
\[
 \|\widehat{\mathsf K}_C^X-\mathsf K_C^X\|_{\rm TV}
   \le(e^{2\varepsilon_C}-1)p_C^X.
 \tag{WA22}
\]
For a separated family, put
\(\varepsilon_{\mathcal F}=\sum_{C\in\mathcal F}\varepsilon_C\).
The same inequalities for tensor products and (WA7) give
\[
 \int\left\|
   \bigotimes_C\widehat{\mathsf K}_C^X
    -\bigotimes_C\mathsf K_C^X\right\|_{\rm TV}
  d\nu_{X,U^c}
 \le(e^{2\varepsilon_{\mathcal F}}-1)
       A_Xq^{\sum_C|C|}.
 \tag{WA23}
\]
The same actual sourced exterior is used on both sides. A change
of the exterior marginal is a separate approximation and is not
silently absorbed into (WA23). The full microscopic reconstruction
uses the same exact source-dependent interior decoder in both
experiments, as required in BM49.

If both weights are first restricted to the all-bad branch and
then normalized within that branch, the cells in \(C\) have exact
source functions. Only \(I(C)\setminus C\) contributes error,
giving the companion CW26 improvement to \(3|C|\) cell errors,
and the CW34 refinement to
\(\min\{3|C|,\mathfrak b(C)/2\}\), where \(\mathfrak b(C)\)
counts the exposed coarse nearest-neighbor edges.
For the subprobability mass relative to the full denominator in
(WA20)--(WA23), that denominator also samples good configurations;
the safe bound here retains all \(4|C|\) affected cells.

## 7. Positive truncation and normalized reconstruction

Consider the actual response-record law on a finite cell window
\(\Lambda\). Components refer to the graph induced by that window.
The corresponding full-grid event can also be used, provided the
record contains the additional flags needed to decide that event.
Let \(E_L\) say that every bad component intersecting the window
has size at most \(L\). Set
\[
 \kappa=-\log q-2\log D>0.
 \tag{WA24}
\]
The connected-set estimate from (WA3), with the same deterministic
encoding as in Section 4, gives
\[
 p_X:=\mu_X(E_L^c)
 \le A_X|\Lambda|e^{-\kappa(L+1)}.
 \tag{WA25}
\]
The full-grid choice takes actual connected components and uses
the union bound through each root in \(\Lambda\); it does not
require independently sampled exterior labels. The bad flags are
part of the response record, so \(E_L\) is observable there.

Write \(P_X\) for this actual response law and
\(P_X^{\le L}=P_X(\cdot\mid E_L)\), assuming \(p_X<1\). At the
level of the positive
component representation, this deletes exactly the sectors with
a component larger than \(L\), and normalizes. Direct density
calculation proves
\[
 \boxed{
 \|P_X^{\le L}-P_X\|_{\rm TV}=p_X,
 \qquad
 D(P_X^{\le L}\|P_X)=-\log(1-p_X).
 }
 \tag{WA26}
\]
The reverse relative entropy is infinite when \(p_X>0\).
This direction matters: positive truncation is not a two-sided
finite-KL approximation.

Now let the total BM47 log-source approximation error on the
window be \(\varepsilon=\sum_Q\eta_{{\rm src},Q}\). Make this
comparison first on the old separator record: let \(Q_X\) be
its true sourced law and let \(\widehat Q_X\) be the law obtained
by tilting its true zero-source law by the response-measurable
approximating source function. The latter is implemented by the
zero-source old-record decoder given the response record, exactly
as in BM48--BM49. Since multiplication by \({\bf1}_{E_L}\) is a
common nonnegative response-record weight, BM49 applies also to
\(Q_X(\cdot\mid E_L)\) and
\(\widehat Q_X(\cdot\mid E_L)\). Push these laws to the response
record, calling the second pushforward
\(\widehat P_X^{\le L}\). Then
\[
 \|\widehat P_X^{\le L}-P_X\|_{\rm TV}
       \le p_X+\varepsilon/2,
 \tag{WA27}
\]
and, in the direction that stays finite,
\[
 D(\widehat P_X^{\le L}\|P_X)
       \le\varepsilon^2-\log(1-p_X).
 \tag{WA28}
\]
The entropy identity behind (WA28) is
\(D(Q\|P_X)=D(Q\|P_X^{\le L})-\log P_X(E_L)\)
for \(Q(E_L)=1\). The proof gives these same bounds already on
the old separator record. Appending the same exact source-dependent
interior kernel therefore preserves them. The true sourced
old-record posterior given the response record need not equal the
zero-source decoder; the BM comparison is made before that
pushforward precisely to avoid assuming such equality. No
replacement of the sourced interior kernel by its zero-source
version occurs.

For a bounded source class with \(A_X\le A_*\), a cutoff of order
\(\log(|\Lambda|/\delta)\) makes the first term at most \(\delta\).
This controls a finite physical experiment after a positive
component truncation. It does not make the remaining strong
good-region marginal local or prove scale-uniform RG closure.

## 8. Why the same input cannot pay a connected logarithm

The following example is a logical obstruction to an inference
from (WA3), not a counterexample for the original Ising model.
On \(N\) cell labels choose a hidden parameter \(\Theta\), equal
to \(q\) or \(q/2\) with probability one half each. Conditional
on \(\Theta\), let the bad indicators be independent Bernoulli
variables of that parameter. Then for every set \(I\),
\[
 \mathbb P(E_I)=\tfrac12q^{|I|}
            +\tfrac12(q/2)^{|I|}\le q^{|I|}.
 \tag{WA29}
\]
Thus this field has exactly the joint rarity input used above,
and all the positive summation estimates remain valid. But for
every two distinct labels,
\[
 \operatorname{Cov}({\bf1}_{B_z},{\bf1}_{B_w})
       =\operatorname{Var}\Theta=q^2/16,
 \tag{WA30}
\]
independently of their separation. Its connected two-cell
activity has no summable spatial tail.

The complete bad-fugacity partition function is
\[
 Z_N(z)=\mathbb E\prod_{j=1}^N(1+z{\bf1}_{B_j})
     =\tfrac12(1+qz)^N+\tfrac12(1+qz/2)^N.
 \tag{WA31}
\]
With \(\omega_N=e^{i\pi/N}\), a zero is
\[
 z_N=\frac{\omega_N-1}{q(1-\omega_N/2)},
 \qquad |z_N|=O((qN)^{-1})\longrightarrow0.
 \tag{WA32}
\]
Consequently no volume-independent complex neighborhood of zero
for \(\log Z_N\), and no spatially summable connected logarithmic
activity norm, follows from joint exceptional moments alone.
The actual critical separator law may have more structure, but
that additional structure must control the retained exterior
correlations. It is not supplied by a small one-component mass
or by multiplying those masses.

## 9. Exact scope and next interface

The new deliverable is a complete-label, actual-law weighted
integration module at one fixed common scale. It retains the
strong conditional action, pays all compatible exceptional
component kernels together, gives an explicit connected-size
activity sum, and restores normalized source experiments with
quantified finite-window error.

The unresolved step for directions 5 and 8 is a controlled class
for the exterior/retained critical law that survives a new scale,
or an additional locality estimate for connected activities after
that law is integrated. The full-law conditional posterior given
an arbitrary rare response record has not been assigned a small
activity or a DSS/FKG inequality. Neither a fixed non-Gaussian
response floor nor fixed pure-power normalization follows from
this module.

## Source and derivation record

* [balaban-exceptional-response.md](balaban-exceptional-response.md),
  BE13a--BE18 and BE22: fixed-zero-source labels, actual joint
  exceptional probability, flow coloring, and the local source
  error. These previously written estimates are adopted with
  their original-state Gaussian-domination provenance.
* [balaban-boundary-mode.md](balaban-boundary-mode.md), BM40--BM49:
  the exact response map, retained continuous means, all-record
  source approximation, and decoder scope.
* [balaban-component-weight.md](balaban-component-weight.md):
  the companion derivation of the exact separator conditional
  weight, radius-two separation, and finite-energy surface cost.

The kernel norms, nonlinear partition and entropy budgets,
component-truncation reconstruction, and logical obstruction to
a connected logarithmic expansion are derived above by finite
conditional probability, positivity, and elementary counting.
No public critical-Ising theorem or independent audit is claimed.
