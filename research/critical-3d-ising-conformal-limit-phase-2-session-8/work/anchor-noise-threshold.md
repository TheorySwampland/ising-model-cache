# A sharp source window for scalar anchors and the noise at its boundary

Date: 2026-10-28 (America/Los_Angeles). Second direction-8 exploration
batch, starting from main
b5775d1ec486153a2fba37a7ec23cbb7b6e922b5.
The complete unit ENTRY.md was reread. All laws below are constructed
from the prescribed critical nearest-neighbor Ising free state.
These are exploratory written proofs, not independently reviewed
results or a claim of literature novelty.

## 1. Outcome, prior inputs, and the distinction being tested

The existing session-2 scalar-decimation manuscript proves that
moving the total source of each L-cell to one actual anchor spin has
an original-state Gaussian discrepancy with variance proxy

\[
 C L^3\sum_x w_x^2.
 \tag{AS1}
\]

Its source map, flow proof, fixed-moment transfer, and source-experiment
entropy bounds are prior results, specifically SD1--SD18 in
[the scalar-decimation note][sd]. This note does not count them as
new. The fixed-density conditional white-noise mechanism is also
already developed in [the checkerboard-noise note][cb], CB17--CB27.

The new statements concern the **necessity** of the L-cubed budget
and its boundary for an increasing anchor spacing. With smooth
physical sources, let

\[
 \delta_a=b_a^2 a^{-3}L(a)^3.
 \tag{AS2}
\]

Assume that \(b_a^2a^{-3}\to0\) and the physical cell size
\(aL(a)\to0\). For the exact cell-integrated source, the following
are proved below:

1. For every fixed nonzero real Schwartz test, the canonical coupled
   original/anchor source difference tends to zero in probability
   if and only if \(\delta_a\to0\). In that case it tends to zero in
   every fixed \(L^p\). Sufficiency is inherited from AS1; necessity
   follows from the actual independent anchor noises conditional
   on their complement, with no critical exponent or mixing rate.
2. For odd L and cells centered on their anchors, an infrared
   cancellation gives
   \[
   |\operatorname{Cov}(X_a,Y_{a,L}-X_a)|
      \le C_f\,\delta_a/L.
   \tag{AS3}
   \]
   Along \(L\to\infty\), the anchor field has an excess variance at
   least \((\bar v\int f^2-o(1))\delta_a\), where
   \(\bar v=E_\mu\operatorname{sech}^2(\beta_c\sum_{y\sim0}\sigma_y)>0\).
   Thus a nonvanishing budget is also a real obstruction to matching
   the second moments of these two marginal observables.
3. At \(\delta_a\to\kappa>0\), the conditionally centered anchor
   noise has white-Gaussian cylinder limits of covariance
   \(\kappa\bar v\int fg\), asymptotically independent of all bounded
   complement-measurable observables. This is the growing-period
   version of the existing checkerboard mechanism.

The result fixes the permissible sampling error in an actual coarse
representation. It does not compare the retained critical laws at
different physical scales or produce a strict RG contraction.

## 2. Exact centered-cell source map

For definiteness take odd integers \(L\ge3\), put

\[
 C_L=\{-(L-1)/2,\ldots,(L-1)/2\}^3,\qquad
 B_z=Lz+C_L,\qquad o_z=Lz.
 \tag{AS4}
\]

The cells partition the original lattice. Centering is only needed
for AS3 and the marginal variance separation. The finite-energy
necessity argument works for corner-anchored cells as well.

Let \(f\in\mathcal S(\mathbb R^3)\) be real and write

\[
 \begin{aligned}
 X_a(f)&=b_a\sum_x f(ax)\sigma_x,\\
 s_{a,L,z}(f)&=\sum_{r\in C_L}f(a(Lz+r)),\\
 \bar f_{a,L,z}&=L^{-3}s_{a,L,z}(f),\\
 Y_{a,L}(f)&=b_a\sum_z s_{a,L,z}(f)\sigma_{Lz},\\
 R_{a,L}(f)&=Y_{a,L}(f)-X_a(f).
 \end{aligned}
 \tag{AS5}
\]

All sums are absolutely convergent at each fixed \(a,L\).
The exact coefficient is a cell sum, not a point-sampled
replacement. The law of the anchor spins is the true marginal
\((\sigma_{Lz})_*\mu\).

Write \(\varepsilon=aL\). Uniform Riemann-sum and mean-value estimates
for Schwartz functions give, when \(\varepsilon\to0\),

\[
 \varepsilon^3\sum_z\bar f_{a,L,z}\bar g_{a,L,z}\longrightarrow\int fg,
 \qquad
 \sup_z|\bar f_{a,L,z}|\le\|f\|_\infty,
 \qquad
 \varepsilon^3\sum_z|\bar f_{a,L,z}|^p\le C_{p,f}.
 \tag{AS6}
\]

For example, the difference between \(\bar f_{a,L,z}\) and
\(f(\varepsilon z)\) is bounded by \(\sqrt3\varepsilon\) times a
local supremum of \(|\nabla f|\). Polynomially weighted suprema
make its sampled \(L^p\) sum uniformly summable. This proves AS6
without a relation between the rates of \(a\) and \(L\) beyond
\(\varepsilon\to0\).

## 3. The paid upper bound

SD6 bounds the finite-cell Neumann Green diagonal uniformly at
every possible anchor, so the same SD7--SD9 proof applies to AS4.
For \(Q_a(f)=a^3\sum_x f(ax)^2\),

\[
 E_\mu e^{tR_{a,L}(f)}
 \le \exp\left\{\frac{29}{2\beta_c}t^2\delta_a Q_a(f)\right\},
 \qquad Q_a(f)\longrightarrow\int f^2.
 \tag{AS7}
\]

Spin flip centers \(R\). Thus

\[
 \|R_{a,L}(f)\|_p\le C_{p,f}\sqrt{\delta_a},
 \qquad
 \operatorname{Var}R_{a,L}(f)
       \le(29/\beta_c)\delta_a Q_a(f).
 \tag{AS8}
\]

This is the inherited sufficient condition. At pressure
normalization, the existing uniform exponential moments of \(X_a\)
and AS7 also give uniform moments of \(Y_{a,L}\) whenever
\(\sup_a\delta_a<\infty\). Hölder and product telescoping then
transfer all mixed moments if \(\delta_a\to0\), as already done
in SD10--SD12.

## 4. Finite energy supplies the matching necessary scale

Let \(A_L=L\mathbb Z^3\) and
\(\mathcal G_L=\sigma(\sigma_x:x\notin A_L)\). No two anchors are
nearest neighbors. The original DLR equations therefore imply

\[
 \mu(d\sigma_{A_L}\mid\mathcal G_L)
 =\bigotimes_{z\in\mathbb Z^3}
   \frac{\exp(H_z\sigma_{Lz})}{2\cosh H_z},
 \quad
 H_z=\beta_c\sum_{y\sim Lz}\sigma_y.
 \tag{AS9}
\]

This follows first for every finite set of anchors by conditioning
on all other spins. Its local fields depend only on \(\mathcal G_L\),
so conditioning down to that sigma algebra leaves the finite product
unchanged. The finite products identify the full conditional law.

Set

\[
 m_z=\tanh H_z,\quad v_z=1-m_z^2,\quad
 v_*=\operatorname{sech}^2(6\beta_c)\le v_z\le1,\quad
 \xi_z=\sigma_{Lz}-m_z.
 \tag{AS10}
\]

The conditional noise in the discrepancy is exactly

\[
 R-E[R\mid\mathcal G_L]=\sum_z d_z\xi_z,\qquad
 d_z=b_a\{s_{a,L,z}(f)-f(aLz)\}.
 \tag{AS11}
\]

Consequently

\[
 \begin{aligned}
 \operatorname{Var}R
 &\ge E\operatorname{Var}(R\mid\mathcal G_L)
   =\bar v\sum_z d_z^2,\\
 \bar v&=E_\mu v_0\in[v_*,1].
 \end{aligned}
 \tag{AS12}
\]

Translation invariance justifies the equality. If \(L\to\infty\)
and \(aL\to0\), then AS6 gives

\[
 \frac{\sum_zd_z^2}{\delta_a}
 =\varepsilon^3\sum_z
       \{\bar f_{a,L,z}-L^{-3}f(\varepsilon z)\}^2
 \longrightarrow\int f^2.
 \tag{AS13}
\]

Thus the factor \(L^3\) in the original-state discrepancy variance
cannot be replaced by an asymptotically smaller factor uniformly
for these smooth sources.

### Necessity in probability, without an integrability assumption

A variance lower bound alone would not exclude convergence in
probability. The exact conditional product does.

Suppose that \(R_{a,L}(f)\to0\) in probability for a nonzero f,
but that \(\delta_a\not\to0\). Pass to a sequence on which
\(\delta_a\ge\eta>0\). The assumption \(b_a^2a^{-3}\to0\)
forces \(L\to\infty\) on this sequence. Put

\[
 c_z=d_z/\sqrt{\delta_a}
   =\varepsilon^{3/2}
       \{\bar f_{a,L,z}-L^{-3}f(\varepsilon z)\}.
 \tag{AS14}
\]

Then \(\max_z|c_z|\to0\) and \(\sum_zc_z^2\to\int f^2>0\).
For a Bernoulli spin of mean m and variance v, centering does not
change the characteristic-function modulus and

\[
 |E e^{itc(\sigma-m)}|^2=1-v\sin^2(tc).
 \tag{AS15}
\]

For fixed nonzero t and sufficiently small a, all \(|tc_z|\le1\).
Using \(\sin^2 u\ge u^2/2\) there, AS9--AS10 imply

\[
 \left|E e^{itR/\sqrt{\delta_a}}\right|
 \le
 \exp\left\{-\frac{v_*t^2}{4}\sum_zc_z^2\right\}
 \longrightarrow_{\rm limsup}
 \exp\left\{-\frac{v_*t^2}{4}\int f^2\right\}<1.
 \tag{AS16}
\]

The complement-measurable conditional mean of R only contributes
a phase of modulus one. Since \(1/\sqrt{\delta_a}\le1/\sqrt\eta\),
the assumed convergence of R in probability would make the
left side tend to one. This contradiction proves

\[
 \boxed{
 R_{a,L}(f)\to0\text{ in probability}
 \quad\Longleftrightarrow\quad
 \delta_a\to0
 }
 \tag{AS17}
\]

under the stated hypotheses. AS8 gives the stronger fixed-\(L^p\)
convergence in the affirmative case. The argument allows
\(\delta_a\) to diverge on the contradicting sequence.

## 5. Centered cells also separate the marginal second moments

The necessity in AS17 concerns a specified coupling. Here an
additional cancellation shows that a nonzero budget cannot be
hidden merely by changing that coupling when mixed moments are
part of the required comparison.

The genuine zero-field infrared bound, passed to this critical
free state, gives a spectral density for
\(G(x)=E_\mu\sigma_0\sigma_x\) satisfying

\[
 0\le\widehat G(k)\le C\lambda(k)^{-1},\qquad
 \lambda(k)=4\sum_{j=1}^3\sin^2(k_j/2).
 \tag{AS18}
\]

There is no critical zero-momentum atom. The precise passage from
the torus bound is recorded in this unit's
[infrared coordinate note][ic] and in the cited primary source,
ADCS (3.14)--(3.19). AS18 is used only for the original zero-field
state, not for arbitrary fields or records.

For a Schwartz f define the smooth function

\[
 U_a(t)=\sum_{x\in\mathbb Z^3}G(x)f(ax+t).
 \tag{AS19}
\]

For each fixed multi-index \(\alpha\), AS18 and Poisson summation
give

\[
 \sup_t|\partial^\alpha U_a(t)|\le C_{\alpha,f}a^{-2},
 \qquad 0<a\le1.
 \tag{AS20}
\]

Here are details of the bound. The lattice Fourier transform of
\(x\mapsto\partial^\alpha f(ax+t)\) is, apart from the Fourier
normalization, an alias sum
\[
 a^{-3}\sum_{n\in\mathbb Z^3}
 e^{i(k+2\pi n)\cdot t/a}
 \widehat{\partial^\alpha f}((k+2\pi n)/a).
\]
Its absolute value is uniform in t. Integrating the central term
against \(C|k|^{-2}\) and setting \(k=aq\) gives
\(Ca^{-2}\int |q|^{-2}|\widehat{\partial^\alpha f}(q)|\,dq\).
The integral is finite in dimension three. The remaining alias
terms are bounded by an arbitrarily large power of a using
Schwartz decay; \(\lambda^{-1}\) is integrable on the Brillouin
zone. This proves AS20 and justifies differentiation.

Using translation invariance and AS5,

\[
 \operatorname{Cov}(X_a,R_{a,L})
 =b_a^2\sum_z\sum_{r\in C_L}
  f(a(Lz+r))\{U_a(aLz)-U_a(a(Lz+r))\}.
 \tag{AS21}
\]

Taylor-expand U at \(t_z=aLz\). The linear part contains
\(\sum_{r\in C_L}r f(t_z+ar)\). Because the cell is centered,
\(\sum_r r=0\), and
\[
 \left|\sum_r r f(t_z+ar)\right|
 \le a\sum_r|r|^2\sup_{t_z+aC_L}|\nabla f|
 \le C aL^5\sup_{t_z+aC_L}|\nabla f|.
\]
The quadratic remainder is at most
\(C a^2L^5\sup_{t_z+aC_L}|f|\) times the supremum of
the second derivatives of U. Apply AS20 to both terms. For
\(\varepsilon=aL\le1\), the sum over z of the indicated local
suprema of f and its gradient is \(O_f(\varepsilon^{-3})\).
Therefore

\[
 \boxed{
 |\operatorname{Cov}(X_a,R_{a,L})|
 \le C_f b_a^2 L^5(aL)^{-3}
 =C_f b_a^2 a^{-3}L^2=C_f\delta_a/L.
 }
 \tag{AS22}
\]

The centering of the source cells is substantive: it removes the
first spatial moment. No pointwise decay theorem for G and no
unknown critical exponent is used.

Now
\[
 \operatorname{Var}Y_{a,L}-\operatorname{Var}X_a
 =\operatorname{Var}R_{a,L}
       +2\operatorname{Cov}(X_a,R_{a,L}).
\]
Combining AS8, AS12--AS13, and AS22 yields, whenever \(L\to\infty\)
and \(aL\to0\),

\[
 \boxed{
 \bar v\int f^2
 \le\liminf\frac{\operatorname{Var}Y_{a,L}-\operatorname{Var}X_a}
                         {\delta_a}
 \le\limsup\frac{\operatorname{Var}Y_{a,L}-\operatorname{Var}X_a}
                         {\delta_a}
 \le\frac{29}{\beta_c}\int f^2 .
 }
 \tag{AS23}
\]

In particular, if \(\delta_a\to\kappa\in(0,\infty)\), the variance
difference has positive liminf at least \(\kappa\bar v\int f^2\).
At pressure normalization both source families have uniform
exponential moments by AS7 and the existing source envelope.
They therefore cannot converge to the same scalar marginal law
along a common subsequence: such convergence would force matching
second moments. This is a statement about this over-sparse
representation, not a failure of the original scaling-limit target.

## 6. The surviving conditional noise is Gaussian white noise

Assume now \(L\to\infty\), \(\varepsilon=aL\to0\), and define

\[
 N_{a,L}(f)
 =\frac{Y_{a,L}(f)-E[Y_{a,L}(f)\mid\mathcal G_L]}
        {\sqrt{\delta_a}}
 =\varepsilon^{3/2}\sum_z\bar f_{a,L,z}\xi_z.
 \tag{AS24}
\]

The normalizer b cancels. AS24 is the triangular, increasing-period
analogue of CB17. Its conditional covariance is

\[
 V_{a,L}(f,g)
 =\varepsilon^3\sum_z\bar f_{a,L,z}\bar g_{a,L,z}v_z.
 \tag{AS25}
\]

The local function \(v_x=\operatorname{sech}^2
(\beta_c\sum_{y\sim x}\sigma_y)\) is even. ADCS Proposition A.1(2)
proves mixing of the free state on even local functions; in
particular
\[
 \omega(L):=\sup_{|x|\ge L}|\operatorname{Cov}(v_0,v_x)|\to0.
\]
This input suffices; no summable rate or exponent is needed.
For \(q_z=\bar f_{a,L,z}\bar g_{a,L,z}\), the diagonal and
off-diagonal terms give

\[
 \operatorname{Var}V_{a,L}(f,g)
 \le C_{f,g}\{\varepsilon^3+\omega(L)\}.
 \tag{AS26}
\]

Indeed \(\varepsilon^6\sum_zq_z^2=O(\varepsilon^3)\);
all distinct anchors are at distance at least L; and
\(\varepsilon^3\sum_z|q_z|\) is bounded. Translation invariance
and AS6 identify the expectation. Since V is deterministically
bounded, it follows in every finite \(L^p\) that

\[
 V_{a,L}(f,g)\longrightarrow\bar v\int fg.
 \tag{AS27}
\]

For \(F=\sum_{j=1}^k t_jf_j\), the conditional independence in AS9
and the uniformly bounded third derivatives of the single-spin
log characteristic function near zero give

\[
 \log E[e^{iN_{a,L}(F)}\mid\mathcal G_L]
 =-\tfrac12 V_{a,L}(F,F)
       +O_F\!\left(\varepsilon^{9/2}
                        \sum_z|\bar F_{a,L,z}|^3\right)
 =-\tfrac12 V_{a,L}(F,F)+O_F(\varepsilon^{3/2}).
 \tag{AS28}
\]

For sufficiently small \(\varepsilon\), all arguments lie in a
common zero-free complex strip for \(\cosh(H_z+\cdot)\), uniformly
over real \(H_z\); hence the logarithms and the cubic remainder are
legitimate. Infinite sums follow from absolute summability.
AS27--AS28 prove convergence in every finite \(L^p\) of the
conditional characteristic function to
\[
 \exp\{-\tfrac12\bar v\int F^2\}.
 \tag{AS29}
\]

In particular, for any \(\mathcal G_L\)-measurable \(Z_a\) with
\(|Z_a|\le1\),
\[
 E[Z_a e^{iN_{a,L}(F)}]
 -E[Z_a]\exp\{-\tfrac12\bar v\int F^2\}\longrightarrow0.
 \tag{AS30}
\]
This proves all finite-dimensional Gaussian limits and stable
independence from the varying complement sigma algebras. Conditional
Hoeffding gives uniform moments of every fixed collection of N's.
One can use the standard Schwartz tightness step already recorded
in CB19--CB21 to promote this to a white-noise distributional
limit; the cylinder and moment statements AS28--AS30 suffice for
the conclusions here.

At \(\delta_a\to\kappa>0\), set
\(M_{a,L}=E[Y_{a,L}\mid\mathcal G_L]\).
Along any convergent cylinders of \((X_a,M_{a,L})\),
\[
 (X_a,M_{a,L},Y_{a,L}-M_{a,L})
 \ \Longrightarrow\
 (\Phi,M,\sqrt{\kappa\bar v}\,W),
 \tag{AS31}
\]
where W is standard white Gaussian noise independent of \((\Phi,M)\).
To include \(X_a\) in this factorization, replace it by its
\(\mathcal G_L\)-conditional mean. Its conditional residual variance is
\[
 \bar v b_a^2\sum_z f(aLz)^2
 =O_f(\delta_a L^{-6})\to0.
 \tag{AS32}
\]
Then AS30 applies to the joint characteristic function. Uniform
moments at pressure normalization also transfer mixed moments.

The predictor M in AS31 depends on the complement of the anchors.
It is not an available scalar coordinate of the retained anchor
law. AS31 is not an algorithm for subtracting an independent noise
sample or a proof that the predictor law converges. The Gaussian
factor explains a sampling boundary; it does not identify the
long-range critical field.

## 7. Pressure and candidate-power forms of the sharp window

For \(b_a=P^{-1}(a^3)\), the existing magnetic pressure lower bound
gives \(b_a\le Ca^{9/4}\), hence \(b_a^2a^{-3}\to0\).
The exact criterion AS17 is

\[
 L(a)^3\,\frac{b_a^2}{P(b_a)}\to0,
 \quad\text{equivalently}\quad
 L(a)=o\!\left((a^3/b_a^2)^{1/3}\right).
 \tag{AS33}
\]

This is the sufficient window already appearing in the
[decimation-pressure note][bdp], now shown necessary for canonical
coupled source approximation and, for centered cells, for matching
all required moments. The explicit \(L=o(a^{-1/2})\) window remains
a sufficient consequence of the known pressure bound; it is not
asserted to be the optimal power of a without knowing b.

For a hypothetical fixed normalization \(b_a=c a^{3-\Delta}\),
with any fixed \(\Delta<3/2\), AS33 becomes

\[
 L(a)=o(a^{-1+2\Delta/3}).
 \tag{AS34}
\]

This is a conditional formula for the sampling window, not a proof
of an exponent or tightness at that normalization.

At a finite nonzero budget, critical magnetization continuity
also shows that the threshold is mesoscopic. Indeed,
\[
 (aL)^3=\delta_a(a^3/b_a)^2
       =\delta_a\{P(b_a)/b_a\}^2\to0
\]
when \(\delta_a\) is bounded, because \(P(h)/h\to0\).
Thus the positive variance defect in AS23 occurs while the
physical cell size still tends to zero. Merely requiring
vanishing physical cells is insufficient for source faithfulness.

## 8. Consequences for the direction-8 gate

The scalar map already has a paid exact action at every fixed
period and a source decoder. AS17 and AS23 specify a genuine
restriction on how fast its terminal period may grow. Choosing a
more aggressive sampling schedule cannot be justified by improved
source Taylor order: independent original spins leave a variance
defect at that schedule.

Inside the sharp window, the strong retained law remains to be
controlled. Outside it, even a successful contraction argument
for an over-sparse anchor representation would have to account
for its extra source noise before transferring conclusions to
the original field. No contraction, fixed amplitude, positive
non-Gaussian defect, or conformal covariance is obtained here.

## Sources and provenance

- [Session-2 scalar decimation][sd], SD1--SD18: exact cell-integrated
  source map and the prior Gaussian flow bound, including constant
  29. Those results supply AS7--AS8; their proofs are not re-audited.
- [Session-2 checkerboard noise][cb], CB3, CB17--CB27: the preexisting
  fixed-density conditional product/noise/counterterm mechanism.
  AS24--AS32 extend that mechanism to increasing spacing and connect
  it to the nonvanishing scalar-sampling budget.
- [This unit's infrared coordinates][ic]: the recorded zero-field
  signed infrared input and critical-state passage.
- Aizenman--Duminil-Copin--Sidoravicius,
  [arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3),
  equations (3.14)--(3.19), Proposition A.1(2), and Appendix B:
  the critical infrared passage, even-local mixing, and the
  continuity/uniqueness input. The even-local mixing statement was
  opened directly for this continuation.
- [Decimation pressure][bdp], BDP15--BDP18: the already paid pressure
  lower bound, source/volume conversion, and sufficient period
  window. Its primary magnetic input is Duminil-Copin--Tassion.

AS12--AS17 and AS20--AS23 are the new necessity and marginal
variance-separation arguments. The complete original model and the
specified observable comparison remain fixed throughout.

[sd]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-scalar-decimation.md
[cb]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/checkerboard-noise.md
[bdp]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-decimation-pressure.md
[ic]: infrared-average-coordinates.md
