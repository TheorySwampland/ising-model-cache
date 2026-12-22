# Quantitative endpoint products and ordinary bulk averaging in the quartic IIC

Date: 2026-10-29, America/Los_Angeles. Thirteenth exploration batch.
Starting main: 40a552f42f1e9cab3f39244c310d57bcc18f3796.
Status: author derivations with the inherited inputs specified below;
not independently reviewed or formally certified. No priority claim
is made.

## 1. Results and the finite-window scope

Fix the actual nearest-neighbor quartic model in dimension three,
at its critical free state, with any fixed \(g>0\). The preceding
[CI] theorem constructed the unique one-ended raw current law
\(\mathsf I=\mathsf P^{0\infty}\). It proved local convergence at
every inverse-double-logarithmic power below one half, but its
two-endpoint product proof used a qualitative complete-exterior
comparison.

This note replaces that qualitative step by a quantitative
**two-window** comparison with a source packet present. The exact
source normalizer is retained throughout the interpolation. The
resulting conclusions are:

1. Two fixed windows at the endpoints of \(\mathsf P^{0y}\)
   converge jointly to their independent IIC limits at
   \(C_{g,F,J,a}(\log\log |y|)^{-a}\), for every \(0<a<1/2\).
   Fixed local amplitude/FK records and fixed moment weights
   inherit this family of rates.
2. The two-ended local odd coefficient theorem CI23 has the
   same rate. In particular the relative covariance defect of
   \(s-\ell_s\phi\) has every such inverse-double-logarithmic
   rate.
3. Under the IIC, a fixed local record and a fixed distant bulk
   record factorize, with the latter having the ordinary
   sourceless law, at every power \(r^{-\eta}\), \(0<\eta<1\).
   Ordinary bulk averages over boxes centered at the root have
   mean-square error \(O(R^{-\eta})\), every \(\eta<1\).

No deconvolution in an increasing number of exterior coordinates
is used. These results do not prove IIC tail triviality, full-exterior
mixing at a sourced endpoint, or a scale limit of the physical field.
The word IIC here refers to CI's actual raw-current limit and its
exact local amplitude/FK lift.

### Inputs and provenance

The adopted current definitions, fixed-source local limits, uniform
exponential count moments, and source-correct response inequality
are [QMC1--QMC14][QMC]. The extraction of a count law from its
positive PGF is [QSI11--QSI17][QSI]. The all-direction source
response budget and fixed-shift covariance ratios are [UD].
The complete finite-support splitting estimate is [QC27--QC35][QC].
The one-ended IIC, finite-window deconvolution, and exact local
odd insertion marks are [CI7--CI12 and CI19--CI32][CI].

Unit 6 [CMC13--CMC19][CMC] proves the sourceless two-window
comparison by integrating two coupling derivatives of \(\log Z\).
That proof was read and is explicitly adopted in Section 2.
The new step is the source-packet PGF subtraction in Section 3,
including its fixed original denominator. The quantitative endpoint
and rooted bulk consequences then use the actual fixed-g results
above. Unchanged proofs are not independently re-audited.

## 2. Two finite windows and their physical response budgets

In a finite free graph, let \(0\le J_e\le\beta_c(g)\), and write
\(H_A(J)=\langle\phi_A\rangle_J\) for an integer source map A of
even total mass \(|A|\le2k\). Repeated source labels are retained.
Assume \(H_A(J)>0\), with \(H_0=1\). Let F and K be disjoint
finite edge sets. Their cardinalities are bounded independently
of their separation and of all source positions.

For \(e=\{a,b\}\in K\), define the QMC response budget
\[
 \mathcal D_K(A;J)
 =\frac1{H_A(J)}
    \sum_{\{a,b\}\in K}J_{ab}
       \sum_{i\ne j}G_J(a,z_i)G_J(b,z_j)H_{A-i-j}(J).
 \tag{QE1}
\]
It vanishes for \(A=0\). Its physical pair denominator is not
replaced by a constant. Define also
\[
 \mathcal C_J(F,K)
 =\sum_{\substack{\{a,b\}\in F\\\{c,d\}\in K}}
       J_{ab}J_{cd}
       [G_J(a,c)G_J(b,d)+G_J(a,d)G_J(b,c)] .
 \tag{QE2}
\]
The full infinite critical correlations bound the finite-volume
ones. Thus the inherited infrared upper bound gives, with
\(d(F,K)\) the distance between the incident vertex sets,
\[
 \mathcal C_J(F,K)
       \le C_g|F||K|(1+d(F,K))^{-2}.
 \tag{QE3}
\]
No source is required to be far from F. Smallness of QE1 will
only be required at K.

For vectors \(t\in[0,1]^F\), \(s\in[0,1]^K\), let \(J^{t,s}\)
multiply those edge couplings by t and s. Write \(J^t=J^{t,1}\).
The two-window sourceless PGFs satisfy the CMC bound
\[
 0\le P_{0,F,K}(t,s)-P_{0,F}(t)P_{0,K}(s)
                     \le\mathcal C_J(F,K).
 \tag{QE4}
\]
For completeness, CMC writes the logarithm of the ratio of these
two positive quantities as the double integral, over the two
coupling deletions, of
\(\operatorname{Cov}(\phi_a\phi_b,\phi_c\phi_d)\).
GKS and the physical four-point switching bound dominate that
integrand by the two cross-pair products in QE2. Multiplication
back by \(P_{0,F,K}\le1\) proves QE4. Couplings that vanish at
an interpolation endpoint are included by continuity.

## 3. A source-correct two-window PGF subtraction

The exact current partition functions give
\[
 \begin{split}
 P_{A,F,K}(t,s)
    &=P_{0,F,K}(t,s)\,h(t,s),\\
 P_{A,F}(t)
    &=P_{0,F}(t)\,h(t,1),\\
 h(t,s)&=\frac{H_A(J^{t,s})}{H_A(J)},\qquad 0\le h(t,s)\le1.
 \end{split}
 \tag{QE5}
\]
The denominator in both ratios is the **original** positive
\(H_A(J)\). An intermediate graph may disconnect the sources;
this causes no division by zero.

Subtract the product with an ordinary K window:
\[
 \begin{split}
 P_{A,F,K}(t,s)-P_{A,F}(t)P_{0,K}(s)
 ={}&[P_{0,F,K}(t,s)-P_{0,F}(t)P_{0,K}(s)]h(t,s)\\
 &+P_{0,F}(t)P_{0,K}(s)[h(t,s)-h(t,1)] .
 \end{split}
 \tag{QE6}
\]
The first bracket is nonnegative, while the second bracket is
nonpositive. We bound their absolute contributions separately;
no association under the normalized sourced physical functional
is being assumed.

QMC9, integrated only over the deletion of K after F has already
been changed, gives
\[
 \begin{split}
 0&\le H_A(J^t)-H_A(J^{t,s})\\
 &\le\sum_{\{a,b\}\in K}J_{ab}(1-s_{ab})
       \sum_{i\ne j}
         G_J(a,z_i)G_J(b,z_j)H_{A-i-j}(J).
 \end{split}
 \tag{QE7}
\]
Indeed every interpolated coupling lies between zero and J.
Every positive factor in QMC9 is bounded by its value at J
using GKS. In particular the bound is uniform in all t.
Dividing QE7 by \(H_A(J)\), and using QE4--QE6, proves
\[
 \boxed{
 \sup_{t,s}
 |P_{A,F,K}(t,s)-P_{A,F}(t)P_{0,K}(s)|
 \le\min\{1,\mathcal C_J(F,K)+\mathcal D_K(A;J)\}.}
 \tag{QE8}
\]

Both the joint sourced count law and the product of its F
marginal with the ordinary K law have every fixed exponential
count moment. QMC6 and Hölder give these budgets uniformly in
the graph, source positions, window locations and allowed
couplings, with dependence only on g, k, the number of observed
edges and the chosen moment order. QSI's coefficient extraction
therefore gives, for every \(0<\theta<1\),
\[
 \boxed{
 \|\mathsf P_J^A|_{F,K}
       -\mathsf P_J^A|_F\otimes\mathsf P_J^0|_K\|_{\rm TV}
 \le C_{g,k,|F|+|K|,\theta}
       \min\{1,\mathcal C_J(F,K)+\mathcal D_K(A;J)\}^{\theta}.}
 \tag{QE9}
\]
Fixed-source convergence QMC7 passes QE9 to the actual critical
infinite-volume currents. For each passage all source positions
and both finite windows are fixed. The final estimate is then
uniform over their allowed locations.

If K contains no source, complete the incident count stars of
two disjoint vertex windows before applying QE9. Conditional
amplitudes have exponent \(d_v+A_v\) in the first window and
\(d_v\) in the second. These are exactly the kernels of the
two laws on the right. The kernels at disjoint windows and their
internal FK sprinkles form a product probability kernel.
Consequently QE9 applies to the full local records, including
a sourced record in the first window.

For a local test with every fixed moment under both comparison
laws, truncation or Hölder loses an arbitrarily small power:
\[
 |P(f)-Q(f)|
 \le C_p\|P-Q\|_{\rm TV}^{\,1-1/p},\qquad p>1,
 \tag{QE10}
\]
when the p-th moment budgets are uniform. QMC's count/radial
bounds provide such budgets for every fixed polynomial count
mark and every fixed subquartic radial envelope. Choosing
\(\theta\) and p with a reserve preserves every strict exponent
claimed below. The constants are not asserted uniform in
growing window cardinality.

## 4. The two endpoint windows inherit the double-logarithmic rate

Let F and J be two fixed edge windows about zero, and translate
J to \(J+y\). Fix a large endpoint cutoff N. QC35 provides a
finite intermediate set \(U_N\) and probabilities
\(\alpha_{N,y}\), \(\alpha_{N,\infty}\), with
\[
 \begin{split}
 U_N&\subset
 B_{2N^{1/8}}\setminus B_{c_g(\log N)^{1/4}},\\
 \sup_{|y|_\infty\ge N}
 \left\|\mathsf P^{0y}*\mathsf P^0
      -\sum_{u\in U_N}\alpha_{N,y}(u)
                          (\mathsf P^{0u}*\mathsf P^{uy})
                    \right\|_{\rm TV}
       &\le \epsilon_N:=C_g(\log\log N)^{-1/2},\\
 \sup_{|y|_\infty\ge N}
       \|\alpha_{N,y}-\alpha_{N,\infty}\|_1
       &\le C_gN^{-1/8}\log N .
 \end{split}
 \tag{QE11}
\]
For each fixed N the latter difference actually tends to zero
as \(|y|\to\infty\). Both logarithms are positive after increasing
the fixed-model threshold.

Apply QE9 to the first split current \(\mathsf P^{0u}\), with
the bulk window at y, and to the second split current
\(\mathsf P^{uy}\), with the bulk window at zero. UD's
unrestricted response budget and the distance between F and
\(J+y\) give, for every fixed \(0<\eta<1/3\),
\[
 \begin{split}
 \sup_{\substack{|y|\ge N\\u\in U_N}}
 \|\mathsf P^{0u}|_{F,J+y}
      -\mathsf P^{0u}|_F\otimes\mathsf P^0|_J\|_{\rm TV}
       &\le C N^{-\eta},\\
 \sup_{\substack{|y|\ge N\\u\in U_N}}
 \|\mathsf P^{uy}|_{F,J+y}
      -\mathsf P^0|_F\otimes
                       \tau_y\mathsf P^{uy}|_{J+y}\|_{\rm TV}
       &\le C(\log N)^{-\eta/4}.
 \end{split}
 \tag{QE12}
\]
The second-window coordinates are always reindexed at their
center; \(\tau_y\) denotes that reindexing. In the first line
both sources are at distance comparable to \(|y|\) from the
bulk window. In the second, the nearer source is at least
\(c_g(\log N)^{1/4}\) away. Exponents in the response and
coefficient extraction are chosen with a reserve, so the final
\(\eta\) can be any strict exponent below one third.

The two split colors are independent. Add their two-window
records coordinatewise. At the remote endpoint,
\(|y-u|\ge N/2\) for large N. CI31 thus gives, for every
\(0<b<1/2\),
\[
 \sup_{\substack{|y|\ge N\\u\in U_N}}
 \|\tau_y\mathsf P^{uy}|_{J+y}-\mathsf I|_J\|_{\rm TV}
                       \le C_b(\log\log N)^{-b}.
 \tag{QE13}
\]
At the first endpoint retain the finite mixture
\[
 Q_{N,y,F}=\sum_{u\in U_N}\alpha_{N,y}(u)\mathsf P^{0u}|_F,
 \qquad
 Q_{N,\infty,F}=\sum_{u\in U_N}
                         \alpha_{N,\infty}(u)\mathsf P^{0u}|_F.
 \tag{QE14}
\]
It is unnecessary and wasteful to replace every component
\(\mathsf P^{0u}|_F\) individually by \(\mathsf I|_F\).
Doing so at the smallest allowed u would introduce a third
logarithm.

The one-window deconvolution argument CI10--CI11, with the
explicit QC support, instead gives
\[
 \|\mathsf I|_F-Q_{N,\infty,F}\|_{\rm TV}
 \le C_{F,\theta}
      [\epsilon_N+C(\log N)^{-\eta/4}]^\theta ,
       \qquad 0<\theta<1 .
 \tag{QE15}
\]
To see the order of quantifiers, hold N and its finite support
fixed. Project the complete splitting comparison to F, replace
the source-free split current there by the vacuum law, and
deconvolve that vacuum. Then send y to infinity using CI12 and
the actual convergence of the weights. Uniform count moments
make the constants independent of \(U_N\). QE15 therefore
controls the common mixture without demanding that all its
individual components have already reached their limits.

Equations QE11--QE15 show that the two-window sum-current law
is close to
\[
 (\mathsf I|_F*\mathsf P^0|_F)
       \otimes(\mathsf I|_J*\mathsf P^0|_J)
 \tag{QE16}
\]
at every rate \((\log\log N)^{-b}\), \(b<1/2\), uniformly
for \(|y|\ge N\). The two-window vacuum noise itself is within
every power below \(N^{-2}\) of the product of its marginals
by CMC18. Replace that product noise by the actual noise
\(R_y=\mathsf P^0|_{F,J+y}\).

The original two-window total law is exactly
\(\mathsf P^{0y}|_{F,J+y}*R_y\). The comparison law just
obtained is
\((\mathsf I|_F\otimes\mathsf I|_J)*R_y\).
CI9 bounds \(R_y(0)\) below uniformly in y, and QMC6 supplies
all required count moments. Apply CI7 in the fixed dimension
\(|F|+|J|\). Reserve an exponent once more. This proves
\[
 \boxed{
 \sup_{|y|_\infty\ge N}
 \|\mathsf P^{0y}|_{F,J+y}
      -\mathsf I|_F\otimes\mathsf I|_J\|_{\rm TV}
       \le C_{g,F,J,a}(\log\log N)^{-a},
       \qquad 0<a<1/2 .}
 \tag{QE17}
\]
The exact product radial/FK kernels and QE10 give the same
strict range for fixed local joint records and fixed
moment-weighted versions. Every window remains fixed in size.
No complete-exterior modulus is used in this proof.

## 5. Quantitative local odd endpoint coefficients

Let O and P be fixed local odd physical observables satisfying
CI18's subquartic envelopes. Their exact finite current marks
\(\tau_O,\tau_P\) have every fixed moment, uniformly in the
remote endpoint, by PR and QMC. CI20--CI22 give
\[
 \frac{\mu(O_0\phi_y)}{G(y)}
       =E_{\mathsf P^{0y}}\tau_O,\qquad
 \frac{\mu(O_0P_y)}{G(y)}
       =E_{\mathsf P^{0y}}\tau_O\tau_{P,y},
 \qquad
 \ell(O)=E_{\mathsf I}\tau_O .
 \tag{QE18}
\]
For sufficiently separated windows the two insertion supports
are disjoint; their complete stars are included before applying
QE17. Products of their fixed moments remain uniformly bounded
by Hölder and QMC's source-position-independent budgets.

Choose a TV exponent strictly larger than the desired one and
then a sufficiently high moment in QE10. Combining CI31 with
QE17--QE18 gives, for every \(0<a<1/2\),
\[
 \boxed{\begin{split}
 \sup_{|y|\ge N}
 \left|\frac{\mu(O_0\phi_y)}{G(y)}-\ell(O)\right|
       &\le C_{g,O,a}(\log\log N)^{-a},\\
 \sup_{|y|\ge N}
 \left|\frac{\mu(O_0P_y)}{G(y)}-\ell(O)\ell(P)\right|
       &\le C_{g,O,P,a}(\log\log N)^{-a}.
 \end{split}}
 \tag{QE19}
\]
The first line retains CI32; the second now has a paid rate.
These estimates are also uniform over entire fixed-support
envelope balls. More precisely, fix W,V and
\(\Psi_W=C\exp(t\sum_W|\phi|^s)\),
\(\Psi'_V=C'\exp(t'\sum_V|\phi|^{s'})\), with \(s,s'<4\).
The constants may be chosen uniformly for all measurable odd
\(|O|\le\Psi_W\), \(|P|\le\Psi'_V\). Choose the finite insertion
paths in CI19 once for each Walsh subset of W or V. Every radial
Walsh coefficient is bounded by its same fixed envelope, so the
PR/QMC high-moment bounds for the complete count marks are
uniform over these balls. The limiting coefficients \(\ell(O)\)
and \(\ell(P)\) are uniformly bounded by the same budgets.
No uniformity over growing supports or changing envelope
parameters is asserted.

For \(R_x=s_x-\ell_s\phi_x\), or more generally
\(R_x=O_x-\ell(O)\phi_x\), the two crossed one-ended ratios
and QE19 imply
\[
 \boxed{
 |\mu(R_0R_y)|
       \le C_{g,O,a}\,
          G(y)[\log\log( e^e+|y|_\infty)]^{-a},
               \qquad 0<a<1/2 .}
 \tag{QE20}
\]
The finitely many small separations are absorbed into the
constant using the fixed local moments and \(G(y)>0\).
The logarithmic expression is only a convenient positive
extension of the large-distance modulus. QE20 supplies a
quantitative covariance input for whole-field projection;
strong higher-moment field rates require the separate field
moment bounds and interpolation.

## 6. A stronger finite-window bulk comparison under the IIC

Return to QE9 with source map \(A=0+y\), while F and K are
fixed at any chosen locations. Its exact budget is
\[
 \mathcal D_K(0+y)
 =\frac{\beta}{G(y)}
   \sum_{\{a,b\}\in K}
       [G(a)G(y-b)+G(b)G(y-a)] .
 \tag{QE21}
\]
For this limit K is fixed before y tends to infinity. UD10
gives \(G(y-z)/G(y)\to1\) for every fixed z, in every
endpoint direction. Hence
\[
 \mathcal D_K(0+y)\longrightarrow
 \mathcal E_K:=
       \beta\sum_{\{a,b\}\in K}[G(a)+G(b)] .
 \tag{QE22}
\]
Unlike a uniform comparison before the endpoint limit, this
limiting budget uses only one ordinary root-to-window covariance.
If K is a fixed-size translate at distance r from zero, the
infrared upper bound gives \(\mathcal E_K\le C_g(1+r)^{-1}\).

CI12 passes both finite-window current laws in QE9 to their
IIC limits. The constants depend on the cardinalities of F,K,
not on their positions. We obtain
\[
 \boxed{
 \|\mathsf I|_{F,K}-\mathsf I|_F\otimes\mathsf P^0|_K\|_{\rm TV}
 \le C_{g,|F|+|K|,\theta}
        \min\{1,\mathcal C(F,K)+\mathcal E_K\}^{\theta},
       \qquad 0<\theta<1 .}
 \tag{QE23}
\]
Here \(\mathcal C\) is QE2 for the original infinite critical
correlations. An empty F is allowed, and gives the corresponding
one-window comparison with the vacuum law.

If F is fixed about the root and K is a distant fixed window,
QE23 is \(O(r^{-\eta})\) for every \(\eta<1\). It applies
to local amplitude/FK records by their exact kernels, with
the physical source kernel at the root and the ordinary
kernel in the bulk. For uniformly moment-bounded local tests,
QE10 again preserves every strict exponent below one.

The own-sign IIC and the positive odd-probe IICs of OS are
bounded positive local endpoint tilts of this law, with a
positive normalizer and their exact changed radial kernel.
Adjoining that endpoint star to F transfers QE23 at the
same strict range. The tilt is not dropped or replaced by
its mean before this comparison.

## 7. Quantitative ordinary bulk averages, including at the root

Let f be a fixed local function of raw counts, amplitudes
and internal FK bonds, with all fixed moments uniformly
under the ordinary and IIC local laws. Fixed bounded local
functions and the polynomial/subquartic classes from QE10
are examples. Write \(f_u\) for its translate and
\(m_f=E_{\nu^0}f\). Windows that contain the root retain the
IIC source radial exponent; there are only finitely many
such translated windows for a fixed f.

QE23 with empty F, followed by the moment reserve, gives
\[
 |E_{\mathsf I}f_u-m_f|
                    \le C_{g,f,\eta}(1+|u|_\infty)^{-\eta},
                    \qquad 0<\eta<1.
 \tag{QE24}
\]
The notation \(E_{\mathsf I}\) includes the exact local lift
when f uses amplitudes or FK bonds.

For two translates, use whichever window is farther from
the root as the bulk window in QE23. Compare its ordinary
law with its actual IIC marginal by QE24. The vacuum
cross-window term costs the square of the physical
two-point upper bound. With a moment reserve, for every
\(0<\eta<1\),
\[
 \boxed{
 |\operatorname{Cov}_{\mathsf I}(f_u,f_v)|
 \le C_{g,f,\eta}\left[
       (1+|u-v|_\infty)^{-2\eta}
       +(1+\max\{|u|_\infty,|v|_\infty\})^{-\eta}
                         \right].}
 \tag{QE25}
\]
If the two windows overlap, or both meet the root collar,
the uniform second moments give the same displayed bound
after enlarging the constant. No translation invariance
of the IIC has been assumed.

For any finite set V of distinct sites outside \(B_N\),
with the fixed observation collar absorbed into N, summing
QE24--QE25 yields
\[
 E_{\mathsf I}\left|
       \frac1{|V|}\sum_{u\in V}f_u-m_f\right|^2
 \le C_{g,f,\eta}
       \left[|V|^{-2\eta/3}+(1+N)^{-\eta}\right].
 \tag{QE26}
\]
For the separation term, the sum of
\((1+|u-v|)^{-2\eta}\) over any M distinct lattice sites is
at most \(C M^{1-2\eta/3}\), since \(2\eta<3\).
The squared mean bias is bounded by \(C(1+N)^{-2\eta}\).

There is also a direct estimate for a box centered at the
source. The two terms in QE25 sum over \(B_R^2\) to
\(O(R^{6-2\eta})\) and \(O(R^{6-\eta})\), respectively.
The latter follows by grouping pairs according to the
larger distance to zero. QE24 gives a mean bias
\(O(R^{-\eta})\). Therefore
\[
 \boxed{
 E_{\mathsf I}\left|
       \frac1{|B_R|}\sum_{u\in B_R}f_u-m_f\right|^2
                   \le C_{g,f,\eta}R^{-\eta},
              \qquad R\ge2,\quad0<\eta<1 .}
 \tag{QE27}
\]
This is ordinary bulk averaging under the nonstationary
one-ended current law; the limiting mean is the ordinary
critical mean, not a prior radial moment.

For a bounded quasilocal f with fixed local approximants
\(f^{[L]}\) satisfying
\(\delta_L=\|f-f^{[L]}\|_\infty\to0\), averaging and
subtracting the ordinary mean give the explicit two-budget
consequence
\[
 \left\|\frac1{|B_R|}\sum_{u\in B_R}f_u-E_{\nu^0}f
                    \right\|_{L^2(\mathsf I)}
 \le 2\delta_L+C_{g,f^{[L]},\eta}R^{-\eta/2}.
 \tag{QE28}
\]
First send R to infinity, then L. A power rate for a
complete quasilocal mark requires additional control of the
local constants as L grows and is not inferred here.
This averaging statement does not replace an average over
only a randomly selected FK cluster.

## 8. What remains separate

QE9 is a sourced **finite-window** factorization theorem.
Its exact response budget pays arbitrary source multiplicities
and arbitrary positions of the other window. It is stronger
than simply applying the sourceless CMC theorem to a sourced
law. Conversely, it does not contain a bound uniform in the
cardinality of a growing exterior record.

The endpoint theorem recovers one current only after a
fixed-dimensional deconvolution with the actual vacuum noise.
There is no assertion that arbitrary color information can
be read off from the total current. Rooted tail triviality,
full-exterior endpoint mixing, and concentration of the
distinct raw-pair splitting variable remain separate questions.

The fixed-g constants are not uniform as g tends to zero or
infinity. The local-IIC and odd-observable rates do not compare
different critical priors or different physical mesh sizes.
The original fixed pure-power normalization and complete
non-Gaussian conformal-limit target remain open.

[QMC]: quartic-multisource-comparison.md
[QSI]: quartic-source-cluster-intrusion.md
[UD]: unrestricted-source-decoupling.md
[QC]: quartic-splitting-concentration.md
[CI]: quartic-current-limit-identification.md
[PR]: pinned-current-physical-response.md
[OS]: odd-source-exterior-comparison.md
[CMC]: https://github.com/TheorySwampland/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/connected-mark-concentration.md
