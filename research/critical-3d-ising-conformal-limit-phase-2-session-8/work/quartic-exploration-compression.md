# Compressing quartic explorations: parity histories and the FK-cluster complement

Date: 2026-10-28, America/Los_Angeles. Ninth exploration batch.
Starting repository revision: `534333a2609094e7afb9df3a50a9d7817a4a6dd9`.
Status: author derivations, with inherited inputs identified below; not
independently reviewed or formally certified. No literature novelty claim
is made.

## 1. Results and the remaining distinction

The count-revealing path exploration in [PB] has two useful compressions.
They pay different parts of the residual-current problem.

**Parity compression.** Reveal only whether each tested edge count is
even or odd. After a terminal greedy path history, the remaining current
has an exact amplitude-density tilt containing one hyperbolic sine or
cosine per tested edge. This is the exact average of PB's moment-biased
residuals over all unrevealed count magnitudes. Its density has an
explicit \(L^2\) cost exponential in the number of tested vertices,
independent of the hidden degrees. Consequently the actual residual arm
probability, averaged over the count magnitudes at that fixed parity
history, is bounded by this cost times the square root of the original
critical FK arm probability.

There is a stronger local improvement: even after conditioning on an
arbitrarily long terminal parity history, every vertex has a uniformly
bounded exponential moment of its full current degree. The resulting
tail is at most \(C\exp[-c k\log(2+k)]\). It also holds before exploration,
uniformly over both source locations and the observation vertex. This
sharpens the all-vertex polynomial moment bounds of [AQS] and gives
valid truncation bounds at the adaptively selected path vertices.

**Whole-cluster completion.** In the actual source-current/FK coupling,
reveal the entire FK cluster containing both physical sources, together
with its amplitudes and current data. Its complement has exactly the
sourceless current law with the nonnegative radial penalties of [SN].
Thus its residual arm probability is bounded by the original critical
FK arm probability with no path-length or moment-insertion cost. When
the revealed cluster is remote, its complement's local current law
converges uniformly in total variation to the original critical
sourceless local law. This gives an actual conditional and averaged
decoupling statement on the cluster-avoidance event.

These results do not yet bound the probability that the **source FK
cluster itself** reaches the inner region. That cluster can contain
current components and sprinkling edges beyond the selected raw
backbone. The path's avoidance of the inner box does not imply the
whole FK cluster's avoidance. This is the precise remaining issue in
using the new complement estimate in a current-mixing proof.

All statements concern the actual nearest-neighbour quartic model at a
fixed \(g>0\) and its actual critical coupling \(\beta_c(g)\). No
resolvent model, changing-law scaling window, or assumed quartic IIC is
used.

### Frozen inputs and notation

[QCP] supplies the actual physical-current expansion, fixed-source local
limits, critical annealed FK nonpercolation, and the source-correct
current/FK density. [PB] supplies the admissible greedy odd-edge trail,
the finite-history limit argument, amplitude monotonicity under edge
deletion, and the local quadratic-pressure bound. [SN], SN8--SN16,
supplies the stable radial-penalty class and annealed FK suppression.
We extend that class to the joint source-current exploration below.
The conditional-count estimates here are new deductions, not an
application of an unchanged AQS bound after conditioning.

Write
\[
 \rho_g(dt)=Z_g^{-1}e^{-g(t^2-1)^2}\,dt,\qquad
 M_k=\int |t|^k\rho_g(dt),\qquad \rho_g^+=\mathcal L_{\rho_g}(|t|),
 \qquad \beta=\beta_c(g).
 \tag{QEC1}
\]
For a finite graph of maximum degree six, \(A=\delta_x+\delta_y\) with
distinct physical sources x,y, and \(d_v(n)=\sum_{e\ni v}n_e\), the
source-current weights are
\[
 w^A(n)=\prod_e\frac{\beta^{n_e}}{n_e!}
                    \prod_vM_{d_v(n)+A_v},\qquad \partial n=\{x,y\}.
 \tag{QEC2}
\]
The source locations may vary in all the uniform bounds below.
All limits are the actual free critical limits specified by QCP/PB.

## 2. The exact parity-compressed residual

### 2.1 A genuinely smaller history

Use the same deterministic incident-edge orders as PB. Starting at x,
test unrevealed edges until finding an odd count, traverse that edge,
and continue until reaching y. This time reveal only the parity of
each tested count. The choices and stopping rule use no count
magnitudes. PB's parity argument and finite occupied source cluster
prove termination almost surely, also in the actual critical infinite
volume.

A terminal history is \(\mathfrak p=(F,\eta)\), where F is the tested
edge set and \(\eta_e\in\{0,1\}\) its revealed parity. Put
\[
 H=E\setminus F,\qquad D=V(F),\qquad
 O=\{e\in F:\eta_e=1\},\qquad
 \partial\eta=\{x,y\}.
 \tag{QEC3}
\]
The last equality is exact: the traversed odd edges form a trail with
these endpoints, and all failed tests are even. The event of a valid
history imposes just the indicated parity conditions. No additional
information about the untested edges is hidden in the stopping rule.

For positive amplitudes \(r\), put \(j_e(r)=\beta r_{e^-}r_{e^+}\).
Let \(Z_H^{\rm I}(r)\) be the normalized zero-field Ising partition
function on the remaining graph H. Summing the tested counts within
their parities gives the exact amplitude density
\[
 \boxed{\quad
 \mu_{\mathfrak p}^{\rm amp}(dr)
 \ \propto\
 W_{\mathfrak p}(r)\,Z_H^{\rm I}(r)\prod_v\rho_g^+(dr_v),\qquad
 W_{\mathfrak p}(r)=
 r_xr_y
 \prod_{e\in F\setminus O}\cosh j_e(r)
 \prod_{e\in O}\sinh j_e(r).
 \quad}
 \tag{QEC4}
\]
Given r and this history, the untested counts are the ordinary Ising
sourceless current on H. The tested counts are independent,
conditional on r, with their prescribed even or odd Poisson laws.
The tested and untested counts are independent under this conditioning.

To derive QEC4, use the positive joint amplitude/current expansion
\(r_xr_y\prod_v\rho_g^+(dr_v)\prod_ej_e(r)^{n_e}/n_e!\).
Because \(\partial\eta=A\), the untested current has empty parity
boundary. Its sum is \(Z_H^{\rm I}\); each tested sum is precisely a
cosh or sinh. This explains both the physical endpoint factor
\(r_xr_y\) and the absence of a residual signed source.

If the complete counts \(k_F\) were also revealed, the residual would
be PB's \(\mathsf P_H^{A+d_F(k)}\). Averaging those actual conditional
laws over \(k_F\bmod2=\eta\) gives QEC4 exactly. Replacing the complete
counts by their minimum parity representatives would give a different
law and is not used.

The history has positive probability: any compatible finite exact-count
history from PB is contained in it. The finite-volume identities pass to
the actual critical law by the QCP/PB local limits and uniform local
integrability. Alternatively, QEC4 is a finite, integrable density
change of the deleted-graph amplitude law; its factors grow at most
as an exponential of a finite sum of squared amplitudes.

## 3. Uniform local moments after arbitrary parity histories

Parity compression removes more than the explicit factors \(M_{m+2b}/M_m\).
It restores uniform local moment bounds under the selected history.

### 3.1 A pressure bound independent of the history length

Let \(o_v=\#\{e\in O:e\ni v\}\). Since the graph has degree at most
six and \(\partial\eta=A\),
\[
 A_v+o_v\le6
 \tag{QEC5}
\]
at every vertex. At a source, \(o_v\) is odd and hence at most five;
elsewhere it is even and at most six.

Add arbitrary quadratic amplitude tilts \(s_vr_v^2\), with
\(0\le s_v\le s\), to QEC4. Multiplying a logarithmic derivative of its
density by \(r_v\) uses
\[
 z\tanh z\le z,\qquad z\coth z\le z+1\quad(z>0),
 \qquad
 r_v\partial_{r_v}\log Z_H^{\rm I}
     \le\sum_{\substack{w\sim v\\vw\in H}}\beta r_vr_w.
 \tag{QEC6}
\]
The last inequality uses only that an Ising edge correlation is at
most one. Integration by parts in \(r_v>0\) consequently gives
\[
 4g\,E r_v^4
 \le 1+A_v+o_v+(4g+2s_v)E r_v^2
                          +\beta\sum_{w\sim v}E r_vr_w.
 \tag{QEC7}
\]
The boundary term at zero vanishes after multiplication by \(r_v\);
the possible sinh zeros supply nonnegative powers, not a divergence.
Quartic confinement pays the boundary at infinity.

Choose a vertex with maximal second moment m, and use
Cauchy--Schwarz and \(E r_v^4\ge m^2\). Equations QEC5--QEC7 give
\[
 4gm^2\le7+(4g+2s+6\beta)m,\qquad
 S_*(s)=
 \frac{4g+2s+6\beta+
             \sqrt{(4g+2s+6\beta)^2+112g}}{8g}.
 \tag{QEC8}
\]
This is uniform in the volume, both sources, the revealed geometry,
and its length. Let \(S_*=S_*(0)\). Since
\(S_*'(s)\le1/(2g)\), differentiating the finite local pressure yields
for every finite vertex set K and \(t\ge0\)
\[
 \boxed{\quad
 E_{\mathfrak p}\exp\left(t\sum_{v\in K}r_v^2\right)
 \le
 \exp\left\{|K|\left(S_*t+\frac{t^2}{4g}\right)\right\}.
 \quad}
 \tag{QEC9}
\]
For the differentiation, turn on the same parameter t only on K;
QEC8 bounds every involved second moment along that path. No
independence of the amplitudes is assumed.

### 3.2 Exponential degree moments and adaptive truncation

For an even tested edge, its conditional exponential count moment is
\(\cosh(e^tj)/\cosh j\), at most \(e^{(e^t-1)j}\). For an odd tested
edge, integrating \(j\coth(uj)\le j+1/u\) over \(1\le u\le e^t\) gives
\[
 \frac{\sinh(e^tj)}{\sinh j}
             \le e^t e^{(e^t-1)j}.
 \tag{QEC10}
\]
For the untested current, multiplying selected couplings by \(e^t\)
changes its Ising partition function by at most the corresponding
\(\exp((e^t-1)\sum j_e)\). Hence, for the **full** degree at any
vertex v,
\[
 E_{\mathfrak p}[e^{td_v(n)}\mid r]
   \le \exp\left\{6t+(e^t-1)\beta r_v\sum_{w\sim v}r_w\right\}.
 \tag{QEC11}
\]
Young's inequality bounds the quadratic expression by
\(3\beta\sum_{w\in\{v\}\cup N(v)}r_w^2\). Set
\[
 c_t=3\beta(e^t-1),\qquad
 \Lambda_*(t)=6t+7\left(S_*c_t+\frac{c_t^2}{4g}\right).
 \tag{QEC12}
\]
There are at most seven vertices in this star, so QEC9 proves
\[
 \boxed{\quad
 \sup_{\mathfrak p,x,y,v}
 E^{xy}[e^{td_v(n)}\mid\mathfrak p]
                  \le e^{\Lambda_*(t)}<\infty
                    \qquad(t\ge0).
 \quad}
 \tag{QEC13}
\]
The supremum ranges over positive-probability terminal parity histories.
For the residual degree alone the \(6t\) term can be omitted.
The estimates do not hold with this uniform constant after arbitrary
complete-count conditioning; PB explains why.

There is also an unconditional version. In a finite volume condition
on a complete parity configuration with boundary \(\{x,y\}\).
The same calculation applies with H empty, and QEC5 still holds.
Averaging and passing to the fixed-source thermodynamic limit gives
QEC13 without conditioning, uniformly in all three positions x,y,v.
This independently strengthens AQS15; no spatial mixing statement is
being used to upgrade its moment bounds.
The same calculation with \(A=0\) gives the sourceless bound. For two
independent raw currents, one with sources x,y and one sourceless,
\(E\exp(t d_v(n_1+n_2))\le\exp(2\Lambda_*(t))\).
This pays a union bound over any fixed finite region; it is not a
conditional estimate after selecting vertices by their full counts.

For an explicit tail, define
\[
 \mathcal T(k)=\min\left\{1,\inf_{t>0}
                             e^{\Lambda_*(t)-tk}\right\}.
 \tag{QEC14}
\]
Then \(P(d_v\ge k\mid\mathfrak p)\le\mathcal T(k)\).
Taking \(t=\frac14\log(1+k)\) in QEC12 shows that for fixed
\(g,\beta\), finite constants \(c,C>0\) satisfy
\[
 \mathcal T(k)\le C e^{-c k\log(2+k)}.
 \tag{QEC15}
\]
Indeed the positive part in the exponent is at most a constant times
\(\sqrt{1+k}+(1+k)^{1/4}+\log(1+k)\), while the negative term is
\(-\tfrac14k\log(1+k)\).

The conditioned estimate makes adaptive selection legitimate.
For each terminal parity history its tested vertex set D is known,
so a union bound followed by averaging gives
\[
 \boxed{\quad
 P^{xy}\left(\max_{v\in D(\mathfrak p)}d_v\ge k,\
                         |D(\mathfrak p)|\le m\right)
                       \le m\,\mathcal T(k).
 \quad}
 \tag{QEC16}
\]
Using an unconditional one-vertex moment bound at an adaptively
selected vertex would not justify QEC16. The history-uniform conditional
bound is the additional input proved here.

## 4. An actual averaged arm bound after count compression

Let \(\pi_{H,0}\) denote the ordinary sourceless amplitude law on H.
Conditional on its current n, its site amplitudes have the independent
densities \(r^{d_v(n)}\rho_g^+(dr)/M_{d_v(n)}\). QEC4 therefore gives
the residual-current density
\[
 R_{\mathfrak p}(n)=
 \frac{E_{\pi_{H,0}}[W_{\mathfrak p}(r)\mid n]}
      {\pi_{H,0}(W_{\mathfrak p})},\qquad
 \|R_{\mathfrak p}\|_2
 \le \frac{\pi_{H,0}(W_{\mathfrak p}^2)^{1/2}}
           {\pi_{H,0}(W_{\mathfrak p})}.
 \tag{QEC17}
\]
The second inequality is conditional Jensen. Both expectations are
under the actual deleted-graph reference.

The cost can be bounded using only \(|D|\), not the hidden count
magnitudes. Put \(q=|O|\) and \(b_v^0=(A_v+o_v)/2\), so
\(0\le b_v^0\le3\). Since \(\sinh j\ge j\) and \(\cosh j\ge1\),
amplitude monotonicity under adding positive couplings gives
\[
 \pi_{H,0}(W_{\mathfrak p})
 \ge\beta^q\left\langle\prod_v r_v^{2b_v^0}\right\rangle_{H,0}
 \ge\beta^q\prod_vM_{2b_v^0}
 \ge a_0^{|D|},
 \quad
 a_0=\min(1,\beta^3)\min(1,M_2,M_4,M_6)>0.
 \tag{QEC18}
\]
Here \(q\le3|D|\). The lower bound also pays vertices that were
tested only on even edges.

On the other hand, \(\cosh j,\sinh j\le e^j\) and the maximum degree
is six. Since x,y are distinct members of D,
\[
 W_{\mathfrak p}(r)^2
 \le r_x^2r_y^2 e^{2\beta\sum_{e\in F}r_{e^-}r_{e^+}}
 \le e^{(6\beta+1)\sum_{v\in D}r_v^2}.
 \tag{QEC19}
\]
Let S be the unmodified second-moment bound in QCP7/PB17, and set
\[
 u=6\beta+1,\qquad
 K_{\rm par}=
       \tfrac12\left(Su+\frac{u^2}{4g}\right)-\log a_0.
 \tag{QEC20}
\]
PB's local quadratic-pressure estimate in the unmodified law and
QEC17--QEC19 prove
\[
 \boxed{\|R_{\mathfrak p}\|_2\le e^{K_{\rm par}|D|}.}
 \tag{QEC21}
\]
All constants are finite at the actual fixed critical model.

Write
\[
 \alpha_n(R)=\nu_{\rm FK}^{\rm crit}(B_n\leftrightarrow B_R^c),
           \qquad \alpha_n(R)\longrightarrow0
                     \text{ for fixed }n.
 \tag{QEC22}
\]
Let \(\mathcal A_{n,R}^H\) be the event of a positive-current path
from \(B_n\) to \(B_R^c\) using only untested edges of H. Cauchy--Schwarz,
the QCP current/FK coupling, and PB's annealed edge-deletion comparison
give the actual count-averaged estimate
\[
 \boxed{
 P^{xy}(\mathcal A_{n,R}^H\mid\mathfrak p)
 \le\min\{1,e^{K_{\rm par}|D|}
                         \sqrt{\alpha_n(R)}\}.}
 \tag{QEC23}
\]
The left side is exactly the conditional average over all PB
complete-count residuals compatible with the parity history. Thus
rare large-count histories have already been integrated out in this
bound. No bound on their counts, no replacement by minimal counts,
and no assumption about residual mixing appears.

After averaging the remaining parity history, for every integer m,
\[
 P^{xy}(\mathcal A_{n,R}^{E\setminus F})
 \le P^{xy}(|D|>m)+
                         e^{K_{\rm par}m}\sqrt{\alpha_n(R)}.
 \tag{QEC24}
\]
Equation QEC23 is the paid improvement over PB's degree-dependent
insertion cost. QEC24 records its limitation: a long connecting trail
still has many tested vertices. Uniform degree moments do not by
themselves make that geometric cost small.

## 5. Whole FK source-cluster revelation: the residual current is suppressed

### 5.1 The joint law, including current data

Use the actual source-current coupling of QCP22/PB10. Let r be the
amplitudes, n the physical current with sources x,y, and let
\(\omega\) be its independently sprinkled FK configuration.
Its amplitude/bond marginal is
\[
 \nu^{xy}(dr,d\omega)=
 \frac{r_xr_y\mathbf1_{\{x\leftrightarrow y\}}}{G(x,y)}
                         \nu_{\rm FK}^{\rm crit}(dr,d\omega).
 \tag{QEC25}
\]
All FK clusters are finite almost surely under this law, as already
paid in PB. Let \(C=C_\omega(x)=C_\omega(y)\).

The extension of SN's conditional law to current data is explicit.
At a fixed amplitude, the joint edge factor for n and omega is
\[
 \begin{array}{c|c}
  \omega_e=0 & e^{-j_e}\mathbf1_{\{n_e=0\}}\\
  \omega_e=1,\ n_e=0 & 1-e^{-j_e}\\
  \omega_e=1,\ n_e\ge1 & j_e^{n_e}/n_e!
 \end{array}
 \tag{QEC26}
\]
It is multiplied by \(\prod_v\rho_g^+(dr_v)\), by \(r_xr_y\),
and by the parity constraint \(\partial n=\{x,y\}\). This follows
directly from the sprinkling probability \(1-e^{-j_e}\).
The ordinary current weights on edges with positive count are
unchanged after summing the independent sprinkle.

Reveal the entire C, all its internal bonds and amplitudes, and the
current counts on its internal edges. All edges from C to its
complement are closed in omega and have zero current. The endpoint
factor \(r_xr_y\) and the revealed current factors are now constants.
On \(U=\mathbb Z^3\setminus C\), the remaining parity is empty, and
the boundary factors in QEC26 are
\[
 e^{-\sum_{v\in U}h_v r_v},\qquad
 h_v=\beta\sum_{\substack{u\in C\\u\sim v}}r_u\ge0.
 \tag{QEC27}
\]
Consequently the conditional **joint amplitude/current/FK law** on U
is exactly the sourceless coupling with single-site radial penalties
\(e^{-h_v|\varphi_v|}\). Its amplitude/bond marginal is SN's
\(\mathbb Q_{U,h}\). This is not just a statement about bonds after
discarding the currents. Counts in the revealed source cluster have
been included in the conditioning and do not change this exterior law.

The calculation is first finite volume. The finite cluster property,
the fixed-source coupling limit, and the same local integrability used
by SN/PB pass it to the actual infinite law. One may first restrict to
clusters in a fixed box and bounded revealed amplitudes, then remove
the restrictions. No infinite source cluster or incipient-cluster law
is being assumed.

### 5.2 A residual arm bound with no insertion cost

Let \(\mathcal G_C\) be the revealed cluster information just described,
and let \(\mathcal A_{n,R}^{U}\) use only current edges with both
endpoints in U. The current is contained in its FK field. SN's
radial-penalty suppression and domain comparison therefore give
\[
 \boxed{
 P^{xy}(\mathcal A_{n,R}^{U}\mid\mathcal G_C)
                       \le\alpha_n(R)\quad\text{almost surely},\qquad
 P^{xy}(\mathcal A_{n,R}^{U})\le\alpha_n(R).}
 \tag{QEC28}
\]
The bound is uniform in x,y, the size and shape of C, its revealed
amplitudes, and its current counts. It is an actual averaged arm
estimate for the sourced current outside its FK source cluster.

This residual differs from QEC23's remaining graph. Removing a whole
FK cluster can remove current components disconnected from the raw
source backbone but connected to it through sprinkling edges.
Equation QEC28 controls the complement that was actually retained; it
does not silently restore those removed components.

## 6. Uniform local recovery behind a remote suppressed boundary

The penalized complement gives more than a connectivity bound.

**Proposition.** Fix a finite edge set F near the origin. For a free
domain U containing \(B_R\), and radial penalties \(h\ge0\) with
\(h=0\) on \(B_R\), let \(\mathsf P^0_{U,h}\) be its sourceless
current. Then
\[
 \varepsilon_F(R):=
 \sup_{\substack{U\supseteq B_R,\ h\ge0\\h|_{B_R}=0}}
 \left\|\mathsf P^0_{U,h}|_F-
                    \mathsf P^0_{\rm crit}|_F\right\|_{\rm TV}
                        \longrightarrow0.
 \tag{QEC29}
\]
Infinite domains here mean their free limits. In particular the
finite-cluster complements in QEC27 are included. There is no bound
on the magnitude of the exterior penalties.

*Proof.* For a nonnegative integer multiplicity map A of even total
degree supported inside a fixed inner box, condition on amplitudes.
The function
\[
 r^A\langle\sigma_{\partial A}\rangle_{U,r}
\]
is nonnegative and increasing in every amplitude, by Ising GKS.
SN's amplitude association makes nonnegative radial penalties
decrease its expectation. Domain enlargement gives an upper bound by
the unmodified critical moment. For the lower bound, compare the
amplitude marginal on \(B_R\) with its free law. The ratio of Ising
partition functions \(Z_U^{\rm I}/Z_{B_R}^{\rm I}\) is increasing
in the inside amplitudes exactly as in SN13--SN14. Integrating it
against any positive exterior weights, including \(e^{-h\cdot r}\),
preserves increasingness. Inside penalties are absent. Conditional
Ising GKS then gives
\[
 \langle\varphi_A\rangle_{B_R,0}
 \le\langle\varphi_A\rangle_{U,h}
 \le\langle\varphi_A\rangle_{\rm crit}.
 \tag{QEC30}
\]
Odd-total-degree moments vanish by spin-flip symmetry. At criticality
the two outer moments converge to one another for every fixed A,
by the QCP unique free-state limit and its moment envelopes.

Local exponential moments of squared amplitudes are bounded uniformly
by the unpenalized critical ones, using the same increasing-function
comparison. Thus all local spin laws are tight, their local monomials
are uniformly integrable, and their moment problem is determinate.
Every subsequential local spin limit as \(R\to\infty\) has the critical
moments by QEC30, and hence is the critical local spin law. This proves
uniform local weak convergence over the indicated U,h.

For fixed local counts k on F, edge removal gives
\[
 \mathsf P^0_{U,h}(n_F=k)=
 \left(\prod_{e\in F}\frac{\beta^{k_e}}{k_e!}\right)
 \left\langle
 e^{-\beta\sum_{e\in F}\varphi_{e^-}\varphi_{e^+}}
                        \varphi_{d_F(k)}\right\rangle_{U,h}.
 \tag{QEC31}
\]
The integrand is a local polynomial times an exponential bounded by
an exponential of a finite sum of squared amplitudes. The preceding
moment envelopes give uniform integrability of a power greater than
one. Uniform local weak convergence therefore proves uniform
convergence of every displayed count probability. Finally
\(\mathsf E^0_{U,h}n_e=\beta\langle\varphi_{e^-}\varphi_{e^+}\rangle_{U,h}
\le\beta S\) gives a uniform tail on the countable local count space.
Truncate that space to finitely many assignments and conclude total
variation convergence. This proves QEC29. \(\square\)

Apply the proposition to QEC27. If \(C\cap B_{R+1}=\varnothing\), then
U contains \(B_R\) and the boundary penalty vanishes there. Thus for
any event E depending on the current in the fixed local edge set F,
and any \(\mathcal G_C\)-measurable random variable Z with \(|Z|\le1\),
\[
 \boxed{
 \left|
 E^{xy}\!\left[
   (\mathbf1_E-\mathsf P^0_{\rm crit}(E))Z\,
              \mathbf1_{\{C\cap B_{R+1}=\varnothing\}}\right]\right|
 \le\varepsilon_F(R)\,
           E^{xy}\!\left[|Z|\mathbf1_{\{C\cap B_{R+1}=\varnothing\}}\right].
 }
 \tag{QEC32}
\]
This is a uniform conditional and averaged decoupling theorem on
the actual avoidance event. It has no exponential path cost and does
not condition on an invented typical-amplitude event.

## 7. The precise remaining obstacle

For sources outside \(B_{R+1}\), QEC32 with \(Z=1\) implies
\[
 \left|\mathsf P^{xy}(E)-\mathsf P^0_{\rm crit}(E)\right|
 \le\varepsilon_F(R)+
                   \nu^{xy}(C\cap B_{R+1}\ne\varnothing).
 \tag{QEC33}
\]
The last term is a source-normalized FK cluster intrusion probability,
not a local degree tail. The elementary estimate from QEC25 and
Cauchy--Schwarz still contains the denominator \(G(x,y)\). For
example, if \(x\notin B_M\) and \(m<M\), QCP's fourth-moment bound gives
\[
 \nu^{xy}(C\cap B_m\ne\varnothing)
 \le \frac{\sqrt{\langle\varphi_x^2\varphi_y^2\rangle}}
                 {G(x,y)}\sqrt{\alpha_m(M)}
 \le \frac{\sqrt3\,S}{G(x,y)}\sqrt{\alpha_m(M)}.
 \tag{QEC34}
\]
This is a valid estimate at the displayed finite geometry, but it is
not uniform when the remote endpoint makes
\(G(x,y)\) small. Neither AQS's degree moments nor QEC13 cancels that
normalization. No three-point FK factorization is assumed.

The two compressions therefore locate what has and has not been
paid. Parity conditioning integrates the unbounded moment increments
exactly and gives controlled distortion and strong adaptive count
tails; the length and geometry of the revealed path still cost
something. Whole FK-cluster revelation pays the complement uniformly
and yields local recovery and decoupling; the source cluster's
intrusion into the tested region is still unpaid in the endpoint-uniform
regime required by the current argument.

The actual three-dimensional quartic local-IIC uniqueness and
separated-end mixing statements of QCP32 remain open. The results
here neither repeat PB's high-count counterexample nor infer mixing
from suppression of a different residual.

## 8. Frozen references

[QCP]: https://github.com/TheorySwampland/ising-model-cache/blob/534333a2609094e7afb9df3a50a9d7817a4a6dd9/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-current-projection.md
[PB]: https://github.com/TheorySwampland/ising-model-cache/blob/534333a2609094e7afb9df3a50a9d7817a4a6dd9/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-path-bias-control.md
[SN]: https://github.com/TheorySwampland/ising-model-cache/blob/534333a2609094e7afb9df3a50a9d7817a4a6dd9/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/six-neighbor-projection.md
[AQS]: https://github.com/TheorySwampland/ising-model-cache/blob/534333a2609094e7afb9df3a50a9d7817a4a6dd9/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/augmented-quartic-splitting.md
