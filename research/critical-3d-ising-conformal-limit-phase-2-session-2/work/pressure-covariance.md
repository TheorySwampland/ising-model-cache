# Subquadratic sources: contact removal, covariance powers, and spectral consequences

Date: 2026-10-27. Exploration continuation from commit b3219edd59dd20d99f217498b63801de0d3044fd. All statements concern the original critical nearest-neighbor free Ising state or its specified tangents. The magnetic-pressure and boundary-entropy hypotheses below are not proved here. The full original proposition remains open.

## 1. Results and hypothesis ledger

This note develops consequences of the scalar inputs introduced in [pressure-scaling.md](pressure-scaling.md) and [pressure-entropy-criterion.md](pressure-entropy-criterion.md).

Write P(h)=p(beta_c,h)-p(beta_c,0), with h directly in the Gibbs exponential. The first additional model premise is

\[
P(h)\le A_+h^p\quad(0<h\le h_0),\qquad 1<p<2.
\tag{PC1}
\]

Enlarge A_+ if necessary to make this true for all h>=0, using P(h)<=h. Set

\[
s=\frac3p,\qquad
\Delta=3-\frac3p,\qquad
\alpha=\frac6p-3=3-2\Delta,\qquad
\beta=2\Delta=3-\alpha.
\tag{PC2}
\]

Thus 0<alpha<3 and 0<beta<3. The target interval 1/2<Delta<1 corresponds to 6/5<p<3/2.

Take b_a=c a^s, with one fixed c>0. The arbitrary-source pressure inequality already proved in source-growth gives

\[
\log\mathbb E e^{t\Phi_a(f)}
 \le K|t|^p\|f\|_{p,a}^p,\qquad
\Phi_a(f)=b_a\sum_x\sigma_x f(ax),\qquad
\|f\|_{p,a}^p=a^3\sum_x|f(ax)|^p.
\tag{PC3}
\]

It provides tightness and convergence of every mixed Schwartz moment along every convergent field subsequence. Every tangent then satisfies

\[
\log\mathbb E e^{t\Phi(f)}
 \le K|t|^p\|f\|_p^p.
\tag{PC4}
\]

The additional scalar assumptions used for lower bounds are

\[
P(h)\ge A_-h^p\quad(0<h\le h_0),\qquad
D:=\sup_{R\ge1}d_R<\infty,
\tag{PC5}
\]

where d_R is exactly the relative entropy of the block sum in PE3/BP3: plus boundary on B_(2R), observed through S_(B_R), relative to the infinite free-state block-sum law. These are the two-sided pressure and bounded scalar-entropy assumptions PE9 and PE3.

The main conclusions are:

* (PC1) alone gives the actual lattice susceptibility bound chi_R<=C R^alpha. At the pure-power normalization it gives a uniform O((epsilon+a)^alpha) bound on every fixed-order collision tube in a compact set, so all limiting contact terms vanish.
* (PC4) makes the field continuous from L^p into every fixed L^r of the probability space. Its positive covariance displacement measure obeys kappa(B_R(z))<=C R^alpha uniformly in z.
* Adopting the named frozen radial-covariance/regular-hierarchy inputs from pressure-rotation-bridge gives C_0(r)<=C r^(-2Delta) at every radius.
* With (PC5) as well, the original lattice chi_R and each continuum radial C_0(r) have matching power upper and lower bounds. This is comparability, not exact scale covariance.
* If Delta>1/2, the temporal covariance chain is summable. The heat-sandwiched point insertion is a bounded operator with norm O(t^(-Delta)); the logarithmic-chain cutoff is unnecessary under these stronger hypotheses.
* With both sides of the covariance power, a nonnegative compact one-field OS vector has low-energy spectral mass comparable to epsilon^(2Delta). This sector has no positive energy gap.

Clustering is addressed separately by the root's association argument. Neither this note nor that argument proves uniqueness of the field tangent or special conformal covariance.

## 2. An actual lattice susceptibility power and uniform collision control

### 2.1 Susceptibility upper bound directly from pressure

For any finite lattice set A, source-growth gives

\[
\log\mathbb E e^{tS_A}\le |A|A_+|t|^p,
\qquad S_A=\sum_{x\in A}\sigma_x.
\tag{PC6}
\]

Spin flip makes S_A symmetric. With t=(A_+|A|)^(-1/p), the inequalities cosh u>=1+u^2/2 and (PC6) imply

\[
\operatorname{Var}(S_A)
 \le2(e-1)(A_+|A|)^{2/p}.
\tag{PC7}
\]

For B_R=[-R,R]^3 intersected with Z^3 and chi_R=sum_(z in B_R)G(z), positivity gives

\[
\operatorname{Var}(S_{B_{2R}})
 =\sum_{x,y\in B_{2R}}G(y-x)
 \ge |B_R|\chi_R.
\tag{PC8}
\]

For each first label x in B_R, the second labels x+B_R are contained in B_(2R). Combining (PC7)--(PC8) proves

\[
\boxed{\chi_R\le C R^\alpha,\qquad R\ge1.}
\tag{PC9}
\]

This is a bound in the original infinite-volume lattice state. No tangent, radiality theorem, scale invariance, or covariance exponent is assumed in its proof.

If (PC5) also holds, apply PE1 with b=R^(-3/p), r=floor(R/3), and Q=R^3b^2 chi_R=R^(-alpha)chi_R. For large R,

\[
A_-\le R^3P(b)\le C\sqrt{DQ}+\frac12Q.
\]

Solving this quadratic inequality gives

\[
Q\ge\left(\sqrt{C^2D+2A_-}-C\sqrt D\right)^2>0.
\]

Adjusting constants for the finitely many smaller radii, where chi_R>=G(0)=1, proves

\[
\boxed{c_\chi R^\alpha\le\chi_R\le C_\chi R^\alpha
       \quad(R\ge1)}
\tag{PC10}
\]

under (PC1) and (PC5). This does not assert a pointwise lattice lower bound in every direction.

### 2.2 Covariance mass at short lattice separations

For b_a=c a^(3/p), define the positive displacement measure

\[
\kappa_a=b_a^2a^{-3}\sum_{z\in\mathbb Z^3}G(z)\delta_{az}.
\tag{PC11}
\]

It gives the exact lattice covariance through

\[
\mathbb E\Phi_a(f)\Phi_a(g)
 =a^3\sum_x f(ax)\int\kappa_a(dz)g(ax+z).
\]

For a<=1 and R>0, comparison of a Euclidean ball with a maximum-norm lattice box and (PC9) give

\[
\boxed{\kappa_a(B_R(0))\le C(R+a)^\alpha.}
\tag{PC12}
\]

For R<a use the box of radius one. The actual diagonal atom has weight b_a^2a^(-3)G(0)=c^2a^alpha, which tends to zero. Equation (PC12) additionally rules out accumulation of nearby off-diagonal covariance into a contact atom.

### 2.3 All fixed moment collision tubes vanish uniformly

For even n=2m, let the positive labelled lattice moment measure be

\[
M_{n,a}
 =b_a^n\sum_{x_1,\ldots,x_n}
 \mathbb E\!\left[\prod_{i=1}^n\sigma_{x_i}\right]
       \delta_{(ax_1,\ldots,ax_n)}.
\tag{PC13}
\]

The zero-field Ising pairing bound, including repeated labels, bounds this measure by the sum of covariance-product measures over perfect matchings. Odd moment measures vanish. Fix a compact physical set K and distinct labels i,j. Then for 0<a<=1 and 0<=epsilon<=1,

\[
\boxed{
M_{2m,a}\!\left(
 K^{2m}\cap\{|y_i-y_j|\le\epsilon\}\right)
 \le C_{m,K}(\epsilon+a)^\alpha.}
\tag{PC14}
\]

Here y_i are the physical coordinates of the measure.

To prove it, consider one matching.

* If i and j are paired, sum its covariance over first labels in K and second labels at physical distance at most epsilon. There are at most C_K a^(-3) first labels; (PC9) bounds the displacement sum by C((epsilon+a)/a)^alpha. Multiplication by b_a^2=c^2a^(alpha+3) gives C_K(epsilon+a)^alpha.
* If i and j belong to different pairs, first sum the partner of each. For every first label in K,

\[
b_a^2\sum_{y:\,ay\in K}G(y-x)\le C_Ka^3.
\tag{PC15}
\]

This follows from (PC9) on a box of radius O_K(1/a). The two partner sums give C_Ka^6. The number of remaining close pairs is at most C_Ka^(-6)(epsilon+a)^3, so this contribution is at most C_K(epsilon+a)^3. Because 0<alpha<3 and epsilon+a<=2, it is bounded by a constant times (epsilon+a)^alpha.

Every other covariance pair has uniformly bounded total mass on K times K. Summing the finitely many matchings proves (PC14).

Local mass bounds and all-product-test moment convergence identify the limiting Radon moment measures. Apply (PC14) to continuous majorants supported in a slightly larger compact set and slightly wider tube, then pass to the limit. Every tangent satisfies

\[
M_{2m}\!\left(
 K^{2m}\cap\{|y_i-y_j|<\epsilon\}\right)
 \le C'_{m,K}\epsilon^\alpha.
\tag{PC16}
\]

Let epsilon decrease to zero. Every partial collision diagonal has zero moment measure; a finite union handles all pair collisions.

Thus contact removal under (PC1) is paid before taking the continuum limit. It does not require the frozen Gaussian contact decomposition or positivity of a deconvolved residual law.

## 3. The continuum source bound and covariance measure

Let Phi be a stationary spin-flip-symmetric tangent satisfying (PC4). The same cosh argument gives

\[
\boxed{
\mathbb E\Phi(f)^2
 \le B_pK^{2/p}\|f\|_p^2,\qquad B_p=2(e-1).}
\tag{PC17}
\]

Chernoff optimization, as in PS6--PS7, also gives for each finite r>=1

\[
\|\Phi(f)\|_{L^r(\mathbb P)}
 \le C_pK^{1/p}r^{1/q}\|f\|_p,
\qquad q=\frac p{p-1}>2.
\tag{PC18}
\]

Consequently f -> Phi(f), initially on Schwartz tests, extends uniquely by completion from L^p(R^3) to L^r(P) for every finite r. The extensions agree at different r because they agree on the dense test space and convergence holds in probability. Mixed moments extend continuously:

\[
|S_n(f_1,\ldots,f_n)|
 \le \left(C_pK^{1/p}n^{1/q}\right)^n
       \prod_{j=1}^n\|f_j\|_p.
\tag{PC19}
\]

This is continuity in probability-space norms. It does not assert that each realization is a bounded functional on all of L^p or that the field is a pointwise function.

Positive lattice correlations and stationarity give a positive Radon displacement covariance measure kappa, as in PB9:

\[
\mathbb E\Phi(f)\Phi(g)
 =\int dx\int\kappa(dz)f(x)g(x+z).
\tag{PC20}
\]

There is a useful center-uniform strengthening of (PC12) in the limit. Choose nonnegative eta in C_c^infinity with eta>=1 on B_2. For R>0 and z_0, take

\[
f_{R,z_0}(x)=\eta(x/R)+\eta((x-z_0)/R).
\]

Its autocorrelation is at least c_eta R^3 on B_R(z_0), by using the cross term with x in B_R(0). Also ||f_(R,z_0)||_p<=2R^(3/p)||eta||_p. Therefore

\[
\boxed{\kappa(B_R(z_0))\le CR^\alpha
       \quad(R>0,\ z_0\in\mathbb R^3).}
\tag{PC21}
\]

In particular kappa has no atoms, including at zero. This is a second, continuum proof of covariance contact removal directly from the source bound. Section 2 additionally controls every fixed-order moment collision tube.

The continuum Wick measure majorant also recovers (PC16) from (PC4) alone, even when the normalization is not a pure power. If the two close labels are paired, integrate their Lebesgue anchor and use kappa(B_epsilon)<=C epsilon^alpha. If they belong to different pairs, integrating their two partners in a fixed compact set leaves bounded densities in the two Lebesgue anchors; their closeness costs O(epsilon^3). The other pairs have finite local mass. Thus every fixed-order moment collision diagonal vanishes without invoking a Gaussian contact decomposition. Once the covariance density C_0 is supplied below, the Wick product majorant is itself locally integrable, so every full moment measure is absolutely continuous; the separated analytic theorem selects its smooth representative off the diagonals.

## 4. Covariance power bounds at every radius

Adopt the exact actual-tangent covariance theorem used in pressure-rotation-bridge: after the one-bump reduction, every nonzero tangent has covariance c delta_0+C_0(x)dx, with C_0 radial, nonnegative, continuous away from zero, and radially nonincreasing. Its source and proof-dependency boundary are recorded there; cubic invariance alone is not substituted for that theorem. The zero tangent is harmless.

Sections 2--3 prove c=0 under (PC1). Radial monotonicity gives

\[
\operatorname{vol}(B_1)R^3C_0(R)
 \le\int_{B_R}C_0(z)\,dz=\kappa(B_R).
\]

Thus

\[
\boxed{C_0(R)\le CR^{-\beta}=CR^{-2\Delta}
       \quad(R>0).}
\tag{PC22}
\]

This is a global bound, including both short and long distances. It improves the inherited Coulomb outer estimate when Delta>1/2.

### 4.1 Lower bounds use the exact lattice dilation identity

Now assume (PC5). PE13 supplies a fixed nonnegative compact bump psi and constants 0<v_-<=v_+<infinity such that

\[
v_-\le\operatorname{Var}\Phi_a(\psi)\le v_+
\tag{PC23}
\]

for every sufficiently small mesh. For psi_R(x)=psi(x/R), the original fields satisfy exactly

\[
\Phi_a(\psi_R)=R^{3/p}\Phi_{a/R}(\psi).
\tag{PC24}
\]

No scale invariance of the limit is assumed here. For every fixed R>0, moment convergence along the selected field subsequence gives

\[
\boxed{
v_-R^{6/p}\le\mathbb E\Phi(\psi_R)^2
              \le v_+R^{6/p}\quad(R>0).}
\tag{PC25}
\]

If supp psi is contained in B_L, its autocorrelation is bounded above by R^3||psi||_2^2 and vanishes outside B_(2LR). Equations (PC20), (PC25), and (PC21) therefore give

\[
c_1R^\alpha\le\kappa(B_R)\le C_1R^\alpha
\qquad(R>0).
\tag{PC26}
\]

Choose a fixed A>1 with c_1A^alpha>=2C_1. Then

\[
\kappa(B_{AR}\setminus B_R)
 \ge(c_1A^\alpha-C_1)R^\alpha
 \ge C_1R^\alpha.
\tag{PC27}
\]

On the annulus C_0(z)<=C_0(R). Its mass is at most vol(B_1)(A^3-1)R^3C_0(R). Hence

\[
\boxed{
c_2R^{-2\Delta}\le C_0(R)\le C_2R^{-2\Delta}
\quad\text{for every }R>0.}
\tag{PC28}
\]

The constants can be chosen uniformly over all tangents, because the source and bump-variance constants are uniform. Equation (PC27) also gives a two-sided annular susceptibility budget.

This is power comparability. The exact lattice identity compares sequences a_n and a_n/R, which may select different tangent laws. It does not imply dilation covariance of a single tangent or constancy of R^(2Delta)C_0(R).

## 5. Summable chains give a bounded heat-sandwiched point insertion

Assume p>6/5, equivalently Delta>1/2, and adopt the separated-continuous Wick-majorized hierarchy and OS data already paid in pressure-rotation-bridge. The pressure upper bound is sufficient for this section; lower pressure and entropy are unnecessary.

Equation (PC22) implies

\[
\begin{aligned}
K_t&=2\sum_{j=1}^{\infty}C_0(jt/2)\\
   &\le C_\Delta t^{-2\Delta}
             \sum_{j=1}^{\infty}j^{-2\Delta}
    \le C'_\Delta t^{-2\Delta}<\infty
    \qquad(t>0).
\end{aligned}
\tag{PC29}
\]

This is the extra input missing at the Coulomb endpoint Delta=1/2. The logarithm in the finite-chain row bound disappears.

Here is a direct bounded-operator proof, retaining the domain and mollifier steps. Let D be the compact positive-time polynomial OS domain. For a nonnegative unit-integral radial mollifier eta_epsilon, epsilon<t/8, set

\[
T_{t,\epsilon}P
 =\Phi(\eta_\epsilon(\,\cdot-t e_0/2))\,\tau_tP.
\tag{PC30}
\]

The contact coefficient is zero, so no normal-order transfer is needed. Reflection and stationarity make T symmetric on D, and T maps D into D. The identity ||TP||^2=<P,T^2P> proves null descent before boundedness is asserted.

Its powers insert N equally spaced special fields and translate the endpoint polynomial by Nt. In the squared OS norm, the 2N special centers have spacing t. Every special-to-special row sum is at most K_t uniformly in epsilon. Pairing one chain vertex at a time bounds the remaining hafnian by the corresponding power of K_t. A fixed degree-d endpoint polynomial removes at most 2d special vertices; choices of their partners cost a factor at most a constant times (1+N)^(2d). Endpoint covariances are uniformly bounded when a special point is involved, and otherwise integrable against compact tests.

For K_t>0, absorb the finitely many inverse powers caused by removed chain vertices into C_(P,t). Thus

\[
\|T_{t,\epsilon}^N P\|_{\rm OS}^2
 \le C_{P,t}(1+N)^{2d}K_t^N.
\tag{PC31}
\]

This is the finite hafnian proof of Sections 3--4 of the frozen logarithmic-chain note with (PC29) inserted. There is no log N factor.

Iterating reflected Cauchy--Schwarz gives

\[
\|TP\|\le
 \|P\|^{1-2^{-n}}\|T^{2^n}P\|^{2^{-n}}.
\]

Let n tend to infinity using (PC31). The roots of the fixed and polynomial factors tend to one, so

\[
\|T_{t,\epsilon}P\|\le\sqrt{K_t}\|P\|.
\tag{PC32}
\]

The same norm works for every polynomial degree. Thus T_(t,epsilon) extends to a bounded self-adjoint operator on the full OS Hilbert space. If K_t=0, run the proof with any positive row envelope delta in place of K_t, and then let delta decrease to zero; the operator is zero.

For fixed P, T_(t,epsilon)P is Cauchy as epsilon decreases to zero. In the two norm terms and mixed-mollifier cross term, the special centers stay separated from one another and from translated endpoint tests. Separated continuity supplies convergence, and the locally integrable Wick majorant supplies dominated convergence over endpoint variables. This is the explicit point-limit argument of the frozen chain source, now with a uniform operator bound. Density of D and (PC32) extend strong convergence to the entire Hilbert space. The limit A_t is bounded self-adjoint and

\[
\boxed{\|A_t\|\le\sqrt{K_t}\le C_\Delta t^{-\Delta}
       \qquad(t>0).}
\tag{PC33}
\]

The algebraic translation identity passes to the strong limit and then to all vectors by boundedness:

\[
\boxed{
e^{-uH}A_t e^{-uH}=A_{t+2u}
\qquad(u\ge0,\ t>0).}
\tag{PC34}
\]

This is an equality of bounded operators, without an unspecified unbounded product or maximal-domain assertion.

### 5.1 A double energy-cutoff point-field form

For u,v of bounded H-spectral support define

\[
\mathfrak a(u,v)
 =\langle e^{tH/2}u,A_t e^{tH/2}v\rangle.
\tag{PC35}
\]

It is independent of t>0 by (PC34). If u,v have energy at most E, then

\[
|\mathfrak a(u,v)|
 \le C_\Delta t^{-\Delta}e^{tE}\|u\|\|v\|.
\]

Choose t=Delta/E, for E>0, to obtain

\[
\boxed{
\|\mathbf1_{\{H\le E\}}\mathfrak a
              \mathbf1_{\{H\le E\}}\|
 \le C_\Delta e^\Delta\Delta^{-\Delta}E^\Delta.}
\tag{PC36}
\]

This denotes the bounded form represented inside each finite-energy subspace. It does not claim an everywhere-defined unsmeared point operator or a Hilbert-vector action on the vacuum. The consistent matrix elements on finite-energy vectors are the conclusion.

The bounded insertion gives a simpler conditional input for complex-translation products. Rotations are already available by the more general logarithmic-chain route; the new output is the stronger operator estimate under a pressure power.

## 6. Two-sided covariance powers force low-energy spectral mass

Assume (PC28). Choose nonzero nonnegative compact smooth f supported strictly in positive coordinate time and let A be the OS class of Phi(f). Its H-spectral measure mu_A satisfies

\[
L_A(t):=\langle A,e^{-tH}A\rangle
 =\int_{[0,\infty)}e^{-tE}\,\mu_A(dE).
\tag{PC37}
\]

The same correlation integrates C_0 between the reflected support of f and its time translate by t. For sufficiently large t all separations lie between t-C_f and t+C_f. Positivity, nonzero integral of f, and (PC28) give

\[
\boxed{
c_ft^{-2\Delta}\le L_A(t)\le C_ft^{-2\Delta}
\qquad(t\ge t_f).}
\tag{PC38}
\]

Thus A is nonzero and mu_A({0})=lim_(t->infinity)L_A(t)=0. Put beta=2Delta. For small epsilon,

\[
\mu_A([0,\epsilon])
 \le eL_A(1/\epsilon)\le C\epsilon^\beta.
\tag{PC39}
\]

For the lower bound split the Laplace integral:

\[
L_A(t)\le\mu_A([0,\epsilon])
                +e^{-t\epsilon/2}L_A(t/2).
\]

Set t=M/epsilon and fix M large enough that C_f2^beta e^(-M/2)<=c_f/2. Equation (PC38) gives

\[
\mu_A([0,\epsilon])
 \ge \frac{c_f}{2}M^{-\beta}\epsilon^\beta.
\]

The zero atom vanishes, so

\[
\boxed{
c'_f\epsilon^{2\Delta}
 \le\mu_A((0,\epsilon])
 \le C'_f\epsilon^{2\Delta}
\quad\text{for all sufficiently small }\epsilon>0.}
\tag{PC40}
\]

This uses an elementary Laplace split, without a Tauberian asymptotic theorem. It excludes a positive spectral gap in this nonzero one-field sector. It does not assert an absolutely continuous spectral density or an exact spectral power. A covariance upper bound alone would not supply the lower estimate or exclude faster decay.

## 7. Pressure normalization under regular variation

The source-growth note also proves (PC4), with the appropriate coefficient, for every pressure-normalized tangent if

\[
\frac{P(th)}{P(h)}\longrightarrow t^p
\quad(h\downarrow0,\ t>0),\qquad 1<p<2,
\qquad b_a=P^{-1}(a^3).
\tag{PC41}
\]

Therefore Sections 3--5 apply directly: contact removal at every moment order, the global covariance upper power, and bounded insertions when p>6/5. This requires neither a pure-power replacement for b_a nor a nonzero limit. The continuum Wick argument following (PC21) removes all moment collisions without a Gaussian contact-decomposition input. The uniform prelimit rate (PC14) was specifically proved for the pure-power normalization under (PC1).

If bounded scalar entropy also holds, PE-A gives positive lower and finite upper bump variance bounds at pressure normalization. The ratios obey

\[
\frac{b_a}{b_{a/R}}\longrightarrow R^{3/p}
\qquad(R>0).
\tag{PC42}
\]

To prove this without differentiating P, for R>=1 use convexity/GHS to put the ratio in [R^(3/2),R^3]. Along any convergent ratio subsequence with limit rho, monotonicity and (PC41) imply P(b_a)/P(b_(a/R))->rho^p. The left side equals R^3 exactly, so rho=R^(3/p). A finite-grid monotonicity argument supplies the needed uniformity for dilation parameters in a compact positive interval. The case R<1 follows by inversion.

The exact pressure-family identity is

\[
\Phi_a(\psi_R)
 =\frac{b_a}{b_{a/R}}\Phi_{a/R}(\psi).
\]

Together with (PC42) and uniform bump variances it yields (PC25). Hence Sections 4.1 and 6 give two-sided covariance and low-energy spectral comparability under regular variation plus bounded scalar entropy as well.

Regular variation still allows a nonconstant slowly varying amplitude in b_a. These results do not identify that normalization with the fixed pure power required by the original problem.

## 8. What has and has not advanced

The pressure upper power pays an actual lattice susceptibility upper exponent, quantitative disappearance of every moment contact, a continuous L^p test-function domain, and, with the adopted radiality theorem, a global covariance envelope. Strict Delta>1/2 changes the temporal chain from harmonic growth to a summable row, producing a bounded heat-sandwiched insertion and an explicit energy-cutoff form bound.

Adding the lower pressure power and bounded scalar entropy pays two-sided susceptibility and continuum covariance comparability, and a concrete gapless spectral sector. All statements retain the original model and selected normalization. The scalar model premises remain open.

Power comparability does not determine a unique scaling law. The exact lattice identities compare different mesh sequences; without uniqueness they do not give dilation covariance of one law. No exact normalized two-point function, special conformal identity, or full-sequence field convergence is established here.

## Sources and proof dependencies

* Current [source-growth.md](source-growth.md): arbitrary-source pressure domination, pressure normalization, and regular-variation source limit, all with the prescribed critical free state.
* Current [pressure-scaling.md](pressure-scaling.md), PS5--PS9: p-source tail/moment estimates and compactness.
* Current [pressure-entropy-criterion.md](pressure-entropy-criterion.md), PE1 and PE13: the exact entropy-pressure inequality and same-normalization positive bump variance under the displayed hypotheses.
* Current [pressure-rotation-bridge.md](pressure-rotation-bridge.md), Sections 3--6 and its exact source ledger: positive displacement covariance measure, actual-tangent radial covariance, separated hierarchy and OS inputs. Under the pressure upper power, this note removes contacts before using the regular hierarchy.
* Frozen [logarithmic-chain-insertions.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/logarithmic-chain-insertions.md), Sections 2--5, read in full: mollified insertion, finite hafnian/endpoints estimate, null descent, and mixed-mollifier point limit. Equations (PC29)--(PC34) prove the bounded version directly from the summable row, without importing an unbounded-domain identification.

The susceptibility bounds, collision estimates, covariance comparisons and spectral deductions are proved above from the displayed premises. No literature novelty, independent review, numerical certification, or proof-assistant verification is claimed. Only this note was written; frozen inputs and other units were not changed.

