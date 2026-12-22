# Independent plus pins approximate the actual magnetic field

Date: 2026-10-29 (UTC). Continuation from main
25ae21286e9a5065ea943f6226ae63ccbe300daf; concurrent publications through
15b515e7baef229dc48c925aa722bb5cb84227ca were observed. The complete
unit ENTRY was reread. These are exploratory author derivations, without
a literature-priority or independent-review claim.

**Concurrent overlap identified before publication.** Session 3 published
[pin-poissonization.md at 15b515e7][PP] while this batch was being
prepared. Its complete proof was read. It controls the relative entropy
of the entire actual record and gives the stronger full-spin
total-variation approximation using independent probabilities
\(1-e^{-tw_i}\). It also gives a scalar conditional distribution flow
uniformly on compact time intervals. Section 7 below transfers that
record result to the probabilities \(\tanh(tw_i)\) used here. Thus the
independent-pin realization is a shared concurrent result, not a new
unpaid frontier. This note retains its direct ordered-coupling error
for every finite positive observation, its quantitative unbounded
field-norm and moment bounds, the full-field conditional flow below,
and the exterior pressure normalization. Its own coupling proof does
not assume the concurrent entropy theorem.

## 1. Result and the law being approximated

The exact positive-source record law in session 3 [PE25--PE28][PE] is
correlated: each record is weighted by its actual all-plus probability.
This note pays the error in replacing that law by a particular independent
pin set. The underlying conditional spin laws remain the original ones.

Let \(\mu\) be a finite zero-field ferromagnetic pair-Ising measure,
\[
 X=\sum_{i\in S}w_i\sigma_i,\quad w_i>0,\qquad
 v=\operatorname{Var}_\mu X,\quad
 c_i=\operatorname{Cov}_\mu(X,\sigma_i),\quad M=\max_{i\in S}c_i,
 \qquad
 \mu_t=\frac{e^{tX}}{\mu e^{tX}}\mu,\quad t\ge0.
 \tag{IP1}
\]
For \(A\subset S\), write \(\mu_A=\mu(\,\cdot\mid\sigma_A=+)\).
Choose independently
\[
 A\sim\nu_t=\bigotimes_{i\in S}\operatorname{Bernoulli}(q_i(t)),
 \qquad q_i(t)=\tanh(tw_i),
 \qquad \widehat\mu_t=\mathbb E_{\nu_t}\mu_A.
 \tag{IP2}
\]
The mixture \(\widehat\mu_t\) is usually not the exact tilted measure.
There is, however, a coupling of its spins and the actual tilted spins
with \(\sigma^-\le\sigma^+\) coordinatewise. For every nonnegative linear
observation \(F=\sum_x f_x\sigma_x\), put
\(c_i^F=\operatorname{Cov}_\mu(F,\sigma_i)\). The coupling satisfies
\[
 \boxed{
 0\le\mu_tF-\widehat\mu_tF
 \le\frac12\sum_{i\in S}p_i c_i^F\,[m_i(t)-q_i]
 \le t^2\sum_{i\in S}w_i c_i^F c_i ,
 \quad
 p_i=1-e^{-2tw_i},\quad m_i(t)=\mu_t\sigma_i.}
 \tag{IP3}
\]
Thus for the scalar source itself,
\[
 \boxed{
 W_1\bigl(\mathcal L_{\mu_t}X,\mathcal L_{\widehat\mu_t}X\bigr)
 =\mu_tX-\widehat\mu_tX\le t^2 Mv.}
 \tag{IP4}
\]
These finite statements hold for every \(t\ge0\), without \(tM<1\).
Their usefulness still depends on the displayed error being small.

For the variance-normalized critical field, the error in a fixed negative
Hermite norm is \(O(t^2\sqrt{\chi_R/R^3})\). In particular it vanishes at
every bounded normalized source time. Product-measure concentration also
makes a typical independent pin record reproduce the actual tilted
field law, in bounded-Lipschitz distance in probability. This gives a
random spatial pin experiment for the original magnetic response.
It does not prove that the fixed-time response has a positive variance
deficit.

## 2. Exact domination and its cost

Set \(a(A)=\mu(\sigma_A=+)\) and \(W=\sum_iw_i\). The exact record law is
\[
 \pi_t(A)=
 \frac{\prod_{i\in A}p_i\prod_{i\notin A}(1-p_i)\,a(A)}
 {e^{-tW}\mu e^{tX}}.
 \tag{IP5}
\]
Its conditional spin law is \(\mu_A\); its spin marginal is \(\mu_t\).
Given the tilted spin configuration, a plus spin \(i\) is recorded with
probability \(p_i\), independently of the other sites, and a minus spin
is never recorded. Consequently
\[
 \pi_t(i\in A)=\frac{p_i}{2}(1+m_i(t)).
 \tag{IP6}
\]
These are the exact original-source identities of [PE]. As already
derived in [pin-selection, PS10][PS], for a record \(A\) not containing
\(i\),
\[
 \pi_t(i\in A_{\rm full}\mid A_{\rm full}\setminus\{i\}=A)
 =\frac{p_i(1+m_i^A)}{2-p_i+p_i m_i^A}
 \ge\frac{p_i}{2-p_i}=\tanh(tw_i)=q_i ,
 \qquad m_i^A=\mu_A\sigma_i\ge0.
 \tag{IP7}
\]
This implies \(\nu_t\preceq\pi_t\). For example, couple the finite
single-coordinate heatbath chains with common update sites and uniforms.
The product-chain refresh probability is always \(q_i\), while every
conditional probability of the other chain is at least \(q_i\).
The order is preserved and a subsequential stationary coupling gives
the two required marginals. At \(t=0\) both record sets are empty.

Choose such a coupling \(A^-\subset A^+\). Ferromagnetic conditioning
gives \(\mu_{A^-}\preceq\mu_{A^+}\), so couple the spin configurations in
the same order. In particular
\[
 \mu\preceq\widehat\mu_t\preceq\mu_t.
 \tag{IP8}
\]
For a positive linear observation, the exact one-pin increment and GHS
give
\[
 0\le\mu_{A\cup\{i\}}F-\mu_AF
 =\frac{\operatorname{Cov}_{\mu_A}(F,\sigma_i)}{1+m_i^A}
 \le c_i^F .
 \tag{IP9}
\]
Telescoping over \(A^+\setminus A^-\), then averaging the ordered
coupling, bounds the mean difference by
\(\sum_i c_i^F[\pi_t(i\in A)-q_i]\).
Since \(q_i=p_i(1+q_i)/2\), the exact marginal excess is
\[
 \pi_t(i\in A)-q_i=\frac{p_i}{2}[m_i(t)-q_i]\ge0.
 \tag{IP10}
\]
GHS on the positive field path gives \(m_i(t)\le t c_i\);
also \(p_i/2\le tw_i\). This proves IP3.

The same ordered record coupling has the finite Hamming-cost bound
\[
 \mathbb E|A^+\setminus A^-|
 =\sum_i[\pi_t(i\in A)-q_i]\le t^2\sum_iw_ic_i=t^2v.
 \tag{IP10a}
\]
For a unit-variance source at bounded time, only a bounded expected
number of additional pins separates the two record sets. Each pin's
macroscopic observation cost is controlled by IP9; the record-set
distance itself is not asserted to vanish.

One can retain the absence of a self-interaction error:
\[
 m_i(t)-q_i
 \le t\sum_{j\ne i}w_jG(i,j)=t(c_i-w_i).
 \tag{IP11}
\]
Indeed start with only field \(tw_i\) at site \(i\), whose exact
magnetization is \(q_i\), and turn on the remaining nonnegative fields.
Each derivative is a positive-field covariance bounded by \(G(i,j)\).
Thus \(c_i\) in the last sum in IP3 can be replaced by \(c_i-w_i\).
For independent spins the two record laws and the two spin laws coincide.

Under an ordered scalar coupling the expected distance is the difference
of the means, and every coupling has at least this cost. This proves
the equality in IP4, followed by
\(\sum_iw_ic_i=v\). Two other useful versions are
\[
 \mu_tF-\widehat\mu_tF
 \le t^2M\,\operatorname{Cov}_\mu(F,X),\qquad
 \mu_tX-\widehat\mu_tX\le tM\,\mu_tX .
 \tag{IP12}
\]
For the second, keep \(m_i(t)\) in IP10, discard the nonnegative
\(q_i\), and use \(c_i\le M\).

For an arbitrary signed linear observation \(Y_g=\sum_xg_x\sigma_x\),
the same spin coupling gives
\[
 \mathbb E|Y_g(\sigma^+)-Y_g(\sigma^-)|
 \le\sum_{i\in S}c_i^{|g|}[\pi_t(i\in A)-q_i].
 \tag{IP13}
\]
The absolute value is controlled by the positive coefficient envelope
on the same configuration difference. This coupling estimate alone
does not control microscopic total variation. The concurrent theorem
adopted in Section 7 supplies that additional comparison in its stated
window.

## 3. Product-record concentration

Let \(H:\mathbb R\to\mathbb R\) be \(L\)-Lipschitz, and put
\(b_H(A)=\mu_AH(X)\). Coupling \(\mu_A,\mu_{A+i}\) in order and using
IP9 gives
\[
 |b_H(A+i)-b_H(A)|\le Lc_i.
 \tag{IP14}
\]
Tensorization of variance for the independent Bernoulli coordinates
therefore yields the exact bounded-difference estimate
\[
 \boxed{
 \operatorname{Var}_{\nu_t}b_H
 \le L^2\sum_iq_i(1-q_i)c_i^2
 \le L^2t\sum_iw_ic_i^2
 \le L^2tMv.}
 \tag{IP15}
\]
The tensorization follows by iterating conditional variance; for one
Bernoulli coordinate its conditional variance is
\(q_i(1-q_i)[b_H(A+i)-b_H(A)]^2\).
Combining its mean with IP4 gives
\[
 \left|\mathbb E_{\nu_t}b_H-\mu_tH(X)\right|\le Lt^2Mv,
 \qquad
 \mathbb P_{\nu_t}\!\left(
 |b_H-\mu_tH(X)|>\varepsilon+Lt^2Mv\right)
 \le\frac{L^2tMv}{\varepsilon^2}.
 \tag{IP16}
\]
This concentration is under the independent record law, not the
reweighted \(\pi_t\). Session 3's posterior-martingale selection theorem
controls the latter over a larger time range; IP15 does not replace
that theorem.

## 4. Original critical field and a common Hilbert norm

Now let \(\mu\) be the specified infinite-volume critical free state
on \(\mathbb Z^3\). Fix a nonzero nonnegative compact smooth \(f\), and
write
\[
 V_R(f)=\operatorname{Var}_\mu\sum_x f(x/R)\sigma_x,\quad
 b_R=V_R(f)^{-1/2},\quad
 \Psi_R(g)=b_R\sum_xg(x/R)\sigma_x,\quad X_R=\Psi_R(f),
 \quad
 \rho_R=\sqrt{\chi_R/R^3}.
 \tag{IP17}
\]
The original susceptibility is
\(\chi_R=\sum_{|x|_\infty\le R}G(0,x)\).
The adopted lattice estimates give
\[
 V_R(f)\asymp_f R^3\chi_R,\qquad
 \chi_R\le CR^2,\qquad
 \rho_R\le CR^{-1/2}\longrightarrow0.
 \tag{IP18}
\]
For \(s>3\), put \(e_s(u)=(1+|u|_\infty)^{-s}\) and
\(Q_s(g)=\sup_u|g(u)|/e_s(u)\).
The translated block estimate and sliding susceptibility comparison
used in [spatial-pressure-response][SP] imply
\[
 \sup_i\operatorname{Cov}_\mu(\Psi_R(e_s),\sigma_i)
 \le C_{f,s}b_R\chi_R\le C_{f,s}\rho_R,\qquad
 \operatorname{Var}_\mu\Psi_R(e_s)\le C_{f,s}.
 \tag{IP19}
\]
Here is the needed extension to this envelope. Bound \(e_s(x/R)\)
by a positive sum of centered box indicators of radii \(2^kR\), with
coefficients \(C_s2^{-sk}\). The all-location row bound for each box
is at most \(C\chi_{2^kR}\le C2^{2k}\chi_R\). Summing gives the first
inequality. Summing its row bound once more against the envelope,
whose total mass is \(O_s(R^3)\), gives the second.
This uses an \(\ell^1\) lattice envelope at every fixed \(R\);
it does not change the original state or impose an outer boundary.

Choose a real Hermite basis \((h_\alpha)\) of \(L^2(\mathbb R^3)\)
and an integer \(k\) large enough that
\[
 \sum_\alpha(1+|\alpha|)^{-k+1}Q_s(h_\alpha)^2<\infty .
 \tag{IP20}
\]
Such a \(k\) exists because each fixed weighted Schwartz seminorm of
Hermite functions grows at most polynomially, as in the adopted
[field interface][FI]. Define a fixed negative Hermite space
\[
 \|T\|_{\mathcal H}^2
 =\sum_\alpha(1+|\alpha|)^{-k}|T(h_\alpha)|^2.
 \tag{IP21}
\]
The stronger norm \(\mathcal H'\) uses exponent \(-k+1\);
its embedding into \(\mathcal H\) is compact.

In the ordered spin coupling put
\[
 D_R=b_R\sum_x e_s(x/R)(\sigma_x^+-\sigma_x^-)\ge0.
 \tag{IP22}
\]
Then pointwise
\[
 |\Psi_R^+(g)-\Psi_R^-(g)|\le Q_s(g)D_R,\qquad
 \|\Psi_R^+-\Psi_R^-\|_{\mathcal H}\le C_{s,k}D_R.
 \tag{IP23}
\]
Apply IP3 with observation \(\Psi_R(e_s)\), source \(X_R\), and
\(\sum_iw_ic_i=\operatorname{Var}X_R=1\). IP19 gives
\[
 \mathbb ED_R
 \le t^2\sum_iw_i c_i^{e_s}c_i
 \le C_{f,s}t^2\rho_R .
 \]
Consequently
\[
 \boxed{
 W_{1,\mathcal H}
 \bigl(\mathcal L_{\widehat\mu_{R,t}}\Psi_R,
       \mathcal L_{\mu_{R,t}}\Psi_R\bigr)
 \le C_{f,s,k}t^2\rho_R\le C_{f,s,k}t^2R^{-1/2}.}
 \tag{IP24}
\]
The independent parameters are exactly
\(q_x=\tanh(t b_R f(x/R))\).
For a growing \(t_R\), IP24 still implies a vanishing Wasserstein
distance whenever \(t_R^2\rho_R\to0\); uniform tightness at that
growing time is a separate issue.

### 4.1 Tails and moments at bounded source times

For \(0\le t\le T<\infty\), both spin laws in IP24 have uniform
two-sided Gaussian tail bounds for each fixed positive envelope
observation. For example, with \(Y_R=\Psi_R(e_s)\) and \(\lambda\ge0\),
\[
 \mathbb E_{\mu_{R,t}}e^{\lambda Y_R}
 =\frac{\mu e^{tX_R+\lambda Y_R}}{\mu e^{tX_R}}
 \le\exp\{C_f(t^2+\lambda^2)\}.
 \tag{IP25}
\]
The denominator is at least one. The numerator bound is the zero-field
positive-source GHS exponential bound and IP18--IP19.
For negative exponentials, stochastic domination by the zero-field
law in IP8 gives the same bound. Positive exponentials of the mixture
are bounded by those of \(\mu_{R,t}\). Splitting any signed \(g\) into
positive and negative parts gives the corresponding uniform moment
bounds with constants times \(Q_s(g)\). These arguments extend to
the summable envelopes by truncation.

In particular \(D_R\le |Y_R^+|+|Y_R^-|\) has a uniform Gaussian
tail at bounded \(t\). If
\(\delta_R=C_{f,s,T}\rho_R\le1\), truncating this tail at a constant
times \(\sqrt{\log(e/\delta_R)}\) yields, for \(1\le p<\infty\),
\[
 W_{p,\mathcal H}
 \bigl(\mathcal L_{\widehat\mu_{R,t}}\Psi_R,
       \mathcal L_{\mu_{R,t}}\Psi_R\bigr)
 \le C_{p,f,s,k,T}
 \delta_R^{1/p}
 [\log(e/\delta_R)]^{(p-1)/(2p)} .
 \tag{IP26}
\]
Indeed the part with \(D_R\le A\) has \(p\)-th moment at most
\(A^{p-1}\mathbb ED_R\), and its Gaussian tail above \(A\) is
made at most \(C\delta_R\).

Every fixed mixed Schwartz moment of the two field laws therefore
has the same subsequential limits. For the scalar source one has
the sharper directly truncated second-moment comparison
\[
 \left|\operatorname{Var}_{\widehat\mu_{R,t}}X_R
        -\operatorname{Var}_{\mu_{R,t}}X_R\right|
 \le C_{f,T}\rho_R\sqrt{\log(e/\rho_R)}.
 \tag{IP27}
\]
To see the rate, write the difference of the squares as
\((X_R^+-X_R^-)(X_R^++X_R^-)\). On
\(|X_R^+|+|X_R^-|\le A\), its expectation is at most
\(A\,\mathbb E(X_R^+-X_R^-)\). Above \(A\), the absolute product is
bounded by \((|X_R^+|+|X_R^-|)^2\), with a uniform Gaussian tail.
The means are uniformly bounded and differ by \(O_T(\rho_R)\).
Choose \(A\) as above. There is no fourth-defect premise in this step.

### 4.2 Typical independent records reproduce the field law

For a 1-Lipschitz function \(H\) on \(\mathcal H\), the one-pin
coupling and IP23 imply
\[
 |\mu_{A+i}H(\Psi_R)-\mu_AH(\Psi_R)|
 \le C_{s,k}c_i^{e_s}.
 \]
Thus product tensorization, \(q_i\le tw_i\), and IP19 give
\[
 \boxed{
 \operatorname{Var}_{\nu_{R,t}}
   \bigl(\mu_AH(\Psi_R)\bigr)
 \le C_{f,s,k}t\rho_R .}
 \tag{IP28}
\]
Here
\(\sum_iw_i c_i^{e_s}
 =\operatorname{Cov}_\mu(X_R,\Psi_R(e_s))\le C_{f,s}\).
The mean differs from \(\mu_{R,t}H(\Psi_R)\) by at most the IP24 error.

For each bounded sequence \(t_R\), this gives
\[
 d_{\rm BL,\mathcal H}\!
 \left(\mathcal L_{\mu_A}\Psi_R,
       \mathcal L_{\mu_{R,t_R}}\Psi_R\right)
 \xrightarrow[\ A\sim\nu_{R,t_R}\ ]{\mathbb P}0.
 \tag{IP29}
\]
For completeness, the fixed-moment estimates following IP25 and
IP20 give uniform second moments in \(\mathcal H'\), for the tilted
law and the averaged conditional law. Compact embedding gives common
compact sets in \(\mathcal H\) carrying all but arbitrarily small
averaged mass. Markov's inequality supplies the same tightness in
probability for the conditional laws. On one such compact set, the
bounded 1-Lipschitz functions have a finite uniform approximation net.
Apply IP28 and its mean estimate to that finite net, then let the
tail mass and approximation error tend to zero. This proves IP29
without assuming that either varying deterministic field law already
has a full-sequence limit. Truncation with the same averaged moment
bounds also transfers any fixed finite collection of conditional
mixed moments in probability.

### 4.3 A common independent process and the full field flow

The preceding convergence can be strengthened to the whole compact
time interval in \(W_{1,\mathcal H}\). Take independent uniform
\(U_i\) and retain
\[
 A_t=\{i:U_i\le\tanh(tw_{R,i})\},\qquad 0\le t\le T.
 \]
Each marginal is the product law used above and the sets grow in
inclusion. Then
\[
 \boxed{
 \sup_{0\le t\le T}
 W_{1,\mathcal H}
 \left(\mathcal L_{\mu_{A_t}}\Psi_R,
       \mathcal L_{\mu_{R,t}}\Psi_R\right)
 \xrightarrow{\mathbb P}0.}
 \tag{IP29a}
\]
The concurrent [PP30--PP31][PP] already proves the analogous scalar
statement for its constant-rate independent birth process. Here the
positive envelope controls the entire field norm.

First fix a time. IP29 and the uniform averaged second moments in
\(\mathcal H'\) upgrade bounded-Lipschitz convergence to \(W_1\)
in probability: truncate the norm at a large value, and use
\(E_{\nu}\mu_A[\|T\|_{\mathcal H}\mathbf1_{\{\|T\|_{\mathcal H}>K\}}]
\le C_T/K\) and Markov's inequality for the conditional tails.
The tilted law has the same uniform tail estimate.

For temporal interpolation, keep \(Y_R=\Psi_R(e_s)\). The independent
record means \(\mu_{A_t}Y_R\) have variance at most \(C_T\rho_R\)
and differ in average from \(\mu_{R,t}Y_R\) by at most \(C_T\rho_R\),
by the same one-pin tensorization and IP3. Actual GHS gives
\[
 0\le\mu_{R,t}Y_R-\mu_{R,s}Y_R
 \le (t-s)\operatorname{Cov}_\mu(Y_R,X_R)\le C_f(t-s).
 \]
On a fixed finite time grid both the \(W_1\) errors and the envelope
mean errors tend to zero in probability. For \(A_s\subset A_t\),
an ordered spin coupling bounds their conditional field \(W_1\)
distance by \(C[\mu_{A_t}Y_R-\mu_{A_s}Y_R]\), using IP23.
The identical bound for the two actual tilted laws is at most
\(C(t-s)\). A grid interval of width \(\delta\) therefore has error
at most its endpoint errors plus \(C\delta\). Send \(R\) to infinity
at a fixed grid and then \(\delta\) to zero. This proves IP29a without
coupling the distinct-terminal posterior bridges into a fictitious
Markov evolution of \(\pi_t\).

## 5. Ordinary Gaussian regression pays a vanishing fraction

This section uses the fully read Phase-1 [Schur pinning theorem][SCH],
equations (7)--(11). For every finite pin set \(A\), with \(G_A\) the
original zero-field spin covariance on \(A\), it gives
\[
 0\le L_A:=c_A^{\mathsf T}G_A^{-1}c_A
 \le v-\operatorname{Var}_{\mu_A}X,\qquad
 \mathcal S_A:=v-\operatorname{Var}_{\mu_A}X-L_A\ge0.
 \tag{IP30}
\]
For the empty set use zero. This is a covariance comparator, not an
assertion that the conditional Ising measure is Gaussian.

On the actual nearest-neighbor cubic lattice there is a uniform
lower bound
\[
 G_A\succeq c_\beta I_A,\qquad
 c_\beta=\tfrac12\operatorname{sech}^2(6\beta_c)>0.
 \tag{IP31}
\]
To prove it, take any coefficients supported on \(A\), and choose the
parity class \(T\subset A\) containing at least half their squared
mass. Condition on all other spins. The finitely many spins in \(T\)
are independent because no nearest-neighbor edge joins them; their
conditional fields lie in \([-6\beta_c,6\beta_c]\). Total variance
is therefore at least
\(\operatorname{sech}^2(6\beta_c)\sum_{i\in T}a_i^2\).
This uses a finite-set DLR conditional, not conditioning an infinite
parity class.

Consequently the independent record law satisfies
\[
 \mathbb E_{\nu_t}L_A
 \le c_\beta^{-1}\sum_iq_i c_i^2
 \le c_\beta^{-1}tMv,\qquad
 \operatorname{Var}_{\nu_t}(\mu_AX)\le tMv.
 \tag{IP32}
\]
For \(X=X_R\), \(v=1\), \(0\le t\le T\), total variance for the
mixture, IP27 and IP32 imply
\[
 \boxed{
 \mathbb E_{\nu_{R,t}}\mathcal S_A
 =1-\operatorname{Var}_{\mu_{R,t}}X_R
   +O_{f,T}\!\left(\rho_R\sqrt{\log(e/\rho_R)}\right).}
 \tag{IP33}
\]
Explicitly,
\(\mathbb E\mathcal S_A
 =1-\operatorname{Var}_{\widehat\mu}X_R
   +\operatorname{Var}_{\nu}(\mu_AX_R)-\mathbb EL_A\).
Thus any fixed-time variance loss is measured, up to a paid error,
by an actual independent-pin nonlinear Schur slack. The Gaussian
regression energy and record-mean fluctuations both vanish.

The inherited theorem already supplies dilute, larger-budget pin sets
with an order-one variance loss; those are not new here. Neither that
theorem nor IP33 gives a positive lower bound for \(\mathcal S_A\)
under these particular independent probabilities. The missing
nonlinearity has been localized to a genuine original-model random
pin experiment, with no rare-record likelihood dropped.

## 6. Exterior sources at the pressure scale

Keep the pressure notation of [spatial-pressure-response][SP]:
\[
 R=P(h)^{-1/3},\qquad
 Y_R=\sum_x f(x/R)\sigma_x,\qquad
 V_R=\operatorname{Var}_\mu Y_R,\qquad z_R=h^2V_R.
 \]
Let \(D\subset B_L\) be any finite set, including an entirely exterior
set, with
\[
 L=\left\lceil\ell R/\sqrt{z_R}\right\rceil,\quad
 \ell\ge\max\{1,\sqrt{z_R}\},
 \qquad X=hS_D,\qquad F=hY_R.
 \tag{IP34}
\]
At time one the independent record parameters on \(D\) are
\(q=\tanh h\). The exact marginal excess IP10 is at most
\(h\,m_c(h)\), since each finite-source mean is bounded by the
homogeneous magnetization. Therefore
\[
 \begin{split}
 W_1(\mathcal L_{\mu_X}F,\mathcal L_{\widehat\mu_X}F)
 &\le m_c(h)\operatorname{Cov}_\mu(F,X)\\
 &\le C_f m_c(h)\,z_R(L/R)^2
 \le C_f\ell^2m_c(h).
 \end{split}
 \tag{IP35}
\]
The middle estimate sums the actual inverse-distance covariance row
SP7, so it retains the observation-scale susceptibility. Ceiling
effects are harmless because \(\ell R/\sqrt{z_R}\ge R\).
The homogeneous GHS concavity and critical continuity give
\[
 P(h)/h\le m_c(h)\le 2P(h)/h\longrightarrow0.
 \tag{IP36}
\]
Thus the approximation is paid throughout
\(\ell^2P(h)/h\to0\), the same window identified for actual selection
in PS31--PS35. IP35 concerns the pressure-normalized observation
\(hY_R\). Replacing it by \(Y_R/\sqrt{V_R}\) divides the bound by
\(\sqrt{z_R}\), which need not remain small. No pressure capture or
observed variance loss is supplied by this normalization change.

## 7. Concurrent full-record entropy and its transfer to these pins

The following stronger microscopic comparison is an **adoption** from
session 3 [pin-poissonization at 15b515e7][PP], read in full before
publication. Its PP10--PP19 uses the fixed-terminal posterior
martingale for every coordinate and the relative entropy of predictable
Poisson intensities. For the unit-variance critical source, put
\[
 \mathfrak b_R=\sum_{i,j}w_{R,i}w_{R,j}G(i,j)^2,\qquad
 Q_{R,t}^0=\bigotimes_i\operatorname{Bernoulli}(1-e^{-tw_{R,i}}).
 \]
Its complete-record theorem and its PP22 lattice estimate give
\[
 D(\pi_{R,t}\Vert Q_{R,t}^0)
 \le\tfrac12t^3M_R+\tfrac14t^2\mathfrak b_R,\qquad
 \mathfrak b_R\le C_f\chi_R^{-1/2}.
 \tag{IP37}
\]
Here \(M_R=\max_i c_i=O_f(\rho_R)\). The square-correlation budget
\(\mathfrak b_R\) is distinct from a Binder defect. The same note also
proves the better total-correlation bound when the product law is
matched to the actual one-site record marginals. Neither result
assumes a positive fourth-cumulant amplitude.

For \(u\ge0\), the two explicit independent probabilities satisfy
\[
 0\le\tanh u-(1-e^{-u})
 =\frac{e^{-u}(1-e^{-u})^2}{1+e^{-2u}}\le\tfrac12u^2.
 \tag{IP38}
\]
Coupling all Bernoulli coordinates by the same uniforms therefore
gives \(d_{\rm TV}(Q_{R,t}^0,\nu_{R,t})
\le(t^2/2)\sum_iw_{R,i}^2\). Pinsker, IP37 and the shared original
conditional kernel \(A\mapsto\mu_A\) yield
\[
 \boxed{
 \begin{split}
 d_{\rm TV}(\mu_{R,t},\widehat\mu_{R,t})
 &\le d_{\rm TV}(\pi_{R,t},\nu_{R,t})\\
 &\le
 \sqrt{t^3M_R/4+t^2\mathfrak b_R/8}
       +\tfrac12t^2\sum_iw_{R,i}^2 .
 \end{split}}
 \tag{IP39}
\]
The first total variation is on the entire original spin configuration,
not only on the field. Since
\(\sum_iw_{R,i}^2\le C_f/\chi_R\le C_f\chi_R^{-1/2}\),
the same sufficient growing window as the explicit-rate theorem is
retained:
\[
 t_R^3\rho_R+t_R^2\chi_R^{-1/2}\longrightarrow0.
 \tag{IP40}
\]
In particular IP39 is uniform over any fixed compact time interval.
The full-record entropy and full-spin realization are credited to
the concurrent theorem. IP38--IP39 only translate its independent
probability convention. IP24--IP27 retain a direct, sharper
unbounded-observation cost and do not transfer unbounded moments
merely from total variation.

## 8. Limits, provenance, and the remaining task

All finite-source identities first hold in a finite free graph.
For the specified infinite critical free state, fix the finite source,
pin sets and local observations before exhausting by free boxes.
Every prescribed all-plus event has positive probability by finite
energy. Its conditional probabilities and the finite-source tilt
therefore converge. Ordered couplings have subsequential limits on
the countable spin space. Summable observation envelopes are then
obtained by truncation at each fixed \(R\); their deterministic
coefficient sums are finite. Only after these passages are \(R\),
source size, or time varied. No finite-box marginal replaces the
original state in IP17--IP36.

The operative prior inputs are:

- Session 3 [pin evolution][PE], PE25--PE28, for the exact reweighted
  record law; this unit [pin selection][PS], PS9--PS12, for its exact
  one-pin increments and record conditionals. The product replacement
  is justified here by IP3 rather than asserted to be exact.
- Session 2 [pin-response-density][PDN], PDN31--PDN33, already uses
  ordered spin couplings to control a single pin in Wasserstein
  distance. The simultaneous product law, its full-field approximation,
  and product-record concentration are the additional construction here.
- [Field interface][FI], FI2--FI8, and this unit [spatial response][SP]
  supply the existing original-state source comparison, infrared
  bounds, all-location covariance rows and Hermite estimates.
- Phase 1 [Schur pinning and a dilute critical covariance response][SCH],
  read in full at its fixed commit, proves the all-plus Schur comparison
  used in IP30 and already gives a larger-budget dilute pin response.
  Its Gaussian-compatible calibration is retained.
- Concurrent session 3 [pin-poissonization][PP], complete proof read
  at 15b515e7: the full-record entropy, full-spin total-variation
  realization, and earlier scalar compact-time conditional flow.
  Section 7 explicitly adopts that stronger microscopic result,
  rather than presenting independent-pin realizability as a new
  isolated conclusion of this unit.
- The exact finite-record coupling, product tensorization, field-norm
  estimates and mixture-variance identities are derived above. No
  simulation or empirical exponent is used.

The companion [pin-component-feedback](pin-component-feedback.md)
records what direct interception of an original current component can
pay under these independent pins, while
[ordinary-boundary-variance](ordinary-boundary-variance.md) supplies a
real ordinary-boundary endpoint outside the small controlled window.
The next useful estimate must control the nonlinear random-pin slack,
the component-complement feedback, or a variance drop inside an
already paid source window. The full conformal-limit proposition,
fixed pure-power normalization and fixed-time nonlinear lower bound
remain open.

[PE]: https://github.com/TheorySwampland/ising-model-cache/blob/39a4810d2c907ef780a912477bb43278d53adcad/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-evolution.md
[PS]: pin-selection.md
[SP]: spatial-pressure-response.md
[FI]: https://github.com/TheorySwampland/ising-model-cache/blob/25ae21286e9a5065ea943f6226ae63ccbe300daf/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md
[PDN]: https://github.com/TheorySwampland/ising-model-cache/blob/25ae21286e9a5065ea943f6226ae63ccbe300daf/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/pin-response-density.md
[SCH]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/schur-pinning-capacity.md
[PP]: https://github.com/TheorySwampland/ising-model-cache/blob/15b515e7baef229dc48c925aa722bb5cb84227ca/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-poissonization.md
