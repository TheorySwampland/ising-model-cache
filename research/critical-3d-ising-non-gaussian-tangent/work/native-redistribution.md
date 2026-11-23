# A plaquette lower bound for FK redistribution

This note uses the nonnegative redistribution term left unused in
[native-cycle-response.md, (RC2)](native-cycle-response.md). It proves a
quantitative lower bound for that term. The certificate is an exterior
connection through the deleted set between vertices of a surviving
plaquette; the plaquette's own cycle need not be destroyed.

The key finite calculation is a uniform inequality for a four-edge FK
cell with two different boundary partitions. The physical outside
connections and the extra wiring are kept separate. The resulting
full-graph inequality can be averaged under the original native law and
the already justified subcritical base law without changing either source
prior. No lower probability of the needed contacts on the actual
remaining native records is asserted.

## The finite cell

Label the four vertices of a unit plaquette \(Q\) by \(0,1,2,3\) in
cyclic order. Its edge set is
\[
 E_Q=\{01,12,23,30\}.
\]
For partitions \(\gamma,\pi\) of these vertices, write
\(\gamma\preceq\pi\) if \(\pi\) is coarser: every identification in
\(\gamma\) also occurs in \(\pi\). Let \(\phi_{Q,p}^{\pi}\) be FK with
\(q=2\), edge parameter \(p\in(0,1)\), and boundary partition \(\pi\).

For \(\omega\subseteq E_Q\), let
\[
 n_Q(\omega)=|\omega|,\qquad
 c_Q^\gamma(\omega)
 =\sum_{e\in E_Q}\mathbf1_{\{e\in\omega,\
       e^-\leftrightarrow e^+\text{ in }(\omega\setminus e)\vee\gamma\}}.
 \tag{RD1}
\]
The superscript \(\gamma\) describes connections that actually exist
outside the cell in the graph whose cycles are being counted.
The law's boundary partition \(\pi\) may contain additional wiring.
They are not identified.

**Plaquette inequality.** For every
\(\gamma\preceq\pi_0\preceq\pi_1\),
\[
 \boxed{\quad
 E_{\phi_{Q,p}^{\pi_1}}c_Q^\gamma
      -E_{\phi_{Q,p}^{\pi_0}}c_Q^\gamma
 \ge p^3\left(
 E_{\phi_{Q,p}^{\pi_1}}n_Q
      -E_{\phi_{Q,p}^{\pi_0}}n_Q\right).
 \quad}
 \tag{RD2}
\]
The right side is nonnegative by FK boundary monotonicity.
The constant \(p^3\) is sharp for this general three-partition statement.

Here is a complete finite algebra certificate. Put \(x=p/(1-p)>0\).
For each partition \(\pi\), define the polynomials
\[
 \begin{aligned}
 Z_\pi(x)&=\sum_{\omega\subseteq E_Q}
       2^{k(\omega\vee\pi)}x^{|\omega|},\\
 N_\pi(x)&=\sum_{\omega\subseteq E_Q}
       |\omega|\,2^{k(\omega\vee\pi)}x^{|\omega|},\\
 C_{\gamma,\pi}(x)&=\sum_{\omega\subseteq E_Q}
       c_Q^\gamma(\omega)\,2^{k(\omega\vee\pi)}x^{|\omega|}.
 \end{aligned}
 \tag{RD3}
\]
Here \(k\) counts the connected classes of the four vertices after the
indicated identifications. The expectations are \(N_\pi/Z_\pi\) and
\(C_{\gamma,\pi}/Z_\pi\).

There are fifteen partitions, represented by the restricted-growth
words
\[
 \begin{gathered}
 0000,\ 0001,\ 0010,\ 0011,\ 0012,\
 0100,\ 0101,\ 0102,\\
 0110,\ 0111,\ 0112,\ 0120,\ 0121,\ 0122,\ 0123.
 \end{gathered}
\]
For the 94 triples
\(\gamma\preceq\pi_0\prec\pi_1\), let
\(\Delta C=C_{\gamma,\pi_1}/Z_{\pi_1}
              -C_{\gamma,\pi_0}/Z_{\pi_0}\) and
\(\Delta N=N_{\pi_1}/Z_{\pi_1}-N_{\pi_0}/Z_{\pi_0}>0\).
Direct evaluation of the sixteen edge configurations in (RD3) gives
exactly the following possibilities for
\(\mathcal R=(\Delta C/\Delta N)/p^3\).

| Multiplicity | \(\mathcal R\) |
|---:|---|
| 20 | \((x+1)^2/x^2\) |
| 28 | \(3(x+1)/(2x)\) |
| 1 | \((x^2+3x+3)/x^2\) |
| 22 | \(2\) |
| 1 | \(1\) |
| 2 | \((2x^2+4x+3)/(x^2+2x+2)\) |
| 4 | \(2(x+1)^2/(x^2+2x+2)\) |
| 5 | \(2(x+1)^4/[x(x+2)(x^2+2x+2)]\) |
| 1 | \((6x^2+12x+7)/(3x^2+6x+4)\) |
| 6 | \(2(x+1)^2(5x^2+10x+6)/(5x^4+20x^3+32x^2+24x+8)\) |
| 4 | \(2(x+1)^2(3x^2+6x+4)/(3x^4+12x^3+20x^2+16x+8)\) |

Every displayed denominator is positive, and every ratio is at least
one. For the three longer comparisons, subtracting denominator from
numerator gives respectively
\[
 \begin{gathered}
 x^4+4x^3+6x^2+4x+2,\\
 5x^4+20x^3+30x^2+20x+4,\\
 3x^4+12x^3+18x^2+12x,
 \end{gathered}
\]
all nonnegative. The remaining rows are immediate by subtraction.
This proves (RD2), including \(\pi_0=\pi_1\), when both differences
vanish. Equality in the nontrivial case is attained at
\(\gamma=0123,\ \pi_0=0101,\ \pi_1=0000\).

The table was checked with exact polynomial arithmetic, without
floating-point sampling. The enumeration algorithm is included at the
end of this note; it tests all partitions rather than assuming a
geometric subclass of boundary wirings.

## A strictly positive change when the wiring changes

A small explicit constant is useful for an event certificate.
Set
\[
 t(p)=\frac{p}{2-p},\qquad
 a(p)=\min\{t(p),1-p\},\qquad
 \lambda(p)=p^3a(p)^3[p-t(p)]>0 .
 \tag{RD4}
\]
For any \(\pi_0\prec\pi_1\),
\[
 E_{\phi_{Q,p}^{\pi_1}}n_Q
      -E_{\phi_{Q,p}^{\pi_0}}n_Q
       \ge a(p)^3[p-t(p)].
 \tag{RD5}
\]

To prove this, choose two different \(\pi_0\)-classes identified by
\(\pi_1\), and a simple path between them in the quotient of \(Q\) by
\(\pi_0\). Choose one edge \(e\) of that path. Prescribe the other
path edges open and all remaining edges of \(Q\setminus e\) closed.
In this three-edge configuration \(z\), the endpoints of \(e\) are
disconnected with partition \(\pi_0\), and connected with partition
\(\pi_1\).

Every specified three-edge configuration has probability at least
\(a(p)^3\) under either law: single-edge open conditional probabilities
lie between \(t(p)\) and \(p\), and closed probabilities are at least
\(1-p\). The two marginals on \(Q\setminus e\) stochastically dominate
in the appropriate order. They can be coupled monotonically with
common mass at least \(a(p)^3\) at \(z\). Indeed remove this common
atom from both measures; the remaining normalized measures still
satisfy stochastic domination and admit a monotone coupling.

Conditional on this common atom, the open probability of \(e\) is
\(p\) in the coarser wiring and \(t(p)\) in the finer wiring.
All other configurations can be coupled monotonically as well.
Hence the increase of the open probability of \(e\) is at least
\(a(p)^3[p-t(p)]\); the other edge marginals have nonnegative increases.
This proves (RD5). Combining with (RD2),
\[
 E_{\phi_{Q,p}^{\pi_1}}c_Q^\gamma
      -E_{\phi_{Q,p}^{\pi_0}}c_Q^\gamma
 \ge\lambda(p)
 \quad\text{if }\gamma\preceq\pi_0\prec\pi_1 .
 \tag{RD6}
\]

## The redistribution term in the full graph

Fix a finite free nearest-neighbor graph \(H\), a deterministic vertex
set \(T\), and \(D=H\setminus T\).
Let \(\mathcal Q\) be any family of edge-disjoint unit plaquettes whose
vertices all belong to \(D\). Write the redistribution term of RC2 as
\[
 \mathscr R_{H,p}(T)
 =\frac12\left[
 E_{\phi_{H,p}}c(\omega\setminus T)
             -E_{\phi_{D,p}}c(\omega)\right].
 \tag{RD7}
\]
For a plaquette \(Q\in\mathcal Q\), define
\[
 \Delta_Q
 =E_{\phi_{H,p}}|\omega\cap E_Q|
       -E_{\phi_{D,p}}|\omega\cap E_Q|\ge0.
\]

Couple the outside-\(Q\) edge configurations monotonically, with the
full-graph marginal dominating the deleted-graph marginal on every
common edge. For the full configuration, let \(\gamma_1\) be the
partition of \(V_Q\) induced by paths in \(D\setminus E_Q\), and
\(\pi_1\) the partition induced by paths in \(H\setminus E_Q\).
For the deleted-graph configuration, let \(\gamma_0\) be its outside
partition. Then
\[
 \gamma_0\preceq\gamma_1\preceq\pi_1.
\]
Spatial Markov says that the conditional cell laws are
\(\phi_{Q,p}^{\pi_1}\) and \(\phi_{Q,p}^{\gamma_0}\).
But cycles in the restricted full configuration use
\(c_Q^{\gamma_1}\), **not** \(c_Q^{\pi_1}\).
Keeping that distinction, and using monotonicity in the physical
partition, gives
\[
 \begin{aligned}
 E_{\phi_{Q,p}^{\pi_1}}c_Q^{\gamma_1}
       -E_{\phi_{Q,p}^{\gamma_0}}c_Q^{\gamma_0}
 &\ge
 E_{\phi_{Q,p}^{\pi_1}}c_Q^{\gamma_0}
       -E_{\phi_{Q,p}^{\gamma_0}}c_Q^{\gamma_0}\\
 &\ge p^3\left[
 E_{\phi_{Q,p}^{\pi_1}}n_Q
       -E_{\phi_{Q,p}^{\gamma_0}}n_Q\right].
 \end{aligned}
\]
Averaging the outside coupling proves the cell inequality.
Each open edge's physical nonbridge indicator in \(D\) is increasing
in the restricted configuration, so every edge's redistribution is
nonnegative. Summing the tested edge-disjoint cells therefore yields
\[
 \boxed{\quad
 \mathscr R_{H,p}(T)\ge\frac{p^3}{2}
                \sum_{Q\in\mathcal Q}\Delta_Q .
 \quad}
 \tag{RD8}
\]
This compares the redistribution to an ordinary edge-opening response.
Using it alone would still require estimating that response. The next
form supplies a directly specified full-FK event instead.

For a full FK configuration, delete the four edges of \(Q\) and define
\[
 \mathcal W_Q(T)
 =\left\{\begin{array}{l}
 \text{some two vertices of \(Q\) are connected in
          \(\omega\setminus E_Q\),}\\
 \text{but are disconnected in
          \((\omega\setminus T)\setminus E_Q\)}
 \end{array}\right\}.
 \tag{RD9}
\]
Equivalently, \(\pi_1\ne\gamma_1\). Every outside connection
certified by this event must use \(T\).
It only inspects the outside-\(Q\) configuration.

On this event, the coupled partitions satisfy
\(\gamma_0\preceq\gamma_1\prec\pi_1\); (RD6) applies.
The event is determined entirely by the full marginal, so its
probability does not depend on the chosen monotone coupling.
Repeating the preceding averaging gives the new event lower bound
\[
 \boxed{\quad
 \mathscr R_{H,p}(T)\ge
       \frac{\lambda(p)}2
       \sum_{Q\in\mathcal Q}\phi_{H,p}(\mathcal W_Q(T)).
 \quad}
 \tag{RD10}
\]
No tested edge lies in \(T\). The event does not require any edge of
\(Q\) to cease belonging to a cycle after deleting \(T\):
the plaquette can close entirely inside the surviving graph.

Combining (RD10) with the exact decomposition RC2 gives
\[
 \boxed{\quad
 D_t^H(T)\ge
 \frac12E_{\phi_{H,p}}L_T(\omega)
 +\frac{\lambda(p)}2
      \sum_{Q\in\mathcal Q}\phi_{H,p}(\mathcal W_Q(T)),
 \qquad p=\frac{2t}{1+t}.
 \quad}
 \tag{RD11}
\]
The second contribution belongs to the redistribution bracket of RC2;
it is not added twice to its lost-cycle term.

## An exact non-cactus check

Take two unit squares sharing their edge \(uv\).
Their three internally disjoint \(u\)-to-\(v\) paths have lengths
\(1,3,3\). Delete one internal vertex \(T\) of one length-three path.
The other square \(Q\) survives in its entirety; any leftover edge of
the broken path is a dangling edge and lies on no cycle.

At parity parameter \(t\), the full even polynomial and the deleted
one are
\[
 Z_H^{\rm ev}=1+2t^4+t^6,\qquad
 Z_D^{\rm ev}=1+t^4.
\]
The parity-to-FK coupling of RC1 gives
\[
 \phi_H(E_Q\text{ all open})
   =\frac{2t^4(1+t^3)}{1+2t^4+t^6},\qquad
 \phi_D(E_Q\text{ all open})
   =\frac{2t^4}{1+t^4}.
\]
Because \(Q\) is the only surviving cycle, its four edges give the
entire cycle count in \(D\). Hence the redistribution is exactly
\[
 \boxed{\quad
 \mathscr R_{H,p}(T)
   =\frac{4t^7(1-t)(1-t^3)}
          {(1+2t^4+t^6)(1+t^4)}>0.
 \quad}
 \tag{RD12}
\]
The contact event in (RD9) is exactly that the broken length-three
path was fully open before deletion. Its full-FK probability is
\[
 \phi_H(\mathcal W_Q(T))
   =\frac{t^3(1+t)(1+t^3)}{1+2t^4+t^6}>0.
 \tag{RD13}
\]
Thus this is a literal nearest-neighbor example where the RC2 bracket
is strictly positive. The effect is an increased probability of a
cycle that survives deletion, not the length of a destroyed component.
It checks the separate role of the new certificate; it does not
supply a macroscopic critical probability.

## Passage to the experiment in OD12

At every strictly subcritical \(t_s=e^{-s}t_c\), first take the
free-volume limit at fixed \(T\) and a fixed finite tested plaquette
family. The outside connectivity events localize in finite FK
clusters; the monotone comparisons and the finite-cell constants are
uniform in the outer graph. The thermal response has the legitimate
infinite meaning already proved in TS9--TS13. Increasing the family
after that passage is permitted by monotone convergence of the
nonnegative sums.

After the original native record is sampled, choose a deterministic
edge-disjoint family \(\mathcal Q(T)\) of surviving plaquettes.
The choice may depend on the native record; it is made before the
independent vacuum FK sample. For the exact base law
\(\widehat Q_{v_R}\), the original event \(E_R\), and the retained set
\(T^{\rm pair}\) in OD12, (RD11) consequently gives a valid lower bound
on the averaged heat rate by
\[
 \begin{aligned}
 &\frac12 E_{\widehat Q_{v_R}\otimes\phi_s}
          [\mathbf1_{E_R}L_{T^{\rm pair}}(\omega)]\\
 &\quad+\frac{\lambda(p_s)}2
    E_{\widehat Q_{v_R}}\!\left[
       \mathbf1_{E_R}
       \sum_{Q\in\mathcal Q(T^{\rm pair})}
                 \phi_s(\mathcal W_Q(T^{\rm pair}))\right],
 \qquad p_s=\frac{2t_s}{1+t_s}.
 \end{aligned}
 \tag{RD14}
\]
Both terms can be integrated over the already specified
\([\tau_R,u_R]\) by Tonelli. No FK sample is conditioned to connect the
physical source pair. The native law and its source prior remain
exactly the ones in OD12.

For all sufficiently large selected scales, \(p_s\) stays in a fixed
compact subinterval of \((0,1)\), so \(\lambda(p_s)\ge\lambda_*>0\).
The second term is thus a genuine additional response certificate.
To use it quantitatively in SP17, one must estimate the actual sum of
outside contacts through the retained native set. No order-\(M_T\)
bound for that sum, or for its thermal integral, is proved here.
The result does not infer such a bound from density or from the
source-conditioned cycle count in RC7.

## Exact finite verification

For reproducibility, the following finite computation generates the
fifteen partitions, evaluates all sixteen edge sets, and verifies (RD2)
for all 94 strict nested triples. It uses exact polynomials. The
nonnegativity check is coefficientwise after clearing positive
denominators; the rational values reduce to the table above.

~~~python
import sympy as sp

x = sp.symbols("x")
edges = [(0, 1), (1, 2), (2, 3), (3, 0)]

def partitions(n):
    if n == 0:
        return [()]
    return [
        a + (j,)
        for a in partitions(n - 1)
        for j in range(max(a, default=-1) + 2)
    ]

def canonical(a):
    names = {}
    return tuple(names.setdefault(v, len(names)) for v in a)

def join(pi, mask):
    a = list(pi)
    for j, (u, v) in enumerate(edges):
        if (mask >> j) & 1:
            old, new = a[v], a[u]
            a = [new if z == old else z for z in a]
    return canonical(a)

def refines(gamma, pi):
    return all(
        gamma[i] != gamma[j] or pi[i] == pi[j]
        for i in range(4) for j in range(4)
    )

def cycles(gamma, mask):
    total = 0
    for j, (u, v) in enumerate(edges):
        if (mask >> j) & 1:
            rest = join(gamma, mask ^ (1 << j))
            total += rest[u] == rest[v]
    return total

P = partitions(4)
Z, N, C = {}, {}, {}
for pi in P:
    Z[pi] = sum(
        2 ** len(set(join(pi, m))) * x ** m.bit_count()
        for m in range(16)
    )
    N[pi] = sum(
        m.bit_count() * 2 ** len(set(join(pi, m))) * x ** m.bit_count()
        for m in range(16)
    )
for gamma in P:
    for pi in P:
        if refines(gamma, pi):
            C[gamma, pi] = sum(
                cycles(gamma, m)
                * 2 ** len(set(join(pi, m))) * x ** m.bit_count()
                for m in range(16)
            )

count = 0
for gamma in P:
    for pi0 in P:
        if not refines(gamma, pi0):
            continue
        for pi1 in P:
            if pi0 == pi1 or not refines(pi0, pi1):
                continue
            numerator_C = sp.expand(
                C[gamma, pi1] * Z[pi0] - C[gamma, pi0] * Z[pi1]
            )
            numerator_N = sp.expand(
                N[pi1] * Z[pi0] - N[pi0] * Z[pi1]
            )
            assert numerator_N != 0
            assert all(
                a >= 0 for a in sp.Poly(numerator_N, x).all_coeffs()
            )
            certificate = sp.expand(
                (1 + x) ** 3 * numerator_C - x ** 3 * numerator_N
            )
            assert all(
                a >= 0 for a in sp.Poly(certificate, x).all_coeffs()
            )
            count += 1
assert len(P) == 15 and count == 94
~~~

The finite cell inequality, the spatial-Markov transfer, and the
contact-event lower bound are the new conclusions. The existence of
sufficient independent-vacuum response on the actual critical native
record remains open.

