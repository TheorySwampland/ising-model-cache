# Local current Laplace comparison pays source-cluster intrusion

Date: 2026-10-28, America/Los_Angeles. Tenth exploration batch.
Starting main: cda7b232ea2e2dd6aaf430f2127e4e5f292209d8.
Preceding own-unit publication: 632e6fe8f9c0d4ae3abbbc6af4b4994145f82820.
Status: author derivations with the inherited inputs stated below;
not independently reviewed or formally certified. No literature
novelty claim is made.

## 1. The new result and the endpoint quantifier

Fix the actual nearest-neighbor quartic model at
\(g>0\), \(\beta=\beta_c(g)\), and its critical free law. Write
\[
 G(x,y)=\langle\phi_x\phi_y\rangle,\qquad
 \mathsf P^{xy},\quad\mathsf P^0
 \tag{QSI1}
\]
for its physical two-point function, two-source raw current, and
sourceless raw current. The source multiplicities are the physical
ones, as in [QCP]. No Ising source-deletion identity is used.

For a fixed finite edge set F, define the dimensionless local response
budget
\[
 \Delta_F(x,y)=
 \frac{1}{G(x,y)}
 \sum_{\{a,b\}\in F}\beta
 \bigl[G(x,a)G(y,b)+G(x,b)G(y,a)\bigr].
 \tag{QSI2}
\]
The first theorem is
\[
 \boxed{
 \|\mathsf P^{xy}|_F-\mathsf P^0|_F\|_{\rm TV}
 \le C_{g,F,\vartheta}
       \min\{1,\Delta_F(x,y)\}^{\vartheta},
 \qquad 0<\vartheta<1.}
 \tag{QSI3}
\]
The constants are independent of both sources. The same comparison
holds for the joint local currents, amplitudes, and sprinkled FK
edges, after enlarging F by one layer of incident edges and keeping
both sources outside the observed vertices.

This is obtained by changing finitely many couplings downward,
controlling the physical two-point response with the four-point Wick
inequality, and extracting a count distribution from its probability
generating function. The uniform exponential degree moments from
[QEC] make that extraction quantitative. It avoids a source-path
residual calculation.

The denominator in QSI2 is then paid on actual endpoint sets already
used by the current mixing construction. For \(r\ge100\), \(L_0\ge1\),
and \(|y|_\infty\ge4r\), put
\[
 \mathcal A_y(r;L_0)=
 \left\{u\in B_{2r}\setminus B_{r-1}:
    G(z,y)\le L_0G(u,y)\quad\hbox{for every }z\in B_{r/100}\right\}.
 \tag{QSI4}
\]
Here \(B_t=\{z:|z|_\infty\le t\}\), with the integer points understood.
The MMS inequalities show that \(\mathcal A_y(r;1)\) contains a
cone box of order \(r^3\) sites. The usual endpoint sets with a bounded
MMS/regularity ratio are contained in a set of the form QSI4 with a
fixed \(L_0\).

Let \(\nu^{uy}\) be the actual amplitude/current/FK source coupling,
and \(C=C_\omega(u)=C_\omega(y)\). For each fixed m,
\[
 \boxed{
 \lim_{r\to\infty}
 \sup_{\substack{|y|_\infty\ge4r\\u\in\mathcal A_y(r;L_0)}}
       \nu^{uy}(C\cap B_m\ne\varnothing)=0 .}
 \tag{QSI5}
\]
The supremum includes arbitrarily remote y. It is not a supremum over
all possible positions of both sources. More generally, the conclusion
holds for any family of source pairs for which every fixed local
budget QSI2 tends to zero.

Combining QSI5 with QEC's exact suppressed complement gives
asymptotic independence of a fixed local current record from the
**entire revealed source-cluster record**, uniformly on QSI4.
Thus the selected-endpoint source-cluster intrusion cost left in
QEC34 is now paid. The cyclic covariance/concentration issue in
[QSC] remains separate; full local-IIC uniqueness and separated-end
mixing are not concluded.

### Inputs and ownership

* [QCP], QCP2--QCP8, supplies the actual current weights, the
  multiplicity-correct four-point Wick bound, and fixed-source
  free-volume current limits.
* Ferromagnetic GKS for these quartic correlations is GPPS,
  Propositions 3.18--3.20 and Remark 3.21. It applies on each finite graph with
  arbitrary nonnegative pair couplings. We use it along a finite
  local decrease of couplings, not as a statement about a critical
  parameter varying with those couplings.
* [QEC], QEC9--QEC15, supplies all exponential local degree moments
  uniformly in the two sources. QEC25--QEC32 supplies the exact
  source-current/FK coupling, finite source clusters, the radial
  penalty complement, and its uniform local recovery.
* The physical quartic MMS inequalities and infrared estimate
  \(G(x,y)\le C_g/(1+|x-y|_\infty)\) are inherited from
  [QB], QB14--QB16, and ADC Section 5, with their real-spin scope.
  Their use in the existing unit is recorded in [QF], Section 2.
* The cone geometry is the MMS argument in ADC Remark 6.5 and
  (6.18)--(6.19), also recorded in [SO], Section 4.1. Panis
  (5.15)--(5.20) identifies the selected-endpoint crossing estimate
  this note replaces. Neither paper's Ising current mixing theorem
  is imported for quartic currents.

The new step is the direct local-current distribution comparison,
its exact lift to local FK data, and the resulting source-cluster
intrusion and decoupling theorem.

## 2. A finite-coupling Laplace inequality

Work first on a finite free graph \(\Lambda\) of maximum degree six,
with couplings \(0\le J_e\le\beta\). Assume \(G_J(x,y)>0\).
The single-site measure is the fixed quartic prior
\[
 \rho_g(dt)\propto e^{-g(t^2-1)^2}\,dt,\qquad
 M_k=\int |t|^k\rho_g(dt).
\]
Its current partition functions are
\[
 Z^A(J)=
 \sum_{\partial n=\partial A}
       \prod_e\frac{J_e^{n_e}}{n_e!}
       \prod_vM_{d_v(n)+A_v},\qquad
 \frac{Z^{xy}(J)}{Z^0(J)}=G_J(x,y).
 \tag{QSI6}
\]
The source multiplicity map in \(Z^{xy}\) is
\(\delta_x+\delta_y\), including its amplitude factors.

For \(z=(z_e)_{e\in F}\in[0,1]^F\), set \(J^z_e=z_eJ_e\) on F
and leave all other couplings unchanged. Directly from QSI6,
\[
 \begin{split}
 P_{xy,F}(z)
   &:=E_J^{xy}\prod_{e\in F}z_e^{n_e}
     =\frac{Z^{xy}(J^z)}{Z^{xy}(J)},\\
 P_{0,F}(z)
   &:=E_J^0\prod_{e\in F}z_e^{n_e}
     =\frac{Z^0(J^z)}{Z^0(J)},\\
 P_{xy,F}(z)
   &=P_{0,F}(z)\frac{G_{J^z}(x,y)}{G_J(x,y)}.
 \end{split}
 \tag{QSI7}
\]
If the deleted couplings disconnect the sources, the last numerator
is zero and the identity remains valid. The convention \(0^0=1\)
is used for the probability generating functions.

For an edge \(e=\{a,b\}\), differentiation of the spin expectation
gives
\[
 \frac{\partial G_J(x,y)}{\partial J_e}
 =\langle\phi_x\phi_y;\phi_a\phi_b\rangle_J.
\]
GKS and the four-point instance of QCP4 imply
\[
 0\le\frac{\partial G_J(x,y)}{\partial J_e}
 \le G_J(x,a)G_J(y,b)+G_J(x,b)G_J(y,a).
 \tag{QSI8}
\]
Repeated sites are allowed, although the later local-FK application
keeps the sources away from the observation set.

Integrate QSI8 from \(J^z\) to J. Every two-point function along
that segment is at most its value at J, by GKS. Therefore
\[
 0\le G_J(x,y)-G_{J^z}(x,y)
 \le\sum_{\{a,b\}\in F}J_{ab}(1-z_{ab})
 \bigl[G_J(x,a)G_J(y,b)+G_J(x,b)G_J(y,a)\bigr].
 \tag{QSI9}
\]
Since \(0\le P_{0,F}(z)\le1\), QSI7 yields
\[
 \boxed{
 0\le P_{0,F}(z)-P_{xy,F}(z)\le\Delta_{F,J}(x,y),
 \qquad z\in[0,1]^F.}
 \tag{QSI10}
\]
Here \(\Delta_{F,J}\) is QSI2 with the finite-graph correlations
and couplings. We have compared absolute two-point changes before
dividing by \(G_J(x,y)\). No lower bound on an intermediate
\(G_{J^z}(x,y)\), which could vanish, is required.

Take increasing free boxes at the original critical coupling.
For each fixed pair x,y, QCP supplies convergence of all local
current probabilities and physical correlations. The bounded
functions in QSI7 and QSI10 pass to the limit. Thus QSI10 holds
for the actual infinite currents, with QSI2 on its right.
It is not necessary to introduce an independently selected
infinite-volume state for the locally modified couplings.

## 3. Quantitative extraction of a count law from its Laplace transform

The following elementary lemma is used with a fixed number of
observed edges. Its constants may grow with that number.

**Lemma.** Let p,q be probability measures on \(\mathbb N_0^m\).
Suppose that for every \(t>0\),
\[
 \sum_k e^{t|k|_1}p(k),\quad
 \sum_k e^{t|k|_1}q(k)\le B_t<\infty.
 \tag{QSI11}
\]
If their probability generating functions differ by at most
\(\delta\) on \([0,1]^m\), with \(0\le\delta\le1\), then for
every \(0<\vartheta<1\),
\[
 \|p-q\|_{\rm TV}\le C_{m,\vartheta,B}\delta^\vartheta.
 \tag{QSI12}
\]
Only one finite exponential budget \(B_t\), with t chosen from
m and \(\vartheta\), is needed for each such bound.

*Proof.* Write \(d_k=p(k)-q(k)\) and
\[
 H(z)=\sum_kd_kz^k,\qquad
 H_N(z)=\sum_{0\le k_i\le N}d_kz^k.
\]
The coefficient tail and the uniform truncation error on the cube
are both bounded by
\[
 T_N:=\sum_{\max k_i>N}|d_k|
     \le2B_t e^{-t(N+1)},\qquad
 \|H-H_N\|_{[0,1]^m}\le T_N.
 \tag{QSI13}
\]

For completeness, a degree-N polynomial in each variable satisfies
\[
 \sum_k|[z^k]P|
 \le 2^m(N+1)^m7^{mN}\|P\|_{[0,1]^m}
 \le 2^mD_m^N\|P\|_{[0,1]^m},
 \quad D_m=14^m,\quad N\ge1.
 \tag{QSI14}
\]
To see this, expand \(P((1+t_1)/2,\ldots,(1+t_m)/2)\)
in tensor products of Chebyshev polynomials. Each coefficient has
absolute value at most \(2^m\|P\|_\infty\), by its cosine integral
formula. For \(Q_j(z)=T_j(2z-1)\), the recurrence
\(Q_{j+1}=2(2z-1)Q_j-Q_{j-1}\) gives the coefficient
\(\ell^1\) bound \(\|Q_j\|_{\rm coeff}\le7^j\).
Summing the at most \((N+1)^m\) tensor terms proves QSI14.

Consequently
\[
 2\|p-q\|_{\rm TV}
 \le2^mD_m^N(\delta+T_N)+T_N.
 \tag{QSI15}
\]
Choose \(t>\log D_m\) and
\(N=\lfloor t^{-1}\log(1/\delta)\rfloor\) when that is at
least one. Then
\[
 D_m^N\delta\le
       \delta^{\,1-(\log D_m)/t},\qquad
 D_m^NT_N\le
       2B_t e^t\delta^{\,1-(\log D_m)/t}.
\]
Taking \(t\ge(\log D_m)/(1-\vartheta)\) gives QSI12.
The remaining range of \(\delta\) is covered by the trivial
TV bound one. If \(\delta=0\), let \(N\to\infty\) in QSI15
with \(t>\log D_m\). This also proves uniqueness without
invoking an analytic continuation theorem. \(\square\)

### 3.1 Applying the lemma to the actual currents

For \(m=|F|\ge1\), let \(N_F=\sum_{e\in F}n_e\).
Pick one endpoint \(v(e)\) for each edge. Since
\(n_e\le d_{v(e)}(n)\), Hölder and QEC13 give
\[
 \begin{split}
 E^{xy}e^{tN_F}
 &\le\prod_{e\in F}
          \left(E^{xy}e^{mt d_{v(e)}(n)}\right)^{1/m}
 \le e^{\Lambda_*(mt)},\\
 E^0e^{tN_F}&\le e^{\Lambda_*(mt)}.
 \end{split}
 \tag{QSI16}
\]
The same \(\Lambda_*\) can bound the sourceless law.
These constants are uniform in both source positions and in free
finite volume. The proof of QEC13 also covers the bounded
inhomogeneous couplings used in Section 2: replace every coupling
by its upper bound in the radial integration-by-parts estimate.

Apply QSI12 to QSI10 with
\(\delta=\min\{1,\Delta_F(x,y)\}\). This proves QSI3.
There is no conditioning on an adaptively selected count or
cluster in this argument.

A useful extension is that, for any fixed \(s>0\) and
\(0<\vartheta<1\),
\[
 \sum_k e^{s|k|_1}
 \left|\mathsf P^{xy}(n_F=k)-\mathsf P^0(n_F=k)\right|
 \le C_{g,F,s,\vartheta}
             \min\{1,\Delta_F(x,y)\}^{\vartheta}.
 \tag{QSI17}
\]
Indeed first use QSI3 with an exponent closer to one. Hölder for the
measure \(|p-q|\), followed by QSI16 at a sufficiently large
fixed exponential budget, gives QSI17. Thus fixed local count
moments and their exponentially weighted versions also converge.
No uniform estimate for an edge set growing with the source
distance is asserted by QSI3 or QSI17.

## 4. The local amplitude/FK lift uses the same exact kernel

Let W be a finite vertex set, let E be a finite set of edges with
both endpoints in W, and let
\[
 D(W)=\{e:e\hbox{ has at least one endpoint in }W\}.
 \tag{QSI18}
\]
It is enough to include the incident edges needed by W, even if
some have their other endpoint outside W.

In the actual positive amplitude/current expansion,
conditional on the full current n the amplitudes are independent,
with one-site law
\[
 \rho_{g,d_v(n)+A_v}^{+}(dr_v)
   =\frac{r_v^{d_v(n)+A_v}}{M_{d_v(n)+A_v}}\rho_g^+(dr_v).
 \tag{QSI19}
\]
For an interior vertex the relevant moment index is even by
the source parity constraint. If \(x,y\notin W\), all
\(A_v=0\) on W, and QSI19 depends on the current only through
\(n_{D(W)}\). It is exactly the same kernel in the two-source
and sourceless laws.

Given r,n, sprinkle independent edges with probability
\(1-e^{-\beta r_ar_b}\) on every edge with zero current;
an edge with positive current is open. On E this uses only
\(r_W,n_E\). It is the source-correct current/FK coupling
in QEC25--QEC26, not an independent annealed FK field.

Thus the joint law of
\[
 \mathcal L_{W,E}=(n_{D(W)},r_W,\omega_E)
 \tag{QSI20}
\]
is obtained from \(n_{D(W)}\) by one common probability kernel,
as long as neither source is in W. Data processing for TV gives
\[
 \boxed{
 \|\operatorname{Law}^{xy}(\mathcal L_{W,E})
       -\operatorname{Law}^{0}(\mathcal L_{W,E})\|_{\rm TV}
 \le C_{g,D(W),\vartheta}
           \min\{1,\Delta_{D(W)}(x,y)\}^{\vartheta}.}
 \tag{QSI21}
\]
The finite-volume conditional identity passes to the actual joint
coupling: its dependence on the current is through finitely many
integer counts, whose laws converge. For a bounded local function,
truncate that finite count vector, pass the finite sum, and then
remove the truncation using QSI16. No global connectivity event is
passed through this step.

The ordinary critical FK marginal is the \(\omega\)-marginal of the
sourceless coupling. Formula QSI21 therefore compares the local
FK edges of the actual source-coupled law with the ordinary
critical annealed FK law. The physical spin colors are not included
in QSI20: their global cluster partition would require a separate
argument.

## 5. Paying the denominator on a concrete MMS cone

The general statement can be used with any bounded local endpoint
ratio. Suppose \(D(W)\) has endpoints in \(B_L\), and define
\[
 R_{L}(u,y)=\max_{z\in B_L}\frac{G(z,y)}{G(u,y)}.
\]
Then directly from QSI2,
\[
 \Delta_{D(W)}(u,y)
 \le 2\beta |D(W)|R_L(u,y)
              \sup_{z\in B_L}G(u,z).
 \tag{QSI22}
\]
For \(|u|_\infty\ge r\), \(r\ge2L\), the inherited physical infrared
bound makes the last factor at most \(C_g/r\).
Thus any fixed bound on \(R_L\) pays the full source normalization.

Here is an endpoint set with ratio one, without assuming that the
remote point y lies at a regular scale. Choose a coordinate and its
orientation so that \(y_1=|y|_\infty>0\). For
\(|y|_\infty\ge4r\), let
\[
 \mathcal C_y(r)=
 \{u\in\mathbb Z^3:r\le u_1\le2r,\quad
                      |u_2|,|u_3|\le r/100\}.
 \tag{QSI23}
\]
For \(z\in B_{r/100}\), the vectors
\(X=y-u\), \(Y=y-z\) satisfy
\[
 X_1\ge0,\qquad
 Y_1-X_1=u_1-z_1
       \ge r-r/100
       \ge |Y_2-X_2|+|Y_3-X_3|.
 \tag{QSI24}
\]
The coordinate/diagonal MMS consequence
\[
 G(0,Y)\le G(0,X)
 \quad\hbox{if }X_1\ge0,\quad
 Y_1\ge X_1+\sum_{j>1}|Y_j-X_j|
 \tag{QSI25}
\]
then gives \(G(z,y)\le G(u,y)\).
This is precisely the reflection comparison used in
ADC (6.18)--(6.19); its proof acts on the two-point function
and is independent of current source combinatorics.
Consequently
\[
 \mathcal C_y(r)\subseteq\mathcal A_y(r;1),\qquad
 |\mathcal C_y(r)|\ge c r^3 \quad(r\ge100).
 \tag{QSI26}
\]

More generally, for \(u\in\mathcal A_y(r;L_0)\) and
\(L+1\le r/100\), every fixed local edge set inside \(B_L\),
with the required incident enlargement, satisfies
\[
 \Delta_{D(W)}(u,y)\le\frac{C_{g,W}L_0}{r},
\]
\[
 \sup_{\substack{|y|_\infty\ge4r\\u\in\mathcal A_y(r;L_0)}}
 \|\operatorname{Law}^{uy}(\mathcal L_{W,E})
       -\operatorname{Law}^{0}(\mathcal L_{W,E})\|_{\rm TV}
       \le C_{g,W,E,L_0,\vartheta}r^{-\vartheta}.
 \tag{QSI27}
\]
The source y can be arbitrarily far away. The bound uses the
actual physical two-point function, not an amplitude-conditioned
Ising correlation or a proxy prior.

## 6. The whole source cluster now avoids the observation region

Let
\[
 \alpha_m(L)=
 \nu_{\rm FK}^{\rm crit}
      (B_m\leftrightarrow\partial B_L\hbox{ using edges in }B_L).
 \tag{QSI28}
\]
Critical FK nonpercolation from QCP implies
\(\alpha_m(L)\to0\) as \(L\to\infty\), for fixed m.

Take W to be \(B_L\) and E its internal edges. If both sources are
outside \(B_L\), the event that their common FK cluster C intersects
\(B_m\) implies the local arm event in QSI28. Indeed a path in C
from \(B_m\) to either source has a first hit of \(\partial B_L\);
its initial segment stays inside \(B_L\). This statement concerns
the entire sprinkled FK cluster, including all the edges and
current components omitted by a raw backbone exploration.

Applying QSI21 to that finite arm event proves the actual inequality
\[
 \boxed{
 \nu^{xy}(C\cap B_m\ne\varnothing)
 \le \alpha_m(L)+C_{g,L,\vartheta}
             \min\{1,\Delta_{D(B_L)}(x,y)\}^{\vartheta},
 \qquad x,y\notin B_L.}
 \tag{QSI29}
\]
This is the new general intrusion criterion. It contains no
uncontrolled endpoint moment factor. The two-point denominator
is localized in the explicit response budget QSI2.

For the endpoint sets QSI4 and \(r\ge100(L+1)\), QSI27 gives
\[
 \sup_{\substack{|y|_\infty\ge4r\\u\in\mathcal A_y(r;L_0)}}
 \nu^{uy}(C\cap B_m\ne\varnothing)
 \le\alpha_m(L)+C_{g,L,L_0,\vartheta}r^{-\vartheta}.
 \tag{QSI30}
\]
First fix L large so that the first term is small; then choose r
large with L fixed. This proves QSI5. No critical one-arm power
law, growing-window TV estimate, or uniform amplitude cutoff is
assumed.

The same local comparison gives the crossing bound needed for the
raw-current component argument. For every \(R\ge L>m\), with the
sources outside \(B_L\),
\[
 \mathsf P^{xy}(B_m\leftrightarrow B_R^c\hbox{ in }n)
 \le\alpha_m(L)+C_{g,L,\vartheta}
             \min\{1,\Delta_{D(B_L)}(x,y)\}^{\vartheta}.
 \tag{QSI31}
\]
A current path reaching \(B_R^c\) has a prefix to \(\partial B_L\),
and every current edge lies in its sprinkled FK configuration.
Uniformity in the outer crossing radius R is therefore literal.
On the cone/ratio sets, this replaces the backbone-plus-residual
step with a direct local-distribution estimate.

### 6.1 Source mixtures

If \(\pi\) is any probability distribution on source pairs outside
\(B_L\), all count exponential envelopes remain uniform after
mixing. The generating functions in QSI10 mix linearly. Hence
QSI3, QSI21, and QSI29 hold for the corresponding source mixture
with the response budget replaced by
\[
 \overline\Delta_F
    =\int\Delta_F(x,y)\,\pi(dx\,dy),
 \tag{QSI32}
\]
whenever it is finite, and then clipped at one.
Thus a paid average of the actual two-point response ratios also
suffices. No unweighted average over rare source pairs is silently
replaced by an endpoint-uniform estimate.

## 7. Decoupling from the complete revealed source-cluster record

Let F be a fixed local edge set. Let \(\mathcal G_C\) contain the
entire source FK cluster, its amplitudes, its internal bonds,
and all its internal current counts, exactly as in QEC27.
That cluster is finite almost surely under each \(\nu^{xy}\).

QEC29 gives
\[
 \varepsilon_F(R)=
 \sup_{\substack{U\supseteq B_R,\ h\ge0\\h|_{B_R}=0}}
 \|\mathsf P^0_{U,h}|_F-\mathsf P^0|_F\|_{\rm TV}
       \longrightarrow0,
 \tag{QSI33}
\]
where R contains the local observation region. On the event
\(C\cap B_{R+1}=\varnothing\), QEC's exact conditional law is one
of the sourceless radial-penalty laws in QSI33.

Disintegrating with respect to \(\mathcal G_C\) therefore gives
the full joint estimate
\[
 \begin{split}
 &\left\|\operatorname{Law}^{xy}(n_F,\mathcal G_C)
      -\mathsf P^0|_F\otimes
                         \operatorname{Law}^{xy}(\mathcal G_C)
       \right\|_{\rm TV}\\
 &\hspace{18mm}\le
       \varepsilon_F(R)
       +\nu^{xy}(C\cap B_{R+1}\ne\varnothing).
 \end{split}
 \tag{QSI34}
\]
The conditional TV is at most \(\varepsilon_F(R)\) on avoidance,
and at most one otherwise. This proves QSI34 for arbitrary bounded
tests of the entire source-cluster record, not only a finite list
of local cluster events.

Combining QSI29 and QSI34, for \(L>R+1\) and sources outside \(B_L\),
\[
 \boxed{
 \begin{split}
 &\left\|\operatorname{Law}^{xy}(n_F,\mathcal G_C)
      -\mathsf P^0|_F\otimes
                         \operatorname{Law}^{xy}(\mathcal G_C)
       \right\|_{\rm TV}\\
 &\quad\le\varepsilon_F(R)+\alpha_{R+1}(L)
     +C_{g,L,\vartheta}
        \min\{1,\Delta_{D(B_L)}(x,y)\}^{\vartheta}.
 \end{split}}
 \tag{QSI35}
\]
For the endpoint sets QSI4, first choose R, then L, and finally
r. This yields
\[
 \lim_{r\to\infty}
 \sup_{\substack{|y|_\infty\ge4r\\u\in\mathcal A_y(r;L_0)}}
 \left\|\operatorname{Law}^{uy}(n_F,\mathcal G_C)
      -\mathsf P^0|_F\otimes
                        \operatorname{Law}^{uy}(\mathcal G_C)
       \right\|_{\rm TV}=0 .
 \tag{QSI36}
\]
The same argument includes local amplitudes and sprinkled FK edges:
enlarge F to the required incident edges, choose R beyond that
enlargement, and use the common kernel from Section 4. Its amplitude
penalty is zero on the observed vertices.

This conclusion does not say that all remote current edges are
measurable with respect to \(\mathcal G_C\). Arbitrary exterior
currents in the complement remain part of an interacting
sourceless law. That distinction matters in a full separated-end
factorization theorem.

## 8. Exact remaining scope

The source-cluster denominator in QEC34 is no longer an obstacle
for the good intermediate endpoints used in the current argument.
The new proof pays the whole FK cluster, not just the selected raw
path, and the suppressed complement is used only after its actual
avoidance event has been established.

The companion [annular source decoupling note](annular-source-decoupling.md)
(AS3--AS4) pays the response budget in all directions when the
two source radii are comparable, and more generally when the larger
radius is at most the smaller radius to a fixed power \(b<3/2\).
Its weighted local-law extension (AS24--AS32) also treats complete
finite onsite/nearest-neighbor quadratic defects, including bounded
ferromagnetic coupling increases and deletions. These results use
the local comparison proved here; they do not change its proof or
make its constants uniform for a growing observation region.

What remains is different:

1. For source pairs outside the bounded-ratio endpoint regime, the
   sufficient quantity is the explicit \(\Delta_F(x,y)\). This
   note and AS cover the regimes stated above, but do not prove it
   small uniformly over every pair of distant sources.
2. The annular splitting-density concentration from AQS/QSC still
   needs a bound on its cyclic covariance error, or another
   concentration mechanism. Local recovery of one sourced current
   does not manufacture that missing product inequality.
3. Decoupling from \(\mathcal G_C\) is not arbitrary exterior-current
   mixing. A full local-IIC uniqueness and separated-end theorem
   still has to combine the relevant switching, concentration,
   and geometric steps.
4. These current results do not prove complete conditional-amplitude
   mark matching, same-model real-mesh convergence, non-Gaussianity,
   or conformal covariance.

The proof has not conditioned the FK model on remote connectivity
and then asserted ordinary wired-boundary domination. Such
conditioning can require an interior connection. Its effect is
instead measured by the exact source partition-function ratio in
QSI7 and the physical response inequality QSI8.

## References

[QCP]: quartic-current-projection.md
[QEC]: quartic-exploration-compression.md
[QSC]: quartic-splitting-covariance.md
[QF]: quantitative-full-law-coupling.md
[SO]: soft-odd-projection.md
[QB]: https://github.com/TheorySwampland/ising-model-cache/blob/cda7b232ea2e2dd6aaf430f2127e4e5f292209d8/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/quartic-boundary-capture.md

* Gunaratnam, Panagiotis, Panis and Severo,
  [Random tangled currents for the quartic model,
  arXiv:2211.00319v2](https://arxiv.org/html/2211.00319v2),
  the finite-graph GKS inequalities and physical current
  representation. The already adopted QCP derivation supplies
  the four-point upper bound with physical multiplicities.
* Aizenman and Duminil-Copin,
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
  Section 5's real-spin scope and MMS comparisons; Remark 6.5
  and (6.18)--(6.19) for the cone geometry.
  No four-dimensional Gaussian conclusion is used.
* Panis, [arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2),
  Section 5, especially (5.15)--(5.20), for the precise
  selected-endpoint crossing step in the original Ising argument.
  The quartic replacement is derived above.

