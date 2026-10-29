# A surface information floor after finite response coding

Date: 2026-10-28 (America/Los_Angeles). Continuation from main
`56d8b6748f6528c962bb6f63b45124b61c485f04`. The complete unit ENTRY
was reread. This is an author derivation about the original
nearest-neighbor Ising model, with no claim of independent review,
literature novelty, or a solution of the conformal-limit problem.

## 1. Outcome

The finite response code in
[balaban-response-code.md](balaban-response-code.md) has subarea
entropy and approximates the prescribed bounded smooth source
experiments. Subarea code entropy does not make adjacent microscopic
cell interiors conditionally independent. A quantitative obstruction
can be proved in the original model, without a constructed substitute
measure or an assumption about a constrained posterior.

Let \(A\) and \(B\) be the two \(n\)-by-\(n\) vectors of open-cell
face spins on opposite sides of one separator layer. At inverse
temperature \(\beta>0\), define
\[
 c_\beta=\tfrac12\beta^4\operatorname{sech}^{12}(6\beta)>0.
 \tag{BI1}
\]
For the original zero-field free state, and every finite-valued
response record \(T\),
\[
 \boxed{
 I(A:B)\ge c_\beta n^2,
 \qquad
 I(A:B\mid T)\ge c_\beta n^2-H(T).
 }
 \tag{BI2}
\]
Entropy and relative entropy use natural logarithms. The critical
case is exactly \(\beta=\beta_c\); the proof uses no critical
exponent or scaling assumption.

The conditional mutual information is precisely the minimum average
relative entropy to a product decoder depending on \(T\). A direct
entropy-continuity argument also gives a positive total-variation
floor, so the statement does not rely on the invalid implication
that large relative entropy by itself forces large total variation.

There is a uniform local version with a raw exterior record. Let
\(R\) reveal all spins outside the three-layer slab consisting of
the two faces and their intervening separator face, leaving those
three layers unpinned. Then
\[
 \boxed{
 I(A:B\mid R,T)\ge c_\beta n^2-H(T\mid R).
 }
 \tag{BI3}
\]
The distinction about the intervening layer is essential: if that
layer is itself revealed, the length-two paths used in the proof
are cut by conditioning.

## 2. Exact interface and probabilistic input

Use the ordinary separator of period \(m=n+1\). For neighboring
open cubes in the first coordinate direction, index the interface
by \(v=(j,k)\in\{1,\ldots,n\}^2\), and put
\[
 a_v=(n,j,k),\qquad s_v=(n+1,j,k),\qquad
 b_v=(n+2,j,k).
 \tag{BI4}
\]
Write \(A=(\sigma_{a_v})_v\), \(B=(\sigma_{b_v})_v\), and
\(S_F=(\sigma_{s_v})_v\). Every path \(a_v-s_v-b_v\) consists
of two original nearest-neighbor bonds of strength \(\beta\).
There are \(N=n^2\) different endpoint pairs. The slab in (BI3)
is \(W=\{a_v,s_v,b_v:v\in\{1,\ldots,n\}^2\}\).

The only correlation input is positive association for a
ferromagnetic pair Ising model with arbitrary real one-spin
fields. It is the original FKG theorem: Fortuin--Kasteleyn--Ginibre
(1971), Proposition 1, with the pair-interaction application in
Section 3; the one-body coefficients are unrestricted there.
Pinning any collection of original spins preserves this class.
The [primary paper](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf)
was consulted at this scope.

All uses below are in ordinary spin-pinned pair models. No FKG
property is assigned to conditioning on the finite response code
\(T\). The latter can impose complicated nonlinear constraints;
it enters only through general information identities.

## 3. A uniform covariance through one original separator spin

Consider one path \(a-s-b\), and pin any set of other original
spins that excludes \(a,s,b\). This includes pinning previously
listed spins of \(A\). In a finite box, condition further on all
spins outside the triplet. The remaining law is exactly
\[
 \pi(a,s,b)\propto
 \exp\{\beta as+\beta sb+h_a a+h_s s+h_b b\},
 \tag{BI5}
\]
where
\[
 |h_a|,|h_b|\le5\beta,
 \qquad |h_s|\le4\beta.
 \tag{BI6}
\]
These bounds count the original incident bonds; fixed neighboring
spins do not produce arbitrarily large fields. Boundary vertices
with fewer neighbors only improve the bounds.

Given \(s\), the two endpoints are independent, and
\[
 E_\pi[a\mid s]=\tanh(h_a+\beta s)=u_a+d_as,
 \qquad
 d_a=\tfrac12[\tanh(h_a+\beta)-\tanh(h_a-\beta)].
 \tag{BI7}
\]
The same formula holds for \(b\). Since all arguments in the
defining integrals lie in \([-6\beta,6\beta]\),
\[
 d_a,d_b\ge\beta\operatorname{sech}^2(6\beta).
 \tag{BI8}
\]
After summing the endpoints, the effective field of \(s\) is
\[
 h_s^{\rm eff}=h_s
 +\tfrac12\log\frac{\cosh(h_a+\beta)}{\cosh(h_a-\beta)}
 +\tfrac12\log\frac{\cosh(h_b+\beta)}{\cosh(h_b-\beta)}.
 \tag{BI9}
\]
Each logarithmic half-ratio has absolute value at most \(\beta\),
by integrating the derivative \(\tanh\) of \(\log\cosh\). Thus
\(|h_s^{\rm eff}|\le6\beta\), and
\[
 \operatorname{Var}_\pi(s)
     =\operatorname{sech}^2(h_s^{\rm eff})
     \ge\operatorname{sech}^2(6\beta).
 \tag{BI10}
\]
Conditional independence given \(s\) now gives the exact identity
and uniform lower bound
\[
 \operatorname{Cov}_\pi(a,b)
   =d_ad_b\operatorname{Var}_\pi(s)
   \ge\beta^2\operatorname{sech}^6(6\beta)=:\gamma_\beta.
 \tag{BI11}
\]

This bound survives undoing the last conditioning. Let \(C\)
be the original spin-pin record, and \(\Omega\) the remaining
outside-triplet spins. The law of total covariance is
\[
 \begin{aligned}
 \operatorname{Cov}(a,b\mid C)
 &=E[\operatorname{Cov}(a,b\mid C,\Omega)\mid C]\\
 &\quad+\operatorname{Cov}(m_a(\Omega),m_b(\Omega)\mid C),
 \end{aligned}
 \tag{BI12}
\]
where \(m_a(\omega)=E[a\mid C,\Omega=\omega]\), and similarly
for \(m_b\). Both functions are increasing in every unpinned
outside spin. To see this directly, an outside-spin increase
increases one or more of the fields in (BI5); derivatives of
endpoint means with respect to those fields are nonnegative
spin covariances by finite-model FKG. The outside marginal under
the ordinary pinned model is associated, so the second line of
(BI12) is nonnegative. Therefore
\[
 \boxed{\operatorname{Cov}(a,b\mid C)\ge\gamma_\beta.}
 \tag{BI13}
\]

For the infinite free state, first prove (BI13) in free finite
boxes containing every spin in the finite pin record. Finite
energy gives positive probability to every such pin assignment.
The joint finite-spin probabilities and their conditional ratios
converge to those of the prescribed free state. The uniform
constant therefore passes to that limit. No uniqueness assumption
or quantitative long-range mixing theorem is needed.

For (BI3), instead condition on the entire raw exterior
\(R=\sigma_{W^c}\). The DLR kernel in \(W\) is a finite ordinary
pair Ising model for every raw exterior, with the same degree and
field bounds. The preceding argument runs inside that kernel,
uniformly over the exterior. It does not average a possibly
unassociated hard response posterior.

## 4. Sum the original paths by the information chain rule

For binary \(a,b\in\{-1,1\}\), let \(P\) be their joint law and
\(P_aP_b\) the product of their marginals. The four differences
between their probability tables have absolute value
\(|\operatorname{Cov}(a,b)|/4\). Consequently
\[
 \|P-P_aP_b\|_{\rm TV}
       =\tfrac12|\operatorname{Cov}(a,b)|.
 \tag{BI14}
\]
The elementary relative-entropy inequality
\(D(P\|Q)\ge2\|P-Q\|_{\rm TV}^2\) then gives
\[
 I(a:b)\ge\tfrac12\operatorname{Cov}(a,b)^2.
 \tag{BI15}
\]
For completeness, the inequality used here follows by grouping
the atoms where \(P\ge Q\) and applying the log-sum inequality.
The resulting Bernoulli relative entropy has second derivative
\(1/[x(1-x)]\ge4\) in its first parameter and vanishes with
zero derivative when its parameters coincide. Integrating twice
gives the stated constant. Thus (BI15) requires no specialized
Ising information theorem.

Order the \(N\) face sites and write \(A_{<i}\) for the previously
listed spins. Conditioning on \(A_{<i}\) is precisely an ordinary
spin-pin operation, and does not pin \(a_i,s_i,b_i\). Hence
(BI13)--(BI15) imply
\[
 I(a_i:b_i\mid A_{<i})\ge\gamma_\beta^2/2=c_\beta.
 \tag{BI16}
\]
The chain rule and nonnegativity of conditional mutual information
now yield
\[
 \begin{aligned}
 I(A:B)
 &=\sum_{i=1}^{N}I(a_i:B\mid A_{<i})\\
 &\ge\sum_{i=1}^{N}I(a_i:b_i\mid A_{<i})
 \ge c_\beta N.
 \end{aligned}
 \tag{BI17}
\]
No independence between different paths is asserted. Their
tangential bonds and all correlations in the rest of the system
remain present throughout the conditional chain.

For each fixed raw exterior \(R=r\), the same calculation in the
three-layer DLR kernel proves
\[
 I(A:B\mid R=r)\ge c_\beta N.
 \tag{BI18}
\]
Equation (BI18) is a separate conditional theorem. The unconditional
bound (BI17) is not inferred by incorrectly assuming that mutual
information is monotone under arbitrary extra conditioning.

## 5. A finite code cannot remove the surface floor

For any finite-valued record \(T\), regardless of its dependence
on other spins or on the two faces, the chain rule gives
\[
 I(A:B\mid T)
   =I(A:B)+I(A:T\mid B)-I(A:T)
   \ge I(A:B)-H(T).
 \tag{BI19}
\]
Combined with (BI17), this proves (BI2). Conditionally on \(R\),
the same identity and (BI18) prove (BI3). A countable record of
finite entropy is permitted by the same argument.

Take now the joint BRQ record of a fixed number of neighboring
cells, with its common logarithmic \(K_n,J_n\) schedule. The true
zero-source entropy, including the rare full-boundary branches,
satisfies
\[
 H(T)=n^{o(1)}=o(n^2)
 \tag{BI20}
\]
by BRQ17--BRQ23 and entropy subadditivity. Thus the exact original
critical state obeys
\[
 \liminf_{n\to\infty}\frac{I(A:B\mid T)}{n^2}
       \ge c_{\beta_c}>0.
 \tag{BI21}
\]
The conditional version with \(R\) has the same conclusion, since
\(H(T\mid R)\le H(T)\). This holds under the actual distribution
of all code values, including the exceptional branch. It does
not require a per-label FKG property or a uniform bound on the
probability of any individual codeword.

More generally, any code eliminating this floor must spend
surface-order information: if \(I(A:B\mid T)=o(n^2)\), then
\[
 \liminf_{n\to\infty}\frac{H(T)}{n^2}\ge c_{\beta_c}.
 \tag{BI22}
\]
This is a necessary condition for microscopic conditional
independence, not for faithful smooth source experiments.

## 6. Exact relative-entropy cost of product reconstruction

Let \(P\) be the actual law of \((A,B,T)\), and let
\(Q_A^t,Q_B^t\) be arbitrary candidate probability kernels. Keeping
the actual code marginal, form
\[
 Q(da,db,dt)=P_T(dt)Q_A^t(da)Q_B^t(db).
 \tag{BI23}
\]
Direct expansion of the logarithm proves
\[
 \begin{aligned}
 D(P\|Q)
 &=I_P(A:B\mid T)\\
 &\quad+E_{P_T}D(P_{A\mid T}\|Q_A^T)
       +E_{P_T}D(P_{B\mid T}\|Q_B^T).
 \end{aligned}
 \tag{BI24}
\]
The identity includes the value \(+\infty\) if a candidate
assigns zero probability to an actual atom. Choosing the actual
conditional marginals attains the minimum. Therefore
\[
 \boxed{
 \inf_{Q_A,Q_B}D(P_{ABT}\|P_TQ_AQ_B)
   =I(A:B\mid T)\ge c_\beta n^2-H(T).
 }
 \tag{BI25}
\]
If a candidate also changes the marginal of \(T\), the chain
rule adds \(D(P_T\|Q_T)\); the lower bound survives. Replacing
\(T\) by the joint record \((R,T)\) gives the identical statement
with the lower bound in (BI3).

A decoder that samples the two entire open-cell configurations
independently given \(T\) has a product face marginal of the form
(BI23). Data processing therefore gives the same lower bound for
its complete joint reconstruction relative entropy. This does
not exclude a local decoder retaining a genuine coupled strong
interaction across the separator.

## 7. A total-variation floor proved independently of large KL

For a fixed code value \(t\), write
\[
 \delta_t=\|P_{AB\mid t}-Q_A^tQ_B^t\|_{\rm TV}.
 \tag{BI26}
\]
There are at most \(2^N\) configurations in each face alphabet.
Couple \((A,B)\) under \(P_{AB\mid t}\) and \((A',B')\) under
\(Q_A^tQ_B^t\) so that the pair mismatch event has probability
\(\delta_t\). The same event makes both marginal pairs agree
on its complement. If two variables with alphabet size \(d\)
agree outside an event of probability \(\delta\), the elementary
conditional-entropy bounds in both directions give
\[
 |H(U)-H(U')|\le h_2(\delta)+\delta\log d.
 \tag{BI27}
\]
Indeed, condition on the mismatch event and the other variable;
the event costs at most \(h_2(\delta)\) and a variable on that
event costs at most \(\log d\). This proof works for the same
pair mismatch event even if a particular marginal happens to
agree on part of that event. It is valid for all
\(0\le\delta\le1\).

Apply (BI27) to the two marginals and the joint pair. The product
candidate has zero mutual information, so
\[
 I(P_{AB\mid t})
    \le4N(\log2)\delta_t+3h_2(\delta_t).
 \tag{BI28}
\]
Let \(\overline\delta=E_{P_T}\delta_T\). Concavity of binary
entropy and (BI2) imply
\[
 c_\beta N-H(T)
 \le4N(\log2)\overline\delta+3h_2(\overline\delta).
 \tag{BI29}
\]
In particular,
\[
 \boxed{
 \overline\delta
   \ge\frac{[c_\beta N-H(T)-3\log2]_+}{4N\log2}.
 }
 \tag{BI30}
\]
For the same code marginal as in (BI23),
\(\|P-Q\|_{\rm TV}=\overline\delta\). The BRQ code therefore
has the uniform asymptotic obstruction
\[
 \boxed{
 \liminf_{n\to\infty}\inf_{Q_A,Q_B}
 \|P_{ABT}-P_TQ_AQ_B\|_{\rm TV}
     \ge\frac{c_{\beta_c}}{4\log2}>0.
 }
 \tag{BI31}
\]
For a different candidate marginal \(Q_T\), insert the intermediate
law \(P_TQ_AQ_B\). Its distance to \(Q_TQ_AQ_B\) is
\(\|P_T-Q_T\|_{\rm TV}\), at most the distance between the full
true and candidate laws. The triangle inequality then gives the
same floor with denominator \(8\log2\), for the augmented law
of \((A,B,T)\).

The full-spin conclusion applies when reconstruction is consistent
with its retained record: \(T\) must equal the advertised code of
the generated spins. Then projecting the spins to \((A,B,T)\)
cannot increase total variation. If a procedure outputs an
unobservable auxiliary variable with a different relation to the
spins, the augmented-law floor is not silently relabeled as a
full-spin floor.

All statements in this section have a version conditioned on
\((R,T)\), using (BI3) and averaging with respect to their actual
joint marginal. They constrain a decoder that is product given
that same record.

## 8. A bounded magnetic-source extension

The proof survives an original real one-spin field with
\(|h_x^{\rm ext}|\le H<\infty\). Ordinary spin conditioning still
preserves ferromagnetism. In (BI6), add \(H\) to each field bound;
then (BI8)--(BI11) become
\[
 \gamma_{\beta,H}
    =\beta^2\operatorname{sech}^6(6\beta+H),
 \qquad
 c_{\beta,H}=\tfrac12\beta^4
                  \operatorname{sech}^{12}(6\beta+H).
 \tag{BI32}
\]
Every preceding conclusion holds with this constant, provided the
entropy of the actual coded record is bounded in that field law.
In particular, the BRQ entropy statement applies to the portion
of its source class having both bounded \(A_X\) and such an
original linear-field representation with bounded coefficients.
Bounded \(A_X\) alone does not turn an arbitrary nonlinear source
tilt into a ferromagnetic pair model, so that larger extension is
not asserted.

## 9. A necessary strong cross-face action

There is a direct zero-source effective-action consequence. Suppose
the true conditional face law has a representation
\[
 P_{AB\mid t}(da,db)
   =Z_t^{-1}e^{J_t(a,b)}Q_A^t(da)Q_B^t(db),
 \tag{BI33}
\]
where \(J_t\) has finite oscillation on the support of the product
reference. Let
\(\operatorname{osc}J_t=\sup J_t-\inf J_t\). Since
\(\inf J_t\le\log Z_t\le\sup J_t\),
\[
 D(P_{AB\mid t}\|Q_A^tQ_B^t)
    =E_{P_{AB\mid t}}J_t-\log Z_t
    \le\operatorname{osc}J_t.
 \tag{BI34}
\]
Combining this inequality with the exact product projection
(BI24)--(BI25) gives
\[
 \boxed{
 E_{P_T}\operatorname{osc}J_T
       \ge c_\beta n^2-H(T).
 }
 \tag{BI35}
\]
Every purely one-face potential can be absorbed into \(Q_A^t\)
or \(Q_B^t\), followed by its own normalization. Consequently
(BI35) holds after any measurable choice of such one-face
counterterms. The remaining cross-face term cannot have an
actual-law averaged oscillation that is \(o(n^2)\) under the
BRQ code.

If the conditional support is not compatible with a product
support, a representation such as (BI33) instead requires a
hard constraint, conventionally \(J_t=-\infty\) on forbidden
pairs. The finite-oscillation claim does not erase that
constraint. In either representation the coupling must remain
part of the strong conditional object. This is a necessary
microscopic action budget, not a lower bound for a macroscopic
connected four-point function.

## 10. Consequence for the constructive interface

The finite response code pays information relevant to a fixed
smooth boundary-source class. The original microscopic interaction
across a cell face still carries at least a fixed positive amount
of mutual information per face site after that coding. The
relative-entropy and total-variation bounds identify what the
exact decoder must retain: a coupled conditional law, or enough
additional latent information to pay a surface-order budget.

This is compatible with the complete collared kernels in
[balaban-component-weight.md](balaban-component-weight.md) and
their actual-law activity estimates in
[balaban-weighted-activity.md](balaban-weighted-activity.md).
Those constructions keep the raw collar and strong local action;
they do not promise product decoding of neighboring interiors.
The result is also compatible with vanishing error for the smooth
source experiments in BRQ13 and BRQ26, which use the exact
conditional decoder rather than the product class excluded here.

The lower bound is microscopic and remains true away from
criticality. It therefore supplies neither a nonzero macroscopic
Binder deficit nor a non-Gaussian conformal limit. Its contribution
is an actual-model constraint on the strong local interaction class
that a constructive coarse-graining scheme must propagate.

## 11. A public independent auxiliary and a stochastic code

Let \(D\) be any standard Borel auxiliary independent of all
original spins under the zero-source law. It may be continuous.
Let \(C\) be a finite or countable code generated from the spins
and \(D\), with finite conditional Shannon entropy \(H(C\mid D)\).
Independence gives \(I(A:B\mid D)=I(A:B)\). Applying (BI19)
conditionally on \(D\), without assigning an entropy to \(D\),
proves
\[
 \boxed{
 I(A:B\mid C,D)\ge c_\beta n^2-H(C\mid D),\qquad
 I(A:B\mid R,C,D)\ge c_\beta n^2-H(C\mid R,D).
 }
 \tag{BI36}
\]
The second inequality uses independence of \(D\) from the entire
spin record, including \(R\). In particular
\(H(C\mid R,D)\le H(C\mid D)\).

All product-decoder statements therefore extend by conditioning on
the joint record \((C,D)\). Specifically,
\[
 \inf_{Q_A,Q_B}
 D(P_{ABCD}\|P_{CD}Q_A^{C,D}Q_B^{C,D})
   =I(A:B\mid C,D)
   \ge c_\beta n^2-H(C\mid D).
 \tag{BI37}
\]
If
\(\overline\delta=E_{P_{CD}}
 \|P_{AB\mid C,D}-Q_A^{C,D}Q_B^{C,D}\|_{\rm TV}\),
the same conditional maximal-coupling proof gives
\[
 \boxed{\overline\delta\ge
 \frac{[c_\beta n^2-H(C\mid D)-3\log2]_+}
      {4n^2\log2}.}
 \tag{BI38}
\]
This is the total-variation distance for the true joint code-and-
auxiliary marginal; a changed marginal has the factor-two
qualification already explained after (BI31). Likewise the
finite-oscillation action in (BI33), now allowed to depend on
\((C,D)\), satisfies
\(E\operatorname{osc}J_{C,D}\ge c_\beta n^2-H(C\mid D)\).
The versions conditioned on \(R\) use (BI36).

For an adaptive grade-plus-one-bit code \(C=(G,B)\),
\[
 H(C\mid D)\le H(G)+\log2.
 \tag{BI39}
\]
Thus a uniformly finite grade entropy gives an \(O(1)\) cost
per cell; a fixed number of neighboring coded cells still removes
only \(O(1)\) from the microscopic surface floor. No differential
entropy or discretization cost of the public auxiliary is used.
Faithful reconstruction of the joint spin-and-public-record
experiment therefore requires the coupled conditional decoder.
The total-variation obstruction concerns that joint experiment;
it is not automatically a lower bound after the public auxiliary
is discarded. This addition makes no claim that the auxiliary
stays independent after an arbitrary auxiliary-dependent tilt.

## Source and derivation record

* Fortuin, Kasteleyn and Ginibre, *Correlation inequalities on some
  partially ordered sets*, Commun. Math. Phys. 22 (1971), 89--103,
  Proposition 1 and Section 3: positive association for ordinary
  ferromagnetic pair models with unrestricted one-body fields.
  [Primary PDF](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf).
* [balaban-response-code.md](balaban-response-code.md),
  BRQ17--BRQ23 and BRQ25--BRQ26: actual entropy and source accuracy
  of the finite local code, including its rare raw-boundary branch.

The three-spin covariance constant, the conditional information
chain, the product-decoder relative-entropy identity, and the
entropy-continuity total-variation estimate are derived in this
note. The use of finite energy and original-spin information is
related in purpose to the previously recorded cut-entropy and
boundary-information bounds; no exclusivity or novelty claim is
made. The new interface is explicitly the coded record and the
two faces separated by one original separator layer.
