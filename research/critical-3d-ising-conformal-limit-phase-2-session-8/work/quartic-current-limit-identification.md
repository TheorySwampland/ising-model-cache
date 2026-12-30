# Identifying one-current limits from a total-current splitting estimate

Date: 2026-10-28, America/Los_Angeles. Twelfth exploration batch.
Starting main: b9a2b376ce246b89cb4991a86884643f8e1ee4e7.
Status: author derivations, without independent review or a novelty claim.
The proof first states an explicit splitting criterion and then
discharges it using the companion weighted annular concentration
theorem. Association of fixed-current coefficients alone is not
substituted for that concentration estimate.

## 1. The theorem and the information issue

The variables in [AQS](augmented-quartic-splitting.md) identify a
mixture of **total-current** laws. They do not identify the two
individual current colors. This note pays the missing recovery
step using finite-dimensional additive deconvolution, and then
uses [QMC](quartic-multisource-comparison.md) to obtain independent
limits at the two endpoints.

At the actual critical nearest-neighbor quartic law, fix \(g>0\).
The finite-support total-current splitting criterion in Section 2
is paid by the companion QC theorem. It implies:

1. The local law of \(\mathsf P^{0y}\) has a unique limit as
   \(|y|\to\infty\), uniformly in direction.
2. Every pair of fixed local current windows at 0 and y converges
   jointly to the product of their corresponding one-ended limits.
3. Local amplitude/FK limits follow by their exact kernels.
   Every local odd physical observable with a fixed subquartic
   envelope has a single endpoint coefficient, and two separated
   such observables factor at the physical two-point scale.
4. The own-sign/physical ratio has a fixed positive endpoint
   amplitude. Strong whole-Schwartz scalar matching follows
   at every fixed \(g>0\), in a fixed negative Hermite norm
   and at every fixed finite moment order.

The local-IIC, finite-endpoint-product, and fixed-scalar conclusions
are therefore proved for the actual model, with the stated
author-derivation status. The concentration and identification
steps remain separately visible: no assertion about individual
colors is read directly from closeness of total-current laws.

## 2. A finite-support total-current criterion

All currents in this note are the raw physical currents of QMC.
For probability laws of nonnegative integer edge arrays, write
\(P*Q\) for the law of the sum of two independent arrays. Set
\[
 \mu_y=\mathsf P^{0y}*\mathsf P^0,\qquad
 \mu_{y,u}=\mathsf P^{0u}*\mathsf P^{uy},\qquad
 a_y(u)=\frac{G(0,u)G(u,y)}{G(0,y)}.
 \tag{CI1}
\]
Here \(u\notin\{0,y\}\). AQS21--AQS27 constructs the
infinite-volume densities
\[
 Y_{y,u}=a_y(u)\frac{d\mu_{y,u}}{d\mu_y}\in L^2(\mu_y).
 \tag{CI2}
\]
These densities are adopted with their actual orientation and
normalizers. No limiting nonlocal tangle event is needed to
define them.

**Splitting hypothesis (C).** There are finite nonempty sets
\(U_j\subset B_{M_j}\setminus B_{m_j}\), with \(m_j\to\infty\),
and probability weights \(\delta_{j,y}\) on \(U_j\), for
\(|y|>M_j\), such that
\[
 \lim_{|y|\to\infty}\|\delta_{j,y}-\delta_{j,\infty}\|_1=0
                       \quad\text{for each fixed }j,
\]
\[
 \boxed{
 \varepsilon_j:=\limsup_{|y|\to\infty}
   \left\|\mu_y-\sum_{u\in U_j}\delta_{j,y}(u)\mu_{y,u}
          \right\|_{\rm TV}\longrightarrow0.}
 \tag{CI3}
\]
Limits over y mean uniform limits outside sufficiently large
boxes, not only limits along one chosen ray. The finite support
and its weights are selected before taking that endpoint limit.
Their sizes can depend on j without a prescribed rate. The
next subsection explicitly verifies this criterion for the
actual quartic model.

A sufficient and directly relevant form is
\[
 Z_{j,y}=\sum_{u\in U_j}
       \frac{\delta_{j,y}(u)}{a_y(u)}Y_{y,u},\qquad
 E_{\mu_y}Z_{j,y}=1,
\]
\[
 \lim_{j\to\infty}\limsup_{|y|\to\infty}
                  E_{\mu_y}(Z_{j,y}-1)^2=0.
 \tag{CI4}
\]
Indeed AQS27 gives the exact density of the mixture in CI3,
so its TV distance is at most
\(\tfrac12\|Z_{j,y}-1\|_{L^2(\mu_y)}\).

For disjoint finite annuli \(S_1,\ldots,S_q\), deterministic
\(\lambda_i\ge0\) with \(\sum_i\lambda_i=1\), and
\(A_i(y)=\sum_{u\in S_i}a_y(u)\), the natural weights are
\[
 \delta_y(u)=\lambda_i\frac{a_y(u)}{A_i(y)}\quad(u\in S_i).
 \tag{CI5}
\]
Their limiting weights are already paid. UD10 gives
\(G(u,y)/G(0,y)\to1\), uniformly in direction for every fixed
finite set of u. Thus
\[
 \delta_y(u)\longrightarrow
    \lambda_i\frac{G(0,u)}{\sum_{v\in S_i}G(0,v)}.
 \tag{CI6}
\]
No regularity restriction on the remote endpoint y is required
for this last step. The companion
[quartic splitting concentration](quartic-splitting-concentration.md)
pays the variance estimate with its actual shell costs retained.

### 2.1 The companion weighted-shell theorem discharges (C)

The complete companion QC note was read after its derivation.
QC14 proves divergence of the actual physical bubble using the
full critical lower bound PC4. QC18--QC19 then provides good
dyadic shells with divergent reciprocal cost. For any prescribed
inner cutoff m and any desired accuracy, choose finitely many
such shells outside \(B_m\). Its QC26--QC29 uses
\[
 D_i=1+\mathcal B_{i+\ell}/b_i,\qquad
 W=\sum_i D_i^{-1},\qquad
 \lambda_i=D_i^{-1}/W,
\]
with exactly the source weights in CI5. The proved estimate is
\[
 E_{\mu_y}(Z_y-1)^2\le C_g/W+C_g\delta_y,
 \qquad
 \delta_y=\max_{u\in\bigcup_iS_i}
        |G(u,y)/G(0,y)-1|\longrightarrow0.
\]
The support is finite and selected before sending y to infinity;
\(W\) can be arbitrarily large after any inner cutoff. The
weight limit satisfies \(\|\delta_y^{\rm weights}
-\delta_\infty^{\rm weights}\|_1\le4\delta_y\).
QC7--QC9 gives this norm bound on the complete infinite-volume
total-current law using cylinder duality, not an unjustified
limit of globally conditioned finite-volume variables.

Choose successively \(m_j\to\infty\) and finite supports with
\(W_j\to\infty\), and then take each remote endpoint limit.
These statements verify every quantifier of CI3--CI4. Thus
(C) is an established input here. The proof below retains its
criterion form so that the source of each implication is explicit.

## 3. Additive deconvolution with a uniform variation modulus

**Lemma.** Let \(P,Q,R\) be laws on \(\mathbb N_0^d\), with
\(R(0)\ge\kappa>0\). Suppose that, for every fixed \(t>0\),
\[
 E_Pe^{t|n|_1}+E_Qe^{t|n|_1}\le M_t<\infty.
\]
For every \(0<\theta<1\),
\[
 \boxed{
 \|P-Q\|_{\rm TV}
       \le C_{d,\kappa,\theta,M}\,
                     \|P*R-Q*R\|_{\rm TV}^{\theta}.}
 \tag{CI7}
\]
Only finitely many of the displayed exponential moment constants
are needed for each chosen \(\theta\). In particular, the
constant is uniform in a family with the same moment budgets
and the same lower atom bound.

*Proof.* Put \(\epsilon=\|P*R-Q*R\|_{\rm TV}\), and denote
the multivariate probability generating functions by \(p,q,r\).
On the closed unit polydisc, absolute convergence gives
\(|(p-q)r|\le2\epsilon\). Choose \(\rho=\kappa/2\le1/2\).
On \(\{|z_i|\le\rho\}\),
\[
 |r(z)-R(0)|\le\sum_{n\ne0}R(n)\rho^{|n|_1}\le\rho,
 \qquad |r(z)|\ge\kappa/2.
\]
Thus \(|p-q|\le4\epsilon/\kappa\) there. Cauchy's
coefficient estimate gives
\[
 |P(n)-Q(n)|\le(4\epsilon/\kappa)\rho^{-|n|_1}.
\]
For every integer L and every fixed \(t>0\), summation over
\(|n|_1\le L\), followed by the exponential tail bound, yields
\[
 \|P-Q\|_{\rm TV}
 \le C_{d,\kappa}(L+1)^d\rho^{-L}\epsilon
                          +M_t e^{-tL}.
 \tag{CI8}
\]
Take L to be the integer part of
\(\log(1/\epsilon)/(t+\log(1/\rho))\). Both principal terms
have power \(t/(t+\log(1/\rho))\), up to the displayed
logarithmic factor. Choose t to make that power strictly larger
than \(\theta\), and absorb the logarithm. The cases of large
\(\epsilon\) are bounded by one, and \(\epsilon=0\) follows
by the same coefficient argument. This proves CI7. \(\square\)

### 3.1 The quartic noise satisfies the required atom bound

For any finite edge set F, the edge-deletion identity gives
\[
 \mathsf P^0(n_F=0)
   =\mu\exp\left(-\beta\sum_{ab\in F}\phi_a\phi_b\right)
   \ge\exp\left(-\beta\sum_{ab\in F}G(a,b)\right)>0.
 \tag{CI9}
\]
The last step is Jensen. This is first a finite-volume identity;
the fixed-source local limits and local exponential amplitude
moments pass it to the critical state. Its lower bound is
uniform over translates of F and over unions of two fixed-size
windows at arbitrary separation. The uniform local exponential
count budgets required by CI7 are QMC6, also for every mixture
of pair-source laws and every local-IIC subsequential limit.

Thus a finite total-current comparison does contain the
information needed to recover a single current. The argument
uses a nonzero noise PGF on a small complex polydisc. It does
not divide by that PGF at points where it might have zeros,
or assert a uniformly stable inverse on the whole infinite
exterior record.

## 4. Hypothesis (C) implies a unique local one-current IIC

Fix a finite edge set F near 0. For large j, every point of
\(U_j\) is remote from F. For y beyond \(B_{M_j}\), project
the mixture estimate onto F. By the unrestricted local current
comparison UD/QMC18,
\[
 \sup_{u\in U_j}\limsup_{|y|\to\infty}
    \|\mathsf P^{uy}|_F-\mathsf P^0|_F\|_{\rm TV}
                         \le b_F(m_j),\qquad b_F(m)\to0.
 \tag{CI10}
\]
One may use any fixed power below \(1/3\) for \(b_F\), after
adjusting its support collar. Convolution and mixtures contract
TV. Put
\[
 Q_{j,y,F}=\sum_{u\in U_j}\delta_{j,y}(u)\mathsf P^{0u}|_F,
 \qquad
 Q_{j,\infty,F}=\sum_{u\in U_j}
                         \delta_{j,\infty}(u)\mathsf P^{0u}|_F.
\]
The latter is an actual finite mixture independent of y. CI3
and CI10 give
\[
 \limsup_{|y|\to\infty}
 \|\mathsf P^{0y}|_F*\mathsf P^0|_F
                  -Q_{j,y,F}*\mathsf P^0|_F\|_{\rm TV}
                  \le\varepsilon_j+b_F(m_j).
\]
Apply CI7 and then the weight convergence in CI3:
\[
 \boxed{
 \limsup_{|y|\to\infty}
 \|\mathsf P^{0y}|_F-Q_{j,\infty,F}\|_{\rm TV}
      \le C_{F,\theta}[\varepsilon_j+b_F(m_j)]^\theta.}
 \tag{CI11}
\]
All moment constants are uniform in j and y because every
component is a two-source law with the same QMC6 budget.

For two sufficiently remote endpoints y,y', compare their
laws to this same finite mixture. Letting j tend to infinity
proves the uniform total-variation Cauchy property. Completeness
and consistency over finite F produce a probability law
\(\mathsf P^{0\infty}\) on all edge counts, with
\[
 \boxed{
 \lim_{N\to\infty}\sup_{|y|\ge N}
  \|\mathsf P^{0y}|_F-\mathsf P^{0\infty}|_F\|_{\rm TV}=0.}
 \tag{CI12}
\]
The current retains odd degree at 0 and even degree at every
other fixed vertex. Every fixed count moment and every fixed
exponential count budget passes to the limit by uniform
integrability. Since the lattice is locally finite and every
edge count is finite, the positive-count component of 0 is
infinite almost surely: a finite component cannot have exactly
one odd-degree vertex. This is a property of the constructed
limit, not an assertion that a global connection event passed
continuously through a local weak limit.

## 5. The two endpoints have a product local limit

Let F and J be two fixed finite edge windows at the origin,
and write \(J+y\) for the second window at y. The following
conclusion is stronger than CI12 and needs QMC's complete
exterior theorem in addition to the local comparison:
\[
 \boxed{
 \mathcal L_{\mathsf P^{0y}}(n_F,\tau_y n_{J+y})
       \longrightarrow
    \mathsf P^{0\infty}|_F\otimes\mathsf P^{0\infty}|_J
                 \quad\text{in TV as }|y|\to\infty.}
 \tag{CI13}
\]
The notation \(\tau_y\) simply reindexes the second window
back to the origin.

Here are the color-law comparisons that pay this assertion.
Fix j first and \(u\in U_j\). In the first split current
\(\mathsf P^{0u}\), the window at y contains no source and
retreats from both 0 and u. QMC25, centered at y, compares
its local window to the ordinary law independently of the
complete exterior, which includes F. Hence, uniformly in
the finite set \(U_j\),
\[
 \mathsf P^{0u}|_{F,J+y}
       =\mathsf P^{0u}|_F\otimes\mathsf P^0|_J+o_y(1)
                                  \quad\text{in TV}.
 \tag{CI14}
\]
In the second split current \(\mathsf P^{uy}\), the window
at 0 is source free, at distance at least \(m_j\) from u.
The complete exterior includes \(J+y\). Thus
\[
 \limsup_{|y|\to\infty}\sup_{u\in U_j}
 \|\mathsf P^{uy}|_{F,J+y}
       -\mathsf P^0|_F\otimes\mathsf P^{uy}|_{J+y}\|_{\rm TV}
                  \le\widetilde b_F(m_j),
 \quad\widetilde b_F(m)\to0.
 \tag{CI15}
\]
This is the QMC exterior modulus with a fixed collar, not an
assumption about mixing at a sourced endpoint.

The two colors in \(\mu_{y,u}\) are independent by definition.
Add the two windows coordinatewise in CI14--CI15. By CI12,
\(\mathsf P^{0u}|_F\) is uniformly close to
\(\mathsf P^{0\infty}|_F\) once \(m_j\) is large. Also,
for the fixed finite set \(U_j\),
\(\mathsf P^{uy}|_{J+y}\to\mathsf P^{0\infty}|_J\) as
\(|y|\to\infty\). It follows that the split mixture's
two-window total-current law is close to
\[
 (\mathsf P^{0\infty}|_F*\mathsf P^0|_F)
       \otimes(\mathsf P^{0\infty}|_J*\mathsf P^0|_J),
 \tag{CI16}
\]
with limiting error at most
\(\widetilde b_F(m_j)+d_F(m_j)\), where
\(d_F(m)=\sup_{|u|\ge m}
\|\mathsf P^{0u}|_F-\mathsf P^{0\infty}|_F\|_{\rm TV}\to0\).
Taking a mixture has no factor proportional to \(|U_j|\).

Hypothesis (C) compares this with the original two-window
sum law. Under \(\mathsf P^0\), QMC25 with zero sources
also gives
\(\mathsf P^0|_{F,J+y}\to\mathsf P^0|_F\otimes\mathsf P^0|_J\).
Consequently the convolution of
\(\mathsf P^{0\infty}|_F\otimes\mathsf P^{0\infty}|_J\)
with the **actual** two-window sourceless noise is close to
CI16. Apply CI7 on the fixed dimension \(|F|+|J|\).
Its zero atom is uniformly bounded below by CI9, and all
exponential budgets are independent of the window separation.
Thus
\[
 \limsup_{|y|\to\infty}
 \|\mathsf P^{0y}|_{F,J+y}
       -\mathsf P^{0\infty}|_F\otimes\mathsf P^{0\infty}|_J\|_{\rm TV}
 \le C_{F,J,\theta}
    [\varepsilon_j+\widetilde b_F(m_j)+d_F(m_j)]^\theta.
 \tag{CI17}
\]
Sending j to infinity proves CI13. Individual current colors
were recovered only after the two explicitly independent
split-color laws and the actual vacuum noise had been compared.

CI13 concerns two fixed-size windows. It does not, by itself,
give a comparison uniform over every event in an entire
unbounded exterior. Deconvolution in an increasing number of
coordinates need not retain the constants in CI7.

## 6. Local physical insertions and their endpoint coefficients

CI12--CI13 pass to finite amplitude/FK records. At a fixed
window about 0, the radial kernel has exponent
\(d_v+\mathbf1_{v=0}\) once y is outside. At the window about
y the translated kernel is the same. Conditional on all
counts these disjoint radial kernels and their internal
sprinkles are independent. Adding complete incident stars
before applying the kernels therefore gives both the local
limit and the two-window product limit, with all fixed
moment weights justified by QMC's budgets.

### 6.1 An exact count mark for any fixed local odd observable

Let O be a real measurable odd function of \(\phi_W\), with
\(0\in W\) and a fixed envelope
\[
 |O(\phi_W)|\le C\exp\left(t\sum_{v\in W}|\phi_v|^s\right),
                      \quad t\ge0,\quad 0<s<4.
 \tag{CI18}
\]
Write its radial Walsh expansion
\(O(rs)=\sum_{B\subset W,\,|B|\text{ odd}}f_B(r)s_B\).
For each such B choose a finite integer current \(m_B\)
with \(\partial m_B=B\mathbin\triangle\{0\}\), and let
K contain W and all these paths. Define
\[
 T_{B,0}(n)=\mathbf1_{\{n\ge m_B\}}
  \prod_e\frac{(n_e)_{(m_B)_e}}{\beta^{(m_B)_e}}
  \prod_{v\in K}
      \frac{M_{d_v(n)-d_v(m_B)}}{M_{d_v(n)+\mathbf1_{v=0}}},
\]
\[
 K_{B,n}(dr_W)=\prod_{v\in W}
  \frac{r_v^{d_v(n)-d_v(m_B)}\rho_g^+(dr_v)}
                   {M_{d_v(n)-d_v(m_B)}},\qquad
 \tau_O(n)=\sum_B T_{B,0}(n)K_{B,n}(f_B).
 \tag{CI19}
\]
Values off \(\{n\ge m_B\}\) are irrelevant and can be fixed
arbitrarily. This mark uses only finitely many complete count
stars. The moment-ratio shift is always downward, so PR5
bounds each multiplier by a fixed polynomial in those counts.
The deleted radial kernel is dominated by the physical source
kernel on increasing radial tests. PR19--PR20 and QMC6
therefore give every fixed moment of \(\tau_O\), uniformly
in the remote endpoint and under the limiting local law.

Expanding the physical expectation and mapping
\(n'\mapsto n'+m_B\) gives the exact identity
\[
 \boxed{
 \frac{\mu(O(\phi_W)\phi_y)}{G(0,y)}
                 =E_{\mathsf P^{0y}}\tau_O(n),\qquad y\notin K.}
 \tag{CI20}
\]
Indeed the numerator's current boundary in that Walsh term
is \(B\mathbin\triangle\{y\}\); adding \(m_B\) changes it
to \(\{0,y\}\). The target local radial exponent is
\(d_v(n')\), while the reference exponent at 0 is
\(d_0(n)+1\). These are exactly the two indices in CI19.
The remote source exponent at y is unchanged. This is the
PR finite insertion argument with the local physical source
at 0 replaced by an odd Walsh insertion; it uses no tangle
projectivity or source-to-infinity surgery.

Define
\[
 \ell(O)=E_{\mathsf P^{0\infty}}\tau_O.
 \tag{CI21}
\]
CI12 and uniform integrability prove that CI20 converges to
\(\ell(O)\), uniformly as y recedes. Although different path
choices can give different count marks, their expectations
have the same limit by the exact physical identity. Thus
\(\ell\) is a well-defined linear endpoint functional.

For two such odd observables O,P, use disjoint finite insertion
paths at 0 and y. Their changes of count weights have disjoint
supports and their radial kernels multiply. Therefore, for
sufficiently separated windows,
\[
 \frac{\mu(O_0P_y)}{G(0,y)}
            =E_{\mathsf P^{0y}}[\tau_O(n)\tau_{P,y}(n)].
 \tag{CI22}
\]
CI13 and the same fixed-moment bounds now give
\[
 \boxed{
 \frac{\mu(O_0\phi_y)}{G(0,y)}\longrightarrow\ell(O),\qquad
 \frac{\mu(O_0P_y)}{G(0,y)}\longrightarrow\ell(O)\ell(P).}
 \tag{CI23}
\]
This is a theorem about the actual fixed-g quartic law through
the verified criterion (C), not an invocation of an Ising-only
parity insertion.

### 6.2 The own-sign coefficient and scalar matching

For \(O(\phi)=\phi_0\), take the zero shift and \(f_B=r_0\)
in CI19; then \(\tau_O=1\) exactly, so \(\ell(\phi_0)=1\).
For the actual sign \(s_0\), the same zero shift gives
\[
 \tau_s(n)=\frac{M_{d_0(n)}}{M_{d_0(n)+1}},\qquad
 \ell_s:=\ell(s_0)\in(0,\infty).
 \tag{CI24}
\]
The upper bound follows from moment log convexity. Strict
positivity follows because this ratio is positive at every
finite degree; it also has a uniform lower expectation from
the count tightness used in OS9. Consequently CI23 gives
\[
 \boxed{
 \frac{E(s_0\phi_y)}{G(0,y)}\to\ell_s,
 \qquad\frac{E(s_0s_y)}{G(0,y)}\to\ell_s^2.}
 \tag{CI25}
\]
The local own-sign IIC has the exact count density
\(\tau_s/\ell_s\) relative to \(\mathsf P^{0\infty}\).
To obtain it, apply OS10 at the two endpoints, use CI13
on their stars, and integrate the remote factor. The
remote factor contributes \(\ell_s\) to both numerator
and denominator and cancels. The endpoint radial kernel
is then the own-sign kernel from OS5, not the physical
source kernel. The same argument applies to the positive
odd probes of OS, with their corresponding bounded
endpoint count marks.

Set \(R_x=s_x-\ell_s\phi_x\). CI25 implies
\(E(R_0R_y)/G(0,y)\to0\). The exact count marks and their
uniform moment bounds also give \(|E(R_0R_y)|\le C_gG(0,y)\),
including the finitely many overlapping displacements by
increasing the constant. For the positive product-sech source
\(w_R\), split its variance sum at a fixed displacement L.
The near part is at most \(C_L\|w_R\|_2^2\), and the far
part is at most
\(o_L(1)E(\sum_xw_R(x)\phi_x)^2\). OS12 and the inherited
diverging source susceptibility consequently give
\[
 \boxed{
 \frac{\|\sum_xw_R(x)[\phi_x-\ell_s^{-1}s_x]\|_2}
            {\sqrt{E(\sum_xw_R(x)s_x)^2}}\longrightarrow0.}
 \tag{CI26}
\]
Take R to infinity first and then L. The next subsection
pays the full field passage for every fixed \(g>0\), without
requiring the large-g complete amplitude-mark construction.
Thus the amplitude is selected as part of (C)'s consequence;
no additional slow-drift assumption is needed after the
endpoint limits have been proved.

### 6.3 All fixed g: moment envelopes and a common field norm

Let A be any nonnegative integer map of even total mass,
including coincident source labels. Inserting
\(\prod_xs_x^{A_x}\) has the same current boundary
\(\partial A\) as inserting \(\phi_A\), but its radial
exponents are \(d_x\), rather than \(d_x+A_x\).
The log-convexity bound PR5 gives, term by term,
\[
 \prod_x\frac{M_{d_x}}{M_{d_x+A_x}}
                    \le K_g^{|A|},\qquad
 K_g=\max\{1,M_1^{-1}\}.
\]
Consequently the following positive comparison includes all
repeated labels:
\[
 \boxed{
 0\le\mu\left(\prod_xs_x^{A_x}\right)
                \le K_g^{|A|}\mu(\phi_A).}
 \tag{CI27}
\]
For any finite real array w, expand its even moment and
take absolute values of coefficients. The physical Wick
bound with repeated labels then gives
\[
 E\left|\sum_xw_xs_x\right|^{2p}
 \le K_g^{2p}(2p-1)!!
       \left[E\left(\sum_x|w_x|\phi_x\right)^2\right]^p.
 \tag{CI28}
\]
Thus the actual sign field has the same Gaussian moment
envelope, up to \(K_g\), as the physical field with absolute
coefficients, for every fixed \(g>0\). This bound does not
require the splitting hypothesis.

Fix one nonnegative smooth compactly supported reference
profile \(f_0\), at least one on a cube, and put
\[
 V_R^\phi=E\left(\sum_x f_0(x/R)\phi_x\right)^2,\qquad
 b_R=(V_R^\phi)^{-1/2},\qquad
 \Phi_R^\phi=b_R\sum_x\phi_x\delta_{x/R},\quad
 \Phi_R^s=b_R\sum_xs_x\delta_{x/R}.
\]
Both fields use this same actual physical variance. The
inherited physical bound is \(V_R^\phi\ge c_gR^{13/3}\).
The elementary cube comparison and physical Wick estimate
in LD4--LD6, combined with CI28, imply
\[
 \|\Phi_R^\phi(f)\|_p+\|\Phi_R^s(f)\|_p
          \le C_g\sqrt p\,\|f\|_{\mathcal H},\qquad
 \|f\|_{\mathcal H}
       =\|\langle z\rangle^4f(z)\|_{H^2(\mathbb R^3)},
 \quad p\ge2.
 \tag{CI29}
\]
It applies to absolute sampled coefficients as well. All
source sums follow by truncation with these moment bounds.

The residual covariance estimate following CI25 now proves
L2 matching for every real Schwartz f, including signed f.
For a fixed displacement cutoff L, the near contribution
is at most
\(C_{g,L}b_R^2\sum_x|f(x/R)|^2=O_{g,L,f}(R^{-4/3})\).
The far contribution is at most
\(o_L(1)b_R^2E(\sum_x|f(x/R)|\phi_x)^2\), uniformly
bounded by \(C_go_L(1)\|f\|_{\mathcal H}^2\) through the
same cube estimate. First take R to infinity, then L.

For the field norm, use exactly LD19's three-dimensional
Hermite basis and
\(\|u\|_{-m}^2=\sum_\alpha(1+|\alpha|)^{-2m}|u(h_\alpha)|^2\).
The bound \(\|h_\alpha\|_{\mathcal H}\le
C(1+|\alpha|)^3\), together with CI29 and the
\(O(n^2)\) indices of total order n, gives a summable
dominating series for the squared \(\mathscr H_{-6}\)
norm of the residual. Each fixed mode tends to zero.
Dominated summation therefore gives L2 convergence of that
Hilbert norm. CI29 and Minkowski bound every higher fixed
moment of the same norm uniformly; interpolation gives
every finite moment order. In particular,
\[
 \boxed{
 \|\Phi_R^\phi-\ell_s^{-1}\Phi_R^s\|
          _{L^p(\mu;\mathscr H_{-6})}\longrightarrow0,
       \qquad g>0\text{ fixed},\quad 1\le p<\infty.}
 \tag{CI30}
\]
The weaker \(\mathscr H_{-7}\) comparison follows as well.
This is on the original common physical/sign coupling and
through all real radii. The Gaussian envelopes also give
convergence of every fixed mixed field moment and of
generating functions on compact sets of finitely many
linear sources after replacing physical sources by their
displayed sign multiples. These are comparisons of the
two fields at the same radius; they do not select a limit
as the radius itself changes.

OS12 permits replacing the reference variance by the own-sign
variance. The covariance limit CI25 in fact fixes their
asymptotic ratio to \(\ell_s^2\). The coefficient is a
fixed model-dependent scalar, not a separately chosen
running coefficient at each scale.

### 6.4 A quantitative local-IIC modulus from the explicit shells

The companion's additional QC30--QC35 gives a definite finite
support for each sufficiently large endpoint cutoff N:
\[
 U_N\subset B_{2N^{1/8}}\setminus
                    B_{c_g(\log N)^{1/4}}.
\]
Its complete mixture TV error is at most
\(C_g(\log\log N)^{-1/2}\), uniformly for \(|y|\ge N\),
and its weight difference from an endpoint-independent
probability \(\alpha_{N,\infty}\) is at most
\(C_gN^{-1/8}\log N\). For fixed F, UD/QMC18 bounds the
replacement of \(\mathsf P^{uy}|_F\) by \(\mathsf P^0|_F\)
by \(C_{g,F,\eta}(\log N)^{-\eta/4}\) for any fixed
\(\eta<1/3\). This term is smaller than the stated mixture
error for sufficiently large N.

Apply CI7 to the same finite mixture
\(Q_{N,\infty,F}=\sum_u\alpha_{N,\infty}(u)
\mathsf P^{0u}|_F\), uniformly for every \(|y|\ge N\).
This bounds its distance to each such endpoint law by
\(C_{g,F,\theta}(\log\log N)^{-\theta/2}\).
Let one of those endpoints tend to infinity and use CI12;
the triangle inequality then gives, for every \(0<a<1/2\),
\[
 \boxed{
 \sup_{|y|_\infty\ge N}
 \|\mathsf P^{0y}|_F-\mathsf P^{0\infty}|_F\|_{\rm TV}
       \le C_{g,F,a}(\log\log N)^{-a}.}
 \tag{CI31}
\]
The two logarithms are positive by increasing the model-dependent
threshold. The same rate holds for fixed local amplitude/FK
records after adjoining complete stars and applying their common
kernels. Fixed moment-weighted versions retain every exponent
below one half by reserving an exponent and applying Hölder.

In particular the one-endpoint insertion ratios in CI20--CI23
obey this same family of rates for each fixed O in CI18:
\[
 \sup_{|y|_\infty\ge N}
 \left|\frac{\mu(O_0\phi_y)}{G(0,y)}-\ell(O)\right|
       \le C_{g,O,a}(\log\log N)^{-a},\qquad a<1/2.
 \tag{CI32}
\]
This last assertion uses the fixed high moments of the exact
mark CI19, proved in Section 6.1. It does not assign a rate to the
two-ended factorization: Section 5 also uses QMC's currently
qualitative complete-exterior modulus.

## 7. What is paid, the remaining scope, and sources

The new unconditional ingredient is the stable finite-window
deconvolution CI7. The downstream identification proof uses
only actual already-paid local moment bounds, UD fixed-shift
ratios, QMC source-free exterior factorization, and exact
finite current insertions. It removes a possible false barrier:
working with total-current densities does not permanently
lose local one-current information.

The complete concentration input is now QC27--QC29, as
discharged in Section 2.1. A coefficient inequality
\(Y_uY_v\le T_{uv}\) alone would not have established it:
its averaged upper kernel retains \(G(u,v)^2\). QC's
bubble divergence, reciprocal-cost shell selection, and
weighted covariance argument are essential to pay that term.
Nothing in the deconvolution argument deletes those costs.

The completed conclusions concern the fixed actual quartic
physical/own-sign coupling, with constants allowed to depend
on g. No uniformity as \(g\to0\) or \(g\to\infty\) is asserted.
The theorem does not identify different critical priors,
select the original Ising fixed-power normalization, prove
same-model scale-Cauchy convergence, or establish the full
non-Gaussian conformal limit. Fixed-source mixing against
an arbitrary entire unbounded exterior also remains outside
CI13's finite-window conclusion.

- [AQS](augmented-quartic-splitting.md), AQS21--AQS27:
  infinite-volume total-current densities, their orientation,
  and exact mixture identity.
- [QMC](quartic-multisource-comparison.md), QMC6--QMC8,
  QMC18 and QMC24--QMC29: uniform local moments, fixed-source
  laws and kernels, unrestricted local comparison, and
  complete source-free exterior factorization.
- [UD](unrestricted-source-decoupling.md), UD10: bounded
  displacement ratios tend to one uniformly in direction.
- [QC](quartic-splitting-concentration.md), read in full
  in this batch: QC2 and QC27--QC29 verify (C), with its
  bubble and weighted good-shell proof in QC10--QC25 and
  the infinite-volume norm passage in QC7--QC9. The subsequent
  QC30--QC35 quantitative extension was also read; it supplies
  the finite supports and errors used in CI31--CI32. The
  unrestricted finite coefficient input is attributed there
  to [QPC](quartic-parity-covariance.md).
- [PR](pinned-current-physical-response.md), PR5--PR8 and
  PR15--PR20: finite count shifts, local radial reconstruction,
  and complete subquartic weighted moment bounds. CI19--CI22
  give the modified local-source allocation explicitly.
- [OS](odd-source-exterior-comparison.md), OS9--OS15 and
  OS5: positive own-sign endpoint count marks, their bounds,
  and their exact changed radial kernels.
- [LD](local-defect-field-decoupling.md), LD4--LD6 and
  LD19--LD21: the physical source envelope and explicit
  Hermite-space bounds. CI27--CI30 extend those envelopes
  to the actual sign field at every fixed positive g.
- Session 6 [GS][GS], GS39--GS46, already supplied the
  one-product-sech whole-field criterion at its stated
  fixed large-g scope. Section 6.3 gives the direct
  all-positive-g passage after the endpoint limits,
  using CI27 rather than a large-g amplitude expansion.

No independent re-audit, simulation, or numerical extrapolation
is used. The local limit and scalar statements use the actual
weighted concentration theorem, rather than an unproved
IIC or endpoint-factorization premise.

[GS]: https://github.com/TheorySwampland/ising-model-cache/blob/b9a2b376ce246b89cb4991a86884643f8e1ee4e7/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/gaussian-scalar-projection.md
