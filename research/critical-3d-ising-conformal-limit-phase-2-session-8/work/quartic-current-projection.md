# Actual quartic currents: compactness, cluster control, and the source-splitting obstruction

Date: 2026-10-28, America/Los_Angeles. Seventh exploration batch.
Starting repository revision: `2b4400ed76ca5dc281ce0b6d05c7d4be92691549`.
Status: author derivations, with inherited inputs identified explicitly;
not independently reviewed or formally certified. No literature novelty
claim is made.

## 1. Scope and result

This is a seventh-batch continuation of `soft-odd-projection.md` (SO),
Sections 8–9, at repository snapshot
`2b4400ed76ca5dc281ce0b6d05c7d4be92691549`. Fix \(g>0\) and the actual
nearest-neighbour quartic model on \(\mathbb Z^3\), with

\[
 \rho_g(dt)=Z_g^{-1}e^{-g(t^2-1)^2}\,dt,
 \qquad \beta=\beta_c(g)>0.
 \tag{QCP1}
\]

All statements below concern this fixed-\(g\) model. They do not identify it
with the resolvent pair proxy, take a clone-count limit after a distance
limit, or invoke a \(d\ge4\) mixing theorem in dimension three.

The full local-IIC uniqueness and separated-end mixing theorem remains
open. The new, proved conclusions are:

1. Every fixed-source physical current has a thermodynamic local limit.
   Remote two-source laws have uniform local degree moments and therefore
   subsequential local limits. In every such limit the remaining source
   belongs to an infinite tangled component.
2. The physical/sign and sign/sign two-point functions are comparable to
   the physical two-point function by strictly positive constants depending
   on \(g,\beta\), uniformly in the endpoint separation. This strengthens
   the bounded insertion from SO without asserting a limiting coefficient.
3. An unconditioned sourceless physical current is dominated by an
   explicitly constructed annealed FK field. At criticality that FK field,
   and hence the physical raw current, has no infinite cluster.
4. The exact quartic source-splitting identity has two extra source marks
   at its splitting site. Its compensator depends on a colour degree.
   Moreover, an exact three-edge calculation shows that a revealed source
   path does not leave the ordinary sourceless physical-current law on an
   untouched branch. These identify the two remaining steps in a direct
   Panis-style proof.

The bounded endpoint multiplier from SO50–SO54 is used below as an
established input. Its derivation is not repeated.

### Primary sources used

- **GPPS:** Gunaratnam–Panagiotis–Panis–Severo,
  [*Random tangled currents for \(\varphi^4\)*,
  arXiv:2211.00319v2](https://arxiv.org/html/2211.00319v2).
  The exact inputs are the multiplicity-source switching identity,
  Theorem 3.12/Corollary 3.15; the local tangle construction in Section 3;
  and critical uniqueness/mixing from Theorems 1.2–1.3 and Corollary 2.9.
- **Panis:** [arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2),
  Proposition 2.6 and Section 5, particularly (5.4)–(5.10). These specify
  the coupling and concentration steps to be replaced; their Ising
  conclusions are not imported for the physical quartic current.
- **BK:** Burton–Keane, [*Density and Uniqueness in Percolation*,
  CMP **121** (1989), 501–505, Theorem 2](https://sites.math.northwestern.edu/~auffing/papers/BurtonKeane.pdf).
  We use uniqueness of an infinite cluster for a stationary finite-energy
  bond measure, after verifying those hypotheses below.

## 2. Conventions and a source-correct Wick estimate

For a finite nearest-neighbour graph \(\Lambda\), put

\[
 M_k=\int |t|^k\rho_g(dt),\qquad
 d_v(n)=\sum_{e\ni v}n_e,
\]
\[
 w^A(n)=\prod_e\frac{\beta^{n_e}}{n_e!}
          \prod_v M_{d_v(n)+A_v},\qquad
 Z^A=\sum_{\partial n=\partial A}w^A(n).
 \tag{QCP2}
\]

Here \(A\) is a nonnegative integer-valued source multiplicity map, and
\(\partial A\) denotes its odd-multiplicity set. All moment indices in
the sum are even. Write \(\mathsf P^A=w^A/Z^A\) for the raw law and
\(\mathbf P^{A,B}\) for the corresponding GPPS double tangled law.
The raw marginal of the latter is
\(\mathsf P^A\otimes\mathsf P^B\). At zero field,

\[
 Z^A/Z^0=\langle\varphi_A\rangle_\Lambda,
 \qquad G_\Lambda(x,y)=\langle\varphi_x\varphi_y\rangle_\Lambda.
 \tag{QCP3}
\]

Every occurrence of a spin in a monomial has its own source label, even
when several labels occupy the same physical vertex.

**Lemma 1 (Wick upper bound with multiplicities).** For any list of \(2m\)
source labels \(z_1,\ldots,z_{2m}\), repetitions allowed,

\[
 0\le \left\langle\prod_{i=1}^{2m}\varphi_{z_i}\right\rangle_\Lambda
 \le \sum_{\pi\text{ a pairing of }[2m]}
             \prod_{\{i,j\}\in\pi}G_\Lambda(z_i,z_j).
 \tag{QCP4}
\]

*Proof.* Let \(C\) be the total multiplicity map. In the tangled graph
under \(\mathbf P^{C,0}\), each component contains an even number of
source labels. Consequently the component of label 1 contains some label
\(j\ne1\). Apply GPPS switching with one allocation consisting of labels
1 and \(j\), and the other consisting of all the remaining labels. The
switching event is exactly that labels 1 and \(j\) lie in the same
component: removing those two labels from the parity count preserves
evenness in every component precisely in that case. Thus

\[
 \mathbf P^{C,0}(1\leftrightarrow j)
 =\frac{G_\Lambda(z_1,z_j)
       \left\langle\prod_{i\ne1,j}\varphi_{z_i}\right\rangle_\Lambda}
       {\left\langle\prod_i\varphi_{z_i}\right\rangle_\Lambda}.
 \tag{QCP5}
\]

The construction is invariant under permutations of source labels in a
physical block, so the identity applies to each choice of \(j\). A union
bound and induction on \(m\) prove (QCP4). No source square was erased in
this argument. \(\square\)

In particular,

\[
 \langle\varphi_v^3\varphi_y\rangle
       \le3\langle\varphi_v^2\rangle G(v,y),\qquad
 \langle\varphi_x^{4p+1}\varphi_y\rangle
       \le(4p+1)!!\langle\varphi_x^2\rangle^{2p}G(x,y).
 \tag{QCP6}
\]

These are dimension-independent finite-graph estimates derived from the
quartic switching rule itself.

## 3. Uniform moments and a local two-point Harnack bound

The following constants are deliberately coarse. They are finite at the
actual fixed critical parameter and are independent of the volume and
source separation. Set

\[
 S=\frac{4g+6\beta+\sqrt{(4g+6\beta)^2+16g}}{8g},
 \qquad H=\max\left\{1,\frac{4g(3S+1)}{\beta}\right\}.
 \tag{QCP7}
\]

**Lemma 2 (spin envelopes).** In every free finite graph of maximum degree
six,

\[
 \sup_v\langle\varphi_v^2\rangle\le S,
 \qquad
 \sup_v\langle e^{t\varphi_v^2}\rangle
       \le \exp\left(St+\frac{t^2}{4g}\right)
       \quad(t\ge0).
 \tag{QCP8}
\]

*Proof.* Integration by parts gives

\[
 4g\langle\varphi_v^4\rangle
 =1+4g\langle\varphi_v^2\rangle
       +\beta\sum_{w\sim v}\langle\varphi_v\varphi_w\rangle.
\]

Choose \(v\) with maximal second moment and use Cauchy–Schwarz and
\(\langle\varphi_v^4\rangle\ge\langle\varphi_v^2\rangle^2\).
The resulting quadratic inequality gives the first part of (QCP8).

For completeness, let \(C_k=\max_v\langle|\varphi_v|^{2k}\rangle\).
Integration by parts with \(\varphi_v^{2k-1}\), followed by Young's
inequality on each neighbour term, gives for \(k\ge1\)

\[
 C_{k+1}\le\frac{4g+6\beta}{4g}C_k
               +\frac{2k-1}{4g}C_{k-1}
 \le S C_k+\frac{k}{2g}C_{k-1}.
\]

Let \(b_k\) be the \(k\)-th raw moment of a Gaussian variable of mean \(S\)
and variance \(1/(2g)\). All \(b_k\) are nonnegative, \(b_0=1\), \(b_1=S\),
and \(b_{k+1}=Sb_k+k b_{k-1}/(2g)\). Induction gives \(C_k\le b_k\).
Summing the nonnegative exponential series proves the second assertion.
Hölder therefore also bounds \(\langle e^{t\sum_{v\in K}\varphi_v^2}\rangle\)
uniformly in volume for every fixed finite \(K\) and every finite \(t\ge0\).
\(\square\)

**Lemma 3 (neighbour comparison).** If \(v\sim w\), then for every \(y\)

\[
 G_\Lambda(w,y)\le H G_\Lambda(v,y).
 \tag{QCP9}
\]

Indeed, integration by parts with \(\varphi_y\), retaining the diagonal
term, yields

\[
 \beta\sum_{w\sim v}G_\Lambda(w,y)
 =4g\langle\varphi_v^3\varphi_y\rangle
       -4gG_\Lambda(v,y)-\mathbf1_{v=y}.
 \tag{QCP10}
\]

All summands on the left are nonnegative. Use (QCP6), (QCP8), and discard
the two nonpositive terms on the right. The larger constant chosen in
(QCP7) proves (QCP9), including \(v=y\). Iterating along a path contained
in \(\Lambda\) gives

\[
 \frac{G_\Lambda(v,y)}{G_\Lambda(x,y)}
      \le H^{\operatorname{dist}_\Lambda(x,v)}.
 \tag{QCP11}
\]

This is only a finite-distance comparison. It supplies no regular-annulus
asymptotics or long-distance mixing rate.

### 3.1 Source-uniform degree moments

Let \(A=\delta_x+\delta_y\), with \(x\ne y\), and put \(m=d_v(n)+A_v\).
The single-site quartic recursion gives the pointwise identity

\[
 m+1=4g\left(\frac{M_{m+4}}{M_m}-\frac{M_{m+2}}{M_m}\right).
 \tag{QCP12}
\]

For each integer \(p\ge1\), Jensen under the probability measure
\(|t|^m\rho_g(dt)/M_m\) and direct source insertion imply

\[
 \mathsf E^A(d_v+A_v+1)^p
 \le(4g)^p\mathsf E^A\frac{M_{d_v+A_v+4p}}{M_{d_v+A_v}}
 =(4g)^p
       \frac{\langle\varphi_x\varphi_y\varphi_v^{4p}\rangle}
            {G(x,y)}.
 \tag{QCP13}
\]

In the Wick pairing sum the labels \(x,y\) either pair together, or both
pair with labels at \(v\). Hence

\[
 \frac{\langle\varphi_x\varphi_y\varphi_v^{4p}\rangle}{G(x,y)}
 \le (4p-1)!!S^{2p}
       \left(1+4p\frac{G(x,v)G(v,y)}{S G(x,y)}\right)
 \le (4p-1)!!S^{2p}
       \left(1+4pH^{\operatorname{dist}_\Lambda(x,v)}\right).
 \tag{QCP14}
\]

At an endpoint the sharper specialization is

\[
 \boxed{\quad
 \sup_{\Lambda,x\ne y}\mathsf E^{xy}_\Lambda(d_x+2)^p
       \le (4g)^p(4p+1)!!S^{2p}.
 \quad}
 \tag{QCP15}
\]

The same holds at \(y\). For example
\(\mathsf E^{xy}d_x,\mathsf E^{xy}d_y\le K:=60gS^2\).
For a fixed ball about either endpoint, (QCP13)–(QCP14) control all
incident counts uniformly in the location of the other endpoint.

## 4. Fixed-source limits and subsequential IIC laws

**Proposition 4 (fixed-source thermodynamic limit).** At the actual
critical point, \(\mathsf P_\Lambda^{xy}\) has a unique thermodynamic
limit on every finite set of edge counts. The corresponding GPPS tangled
laws also have local limits, using one fixed choice of the GPPS local
tangle kernels throughout.

*Proof.* For a finite edge set \(F\) and an assignment
\(k=(k_e)_{e\in F}\), set
\(d_F(k)_v=\sum_{e\in F:e\ni v}k_e\). Removing precisely the Taylor
factors on \(F\) gives the exact identity

\[
 \mathsf P_\Lambda^A(n_F=k)
 =\left(\prod_{e\in F}\frac{\beta^{k_e}}{k_e!}\right)
   \frac{\left\langle
        e^{-\beta\sum_{uv\in F}\varphi_u\varphi_v}
        \varphi_{A+d_F(k)}\right\rangle_\Lambda}
        {\langle\varphi_A\rangle_\Lambda}.
 \tag{QCP16}
\]

The numerator need not have a pointwise nonnegative integrand; its
nonnegativity follows from the remaining current expansion. Its absolute
value, and some power larger than one, are bounded by a fixed polynomial
times \(e^{c\sum_{v\in V(F)\cup\operatorname{supp}A}\varphi_v^2}\).
Lemma 2 supplies uniform integrability. Critical Gibbs uniqueness from
GPPS therefore gives convergence of the numerator and denominator, with
the latter strictly positive. Degree tightness prevents loss of mass on
the countable local state space, so convergence is in total variation on
each finite edge set. Conditional local tangles take finitely many values
once the incident counts are bounded; their kernels depend only on those
counts and the fixed source multiplicities. This proves their convergence
as well. \(\square\)

**Proposition 5 (subsequential physical-current IIC).** Given any sequence
\(|y_j|\to\infty\), the infinite-volume laws
\(\mathbf P^{0y_j}\) have locally convergent subsequences. Every limit
has one source label at 0, finite degrees at every physical vertex, and
an infinite tangled component containing that source.

*Proof.* Equations (QCP13)–(QCP15) make all finite collections of counts
tight, uniformly in \(j\). Conditional tangles then give tightness of the
full local state. A diagonal subsequence supplies a probability measure
on the countable product of these local spaces.

For each finite physical vertex set \(B\ni0\), once \(y_j\notin B\),
the source at 0 is connected outside \(B\). One can see this either from
the finite-volume source pairing or from parity: a finite tangled
component wholly inside \(B\) cannot contain exactly one odd-degree
source label. The event of a path from that label to outside \(B\)
depends only on the incident counts and tangles in a finite neighbourhood
of \(B\), so it passes to the local limit. Intersecting over \(B\uparrow
\mathbb Z^3\) proves the assertion. \(\square\)

The phrase *subsequential IIC* here specifies exactly this two-source
construction. It asserts neither sequence independence, uniqueness of
the infinite component, one-endedness, nor any product law for the two
remote endpoint records. Adding an independent sourceless raw current
and the corresponding double-tangle kernels preserves the same local
compactness statement.

### 4.1 A strict two-sided comparison for the actual sign

Use the exact SO endpoint identities with
\(r_g(d)=M_d/M_{d+1}\), and let \(R_g=M_1/M_2\). Choose an odd integer
\(L\ge\max(1,4K)\), where \(K=60gS^2\), and set

\[
 b_g=\min_{1\le d\le L,\ d\text{ odd}}r_g(d)>0.
 \tag{QCP17}
\]

Markov's inequality at both endpoints gives
\(\mathsf P^{xy}(d_x\le L,d_y\le L)\ge1/2\). Consequently,

\[
 \frac{b_g}{2}\le
 \frac{\langle\operatorname{sign}(\varphi_x)\varphi_y\rangle}{G(x,y)}
 \le R_g,
 \qquad
 \frac{b_g^2}{2}\le
 \frac{\langle\operatorname{sign}(\varphi_x)
                   \operatorname{sign}(\varphi_y)\rangle}{G(x,y)}
 \le R_g^2.
 \tag{QCP18}
\]

These bounds hold before and after the thermodynamic limit. In
particular, no subsequential projection coefficient can disappear into
large endpoint degrees. Along a subsequential local IIC limit \(\nu\),
the mixed ratio converges to \(\nu[r_g(d_0)]>0\), because the mark is
bounded and local. Along a joint subsequential limit of both endpoint
records, the sign/sign ratio converges to the expectation of the product
of the two marks. Equating that expectation to the square of a unique
one-end expectation still requires the missing mixing theorem.

## 5. An annealed FK domination that does hold

This section pays the unconditioned sourceless-cluster term directly for
the actual physical current.

Write \(\varphi_v=r_v\sigma_v\), with \(r_v>0\), and let
\(j_{uv}(r)=\beta r_ur_v\). The amplitude marginal in a finite free
volume is

\[
 \mu_{\rm amp}(dr)
 =\frac{Z_{\rm I}(j(r))}{Z_\varphi}\prod_v\rho_g^{|\cdot|}(dr_v),
 \tag{QCP19}
\]

where a consistent normalized Ising partition function is used. First
sample \(r\) from (QCP19), then an ordinary Ising sourceless current with
couplings \(j(r)\). Integrating \(r\) gives exactly (QCP2) with \(A=0\).
This conditional use of Ising currents is an identity, not an assertion
that the annealed physical current obeys Ising switching.

Given \(r,n\), independently sprinkle each edge with probability
\(1-e^{-j_e(r)}\), and let

\[
 \omega_e=\max\{\mathbf1_{n_e>0},\xi_e\}.
 \tag{QCP20}
\]

Conditionally on \(r\), \(\omega\) has the FK law with \(q=2\) and
\(p_e=1-e^{-2j_e(r)}\). Here is the edgewise verification, so no
homogeneous-coupling restriction is hidden. On an open edge the sum over
even current values, with the zero-current sprinkling contribution
included, equals
\(\cosh j_e-e^{-j_e}=\sinh j_e\); the odd sum also equals
\(\sinh j_e\). A closed edge contributes \(e^{-j_e}\). Counting even
subgraphs of the open graph then gives its \(2^{k(\omega)}\) cluster
weight and the usual FK edge weights. Thus

\[
 \mathsf P^0(\text{an increasing support event})
       \le\nu_{\rm FK}(\text{the same event}),
 \tag{QCP21}
\]

where \(\nu_{\rm FK}\) is the annealed law with amplitude marginal
(QCP19). Equivalently it is obtained from the actual quartic spin field
by independently opening each equal-sign edge with probability
\(1-e^{-2\beta r_ur_v}\).

For reference, the exact source version also follows from the same
calculation. Sprinkling a physical current with sources \(x,y\), while
retaining its amplitudes, gives

\[
 \boxed{\quad
 \nu_{\rm FK}^{xy}(dr,d\omega)
 =\frac{r_xr_y\mathbf1_{x\leftrightarrow y}}{G(x,y)}
           \nu_{\rm FK}(dr,d\omega).
 \quad}
 \tag{QCP22}
\]

The factor \(r_xr_y\) is essential. Physical sources produce an
amplitude-weighted connection law, whereas the actual sign/sign
correlation is \(\nu_{\rm FK}(x\leftrightarrow y)\).

### 5.1 Critical absence of infinite clusters

**Proposition 6.** The critical annealed FK law and the sourceless
physical raw-current law have no infinite clusters.

*Proof.* The joint critical law of \((\varphi,\omega)\) is mixing:
GPPS gives mixing of the unique symmetric critical Gibbs state, and the
bond construction is a translation-equivariant local function of that
state and independent edge uniforms. The joint law is also invariant
under \(\varphi\mapsto-\varphi\).

We verify finite energy of the annealed bond marginal. In a finite volume,
conditional on amplitudes and all other bonds, the FK open probability
on \(e=uv\) lies between

\[
 \frac{1-e^{-2\beta r_ur_v}}{1+e^{-2\beta r_ur_v}}
 \quad\text{and}\quad 1-e^{-2\beta r_ur_v}.
 \tag{QCP23}
\]

The bounds hold for both possible connectivity relations between the
endpoints outside \(e\). Testing them against bounded nonnegative
cylinder functions of amplitudes and other bonds, and passing to the
critical free-volume limit, proves the same conditional inequalities in
infinite volume. A monotone-class argument extends the conditioning to
all amplitudes and other bonds. Since amplitudes are finite and strictly
positive almost surely, averaging over them proves strict finite energy
for the bond marginal. BK therefore gives at most one infinite cluster.

If it existed, ergodicity would make its existence an almost-sure event.
All its vertices have the same spin sign. The sign of this unique
infinite cluster is a translation-invariant random variable in the joint
law; spin-flip symmetry makes its two values equally likely. This
contradicts ergodicity of the joint mixing law. Thus no infinite FK
cluster exists.

For the sourceless marginal, the same recursion as (QCP13) gives
\(\mathsf E^0(d_v+1)\le4g\langle\varphi_v^4\rangle\le12gS^2\).
The finite-volume coupling (QCP20) therefore passes to a joint
subsequential limit using the local count bounds. Its marginals are the critical sourceless
current and the just identified FK law, and support inclusion survives
locally. Hence the current also has no infinite cluster. \(\square\)

In particular, for each fixed finite \(B\),

\[
 \mathsf P^0(B\leftrightarrow\mathbb Z^3\setminus\Lambda_R)
       \longrightarrow0\qquad(R\to\infty).
 \tag{QCP24}
\]

This also bounds sourceless tangled connections, whose projection is
contained in the raw occupied graph. It is an unconditioned estimate;
the source-path exploration discussed next changes the residual law.

## 6. The exact two-mark source-splitting identity

Take three distinct sites \(x,u,y\). Define

\[
 A=\delta_x+\delta_y,\qquad
 C=A+2\delta_u,\qquad
 D=\delta_x+\delta_u,\qquad
 E=\delta_u+\delta_y,
\]
\[
 a_{xy}(u)=\frac{G(x,u)G(u,y)}{G(x,y)},\qquad
 h_{xy}(u)=\frac{\langle\varphi_x\varphi_u^2\varphi_y\rangle}{G(x,y)}.
 \tag{QCP25}
\]

Let \(\mathcal F_u\) be the GPPS switching event for the allocation
\((D,E)\) of the four labels in \(C\). Since \(E\) consists of exactly
two labels, it says that the designated \(u\)-label and the \(y\)-label
belong to the same tangled component. It is not the event that an
arbitrary half-edge in the physical block \(u\) reaches \(y\).

GPPS gives exactly

\[
 \mathbf P^{C,0}(\mathcal F_u)
       =\frac{G(x,u)G(u,y)}{\langle\varphi_x\varphi_u^2\varphi_y\rangle}
       =\frac{a_{xy}(u)}{h_{xy}(u)}.
 \tag{QCP26}
\]

The extra source pair cannot be replaced by \(\varphi_u^2=1\). On raw
currents define

\[
 q_u(n)=\frac{M_{d_u(n)+2}}{M_{d_u(n)}}.
\]

Then the full change of measure is

\[
 \frac{d\mathsf P^C}{d\mathsf P^A}(n)
       =\frac{q_u(n)}{h_{xy}(u)}.
 \tag{QCP27}
\]

To state a compensated switch without identifying different tangle
spaces, let \(\mathcal Q_u\) sample raw currents from
\(\mathsf P^A\otimes\mathsf P^0\), then sample the *augmented*
four-source tangle kernel \(\rho^{C,0}_{n_1,n_2}\). For every bounded
observable \(F\) of the unlabelled augmented tangled graph, GPPS and
(QCP27) yield

\[
 \boxed{\quad
 \mathcal Q_u\!\left[q_u(n_1)\mathbf1_{\mathcal F_u}F\right]
       =a_{xy}(u)\,\mathbf E^{D,E}[F].
 \quad}
 \tag{QCP28}
\]

Thus a correctly normalized nonnegative splitting variable exists, with
mean \(a_{xy}(u)\). Its extra weight is not merely a harmless constant:
it depends on the degree in the first current, which is changed by a
colour switch. The reciprocal \(1/q_u\) is bounded by \(1/M_2\), but
that bound does not make it invariant under switching. Further, adding
the two source labels changes the local partition space and its kernel.

There is no integrability catastrophe in this formulation. For \(p\ge1\),
Jensen and (QCP4) imply

\[
 \mathsf E^A q_u(n)^p
 \le\frac{\langle\varphi_x\varphi_y\varphi_u^{2p}\rangle}{G(x,y)}
 \le(2p-1)!!S^p
       \left(1+2p\frac{a_{xy}(u)}S\right).
 \tag{QCP29}
\]

Nevertheless the laws \(\mathcal Q_u\) differ with \(u\). They may be
coupled by adding many conditional tangle samples, but GPPS does not
then identify the product of the two splitting variables with one
two-site source insertion: the graph and kernel used by the first
variable differ from those used by the second. A common augmented
construction with a suitable covariance estimate is still required.
Neither (QCP28) nor the moment bound (QCP29) proves concentration of an
annular average.

## 7. A residual-law obstruction on three edges

The difficulty with explored clusters is already visible without an
infinite-volume or critical limit. Consider the star with centre \(u\),
leaves \(x,y,z\), and edges \(xu,uy,uz\). Give the physical current
sources \(x,y\), and reveal

\[
 n_{xu}=n_{uy}=1.
\]

Parity forces \(n_{uz}=k\) to be even. Conditional on that revelation,
the law of the untouched branch count is

\[
 \mathsf P^{xy}(n_{uz}=k\mid n_{xu}=n_{uy}=1)
       \ \propto\ \frac{\beta^k}{k!}M_{k+2}M_k,
       \qquad k=0,2,4,\ldots.
 \tag{QCP30}
\]

The factors from \(x,y\) and the two revealed edges cancel in the
normalization. The ordinary sourceless physical current on the remaining
edge \(uz\) instead has law

\[
 \mathsf P^0_{\{uz\}}(n_{uz}=k)
       \ \propto\ \frac{\beta^k}{k!}M_k^2.
 \tag{QCP31}
\]

The likelihood ratio of (QCP30) to (QCP31), before normalization, is
\(q(k)=M_{k+2}/M_k\). It is strictly increasing over even \(k\):
strict Cauchy–Schwarz gives
\(M_{k+4}M_k>M_{k+2}^2\), since the quartic amplitude is not constant.
Therefore the residual branch law in (QCP30) strictly stochastically
dominates (QCP31); in particular its probability of \(n_{uz}>0\) is
strictly larger.

This disproves the proposed identity, or domination by the ordinary
sourceless current, for this natural raw-path revelation. It does not
disprove a more carefully designed tangled exploration, or domination
by a different enlarged field. It shows exactly why the valid
unconditioned domination in Section 5 cannot be applied to the residual
law without another argument. The path has increased the moment index
at \(u\) by two, including for branch edges untouched by the path.

## 8. Remaining target and a concrete continuation point

The two assertions needed to finish the direct fixed-\(g\) projection are
still

\[
 \lim_{|y|\to\infty}\mathsf P^{0y}(E)
       \text{ exists independently of the way }y\to\infty,
 \tag{QCP32a}
\]
\[
 \mathsf E^{0y}[f(n|_{B(0,r)})h(n|_{B(y,r)})]
 -\mathsf E^{0y}[f(n|_{B(0,r)})]
  \mathsf E^{0y}[h(n|_{B(y,r)})]\longrightarrow0
 \tag{QCP32b}
\]

for bounded local \(f,h\), with the appropriate translated endpoint
coordinates. The conclusions of this note give compactness, positive
endpoint coefficients, and unconditioned critical cluster control. They
do not establish either displayed assertion.

A focused next construction would have to do both of the following:

1. Put the compensated variables of (QCP28) on one augmented tangle space
   and bound their covariances across regular annuli, retaining the
   colour-degree weights and all source labels.
2. Give a source-path or source-cluster exploration whose residual
   amplitude/moment bias is controlled by a critical nonpercolating law,
   or bound its annulus-crossing probabilities directly. The star
   calculation rules out declaring that residual law sourceless.

Once (QCP32a)–(QCP32b) hold, the bounded SO mark and the positivity in
(QCP18) immediately supply the actual sign/physical scalar projection.
Until then, the correct recorded progress is the proved weaker theorem
and the explicit source and residual-law obstructions above.
