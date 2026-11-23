# Strength limit of the local FK contact certificate

This is a strength test of the surviving-plaquette certificate RD10 in
[native-redistribution.md](native-redistribution.md). It does not assert
a new macroscopic contact lower bound. It proves two restrictions on
attempts to obtain one by repeating or enlarging the local finite-energy
argument:

1. After paying edge congestion, the entire RD10 contact credit is
   bounded by a fixed small fraction of the existing destroyed-cycle
   credit. Even the exact local change of a plaquette's wiring is at
   most half its destroyed-cycle credit.
2. Replacing a plaquette by a long simple cycle makes the best uniform
   three-partition comparison coefficient at most \(p^{m-1}\), where
   \(m\) is the cycle length. The direct RD finite-energy recipe then
   loses exponentially with \(m\).

Both statements apply before native averaging and therefore survive
unchanged under the original critical source law, its fixed critical
mark prior, the exact base law in OD12, and restriction to the original
small-record event. They do not replace the independent vacuum by a
source-conditioned FK law. They also do not rule out estimating the
contact sum by a genuinely nonlocal argument: such an estimate would
simultaneously give a new destroyed-cycle lower bound.

## A contact produces a destroyed edge after a local heat bath

Fix a finite free graph \(H\), a deterministic deleted vertex set \(T\),
and a plaquette \(Q\) all of whose vertices survive. Write \(D=H\setminus T\). Condition the full vacuum FK law on every edge outside \(E_Q\).
Let \(\pi\) be the resulting full outside partition of the four ports,
and \(\gamma\) their partition using only the surviving outside graph.
Then \(\gamma\preceq\pi\), and the conditional cell law is

\[
 \phi_{Q,p}^{\pi},\qquad
 \mathcal W_Q(T)=\{\gamma\ne\pi\}.
 \tag{CS1}
\]

The physical cycles in the surviving graph use \(\gamma\), even though
the conditional FK law uses \(\pi\). With the notation of RD1, set

\[
 \begin{aligned}
 \ell_Q(\gamma,\pi)
    &=E_{\phi_{Q,p}^{\pi}}(c_Q^{\pi}-c_Q^{\gamma}),\\
 \rho_Q(\gamma,\pi)
    &=E_{\phi_{Q,p}^{\pi}}c_Q^{\gamma}
                    -E_{\phi_{Q,p}^{\gamma}}c_Q^{\gamma}.
 \end{aligned}
 \tag{CS2}
\]

Here \(\ell_Q\) is the conditional expected number of actual
destroyed-cycle edges lying in \(Q\). The nonnegative quantity
\(\rho_Q\) is the exact local redistribution caused by changing this
cell's wiring while keeping its physical surviving partition fixed.

Put \(t=p/(2-p)\) and \(a=\min\{t,1-p\}\). On
\(\gamma\prec\pi\), choose two \(\gamma\)-classes newly joined by
\(\pi\), a simple path joining them in the quotient of \(Q\) by
\(\gamma\), and an edge \(e\) of that path. Prescribe all other edges
of the path open and the remaining cell edges closed. In this
three-edge prescription the endpoints of \(e\) are connected with
partition \(\pi\) and disconnected with partition \(\gamma\).

The prescription has conditional probability at least \(a^3\).
Given it, \(e\) opens with probability \(p\). When it opens, it is a
cycle edge in the full graph and a bridge after deleting \(T\).
Therefore

\[
 \ell_Q(\gamma,\pi)
       \ge p a^3\,\mathbf1_{\{\gamma\ne\pi\}}.
 \tag{CS3}
\]

This is a heat-bath argument under the original full FK marginal,
not a change in its temperature or an independent percolation
approximation. Averaging the outside configuration gives

\[
 p a^3\,\phi_{H,p}(\mathcal W_Q(T))
 \le E_{\phi_{H,p}}|L_T(\omega)\cap E_Q|,
 \tag{CS4}
\]

where \(L_T\) is the destroyed-cycle edge set of RC2.

### A sharper four-port constant

For a plaquette, (CS3) can be sharpened without enumerating FK
configurations. If \(\pi\) newly identifies adjacent ports, force
their edge open and the other three edges closed. This gives one
destroyed edge with probability at least \(p(1-p)^3\).

If no adjacent identification is new, every new identification is
between opposite ports. A shortest two-edge arc joining one such
pair has distinct endpoint classes under \(\gamma\), while its middle
port is in a third class. Force its two edges open and the other two
closed. The probability is at least \(t p(1-p)^2\), and both open
edges lose their cycle support after deletion. Consequently

\[
 \ell_Q(\gamma,\pi)
 \ge \delta(p)\,\mathbf1_{\{\gamma\ne\pi\}},\qquad
 \delta(p)=\min\{p(1-p)^3,\;2tp(1-p)^2\}.
 \tag{CS5}
\]

The dichotomy covers all four-port partitions: an opposite newly
joined pair cannot have its middle port already joined to one
endpoint without creating a new adjacent identification as well.

## Congestion prevents amplification by repeated local tests

Allow an arbitrary family of surviving plaquettes and nonnegative
weights \(\alpha_Q\) satisfying

\[
       \sum_{Q:e\in E_Q}\alpha_Q\le1
       \quad\text{for every surviving edge }e.
 \tag{CS6}
\]

The family and weights may depend on the complete original native
record. They are fixed before sampling the independent vacuum.
Edge-disjoint selection is the special case \(\alpha_Q\in\{0,1\}\).
Repeated testing at several scales or through several catalogs must
pay (CS6), or pay the corresponding maximal congestion factor.

Write \(\lambda(p)=p^3a^3(p-t)\), exactly as in RD4. The weighted
form of RD10 is a valid lower bound on redistribution, but its own
size satisfies

\[
 \begin{aligned}
 \mathscr C_p(T;\alpha)
    &:=\frac{\lambda(p)}2
                \sum_Q\alpha_Q\phi_{H,p}(\mathcal W_Q(T)),\\
 0\le\mathscr C_p(T;\alpha)
    &\le \eta(p)\,\frac12 E_{\phi_{H,p}}|L_T|,
       \qquad
       \eta(p)=p^2(p-t)=\frac{p^3(1-p)}{2-p}.
 \end{aligned}
 \tag{CS7}
\]

Indeed sum (CS4), apply (CS6), and cancel \(pa^3\). In particular,

\[
       \eta(p)\le p^3(1-p)\le\frac{27}{256}<\frac18
       \qquad(0<p<1).
 \tag{CS8}
\]

Using (CS5) instead gives the sometimes much sharper factor
\(\lambda(p)/\delta(p)\). No numerical value of the three-dimensional
critical temperature is needed for (CS7)--(CS8).

Thus accumulating more copies of the same finite-energy certificate
cannot create a new order of response after duplicate edge credit is
paid. This is stronger than observing that a single contact has a
small coefficient. It bounds the complete, possibly random and
record-dependent, contact catalog by the full existing lost-cycle
quantity.

This comparison does **not** prove that RD10 is useless. A difficult
geometric lower bound on its contact sum could still be a convenient
way to prove a new lost-cycle lower bound. What fails is obtaining
an independent amplification merely from local heat baths and the
number of catalogs.

## Even the exact local plaquette gain is bounded

The restriction is not solely an artifact of the conservative
constant \(\lambda(p)\). For every pair of four-port partitions,

\[
 \boxed{\qquad
 0\le\rho_Q(\gamma,\pi)
       \le\frac12\ell_Q(\gamma,\pi),
       \qquad\gamma\preceq\pi.
 \qquad}
 \tag{CS9}
\]

Here is a finite algebra proof. Use the exact polynomials \(Z_\pi\)
and \(C_{\gamma,\pi}\) of RD3 with \(x=p/(1-p)>0\). After clearing
the positive denominator \(Z_\gamma Z_\pi\), the assertion
\(\ell_Q-2\rho_Q\ge0\) becomes

\[
 H_{\gamma,\pi}(x)
 =[C_{\pi,\pi}-C_{\gamma,\pi}]Z_\gamma
 -2[C_{\gamma,\pi}Z_\gamma-C_{\gamma,\gamma}Z_\pi]
 \ge0.
 \tag{CS10}
\]

There are 45 strict pairs \(\gamma\prec\pi\). For 44 of them,
\(H_{\gamma,\pi}\) has nonnegative coefficients. The only exception
to that coefficientwise test is
\(\gamma=0101,\ \pi=0000\); its polynomial is exactly

\[
 H_{0101,0000}(x)
 =16x(x^4+2x^3-2x+2)
 =16x\big[(x^2+x-1)^2+x^2+1\big]>0.
 \tag{CS11}
\]

This proves (CS9) for all \(p\in(0,1)\). Equality of the partitions
gives zero on both sides. The short reproducible computation below
uses the same fifteen partitions and sixteen configurations as RD3;
it performs exact polynomial arithmetic.

For any family satisfying (CS6), (CS9) gives

\[
 \frac12\sum_Q\alpha_Q
 E_{\phi_{H,p}}\rho_Q(\gamma_Q,\pi_Q)
 \le\frac14E_{\phi_{H,p}}|L_T|.
 \tag{CS12}
\]

The left side is the complete exact local-wiring contribution of
these tested cells, with the factor \(1/2\) appropriate to RC2.
Improving a plaquette's finite table alone therefore still gives at
most a constant multiple of the destroyed-cycle credit.

### Which part of redistribution remains outside this comparison

For one cell define
\(F_Q(\gamma)=E_{\phi_{Q,p}^{\gamma}}c_Q^\gamma\).
Let \(\gamma_H\) be the outside partition in the restriction to
\(D\) of the full configuration, and \(\gamma_D\) its counterpart
under the deleted-graph law. There is an exact decomposition

\[
 \begin{aligned}
 &E_{\phi_H}c_Q(\omega\setminus T)
                         -E_{\phi_D}c_Q(\omega)\\
 &\quad=E_{\phi_H}\rho_Q(\gamma_H,\pi_H)
       +\big[E_{\phi_H}F_Q(\gamma_H)
                     -E_{\phi_D}F_Q(\gamma_D)\big].
 \end{aligned}
 \tag{CS13}
\]

Both terms are nonnegative. For the second, \(F_Q\) increases with
the boundary partition, and the restriction of the full FK law
dominates the free deleted law. The second term records a change
in the **distribution of surviving outside connections**. It may
be nonzero even on full configurations where
\(\pi_H=\gamma_H\), so the contact event RD9 does not see it.

(CS9) bounds only the first term. No bound of the form (CS9) for the
whole redistribution bracket is claimed. In particular, the note
does not turn a failure of the local certificate into a failure of
the genuine vacuum response.

## Enlarging a simple cycle loses the uniform coefficient

Let the cell now be a simple even cycle of length \(m\ge4\).
Keep the physical outside partition free, set \(\pi_0\) to identify
the even ports with one another and the odd ports with one another,
and let \(\pi_1\) identify all ports. Thus
\(\gamma\preceq\pi_0\prec\pi_1\).

Under \(\pi_1\), the \(m\) edges are independent Bernoulli(\(p\)).
Under \(\pi_0\), they are \(m\) parallel edges between two wired
classes. Relative to the Bernoulli measure, only the all-closed
configuration gets the extra FK factor \(2\). Therefore, writing
\(z=1-p\),

\[
 \begin{aligned}
 E_{\pi_1}n-E_{\pi_0}n
      &=\frac{mpz^m}{1+z^m},\\
 E_{\pi_1}c^\gamma-E_{\pi_0}c^\gamma
      &=\frac{mp^mz^m}{1+z^m}.
 \end{aligned}
 \tag{CS14}
\]

For a free physical simple cycle, \(c^\gamma=m\) only when every
edge is open, which explains the second equality. Consequently any
uniform three-partition inequality

\[
 E_{\pi_1}c^\gamma-E_{\pi_0}c^\gamma
 \ge\kappa_m(p)(E_{\pi_1}n-E_{\pi_0}n)
\]

must have

\[
 \boxed{\qquad\kappa_m(p)\le p^{m-1}.\qquad}
 \tag{CS15}
\]

This is an exact finite FK calculation, not an asymptotic analogy
with a source graph. It uses no source-conditioned vacuum. The
actual external partition frequencies are not replaced by these
worst-case partitions; the conclusion concerns the proposed
uniform-in-partition lemma.

For completeness, the direct RD finite-energy recipe on an
\(m\)-edge cycle would turn such a coefficient into

\[
 \lambda_m(p)=\kappa_m(p)a^{m-1}(p-t).
\]

On a wiring-contact event, the heat-bath construction of CS3 makes
one actually destroyed cell edge with probability at least
\(pa^{m-1}\). Thus, after paying edge congestion, this recipe's
contact credit divided by the destroyed-cycle credit is at most

\[
 \frac{\lambda_m(p)}{pa^{m-1}}
 =\kappa_m(p)\frac{p-t}{p}
 \le p^{m-2}(p-t).
 \tag{CS16}
\]

At the auxiliary temperatures of OD12, \(p_s\) lies in a fixed
compact subinterval of \((0,1)\). The final bound in CS16 therefore
decays exponentially with the growing cycle length. Enlarging the
simple-cycle test while retaining the uniform three-partition
comparison makes this particular amplification attempt worse.

This does not exclude cells with many interacting cycles, or a
partition-sensitive estimate whose favorable wiring frequencies
are proved in the actual law. Such an estimate would need an input
absent from the uniform local certificate.

## Exact critical source weighting is preserved

At \(s>0\), pass all preceding finite-graph statements to the free
infinite volume at fixed finite \(T\) and fixed tested family, using
finite subcritical FK clusters as in RD14. Then increase a family
by monotone convergence. The response bound TS10 controls the
integrals used below; no subtraction of infinite vacuum totals is
introduced.

Choose any measurable retained set \(T\subseteq S\), the original
event \(E_R\), and the same exact base law \(\widehat Q_{v_R}\) as
OD12. This includes \(T^{\mathrm{pair}}\) and the set
\(T^{\mathrm{exp}}\) in
[native-marked-occupation.md](native-marked-occupation.md).
The source marks are still drawn from the critical prior.
Nonnegative averaging and Tonelli give the literal strength comparison

\[
 \begin{aligned}
 &0\le
 \int_{\tau_R}^{u_R}
 E_{\widehat Q_{v_R}}[
       \mathbf1_{E_R}\mathscr C_{p_s}(T;\alpha)]\,ds\\
 &\qquad\le\frac{27}{256}
 \int_{\tau_R}^{u_R}\frac12
 E_{\widehat Q_{v_R}\otimes\phi_s}
       [\mathbf1_{E_R}|L_T|]\,ds.
 \end{aligned}
 \tag{CS17}
\]

There is no assumption about the probability of \(E_R\), and the
inequality permits any further restriction on the original record.
It also holds under the original critical law \(Q_0\) itself.

The result neither supplies the order-\(M_T\) integrated heat lower
bound required in OD12 nor improves the collision capacity. Its
concrete failure conclusion is narrower: paid repetitions of the
RD local contact certificate, or its uniform long-cycle extension,
cannot provide an additional order of response beyond the still
uncontrolled destroyed-cycle quantity. A continuation must estimate
that quantity or the surviving-outside-law term in CS13 in the
actual experiment. Merely replacing a plaquette by a longer cycle
does not do so. No fixed-ratio critical Wick gap or non-Gaussian
subsequence is claimed.

## Exact plaquette computation

The following code verifies CS10--CS11, including the exceptional
sum of squares. It is self-contained and uses exact polynomials.

~~~python
import sympy as sp

x = sp.symbols("x")
edges = [(0, 1), (1, 2), (2, 3), (3, 0)]

def partitions(n):
    if n == 0:
        return [()]
    return [a + (j,) for a in partitions(n - 1)
            for j in range(max(a, default=-1) + 2)]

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
    return all(gamma[i] != gamma[j] or pi[i] == pi[j]
               for i in range(4) for j in range(4))

def cycles(gamma, mask):
    total = 0
    for j, (u, v) in enumerate(edges):
        if (mask >> j) & 1:
            rest = join(gamma, mask ^ (1 << j))
            total += rest[u] == rest[v]
    return total

P = partitions(4)
Z = {pi: sum(2 ** len(set(join(pi, m))) * x ** m.bit_count()
             for m in range(16)) for pi in P}
C = {(g, pi): sum(cycles(g, m) * 2 ** len(set(join(pi, m)))
                  * x ** m.bit_count() for m in range(16))
     for g in P for pi in P if refines(g, pi)}

count = exceptions = 0
for g in P:
    for pi in P:
        if g == pi or not refines(g, pi):
            continue
        H = sp.expand((C[pi, pi] - C[g, pi]) * Z[g]
                      - 2 * (C[g, pi] * Z[g] - C[g, g] * Z[pi]))
        if (g, pi) == ((0, 1, 0, 1), (0, 0, 0, 0)):
            target = 16 * x * ((x*x + x - 1)**2 + x*x + 1)
            assert sp.expand(H - target) == 0
            exceptions += 1
        else:
            assert all(a >= 0 for a in sp.Poly(H, x).all_coeffs())
        count += 1
assert len(P) == 15 and count == 45 and exceptions == 1
~~~
