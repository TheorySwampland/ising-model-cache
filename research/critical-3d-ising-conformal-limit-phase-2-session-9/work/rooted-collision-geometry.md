# One microscopic collision condition controls all fixed roots

Date: 2026-10-29 (America/Los_Angeles). Thirteenth exploration batch.
Starting repository snapshot: `2b532354e5aa6f78bc9cc850e06634421e28062e`.
The unit entry was reread in full. These are author-level exploratory
derivations, without independent review, formal verification, or a
claim of literature priority. The original conformal-limit problem
remains open.

## 1. New conclusion

The earlier [root transport note](rooted-current-transport.md), RT19,
required both the axial and face-diagonal rooted collision conditions
to recover the nearest-neighbor condition. Either one alone suffices:

\[
\boxed{
\theta_{\rm ax}=0
\quad\Longleftrightarrow\quad
\theta_{\rm diag}=0
\quad\Longleftrightarrow\quad
\theta_{\rm nn}=0
\quad\Longleftrightarrow\quad
\theta(a,b)=0\text{ for every fixed }a,b.}
\tag{RG1}
\]

These probabilities are those of the original two independent
critical current limits, with no added current. Their vanishing is
still unproved. RG1 does not assert that the weaker weighted trace
deficit TC12 is equivalent to one of these rooted conditions.

The new mechanism uses finite source transport only where the added
edge preserves root separation. If the transport always fails, it
forces the two components to alternate along a predetermined infinite
line or staircase. Every edge of that deterministic path must then
be absent from the independent completion of the same two currents,
an event of probability zero. There is no need to reroute arbitrarily
many boundary strands through a three-dimensional box.

## 2. Original-current framework

Write \(\beta=\beta_c\), \(t=\tanh\beta\), and \(p=t^2\).
Let \(\nu_a\) be the parity projection of the original rooted current
law \(\mathbb P^{a\infty}\). As in RT11, use the exact support law

\[
Q_{a,b}=\nu_a\otimes\nu_b\otimes\operatorname{Ber}(p)^E,
\qquad U=\zeta_1\cup\zeta_2\cup\mathcal B.
\tag{RG2}
\]

The complete parity configurations include all unmarked components.
The Bernoulli variables encode the even part of these same two
currents. For \(a\ne b\), set

\[
\theta(a,b)=Q_{a,b}(a\not\leftrightarrow b\text{ in }U),
\qquad
\theta_{\rm nn}=\theta(0,e_1),\quad
\theta_{\rm ax}=\theta(0,2e_1),\quad
\theta_{\rm diag}=\theta(0,e_1+e_2).
\tag{RG3}
\]

Translations, cubic symmetries and exchange of the two currents
preserve the corresponding probabilities. The existence of the
rooted laws is the original-Ising, dimension-three scope of Panis's
[Theorem 3.1][P], adopted in TC and RT. The exact bounded parity
source density is RT10. In particular, if finite paths of total
length \(m\) move roots \((a,b)\) to \((u,v)\), and their union
has edge set \(F\), flipping their respective parities and forcing
\(\mathcal B|_F=1\) has density at most \(t^{-m}p^{-|F|}\)
relative to \(Q_{u,v}\). If it sends an event \(A\) into \(D\),
then

\[
Q_{u,v}(D)\ge t^m p^{|F|}Q_{a,b}(A).
\tag{RG4}
\]

This is RT12 on the complete sigma algebra. Its proof first proves
the bounded density for cylinder laws, then extends equality of
the probability measures. It does not exchange a global connection
event with a local weak limit.

## 3. A one-edge extension principle

Let \(\mathcal D\subset\mathbb Z^3\setminus\{0\}\) be a set of
displacements for which \(\theta(0,d)=0\). Consider \(Q_{a,b}\)
and the event that its root components \(A=C_a(U)\) and
\(B=C_b(U)\) are distinct. Then, almost surely on that event,

\[
\boxed{
u\in A,\quad v\in B,\quad w\sim v,\quad w-u\in\mathcal D
\quad\Longrightarrow\quad w\in A.}
\tag{RG5}
\]

The same statement holds with \(A\) and \(B\) exchanged and the
appropriate reflected displacement. When \(\mathcal D\) is a
cubic orbit, all needed reflections are automatic.

**Proof.** Suppose the event on the left of RG5 together with
\(w\notin A\) has positive probability for some fixed \(u,v,w\).
There is an occupied finite union path \(\pi_A:a\to u\) inside
\(A\), and an occupied finite union path \(\pi_B:b\to v\)
inside \(B\). There are countably many finite path choices, so
some fixed pair of simple paths occurs on a positive-probability
subevent.

Open the edge \(\{v,w\}\) in the completion, and force the
completion on the two chosen paths. The existing path edges do
not enlarge the union. Because \(w\notin A\), the new edge only
joins \(B\) to itself or to a component different from \(A\).
Thus \(A\) remains separated from the new component containing
\(w\). Toggle \(\zeta_1\) along \(\pi_A\), and toggle
\(\zeta_2\) along a loop-erased version of
\(\pi_B\) followed by \(\{v,w\}\). The forced completion
prevents a toggled occupied edge from disappearing. The final
union is the original union with at most the edge \(\{v,w\}\)
added, and its new roots \(u,w\) are disconnected.

RG4 gives positive probability to avoidance under \(Q_{u,w}\),
contrary to \(\theta(u,w)=\theta(0,w-u)=0\). Thus the stated
event is null. Finally, the vertex triples and finite path choices
form countable sets. Removing their union of null exceptions proves
RG5 simultaneously for all triples in an avoiding sample.
\(\square\)

The condition \(w\notin A\) is essential to the construction.
An arbitrary inserted path might connect the components and would
give no avoidance comparison. RG5 records precisely the remaining
geometry when the legitimate local extension cannot occur.

## 4. A deterministic path turns the obstruction into a null event

Consider a deterministic infinite nearest-neighbor path
\((x_k)_{k\ge0}\) with \(x_0=0\), \(x_1=e_1\), and infinitely
many distinct edges. Assume

\[
x_{k+1}-x_{k-1}\in\mathcal D\qquad(k\ge1),
\tag{RG6}
\]

and that \(\mathcal D\) is symmetric under sign changes needed
when exchanging the two components. Under \(Q_{0,e_1}\), suppose
the roots avoid. RG5 starts with \(x_0\in A\), \(x_1\in B\)
and forces \(x_2\in A\). Applying the exchanged version forces
\(x_3\in B\), and induction gives

\[
x_{2j}\in A,\qquad x_{2j+1}\in B
\qquad\text{for every }j\ge0.
\tag{RG7}
\]

Consequently every edge \(\{x_k,x_{k+1}\}\) is absent from
\(U\), hence absent from \(\mathcal B\). But these are
infinitely many distinct edges of a predetermined path, and
\(\mathcal B\) is an independent Bernoulli family with \(p>0\).
Therefore

\[
Q_{0,e_1}\bigl(\mathcal B_{\{x_k,x_{k+1}\}}=0
                     \text{ for all }k\bigr)=0,
\qquad \theta_{\rm nn}=0.
\tag{RG8}
\]

The components in RG7 depend on the completion. This causes no
independence error: the final containing event in RG8 is the
vacancy of a fixed deterministic edge set. We never condition on
the completed components and then treat their adaptive boundary
edges as independent trials.

### Axial roots

Take \(x_k=ke_1\) and \(\mathcal D\) the cubic orbit of
\(2e_1\). Every second-neighbor displacement is \(2e_1\).
Hence

\[
\theta_{\rm ax}=0\quad\Longrightarrow\quad\theta_{\rm nn}=0.
\tag{RG9}
\]

Equivalently, the local obstruction to moving a neighboring root
one step farther forces the original components to alternate along
the entire positive coordinate ray. They cannot do so in RG2
while all intervening completion edges remain absent.

### Face-diagonal roots

Take the deterministic staircase

\[
x_{2j}=j(e_1+e_2),\qquad
x_{2j+1}=(j+1)e_1+je_2.
\tag{RG10}
\]

Its steps alternate between \(e_1\) and \(e_2\), and every
second-neighbor displacement is \(e_1+e_2\). With \(\mathcal D\)
its cubic orbit, RG8 gives

\[
\theta_{\rm diag}=0\quad\Longrightarrow\quad\theta_{\rm nn}=0.
\tag{RG11}
\]

The reverse implications, and the implication from nearest-neighbor
zero avoidance to every fixed pair of roots, are RT14. This proves
RG1. In particular any one fixed displacement of lattice distance
two supplies the same zero-avoidance condition, since its cubic
orbit is axial or face diagonal.

## 5. A finite quantitative version with its geometric modulus

The deterministic path argument also gives a finite estimate. Fix
either the straight ray or the staircase, and write
\(\theta_*\) for respectively \(\theta_{\rm ax}\) or
\(\theta_{\rm diag}\). Let \(\mathcal A=\{0\not\leftrightarrow
e_1\}\), and let \(d_U\) denote graph distance in the completed
union. For integers \(N\ge2\) and \(M\ge0\), define

\[
\begin{split}
\varepsilon_N(M):=Q_{0,e_1}\bigl(\mathcal A\ \text{and there is }
 0\le j<N\text{ such that }\ &
[x_j\in A,\ d_U(0,x_j)>M]\\
 &\text{or }[x_j\in B,\ d_U(e_1,x_j)>M]\bigr).
\end{split}
\tag{RG12}
\]

For each fixed \(N\),

\[
\varepsilon_N(M)\downarrow0\qquad(M\to\infty).
\tag{RG13}
\]

Indeed, membership in a connected component means that a finite
occupied path exists, and only finitely many fixed vertices are
tested. RG13 assigns no rate to the graph-distance tails.

One explicit finite constant is

\[
K_M:=6^{2M+2}(tp)^{-(2M+1)}.
\tag{RG14}
\]

Then the original rooted law satisfies

\[
\boxed{
\theta_{\rm nn}
 \le (1-p)^N+\varepsilon_N(M)
                     +(N-1)K_M\theta_* .}
\tag{RG15}
\]

**Proof.** Work on \(\mathcal A\) outside the event in RG12.
If the alternating component pattern holds through \(x_N\),
the first \(N\) deterministic edges are absent from the completion.
This event has probability \((1-p)^N\).

Otherwise let \(k+1\), \(1\le k<N\), be the first failed
alternation. The vertices \(x_{k-1}\) and \(x_k\) belong to
opposite root components, and \(x_{k+1}\) does not belong to
the component of \(x_{k-1}\). There are occupied root paths to
\(x_{k-1}\) and \(x_k\) of length at most \(M\). The
construction in RG5 adds the single edge
\(\{x_k,x_{k+1}\}\) and transports to a pair of avoiding roots
with displacement of the selected distance-two shape. The total
source-path length is at most \(2M+1\); its union has no more
edges. RG4 therefore bounds the probability of each fixed path
subevent by \((tp)^{-(2M+1)}\theta_*\).

The number of nearest-neighbor paths of length at most \(M\)
starting at a prescribed root is at most \(6^{M+1}\), including
the empty path. Thus the two paths have at most \(6^{2M+2}\)
choices. Summing over their choices and over the \(N-1\) possible
first failures proves RG15. Loops can be erased before performing
the source change; this only reduces the length and its cost.
\(\square\)

If \(\theta_*=0\), first send \(M\to\infty\) at fixed \(N\),
then send \(N\to\infty\); RG15 recovers RG9 or RG11.
For a positive small \(\theta_*\), RG15 is a quantitative
comparison only when \(\varepsilon_N(M)\) is estimated jointly
with the rapidly growing constant \(K_M\). No polynomial or
uniform Hölder relation between the avoidance probabilities is
claimed.

There is also a direct one-step bound without the graph-distance
modulus. Let \(x_2=2e_1\) in the straight case and
\(x_2=e_1+e_2\) in the staircase case. Moving the root \(e_1\)
along its single edge to \(x_2\), on the event that \(x_2\notin A\),
gives

\[
Q_{0,e_1}(\mathcal A,\ x_2\notin A)
                         \le (tp)^{-1}\theta_*.
\tag{RG16}
\]

The subsequent reanchoring steps involve occupied connections to
more distant vertices; RG12 displays their remaining quantitative
cost explicitly.

## 6. Consequences for the trace, local even fields, and contacts

Either one of \(\theta_{\rm ax}=0\) and
\(\theta_{\rm diag}=0\) now implies the following previously
established conclusions through RG1:

1. The actual trace has \(\chi_\tau(R)=o(R)\), by TC18, and the
   full pressure-corrected one-tensor mean-source error vanishes,
   by TC26.
2. Every fixed centered bounded local-even field with coefficient
   \(a^2\) vanishes in all fixed moments, with the joint source
   comparisons stated in TC28--TC29. The magnetic part of those
   comparisons uses M0; the even-field statement does not.
3. The same zero-avoidance condition holds for every fixed
   microscopic tensor-pair displacement. It can be used wherever
   a separately proved one-sided current estimate takes
   \(\theta(a,b)\) as its remaining sufficient condition.

The third item is a root-geometry statement. It does not identify
the signed tensor cancellation or imply a summable contact collar:
a qualitative \(o(\chi(L))\) coefficient remains different from
a finite limiting coefficient. The finite retained stress hierarchy
RH also remains available without any zero-avoidance hypothesis.

No rooted collision probability has been proved zero here. The
remaining substantive geometric estimate is still an almost-sure
encounter statement, or the weaker source-weighted avoidance
deficit TC12. The new equivalence removes the distinction between
the three smallest root separations from that obstacle. It does
not construct the original conformal scaling limit or change any
of its normalization, moment, OS, or Möbius quantifiers.

[P]: https://arxiv.org/html/2406.15243v2
