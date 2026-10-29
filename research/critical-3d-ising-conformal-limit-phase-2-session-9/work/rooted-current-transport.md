# Transporting the roots of the original current limit

Date: 2026-10-29 (America/Los_Angeles). Twelfth exploration batch.
Starting repository snapshot: `5a8bc8259e5afcd988be58adbaf1f8c40a8467b2`.
The complete unit entry and fixed problem were read. These are
author-level exploratory derivations, without independent review,
formal verification, or a claim of literature priority. The original
conformal-limit problem remains open.

**Thirteenth-batch continuation.** [Collision geometry](rooted-collision-geometry.md),
RG1--RG16, strengthens RT19: either the axial condition or the
face-diagonal condition alone is equivalent to nearest-neighbor
zero avoidance and then to zero avoidance for every fixed pair.
A failed one-edge source extension forces alternating components
along a deterministic line or staircase, which the independent
completion excludes. No vanishing condition itself is proved.
[Contact growth](current-contact-growth.md), CG20--CG24, also
extends the finite parity-deletion mechanism to positive magnetic
contact densities; this is distinct from a collision estimate.

## 1. Advance and boundary

The original-current trace note [TC](trace-current-avoidance.md) left
the nearest-neighbor and axial two-root avoidance probabilities as
separate sufficient conditions. This note makes their relation more
precise without assuming either probability vanishes.

* The inherited fixed-displacement ratio limit
  \(G(b,y)/G(a,y)\to1\) is recovered directly from the original current
  IIC theorem and a local current-count identity. It was already
  contained in MS3 with \(\lambda_{\sigma_b}=1\); it is not registered
  here as a new spin-matching theorem.
* Parity-path source transport has an explicit bounded density in the
  rooted limiting law. It applies to global measurable events after a
  cylinder-law extension, with the effect on connectivity kept explicit.
* If two nearest-neighbor rooted currents connect almost surely, then
  the same holds for every pair of fixed roots. Conversely, it suffices
  that both axial-distance-two and face-diagonal root pairs connect
  almost surely. RG1 in the continuation above now proves that
  either condition alone suffices; the original RT19 proof below
  records the earlier joint condition.
* An edge incident to a rooted current has exactly a
  \(\operatorname{Poisson}(\beta_c)\) count marginal. This gives stronger
  constant upper bounds for avoidance, but no vanishing factor.

Write \(\beta=\beta_c\), \(t=\tanh\beta\), and \(p=t^2\).
All currents, correlations and limiting laws below refer to the
specified nearest-neighbor hard-spin model and its free-volume
prescription. In particular, there is no added sourceless current.

The public input is Panis, [*The incipient infinite cluster of the
FK-Ising model in dimensions \(d\ge3\) and the susceptibility of the
high-dimensional Ising model*][P], Theorem 3.1: original sourced
currents have an all-direction local limit when their remote endpoints
go to infinity, and each displayed root connects to infinity in its
own current. Theorem 2.5 supplies the inner/exterior mixing used in
TC15. We use neither the \(d\ge4\) assertions of Proposition 3.3 nor
the paper's \(d>4\) global-avoidance localization.

## 2. A fixed-shift ratio limit from a root edge

The conclusion of this section is already a special case of the
original-model odd projection adopted in
[matched scalar response](matched-scalar-response.md), MS3--MS5.
The direct count proof records exactly the normalization needed for
the source-transport law and the Poisson marginal below.

Let \(e=\{a,b\}\) be a nearest-neighbor edge. In a finite free graph,
lowering its current count by one gives the exact identity

\[
\mathbb E_H^{ay}n_e
 =\beta\,\frac{Z_H^{by}}{Z_H^{ay}}
 =\beta\,\frac{G_H(b,y)}{G_H(a,y)}.
\tag{RT1}
\]

For every fixed finite edge set \(F\) and \(s>0\), there is a constant
\(C_{F,s,\beta}\) independent of the graph and source set such that

\[
\mathbb E_H^A\exp\!\left(s\sum_{e\in F}n_e\right)
 \le C_{F,s,\beta}.
\tag{RT2}
\]

Indeed, conditional on the parity graph, the edge counts are
independent Poisson weights restricted to their prescribed parity.
The one-edge exponential moment is either
\(\cosh(\beta e^s)/\cosh\beta\) or
\(\sinh(\beta e^s)/\sinh\beta\). Their maximum gives RT2.
This is the same source-uniform count estimate used in CD5--CD7 of
[the current dipole note](stress-vector-current-dipole.md).

Exhaust the finite graph in RT1. Next use the all-direction local
current limit and RT2 to pass its first moment to the limit. Thus

\[
\frac{G(b,y)}{G(a,y)}\longrightarrow
 r(a,b):=\beta^{-1}\mathbb E^{a\infty}n_{\{a,b\}}.
\tag{RT3}
\]

The ratio is bounded between \(G(a,b)\) and \(G(a,b)^{-1}\), by
the second Griffiths inequality, so its limit is positive and finite.
The lattice reflection interchanging \(a\) and \(b\) preserves the
critical free law and sends the rooted current limit at \(a\) to the
one at \(b\). Its remote endpoint still tends to infinity. Consequently
\(r(a,b)=r(b,a)\). On the other hand, applying RT3 to the reciprocal
ratio gives \(r(a,b)r(b,a)=1\). Hence both are one.

Telescoping along a fixed finite nearest-neighbor path gives

\[
\boxed{\lim_{|y|\to\infty}\frac{G(b,y)}{G(a,y)}=1
       \quad\text{for every fixed }a,b\in\mathbb Z^3.}
\tag{RT4}
\]

The limit is uniform outside sufficiently large endpoint boxes:
otherwise a sequence of violating endpoints would contradict the
all-direction limit just proved. A finite collection of displacements
can be handled uniformly. This is a fixed-displacement statement;
RT4 supplies no rate and does not permit a displacement increasing
with \(|y|\).

## 3. Exact root-edge count and parity marginals

For the same edge incident to \(a\), lowering its count by an integer
\(k\ge0\) yields

\[
\mathbb E^{ay}(n_e)_k
 =\beta^k
 \begin{cases}
 1,&k\text{ even},\\
 G(b,y)/G(a,y),&k\text{ odd},
 \end{cases}
\qquad (n)_k=n(n-1)\cdots(n-k+1).
\tag{RT5}
\]

RT2 permits passage of every factorial moment to the rooted limit.
RT4 makes all of them equal to \(\beta^k\). The same exponential
bound identifies the probability generating function in a neighborhood
of one, hence the complete marginal law:

\[
\boxed{n_{\{a,b\}}\ \text{under }\mathbb P^{a\infty}
                     \ \sim\operatorname{Poisson}(\beta).}
\tag{RT6}
\]

In particular, for \(\zeta=\{e:n_e\text{ is odd}\}\),

\[
\mathbb P^{a\infty}(n_e=0)=e^{-\beta},\qquad
\mathbb P^{a\infty}(e\in\zeta)
 =\frac{1-e^{-2\beta}}2=\frac{t}{1+t}.
\tag{RT7}
\]

Distinct incident edges are **not asserted independent**: their
parities have odd total degree at \(a\). In dimension three, the
exact mean parity degree and its elementary branching bound are

\[
\mathbb E^{a\infty}\deg_\zeta(a)=\frac{6t}{1+t},\qquad
\mathbb P^{a\infty}(\deg_\zeta(a)\ge3)
 \le\frac12\left(\frac{6t}{1+t}-1\right).
\tag{RT8}
\]

The parity degree belongs to \(\{1,3,5\}\), which proves the second
inequality. This local identity does not imply a one-ended cluster
or a bound on its encounters with another rooted current. The two
oppositely oriented root-edge counts also have equal means, so the
current dipole \((n_{a,a+e_j}-n_{a,a-e_j})/(2\beta)\) has exactly
zero rooted mean. The signed distant-source response of that dipole
still requires a separate estimate.

## 4. A bounded-density source change on the full parity law

The bounded parity insertion itself is inherited from MS5 and its
frozen source. Here its source-change density and extension to the
full sigma algebra are written explicitly for the new avoidance
comparisons.

Let \(\nu_a\) be the parity projection of \(\mathbb P^{a\infty}\).
For a fixed simple lattice path \(\gamma:a\to b\), define
\(S_\gamma\zeta=\zeta\mathbin\triangle E(\gamma)\) and
\(m=|E(\gamma)|\). In a finite graph, parity configurations with
sources \(A\) have weights proportional to \(t^{|\zeta|}\).
The path flip changes \(\{a,y\}\) to \(\{b,y\}\), and its exact
density at the target parity graph \(\eta\) is

\[
\frac{d(S_\gamma)_*\nu_{H}^{ay}}{d\nu_H^{by}}(\eta)
 =\frac{G_H(b,y)}{G_H(a,y)}
      t^{m-2|\eta\cap E(\gamma)|}.
\tag{RT9}
\]

First exhaust the graph with fixed endpoints; next send \(y\) to
infinity. On cylinder events this uses only local convergence and
RT4, with a uniformly bounded local density. Equality of the resulting
probability measures on cylinders extends it to the full product
sigma algebra. Therefore

\[
\boxed{\frac{d(S_\gamma)_*\nu_a}{d\nu_b}(\eta)
       =t^{m-2|\eta\cap E(\gamma)|},\qquad
 t^m\le\frac{d(S_\gamma)_*\nu_a}{d\nu_b}\le t^{-m}.}
\tag{RT10}
\]

This extension is why RT10 may be applied below to a global
nonconnection event. It does not assert convergence of the global
nonconnection probabilities of finite-endpoint currents.

For two independent rooted currents, use the exact support coupling
TC5--TC6:

\[
U=\zeta_1\cup\zeta_2\cup\mathcal B,
\qquad
(\zeta_1,\zeta_2,\mathcal B)
 \sim Q_{a,b}:=\nu_a\otimes\nu_b\otimes\operatorname{Ber}(p)^E.
\tag{RT11}
\]

All unmarked parity components are included. The independent
Bernoulli completion describes the even counts of these same two
currents; it is not an additional current. The finite-window
couplings extend consistently to this full support law.

For paths \(\gamma_1:a\to u\), \(\gamma_2:b\to v\), let
\(m=|\gamma_1|+|\gamma_2|\) and
\(F=E(\gamma_1)\cup E(\gamma_2)\). Flip the respective parity
paths and force every completion edge in \(F\) to be present. The
pushforward measure has density at most
\(t^{-m}p^{-|F|}\) relative to \(Q_{u,v}\). The parity bound is
RT10; forcing finitely many independent Bernoulli variables to one
has density \(p^{-|F|}\mathbf1_{\{\mathcal B|_F=1\}}\).
Thus if a measurable event \(A\) is mapped entirely into an event
\(D\) under this operation, then

\[
Q_{u,v}(D)\ge t^m p^{|F|}Q_{a,b}(A).
\tag{RT12}
\]

The effect of the operation on the union is exactly
\(U\mapsto U\cup F\): forcing the completion prevents a flipped
parity edge from disappearing. Therefore RT12 can preserve
avoidance only when the added paths do not join the two original
root components. Arbitrary root paths do not satisfy that condition.

## 5. Nearest-neighbor connection controls every fixed displacement

Define, for distinct roots,

\[
\theta(a,b):=Q_{a,b}(a\not\leftrightarrow b\text{ in }U),
\qquad \theta(a,a):=0,
\qquad \theta_{\rm nn}:=\theta(0,e_1).
\tag{RT13}
\]

Translations, cubic symmetries, and exchange of the currents have
their usual actions on these quantities. In particular every
nearest-neighbor pair has avoidance probability \(\theta_{\rm nn}\).

**Proposition.**

\[
\boxed{\theta_{\rm nn}=0
       \quad\Longrightarrow\quad
       \theta(a,b)=0\text{ for every fixed pair }a,b.}
\tag{RT14}
\]

**Proof.** We prove the contrapositive. Suppose
\(Q_{a,b}(a\not\leftrightarrow b)>0\), and fix a deterministic
simple lattice path \(x_0=a,x_1,\ldots,x_k=b\).
For each avoiding sample, let \(C_b\) be the complete union component
of \(b\), and let \(j\ge1\) be the first index with \(x_j\in C_b\).
The prefix \(\gamma_1=(x_0,\ldots,x_{j-1})\) has no vertex in
\(C_b\). There is a finite occupied union path \(\gamma_2\) from
\(b\) to \(x_j\) wholly inside \(C_b\); select a simple one.

There are finitely many possible \(j\) and countably many choices
of \(\gamma_2\). Hence some fixed pair \((j,\gamma_2)\) occurs on
a measurable avoiding event \(A\) of positive probability. Apply
RT12 with target roots \(u=x_{j-1}\) and \(v=x_j\).
Opening the prefix can merge the component of \(a\) with other
components outside \(C_b\), but cannot reach \(C_b\). The second
path is already occupied within \(C_b\). The new union is precisely
\(U\cup E(\gamma_1)\), so its roots \(u,v\) remain disconnected.
RT12 implies
\(\theta(u,v)\ge t^m p^{|F|}Q_{a,b}(A)>0\). They are nearest
neighbors, and therefore \(\theta_{\rm nn}>0\). This proves RT14.
\(\square\)

The constants depend on the selected finite occupied path. This
argument proves a null-event implication, not a uniform quantitative
bound on \(\theta(a,b)\) in terms of \(\theta_{\rm nn}\). No limit
of global connection events was exchanged in the proof.

## 6. Deleting one root parity edge and the two distance-two gates

There is a simpler one-edge operation that pays a useful inequality.
For \(e=\{a,u\}\), consider an avoiding sample in \(Q_{a,b}\)
with \(e\in\zeta_1\). Toggle this edge in \(\zeta_1\), leaving
the completion unchanged. The target roots are \(u,b\). The union
can only lose the edge \(e\); it cannot gain an edge. Since \(u\)
belonged to the original component of \(a\), it remains disconnected
from \(b\) after the deletion.

At a target parity graph with \(e\notin\zeta_1\), RT10's density
is exactly \(t\). More explicitly, with all connections on the
right evaluated in the target union,

\[
\begin{split}
&Q_{a,b}(a\not\leftrightarrow b,\ e\in\zeta_1)\\
&\quad=t\,Q_{u,b}
 (u\not\leftrightarrow b,\ a\not\leftrightarrow b,
                        \ e\notin\zeta_1)
 \le t\,\theta(u,b).
\end{split}
\tag{RT15}
\]

For the equality, the inverse operation adds \(e\). It preserves
avoidance exactly when both \(u\) and \(a\) are outside the target
component of \(b\), as recorded explicitly. Every rooted parity
graph has odd degree at its root. Summing RT15 over root neighbors
therefore gives

\[
\boxed{\theta(a,b)\le
 \mathbb E_{Q_{a,b}}
 [\deg_{\zeta_1}(a)\mathbf1_{\{a\not\leftrightarrow b\}}]
 \le t\sum_{u:\,u\sim a}\theta(u,b).}
\tag{RT16}
\]

This is an actual inequality for the original rooted avoidance
function, not a comparison with random-walk intersection probabilities.
Its coefficient does not yield a contraction: \(6t>1\) is allowed,
and RT8 only forces \(t\ge1/5\).

Put

\[
\theta_{\rm ax}=\theta(0,2e_1),\qquad
\theta_{\rm diag}=\theta(0,e_1+e_2).
\tag{RT17}
\]

For \((a,b)=(0,e_1)\), one neighbor is \(b\), one is \(-e_1\),
and four are perpendicular neighbors. Cubic symmetry in RT16 gives

\[
\boxed{\theta_{\rm nn}\le
                  t(\theta_{\rm ax}+4\theta_{\rm diag}).}
\tag{RT18}
\]

Together with RT14 this establishes

\[
\boxed{\theta_{\rm nn}=0
\quad\Longleftrightarrow\quad
 (\theta_{\rm ax}=0\ \text{and}\ \theta_{\rm diag}=0)
\quad\Longleftrightarrow\quad
 \theta(a,b)=0\text{ for every fixed }a,b.}
\tag{RT19}
\]

The axial and face-diagonal distances are precisely the pair shapes
appearing in the actual vertex/plaquette tensor array, although RT19
concerns their positive current avoidance probabilities, not a signed
tensor cancellation. In particular, the extra diagonal condition
cannot be discarded from the displayed argument.

## 7. Improved constant bounds, with no deficit claimed

Under \(Q_{a,b}\) for neighboring roots, each independent current
has a \(\operatorname{Poisson}(\beta)\) count on their common edge,
by RT6. Avoidance requires that both counts be zero. Therefore

\[
\boxed{\theta_{\rm nn}\le e^{-2\beta}.}
\tag{RT20}
\]

For either a distance-two axial or face-diagonal pair, choose a
two-edge path \((a,v,b)\). The first current has a Poisson count on
\(\{a,v\}\), the second on \(\{v,b\}\), and these two counts
are independent because they belong to different currents. Their
simultaneous positivity connects the roots, giving

\[
\boxed{\max(\theta_{\rm ax},\theta_{\rm diag})
       \le 1-(1-e^{-\beta})^2.}
\tag{RT21}
\]

No independence between two edges of the same current was used.
TC15's one-sided two-window argument now gives the stronger
unconditional asymptotic axial Wick constant

\[
\limsup_{|y|\to\infty}\frac{C_\tau(y)}{\mathcal W_\tau(y)}
 \le[1-(1-e^{-\beta})^2]^2<1.
\tag{RT22}
\]

The corresponding nearest-neighbor energy covariance, divided by
its complete two-crossed-pair Wick sum, has limsup at most
\(e^{-4\beta}\). These are asymptotic constants, obtained with
the order of limits in TC15. TC8 remains the explicit bound uniform
in separated finite-box endpoint configurations. Neither estimate
is an \(o(1)\) improvement or proves \(\chi_\tau(R)=o(R)\).

## 8. Consequences and the next unresolved estimate

The new condition RT19 consolidates several interfaces:

* If \(\theta_{\rm nn}=0\), every fixed pair displacement has zero
  rooted avoidance, including all the actual stress pair shapes.
* If \(\theta_{\rm ax}=\theta_{\rm diag}=0\), RT18 supplies
  \(\theta_{\rm nn}=0\). TC28--TC29 then remove every fixed centered
  local-even \(a^2\) field, including its moments and the joint source
  comparisons on the stated neighborhoods. Only the magnetic part
  of those joint comparisons uses M0.
* The weaker single condition \(\theta_{\rm ax}=0\) retains its
  previously proved trace-susceptibility and one-tensor mean-source
  consequences, TC18 and TC26.

The unresolved task is still to prove one of these collision
conditions, or to prove the weaker weighted avoidance deficit TC12
directly. RT4's qualitative ratio limit does not pay a derivative
enhanced by the macroscopic scale. RT10's bounded source density
does not preserve a connection event under arbitrary path insertion.
These are the two main ways an apparent root-transport shortcut
would exceed the demonstrated statements.

The complete conditional stress hierarchy of
[RH](retained-stress-hierarchy.md) remains available without any of
the zero-avoidance hypotheses above. Nothing here supplies its
signed Ward estimate, constructs a continuum stress tensor, chooses
a pure-power magnetic normalization, or establishes the original
full conformal-limit proposition.

[P]: https://arxiv.org/html/2406.15243v2
