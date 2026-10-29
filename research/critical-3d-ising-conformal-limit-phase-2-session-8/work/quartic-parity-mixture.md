# Quartic parity mixtures: even cycles, parallel paths, and conditional failure

Date: 2026-10-28, America/Los_Angeles. Eleventh exploration batch.
Starting main: 89a25c04e947ccdd0e4eee49ca8d233b15c1842e.
The preceding QCA note is in the published batch 581647a.
Status: author derivations with inherited inputs stated explicitly;
no independent audit, formal certification, or literature-priority claim.

## 1. Results and the remaining distinction

This continues
[quartic-cycle-association.md](quartic-cycle-association.md), abbreviated
QCA, for the actual prior
\(\rho_g(dt)\propto e^{-g(t^2-1)^2}dt\), \(g>0\).
All current statements below are finite-volume identities or
inequalities, valid at the actual \(\beta_c(g)\). Their fixed-current
parts are independent of the positive coupling after its common
edge factor cancels.

The new results concern the parity mixture left in QCA11.

* An actual class with even-multiplicity cycle edges now satisfies the
  desired coefficient inequality. It consists of one unit-current
  source path and a complementary tree of arbitrary positive even
  multiplicities. The even tree may have arbitrary branches.
* A common-activity moment argument proves the inequality for unit
  parallel-path components with any odd number of paths between the
  sources. It also treats an even number of paths with the two source
  legs attached at one terminal. The new nearest-neighbor cases
  include five paths and the four-path component with two source legs.
* On the three-path component, the amplitude marginal itself fails
  the competitive FKG lattice condition. Revealing a single rotated
  parity on the third path can moreover make the covariance of the
  other two marked amplitudes exactly \(-M_2^2\), uniformly in path
  length. Thus a proof of the unconditioned inequality cannot be
  replaced by history-uniform parity association.

The unconditioned coefficient inequality on arbitrary overlapping
cycles and arbitrary even multiplicities is still open. No estimate
of the normalized critical exceptional probability is supplied.

## 2. Frozen notation and the exact remaining covariance

Let x,y,u,v be distinct. Fix a total current N with
\(W_0(N)>0\), so \(\partial N=\{x,y\}\). Use
\[
 Y_z=\frac{W_{(x+z,z+y)}(N)}{W_{(x+y,0)}(N)},\qquad
 T_{uv}=\frac{W_{(x+u+v+y,u+v)}(N)}
                  {W_{(x+y,0)}(N)}.
 \tag{QPM1}
\]
The multiplicities in these source allocations are retained.

QSC and QCA give a positive rotated measure \(\Pi_N\) on amplitudes
\(a_z,b_z>0\) and red counts \(j_e\in\{0,\ldots,N_e\}\), with
\(\partial j=\{x,y\}\). Its weight is
\[
 \prod_e\binom{N_e}{j_e}
 \prod_z a_z^{d_z(j)+A_z}b_z^{d_z(N)-d_z(j)}
            \prod_z\widetilde\rho_g^+(da_z\,db_z),
 \qquad A=\delta_x+\delta_y,
 \tag{QPM2}
\]
where
\[
 \widetilde\rho_g^+(da\,db)\propto
 e^{-g(a^4+b^4)/2-3ga^2b^2+2g(a^2+b^2)}\,da\,db.
 \tag{QPM3}
\]
Set
\[
 B_z=(a_z^2-b_z^2)/2,\qquad
 M_2=\int t^2\rho_g(dt).
\]
The inherited exact identity is
\[
 T_{uv}-Y_uY_v=\operatorname{Cov}_{\Pi_N}(B_u,B_v).
 \tag{QPM4}
\]

For a fixed red-edge parity p, summing counts gives the edge factor
\[
 F_{n,p}(A,B)=
 \sum_{\substack{0\le j\le n\\j\equiv p\ (2)}}\binom nj A^jB^{n-j}.
 \tag{QPM5}
\]
QCA9 proves that the amplitude law at each complete parity p is
associated in the competitive order \(a\uparrow,b\downarrow\).
Thus, writing \(\pi_N\) for the parity law and
\(b_z(p)=E_{\Pi_N}[B_z\mid p]\),
\[
 \operatorname{Cov}_{\Pi_N}(B_u,B_v)
 =E_{\pi_N}\operatorname{Cov}(B_u,B_v\mid p)
          +\operatorname{Cov}_{\pi_N}(b_u,b_v),
 \quad
 \operatorname{Cov}(B_u,B_v\mid p)\ge0.
 \tag{QPM6}
\]
The existing proof of this conditional association is unchanged and
is not rechecked here.

Two elementary identities will be used. If n is even, then
\[
 F_{n,p}(A,B)=F_{n,p}(B,A)\qquad(p=0,1).
 \tag{QPM7}
\]
This follows by replacing j with \(n-j\), which preserves parity.
At a non-source interior vertex of a unit-count path, the conditional
mean of B is
\[
 E[B\mid\text{red path}]=M_2,\qquad
 E[B\mid\text{blue path}]=-M_2.
 \tag{QPM8}
\]
Indeed, the two densities are proportional to
\(a^2\,d\widetilde\rho_g^+\) and
\(b^2\,d\widetilde\rho_g^+\). The rotation gives
\[
 \widetilde M_{2,0}=M_2,\qquad
 \widetilde M_{4,0}-\widetilde M_{2,2}=2M_2^2,
\]
which proves QPM8. At distinct such vertices the amplitudes are
independent once the path colors are specified.

## 3. A mixed unit/even cycle with arbitrary even tree branches

Let P be a simple path from x to y with \(N_e=1\) on its edges.
Let H be a finite tree containing x and y, such that
\(P\cap H=\{x,y\}\) at the vertex level.
Every edge of H has an arbitrary positive even multiplicity.
Suppose the source component of N is exactly \(P\cup H\).

The graph has one cycle, consisting of P and the unique x--y path
inside H, and may have arbitrary tree branches attached to that
cycle. Its cycle has both unit and even-multiplicity edges, so the
odd-cycle hypothesis of QCA18 does not apply.

**Theorem 1 (even-tree complement).** Under these hypotheses,
\[
 \boxed{T_{uv}(N)\ge Y_u(N)Y_v(N).}
 \tag{QPM9}
\]
The conclusion holds for any distinct nonsource u,v in the source
component, including vertices in the even tree branches.

*Proof.* The red parity is constant along P; call its value
\(\theta\in\{0,1\}\). Because P has unit counts, its actual red
counts are also all equal to \(\theta\).

If \(\theta=1\), the parity on H is sourceless. Since H is a tree,
every H-edge has parity zero. If \(\theta=0\), the H-parity has
sources x,y, so it is one on the unique H-path from x to y and
zero on every branch. Hence exactly two complete parity patterns
are possible.

Integrate the interior amplitudes of P. Every such vertex contributes
the same factor \(M_2\), independently of \(\theta\).
Including the source factor \(a_xa_y\), the remaining law on H is
\[
 \Lambda_1(da\,db)\propto
 a_x^2a_y^2
 \prod_{z\in H}\widetilde\rho_g^+(da_z\,db_z)
 \prod_{e=zw\in H}F_{N_e,0}(a_za_w,b_zb_w)
 \tag{QPM10}
\]
when \(\theta=1\), and
\[
 \Lambda_0(da\,db)\propto
 a_xb_xa_yb_y
 \prod_{z\in H}\widetilde\rho_g^+(da_z\,db_z)
 \prod_{e=zw\in H}F_{N_e,p_e^0}(a_za_w,b_zb_w)
 \tag{QPM11}
\]
when \(\theta=0\), with \(p^0\) the unique H-path parity above.

By QPM7, every factor in QPM11 is invariant under the simultaneous
exchange \(a_z\leftrightarrow b_z\) at all vertices of H.
The same is true of its source factor. Since each B changes sign,
\[
 \Lambda_0 B_z=0\qquad(z\in H).
 \tag{QPM12}
\]

Remove the factor \(a_x^2a_y^2\) from QPM10, and call the resulting
probability law \(\Lambda_{\mathrm{sym}}\).
It has the same global exchange symmetry, and hence
\(\Lambda_{\mathrm{sym}}B_z=0\).
It is associated in the competitive order by the fixed-parity
argument of QCA: removing the one-coordinate source factors does
not affect any lattice inequality.
The multiplier \(a_x^2a_y^2\) is increasing in that order.
Consequently
\[
 \Lambda_1 B_z
 =\frac{\operatorname{Cov}_{\Lambda_{\mathrm{sym}}}
                  (B_z,a_x^2a_y^2)}
        {\Lambda_{\mathrm{sym}}(a_x^2a_y^2)}
 \ge0.
 \tag{QPM13}
\]
The unbounded observables cause no integrability problem: fixed N
only adds polynomial weights to the quartic density. Increasing
truncation and finite moments justify the FKG use.

For a vertex in the interior of P, QPM8 gives the two means
\(-M_2,+M_2\). For a vertex in H, QPM12--QPM13 gives
\(0,\Lambda_1B_z\), with the latter nonnegative.
Thus all conditional B-means increase together as \(\theta\)
changes from zero to one. Each complete parity sector is associated
by QCA9. The two terms in QPM6 are therefore nonnegative, proving
QPM9. \(\square\)

Writing \(\pi_i=\Pr_{\Pi_N}(\theta=i)\), and
\[
 \Delta_z=
 \begin{cases}
  2M_2,&z\in P\setminus\{x,y\},\\
  \Lambda_1 B_z,&z\in H,
 \end{cases}
 \qquad \Delta_z\ge0,
\]
the proof gives the exact decomposition
\[
 T_{uv}-Y_uY_v
 =\pi_0 C_{uv}^{(0)}+\pi_1 C_{uv}^{(1)}
                  +\pi_0\pi_1\Delta_u\Delta_v,
 \qquad C_{uv}^{(i)}\ge0.
 \tag{QPM14}
\]
When one mark is in the interior of P and the other lies in H,
the within-sector covariances are zero by conditional independence.
For two distinct interior P-marks they are also zero. In particular,
\[
 T_{uv}-Y_uY_v=4M_2^2\pi_0\pi_1
 \quad\text{for distinct }u,v\in P\setminus\{x,y\}.
 \tag{QPM15}
\]

The argument uses symmetry and the signs of the sector means; it
does not claim stochastic ordering of the two full amplitude laws.
That stronger ordering would require a separate estimate for the
even-edge parity switch.

If a marked site lies outside the source component, its splitting
weight is zero and QPM9 is automatic. Other occupied components
are unrestricted. The earlier exact factorization across unit-current
bridges also remains available, but is not used to bypass the
even cycle treated here.

## 4. A common-activity parity moment lemma

The next result handles overlapping cycles through a different
mechanism.

Let \(\mu\) be a finite positive measure on \((0,\infty)\) with the
moments below finite. For \(k\ge2\), assign to a binary vector
\(\theta\in\{0,1\}^k\) the weight
\[
 w(\theta)=\int X^{|\theta|}\,\mu(dX),
 \tag{QPM16}
\]
and restrict \(|\theta|\) to one chosen parity. Define
\[
 E_m(X)=\sum_{r\ {\rm even}}\binom mr X^r,\qquad
 O_m(X)=\sum_{r\ {\rm odd}}\binom mr X^r,
 \qquad E_m-O_m=(1-X)^m.
 \tag{QPM17}
\]

**Lemma 2.** Any two distinct binary coordinates have nonnegative
covariance in either of these cases:

(a) k is even and the allowed total parity is even;

(b) k is odd, the allowed total parity is odd, and
\[
 \int f(X)\,\mu(dX)
 =\int X^{k-1}f(1/X)\,\mu(dX)
 \tag{QPM18}
\]
for the integrable functions used below.

*Proof.* Put \(m=k-2\). The unnormalized two-coordinate table has
entries A for 00, B for 11, and C for each of 10,01.
Their covariance is
\[
 \operatorname{Cov}(\theta_1,\theta_2)
       =\frac{AB-C^2}{(A+B+2C)^2}.
 \tag{QPM19}
\]

In case (a),
\[
 A=\int E_m\,d\mu,\quad
 B=\int X^2E_m\,d\mu,\quad
 C=\int XO_m\,d\mu,\quad D=\int XE_m\,d\mu.
\]
Cauchy--Schwarz gives \(AB\ge D^2\).
Since m is even,
\[
 D-C=\int X(1-X)^m\,d\mu\ge0.
 \tag{QPM20}
\]
All quantities are nonnegative, so \(AB\ge C^2\).

In case (b),
\[
 A=\int O_m\,d\mu,\quad
 B=\int X^2O_m\,d\mu,\quad
 C=\int XE_m\,d\mu,\quad D=\int XO_m\,d\mu.
\]
Again \(AB\ge D^2\). Now m is odd. Put
\(I=\int X(1-X)^m\,d\mu\). By QPM18,
\[
 I=\int(X-1)^m\,d\mu=-\int(1-X)^m\,d\mu,
\]
so
\[
 D-C=-I=\frac12\int(1-X)^{m+1}\,d\mu\ge0.
 \tag{QPM21}
\]
Thus \(AB\ge C^2\) here too. \(\square\)

There is an explicit nonnegative decomposition:
\[
 AB-C^2=(AB-D^2)+(D-C)(D+C).
 \tag{QPM22}
\]
The first summand is the Cauchy--Schwarz variance defect; the second
is the positive even-power integral in QPM20 or QPM21 multiplied
by \(D+C\). This proves a two-coordinate statement. It does not
declare the parity support a lattice or assert an FKG theorem for
arbitrary increasing functions of all coordinates.

## 5. Actual unit-current parallel-path components

### 5.1 An odd number of paths between the sources

Suppose the source component consists of k internally vertex-disjoint
unit-current paths from x to y, with k odd and \(k\ge3\).
Let u,v be distinct interior path vertices.
The interior amplitudes contribute \(M_2\) at every site,
regardless of path color, and each path has one color
\(\theta_i\in\{0,1\}\). An odd number of paths are red.

At the two source vertices set
\[
 X=\frac{a_xa_y}{b_xb_y},\qquad
 \mu(d a_x\,d b_x\,d a_y\,d b_y)
   =a_xa_y(b_xb_y)^k
       \widetilde\rho_g^+(da_x\,db_x)
       \widetilde\rho_g^+(da_y\,db_y).
 \tag{QPM23}
\]
Use its pushforward under X as the measure in Lemma 2.
A path-color vector with s red paths has exactly the weight
\(\int X^s\,d\mu\), up to the common interior factor.
Simultaneously exchanging \(a\leftrightarrow b\) at both endpoints
maps X to \(1/X\) and the density multiplier to \(X^{k-1}\)
times its original value. Thus QPM18 holds.

By Lemma 2(b), distinct path colors are positively correlated.
Using QPM8 and conditional independence gives
\[
 \operatorname{Cov}_{\Pi_N}(B_u,B_v)
      =4M_2^2\operatorname{Cov}(\theta_i,\theta_j)\ge0
       \quad(i\ne j).
 \tag{QPM24}
\]
If u,v lie on the same path, the corresponding formula is
\(4M_2^2\operatorname{Var}(\theta_i)\ge0\).
Consequently \(T_{uv}\ge Y_uY_v\).

This includes five unit paths, whose source vertices have degree
five and which can be embedded in the cubic lattice. It is not
restricted to the three-path example computed in QCA. The
finite-graph statement for arbitrary odd k is also valid, while
the actual nearest-neighbor cubic geometry bounds its terminal
degree by six.

### 5.2 An even number of paths with two source legs at one terminal

Let L,R be terminals joined by k internally vertex-disjoint
unit-current paths, with k even.
Attach two additional unit edges \(xL\) and \(yL\), where x,y
are distinct source leaves. There are no other occupied edges in
this component. The source bridges force their red counts to one.
An even number of L--R paths are red.

Integrating the source leaves contributes a common constant and
the factor \(a_L^2\). Thus the path-color weights have QPM16 with
the pushforward of
\[
 d\mu=a_L^2(b_Lb_R)^k
           d\widetilde\rho_g^+(a_L,b_L)
           d\widetilde\rho_g^+(a_R,b_R),
 \qquad X=\frac{a_La_R}{b_Lb_R}.
 \tag{QPM25}
\]
No inversion symmetry is needed: Lemma 2(a) applies directly.
Therefore QPM24 and the coefficient inequality hold for two
distinct interior path marks, whether on the same or different paths.

The new cubic-lattice case is k=4: the degree at L is six, the degree
at R is four, and all other nonsource degrees are two.
For example take L at the origin and R far along the first
coordinate axis, using the straight path and three offset paths
at positive second, negative second, and positive third coordinate,
with source leaves in the remaining negative first and negative
third directions. Extra ambient bonds have count zero.
The theorem concerns interior path marks; it makes no additional
claim here for a mark at the non-source terminal R.

In both constructions, subdividing paths changes only the common
factor \(M_2^{\text{number of added vertices}}\).
The normalized color law and the displayed marked covariance are
therefore unchanged.

## 6. Why a global or history-uniform FKG argument cannot replace the mixture

The three-path graph gives two exact obstructions. They do not
contradict its unconditioned positive covariance.

### 6.1 The amplitude marginal fails the competitive lattice condition

Take the unit-current three-path source component.
For fixed amplitudes put
\[
 \lambda_i=
 \frac{a_xa_y}{b_xb_y}
 \prod_{z\in P_i\setminus\{x,y\}}\left(\frac{a_z}{b_z}\right)^2.
\]
After summing the allowed path colors, the amplitude density is a
positive product of single-vertex factors times
\[
 Z(\lambda_1,\lambda_2,\lambda_3)
     =\lambda_1+\lambda_2+\lambda_3+\lambda_1\lambda_2\lambda_3.
 \tag{QPM26}
\]
Choose u on \(P_1\) and v on \(P_2\), and let
\(\alpha_z=\log a_z\), as in QCA.
Only \(\lambda_1\) depends on \(\alpha_u\), with logarithmic
derivative two; only \(\lambda_2\) depends on \(\alpha_v\).
Direct differentiation gives
\[
 \frac{\partial^2}{\partial\alpha_u\,\partial\alpha_v}
      \log Z
 =\frac{4\lambda_1\lambda_2(\lambda_3^2-1)}{Z^2}.
 \tag{QPM27}
\]
This is strictly negative on the nonempty open region
\(0<\lambda_3<1\).
The other logarithmic density factors have no mixed derivative
between these two distinct vertices. Since the quartic density is
positive everywhere, QPM27 disproves the competitive FKG lattice
condition for the full amplitude marginal itself, for every finite
g. A small coordinate rectangle inside that open region gives the
corresponding strict lattice-inequality violation by integration
of the mixed derivative.

This strengthens the earlier observation that the color support
is not a sublattice. Marginalizing the parity variables does not
restore the sufficient amplitude lattice condition.

### 6.2 One partial parity reveal gives a negative covariance

Let e be any edge on \(P_3\), and condition on its rotated red
parity being zero. Unit counts and the degree-two path interiors
force all of \(P_3\) to be blue. The source-parity constraint then
forces exactly one of \(P_1,P_2\) to be red.

The two remaining patterns have equal weight: each source vertex
has one incident red path, and every interior vertex contributes
the same \(M_2\). Hence they each have conditional probability
one-half. For u on \(P_1\) and v on \(P_2\), QPM8 gives
\[
 E_{\Pi_N}[B_u\mid p_e=0]
 =E_{\Pi_N}[B_v\mid p_e=0]=0,
\]
\[
 \boxed{
 \operatorname{Cov}_{\Pi_N}(B_u,B_v\mid p_e=0)=-M_2^2<0.
 }
 \tag{QPM28}
\]
The full conditional amplitude covariance within either completed
parity pattern is zero for these marks. The entire negative term
comes from mixing the two remaining patterns.

Writing
\[
 q_0=\frac{M_4-M_2^2}{2}>0,\qquad
 q_1=\frac{M_4+3M_2^2}{2}>q_0,
\]
the actual probability of this partial reveal is
\[
 \Pr_{\Pi_N}(p_e=0)=\frac{2q_0^2}{3q_0^2+q_1^2}>0.
 \tag{QPM29}
\]
It depends on g but not on the path lengths.
The paths can be lengthened and routed so that e and the two
marked vertices are mutually far apart, without changing QPM28
or QPM29. Every current degree remains at most three.

The same mechanism appears in the larger parallel bundles:
reveal enough other path parities that the last two must have
opposite colors. Their two arrangements have equal common-activity
weight, so their marked covariance is again \(-M_2^2\).

This is an obstruction to a **uniform conditional** association
or decaying signed-error bound after arbitrary partial rotated-parity
records. It is not a counterexample to
\(T_{uv}\ge Y_uY_v\) in the original unconditioned \(\Pi_N\).
In fact QCA27 proves that its full theta covariance is positive.
It is also not a statement about QEC's original-current parity
exploration: the rotated allocation parities here are different
random variables.

## 7. Consequence for the averaged signed error

Retain QSC's physical kernel
\[
 \mathcal K_{uv}=
 G(u,v)^2+\frac{G(u,v)}{G(x,y)}
       [G(x,u)G(v,y)+G(x,v)G(u,y)]
\]
and \(a_z=G(x,z)G(z,y)/G(x,y)\).
The earlier uniform moments imply
\(E(Y_uY_v)^p\le C_p\min(a_u,a_v)\), \(p>1\).

In QCA's favorable finite-current list one may now additionally
include:

1. the unit-path/even-tree source component of Theorem 1, with
   arbitrary nonsource marks;
2. the odd parallel-path component of Section 5.1 with interior marks;
3. the even parallel-path component of Section 5.2 with interior marks.

Let \(\mathcal E_{xy;u,v}\) be the source-connected event remaining
after these cases, the earlier odd-cycle cactus/theta cases, and
unit-current bridge factorization have been excluded.
Exactly the same nonnegative-term/Hölder argument gives
\[
 \boxed{
 E Y_uY_v\le \mathcal K_{uv}
 +C_p^{1/p}\min(a_u,a_v)^{1/p}
       \Pr(\mathcal E_{xy;u,v})^{1-1/p}.
 }
 \tag{QPM30}
\]
All events and identities in this statement are finite-volume.
No global support classification is passed through an infinite-volume
local weak limit without an estimate.

The unrestricted signed formulation remains
\[
 E Y_uY_v
 \le \mathcal K_{uv}
 +E\big[-\operatorname{Cov}_{\pi_N}(b_u,b_v)\big]_+.
 \tag{QPM31}
\]
The new exact examples explain two constraints on a proposed bound
for this last quantity. Global competitive FKG of the amplitude
marginal is false, and its analogue after arbitrary partial parity
records is false even by an order-one amount. Neither obstruction
requires the unconditioned signed error to be positive. A proof
must retain the averaging or use a different representation.

## 8. Exploratory calculation and provenance

A finite computation was used to look for an unfavorable parity
mixture before selecting the proofs above. It is not a sign
certificate and no theorem depends on its output.

The graph was the six-vertex nearest-neighbor \(2\times3\) rectangle,
with vertices \(0,1,2\) on one row and \(3,4,5\) on the other, and
edges
\[
 01,\ 12,\ 34,\ 45,\ 03,\ 14,\ 25.
\]
The search considered \(N_e\in\{1,2,3\}\), \(\sum_eN_e\le13\),
and exactly two odd-degree vertices, used as x,y. This gives
499 admissible total currents. For every such N it examined the
six unordered pairs among the four nonsource vertices, at
\(g=0.1,0.5,2,10,50\): 14,970 numerical parity-covariance values.

For each g the one-site even moments were integrated on
\((0,\infty)\) with SciPy quadrature. Rotated moments were computed
from the finite binomial expansion
\[
 \widetilde M_{r,s}=
 2^{-(r+s)/2}
 \sum_{i=0}^{r}\sum_{j=0}^{s}
   \binom ri\binom sj(-1)^j
       M_{r+s-i-j}M_{i+j},
 \tag{QPM32}
\]
for even r,s, with odd one-site moments zero.
All admissible red count allocations were then enumerated,
grouped by their edge parity, and summed with the exact binomial
weights of QPM2. The code ran through uv.
No negative parity-mixture covariance was found in that finite
floating-point search. Quadrature and cancellation were not
interval-certified; the search does not prove the universal
inequality or exclude a counterexample on another graph.

The proved statements use QCA's actual quartic replica measure and
conditional FKG theorem, source-parity on a tree, amplitude exchange
symmetry, and the displayed Cauchy--Schwarz calculations.
The current moment and physical-kernel inputs in Section 7 remain
those of [QSC](quartic-splitting-covariance.md) and
[AQS](augmented-quartic-splitting.md).
No new external theorem or conclusion for a different spin model
is substituted for the actual quartic parity mixture.

