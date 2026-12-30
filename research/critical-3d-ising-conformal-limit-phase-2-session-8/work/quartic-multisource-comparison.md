# Finite source packets, complete exterior comparison, and bulk concentration

Date: 2026-10-28, America/Los_Angeles (2026-10-29, UTC).
Eleventh exploration batch.
Starting main: 89a25c04e947ccdd0e4eee49ca8d233b15c1842e.
Preceding own-unit publication: 581647a3f1438600ed03cb349662f6169a96bf9d.
Status: author derivations using the stated inherited inputs; not
independently reviewed or formally certified. No literature priority
claim is made.

## 1. Results and scope

Fix the actual nearest-neighbor quartic model in dimension three at
its critical coupling. This note proves the following extensions of
[QSI], [QEC], and the companion [UD].

1. A fixed finite number of physical source labels, including repeated
   labels at one vertex, has the sourceless local current/amplitude/FK
   law when every source retreats from the observation region. The
   local total-variation rate is every power below \(1/3\), using UD.
2. A fixed local current/amplitude/FK record becomes independent, in
   averaged total variation, of the **complete distant exterior
   record**, uniformly in those remote sources. The proof reveals all
   FK clusters meeting a finite exterior test, in addition to the
   source clusters. Its intrusion cost is independent of the number
   of exterior test sites.
3. Adding any fixed packet of **even source multiplicities** in that
   bulk region changes the complete distant exterior law by \(o(1)\).
   The local limit retains the even source packet exactly. In
   particular, a remote insertion \(2\delta_u\) can be removed from
   observations near an original fixed endpoint.
4. Spatial averages of fixed local observables with uniform moments
   concentrate in \(L^2\), uniformly in bounded-total-multiplicity
   source laws, provided the averaging region retreats from every
   source. This includes the quartic compensator
   \(M_{d_u+2}/M_{d_u}\).

The local region in the second result contains **no original source**.
The third result introduces an even packet there by an explicit
positive density change. These statements do not prove uniqueness
of a one-fixed-source IIC, or concentration of the AQS splitting
variables: their long connection factor is not a local compensator.
Section 8 gives this distinction precisely.

### Inputs adopted from earlier work

The source-label switching union bound QCP5, GKS inequalities, critical
Gibbs uniqueness, and critical annealed FK nonpercolation are inherited
from [QCP], with primary switching and correlation inputs in [GPPS],
Theorem 3.12, Corollary 3.15, and Proposition 3.18. The exact suppressed
complement law and its uniform local recovery are QEC26--QEC31.
The positive-PGF coefficient estimate is QSI11--QSI17. UD2 supplies the
new all-direction, all-aspect-ratio two-source response estimate.
We extend these inputs to finite multiplicity maps and enlarged cluster
records below; unchanged arguments are not independently re-audited.

## 2. Exact multiplicities and their moment bounds

Write
\[
 \rho_g(dt)=Z_g^{-1}e^{-g(t^2-1)^2}\,dt,\qquad
 M_j=\int |t|^j\rho_g(dt),\qquad \beta=\beta_c(g).
\]
For a finite graph of maximum degree six and \(0\le J_e\le\beta\), let
\[
 \begin{split}
 w_J^A(n)&=\prod_e\frac{J_e^{n_e}}{n_e!}
                \prod_v M_{d_v(n)+A_v},\qquad \partial n=\partial A,\\
 H_A(J)&=\langle\phi_A\rangle_J=Z_J^A/Z_J^0,\qquad
 \mathsf P_J^A(n)=w_J^A(n)/Z_J^A .
 \end{split}
 \tag{QMC1}
\]
Here \(A\) is a finitely supported nonnegative integer map of even
total mass \(|A|\le2k\). It need not be even at each vertex.
There is one source label for every unit of \(A_v\); labels at the
same vertex remain distinct. The notation \(A-i-j\) below removes
two labels, not two physical vertices. In expressions involving
\(\mathsf P_J^A\) we assume \(H_A(J)>0\), as holds for the original
connected positive-coupling model.

Let \(\nu^A\) be the joint law of amplitudes \(r_v=|\phi_v|\), the
physical current \(n\), and its independently sprinkled FK field
\(\omega\). Given \(r,n\), an edge with \(n_e>0\) is open; a zero-count
edge is opened independently with probability
\(1-e^{-J_er_{e^-}r_{e^+}}\). The amplitude/current weights are
\(r^A\prod_v\rho_g^+(dr_v)\prod_e(J_er_{e^-}r_{e^+})^{n_e}/n_e!\),
with the indicated parity constraint.

### 2.1 Uniform bounds for any fixed total source mass

The complete-parity calculation in QEC has a direct multiplicity
extension. Condition in finite volume on a complete parity
configuration \(\eta\), with \(\partial\eta=\partial A\). Its
conditional amplitude density is proportional to
\[
 r^A\!
 \prod_{\eta_e=0}\cosh(J_er_{e^-}r_{e^+})
 \prod_{\eta_e=1}\sinh(J_er_{e^-}r_{e^+})
 \prod_v\rho_g^+(dr_v).
 \tag{QMC2}
\]
Only positive-probability parity configurations are considered.
Add nonnegative onsite quadratic tilts \(s_vr_v^2\), where
\(0\le s_v\le s\). Radial integration by parts, using
\(j\tanh j\le j\) and \(j\coth j\le1+j\), gives
\[
 4gE r_v^4
 \le 1+A_v+o_v+(4g+2s_v)E r_v^2
           +\beta\sum_{w\sim v}E r_vr_w,\qquad o_v\le6 .
 \tag{QMC3}
\]
The boundary term at zero vanishes because the integration-by-parts
factor is \(r_v\); quartic decay pays the boundary term at infinity.
At a vertex maximizing \(E r_v^2\), Cauchy--Schwarz and Jensen imply
\[
 \max_v E r_v^2\le S_k(s):=
 \frac{4g+2s+6\beta+
   \sqrt{(4g+2s+6\beta)^2+16g(2k+7)}}{8g}.
 \tag{QMC4}
\]
The constant \(2k+7\) bounds \(1+A_v+o_v\) without discarding
any source multiplicity. Since \(S_k'(s)\le1/(2g)\), integrating
the pressure derivative along a tilt on a finite set \(W\), then
averaging over \(\eta\), proves, with \(S_k=S_k(0)\),
\[
 \boxed{\quad
 E_{\nu^A}\exp\!\left(t\sum_{v\in W}r_v^2\right)
 \le \exp\!\left\{|W|\left(S_kt+\frac{t^2}{4g}\right)\right\},
 \qquad t\ge0 .
 \quad}
 \tag{QMC5}
\]
The bound is uniform in the graph, the source positions, and the
allowed couplings.

Conditional on \(r,\eta\), counts are independent parity-restricted
Poisson variables. For \(j\ge0\),
\[
 \frac{\cosh(e^tj)}{\cosh j}\le e^{(e^t-1)j},\qquad
 \frac{\sinh(e^tj)}{\sinh j}\le e^t e^{(e^t-1)j}.
\]
The second expression is used only for a permitted odd edge, or
by its limit at zero. Thus, for the full degree at every vertex,
\[
 E[e^{td_v(n)}\mid r,\eta]
 \le\exp\!\left\{6t+(e^t-1)\beta r_v\sum_{w\sim v}r_w\right\}.
\]
Young's inequality bounds the quadratic term by
\(3\beta(e^t-1)\sum_{w\in\{v\}\cup N(v)}r_w^2\).
Consequently
\[
 \begin{split}
 c_t&=3\beta(e^t-1),\\
 \Lambda_k(t)&=6t+7\left(S_kc_t+\frac{c_t^2}{4g}\right),\\
 \sup_{A:\,|A|\le2k}\sup_v E^A e^{td_v(n)}
     &\le e^{\Lambda_k(t)},\\
 E^A e^{t\sum_{e\in F}n_e}
     &\le e^{\Lambda_k(|F|t)} .
 \end{split}
 \tag{QMC6}
\]
For the last line use Hölder and \(n_e\le d_{e^-}\).
All finite orders \(t\) are allowed. These are unconditional bounds,
obtained by averaging complete parity; arbitrary count-conditioned
laws are not included.

### 2.2 Fixed-source infinite-volume laws

QCP16 applies verbatim to any fixed \(A\):
\[
 \mathsf P_\Lambda^A(n_F=m)
 =\left(\prod_{e\in F}\frac{\beta^{m_e}}{m_e!}\right)
   \frac{\left\langle
     e^{-\beta\sum_{ab\in F}\phi_a\phi_b}
          \phi_{A+d_F(m)}\right\rangle_\Lambda}
        {H_A(\Lambda)} .
 \tag{QMC7}
\]
Critical Gibbs uniqueness and QCP's local squared-amplitude exponential
bounds give convergence and uniform integrability of this numerator
for every fixed \(A,F,m\). The limiting denominator is positive.
The degree bound QMC6 prevents loss of probability mass, so the
local count convergence is in total variation. Conditional on the
complete current, the amplitudes have the independent kernels
\[
 r_v\mid n\ \sim\
 \frac{r_v^{d_v(n)+A_v}\rho_g^+(dr_v)}{M_{d_v(n)+A_v}} .
 \tag{QMC8}
\]
These kernels and the independent sprinkle give the fixed-source
joint local limit. Fatou, or truncation followed by QMC5--QMC6,
passes all displayed bounds to that limit. This establishes the
general fixed-\(A\) laws used below without selecting a new
thermodynamic subsequence for each observable.

## 3. A source-correct response inequality and local comparison

### 3.1 Two applications of the switching union bound

Let \(A=(z_1,\ldots,z_{2\ell})\), with \(\ell\le k\), be the list
of its source labels. For any vertices \(a,b\), repeated sites
allowed, GKS and the QCP5 first-label union bound give
\[
 \boxed{\quad
 0\le H_{A+a+b}-H_A G(a,b)
 \le \sum_{i\ne j}G(a,z_i)G(b,z_j)H_{A-i-j}.
 \quad}
 \tag{QMC9}
\]
Indeed, apply the union bound first to the label at \(a\) in
\(A+a+b\):
\[
 H_{A+a+b}\le G(a,b)H_A+\sum_iG(a,z_i)H_{A-i+b}.
\]
Apply it a second time to the label at \(b\) in each remaining
moment:
\[
 H_{A-i+b}\le\sum_{j\ne i}G(b,z_j)H_{A-i-j}.
\]
Substitution proves the upper bound, while GKS proves the lower
bound. Every remaining source moment is retained. This is sharper
for the present purpose than applying a full Wick pairing sum to
the first expression and leaving an uncontrolled internal remainder.

For a finite edge set \(F\), define
\[
 \mathcal D_F(A):=
 \frac1{H_A}\sum_{\{a,b\}\in F}J_{ab}
       \sum_{i\ne j}G(a,z_i)G(b,z_j)H_{A-i-j}.
 \tag{QMC10}
\]
The sum is zero for \(A=0\). For a pair of labels at \(u,v\), put
\[
 \Delta_F(u,v)=
 \frac{\sum_{\{a,b\}\in F}J_{ab}
       [G(u,a)G(v,b)+G(u,b)G(v,a)]}{G(u,v)} .
\]
GKS gives \(H_A\ge G(z_i,z_j)H_{A-i-j}\). Grouping the two
orders of every distinct pair of labels yields
\[
 \mathcal D_F(A)\le\sum_{i<j}\Delta_F(z_i,z_j).
 \tag{QMC11}
\]
The indices \(i,j\) must be distinct, but their physical vertices
can coincide.

### 3.2 Positive PGFs retain the normalizer cancellation

For \(t=(t_e)_{e\in F}\in[0,1]^F\), replace \(J_e\) by \(t_eJ_e\)
on \(F\), obtaining \(J^t\). The exact current expansion gives
\[
 P_{A,F}(t):=E_J^A\prod_{e\in F}t_e^{n_e}
   =P_{0,F}(t)\frac{H_A(J^t)}{H_A(J)} .
 \tag{QMC12}
\]
Zero values of \(t_e\) follow by continuity. Since
\(\partial_{J_{ab}}H_A=H_{A+a+b}-H_A G(a,b)\), QMC9 and GKS
monotonicity of the positive factors on the right give
\[
 \begin{split}
 0\le H_A(J)-H_A(J^t)
 &\le \sum_{\{a,b\}\in F}J_{ab}(1-t_{ab})
       \sum_{i\ne j}G_J(a,z_i)G_J(b,z_j)H_{A-i-j}(J),\\
 \sup_{t\in[0,1]^F}|P_{A,F}(t)-P_{0,F}(t)|
 &\le \min\{1,\mathcal D_F(A)\}.
 \end{split}
 \tag{QMC13}
\]
One can integrate along the straight interpolation from \(J^t\)
to \(J\). There is no division by an intermediate source moment,
so the argument includes deletions that disconnect the sources.

QMC6 supplies every fixed exponential count moment required by the
QSI11--QSI17 coefficient-extraction lemma. Therefore, for every
\(0<\theta<1\),
\[
 \boxed{\quad
 \left\|\mathsf P^A|_F-\mathsf P^0|_F\right\|_{\rm TV}
 \le C_{g,k,F,\theta}\min\{1,\mathcal D_F(A)\}^{\theta}.
 \quad}
 \tag{QMC14}
\]
The proof holds first in finite volume. QMC7 and convergence of the
fixed source moments pass it to the actual critical law. Exponentially
weighted count variation follows from QMC6 and Hölder as in QSI17.

For a finite vertex set \(K\), let \(D(K)\) be all edges incident to
\(K\), and \(E(K)\) the edges with both endpoints in \(K\). Write
\[
 X_K=(n_{D(K)},r_K,\omega_{E(K)}).
 \tag{QMC15}
\]
If \(A|_K=0\), QMC8 is a common local kernel for the sourced and
sourceless laws; the internal sprinkle is also a common kernel.
Thus
\[
 \left\|\mathcal L_{\nu^A}(X_K)
          -\mathcal L_{\nu^0}(X_K)\right\|_{\rm TV}
 \le C_{g,k,K,\theta}
             \min\{1,\mathcal D_{D(K)}(A)\}^{\theta}.
 \tag{QMC16}
\]
The same extension is valid for weighted variation of fixed
polynomials in counts and amplitudes, by QMC5--QMC6 and Hölder.
No physical spin colors are inserted into this common kernel.

### 3.3 All remote source configurations, including collisions

Let \(B_N=\{v:|v|_\infty\le N\}\), and set
\[
 \mathcal A_k(N)=
 \{A:\ |A|\le2k,\ |A|\ {\rm even},\
                    \operatorname{supp}A\subset B_N^c\}.
\]
The zero map is included. For each fixed \(F\), UD2 and QMC11 show
that, for every \(0<\eta<1/3\),
\[
 \sup_{A\in\mathcal A_k(N)}\mathcal D_F(A)
       \le C_{g,k,F,\eta}(1+N)^{-\eta}.
 \tag{QMC17}
\]
There is one additional case to check: UD2 is stated for distinct
physical endpoints. If \(z_i=z_j=z\), then the denominator is
\(G(z,z)=G(0)>0\), while each numerator factor at a fixed local
vertex is \(O(N^{-1})\) by the infrared bound. Hence
\(\Delta_F(z,z)=O_F(N^{-2})\), which is stronger than needed.
Since the number of label pairs is bounded by \(\binom{2k}{2}\),
this pays repeated labels as well.

Choosing the exponent in QMC17 and then \(\theta\) in QMC16 gives
\[
 \sup_{A\in\mathcal A_k(N)}
 \left\|\mathcal L_{\nu^A}(X_K)
          -\mathcal L_{\nu^0}(X_K)\right\|_{\rm TV}
 \le C_{g,k,K,\eta}(1+N)^{-\eta},
 \qquad 0<\eta<1/3 .
 \tag{QMC18}
\]
The constants depend on the fixed total source bound and the fixed
observation set. There is no assertion uniform in a growing number
of sources or a growing observation window.

## 4. The exact multisource FK law and enlarged revelation

### 4.1 Source parity is a cluster condition; multiplicity is a density

Let \(\mathcal F_A(\omega)\) be the event that each FK cluster
contains an even total \(A\)-multiplicity. The amplitude/FK marginal
of \(\nu^A\) is
\[
 \boxed{\quad
 \nu^A(dr,d\omega)
 =\frac{r^A\mathbf1_{\mathcal F_A(\omega)}}{H_A}
                         \nu^0(dr,d\omega).
 \quad}
 \tag{QMC19}
\]
For completeness, the joint edge factors at \(j=J_er_ar_b\) are
\[
 \omega_e=0:\ e^{-j}\mathbf1_{\{n_e=0\}},\qquad
 \omega_e=1,n_e=0:\ 1-e^{-j},\qquad
 \omega_e=1,n_e\ge1:\ j^{n_e}/n_e! .
 \tag{QMC20}
\]
On an open edge, summing either even or odd counts gives \(\sinh j\):
the even sum is \((1-e^{-j})+(\cosh j-1)=\sinh j\).
For a fixed finite open graph, the number of parity assignments
with boundary \(\partial A\) is
\(2^{|E_\omega|-|V|+\#\mathrm{clusters}(\omega)}\)
times \(\mathbf1_{\mathcal F_A}\). The parity count for \(A=0\)
has the same prefactor. This proves QMC19, including the exact
factor \(r^A\), by comparison with the sourceless expansion.

The finite-volume identity passes to the fixed-source limit. Under
the critical sourceless FK law every source cluster is finite almost
surely, so \(\mathcal F_A\) is decided by finitely many explored
clusters and their closed boundaries almost surely. Truncating that
exploration and then removing the truncation, with the uniform
moments of \(r^A\), justifies the density limit. In particular
\(\nu^A\ll\nu^0\) on amplitude/FK variables, and all FK clusters
remain finite almost surely for every fixed \(A\).

### 4.2 Any finite set of exterior seeds may be included

Let \(S\) be a deterministic finite set containing
\(\operatorname{supp}A\). Reveal the union \(C\) of every FK cluster
meeting \(S\), all amplitudes in \(C\), all bonds and current counts
on edges with both endpoints in \(C\), and its closed boundary.
Call this record \(\mathcal G_C\). The union \(C\) is finite almost
surely. Distinct components of \(C\) are allowed, and current counts
on edges between them are revealed as zero.

Every source is now inside \(C\), and all edges from \(C\) to
\(U=\mathbb Z^3\setminus C\) are closed and have zero current.
In QMC20 their only remaining factors are
\[
 \exp\!\left(-\sum_{v\in U}h_vr_v\right),\qquad
 h_v=\beta\sum_{\substack{u\in C\\u\sim v}}r_u\ge0 .
 \tag{QMC21}
\]
All \(r^A\) and all interior current factors are measurable in
\(\mathcal G_C\). Thus the conditional joint law on \(U\) is
exactly the sourceless current/amplitude/FK law with the radial
penalties \(e^{-h_vr_v}\). Revealing additional whole clusters
does not impose an extra event on the complement: their complete
closed boundaries already certify that those are the entire
clusters of the chosen seeds.

This is the QEC26--QEC27 factorization for a finite union of
clusters. Its infinite-volume justification is the same finite
exploration argument: first restrict \(C\) to a fixed box and its
revealed amplitudes to a bounded set, use the finite-volume
factorization and local limits, and then remove the restrictions.
No infinite union of exterior clusters is conditioned on here.

## 5. Comparison with the complete exterior record

### 5.1 Statement with an explicit three-scale budget

Fix \(K\subset B_n\), and use the local record \(X_K\) in QMC15.
Let the exterior record \(O_N\) consist of
\[
 (r_v:\ v\notin B_N),\qquad
 (n_e,\omega_e:\ e^-,e^+\notin B_N).
 \tag{QMC22}
\]
It is a random element of a countable product of standard Borel
spaces. Its sigma-field contains arbitrary exterior current
events and exterior FK connectivity events. The boundary convention
omits crossing edges; all exterior stars beyond \(B_{N+1}\) are
included.

Write
\[
 \begin{split}
 \epsilon_K(R)
   &:=\varepsilon_{D(K)}(R),\\
 a_s(L)
   &:=\nu^0\{\hbox{an FK path in }B_L
                         \hbox{ joins }B_s\hbox{ to }\partial B_L\}.
 \end{split}
 \tag{QMC23}
\]
The first is QEC29's suppressed-complement recovery modulus.
For fixed \(K\), \(\epsilon_K(R)\to0\). For fixed \(s\),
\(a_s(L)\to0\) by critical nonpercolation; it is QEC's arm
probability with a harmless boundary-index shift.

For integers \(n+2\le R\), \(R+2<L<N\), every
\(A\in\mathcal A_k(N)\), and \(0<\theta<1\),
\[
 \boxed{\begin{split}
 &\left\|\mathcal L_{\nu^A}(X_K,O_N)
   -\mathcal L_{\nu^0}(X_K)\otimes\mathcal L_{\nu^A}(O_N)
                                                    \right\|_{\rm TV}\\
 &\qquad\le \epsilon_K(R)+a_{R+1}(L)
        +C_{g,k,L,\theta}
           \min\{1,\mathcal D_{D(B_L)}(A)\}^{\theta}.
 \end{split}}
 \tag{QMC24}
\]
This is averaged total variation of the joint law. It is not a
bound for every possible exterior configuration.

In particular, define the left side's supremum over
\(A\in\mathcal A_k(N)\) to be \(\xi_{k,K}(N)\). Then for each
fixed \(0<\eta<1/3\),
\[
 \begin{split}
 \xi_{k,K}(N)
 &\le\epsilon_K(R)+a_{R+1}(L)
                  +C_{g,k,L,\eta}(1+N)^{-\eta},\\
 \boxed{\displaystyle\lim_{N\to\infty}\xi_{k,K}(N)=0.}
 \end{split}
 \tag{QMC25}
\]
The order is: keep \(K\) fixed; choose \(R\) to pay local recovery;
then choose \(L\) to pay the sourceless arm; finally send the
source and exterior separation \(N\) to infinity. No polynomial
rate for \(\xi_{k,K}\) is claimed without rates for the first two
terms.

### 5.2 Finite exterior tests and a seed-count-free intrusion bound

First let \(Y\) be any finite-coordinate subrecord of \(O_N\).
Choose \(S\) to contain all source vertices, all amplitude sites
queried by \(Y\), and both endpoints of every edge queried by
\(Y\). All seeds lie outside \(B_N\). In the enlarged revelation
of Section 4, \(Y\) is \(\mathcal G_C\)-measurable, including
queried edges joining distinct revealed clusters, whose counts
and bonds are zero.

On \(\{C\cap B_{R+1}=\varnothing\}\), the complement contains
\(B_R\) and its radial penalties vanish there. QEC29, followed
by the common amplitude and sprinkle kernel on \(K\), gives
\[
 \left\|\mathcal L_{\nu^A}(X_K\mid\mathcal G_C)
               -\mathcal L_{\nu^0}(X_K)\right\|_{\rm TV}
       \le\epsilon_K(R)
 \quad\hbox{on that event}.
 \tag{QMC26}
\]
The inequality can fail on intrusion, where the trivial upper
bound is one. Disintegrating the joint law and then applying
the measurable map \(\mathcal G_C\mapsto Y\) gives
\[
 \left\|\mathcal L_{\nu^A}(X_K,Y)
   -\mathcal L_{\nu^0}(X_K)\otimes\mathcal L_{\nu^A}(Y)
                                                 \right\|_{\rm TV}
 \le \epsilon_K(R)+\nu^A(C\cap B_{R+1}\ne\varnothing).
 \tag{QMC27}
\]

If \(C\) meets \(B_{R+1}\), one of its connected components
joins that box to a seed outside \(B_N\). The initial segment
of that path reaches \(\partial B_L\) inside \(B_L\).
Consequently
\[
 \begin{split}
 \nu^A(C\cap B_{R+1}\ne\varnothing)
 &\le \nu^A(B_{R+1}\stackrel{B_L}{\longleftrightarrow}\partial B_L)\\
 &\le a_{R+1}(L)
   +C_{g,k,L,\theta}
         \min\{1,\mathcal D_{D(B_L)}(A)\}^{\theta}.
 \end{split}
 \tag{QMC28}
\]
The last event is measurable in \(X_{B_L}\), so QMC16 applies.
The estimate contains no factor for the number of seeds, the
number of tested coordinates, or the size of \(C\). This is
the additional observation that permits a complete exterior
record instead of just the selected source-cluster record.

### 5.3 Passing from finite tests to the exterior sigma-field

Enumerate the coordinates of \(O_N\), and let \(Y_j\) contain
the first \(j\). QMC27--QMC28 give the same bound for every
joint law \((X_K,Y_j)\). On a countable product,
\[
 \|\mu-\lambda\|_{\rm TV}
   =\lim_{j\to\infty}
       \|\mu|_{\sigma(X_K,Y_j)}
                   -\lambda|_{\sigma(X_K,Y_j)}\|_{\rm TV}
 \tag{QMC29}
\]
for the two probability measures on \((X_K,O_N)\).
For example, take the dominating measure \(\mu+\lambda\);
the conditional expectations of its signed density difference
with respect to the increasing sigma-fields converge in
\(L^1(\mu+\lambda)\). Their \(L^1\) norms are twice the
displayed restricted variation distances. This proves QMC29
and hence QMC24. An infinite cluster union never needs to be
revealed.

QMC17, with a slightly larger intermediate exponent before the
power \(\theta\), gives the first line of QMC25. The stated
order of limits proves its second line.

The argument also applies to any exogenous mixture of source
maps in \(\mathcal A_k(N)\): sample \(A\) first and then sample
\(\nu^A\). Including the sampled \(A\) itself in the exterior
record preserves the bound \(\xi_{k,K}(N)\), by averaging the
conditional comparisons. Selecting sources from an already
sampled current is a different operation and is not covered.

## 6. Even source packets and normalized exterior densities

Let \(b\) be a fixed nonnegative integer map supported on
\(W\subseteq K\), and put
\[
 f_b(r)=r^{2b},\qquad
 m_b=E_{\nu^0}f_b=H_{2b}>0 .
\]
For \(A\in\mathcal A_k(N)\), the exact joint source weights have
the same parity before and after adding \(2b\). Therefore
\[
 \frac{d\nu^{A+2b}}{d\nu^A}
       =\frac{f_b}{m_{A,b}},\qquad
 m_{A,b}:=E_{\nu^A}f_b=\frac{H_{A+2b}}{H_A}.
 \tag{QMC30}
\]
This identity holds on the full amplitude/current/FK space.
GKS gives \(m_{A,b}\ge m_b\); QMC5 bounds its fixed moments
uniformly in the remote source locations.

Let \(\mu=\mathcal L_{\nu^A}(X_K,O_N)\) and
\(\lambda=\mathcal L_{\nu^0}(X_K)\otimes
                 \mathcal L_{\nu^A}(O_N)\).
For every \(0<\theta<1\), Hölder, QMC5, and QMC25 give
\[
 \int f_b\,d|\mu-\lambda|
 \le
 \left(\int f_b^{1/(1-\theta)}d(\mu+\lambda)\right)^{1-\theta}
              (2\|\mu-\lambda\|_{\rm TV})^\theta
 \le C_{g,k,b,\theta}\xi_{k,K}(N)^\theta .
 \tag{QMC31}
\]
In particular
\(0\le m_{A,b}-m_b\le C\xi_{k,K}(N)^\theta\).
Normalizing the tilted measures costs at most their weighted
variation divided by \(m_{A,b}\). The local tilt of
\(\mathcal L_{\nu^0}(X_K)\) by \(f_b\) is exactly
\(\mathcal L_{\nu^{2b}}(X_K)\). Thus
\[
 \boxed{\quad
 \left\|\mathcal L_{\nu^{A+2b}}(X_K,O_N)
  -\mathcal L_{\nu^{2b}}(X_K)\otimes\mathcal L_{\nu^A}(O_N)
                                                    \right\|_{\rm TV}
 \le C_{g,k,b,\theta}\xi_{k,K}(N)^\theta .
 \quad}
 \tag{QMC32}
\]
In particular,
\[
 \sup_{A\in\mathcal A_k(N)}
 \left\|\mathcal L_{\nu^{A+2b}}(O_N)
                   -\mathcal L_{\nu^A}(O_N)\right\|_{\rm TV}
                  \longrightarrow0 .
 \tag{QMC33}
\]
The whole even packet remains in the local reference law; it
has not been deleted from moment indices or reduced to parity.

### 6.1 The actual current compensator and its exterior projection

Integrating amplitudes conditional on the current in QMC30
gives the exact raw-current density
\[
 q_b(n)=\prod_{v\in W}
                   \frac{M_{d_v(n)+2b_v}}{M_{d_v(n)}},\qquad
 \frac{d\mathsf P^{A+2b}}{d\mathsf P^A}
                   =\frac{q_b}{E^Aq_b},\qquad
 E^Aq_b=m_{A,b}.
 \tag{QMC34}
\]
Here \(A|_W=0\), as required by the displayed moment indices.
The conditional-amplitude identity also shows
\(E^0q_b=m_b\). All fixed moments of \(q_b\) are bounded
uniformly under \(|A|\le2k\): conditional Jensen reduces them
to fixed moments of \(r^{2b}\) in QMC5.

Let \(\mathscr E_N^n\) be the exterior **raw-current**
sigma-field generated by counts on edges with both endpoints
outside \(B_N\). The density of the augmented exterior
current law relative to the original exterior current law is
\[
 \frac{E^A[q_b\mid\mathscr E_N^n]}{m_{A,b}} .
\]
Projecting QMC31 onto this sigma-field, or using its conditional
density interpretation directly, yields
\[
 \boxed{\quad
 E^A\left|E^A[q_b\mid\mathscr E_N^n]-m_b\right|
       \le C_{g,k,b,\theta}\xi_{k,K}(N)^\theta .
 \quad}
 \tag{QMC35}
\]
For the larger amplitude/FK exterior sigma-field, the analogous
conditional density uses \(f_b\), not \(q_b\); integrating out
amplitudes while keeping FK bonds does not give QMC34's kernel.

All these statements translate with the observation packet.
For example, take \(A=\delta_x+\delta_y\), \(b=\delta_u\),
and let both \(|u-x|_\infty\) and \(|u-y|_\infty\) tend to
infinity. Exterior observations can include a fixed region
around \(x\), even when \(x\) itself is held fixed. The law
with sources \(x,y,2u\), restricted to that region or to the
entire distant exterior of \(u\), approaches the original
\(xy\)-source law there.

One may adjoin an independent sourceless second current to
both exterior laws in QMC33 without changing the variation
bound. One may also apply a common exterior local-tangle
kernel wherever its entire incident-current star is included
in the exterior record: outside the inserted packet the
source multiplicities are identical. This pays comparisons
of those exterior double-current and tangle records. It
does not identify or delete the augmented local tangle at
the insertion site.

## 7. Uniform concentration of bulk local observables

The complete exterior result has a concentration consequence
that a one-region marginal comparison alone would not supply.
Let \(f=f(X_K)\) be a fixed real local observable, and let
\(f_u\) be its translate centered at \(u\). Assume its every
fixed absolute moment is uniformly bounded under the source
laws \(|A|\le2k\) and under \(\nu^0\). This includes bounded
local observables, fixed polynomials in amplitudes and counts,
and the compensators \(q_b\). Put \(m_f=E_{\nu^0}f\).

There is a fixed integer \(c_K\), depending only on the
observation support, such that the following holds. For
every finite set \(V\) of distinct lattice sites whose
distance from \(\operatorname{supp}A\) is greater than \(N\),
and every \(0<\theta<1\),
\[
 \boxed{\quad
 E^A\left|\frac1{|V|}\sum_{u\in V}f_u-m_f\right|^2
 \le C_{g,k,f,\theta}
       \left(\frac{|B_{N+c_K}|}{|V|}
                         +\xi_{k,K}(N)^\theta\right).
 \quad}
 \tag{QMC36}
\]
For \(A=0\) the distance condition is empty. The displayed
constant uses finitely many sufficiently high moments of
\(f\), depending on \(\theta\).

*Proof.* Set \(h=f-m_f\). For
\(|u-v|_\infty>N+c_K\), the entire record defining \(h_v\)
belongs to the exterior record around \(u\). The source
distance condition permits QMC25 centered at \(u\).
Under its product comparison, the factor \(h_u\) has mean
zero. Hölder with the variation measure and the uniform
moments of \(h_uh_v\) therefore gives
\[
 |E^A h_uh_v|\le C_{g,k,f,\theta}\xi_{k,K}(N)^\theta .
 \tag{QMC37}
\]
The moments under the product comparison are bounded as
well, since its two marginals have the stipulated moments.
For the remaining pairs Cauchy--Schwarz gives a uniform
constant. Each \(u\) has at most \(|B_{N+c_K}|\) such
neighbors \(v\). Expanding the square of the average proves
QMC36. \(\square\)

Consequently, for any sequence of source maps \(A_j\) with
\(|A_j|\le2k\) and finite sets \(V_j\) satisfying
\[
 |V_j|\longrightarrow\infty,\qquad
 \operatorname{dist}_\infty(V_j,\operatorname{supp}A_j)
                                          \longrightarrow\infty,
\]
the averages converge to \(m_f\) in \(L^2\), uniformly over
those choices. To see the order of limits explicitly, first
choose \(N\) so that \(\xi_{k,K}(N)\) is small, then choose
\(j\) so that the distance condition holds and
\(|B_{N+c_K}|/|V_j|\) is small.

For the single-site compensator this says
\[
 \frac1{|V_j|}\sum_{u\in V_j}
             \frac{M_{d_u(n)+2}}{M_{d_u(n)}}
       \ \longrightarrow\ \langle\phi_0^2\rangle
       \quad\hbox{in }L^2(\mathsf P^{A_j}).
 \tag{QMC38}
\]
The limit is the interacting critical second moment, not the
single-site prior moment \(M_2\).

## 8. What this pays in the quartic splitting problem

For the AQS raw pair
\(\mathsf P^{xy}\otimes\mathsf P^0\), the extra two source
labels at \(u\) multiply the first current weight by
\(q(d_u)=M_{d_u+2}/M_{d_u}\). QMC33--QMC35 remove that even
source augmentation from complete exterior observations
far from \(u\). QMC38 additionally concentrates unweighted
bulk averages of this local multiplier.

The AQS splitting variable is instead
\[
 X_u=q(d_u(n_1))\,p_u(n_1,n_2),\qquad
 E X_u=\frac{G(x,u)G(u,y)}{G(x,y)} .
\]
Here \(p_u\) is the conditional probability of a long
connection in the augmented tangled graph. It depends on
the current through the intervening annulus and on the
augmented tangle at \(u\); it is neither a fixed local
observable nor a function solely of the separated exterior
record. The mean on the right can tend to zero. An absolute
\(o(1)\) variation estimate need not be small relative to
that connection probability, and QMC36 gives no relative
covariance estimate for \(X_u\).

Thus the new theorem pays actual bulk/exterior mixing,
remote even source allocation, and local compensator
concentration. The remaining step is a source-allocation
or connection-density estimate that keeps the correct
small splitting means and controls the global connection
factor. One-fixed-source local-IIC uniqueness and
separated-end product mixing remain open.

### Provenance

The enlarged finite-seed FK revelation and its complete
exterior limit are new deductions here from QEC's
suppressed-complement law. The finite-multiplicity
response inequality uses the inherited QCP5 union bound
twice; the moment extension retains all source powers.
The all-remote endpoint rate is supplied by the companion
UD proof, developed in parallel in this batch. The
exterior even-packet identity and the bulk \(L^2\) estimate
are consequences proved above. No other research unit was
modified, and no unchanged result was subjected to an
independent audit.

[QCP]: https://github.com/TheorySwampland/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-current-projection.md
[QEC]: https://github.com/TheorySwampland/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-exploration-compression.md
[QSI]: https://github.com/TheorySwampland/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-source-cluster-intrusion.md
[AQS]: https://github.com/TheorySwampland/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/augmented-quartic-splitting.md
[UD]: unrestricted-source-decoupling.md
[GPPS]: https://arxiv.org/html/2211.00319v2
