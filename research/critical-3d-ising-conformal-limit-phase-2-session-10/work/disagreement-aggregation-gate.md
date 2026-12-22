# A paid disagreement-curvature gate on a homogeneous critical rectangle

Date: 2026-10-29 (UTC). Session-10 eighth exploration batch, starting at
TheorySwampland/ising-model-cache,
cda7b232ea2e2dd6aaf430f2127e4e5f292209d8.
The root instructions and complete current unit ENTRY were read
afresh. This is author exploration and a new exact computation.
The transfer was run once; subsequent interval certification used its
saved polynomials. No earlier checker or partition calculation was
rerun.

## 1. New results and their physical scope

For the homogeneous free Ising model on the actual
\(4\times4\times2\) nearest-neighbor prism, split the source into its
two reflected 16-spin halves \(X,Y\). Throughout
\[
             \frac{101}{500}\le\tanh\beta\le\frac14,
\]
the exact common-law source moments satisfy the SC gate
\[
       G_{1/5,1}>\frac1{20}V(X+Y)^2.
\]
The child Binder premise is certified on the same interval. The
certificate also proves that every nonzero positive combination
\(\alpha X+\gamma Y\) has Binder ratio greater than \(1/5\).
The interval contains the prescribed infinite-lattice critical
coupling, so these statements apply to this finite homogeneous graph
with every bond equal to \(\beta_c\).

This pays a specific disagreement-curvature comparison in an actual
cyclic cubic subgraph. It is not an invocation of the gate as an
unproved premise. The proof is a small exact transfer calculation,
followed by four strictly positive degree-128 Bernstein
certificates on the whole coupling interval. There is no grid of
couplings or source interpolation weights.

The computation also supplies a genuinely new 32-spin free defect
anchor:
\[
             D_{32}(\tanh\beta=101/500)
                      =3937.007284807647\ldots.
\]
Its exact fraction is saved in the report. The companion
[finite-volume-aggregation-transfer.md](finite-volume-aggregation-transfer.md)
uses this anchor and the existing CJN/SA engine to strengthen the
original infinite critical-state 32- and 64-spin Binder bounds.
That anchor transfer is distinct from transferring the common-law
merge gate, which still requires a physical variance-capture bound.

There is also an analytic contribution. The source-moment closure
for two independent replicas extends to the exact folded
disagreement law of joined halves after subtracting one explicit
physical square covariance. This gives a positive, convex
quartic source functional and conditional-domain fourth-moment
bounds with their correct joined-half scope. It does not assert a
new independence or observation-channel identity.

## 2. The exact joined-half law and its moment correction

### 2.1 Keep the actual cut and conditional couplings

Let a finite free zero-field graph consist of a half \(L\), its
reflected copy, identical internal couplings \(J_{ij}\ge0\), and
matching cross bonds \(i\leftrightarrow i^\vartheta\) with couplings
\(K_i\ge0\). There are no fixed vertices or additional nonmatching
cross bonds. This is the setting of CR14--CR19 in
[collective-response-flow.md](collective-response-flow.md).

For two reflected sources
\(X=\sum_{i\in L}w_i\sigma_i\),
\(Y=\sum_{i\in L}w_i\tau_i\), \(w_i\ge0\), use
\[
\begin{gathered}
 v=EX^2=EY^2,\quad c=EXY,\quad
 d=-\kappa_4(X),\\
 e=-\kappa_4(X,X,X,Y)=-\kappa_4(X,Y,Y,Y),\qquad
 f=-\kappa_4(X,X,Y,Y),\\
 U=X-Y,\quad S=X+Y,\quad
 u=EU^2=2(v-c),\quad s=ES^2=2(v+c).
\end{gathered}
\tag{DG1}
\]
All ordinary moments here belong to one joined physical law.

The disagreement set \(A=\{i:\sigma_i\ne\tau_i\}\) has the exact law
\[
 \nu_{\mathbf K}(A)\ \propto\
 Z_A(2J)Z_{A^c}(2J)
                  \exp\!\left(-2\sum_{i\in A}K_i\right).
\tag{DG2}
\]
Conditional on \(A\), the disagreement and agreement spins are
independent free Ising models on the induced graphs \(A,A^c\), with
couplings \(2J\). These are the doubled conditional couplings from
CR14, not independent original-\(J\) halves.

Let \(Q\) and \(P\) denote the conditional source sums on \(A\) and
\(A^c\), so \(X=Q+P\), \(Y=P-Q\). Put
\[
\begin{gathered}
 F(A)=E_A Q^2,\quad G(A)=E_{A^c}P^2,\quad
 M=F+G,\quad R=G-F,\\
 \Delta_-(A)=-\kappa_{4,A}(Q),\quad
 \Delta_+(A)=-\kappa_{4,A^c}(P),\quad
 \Delta=\Delta_-+\Delta_+.
\end{gathered}
\]
Empty domains contribute zero. Conditional means vanish, giving
\[
\begin{array}{ll}
 E[X^2\mid A]=M,&E[XY\mid A]=R,\\
 E[X^4\mid A]=3M^2-\Delta,&
 E[X^3Y\mid A]=3MR-(\Delta_+-\Delta_-),\\
 E[X^2Y^2\mid A]=M^2+2R^2-\Delta.&
\end{array}
\tag{DG3}
\]
For example the last line follows from
\(X^2Y^2=(P^2-Q^2)^2\) and conditional independence. Consequently
\[
\begin{aligned}
 d&=E_\nu\Delta-3\operatorname{Var}_\nu M,\\
 e&=E_\nu(\Delta_+-\Delta_-)
                       -3\operatorname{Cov}_\nu(M,R),\\
 f&=E_\nu\Delta-\operatorname{Var}_\nu M
                       -2\operatorname{Var}_\nu R.
\end{aligned}
\tag{DG4}
\]
These formulas expose both the conditional doubled-model deficits
and the fluctuations of their actual random domains.

In particular, write
\(\mathcal C=-\operatorname{Cov}_\nu(F,G)\ge0\), where the sign is
the FKG/domain-monotonicity statement proved in CR15--CR17. Then
\[
\begin{aligned}
 J&:=us-E[U^2S^2]=16\mathcal C=2(d-f),\\
 e-f&=2\{\mathcal C-D(Q)\},\\
 D(Q)&=E_\nu\Delta_- -3\operatorname{Var}_\nu F.
\end{aligned}
\tag{DG5}
\]
The last \(Q=U/2\) is a signed-source random variable under the
joined law. Its unconditional fourth defect can have either sign.
The fixed-pair cone SC3--SC12 bounds
\(-\mathcal C\le D(Q)\le\mathcal C\), yielding the previously
established sharp loss comparison
\(5J\le16d-D(S)\le7J\).
No additional sign is assigned to \(D(Q)\).

### 2.2 The independent-overlap closure has a precise correction

Define the raw folded response and a physical square covariance by
\[
\begin{gathered}
 N_{\mathbf K}=E_\nu R^2,\qquad
 C_{\rm sq}:=c^2-\frac f2
             =\frac12\operatorname{Cov}(X^2,Y^2)\ge0,\\
 \widehat N_{\mathbf K}:=N_{\mathbf K}-C_{\rm sq}.
\end{gathered}
\tag{DG6}
\]
The sign of \(C_{\rm sq}\) follows by expanding \(X^2,Y^2\) into
spin monomials with nonnegative coefficients and applying GKS.
It is a different covariance from \(\mathcal C\) in (DG5).

The exact corrected closure is
\[
 \boxed{
 \widehat N_{\mathbf K}-\frac d2
      =\operatorname{Var}_\nu M,\qquad
 3\widehat N_{\mathbf K}
      =\frac d2+E_\nu\Delta.
 }
\tag{DG7}
\]
To prove it, (DG3) and the first line of (DG4) give
\[
 EX^2Y^2=v^2+2N_{\mathbf K}-d
                         -2\operatorname{Var}_\nu M.
\]
Equate this with \(v^2+2c^2-f\). Rearrangement gives the first
identity in (DG7); substituting it into
\(E_\nu\Delta=d+3\operatorname{Var}_\nu M\) gives the second.

When \(\mathbf K=0\), the two halves are independent, \(c=f=0\),
and this reduces to the independent-overlap identities UM2 in
session 1's
[overlap-moment-21.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-moment-21.md).
For a joined cut the uncorrected formula has the extra term
\(3C_{\rm sq}\):
\(3N_{\mathbf K}=d/2+E_\nu\Delta+3C_{\rm sq}\).
Dropping this term would confuse a physical spatial cut with two
independent original replicas.

The pointwise conditional-domain bounds used in UM3 and UM5 remain
applicable. For \(i\in L\), let
\(A_i(A)=E[X\sigma_i\mid A]\ge0\), the free-domain correlation in
the domain containing \(i\). The inherited single-query bound
gives \(A_i^4\le\Delta_{\mathrm{domain}(i)}/2\). The inherited
pinned-GHS bound, contracted with the source weights in both
domains, gives \(\sum_iw_iA_i^3\le\Delta/2\). Thus
\[
 \boxed{
 \max_i E_\nu A_i^4,\quad
 \sum_iw_i E_\nu A_i^3
 \ \le\
 \frac{3\widehat N_{\mathbf K}-d/2}{2}.
 }
\tag{DG8}
\]
These are pointwise-domain applications followed by averaging in
the actual biased set law. They require no false independence of
the halves and no tree hypothesis.

For fixed couplings, the law \(\nu_{\mathbf K}\) does not depend on
the source weights. The second identity in (DG7) therefore also
proves that \(\widehat N_{\mathbf K}(w)\) has nonnegative quartic
coefficients and is convex on the nonnegative source cone:
both the original physical \(d(w)\) and each conditional
\(\Delta(A;w)\) have these inherited properties. In particular,
\[
 \widehat N_{\mathbf K}(w+z)^{1/4}
 \le\widehat N_{\mathbf K}(w)^{1/4}
       +\widehat N_{\mathbf K}(z)^{1/4},
 \qquad w,z\ge0.
\tag{DG9}
\]
The proof is the convex unit-sublevel-set argument for a nonnegative
homogeneous quartic. Nonzero sources have
\(\widehat N_{\mathbf K}\ge d/2>0\).

This is a corrected quartic source functional, not a replacement
observation law. In particular, the independent-replica Gaussian
channel identities do not transfer merely by substituting
\(\widehat N_{\mathbf K}\). The conditional fourth-moment closure
also does not by itself upper-bound the covariance \(\mathcal C\)
needed for a merge. The next sections pay that comparison in a
specified physical geometry.

## 3. A complete finite common-law gate at the critical coupling

### 3.1 Geometry and the claim fixed before computation

Take
\[
\begin{gathered}
 \Gamma=\{0,1,2,3\}\times\{0,1,2,3\}\times\{0,1\},\\
 X=\sum_{\substack{x\in\Gamma\\x_1\in\{0,1\}}}\sigma_x,\qquad
 Y=\sum_{\substack{x\in\Gamma\\x_1\in\{2,3\}}}\sigma_x.
\end{gathered}
\tag{DG10}
\]
All 64 nearest-neighbor edges of the 32-vertex graph have the same
coupling \(\beta\); the boundary is free. Reflection reverses the
first coordinate. There are eight matching cut bonds. In (DG2)
the half \(L\) has shape \(2\times4\times2\), 16 vertices, and
28 internal edges; \(K_i=\beta\) at its eight cut-adjacent
vertices and \(K_i=0\) at the other eight.

The coupling parameter is \(t=\tanh\beta\). The adopted original
critical enclosure is
\([101/500,1/4]\), from PA13 and the inherited upper endpoint.
No critical estimate is asserted for the conditional \(2\beta\)
models. The original proposed computational target was the
SC gate at \(b=1/5,\lambda=1\), with its actual child premise:
\[
\begin{gathered}
 a=d-\frac15v^2,\qquad
 p=e-\frac15vc,\\
 G:=G_{1/5,1}
    =d+14f-\frac15(3v^2+8vc+4c^2),\\
 A_S:=D(S)-\frac15s^2
        =a+G+8(e-f).
\end{gathered}
\tag{DG11}
\]
The last identity is an equality of actual common-law moments.
The child source law here is its marginal in the full 32-site
graph, not a separately substituted free 16-site model.

### 3.2 What is certified on the entire interval

The exact certificate proves
\[
 \boxed{
 a>0,\qquad
 G>\frac{s^2}{20},\qquad
 a+p>0,\qquad
 e-f>0
 \quad\text{for every }t\in[101/500,1/4].
 }
\tag{DG12}
\]
In particular, the child Binder ratio is above \(1/5\), the merge
gate has a strict normalized buffer \(1/20\), and the parent Binder
ratio is above \(1/4\). The latter follows directly from
\(A_S=a+G+8(e-f)>s^2/20\); it is a finite-free-law consequence.

Using SC17, the same result is a paid upper comparison for the
folded-domain anticorrelation:
\[
 \boxed{
 7J
 <15a+\frac15u(u+2s)-\frac{s^2}{20},
 \qquad J=-16\operatorname{Cov}_\nu(F,G).
 }
\tag{DG13}
\]
It retains the actual child slack. Every term has been evaluated
or enclosed in the one specified physical law, and the inequality
holds over the full coupling interval.

The result also certifies all positive relative source weights.
For \(Z_\tau=X+\tau Y\), \(\tau>0\), let
\(h=\tau+\tau^{-1}-2\ge0\). The exact SA29 identity gives
\[
 \frac{D(Z_\tau)-\frac15V(Z_\tau)^2}{\tau^2}
     =a h^2+4(a+p)h+A_S>0.
\tag{DG14}
\]
The endpoints with one source coefficient zero use \(a>0\) and
reflection. Homogeneity handles every nonzero
\(\alpha X+\gamma Y\), \(\alpha,\gamma\ge0\).
This is a certificate on the full two-source positive cone, not a
sample of interpolation parameters.

### 3.3 A real distinction between the two reduced gates

The following decimals describe exact fractions in the report.
They are not inputs to the interval proof.

| Moment or objective | \(t=101/500\) | \(t=1/4\) |
| --- | ---: | ---: |
| \(v\) | 39.6345188038 | 54.3761861173 |
| \(c\) | 9.50538689355 | 20.4836109585 |
| \(d\) | 849.688121780 | 2324.79416191 |
| \(e\) | 211.749203741 | 920.018074071 |
| \(f\) | 90.6062352192 | 539.603194750 |
| \(s=V(S)\) | 98.2798113947 | 149.719594152 |
| \(D(S)\) | 3937.00728481 | 15247.3520849 |
| \(B_X\) | 0.540894253321 | 0.786261516218 |
| \(B_S\) | 0.407603204458 | 0.680200812811 |
| \(a\) | 535.509105619 | 1733.44023857 |
| \(G_{1/5,1}\) | 500.570165456 | 5987.40143716 |
| \(T_{1/5}=G_{1/5,2}\) | \(-34.9389401629\) | 4253.96119859 |

**Table DG15.**

The lower-endpoint \(T_{1/5}<0\) is exact. The stronger requirement
that this particular \(\lambda=2\) reduced gate be nonnegative on
the whole adopted parameter interval is therefore false, whereas
the \(\lambda=1\) gate succeeds with a buffer. The difference is
exactly the child slack:
\(G_{1/5,1}=T_{1/5}+a\).
This resolves a substantive choice of finite gate.

The negative endpoint does not prove that \(T_{1/5}\) is negative
at the exact critical coupling. The lower endpoint is a
subcritical enclosure value. No such inference is used.

## 4. Exact transfer and interval proof

### 4.1 One nonnegative polynomial compilation

Put \(q=e^{-2\beta}=(1-t)/(1+t)\), so the certified interval becomes
\[
             \frac35\le q\le\frac{399}{601}.
\]
For a configuration \(\sigma\), let \(n_{\rm dis}(\sigma)\) be its
number of disagreeing edges. Removing the common factor
\(e^{64\beta}\), define
\[
\begin{gathered}
 Z(q)=\sum_\sigma q^{n_{\rm dis}(\sigma)},\qquad
 N_{ab}(q)=\sum_\sigma
              X(\sigma)^aY(\sigma)^bq^{n_{\rm dis}(\sigma)},\\
 EX^aY^b=\frac{N_{ab}(q)}{Z(q)}.
\end{gathered}
\tag{DG16}
\]
Every polynomial has degree at most 64.

The transfer uses four \(4\times2\) layers, each with eight spins
and ten internal edges. For two consecutive layer configurations,
the normal-edge transfer is \(q^{\operatorname{Hamming}(s,s')}\).
It is the tensor product of eight matrices
\(\left(\begin{smallmatrix}1&q\\q&1\end{smallmatrix}\right)\).
Consequently a transfer step uses eight binary tensor updates on
256 boundary states, followed by the ten-edge in-layer weight.
It is not a direct enumeration of all \(2^{32}\) configurations.

To retain exact nonnegative coefficients during the computation,
first propagate the joint powers \(P_X^aP_Y^b\), \(a+b\le4\), where
\(P_X,P_Y\) count plus spins in the two halves. Adding a layer with
\(p\) plus spins uses the binomial identity for the appropriate
source count. The first two layers belong to \(X\), the last two
to \(Y\).

Each polynomial is packed into an integer in base \(2^{64}\):
multiplication by \(q\) is a 64-bit shift, and addition is ordinary
integer addition. This is exact because every coefficient at
every stage is nonnegative and bounded by the final counting
bound
\[
             2^{32}16^4=2^{48}<2^{64}.
\tag{DG17}
\]
Intermediate binomial partial sums have nonnegative terms bounded
by the full count moment. Thus there are no carries between
polynomial coefficients. After decoding, convert
\(X=2P_X-16\), \(Y=2P_Y-16\) coefficientwise using ordinary signed
integers. Signed magnetization coefficients are never packed.

The new transfer checks its own graph and normalization: 32
vertices and 64 edges; the connected graph's two aligned
configurations at \(q=0\); \(Z(1)=2^{32}\); coefficientwise global
spin-flip and source-reflection identities; the bipartite reversal
of \(Z\); and the independent/aligned second and fourth joint
moment values. These checks concern the new compilation, not
older results.

The saved report contains all \(N_{ab}\), \(a+b\le4\), so the
interval calculation can be reproduced without rerunning the
transfer.

### 4.2 Four integer numerator certificates

For compact notation let
\[
 \mathsf V=N_{20},\quad \mathsf C=N_{11},\quad
 \mathsf M_4=N_{40},\quad
 \mathsf M_{31}=N_{31},\quad \mathsf M_{22}=N_{22}.
\]
The four numerators used are
\[
\begin{aligned}
 P_a
   &=14\mathsf V^2-5\mathsf M_4Z
        =5Z^2a,\\
 P_{\rm buf}
   &=81\mathsf V^2-10\mathsf V\mathsf C
       +135\mathsf C^2-5\mathsf M_4Z-70\mathsf M_{22}Z\\
   &=5Z^2\left(G-\frac{s^2}{20}\right),\\
 P_{\rm path}
   &=14\mathsf V^2+14\mathsf V\mathsf C
             -5(\mathsf M_4+\mathsf M_{31})Z
        =5Z^2(a+p),\\
 P_{\rm res}
   &=3\mathsf V\mathsf C-\mathsf V^2-2\mathsf C^2
                  +(\mathsf M_{22}-\mathsf M_{31})Z
        =Z^2(e-f).
\end{aligned}
\tag{DG18}
\]
They have integer coefficients and degree at most 128. The script
also checks the exact raw-polynomial identity corresponding to
\(A_S=a+G+8(e-f)\).

For any one of these polynomials \(P(q)=\sum_{j=0}^{128}p_jq^j\),
put \(A=1803\), \(B=1995\), \(Q_0=3005\); the interval endpoints
are \(A/Q_0=3/5\) and \(B/Q_0=399/601\).
The homogeneous Bernstein transform is
\[
 \mathcal B_P(z)
  =[Q_0(1+z)]^{128}
       P\!\left(\frac{A+Bz}{Q_0(1+z)}\right)
   =\sum_{k=0}^{128}b_kz^k.
\tag{DG19}
\]
All \(b_k\) are integers. The code obtains them by first expanding
at the left endpoint:
\[
\begin{aligned}
 c_i&=(B-A)^i
       \sum_{j=i}^{128}p_j\binom ji
                         A^{j-i}Q_0^{128-j},\\
 b_k&=\sum_{i=0}^k c_i\binom{128-i}{k-i}.
\end{aligned}
\]
This is an exact change of polynomial basis. The report stores
all four numerator coefficient vectors and all four integer
Bernstein vectors.

Every one of the 129 coefficients is strictly positive in every
vector: **516 positive integer coefficients, no zero or negative
coefficients**. Therefore (DG18) is strictly positive on the
entire closed interval. The endpoint values are included through
the first and last homogeneous coefficients. This proves (DG12).

For a quantitative bound, the usual Bernstein coefficients are
\(b_k/[\binom{128}{k}Q_0^{128}]\). If their minimum is
\(m_P>0\), then \(P(q)\ge m_P\) throughout the interval.
The coefficients of \(Z\) are nonnegative, so
\(Z(q)\le Z(399/601)\). Thus, for the corresponding numerator
scale \(r=5\) or \(1\),
\[
 \frac{P(q)}{rZ(q)^2}
      \ge\frac{m_P}{rZ(399/601)^2}>0.
\tag{DG20}
\]
The exact fractions are in the report. Their approximate values
are:

| Physical expression | Approximation of its rigorous uniform lower bound |
| --- | ---: |
| \(a\) | 15.1541441739 |
| \(G-s^2/20\) | 17.6240990667 |
| \(a+p\) | 21.2497029269 |
| \(e-f\) | 3.32567676627 |

These are deliberately conservative uniform bounds where the
partition-function denominator is enclosed separately. The strict
normalized buffer \(1/20\) does not use rounded decimals.

## 5. What transfers to the original critical model

The lower-endpoint total defect
\[
 d_{32}^{\rm new}
 :=3\left[
      \frac{2N_{20}+2N_{11}}Z
    \right]^2
   -\frac{2N_{40}+8N_{31}+6N_{22}}Z
 \quad\text{at }q=\frac{399}{601}
\tag{DG21}
\]
is saved exactly under the lower-endpoint total-defect entry in
the report. Its decimal value is
\(3937.007284807647\ldots\).
It is larger than the old lower anchor obtained by translating
two copies of the prior 16-spin anchor. This is new input, not a
rerun or a restatement of that old calculation.

The adopted alternating-Ursell monotonicity applies when raising
the homogeneous coupling to \(\beta_c\) and adding the remaining
ferromagnetic lattice edges. The companion
[finite-volume-aggregation-transfer.md](finite-volume-aggregation-transfer.md)
uses the saved fraction and SA4--SA6 to obtain
\[
 B_{\{0,1,2,3\}^2\times\{0,1\}}>\frac{123}{500},
 \qquad
 B_{\{0,1,2,3\}^3}>\frac{123}{1000}
\tag{DG22}
\]
in the original infinite critical state. The second source is
tiled by two translated 32-spin rectangles. The companion owns
the new acceptance arithmetic and the transfer proof; the scalar
variance-elimination inequality and mixed-defect positivity are
existing inputs.

The merge objective has a different transfer cost. A physical
enlargement increases its positive cumulant part, but can also
increase the subtracted variance expression. The companion uses
the strict buffer \(1/20\) to give explicit variance-capture
acceptance rules. For example a wired/free variance ratio at most
\(11/10\) preserves the same \(1/5\) threshold with a positive
margin; a ratio at most \(3/2\) supports its stated lowered
\(1/10\) threshold rule. No such wired variance bound has been
computed here.

Thus the source anchor has an unconditional original-state
consequence, whereas the common-law gate has a quantified physical
extension requirement. The finite graph is not substituted for
the infinite critical marginal. The work proves neither a
variance-capture rate for growing rectangles nor a uniform
all-scale Binder induction.

## 6. New peer results and their exact relevance

The following current session-1 results were read only to the
extent relevant to this route.

- [overlap-moment-21.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-moment-21.md),
  UM1--UM14: the independent full-overlap identities, pointwise
  conditional-domain fourth-moment bounds, and positive-source
  convexity. The new joined-half correction (DG6)--(DG9) is an
  application of their actual-domain method with its probability
  law changed explicitly. It is not an unqualified reuse of UM2
  after joining the replicas.
- [overlap-concentration-21.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-concentration-21.md),
  BC2--BC5 and BC10--BC11: its component theorem assumes paid
  all-root component bounds in the same graph. Its geometric
  transport requires outside components to attach to a carrier
  at at most one vertex, or its stated concentrated source
  profiles. The two cubic halves here share eight cut bonds and
  do not satisfy that carrier-separation hypothesis.
- [overlap-leaf-21.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-leaf-21.md),
  LD1--LD5: the full-record source-leaf transfer assumes actual
  pendant source vertices and a paid core response. The
  homogeneous prism used here has no such source leaves.
- [retained-response-21.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-21.md):
  its all-observable contraction and optimized allocation theorem
  require a free forest, the stated edge cap, and the full
  available vertex set. The cyclic half graph and its folded set
  law are not covered merely because the original critical
  coupling is small.

These results provide valid conditional-domain tools and useful
scope distinctions. None already supplies the cubic
disagreement-covariance estimate in (DG13); that finite estimate
is paid by the new homogeneous polynomial certificate.

## 7. Reproduction and continuation boundary

The complete new [script](disagreement-aggregation-gate.py) and
[exact report](disagreement-aggregation-gate.json) use standard
Python integers and rational arithmetic. The transfer has 256
boundary states and 15 joint count-moment coordinates. The
recorded transfer pass took about 0.03 seconds and the subsequent
exact basis transformations about 0.05 seconds in this workspace;
the mathematical claim does not depend on those timings.

From this directory, a full reproduction is:

    UV_CACHE_DIR=/tmp/session10-uv-cache uv run --no-project python \
      disagreement-aggregation-gate.py \
      --output disagreement-aggregation-gate.json

The optional saved-data mode performs only the new interval stage:

    UV_CACHE_DIR=/tmp/session10-uv-cache uv run --no-project python \
      disagreement-aggregation-gate.py \
      --certify-from disagreement-aggregation-gate.json \
      --output disagreement-aggregation-gate.json

The recorded run compiled the new polynomials once, then used the
saved-data mode. The report includes the complete integer
certificate vectors, their hashes, exact endpoint fractions,
strict signs, graph specification, packing bound, and exact
normalization checks. Its PASS status concerns this finite law and
the continuous parameter interval.

The main source inputs are CR14--CR19 for the exact folded law,
SC16--SC23 for the slack-multiplier objective, SA27--SA31 for the
source-interpolation algebra, and the current UM conditional-domain
results with the correction proved above. Their earlier
computations were not independently checked again.

The useful next physical step is now concrete: certify variance
capture for the common source in the companion transfer rule,
or produce a family of growing homogeneous finite source gates
with an adequate boundary capture bound. The new anchor improves
the actual finite critical bases, but does not remove that
remaining scale requirement.

### Publication source synchronization

A bounded read-only synchronization at
[48c9ff93dc64f880e7aa12d64d5528021dff930c](https://github.com/TheorySwampland/ising-model-cache/tree/48c9ff93dc64f880e7aa12d64d5528021dff930c)
checked the new session-1
[status](https://github.com/TheorySwampland/ising-model-cache/blob/48c9ff93dc64f880e7aa12d64d5528021dff930c/research/critical-3d-ising-conformal-limit-phase-2-session-1/output/status.md)
and directly relevant statements. The
[QP Gaussian parity theorem](https://github.com/TheorySwampland/ising-model-cache/blob/48c9ff93dc64f880e7aa12d64d5528021dff930c/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-22.md),
QP1 and QP11--QP14, removes the earlier weak-coupling restriction
on free forests, while its general cyclic interface still requires
central symmetry of the original independent-overlap law, the
actual posterior covariance budget, and the same-source even
variance budget. The biased folded law (DG2) is not that centrally
symmetric prior; (DG7) does not supply those channel hypotheses.
[VS14--VS22](https://github.com/TheorySwampland/ising-model-cache/blob/48c9ff93dc64f880e7aa12d64d5528021dff930c/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-signal-22.md)
pays them on forests of edge and triangle blocks, observing the
original vertices and hiding the source-free star centers.
[DP10--DP19](https://github.com/TheorySwampland/ising-model-cache/blob/48c9ff93dc64f880e7aa12d64d5528021dff930c/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-perturbation-22.md)
also supplies a finite-budget cyclic Gaussian window: it applies
to this fixed prism by adding the 33 edges outside a spanning
tree, with total added coupling \(33\beta\). The corresponding
budget grows extensively for growing cubic boxes and does not
pay the variance capture needed to transfer (DG12).
[BI8--BI9](https://github.com/TheorySwampland/ising-model-cache/blob/48c9ff93dc64f880e7aa12d64d5528021dff930c/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-block-22.md)
now retains both interior sources and complete interior records
on two-terminal block forests, assuming a bounded transmission
constant \(L_{\rm tr}\), positive uniform active-block terminal
correlation floor \(\theta_0\), and positive uniform selected-terminal
regression floor \(\lambda_0\); its mixed-root conclusion is
restricted to backbone roots. These quantitative hypotheses are
not supplied uniformly for growing critical cubic source blocks.
This synchronization changes neither the DG closure nor any
computed certificate or original-state bound.
