# Entire source transport at the completions' own critical points

**Thirteenth-batch continuation.** [UCH](uniform-completion-hardening.md) supplies an alternative qualitative hardness cutoff for entire-source, full-field and admissible tilted-law transport to original Ising, uniformly over every alphabet order and every completion critical Gibbs state. Its proof retains an explicit finite Ising Poisson cost and the actual critical Ising plus-boundary magnetization modulus; no rate for that boundary modulus is presumed.

**Twelfth-batch continuation.** [CH](completion-compactified-hardness.md) pays normalized local convergence over the compactified hardness family, including the pure-quartic and Ising endpoints. [GT](global-completion-transport.md) then gives one qualitative own-critical alphabet cutoff for every positive hardness and every completion critical Gibbs state, with any prescribed selected source accuracy, an explicit \(H_{-5}\) exponential-norm coupling bound, and admissible tilted Wasserstein estimates. No effective alphabet-size rate is asserted.

Date: 2026-10-28, America/Los_Angeles. Eleventh exploration batch.
Starting revision: 0b0279a3e709174b94e363dde490f7096df736fb.
Preceding unit commit: f9ecdbe4a859791e71e7ae799a3b9d6b2f78bb2f.
Status: author derivations using the stated inherited inputs;
not independent review, formal certification or a priority claim.

## 1. The stronger bridge and its exact scope

[completion-subcritical-stability.md](completion-subcritical-stability.md)
(CS) proves convergence of the positive completions' own critical
thresholds and a qualitative full-field diagonal. Its CS49--CS55
paid every fixed moment but did not infer an entire-source estimate
from those fixed-moment statements.

The missing exponential integrability can be paid. A checkerboard
argument gives a joint quartic exponential bound uniform in the
alphabet. It has two uses:

1. Every completion Gibbs state at its own critical point converges
   locally to the unique critical quartic state, uniformly on compact
   positive hardness intervals. No translation invariance of the
   chosen completion state is needed.
2. Local convergence strengthens to transport with a quadratic
   exponential cost. A stronger, still qualitative alphabet
   diagonal then gives Gaussian exponential envelopes for all
   normalized Schwartz sources at once, and transports their entire
   generating functions and actual source-tilted full laws.

Here and below the microscopic interaction remains exactly
\(\beta\sum_{\langle x,y\rangle}\phi_x\phi_y\), with every
unoriented nearest-neighbor edge counted once. The physical one-site
prior \(\pi_g\) is the symmetrization of
\[
 \rho_g(dr)=z_g^{-1}e^{-g(r^2-1)^2}\mathbf1_{r>0}\,dr,
\]
and \(\pi_{g,N}\) is the symmetrization of its positive \(N\)-node
Gaussian quadrature. No generated interaction is discarded.

Fix a compact interval
\[
 I=[g_-,g_+]\subset(0,\infty).
 \tag{ET1}
\]
Let \(\mu_g^{\mathrm c}\) be the actual critical quartic free
state, which is the unique tempered critical Gibbs state in
dimension three by the GPPS input already scoped in CS. Write
\(\mathcal G_{g,N}^{\mathrm c}\) for the set of **all** Gibbs
states of the finite-alphabet model at
\(\beta_c^{[N]}(g)\), at zero external field. Its free state
is one member. The critical parameter still means the infinite
free-state physical susceptibility threshold from CT/CS.

For a complex random variable, use the quadratic exponential
Luxemburg norm
\[
 \|X\|_{\psi_2}
  =\inf\{s>0:E e^{|X|^2/s^2}\le2\}.
 \tag{ET2}
\]
For a random Hilbert-space vector this notation is applied to its
Hilbert norm. We use
\[
 P(f)=\sum_{z\in\mathbb Z^3}
           \sup_{u\in z+[0,1]^3}|f(u)|
 \tag{ET3}
\]
for real or complex Schwartz tests.

**Theorem ET-F.** There are nondecreasing integer cutoffs
\(N_n(I)\ge n\), with no asserted effective growth rate, having
the following property. At every sufficiently small real mesh
\(a>0\), put \(n=\lceil a^{-1}\rceil\), choose any
\(g(a)\in I\), any \(N(a)\ge N_n(I)\), and any state
\(\nu_a\in\mathcal G_{g(a),N(a)}^{\mathrm c}\). Use the
actual quartic positive-bump variance \(v_{g(a),a}\) to normalize
both infinite fields, as defined in Section 5.

There is a coupling of their complete configurations such that,
uniformly in these choices,
\[
 \|\Psi_{Q,a}(f)\|_{\psi_2}
       +\|\Psi_{g,a}(f)\|_{\psi_2}\le C P(f),
 \qquad
 \|\Psi_{Q,a}(f)-\Psi_{g,a}(f)\|_{\psi_2}
       \le C_f/n .
 \tag{ET4}
\]
The second constant is uniform when \(f\) ranges over a bounded
subset of the complex Schwartz space. There is also a deterministic
\(d_n\downarrow0\), with monotonicity imposed by a tail supremum
if necessary, such that
\[
 \bigl\|\|\Psi_{Q,a}-\Psi_{g,a}\|_{-6}\bigr\|_{\psi_2}
       \le d_n .
 \tag{ET5}
\]

In particular, for every Schwartz-bounded complex source set \(E\),
\[
 \boxed{\quad
 \sup_{f\in E}
 \left|E_{\nu_a}e^{\Psi_{Q,a}(f)}
          -E_{\mu_{g(a)}^{\mathrm c}}e^{\Psi_{g,a}(f)}\right|
          \le C_E/n .
 \quad}
 \tag{ET6}
\]
Every finite-dimensional complex source function is entire, and
all of its fixed derivatives converge on compact source sets.
The same comparison holds after real Schwartz magnetic tilts,
including the full distribution laws and all fixed mixed moments.
The quadratic-tilt extension in Section 8 has an explicit
integrability domain.

The \(1/n\) accuracy is selected by a qualitative diagonal; it is
not an accuracy estimate in terms of the alphabet size \(N\).
The uniformity is on the compact interval ET1. No \(g=\infty\)
endpoint or unbounded-hardness uniformity is presumed here.

## 2. A joint quartic exponential estimate uniform in the alphabet

Fix \(I\), a coupling bound \(B<\infty\), and an external-field
bound \(H<\infty\). The basic one-site quadrature input is CT26:
for a fixed \(0<c<g_-\),
\[
 \sup_{g\in I,\ N\ge1}
       \int e^{c\phi^4}\,\pi_{g,N}(d\phi)
 \le \sup_{g\in I}\int e^{c\phi^4}\,\pi_g(d\phi)<\infty .
 \tag{ET7}
\]
The last supremum is finite by quartic domination uniformly on a
compact positive \(g\)-interval.

### 2.1 Conditional exponential moments with an arbitrarily small neighbor cost

The one-site conditional law has density proportional to
\(e^{h\phi}\) with respect to its even physical prior. Its
normalizing factor is at least one. Choose a fixed
\(s_*>0\) sufficiently small relative to \(g_-\).
Young's inequality and ET7 show, for \(0\le s\le s_*\),
\[
 E_h e^{s\phi^4}\le C e^{C|h|^{4/3}}.
 \tag{ET8}
\]
The constants are independent of the quadrature order.
For example reserve a fixed positive quartic weight between
\(s_*\) and \(c\) in ET7, and absorb \(|h||\phi|\) into that
weight plus \(C|h|^{4/3}\).

At a site \(x\), the actual conditional field is
\[
 h_x=h_x^0+\beta\sum_{y\sim x}\phi_y,\qquad
 |h_x^0|\le H,\quad 0\le\beta\le B.
 \tag{ET9}
\]
For every \(\varepsilon>0\), a further scalar Young inequality
absorbs the neighbor powers \(4/3\) into
\(\varepsilon\sum_{y\sim x}\phi_y^4\). Thus there is a
constant \(C_\varepsilon\), depending only on \(I,B,H,\varepsilon\),
such that
\[
 E\!\left[e^{s\phi_x^4}\mid\phi_{x^c}\right]
    \le
       \exp\left\{C_\varepsilon+
                  \varepsilon\sum_{y\sim x}\phi_y^4\right\},
 \quad 0\le s\le s_* .
 \tag{ET10}
\]

For any \(0\le w\le1\), concavity of \(u\mapsto u^w\)
gives the useful weighted form
\[
 E\!\left[e^{sw\phi_x^4}\mid\phi_{x^c}\right]
    \le
       \exp\left\{C_\varepsilon w+
                  \varepsilon w\sum_{y\sim x}\phi_y^4\right\}.
 \tag{ET11}
\]
This includes arbitrarily small positive weights without paying
one full constant for each site.

### 2.2 Two checkerboard conditionings close the estimate

Let \(\Lambda\subset\mathbb Z^3\) be finite and nonempty.
Set
\[
 w_x=e^{-d_1(x,\Lambda)},\qquad
 L=6e .
 \tag{ET12}
\]
Then \(0<w_x\le1\), \(w_x=1\) on \(\Lambda\),
\[
 \sum_{y\sim x}w_y\le Lw_x,\qquad
 \sum_xw_x\le C_{\mathrm{lat}}|\Lambda|.
 \tag{ET13}
\]
For the second inequality use
\(e^{-d_1(x,\Lambda)}
 \le\sum_{u\in\Lambda}e^{-|x-u|_1}\)
and sum over \(x\).

Take \(b=s_*/2\) and \(\varepsilon=b/(2L)\). For a
finite-alphabet infinite Gibbs state define
\[
 F=E\exp\left\{b\sum_xw_x\phi_x^4\right\}.
 \tag{ET14}
\]
At this fixed \(N\), all spins have modulus at most the largest
finite node and \(\sum_xw_x<\infty\), so \(F<\infty\)
before the uniform estimate is proved. No uniform node bound
is used in the resulting estimate.

Condition first on the white sublattice. Given all white spins,
the black spins have the product of their one-site conditional
laws, since no nearest-neighbor edges join two black sites.
This follows first on every finite black set from DLR, and then
for the weighted infinite product by monotone convergence.
ET11 and ET13 give
\[
 F\le e^{C_\varepsilon\sum_{x\in\mathrm{black}}w_x}
      E\exp\left\{(b+\varepsilon L)
                   \sum_{x\in\mathrm{white}}w_x\phi_x^4\right\}.
 \tag{ET15}
\]
The new coefficient is \(3b/2\le s_*\). Condition the
remaining white exponential on all black spins and use ET11
again, now with \(s=3b/2\). It follows that
\[
 F\le e^{C_\varepsilon\sum_xw_x}
      E\exp\left\{\frac b2
                   \sum_{x\in\mathrm{black}}w_x\phi_x^4\right\}
   \le e^{C_\varepsilon\sum_xw_x}F^{1/2}.
 \tag{ET16}
\]
The last step is Cauchy--Schwarz and positivity of the omitted
white terms. The finiteness noted before ET15 justifies division
by \(F^{1/2}\).

For a finite free graph the same proof uses the restricted
weights. Missing edges only improve ET13. It works for the
continuous quartic prior as well: \(b<g_-\) makes the
finite-dimensional quartic exponential integrable before the
argument. Passing through finite free volumes by Fatou gives
the corresponding actual infinite free-state estimate.

Since \(w=1\) on \(\Lambda\), ET13--ET16 prove
\[
 \boxed{\quad
 E e^{b\sum_{x\in\Lambda}\phi_x^4}
       \le e^{C|\Lambda|}.
 \quad}
 \tag{ET17}
\]
This holds uniformly over \(g\in I\), \(N\ge1\),
\(0\le\beta\le B\), and all finite-alphabet Gibbs states with
\(\|h^0\|_\infty\le H\). It also holds for finite free
quartic systems and their infinite free limits. A finite free
graph need not be a union of checkerboard blocks.

### 2.3 Moment growth and temperedness

Taking \(\Lambda=\{x\}\) in ET17 and integrating the quartic
tail gives the all-order refinement of CS44:
\[
 \|\phi_x\|_p\le C p^{1/4}\qquad(p\ge1),
 \tag{ET18}
\]
with one constant independent of \(p,N\), the state and the
site. This provides actual exponential-quartic uniform
integrability, rather than separate constants for fixed moments.

The joint bound has an additional consequence that one-site
moments alone would not supply without invariance. For cubes
\(\Lambda_r=[-r,r]^3\cap\mathbb Z^3\), and a sufficiently
large fixed \(A\),
\[
 \mathbb P\left(
       |\Lambda_r|^{-1}\sum_{\Lambda_r}\phi_x^4>A\right)
       \le e^{-c|\Lambda_r|}.
 \tag{ET19}
\]
The bound is summable in \(r\). Borel--Cantelli and
Cauchy--Schwarz therefore give an almost surely finite supremum
of the empirical square averages over all cubes, and then over
graph balls by volume comparison. This conclusion does not use
translation invariance.

ET17 passes to local weak limits by truncation and Fatou.
Accordingly the same tempered-growth conclusion is available
for the limiting continuous-spin states. Absolute continuity
of their finite marginals will be supplied by DLR.

## 3. Local critical convergence uniform over all completion states

CS37--CS38 give continuity of \(g\mapsto\beta_c(g)\) and
uniform convergence of \(\beta_c^{[N]}(g)\) on \(I\).
Consequently all the relevant critical couplings lie in one
finite interval \(0\le\beta\le B_I\), for all sufficiently
large \(N\). ET17--ET19 apply with uniform constants.

First the family of actual critical quartic states is locally
continuous:
\[
 g_j\to g\in I
 \quad\Longrightarrow\quad
 \mu_{g_j}^{\mathrm c}\Longrightarrow
          \mu_g^{\mathrm c}\quad\text{locally}.
 \tag{ET20}
\]
Indeed ET17 gives local tightness and uniform moments.
Finite-range specifications pass to a subsequential limit using
continuity of the prior parameters and the critical coupling,
first on bounded boundary records and then by the moment tail
bound. This is precisely the DLR passage spelled out in
CS45--CS46. The limit obeys ET17, hence is tempered by ET19;
its finite marginals are absolutely continuous by DLR.
Actual quartic critical uniqueness identifies it with
\(\mu_g^{\mathrm c}\). Uniform integrability gives convergence
of all local moments as well.

Now let \(N_j\to\infty\), \(g_j\in I\), and choose arbitrary
\(\nu_j\in\mathcal G_{g_j,N_j}^{\mathrm c}\). Along a
subsequence \(g_j\to g\), all local weak limit points are
quartic critical Gibbs states at \(g\). To justify the
parameter-dependent specification passage, use the fixed-graph
quadrature convergence of CS18--CS21, whose constants are
uniform on compact positive \(g\)-intervals, and
\(\beta_c^{[N_j]}(g_j)\to\beta_c(g)\).
Bounded continuous test functions are handled as in CS45:
product weak convergence, quartic uniform integrability and a
finite parameter net give uniform kernel convergence on every
bounded boundary-record set. ET17 pays the complement.

No invariance of \(\nu_j\) is needed. ET19 pays the
temperedness of every limit, and DLR pays absolute continuity.
GPPS critical uniqueness therefore identifies every limit with
\(\mu_g^{\mathrm c}\). Together with ET20, this proves the
uniform statement
\[
 \sup_{g\in I,\ \nu\in\mathcal G_{g,N}^{\mathrm c}}
 \left|E_\nu F-E_{\mu_g^{\mathrm c}}F\right|
       \longrightarrow0
 \tag{ET21}
\]
for every fixed bounded continuous local \(F\).

ET17 extends ET21 to every fixed continuous local function with
quadratic exponential growth. On a fixed finite \(\Lambda\),
for every \(A<\infty\),
\[
 \sup E e^{A\|\phi_\Lambda\|_1^2}<\infty,
 \qquad
 A\|\phi_\Lambda\|_1^2
   \le \frac b2\sum_{x\in\Lambda}\phi_x^4+C_{A,\Lambda}.
 \tag{ET22}
\]
Using twice the quadratic exponent gives uniform integrability.
The convergence is uniform also for compact families of local
source coefficients and continuous parameter-dependent
normalizations bounded away from zero. This follows either
from a finite coefficient net or by the same subsequence
argument.

In particular local entire moment-generating functions, every
fixed derivative, and local exponential-square moments converge
uniformly in \(g\) and in the choice of completion state.
This does not assert uniqueness of any individual completion's
critical Gibbs state; it asserts that their local differences
all vanish in the \(N\to\infty\) comparison.

## 4. Finite-dimensional transport with a quadratic exponential cost

For probability laws \(\lambda,\lambda'\) on a fixed finite
coordinate set, define
\[
 \mathsf T_2(\lambda,\lambda')
  =\inf_{\gamma}
       \bigl\|\|X-Y\|_1\bigr\|_{\psi_2;\gamma},
 \tag{ET23}
\]
where the infimum runs over couplings.

The new exponential integrability strengthens CS47 to
\[
 \boxed{\quad
 \sup_{g\in I,\ \nu\in\mathcal G_{g,N}^{\mathrm c}}
 \mathsf T_2(\nu|_\Lambda,\mu_g^{\mathrm c}|_\Lambda)
       \longrightarrow0
 \quad(\Lambda\text{ fixed finite}).
 \quad}
 \tag{ET24}
\]

Here is the complete extra argument. If two sequences of
finite-dimensional laws converge weakly to the same law, they
can be coupled so that their distance tends to zero in
probability. For example couple on a fine finite partition
of a large compact set and control the unmatched mass, then
refine the partition.
Under **any** such coupling, ET22 gives, for every fixed \(A\),
\[
 \begin{split}
 E_\gamma e^{2A\|X-Y\|_1^2}
 &\le E_\gamma e^{4A\|X\|_1^2+4A\|Y\|_1^2}\\
 &\le
   \left(E e^{8A\|X\|_1^2}\right)^{1/2}
   \left(E e^{8A\|Y\|_1^2}\right)^{1/2}
   \le C_{A,\Lambda}.
 \end{split}
 \tag{ET25}
\]
Thus \(e^{A\|X-Y\|_1^2}\) is uniformly integrable and its
expectation tends to one. For any fixed \(\varepsilon>0\),
take \(A=\varepsilon^{-2}\); eventually that expectation
is at most two. This proves convergence in the cost ET23.
Uniformity in ET24 follows by contradiction, choosing
\(g_j\to g\) and using ET20--ET21. No transport inequality
for a critical Gibbs measure is presumed.

The norm ET2 obeys a triangle inequality. If
\(E e^{|X|^2/s^2}\le2\) and
\(E e^{|Y|^2/t^2}\le2\), convexity of the square gives
\[
 \frac{|X+Y|^2}{(s+t)^2}
 \le\frac{s}{s+t}\frac{|X|^2}{s^2}
      +\frac{t}{s+t}\frac{|Y|^2}{t^2}.
 \tag{ET26}
\]
Hölder then bounds its exponential expectation by two.
We will repeatedly use this fact without requiring
independence of the coupled variables.

## 5. The stronger alphabet diagonal

Fix a smooth compactly supported nonnegative
\(f_0\ge1\) on \([-2,2]^3\). Define, in the actual critical
quartic state,
\[
 V_{g,n}
   =E_{\mu_g^{\mathrm c}}
          \left(\sum_{\Lambda_n}\phi_x\right)^2,
 \qquad
 v_{g,a}
   =E_{\mu_g^{\mathrm c}}
          \left(\sum_xf_0(ax)\phi_x\right)^2.
 \tag{ET27}
\]
For fixed \(n\), \(V_{g,n}\) is continuous and strictly
positive on \(I\), by ET20 and local moment convergence.
Its minimum on \(I\) is therefore positive.

The second required local estimate concerns **all signed
coefficient vectors** on a cube. For
\(u\in[-1,1]^{\Lambda_n}\), actual quartic GKS followed by
GHS gives
\[
 E_{\mu_g^{\mathrm c}}
   e^{t\sum_{\Lambda_n}u_x\phi_x/\sqrt{V_{g,n}}}
       \le e^{t^2/2}\qquad(t\in\mathbb R).
 \tag{ET28}
\]
For clarity, replace the signed coefficients by their absolute
values in the moment expansion, using nonnegativity of actual
zero-field monomial correlations. The variance of this positive
source is at most \(V_{g,n}\), by GKS. Its GHS exponential
bound gives ET28. No sign restriction is lost in this step.

Let \(\theta=1/8\). Integrating ET28 against an independent
standard Gaussian, using
\(e^{\theta y^2}=E_Z e^{\sqrt{2\theta}Zy}\), gives
\[
 \sup_{g\in I,\ u\in[-1,1]^{\Lambda_n}}
 E_{\mu_g^{\mathrm c}}
   \exp\left\{\theta
        \left(\frac{\sum_{\Lambda_n}u_x\phi_x}
                       {\sqrt{V_{g,n}}}\right)^2\right\}
       \le(1-2\theta)^{-1/2}<2 .
 \tag{ET29}
\]

For each fixed \(n\), ET21--ET22 apply uniformly to this
compact coefficient set and its continuous normalization.
Together with ET24 on \(\Lambda_{n^2}\), they permit a
nondecreasing sequence of integer cutoffs \(N_n(I)\ge n\),
also above the uniform critical-coupling cutoff, such that
for every \(g\in I\), \(N\ge N_n(I)\), and
\(\nu\in\mathcal G_{g,N}^{\mathrm c}\):

\[
 \begin{gathered}
 \text{there exists a coupling on }\Lambda_{n^2}
 \text{ with }
 E\exp\left\{
        \frac{n^2}{V_{g,n}}
          \|\phi^Q-\phi^g\|_{1,\Lambda_{n^2}}^2
       \right\}\le2,\\[2mm]
 \sup_{u\in[-1,1]^{\Lambda_n}}
 E_\nu\exp\left\{\theta
        \left(\frac{\sum_{\Lambda_n}u_x\phi_x}
                       {\sqrt{V_{g,n}}}\right)^2\right\}
       \le2 .
 \end{gathered}
 \tag{ET30}
\]

For the first line take a strictly smaller transport target
in ET24 before choosing an approximating coupling; hence
attainment of the infimum in ET23 is not assumed.
For the second line the strict gap in ET29 pays the eventual
inequality. Increasing each cutoff to the maximum of the
previous ones gives monotonicity without changing either
property.

The coefficient-uniform second line is essential when arbitrary
completion Gibbs states are allowed. Mixed boundary phases
need not have nonnegative even monomial correlations. We do
not invoke completion GKS or pointwise ordering of signed
spin sums for this extension.

At a real mesh with \(n=\lceil a^{-1}\rceil\), choose the
parameters and state as in Theorem ET-F, abbreviate \(g=g(a)\),
and define
\[
 \Psi_{Q,a}=v_{g,a}^{-1/2}\sum_x\phi_x^Q\delta_{ax},
 \qquad
 \Psi_{g,a}=v_{g,a}^{-1/2}\sum_x\phi_x^g\delta_{ax}.
 \tag{ET31}
\]
The reference normalization satisfies
\[
 v_{g,a}\ge V_{g,n},
 \tag{ET32}
\]
because \(an\le n/(n-1)\le2\) for \(n\ge2\), and
\(f_0\ge1\) on that cube. The comparison is actual
quartic GKS.

Extend the finite-vector coupling in ET30 to the complete
configurations using the two marginal regular conditional
laws outside \(\Lambda_{n^2}\). The countable product
configuration space is standard Borel, so this extension
exists. One coupling is used for all tests; it is not
chosen separately for each source.

ET17 also ensures that these configurations define tempered
distributions after lattice embedding. For example the
one-site quartic tail and a union bound give almost surely
at most a power of \(\log(2+|x|)\) growth at large \(x\).
Every Schwartz source sum consequently converges absolutely.

## 6. Uniform exponential envelopes and exponential field coupling

### 6.1 Every signed cube source is controlled

For each physical unit cube \(z+[0,1]^3\), its lattice
sites are contained in a translate of \(\Lambda_n\).
A translate of any state in
\(\mathcal G_{g,N}^{\mathrm c}\) is another state in that
same class. Therefore the second line of ET30 holds on all
such translates even when the chosen state itself is not
translation invariant.

If \(b_z=\sup_{z+[0,1]^3}|f|\) for a real test \(f\),
put \(X_z=\sum_{ax\in z+[0,1]^3}f(ax)\phi_x^Q/\sqrt{v_{g,a}}\).
For \(b_z>0\), its coefficients, padded by zero on the
containing cube and multiplied by
\(\sqrt{V_{g,n}/v_{g,a}}\), lie in \([-1,1]\).
Thus
\[
 E_\nu e^{\theta(X_z/b_z)^2}\le2 .
 \tag{ET33}
\]
The same statement holds for the reference by ET29.
This proves a signed source estimate directly, without
positivity assumptions on the completion state's moments.

For a finite set of cubes let \(B=\sum_zb_z\). Weighted
convexity followed by Hölder gives
\[
 \begin{split}
 E\exp\left\{\theta
       \left(\frac{\sum_zX_z}{B}\right)^2\right\}
 &\le E\prod_z
          \exp\{\theta(X_z/b_z)^2\}^{b_z/B}\\
 &\le\prod_z
          \left(Ee^{\theta(X_z/b_z)^2}\right)^{b_z/B}
 \le2 .
 \end{split}
 \tag{ET34}
\]
Zero coefficients are omitted. Passing to all cubes by
Fatou proves
\[
 E e^{\theta(\Psi_{Q,a}(f)/P(f))^2}\le2,\qquad
 E e^{\theta(\Psi_{g,a}(f)/P(f))^2}\le2
 \quad(f\text{ real}).
 \tag{ET35}
\]
The vacuous zero-source case is interpreted by continuity.
Separate real and imaginary parts and use ET26 for complex
tests. Consequently
\[
 \|\Psi_{Q,a}(f)\|_{\psi_2}
    +\|\Psi_{g,a}(f)\|_{\psi_2}\le C P(f).
 \tag{ET36}
\]

This is an all-source-radius bound, not a list of fixed
moment estimates. In particular,
\[
 \|\Psi_{Q,a}(f)\|_p+\|\Psi_{g,a}(f)\|_p
       \le C\sqrt p\,P(f)\qquad(p\ge1),
 \tag{ET37}
\]
with one cutoff already chosen in ET30, independent of \(p\).

### 6.2 Source differences in the same exponential norm

For every \(f\) whose lattice support lies in
\(\Lambda_{n^2}\), the first line of ET30 and ET32 give
\[
 \|\Psi_{Q,a}(f)-\Psi_{g,a}(f)\|_{\psi_2}
      \le \|f\|_\infty/n .
 \tag{ET38}
\]

Take a fixed smooth cutoff \(\zeta=1\) on \([-1,1]^3\),
supported in \([-2,2]^3\), with \(0\le\zeta\le1\),
and put \(\zeta_r(x)=\zeta(x/r)\).
The lattice support of \(\zeta_{n/4}f\) is contained
in \(\Lambda_{n^2}\) for every mesh with this \(n\).
Apply ET38 there and ET36, then the triangle inequality
ET26, to both tails. The resulting uniform bound is
\[
 \boxed{\quad
 \|\Psi_{Q,a}(f)-\Psi_{g,a}(f)\|_{\psi_2}
 \le \frac{\|f\|_\infty}{n}
       +C P((1-\zeta_{n/4})f).
 \quad}
 \tag{ET39}
\]

For Schwartz \(f\), the tail seminorm decreases faster
than any fixed inverse power of \(n\).
For example
\[
 P((1-\zeta_{n/4})f)
   \le Cn^{-2}
       \sup_x(1+|x|)^5|f(x)|
 \tag{ET40}
\]
for sufficiently large \(n\). Thus ET39 proves the
second part of ET4, uniformly on Schwartz-bounded sets.
It also gives all fixed source \(L^p\) differences, with
the simultaneous bound \(C_f\sqrt p/n\).

### 6.3 Gaussian tails in a common distribution Hilbert space

Use the Hermite basis and convention from CK/CS:
\[
 \|T\|_{-s}^2
   =\sum_\alpha(1+|\alpha|)^{-2s}|T(e_\alpha)|^2,
 \qquad
 P(e_\alpha)\le C(1+|\alpha|)^3.
 \tag{ET41}
\]
The sum of
\((1+|\alpha|)^{-10}P(e_\alpha)^2\) is finite in
dimension three. Apply weighted convexity and Hölder as
in ET34, now to the squared Hermite coordinates in ET36.
For a fixed finite \(A_5\),
\[
 E e^{\|\Psi_{Q,a}\|_{-5}^2/A_5^2}\le2,\qquad
 E e^{\|\Psi_{g,a}\|_{-5}^2/A_5^2}\le2 .
 \tag{ET42}
\]
Finite partial sums establish the inequality first; Fatou
pays the infinite sum. Hence both families are uniformly
tight in \(H_{-6}\) by the compact inclusion
\(H_{-5}\hookrightarrow H_{-6}\).

For a Hermite coefficient let \(b_{\alpha,n}\) be the
minimum of the bound in ET39 and \(C P(e_\alpha)\),
the latter following from ET36. Both are valid exponential
norm bounds. For every fixed \(\alpha\),
\(b_{\alpha,n}\to0\), and they have the summable
majorant needed for
\[
 d_n^2=\sum_\alpha(1+|\alpha|)^{-12}b_{\alpha,n}^2
       \longrightarrow0 .
 \tag{ET43}
\]
The same weighted Hölder calculation gives
\[
 E\exp\{\|\Psi_{Q,a}-\Psi_{g,a}\|_{-6}^2/d_n^2\}
       \le2 .
 \tag{ET44}
\]
If \(d_n=0\), the difference vanishes almost surely.
Replacing \(d_n\) by its tail supremum makes it nonincreasing
if desired. This proves ET5. It is stronger than mean-square
coupling and is uniform in the completion Gibbs state.

## 7. Entire sources and actual magnetic tilts

For a complex Schwartz source \(f\), define
\[
 \mathcal M_{Q,a}(f)=E_{\nu_a}e^{\Psi_{Q,a}(f)},\qquad
 \mathcal M_{g,a}(f)=E_{\mu_{g(a)}^{\mathrm c}}
                             e^{\Psi_{g,a}(f)} .
 \tag{ET45}
\]
ET36 makes these expectations finite. On every
finite-dimensional complex source plane, uniform bounds
on slightly larger compact sets justify differentiation
under the integral, so the functions are entire.

For complex numbers \(A,B\), integration along the
segment between them gives
\[
 |e^A-e^B|
       \le |A-B|\,(e^{\operatorname{Re}A}
                         +e^{\operatorname{Re}B}).
 \tag{ET46}
\]
Apply this in the complete-configuration coupling.
The \(L^2\) norm of \(A-B\) is bounded by a fixed
constant times its norm ET2. The two exponential factors
have uniform \(L^2\) bounds on a Schwartz-bounded source
set, by ET35 and the scalar inequality
\(tx\le\theta x^2/P^2+t^2P^2/(4\theta)\).
Equations ET39--ET40 therefore give
\[
 \sup_{f\in E}|\mathcal M_{Q,a}(f)-\mathcal M_{g,a}(f)|
       \le C_E/n .
 \tag{ET47}
\]
This proves ET6. It includes every fixed compact set
of complex source coefficients and, more strongly,
every bounded subset of complex Schwartz space.

For fixed source directions \(f_1,\ldots,f_k\), apply
ET47 on a slightly enlarged polydisc to
\(f+\sum_jz_jf_j\). Cauchy's formula gives convergence
of every fixed derivative, with \(O(1/n)\) error on
compact coefficient sets:
\[
 E\!\left[
   e^{\Psi_{Q,a}(f)}
       \prod_{j=1}^k\Psi_{Q,a}(f_j)^{m_j}\right]
 -
 E\!\left[
   e^{\Psi_{g,a}(f)}
       \prod_{j=1}^k\Psi_{g,a}(f_j)^{m_j}\right]
       =O(1/n).
 \tag{ET48}
\]
All degrees and source families here are fixed when
the mesh tends to zero. Entire logarithms are not
asserted; complex zeros of a generating function are
not excluded.

### 7.1 The full real-source experiments also match

Fix real Schwartz profiles \(h_1,\ldots,h_q\), and
let \(t\) range over a fixed compact subset of
\(\mathbb R^q\). Put \(F_t=\sum_it_ih_i\).
Define the two tilted probability laws by
\[
 \frac{d\nu_a^{\,t}}{d\nu_a}
   =\frac{e^{\Psi_{Q,a}(F_t)}}{\mathcal M_{Q,a}(F_t)},
 \qquad
 \frac{d\mu_{g,a}^{\,t}}{d\mu_{g(a)}^{\mathrm c}}
   =\frac{e^{\Psi_{g,a}(F_t)}}{\mathcal M_{g,a}(F_t)}.
 \tag{ET49}
\]
These are actual magnetic reweightings with the
lattice field
\(x\mapsto v_{g,a}^{-1/2}F_t(ax)\), not only
formal derivatives at zero source.

The quartic denominator is at least one by its zero
mean and Jensen. ET47 implies that the completion
denominator is at least \(1/2\) for all sufficiently
small meshes, uniformly on the chosen compact set.
This lower bound does not assume that an arbitrary
completion state is sign symmetric.

Let \(w_Q^t,w_g^t\) be the two normalized densities,
viewed on the base coupling. ET46--ET47 and ET36 give
\[
 E|w_Q^t-w_g^t|\le C_t/n,\qquad
 \|w_Q^t\|_p+\|w_g^t\|_p\le C_{t,p}
       \quad(p<\infty).
 \tag{ET50}
\]
The constants can be chosen uniformly on the specified
compact parameter set.

For a bounded 1-Lipschitz function \(F\) of the
\(H_{-6}\) field, with \(\|F\|_\infty\le1\),
\[
 \begin{split}
 \left|E_{\nu_a^{\,t}}F(\Psi_{Q,a})
       -E_{\mu_{g,a}^{\,t}}F(\Psi_{g,a})\right|
 &\le E|w_Q^t-w_g^t|
       +E[w_g^t\|\Psi_{Q,a}-\Psi_{g,a}\|_{-6}]\\
 &\le C_t(n^{-1}+d_n).
 \end{split}
 \tag{ET51}
\]
Thus the tilted full fields have the same possible
limits along every real-mesh sequence. ET42 and
Hölder give a common quadratic exponential
\(H_{-5}\) envelope after tilting, with a smaller
exponent, so tightness and uniform moment
integrability are retained.

Their tilted entire generating functions are exactly
\(\mathcal M(f+F_t)/\mathcal M(F_t)\).
Equations ET47--ET48 and the denominator bounds prove
uniform convergence of these functions and every
fixed mixed Schwartz moment. Derivatives of their
logarithms near real sources give the corresponding
connected responses wherever those local logarithms
are defined.

## 8. A controlled nonlinear reweighting consequence

The exponential envelope also pays a genuine class
of quadratic source experiments. Fix real Schwartz
profiles \(f_1,\ldots,f_q\), and write
\[
 Y=(\Psi(f_1),\ldots,\Psi(f_q)),\qquad
 P_2=\sum_{i=1}^q P(f_i)^2>0 .
 \tag{ET52}
\]
Weighted Hölder applied to ET35 gives
\[
 E e^{\theta |Y|^2/P_2}\le2
 \tag{ET53}
\]
for either model, uniformly in the parameters of
Theorem ET-F.

Consider a real quadratic potential
\[
 U_{t,K}(Y)=t\cdot Y+\tfrac12Y^{\mathsf T}KY,
 \qquad K=K^{\mathsf T},
 \tag{ET54}
\]
on a compact set of \(t,K\) satisfying a strict margin
\[
 \tfrac12\max\{\lambda_{\max}(K),0\}
       <\theta/P_2 .
 \tag{ET55}
\]
There is then an \(r>1\), uniform on that compact set,
such that \(E e^{rU_{t,K}(Y)}\) is bounded in both
models. Absorb the linear term into the remaining
strict quadratic margin in ET53.

In the base coupling,
\[
 |U_{t,K}(Y_Q)-U_{t,K}(Y_g)|
 \le
 \left(|t|+\tfrac12\|K\|\,|Y_Q+Y_g|\right)|Y_Q-Y_g|.
 \tag{ET56}
\]
ET4 supplies \(O(1/n)\) differences in every fixed
\(L^p\), and ET37 supplies the other polynomial
factors. Hölder with the \(r>1\) exponential bound,
followed by ET46, yields
\[
 E|e^{U_{t,K}(Y_Q)}-e^{U_{t,K}(Y_g)}|
       =O(1/n).
 \tag{ET57}
\]
The reference normalizing factor has a positive
lower bound on the compact parameter set by Jensen
and its bounded quadratic moments. The completion
factor inherits one from ET57. Repeating ET50--ET51
then transports these normalized nonlinear
reweightings as full-field laws and with every
fixed mixed moment.

All negative semidefinite \(K\) are permitted on
bounded coefficient sets. A positive quadratic part
requires the explicit margin ET55. No positive
quartic tilt or unrestricted nonlinear exponential
integrability is inferred from the Gaussian envelope.

## 9. What is paid and what remains

The new bridge pays the complete exponential tails
that were deliberately absent from CS49--CS55.
It operates in actual infinite critical Gibbs states
at the completions' own susceptibility thresholds,
uniformly over the state choice and compact positive
hardness intervals. The nonselected completion
states need not be translation invariant or sign
symmetric. Critical quartic uniqueness enters only
after DLR and temperedness have been established.

The alphabet cutoffs in ET30 remain qualitative.
They depend on local critical convergence and may
grow very quickly with the observation scale.
The selected \(1/n\) source accuracy does not give
an estimate for \(|\beta_c^{[N]}-\beta_c|\), or
a logarithmic alphabet size at own criticality.

There is no fixed-alphabet critical universality
theorem here, and no construction of a quartic
infrared law. The same-possible-limit and
source-tilt conclusions do not select a unique
infrared limit, prove a nonzero pure-power amplitude,
or establish non-Gaussianity and Möbius covariance.
The original three-dimensional Ising target remains
open.

## Sources and inherited inputs

- [completion-subcritical-stability.md](completion-subcritical-stability.md):
  CS3, CS37--CS38 and CS45--CS47 supply the own-threshold
  convergence, compact hardness uniformity, and the
  already stated finite-range specification passage.
  This note strengthens its integrability and its
  critical state scope; it does not re-audit those
  unchanged proofs.
- [completion-critical-threshold.md](completion-critical-threshold.md),
  CT26, and
  [uniform-quadrature-completion.md](uniform-quadrature-completion.md):
  positive Gaussian quadrature gives ET7, with the
  whole quartic exponential weight retained.
- **GPPS:** T. S. Gunaratnam, C. Panagiotis, R. Panis
  and F. Severo, *Random tangled currents for
  \(\varphi^4\): translation invariant Gibbs measures
  and continuity of the phase transition*,
  [arXiv:2211.00319v2](https://arxiv.org/html/2211.00319v2).
  The inherited input is uniqueness of the tempered
  nearest-neighbor critical quartic state in
  dimension three, Theorem 1.3 and Proposition C.2.
  ET19 explicitly pays the empirical-square
  temperedness condition in its Definition 1.1 and
  equation (1.6), without an invariance assumption.
- [conditional-completion-transport.md](conditional-completion-transport.md)
  and the earlier physical source records supply
  the actual quartic GKS/GHS envelopes and the
  Hermite estimate in ET41, with their recorded
  proof status.

The checkerboard estimate ET17, uniformity over all
completion critical Gibbs states, exponential
transport ET24, and the full entire/tilted-field
bridge ET30--ET57 are the new author derivations.
