# FK entropy coercivity without a mesh floor and its pin-response consequence

Date: 2026-10-28, America/Los_Angeles. Exploration from main
c2dee357a8aec69ab20467a588e44bd14622b964. The unit ENTRY.md was
read in full. Other units were consulted read-only. These are author
derivations, without independent review or a literature-priority claim.

Seventh-batch continuation:
[fk-entropy-lattice-net.md](fk-entropy-lattice-net.md) retains the
microscopic matching floor proved here and uses exact lattice
translation nets with exponential local-envelope tails to improve
the modulus to
\(\mathbb ED\le CH^{2/35}\log(e+H^{-1})^{23/35}\).
It also sharpens the magnetic, iid-prefix and pressure-record
consequences. No entropy limit or positive fixed-time response is proved.

## 1. Result: the additive mesh error can be removed

Use the original critical nearest-neighbor Ising free state and its
ordinary zero-field FK law. Retain the notation and normalization
premise of [fk-entropy-quantitative-gaussian.md](fk-entropy-quantitative-gaussian.md):
\[
 V_a^0=\operatorname{Var}\sum_xf_0(ax)\sigma_x,\qquad
 c_a^2V_a^0\le K^2,\qquad
 X_a(f)=c_a\sum_xf(ax)\sigma_x,
 \tag{EC1}
\]
where the fixed nonnegative compact smooth \(f_0\) is at least one
on \([-2,2]^3\). Fix another nonzero nonnegative
\(f\in C_c^\infty\) and \(t_*>0\), and put
\[
 m_C=c_a\sum_{x\in C}f(ax),\quad
 B_a=\sum_Cm_C^2,\quad D_a=\sum_Cm_C^4,\quad
 \delta_a=\operatorname{Var}B_a,\quad
 H_a=\mathcal H_{a,f}(t_*).
 \tag{EC2}
\]
The entropy is that of the ordinary FK bond law under the spin
source \(t_*X_a(f)\), relative to its zero-source law.

There are constants \(C,a_0>0\), depending only on these fixed
data and \(K\), for which
\[
 \boxed{
 \mathbb ED_a\le C\delta_a^{\,2/413},\qquad
 \mathbb ED_a\le C H_a^{\,2/415}
 \quad(0<a<a_0).}
 \tag{EC3}
\]
There is no additive \(a^2\) term. The exponents are coarse
estimates and are not critical exponents. The second estimate is
proved directly; it is stronger than composing the first with
the old entropy-to-variance exponent \(1/3\).

The additional actual-model input is microscopic finite energy:
\[
 \boxed{
 \delta_a\ge c_f c_a^4 a^{-3},\qquad
 H_a\ge c_{f,t_*,K}c_a^4a^{-3}.}
 \tag{EC4}
\]
A separated matching of original edges makes both bounds additive
after conditioning on the other bonds. This is not an independence
assumption about the original FK clusters. Infrared control of the
original source variance then pays the mesh-resolution regime
left in QG4--QG5.

The new consequence for source response is particularly direct.
At the original variance normalization of \(f\), let \(\Theta_a\)
be the actual magnetic nonlinear-response time, whose cumulative
law is \(1-F_a''(t)\), \(F_a(t)=\log E e^{tX_a(f)}\).
Then for every \(t\ge0\),
\[
 \boxed{
 \Pr(\Theta_a\le t)\le C t^2 H_a^{\,2/415}.}
 \tag{EC5}
\]
The inherited independent-pin comparison transfers this to the
actual nonlinear loss along ordinary iid pin lists. Section 6
gives a finite-prefix bound with the original conditional Ising
laws retained. Small FK geometry entropy therefore forces a
quantified delay of collective pin response. No converse from a
Gaussian limit or response escape to entropy vanishing is asserted.

## 2. A separated matching supplies an additive variance floor

Write
\[
 p_\beta=1-e^{-2\beta_I}\in(0,1),\qquad
 q_\beta=\frac{p_\beta}{2-p_\beta}.
 \tag{EC6}
\]
Because \(f\) is continuous, nonnegative and nonzero, it is at
least \(b_f>0\) on some fixed open cube. For every sufficiently
small \(a\), choose a matching \(\mathcal M_a\) of original
nearest-neighbor edges inside that cube, with
\[
 |\mathcal M_a|\ge c_f a^{-3}.
 \tag{EC7}
\]
For example, retain one edge in each suitably translated
three-by-three-by-three lattice cell that lies in a smaller cube.
The edges have disjoint endpoints. All their other incident
edges lie outside the matching.

Reveal every bond outside \(\mathcal M_a\), and call this record
\(\mathcal O\). A matching edge \(e=\{x,y\}\) is called isolated
when all ten other edges incident to \(x\) or \(y\) are closed.
This event is measurable with respect to \(\mathcal O\).
Let \(I(\mathcal O)\) be the isolated matching edges.

Conditional on \(\mathcal O\), every edge of \(I(\mathcal O)\)
is a separate two-vertex FK component. The corresponding matching
bonds are independent Bernoulli \(q_\beta\), and are independent
of the other unrevealed matching bonds. This follows directly
from the cluster-count weight: changing one of these bonds merges
two isolated singleton clusters and has no effect on any other
component.

For each such edge, its contribution to \(B_a\) is
\[
 c_a^2[f(ax)^2+f(ay)^2]
       +2c_a^2f(ax)f(ay)\omega_e.
 \tag{EC8}
\]
The remaining contribution depends only on the other matching
bonds and the revealed record. Conditional variance therefore gives
\[
 \operatorname{Var}(B_a\mid\mathcal O)
 \ge4q_\beta(1-q_\beta)c_a^4
       \sum_{e=\{x,y\}\in I(\mathcal O)}f(ax)^2f(ay)^2.
 \tag{EC9}
\]
For ordinary zero-field FK, every edge's conditional opening
probability is at most \(p_\beta\). Revealing the ten exterior
incident bonds successively consequently gives
\[
 \Pr(e\in I(\mathcal O))\ge(1-p_\beta)^{10}.
 \tag{EC10}
\]
No independence of these ten events or of the isolation events
for different matching edges is used. Take expectations in
(EC9), use total variance, the positive plateau of \(f\), and
(EC7). This proves the first inequality in (EC4).

The proof may be performed directly by FK conditioning in the
infinite free state. Equivalently, first work in a finite free
box containing the matching and its incident edges, then exhaust
the box at fixed source and mesh. The local isolation events
and bounded fixed-source cluster observables have the required
limits. No plus wiring is introduced in the denominator.

## 3. The same matching supplies an ordinary-FK entropy floor

Let \(\varphi\) be the original ordinary FK law and \(\varphi_*\)
its marginal under the nonnegative spin source
\(t_*c_a f(a\,\cdot)\). Its density is proportional to
\[
 \exp V_*(\omega),\qquad
 V_*(\omega)=\sum_C\log\cosh\left(t_*c_a
                                    \sum_{x\in C}f(ax)\right).
 \tag{EC11}
\]
All sums over source masses are finite at a fixed mesh.

The relative-entropy chain rule for the outside record and the
unrevealed matching gives
\[
 H_a\ge
 E_{\varphi_*}\,
 D\bigl(\varphi_*(\omega_{\mathcal M_a}\mid\mathcal O)
       \,\Vert\,
       \varphi(\omega_{\mathcal M_a}\mid\mathcal O)\bigr).
 \tag{EC12}
\]
For a fixed \(\mathcal O\), the isolated matching edges remain
independent under both conditional laws. Source reweighting on
one isolated component only involves its own two source masses.
Write \(u=t_*c_a f(ax)\), \(v=t_*c_a f(ay)\). Its conditional
open probability \(q_*(u,v)\) satisfies
\[
 \operatorname{logit}q_*(u,v)
 =\operatorname{logit}q_\beta
       +\log(1+\tanh u\,\tanh v).
 \tag{EC13}
\]
Thus the conditional KL in (EC12) is at least the sum of the
Bernoulli KL divergences for the isolated matching edges; the
remaining matching law contributes a nonnegative KL.

The normalization premise ensures bounded small site fields
uniformly over the family. Indeed
\[
 V_a^0\ge\sum_x f_0(ax)^2\ge c a^{-3},\qquad
 c_a\le C_K a^{3/2}.
 \tag{EC14}
\]
After decreasing \(a_0\), \(u,v\le1\) on the whole source support.
On \([0,1]^2\),
\[
 \log(1+\tanh u\,\tanh v)\ge c uv.
 \tag{EC15}
\]
The logistic derivative is bounded below by a positive constant
on \([\operatorname{logit}q_\beta,
      \operatorname{logit}q_\beta+\log2]\). Pinsker's inequality
for Bernoulli laws therefore gives
\[
 D(\operatorname{Bern}(q_*(u,v))
       \Vert\operatorname{Bern}(q_\beta))
 \ge2[q_*(u,v)-q_\beta]^2
 \ge c_\beta u^2v^2.
 \tag{EC16}
\]

The isolation probability remains uniformly positive under
\(\varphi_*\). For a bond joining two different ordinary clusters,
their source masses are nonnegative. The ratio of the merged
to unmerged cluster weights is
\[
 \frac{\cosh(A+B)}{2\cosh A\cosh B}
 =\frac{1+\tanh A\tanh B}{2}\in[1/2,1].
 \tag{EC17}
\]
If the endpoints are already connected, the usual factor is one.
In either case the conditional open probability is at most
\(p_\beta\). Hence (EC10) also holds under \(\varphi_*\).
Taking expectations in (EC12), then applying (EC16), the plateau
bound and (EC7), proves the second inequality in (EC4).

This is a conditional KL calculation for the full ordinary-bond
law. It does not replace that law by independent matching bonds:
independence is used only for the isolated components after the
specified outside record has been revealed.

## 4. Infrared control removes the resolution term

The original three-dimensional infrared estimate gives
\(\chi_L\le C L^2\). Therefore, for every fixed compact source
\(g\),
\[
 \operatorname{Var}\sum_xg(ax)\sigma_x\le C_g a^{-5}.
 \tag{EC18}
\]
To see the power, put the support in a cube of side \(O(a^{-1})\),
bound its coefficients, and sum at most \(C a^{-3}\) starting
vertices against \(\chi_{C/a}\). This is an actual bound, not an
assumed anomalous exponent.

Conditional Jensen and positive-source GHS imply
\[
 \mathbb ED_a\le\mathbb EB_a^2
 \le E X_a(f)^4
 \le3[\operatorname{Var}X_a(f)]^2
 \le C_f c_a^4a^{-10}.
 \tag{EC19}
\]
The uniform reference-variance premise also gives
\(\mathbb ED_a\le C_{f,K}\), as in QG9.

### 4.1 Variance coercivity

First use \(c_a^0=(V_a^0)^{-1/2}\), with superscript zero for
this normalization. Equations (EC4) and (EC18) give
\[
 \delta_a^0\ge c_f a^7.
 \tag{EC20}
\]
QG4 consequently yields
\[
 \mathbb ED_a^0
 \le C(\delta_a^0+a^2)^{1/59}
 \le C(\delta_a^0)^{2/(7\cdot59)}.
 \tag{EC21}
\]
The last step uses \(a^2\le C(\delta_a^0)^{2/7}\), and the
uniform upper bound on \(\delta_a^0\). For arbitrary (EC1), write
\(\lambda_a=c_a/c_a^0\le K\). Both \(D_a\) and
\(\operatorname{Var}B_a\) scale by \(\lambda_a^4\). Hence
\[
 \mathbb ED_a
 \le C\lambda_a^{4(1-2/413)}
             \delta_a^{2/413}
 \le C_{K}\delta_a^{2/413}.
 \tag{EC22}
\]
This proves the first part of (EC3), including arbitrarily small
normalizations.

### 4.2 Direct entropy coercivity

Combining the entropy half of (EC4) with (EC19) gives
\[
 \mathbb ED_a\le C H_a a^{-7}.
 \tag{EC23}
\]
Meanwhile the already proved QG5 gives
\[
 \mathbb ED_a\le C(H_a^{1/3}+a^2)^{1/59}.
 \tag{EC24}
\]
Assume first \(0<H_a\le1\), and put \(k=415/59\).
If \(H_a\le a^k\), then \(a^{-7}\le H_a^{-7/k}\), so
(EC23) is at most
\[
 C H_a^{1-7/k}=C H_a^{2/415}.
\]
If \(H_a>a^k\), then
\(a^2<H_a^{2/k}=H_a^{118/415}\), and
\(H_a^{1/3}\le H_a^{118/415}\). Equation (EC24) is again
at most \(C H_a^{2/415}\).
For \(H_a>1\), the uniform bound after (EC19) finishes the proof.
If a zero normalization is allowed, all quantities vanish; for
positive \(c_a\), (EC4) gives \(H_a>0\) at every such finite mesh.

The previous \(a^2\) term was needed to compare arbitrary physical
translations with exact lattice translations in the QG proof.
It is not discarded here. Microscopic finite energy and the
infrared moment bound pay the regime in which that term dominates.
The QG spatial theorem remains an essential input.

For orientation, (EC4) alone gives the coarse actual lower bounds
\[
 H_a\ge c_f a^7
 \quad\text{at reference variance normalization},\qquad
 H_a\ge c_f a^9
 \quad\text{at pressure normalization}.
 \tag{EC25}
\]
For the second, \(P(h)\le h\) implies \(b(a)\ge a^3\).
Both floors vanish with \(a\); neither is a positive macroscopic
entropy bound or a proof of non-Gaussianity.

## 5. Gaussian approximation and all-time magnetic response

The exact lattice-translate covering QG37 and signed characteristic
function estimate ST32 now imply, for any fixed finite Schwartz
family \(g_1,\ldots,g_m\), its actual covariance matrix \(\Sigma_a\),
and real coefficients \(u_j\),
\[
 \left|
 E e^{i\sum_j u_jX_a(g_j)}
       -e^{-u^{\mathsf T}\Sigma_a u/2}
 \right|
 \le C_f\left(\sum_j|u_j|\mathcal P(g_j)\right)^4
                            H_a^{2/415}.
 \tag{EC26}
\]
This finite-mesh estimate has no additional phase error.
It retains the same limitations as QG38: covariance convergence
is needed to identify a particular Gaussian field, and Gaussian
field convergence alone does not imply \(H_a\to0\).

For the response statement, now use the original variance
normalization of the selected \(f\), so \(E X_a(f)^2=1\).
It satisfies (EC1) with a fixed comparison constant. Let
\[
 F_a(t)=\log E e^{tX_a(f)},\qquad
 \mathfrak b_a=-\kappa_4(X_a(f)).
 \tag{EC27}
\]
GHS makes \(F_a''\) nonincreasing on positive times. At each
fixed mesh the positive finite source has a finite maximum with
positive probability, so \(F_a''(t)\to0\) as \(t\to\infty\).
Thus
\[
 \Pr(\Theta_a\le t)=1-F_a''(t)
 \tag{EC28}
\]
is a probability law. This is the existing magnetic response
clock of session 3, not a new stochastic process.

The established Lee--Yang estimate NM35 is
\[
 0\le1-F_a''(t)\le\frac{t^2}{2}\mathfrak b_a
 \quad(t\ge0).
 \tag{EC29}
\]
For clarity, its product proof writes
\(F_a(t)=\sum_j\log(1+\alpha_jt^2)\),
\(2\sum_j\alpha_j=1\), \(12\sum_j\alpha_j^2=\mathfrak b_a\).
The exact deficit is
\[
 2t^2\sum_j\alpha_j^2
             \frac{3+\alpha_jt^2}{(1+\alpha_jt^2)^2},
\]
whose kernel is at most three. This is recalled solely to fix
the all-time scope; the identity and inequality predate this note.

The exact FK fourth-moment balance gives
\(\mathfrak b_a=2\mathbb ED_a-3\operatorname{Var}B_a
\le2\mathbb ED_a\). Combining with (EC3) proves (EC5).
In particular, capturing a fixed mass \(\varepsilon>0\) by time
\(t\) requires
\[
 H_a\ge c\left(\frac{\varepsilon}{t^2}\right)^{415/2}.
 \tag{EC30}
\]
If \(H_a\to0\), every \(t_a=o(H_a^{-1/415})\) carries vanishing
magnetic response mass. The bound is uniform for growing times;
no limiting Gaussian law is inserted to obtain it.

## 6. Entropy controls the original iid pin experiment

Use the same variance-normalized source
\[
 X=\sum_iw_i\sigma_i,\quad
 W=\sum_iw_i,\quad
 \eta_a=m_c(W\|w\|_\infty)\longrightarrow0.
 \tag{EC31}
\]
All coefficients and the critical magnetization \(m_c\) retain
their original model meanings. The estimates of session 3's
[independent-pin-flow.md][ip] give the following actual experiment.
Draw iid locations \(I_1,I_2,\ldots\) with probabilities \(w_i/W\);
put \(A_n=\{I_1,\ldots,I_n\}\); and use
\(\mu_A=\mu(\,\cdot\mid\sigma_A=+)\). Write
\[
 v_A=\operatorname{Var}_{\mu_A}X,\quad
 m_i^A=\mu_A\sigma_i,\quad
 k_i^A=-\kappa_{3,\mu_A}(X,X,\sigma_i)\ge0.
 \tag{EC32}
\]
The cumulative nonlinear loss in the first \(n\) visits is
\[
 \mathcal K_n=
 \sum_{j=0}^{n-1}
       \frac{k_{I_{j+1}}^{A_j}}{1+m_{I_{j+1}}^{A_j}}.
 \tag{EC33}
\]
Repeated visits contribute zero. The exact single-pin identity
IP10 and its positive regression term give, pathwise,
\[
 0\le\mathcal K_n\le1-v_{A_n}\le1.
 \tag{EC34}
\]

Poissonize the iid list by an independent rate-\(W\) clock.
The resulting plus-pin set has the independent arrival law
\(Q_t^0\) of IP5. Put \(V_0(t)=E_{Q_t^0}v_A\). The existing
all-time comparison IP26 and its uniform regression estimate give
\[
 1-V_0(t)\le1-F_a''(t)+C_f\eta_a
             \le C_f t^2H_a^{2/415}+C_f\eta_a.
 \tag{EC35}
\]
The first inequality compares actual conditional Ising laws;
independence concerns the arrival locations only.

The function \(d_n=E(1-v_{A_n})\) is nondecreasing. At
\(t=2(n+1)/W\), the Poisson visit count has mean \(2(n+1)\).
A standard Poisson lower-tail estimate gives
\(\Pr(N_t<n)\le e^{-c(n+1)}\). Therefore
\[
 1-V_0(t)=E d_{N_t}
 \ge d_n-\Pr(N_t<n).
 \tag{EC36}
\]
Combining (EC34)--(EC36) proves the new finite-prefix estimate
\[
 \boxed{
 E\mathcal K_n\le E(1-v_{A_n})
 \le C_f\left(\frac{n+1}{W}\right)^2H_a^{2/415}
          +C_f\eta_a+e^{-c(n+1)}.}
 \tag{EC37}
\]
The expectation uses the ordinary iid location law, with no
formation-probability weight. All interactions and the denominators
\(1+m_i^A\) remain in the true conditional Ising responses.
Since the summands in (EC33) are nonnegative, the same upper bound
holds for any random prefix bounded by \(n\), even if its length
is chosen from the realized history. This statement uses the
original experiment; conditioning it on a rare selection event
would retain that event's probability cost.

For example, if \(n_a/W_a=O(1)\) and
\(\liminf E\mathcal K_{n_a}>0\), then (EC37) forces
\(\liminf H_a>0\). Conversely, if \(H_a\to0\),
\[
 \frac{n_a+1}{W_a}=o(H_a^{-1/415}),\qquad n_a\to\infty
 \quad\Longrightarrow\quad
 E\mathcal K_{n_a}\longrightarrow0.
 \tag{EC38}
\]
The same conclusion holds in probability, since
\(0\le\mathcal K_n\le1\).

In IP33--IP35, choosing one response along the complete iid
history gives a normalized joint law with selected prior count
\(N_0\), total nonlinear mass \(n_a^0=1-O_f(\eta_a)\), and
\[
 \Pr_{\rm ind}(N_0<n)=E\mathcal K_n/n_a^0.
 \tag{EC39}
\]
Hence (EC37) also controls its count CDF, after division by
\(n_a^0\). Any additional event on the retained response marks
has at most this early-count mass. This does not replace the
joint marked law by independent spins or assert a full-variation
comparison of two different time clocks.

The source-time and iid-count equivalences from session 3 are
inherited. The new content is the direct quantitative restriction
by the ordinary-FK geometry entropy, including growing times and
prefixes, without an additive mesh-resolution error.

## 7. Pressure records acquire a finite entropy floor without subtraction

At pressure normalization \(c_a=b(a)\), suppose the actual
finite envelope RN3 holds for a fixed \(1<p<2\):
\[
 P(sh)/P(h)\le C_{\rm rec}s^p,\qquad
 h=b(a),\quad1\le s\le h_0/h.
 \tag{EC40}
\]
The already established RN12, combining the finite pressure--Binder
theorem with the exact FK fourth-moment balance, states
\[
 v_a(f)\le C(\mathbb ED_a)^{(2-p)/(4-p)}.
 \tag{EC41}
\]
Thus the direct entropy half of (EC3) gives
\[
 \boxed{
 v_a(f)\le C H_a^{\alpha_p},\qquad
 H_a\ge c v_a(f)^{1/\alpha_p},\qquad
 \alpha_p=\frac{2(2-p)}{415(4-p)}.}
 \tag{EC42}
\]
There is no positive-part subtraction by \(a^2\).
The older estimate can be stronger in its main exponent away
from that error regime; both estimates remain available.

For the compact boundary plateau \(\psi\) and original plus load
\(u_r\) of RN21--RN22,
\[
 \boxed{
 \mathcal H_{a,\psi}(t_*)\ge
 c(1+u_r)^{-415(4-p)/(2-p)}.}
 \tag{EC43}
\]
For \(p=3/2\), the exponent is \(2075\).
The two-sided noisy-endpoint bound CI10 likewise yields
\[
 d_r^\gamma\ge c_\gamma H_a^{-\alpha_p}-C_\gamma.
 \tag{EC44}
\]
These apply at every sufficiently small record with its fixed
envelope constants. The ordinary boundary mean and endpoint
information cost remain quantities to estimate. No new boundary
upper bound or pressure variance floor is asserted.

## 8. Dependency and limitation ledger

* [fk-entropy-quantitative-gaussian.md](fk-entropy-quantitative-gaussian.md),
  QG2--QG5, QG9 and QG37--QG38, blob
  3f878aea7069577f415abd72469b8e796bf796b6 at the starting snapshot:
  the spatial entropy/variance-to-fourth-mass theorem with its
  \(a^2\) term, uniform moments and exact source propagation.
  That spatial theorem is adopted; it is not rechecked here.
* [fk-source-entropy-tangents.md](fk-source-entropy-tangents.md),
  ST25--ST32: exact FK fourth moments and signed Gaussian
  approximation. [fk-magnetic-elasticity.md](fk-magnetic-elasticity.md)
  already uses finite-energy events for microscopic homogeneous
  geometry response. Sections 2--3 here retain a source-dependent
  matching and conditional KL to obtain the two additive floors.
* M. Aizenman and H. Duminil-Copin,
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
  Theorem 5.6, read directly: at fixed \(\ell=1\), the
  three-dimensional nearest-neighbor bound gives \(\chi_L\le CL^2\),
  used in (EC18). No four-dimensional Gaussian theorem is imported.
* Session 3, [nonlinear-response-measure.md][nm], NM34--NM36,
  blob 751c8205c6b79fefb618149807b1395236414494: the actual
  magnetic clock and the all-time Lee--Yang inequality (EC29).
  Newman--Wu, [arXiv:1708.08820v3](https://arxiv.org/html/1708.08820v3),
  Section 1 and Proposition 13, was read for the nonnegative
  weighted-spin product convention. The source at each finite
  mesh is bounded, so its product has no quadratic exponential factor.
* Session 3, [independent-pin-flow.md][ip], IP10--IP17,
  IP25--IP35, blob 8aef2fcadb512e99c5bfddc6fa7a88bc93ccacc0:
  the actual independent arrival process, its positive nonlinear
  decomposition, uniform \(O_f(\eta_a)\) regression budget and
  complete-history response selection. These are prior results;
  (EC37) inserts the new FK entropy estimate into that experiment.
* [entropy-record-normalization.md](entropy-record-normalization.md),
  RN12, RN21--RN25: finite record conversion and the original
  boundary conventions. Session 4's underlying PB3 and pressure
  bridge retain their original attribution and assumptions.

The exploration also read session 3's marked-response-transfer.md
and native-entrance.md, and session 10's response-spectral-shell.md
and response-spectral-certificates.md to distinguish their source
and kernel scopes. No native-entry lower bound or strong boundary
spectral regularity is assumed here.

The main new mechanism is the isolated-edge conditional variance/KL
floor combined with the previously proved spatial theorem. It
closes a finite-resolution gap, and constrains early collective
response in the original iid pin experiment. It does not prove
that FK entropy vanishes or stays bounded below macroscopically,
that a fixed-time response is present, or that the pressure family
is noncollapsed. V3, intrinsic normalization drift, fixed amplitude,
field uniqueness and the full conformal conclusion remain open.

[ip]: ../../critical-3d-ising-conformal-limit-phase-2-session-3/work/independent-pin-flow.md
[nm]: ../../critical-3d-ising-conformal-limit-phase-2-session-3/work/nonlinear-response-measure.md
