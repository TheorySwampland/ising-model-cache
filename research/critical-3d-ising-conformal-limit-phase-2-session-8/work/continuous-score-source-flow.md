# Fixed-coupling score noise and complete cubic-source experiments

Date: 2026-10-28 (America/Los_Angeles), seventh exploration batch.
Starting revision: 2b4400ed76ca5dc281ce0b6d05c7d4be92691549.
Status: author derivation with the dependencies specified below; not
independently reviewed or formally certified. No novelty claim is made.

## 1. What is added to the existing equation-of-motion calculation

Session 7 [EM] already proves the exact cubic-to-linear lattice identity,
all fixed-order score moment bounds, and a Gaussian score limit when the
hardening parameter tends to infinity. Those results are adopted, not
rederived as a new cubic projection. Session 9 [CN] already implements a
Gaussian source differential equation for bounded Ising block contacts.

The additions here concern the **actual continuous quartic law at fixed
coupling**:

1. Improved moment growth pays every real exponential of a square-summable
   score source, including on punctured free graphs.
2. The exact cubic identity becomes a comparison of complete nonlinear
   source experiments. Its filtered-linear version has log-normalizer
   and symmetric relative-entropy costs proportional to the source's
   squared lattice norm.
3. At its own volume fluctuation scale, the score converges to Gaussian
   white noise with an explicit **strictly positive fixed-coupling**
   intensity. It becomes independent of any joint subsequential limits
   of the physical field and its actual sitewise-sign field.
4. Differentiating sign sources creates faces at zero. Those terms are
   retained and bounded using their exact punctured-graph laws.

The physical and sign fields in conclusion 3 are not claimed to be
scalar multiples of one another. Their fixed-coupling scalar projection,
the full infrared law, and the conformal-limit target remain open.

## 2. Actual law, inherited identities, and source envelopes

Fix a sufficiently large finite g and its actual critical coupling
\(\beta=\beta_c(g)\). Let \(\mu_g\) be the critical free state of
\[
 d\mu_g(\phi)\ \propto\
 \exp\left\{\frac12\phi^TJ\phi-g\sum_x(\phi_x^2-1)^2\right\}d\phi,
 \qquad J_{xy}=\beta\mathbf1_{\{x\sim y\}}.
 \tag{CS1}
\]
The finite-graph convention counts each edge once. Write
\[
 s_x=\operatorname{sign}\phi_x,\quad
 X_w=\sum_xw_x\phi_x,\quad S_w=\sum_xw_xs_x,\quad
 R_x=\phi_x^3-\phi_x-\frac1{4g}\sum_yJ_{xy}\phi_y,\quad
 N_\lambda=\sqrt{2g}\sum_x\lambda_xR_x.
 \tag{CS2}
\]
The actual sign law is the pushforward of CS1, with its complete
generated interaction. No pair replacement is made.

For finite free graphs, and then finite-support sources in their free
limits, [EM, EM3, EM7, EM18--EM19] gives
\[
 E[R_w F]=\frac1{4g}E[D_wF],\qquad D_w=\sum_xw_x\partial_{\phi_x},
 \tag{CS3}
\]
\[
 \begin{split}
 E[N_\lambda N_\eta]&=E\mathcal V_{\lambda,\eta},\\
 \mathcal V_{\lambda,\eta}
 &=\frac12\sum_x\lambda_x\eta_x(3\phi_x^2-1)
                        -\frac1{8g}\lambda^TJ\eta .
 \end{split}
 \tag{CS4}
\]
This covariance is a contact covariance, even at criticality. The
derivative matrix need not be positive for every configuration.

Choose a fixed nonnegative smooth compact bump \(f_0\), at least one
on a sufficiently large unit cube. Set
\[
 v_{g,a}=E\left(\sum_xf_0(ax)\phi_x\right)^2,\qquad
 d_a=c_a\sqrt{v_{g,a}},\qquad
 \rho_a=c_a^2a^{-3},\qquad 0<a\le1,\quad c_a>0 .
 \tag{CS5}
\]
Assume \(d_a\le D\) and \(\rho_a\to0\). Actual variance normalization
means \(c_a=v_{g,a}^{-1/2}\). Define
\[
 \mathcal H=\{f:\langle z\rangle^4f\in H^2(\mathbb R^3)\},\qquad
 \mathcal H^+=\{f:\langle z\rangle^4f\in H^4(\mathbb R^3)\}.
 \tag{CS6}
\]
Their norms are the displayed weighted Sobolev norms.

The physical GKS/GHS estimates, and the physical-to-own-sign moment
comparison in [QF, QF18], imply
\[
 \|X_{c_af(a\cdot)}\|_p+
 \|S_{c_af(a\cdot)}\|_p
       \le C_g\sqrt p\,d_a\|f\|_{\mathcal H},\qquad p\ge2.
 \tag{CS7}
\]
The lower threshold on g here is fixed, not chosen separately for each
moment order. For physical fields this is the positive-source GHS
envelope, with absolute coefficients for a signed source. For signs it
uses the same-order physical/sign comparison and nonnegative even
sign monomials, not a GHS inequality for the effective sign action.

For clarity about spatial normalization, evaluation bounds
\(|f(z)|\le C\langle z\rangle^{-4}\|f\|_{\mathcal H}\). Divide the lattice
into translated macroscopic unit cubes. The physical variance on each
cube is at most a fixed multiple of \(v_{g,a}\), by stationarity and
containment in the reference bump. Minkowski and the summability of
the cube weights then give the absolute-coefficient variance needed
in CS7. No assumed power law enters this comparison.

The same upper envelope holds on every finite free subgraph or
single-site-punctured graph, with the full critical \(v_{g,a}\) on the
right. Physical nonnegative correlations increase when missing
vertices and bonds are restored. The finite-free-graph physical/sign
comparison used in QF18 has the same bounded degree and positive
present-edge hypotheses on a punctured graph. Thus its constants are
uniform in the deleted site and outer free volume. This scope will
be essential for the sign-face calculation.

## 3. A sharper moment estimate pays entire score sources

Here work on any finite free graph with maximum degree D and
\(0\le J_{xy}\le B\). Let \(p\ge1\) be an integer and
\(m=\max_x\|\phi_x\|_{2p+2}\). Integration by parts at a site attaining
the maximum gives
\[
 4g\,m^{2p+2}
 \le (4g+DB)m^{2p}+(2p-1)m^{2p-2}.
\]
Indeed the neighbor term is bounded by Hölder using the same
maximal \(L^{2p+2}\) norm. Dividing and solving the quadratic in
\(m^2\), rather than replacing its last term by a linear bound, gives
\[
 \sup_x\|\phi_x^2\|_p
 \le 1+\frac{DB}{4g}+\sqrt{\frac{2p-1}{4g}}.
 \tag{CS8}
\]
Increasing the integer p covers arbitrary finite moments.

The EM11 score recurrence and
\[
 D_wR_w=\sum_xw_x^2(3\phi_x^2-1)-\frac1{4g}w^TJw
\]
therefore imply, uniformly for \(g\ge1\) and bounded B,D,
\[
 \begin{split}
 \|R_w\|_{2p}^2
   &\le C\left[\frac p g+\left(\frac p g\right)^{3/2}\right]\|w\|_2^2,\\
 \|N_\lambda\|_p
   &\le C\left(\sqrt p+g^{-1/4}p^{3/4}\right)\|\lambda\|_2,
           \qquad p\ge2.
 \end{split}
 \tag{CS9}
\]
At any fixed \(g>0\) the second bound holds with a g-dependent
constant. The estimates use no convexity, spectral gap, or critical
decorrelation.

Global spin-flip symmetry makes every real score source symmetric.
Consequently, for each fixed g and L,
\[
 \sup_{\|\lambda\|_2\le L}E e^{tN_\lambda}<\infty
       \quad\text{uniformly on every bounded real t interval}.
 \tag{CS10}
\]
To verify this directly, expand in even moments. After division by
\((2p)!\), CS9 bounds the p-th summand by
\((C_{g,t,L})^{2p}p^{-p/2}\). The series converges for every fixed t.
The same estimate gives a locally uniform entire generating function.
For the unscaled score one also obtains the useful small-source bound
\[
 0\le\log E e^{tR_w}\le C_{g,L}t^2\|w\|_2^2
       \quad\text{if }|t|\|w\|_2\le L.
 \tag{CS11}
\]
Factor \(t^2\|w\|_2^2\) out of the even series; the remaining uniformly
convergent series proves this bound.

All constants are uniform over the finite graphs under consideration,
including punctured ones. Uniform higher moments and CS10 allow
passage to free limits. Completion in \(\ell^2\) defines the score
sources there, and CS9--CS11 remain valid. For Schwartz weights these
completions agree with the directly summed local polynomial field.
These estimates are the extra integrability input needed for cubic
tilts; a cubic observable cannot be treated as a globally Lipschitz
record.

## 4. Whole nonlinear cubic-source experiments at fixed g

Let \(w_x=c_af(ax)\) and define the two real sources
\[
 C_w=\sum_xw_x\phi_x^3,\qquad
 Y_w=X_{\,w+Jw/(4g)}.
 \tag{CS12}
\]
The inherited exact identity is \(C_w-Y_w=R_w\). If f belongs to
a fixed \(\mathcal H\) ball, CS7, boundedness of the finite shift
operator, and CS10 give
\[
 \sup_{0\le t\le1} E\exp\{q(Y_w+tR_w)\}\le C_{g,D,r,q}
       \quad\text{for every fixed real }q .
 \tag{CS13}
\]
Here \(\|w\|_2^2\le C\rho_a r^2\), and \(\rho_a\) is bounded along
the small-mesh sequence. Hölder combines the physical and score
envelopes. Every source in CS13 is odd, so its partition function is
at least one.

Let \(P^F=e^F\mu_g/Ee^F\), and use
\(D_{\rm sym}(P,Q)=D(P\Vert Q)+D(Q\Vert P)\). Along
\(F_t=Y_w+tR_w\), CS3 gives
\[
 E_{P^{F_t}}R_w
  =\frac1{4g}\left[
       w\cdot\left(w+\frac{Jw}{4g}\right)
                         +tE_{P^{F_t}}D_wR_w\right].
 \tag{CS14}
\]
Cauchy--Schwarz, CS8 and CS13 uniformly bound
\(E_{P^{F_t}}\phi_x^2\). Hence the absolute value of CS14 is at most
\(C_{g,D,r}\|w\|_2^2\). Integrate in t for the log partition
functions. For symmetric relative entropy use either the difference
of the two endpoint means in CS14 or its integral of tilted variance:
\[
 \boxed{\begin{split}
 |\log Ee^{C_w}-\log Ee^{Y_w}|&\le C_{g,D,r}\rho_a,\\
 D_{\rm sym}(P^{C_w},P^{Y_w})&\le C_{g,D,r}\rho_a,\\
 \|P^{C_w}-P^{Y_w}\|_{\rm TV}&\le C_{g,D,r}\sqrt{\rho_a}.
 \end{split}}
 \tag{CS15}
\]
The constants are uniform on the full fixed \(\mathcal H\) ball.
There is no finite source-jet truncation in these bounds.

For reference, the endpoint identity is particularly explicit:
\[
 D_{\rm sym}(P^{C_w},P^{Y_w})
 =\frac{3}{4g}\sum_xw_x^2E_{P^{C_w}}\phi_x^2
       -\frac{\|w\|_2^2}{4g}-\frac{w^TJw}{16g^2}\ge0.
 \tag{CS16}
\]
The inequality follows from relative entropy; individual Hessians
need not be positive.

The same differential identity, without division by a partition
function, works for complex sources. With complex w replace squared
coefficients by their absolute squares in the bound. CS13 bounds the
absolute exponential by the corresponding real-source envelopes.
Thus on bounded complex \(\mathcal H\) balls,
\[
 |Ee^{C_w}-Ee^{Y_w}|\le C_{g,D,r}\rho_a.
 \tag{CS17}
\]
Cauchy's formula gives the corresponding error for every fixed
mixed moment or derivative at zero. No complex logarithm is chosen
across a zero of a partition function.

### 4.1 Scalar matching with the spatial difference paid

Put
\[
 c_3(g)=1+\frac{3\beta}{2g},\qquad
 (\mathscr D_af)(z)=\sum_{i=1}^3
       [f(z+ae_i)+f(z-ae_i)-2f(z)].
\]
Then the exact EM15 identity is
\[
 C_w-c_3(g)X_w
       =R_w+\frac{\beta}{4g}X_{\,c_a(\mathscr D_af)(a\cdot)}.
 \tag{CS18}
\]
For \(f\in\mathcal H^+\), translations and Taylor's integral formula
give
\(\|\mathscr D_af\|_{\mathcal H}\le Ca^2\|f\|_{\mathcal H^+}\).
Consequently the difference in CS18 has \(L^4\) norm at most
\(C_{g,r}(\sqrt{\rho_a}+d_aa^2)\). CS13 pays the exponential
envelopes along the straight interpolation between the cubic and
scalar-linear sources. Its tilted-variance formula gives
\[
 \boxed{\begin{split}
 D_{\rm sym}(P^{C_w},P^{c_3(g)X_w})
       &\le C_{g,D,r}(\rho_a+d_a^2a^4),\\
 \|P^{C_w}-P^{c_3(g)X_w}\|_{\rm TV}
       &\le C_{g,D,r}(\sqrt{\rho_a}+d_aa^2).
 \end{split}}
 \tag{CS19}
\]
These bounds hold on the entire fixed \(\mathcal H^+\) ball.

One also has
\[
 |\log Ee^{C_w}-\log Ee^{c_3(g)X_w}|
       \le C_{g,D,r}(\rho_a+d_a^2a^2).
 \tag{CS20}
\]
Indeed CS15 pays the score. For the remaining two linear sources,
interpolate through \(L_t=c_3(g)X_w+
t(\beta/(4g))X_{c_a\mathscr D_af}\). The difference source has zero
mean under \(\mu_g\). Write
\(E[L_\Delta e^{L_t}]=E[L_\Delta(e^{L_t}-1)]\), and use
\(|e^u-1|\le |u|(1+e^u)\), CS7 and the exponential envelope. Its
expectation is \(O(d_a^2a^2)\). The identical argument proves the
complex generating-function version of CS20.

These are same-prior experiments on the actual physical configuration.
Identity is a source-independent comparison kernel; pushing forward
to any prescribed joint observation preserves the total-variation
and relative-entropy upper bounds. The conclusion is stronger than
matching finitely many Taylor coefficients, but remains a
cubic-to-linear observable comparison within CS1.

## 5. The fixed-g score intensity and its strict positivity

At criticality, let \(G_g(x)=E\phi_0\phi_x\) and
\(m_2(g)=E\phi_0^2\). The GS/Lebowitz and GKS inequalities give
\[
 0\le\operatorname{Cov}(\phi_x^2,\phi_y^2)
       \le2G_g(x-y)^2\le \frac{C_g}{(1+|x-y|)^2}.
 \tag{CS21}
\]
Here the four-point upper inequality can be obtained by expanding
positive GS block averages in the Ising four-point inequality and
passing to the quartic limit. Repeated sites are allowed. The lower
inequality is GKS for the two squared monomials. The final bound is
the three-dimensional quartic infrared/MMS bound. Precise primary
sources for these inherited model facts are listed in Section 8.

For each fixed Schwartz h, CS21 implies
\[
 \left\|a^3\sum_xh(ax)(\phi_x^2-m_2(g))\right\|_2
                       \le C_{g,h}a .
 \tag{CS22}
\]
For example, the discrete Schwartz convolution satisfies
\(a^3\sum_x|h(ax)h(a(x+z))|
 \le C_{h,M}(1+a|z|)^{-M}\).
For \(M>3\), summing this bound against \((1+|z|)^{-2}\) costs
\(O(a^{-1})\). The variance in CS22 is therefore \(O(a^2)\).
No quantitative clustering theorem for arbitrary even records is
needed.

Define
\[
 \mathcal N_a(f)=N_{a^{3/2}f(a\cdot)},\qquad
 \gamma_g=\frac{3m_2(g)-1}{2}-\frac{3\beta_c(g)}{4g}.
 \tag{CS23}
\]
For fixed Schwartz f,h, CS4 and CS22, with the elementary Riemann
sum and nearest-neighbor shift errors, give
\[
 \left\|\mathcal V_{a^{3/2}f(a\cdot),\,a^{3/2}h(a\cdot)}
                    -\gamma_g\int_{\mathbb R^3}fh\right\|_2
                       \le C_{g,f,h}a .
 \tag{CS24}
\]
Thus the fixed-g random Stein matrix self-averages even though
the pointwise hardening estimate EM21 does not tend to zero at
fixed g.

### 5.1 A conditional cubic lower bound

Nonnegativity of \(\gamma_g\) follows from covariance, but a positive
white-noise intensity requires more. For a real H let
\[
 \pi_{g,H}(dt)=
  \frac{e^{-g(t^2-1)^2+Ht}\,dt}
       {\int_{\mathbb R}e^{-g(u^2-1)^2+Hu}\,du},
\quad
 q_g(H)=\operatorname{Var}_{\pi_{g,H}}(t^3)
       -\frac{\operatorname{Cov}_{\pi_{g,H}}(t^3,t)^2}
                    {\operatorname{Var}_{\pi_{g,H}}(t)}.
 \tag{CS25}
\]
Every denominator is positive and \(q_g(H)>0\): equality in
Cauchy--Schwarz would make \(t^3\) affine in t almost surely under
a strictly positive density on the real line. Its mean below is
finite by the sixth moment. Set
\[
 H_0=\beta\sum_{y\sim0}\phi_y,\qquad
 \bar q_g=E_{\mu_g}q_g(H_0)>0 .
\]
Condition on one lattice parity. The other parity's physical spins
are independent with these one-site laws. As a function of a hidden
spin \(\phi_i\), the score sum \(R_w\) has the term
\[
 w_i\phi_i^3-
 \left(w_i+\frac1{4g}\sum_{y\sim i}J_{iy}w_y\right)\phi_i .
\]
All other hidden spins enter separate terms. Minimizing its
conditional variance over the linear coefficient gives
\(\operatorname{Var}(R_w)\ge\bar q_g\sum_{i\ {\rm hidden}}w_i^2\).
Use either parity and take the larger squared-weight sum:
\[
 \operatorname{Var}(N_w)\ge g\bar q_g\|w\|_2^2.
 \tag{CS26}
\]
Apply this to \(w=a^{3/2}f(a\cdot)\) and use CS24:
\[
 \boxed{\gamma_g\ge g\bar q_g>0.}
 \tag{CS27}
\]
This uses the actual quartic conditional laws at fixed g.
The previously proved radial bound additionally gives
\(\gamma_g=1+O(g^{-1/2})\) as g tends to infinity; it is not the
reason for positivity at fixed g.

## 6. Joint entire-source factorization, including actual signs

For fixed finite Schwartz collections, define slow fields
\[
 \Phi_a^\phi(h)=c_a\sum_xh(ax)\phi_x,\qquad
 \Phi_a^s(k)=c_a\sum_xk(ax)s_x .
 \tag{CS28}
\]
Let \(X=X_{w^\phi}+S_{w^s}\), where \(w^\phi,w^s\) are finite
complex combinations of these slow weights. Let
\(\lambda=a^{3/2}f(a\cdot)\) be a complex combination of finitely
many noise tests. All coefficient vectors range over fixed
bounded sets. CS7 and CS10 pay
\(E\exp(2\operatorname{Re}(X+tN_\lambda))\) uniformly for
\(0\le t\le1\).

For smooth physical sources alone, CS3 is already the Stein
identity. The derivative of a sign source must instead be taken
distributionally:
\[
 \partial_{\phi_x}e^{w_x^s\operatorname{sign}\phi_x}
                      =2\sinh(w_x^s)\,\delta_0(\phi_x).
 \tag{CS29}
\]
Integration by parts on the two half-lines, followed by integration
over the other coordinates, proves this formula in the needed
expectations. Treating the derivative as zero would lose the
physical/sign contact.

### 6.1 The exact face law and its envelope

In a finite free graph, the density at \(\phi_x=0\) times the
conditional law of all other coordinates is
\(p_x(0)\mu_g^{\setminus x}\). The latter is exactly the quartic
free law with x and its incident bonds removed. Its density
prefactor satisfies
\[
 p_x(0)\le
 \frac{e^{-g}}{\int_{\mathbb R}e^{-g(t^2-1)^2}\,dt}
                      =:b_g<\infty .
 \tag{CS30}
\]
For an exterior field H the denominator gains the factor
\(\cosh(Ht)\) after symmetry and is no smaller than its H=0 value.
Equivalently integrate out x before normalizing. The bound is
uniform in graph and site. For large g, \(b_g\le C\sqrt g\,e^{-g}\),
though this extra smallness is not needed.

On this face the score source is exactly
\[
 N_\lambda\big|_{\phi_x=0}
  =N^{\setminus x}_{\lambda\mathbf1_{\{y\ne x\}}}
       -\frac{\lambda_x}{\sqrt{8g}}\sum_{y\sim x}J_{xy}\phi_y .
 \tag{CS31}
\]
Scores at the other sites are precisely their punctured-graph
scores. The last term is an explicit local linear source.

The punctured physical/sign envelope after CS7, the graph-uniform
score envelope CS10, and the bounded coefficient of CS31's local
term show that the absolute face integral of
\(\exp(X+tN_\lambda)\), with the sign factor at x removed, is
bounded by a constant independent of a,x and the outer volume.
Use Hölder for the three factors. Here
\(\|\lambda\|_2=O(1)\), \(\|w^\phi\|_2+\|w^s\|_2=O(\sqrt{\rho_a})\),
and their individual coefficients are bounded. These are estimates
under the actual punctured law; the original unpunctured
expectation is not substituted for it.

Consequently the full face term in the score integration by parts
satisfies
\[
 |\mathcal B(t)|
 \le \frac{C_{g,D}}{\sqrt{8g}}
      \sum_x|\lambda_x|\,|2\sinh(w_x^s)|
 \le C_{g,D}\|\lambda\|_2\|w^s\|_2
 \le C_{g,D}\sqrt{\rho_a}.
 \tag{CS32}
\]
The constants also depend on the fixed test and parameter sets.
The middle inequality uses the common bounded range of \(w_x^s\).
Finite support is handled first; CS7--CS10 and the same bounds
allow the infinite-volume and Schwartz-tail limits. No arbitrary
non-free punctured Gibbs phase is inserted.

### 6.2 The Gaussian differential equation

For \(Z(t)=E e^{X+tN_\lambda}\), the exact half-line integration
by parts yields
\[
 Z'(t)
 =tE[\mathcal V_{\lambda,\lambda}e^{X+tN_\lambda}]
   +\frac{\lambda\cdot w^\phi}{\sqrt{8g}}Z(t)+\mathcal B(t).
 \tag{CS33}
\]
Bilinear products in this formula are not complex Hermitian products.
CS24 and Cauchy--Schwarz bound the error made by replacing
\(\mathcal V_{\lambda,\lambda}\) by
\(\gamma_g\int f^2\) by \(C_ga\). The physical derivative term is
\(O_g(\sqrt{\rho_a})\), and CS32 pays the sign derivative. Solve
the scalar differential equation on \(0\le t\le1\); its integrating
factor is bounded on the stipulated complex parameter sets. This
proves
\[
 \boxed{
 \left|E e^{X+N_\lambda}
        -E e^X\exp\left\{\frac{\gamma_g}{2}\int f^2\right\}\right|
       \le C_{g,D,\mathrm{tests},\mathrm{parameters}}
                                (a+\sqrt{\rho_a}).}
 \tag{CS34}
\]
Equivalently, for arbitrary fixed finite collections,
\[
 \begin{split}
 &E\exp\left\{
    \sum_jz_j\Phi_a^\phi(h_j)+\sum_kv_k\Phi_a^s(k_k)
                       +\sum_i u_i\mathcal N_a(f_i)\right\}\\
 &\quad-
 E\exp\left\{\sum_jz_j\Phi_a^\phi(h_j)
                           +\sum_kv_k\Phi_a^s(k_k)\right\}
 \exp\left\{\frac{\gamma_g}{2}
                 \sum_{i,l}u_i u_l\int f_i f_l\right\}
       =O_{g,D}(a+\sqrt{\rho_a})
 \end{split}
 \tag{CS35}
\]
uniformly on every fixed bounded complex parameter set. Thus the
noise becomes independent of the **joint** slow-field limit; no
independence of the two slow fields is inferred.

For purely imaginary slow and noise parameters, the physical-only
version needs no slow-field exponential envelope, since the
exponential has modulus one. The sign version still has the same
boundary formula; its face modulus is one as well. Bounded
\(d_a\) is used here to obtain the stronger entire-source and
all-moment conclusions, rather than merely characteristic functions.

Cauchy's formula applied on a slightly larger fixed parameter ball
gives CS35 for all fixed mixed moments. CS9 and the lattice sampling
bound also give
\(\|\mathcal N_a(f)\|_p\le C_{g,p}\|f\|_{\mathcal H}\).
A Hilbert--Schmidt embedding from a stronger weighted Sobolev test
space into \(\mathcal H\) supplies uniform distribution-valued
moments; a further compact embedding gives tightness in
\(\mathcal S'\). This is the same finite-coordinate argument used
in [NF, NF25--NF29], with CS9 as its scalar moment input. CS7
supplies joint tightness for the two slow fields. Every joint
subsequential limit is therefore
\[
 (\Phi^\phi,\Phi^s,\sqrt{\gamma_g}\,W),
 \qquad W\text{ standard white noise independent of }
                      (\Phi^\phi,\Phi^s).
 \tag{CS36}
\]
The noise marginal has a unique full-mesh limit. Uniqueness of the
slow-field pair is not claimed.

## 7. Rates, scope, and the remaining physical projection

The new actual-sign susceptibility bound [PC, PC7--PC9], together
with physical/sign variance comparability, gives at variance
normalization
\[
 \rho_a\le C_g a^{4/3}.
 \tag{CS37}
\]
Thus CS34 has the concrete bound \(O_g(a^{2/3})\) for the joint
physical/own-sign cylinders. CS15 costs \(O_g(a^{4/3})\) in
symmetric relative entropy, and CS19 has the same leading upper
bound. Without that improvement the inherited
\(\rho_a\le C_ga\) already suffices for every limit proved here.

The fixed-g white-noise result does not assert that the magnetic
field is Gaussian. It isolates an exact local equation-of-motion
score whose covariance is supported on contacts and whose
conditional cubic component has positive variance. The same
score is negligible at magnetic variance normalization but
visible at its distinct \(a^{3/2}\) normalization.

Likewise CS18 is a lattice composite matching identity. It does
not construct a pointwise cube of a limiting distribution.
Dividing a vanishing magnetic-scale error by \(a^2\) would amplify
the score noise and needs a separate argument. Neither a continuum
equation \(\Delta\Phi=\lambda\Phi^3\) nor a new operator dimension
follows from CS18.

For the actual odd conditional mean \(m_0=E(\phi_0\mid s)\), its
full cubic-symmetric sign remainder remains after the known
spatial Laplacian is removed. The score result does not give that
remainder's scalar coefficient. The unresolved physical/sign
projection must still be proved by an actual current-mixing,
conditional-predictor, or other infrared argument. The Poisson
obstruction in [PC] further shows why static nullity alone is
insufficient to promise a uniformly cheap heatbath corrector.

## 8. Dependencies and source scope

- [EM]: [session 7, equation-of-motion-matching.md](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/equation-of-motion-matching.md),
  EM3, EM7, EM11 and EM15--EM26. Exact IBP, the score recurrence,
  cubic matching and the moving-hardening Gaussian result are
  inherited. CS8 improves the p-dependence; CS24 supplies the
  missing fixed-g averaging input.
- [CN]: [session 9, contact-gaussian-sector.md](../../critical-3d-ising-conformal-limit-phase-2-session-9/work/contact-gaussian-sector.md).
  Gaussian source-flow methodology and bounded Ising contact
  factorization are credited. That result does not include the
  unbounded continuous score or its physical-sign faces.
- [QF]: [quantitative-full-law-coupling.md](quantitative-full-law-coupling.md),
  Sections 2--4, especially the finite-free-graph scope and QF18.
  The physical/sign moment comparison and graph-monotone
  physical envelope are adopted with their BO/QT dependencies.
- Aizenman--Duminil-Copin,
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
  Section 2, (3.11), and (6.44): GS approximation and
  dimension-independent correlation inequalities used in CS21.
  No dimension-four triviality theorem is imported.
- Duminil-Copin--Panis,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
  equation (1.6) and its stated quartic scope: the critical
  pointwise upper bound in CS21.
- [NF]: [nonlinear-fiber-comparison.md](nonlinear-fiber-comparison.md),
  the weighted Hilbert--Schmidt field completion.
- [PC]: [block-projection-closure.md](block-projection-closure.md),
  the new fixed-g susceptibility improvement and the distinct
  static-null/Poisson-cost obstruction.

Other-unit inputs were read at the starting revision above. All new
steps are analytic author arguments. No finite-volume computation is
used to certify a continuum limit, and the original target remains
unresolved.

[EM]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/equation-of-motion-matching.md
[CN]: ../../critical-3d-ising-conformal-limit-phase-2-session-9/work/contact-gaussian-sector.md
[QF]: quantitative-full-law-coupling.md
[NF]: nonlinear-fiber-comparison.md
[PC]: block-projection-closure.md

