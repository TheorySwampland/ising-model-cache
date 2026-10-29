# Finite current insertion and power-rate local physical response

Date: 2026-10-28, America/Los_Angeles. Twelfth exploration batch.
Starting main: b9a2b376ce246b89cb4991a86884643f8e1ee4e7.
Preceding own-unit publication: 5246e077dba8354740739c7d0d27eec7e71ed3ac.
Status: author derivations using the stated inherited inputs; not
independently reviewed or formally certified. No priority claim is made.
The repository guide and complete unit entry were reread.

## 1. What the finite current shift pays

Fix the actual critical free nearest-neighbor quartic model in three
dimensions, with fixed \(g>0\), \(\beta=\beta_c(g)>0\), and prior
\(\rho_g(dt)=Z_g^{-1}e^{-g(t^2-1)^2}dt\). For a finite nonnegative
integer source map A of even total mass, write
\[
 H_A=\mu(\phi_A)>0,\qquad
 \lambda_{A,W}(F)=\frac{\mu(\phi_A F(\phi_W))}{H_A}.
 \tag{PR1}
\]
The second expression is a finite signed local measure, of mass one.
It is not a probability change on the full physical-spin space.

Let W be fixed and let \(\mathcal A_k(N)\) consist of the even source
maps of total mass at most \(2k\) supported outside \(B_N\), including
the zero map. Repeated source occurrences are retained. For
\(t\ge0\) and \(0<s<4\), set
\[
 \Psi_{t,s,W}(z)=\exp\!\left(t\sum_{v\in W}|z_v|^s\right),\qquad
 \|\xi\|_{\Psi}=\int\Psi\,d|\xi|.
 \tag{PR2}
\]
For every fixed \(k,W,t,s\) and every \(0<\eta<1/3\), this note proves
\[
 \boxed{\quad
 \sup_{A\in\mathcal A_k(N)}
       \|\lambda_{A,W}-\mu_W\|_{\Psi_{t,s,W}}
       \le C_{g,k,W,t,s,\eta}(1+N)^{-\eta}.
 \quad}
 \tag{PR3}
\]
In particular all bounded local physical tests have a power rate.
For a distant pair this strengthens LP3/LP24's inverse-logarithmic
rate. It also extends that result to every fixed bounded-total even
packet of remote physical sources.

The other conclusions are a local-current comparison in the presence
of a fixed **even** local source packet, complete arbitrary measurable
local defects with a subquartic growth bound, convergence of all fixed
local density derivatives, and compact-uniform physical point-pinning
ratios. The proof is an exact finite shift of raw current counts,
followed by the already paid source-free local comparison. No new
large-distance Fourier inversion is needed.

## 2. Inputs and notation

[QMC], QMC1 and QMC7--QMC8, constructs the unique fixed-source
infinite-volume raw-current law \(\mathsf P^A\), with weights
\[
 w^A(n)=\prod_e\frac{\beta^{n_e}}{n_e!}
              \prod_v M_{d_v(n)+A_v},\qquad
 \partial n=\partial A,
 \qquad M_j=\int |t|^j\rho_g(dt).
\]
Conditional amplitudes are independent, with density proportional to
\(r_v^{d_v(n)+A_v}\rho_g^+(dr_v)\). Positive counts force an FK edge
open, and each zero-count edge is independently opened with probability
\(1-e^{-\beta r_ur_v}\).

For every fixed edge set F and \(\eta_0<1/3\), QMC18, using [UD], gives
\[
 \sup_{A\in\mathcal A_k(N)}
 \|\mathsf P^A|_F-\mathsf P^0|_F\|_{\rm TV}
 \le C_{g,k,F,\eta_0}(1+N)^{-\eta_0}.
 \tag{PR4}
\]
QMC5--QMC6 gives every fixed exponential count moment and every local
quadratic-amplitude exponential moment, uniformly in these sources.
TV here is half the variation norm. Constants absorb that factor.

The second Griffiths inequality and source-label pairing bound are
adopted from [QCP] and [GPPS], Proposition 3.18 and the switching
principle. They are used at their physical multiplicity-correct scope.
LP13 supplies the elementary consequence of moment log-convexity
\[
       M_j/M_{j+1}\le K_g:=\max(1,M_1^{-1}),\qquad j\ge0.
 \tag{PR5}
\]
Only local finite modifications and moment bounds are added below;
unchanged current and critical-state inputs are not re-audited.

## 3. An exact finite current insertion

Let B be a fixed nonnegative integer map of even total mass. Choose
a finite integer current m such that
\[
       \partial m=\partial B,
       \qquad d_v(m)\ge B_v\quad\hbox{at every vertex}.
 \tag{PR6}
\]
Such an m always exists. Pair the finitely many labeled occurrences
of B and join each pair by a nearest-neighbor walk; add the edge
traversal multiplicities. If a pair lies at the same vertex, use a
two-edge walk out and back. Every occurrence contributes an endpoint
degree, while all intermediate contributions are even. Thus PR6 holds
without treating repeated labels as distinct vertices.

Let K contain the vertices of m and the support of B. Assume that A
has no source in K. Define, with \((n)_j=n(n-1)\cdots(n-j+1)\),
\[
 R_B^m(n)=\mathbf1_{\{n\ge m\}}
   \prod_{e\in\operatorname{supp}m}\frac{(n_e)_{m_e}}{\beta^{m_e}}
   \prod_{v\in K}
       \frac{M_{d_v(n)-d_v(m)+B_v}}{M_{d_v(n)}}.
 \tag{PR7}
\]
All moment indices are nonnegative on the indicated event. Put
\(L=\sum_e m_e\). Telescoping PR5 and using PR6 gives
\[
 0\le R_B^m(n)
 \le C_{g,\beta,B,m}
           \left(1+\sum_{e\in\operatorname{supp}m}n_e\right)^L.
 \tag{PR8}
\]
It is a local function of the complete incident stars at K, not an
indicator of a macroscopic connection.

For every bounded local current function F, there is the exact identity
\[
 \boxed{\quad
 E_{\mathsf P^A}[R_B^m(n)F(n-m)]
   =\frac{H_{A+B}}{H_A}\,E_{\mathsf P^{A+B}}F(n).
 \quad}
 \tag{PR9}
\]
The integrand is defined as zero off \(\{n\ge m\}\); no negative
current is evaluated. To prove it in a finite free graph, map every
current \(n'\) of boundary \(\partial(A+B)\) to \(n=n'+m\).
This is a bijection onto currents of boundary \(\partial A\) with
\(n\ge m\). At each modified edge the weight ratio is
\((n_e)_{m_e}/\beta^{m_e}\); at each modified vertex it is the
moment ratio in PR7, because \(A|_K=0\). All other weights cancel.
The partition-function ratio is \(Z^{A+B}/Z^A=H_{A+B}/H_A\).

The infinite-volume identity follows from QMC's fixed-source local
limits. PR8 and the uniform exponential count moments give the
required uniform integrability. This argument never uses an infinite
partition function or assumes an infinite-current rearrangement.

## 4. Adding a fixed local packet to arbitrary remote sources

Taking F equal to one in PR9 gives
\[
       \frac{H_{A+B}}{H_A}=E_{\mathsf P^A}R_B^m,
       \qquad H_B=E_{\mathsf P^0}R_B^m.
 \tag{PR10}
\]
All fixed moments of \(R_B^m\) are uniformly bounded, by PR8 and
QMC6. For any signed difference of two probability measures, Hölder
with respect to their sum gives
\[
 \left|\int T\,d(P-Q)\right|
 \le \left(\int |T|^q\,d(P+Q)\right)^{1/q}
                     \|P-Q\|_{\rm var}^{\,1-1/q},\qquad q>1.
 \tag{PR11}
\]
Apply PR4 and PR11 on the finite stars needed in PR7, and reserve a
small amount of exponent. For every \(\eta<1/3\),
\[
 \boxed{\quad
 \sup_{A\in\mathcal A_k(N)}
       \left|\frac{H_{A+B}}{H_A}-H_B\right|
       \le C_{g,k,B,\eta}(1+N)^{-\eta}.
 \quad}
 \tag{PR12}
\]
More explicitly, choose \(\eta<\eta_0<1/3\), then choose q with
\(\eta_0(1-1/q)>\eta\). All paths and their stars stay fixed.

The same argument with \(|F|\le1\), and PR9 for A and for zero,
compares the normalized local laws. Griffiths gives
\(H_{A+B}/H_A\ge H_B>0\), so normalization has no small-denominator
cost. For every fixed finite F,
\[
 \sup_{A\in\mathcal A_k(N)}
 \|\mathsf P^{A+B}|_F-\mathsf P^B|_F\|_{\rm TV}
       \le C_{g,k,B,F,\eta}(1+N)^{-\eta}.
 \tag{PR13}
\]
The proof compares the common local functions
\(R_B^m(n)F((n-m)|_F)\). It is not an unweighted deletion of a
current sampled under \(\mathsf P^A\).

Let \(X_W=(n_{D(W)},r_W,\omega_{E(W)})\), with D(W) all incident
edges and E(W) the internal edges. Under \(\mathsf P^{A+B}\) and
\(\mathsf P^B\), the local radial kernels have the same exponents
\(d_v+B_v\) once A is outside W. The sprinkle is also the same.
Consequently
\[
 \sup_{A\in\mathcal A_k(N)}
 \|\mathcal L_{\nu^{A+B}}(X_W)-\mathcal L_{\nu^B}(X_W)\|_{\rm TV}
       \le C_{g,k,B,W,\eta}(1+N)^{-\eta}.
 \tag{PR14}
\]
The path supporting m may extend beyond W; the proof uses PR4 on
the union of these fixed sets. Fixed count/amplitude weighted versions
follow from QMC's moments and PR11. These conclusions are uniform over
any finite family of local packets B, for example all packets of a
fixed bounded total mass on a fixed vertex set.

The requirement that B have even total mass is substantive. An odd
packet cannot be the boundary of a finite current and has \(H_B=0\).
PR13 therefore does not give a one-fixed-source IIC theorem.

## 5. Reconstructing every local physical function

Write \(\phi_v=r_vs_v\). For a measurable function F of \(\phi_W\),
its finite Walsh expansion at each radius vector is
\[
 F(r_Ws_W)=\sum_{B\subset W} f_B(r_W)s_B,\qquad
 f_B(r_W)=2^{-|W|}\sum_{s\in\{\pm1\}^W}F(r_Ws)s_B.
 \tag{PR15}
\]
If \(|F(r_Ws_W)|\le\Psi(r_W)\), then \(|f_B(r_W)|\le\Psi(r_W)\).
Since A has even total mass, the terms with odd \(|B|\) have zero
expectation by global spin-flip symmetry.

For each even subset B choose a fixed m with boundary B as in PR6.
Here B is a sign insertion, so its radial source exponent is **zero**.
Let K include W and the vertices of m, and put
\[
 T_B^m(n)=\mathbf1_{\{n\ge m\}}
   \prod_e\frac{(n_e)_{m_e}}{\beta^{m_e}}
   \prod_{v\in K}\frac{M_{d_v(n)-d_v(m)}}{M_{d_v(n)}}.
 \tag{PR16}
\]
It has the polynomial bound PR8, with PR5 used \(d_v(m)\) times
at vertex v. Define the probability kernel on local radii
\[
 K_{B,n}^{\rm del}(dr_W)
 =\prod_{v\in W}
   \frac{r_v^{d_v(n)-d_v(m)}\rho_g^+(dr_v)}
        {M_{d_v(n)-d_v(m)}}
       \quad\hbox{on }\{n\ge m\}.
 \tag{PR17}
\]
An arbitrary probability kernel can be assigned off that event.
For the empty B take m zero, so \(T_B^m=1\).

The exact reconstruction identity is
\[
 \boxed{\quad
 \lambda_{A,W}(F)
   =\sum_{\substack{B\subset W\\|B|\ {\rm even}}}
       E_{\mathsf P^A}\left[
          T_B^m(n) K_{B,n}^{\rm del}(f_B)\right].
 \quad}
 \tag{PR18}
\]
Indeed expand the original physical pair interactions, sum the signs,
and inspect the term with sign insertion B. Its current boundary is
\(\partial A\mathbin\triangle B\), but its radial factor at a local
vertex is \(r_v^{d_v(n')}\), not \(r_v^{d_v(n')+B_v}\).
The bijection \(n=n'+m\) gives precisely PR16--PR17. The source
amplitudes at A are untouched, since A is outside K. Division by
\(Z^A\) gives PR18. The same formula with A zero reconstructs
\(\mu_W(F)\).

For bounded F the proof passes to the fixed-source infinite-volume
laws by the polynomial count bound. Equality first for continuous
radial tests identifies the finite signed measures, and then gives
all bounded measurable tests. Spins at zero can be assigned either
sign; the local physical density gives that set zero mass.

This representation avoids a division by a sampled small amplitude.
Each Walsh channel is a positive kernel of polynomially bounded mass.
Their signed combination reconstructs the signed functional; it does
not make that functional a positive probability measure.

## 6. Subquartic weights and the power variation estimate

The required amplitude budget follows directly from QMC5. Write
\(A_W^{\rm rad}=\sum_{v\in W}r_v^2\). For every
\(0<c<g/|W|\),
\[
 \sup_{A:\,|A|\le2k}
 E_{\nu^A}\exp\!\left(c(A_W^{\rm rad})^2\right)<\infty.
 \tag{PR19}
\]
For a standard normal Z use
\(e^{c a^2}=E_Z e^{\sqrt{2c}Za}\). On Z negative the inner
expectation is at most one; on Z nonnegative QMC5 bounds it by
\(\exp\{|W|(S_k\sqrt{2c}Z+cZ^2/(2g))\}\).
The Gaussian integral is finite under the displayed restriction.
For every fixed \(t,q\) and \(s<4\), Young's inequality bounds
\(qt\sum r_v^s\) by \(c(A_W^{\rm rad})^2+C\). Therefore
all fixed moments of \(\Psi_{t,s,W}\) are uniformly bounded.

The deleted radial kernel in PR17 is coordinatewise stochastically
dominated by the ordinary conditional kernel
\(K_n^0\), whose exponents are \(d_v(n)\). For one coordinate the
likelihood ratio is an increasing power of r; independent products
preserve this order. The weight \(\Psi_{t,s,W}\) is increasing.
Conditional Jensen consequently gives
\[
 \begin{split}
 |T_B^m K_{B,n}^{\rm del}(f_B)|^q
 &\le (T_B^m)^q K_{B,n}^{\rm del}(\Psi_{t,s,W}^{\,q})\\
 &\le (T_B^m)^q K_n^0(\Psi_{t,s,W}^{\,q}).
 \end{split}
 \tag{PR20}
\]
Under \(\mathsf P^A\), A is outside W, so \(K_n^0\) is exactly
its local amplitude kernel. Cauchy--Schwarz, the count moment bounds,
and PR19 show that the expectation of PR20 is bounded uniformly in
A and in every F with \(|F|\le\Psi_{t,s,W}\). The same is true
under \(\mathsf P^0\).

Each expression in PR18 is a function of one fixed set of current
stars. Apply PR11 and PR4 to their difference, then sum the finitely
many Walsh channels. Choose \(\eta_0,q\) as after PR12. Taking the
supremum over \(|F|\le\Psi_{t,s,W}\) proves PR3. Weighted tests
follow by truncation, with PR20 giving uniform integrability.

No regularity of F, ferromagnetic sign of F, or symmetry of F is
required. In particular the negative mass of \(\lambda_{A,W}\)
vanishes at the same rate. Constants depend on the fixed local paths,
window, source-count bound, and weight; growing versions are not
asserted.

## 7. Complete local defects and observations

Let \(\mathcal B_{M,t,s}\) be all real measurable local functions B
on W satisfying
\[
       |B(z)|\le M+t\sum_{v\in W}|z_v|^s,\qquad 0<s<4.
\]
Here B denotes a potential, not the integer source packet of Sections
3--4. Define the specified finite change
\(d\mu^B=e^B d\mu/\mu(e^B)\). PR19 gives a uniform upper bound
for its normalizer, and Jensen gives the strictly positive uniform
lower bound
\(\mu(e^B)\ge\exp[-M-t\sum_W\mu|\phi_v|^s]\).
Thus PR3 implies
\[
 \boxed{\quad
 \sup_{B\in\mathcal B_{M,t,s}}\sup_{A\in\mathcal A_k(N)}
 \left|\frac{\mu^B(\phi_A)}{H_A}-1\right|
       \le C(1+N)^{-\eta}.
 \quad}
 \tag{PR21}
\]
For sufficiently large N the sourced normalizers are positive
uniformly over this class. Normalizing once more gives, for any fixed
subquartic weight \(\widetilde\Psi\),
\[
 \sup_{B\in\mathcal B_{M,t,s}}\sup_{A\in\mathcal A_k(N)}
 \left\|
   \frac{\lambda_{A,W}(e^B\,\cdot)}{\lambda_{A,W}(e^B)}
                  -\mu^B_W\right\|_{\widetilde\Psi}
       \le C(1+N)^{-\eta}.
 \tag{PR22}
\]
Products of two fixed subquartic envelopes are bounded by another
such envelope, which is all that is needed here. This includes
arbitrary bounded sign interactions and arbitrary finite magnetic,
quadratic, or cubic local potentials within the stated uniform
growth bound. No critical temperature is reassigned to the locally
modified state, and no attractiveness of that state is used.

More generally any nonnegative observation weight L with
\(L\le C\Psi_{t,s,W}\) and \(\mu L\ge c_0>0\) obeys the same
conclusions. For instance all local conditioning events of original
probability at least \(c_0\) are covered. A vanishing observation
probability must retain its normalization cost.

## 8. Density derivatives and physical point pins

Let \(f_{A,W}\) and \(f_{0,W}\) be the Lebesgue densities of
\(\lambda_{A,W}\) and \(\mu_W\). LP17--LP19 gives the local
integration-by-parts formula and smoothness. With
\(U=W\cup N(W)\), each fixed derivative multiindex alpha has a
polynomial \(P_\alpha(\phi_U)\), independent of A, such that
\[
 \int F(z)\partial^\alpha(f_{A,W}-f_{0,W})(z)\,dz
  =\lambda_{A,U}(P_\alpha F)-\mu(P_\alpha F).
\]
The endpoints of every source packet are outside U once N is large.
A fixed polynomial times a fixed subquartic envelope is bounded by
another subquartic envelope. PR3 on U and variation duality therefore
prove
\[
 \boxed{\quad
 \sup_{A\in\mathcal A_k(N)}
 \int\Psi_{t,s,W}(z)
       |\partial^\alpha(f_{A,W}-f_{0,W})(z)|\,dz
       \le C_{g,k,W,t,s,\alpha,\eta}(1+N)^{-\eta}.
 \quad}
 \tag{PR23}
\]
All derivative orders are fixed before the limit. The constants are
not claimed to be uniform in their order. Ordinary Sobolev estimates,
or successive one-dimensional fundamental-theorem bounds using one
more derivative in every coordinate, give uniform convergence of
every fixed derivative at the same power rate.

The original density \(f_{0,W}\) is smooth and strictly positive,
by its DLR conditional density. On every fixed compact set C it has
a positive minimum. Hence, for every fixed j,
\[
 \sup_{A\in\mathcal A_k(N)}
 \left\|
   \frac{E_\mu[\phi_A\mid\phi_W=z]}{H_A}-1
                    \right\|_{C^j(C)}
       \le C_{g,k,W,C,j,\eta}(1+N)^{-\eta}.
 \tag{PR24}
\]
The conditional expectation in PR24 is its smooth version
\(f_{A,W}(z)/f_{0,W}(z)\). Thus physical point-pinning ratios,
including distant two-point ratios, converge uniformly on compact
sets of pin values. No claim concerns pins growing with N.

## 9. The original nearest-neighbor critical Ising model

The same finite-shift argument applies directly to the original
critical free Ising law in the problem. Here every radial moment is
one and the current weights are \(\prod_e\beta_c^{n_e}/n_e!\).
For clarity the needed local-current input can be transferred without
a hardening limit:

* The standard Ising switching identity gives QMC9's two-step
  source-pairing inequality and QMC11--QMC13's positive-PGF comparison,
  with \(H_A=\langle\sigma_A\rangle\) and exact repeated labels.
* Conditional on complete edge parities, the counts are independent
  parity-restricted Poisson variables of parameter \(\beta_c\).
  Hence for every finite F and \(t\ge0\),
  \[
    E^A e^{t\sum_{e\in F}n_e}
      \le\exp\{|F|t+\beta_c|F|(e^t-1)\},
    \tag{PR25}
  \]
  uniformly over the source positions.
* UD's all-direction argument uses axial spectral positivity, MMS
  order, \(c/(1+n)^2\le q(n)\le C/(1+n)\), and the resulting absolute
  gradient bound. These same hypotheses hold for the critical
  nearest-neighbor Ising model; see [ADC], Sections 5--6.
  Its proof therefore gives the same remote pair budget, with every
  exponent below \(1/3\). QMC11 sums that budget over the fixed number
  of source labels, and the QSI coefficient estimate with PR25 gives
  PR4 for the original Ising current.

All statements above are about the given critical free state, whose
fixed-source currents are obtained by the standard finite-volume
expansion and its local limit. No different effective sign model is
introduced.

For the Ising model the Walsh coefficients in PR15 are constants,
and PR16 reduces to
\[
 T_B^m(n)=\mathbf1_{\{n\ge m\}}
                     \prod_e (n_e)_{m_e}/\beta_c^{m_e}.
\]
The finite bijection and its polynomial moment bound thus prove
\[
 \boxed{\quad
 \sup_{A\in\mathcal A_k(N)}
 \left\|
   \frac{\langle\sigma_A\,\mathbf1_{\{\sigma_W\in\cdot\}}\rangle}
        {\langle\sigma_A\rangle}
                  -\mu^{\rm Ising}_W
 \right\|_{\rm var}
       \le C_{k,W,\eta}(1+N)^{-\eta},
       \qquad 0<\eta<1/3 .
 \quad}
 \tag{PR26}
\]
Every local spin pattern has positive original probability. There are
only finitely many patterns on W, so PR26 also gives the uniform
hard-pinning statement
\[
 \sup_{\tau\in\{\pm1\}^W}\sup_{A\in\mathcal A_k(N)}
 \left|
  \frac{\langle\sigma_A\mid\sigma_W=\tau\rangle}
       {\langle\sigma_A\rangle}-1
 \right|
       \le C_{k,W,\eta}(1+N)^{-\eta}.
 \tag{PR27}
\]
The bounded local-defect conclusions apply as well. The density
derivative assertions PR23--PR24 concern continuous quartic spins and
are not assigned to the discrete spin space.

## 10. Scope and continuation

PR3 and PR23 upgrade LP's local signed variation result and its
fixed-derivative bounds. PR12--PR14 add an exact even local packet
to QMC's remote-packet theorem; the local limit keeps that packet.
The current shift is finite, fixed, and carries its complete density.
It is distinct from a random source-to-infinity exploration and
from the connectivity-weighted AQS splitting variable.

The companion [local defect/field note][LD] uses the full remote-packet
quantifier to transfer this result to normalized macroscopic physical
fields. The companion [endpoint migration note][EM] studies an actual
source move; it retains the required endpoint size bias. The separate
companions [QC] and [CI] now prove total-current concentration,
one-fixed-source local-IIC uniqueness, finite endpoint-window product
limits, and fixed physical/own-sign scalar matching. CI uses the
finite local insertion mechanism here, but the additional concentration
and deconvolution steps are essential; PR13 alone is not a one-ended
theorem. Same-model scale-Cauchy convergence, spatial smoothness, and
conformal covariance of a limiting field remain separate questions
from local spin-value smoothness.

[QMC]: quartic-multisource-comparison.md
[UD]: unrestricted-source-decoupling.md
[QCP]: quartic-current-projection.md
[LP]: local-physical-response.md
[GPPS]: https://arxiv.org/html/2211.00319v2
[ADC]: https://arxiv.org/html/1912.07973v4
[LD]: local-defect-field-decoupling.md
[EM]: quartic-pinned-exterior.md
[QC]: quartic-splitting-concentration.md
[CI]: quartic-current-limit-identification.md
