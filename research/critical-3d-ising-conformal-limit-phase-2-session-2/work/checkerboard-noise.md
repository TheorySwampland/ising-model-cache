# Exact checkerboard integration: independent ultraviolet noise and its source counterterm

Date: 2026-10-27. Exploration from main
c2e894f5e02b5b57601a2571180929ef1dd008fd. The measure is the prescribed
infinite free critical nearest-neighbor Ising state. These are written
derivations, not an independent review or a formal verification.

## 1. Outcome and scope

Retain the odd sublattice and integrate out the even spins. The eliminated
spins are conditionally independent in the actual measure. Their centered
fluctuations, normalized at the ordinary volume square-root scale, tend
to a white noise that is asymptotically independent of every bounded
observable of the retained spins, including mesh-dependent observables.
At the pressure normalization their amplitude tends to zero.

The conditional logarithmic source correction has a deterministic leading
quadratic term. It changes covariance at order b_a^2 a^(-3), whereas every
fixed higher connected cumulant changes by o(b_a^2 a^(-3)). Reconstructing
with the exact source-dependent single-site conditional kernels improves
the retained-source approximation to o(b_a^4 a^(-6)) in both relative
entropy directions.

The zero-source retained action is also explicit and finite range, but it
contains a strictly negative four-spin coefficient. The calculation pays
one local integration and its source error. It does not close an iterated
interaction norm, produce a nonzero pressure tangent, or prove a positive
continuum fourth-cumulant defect.

The basic checkerboard conditional-independence observation was already
used for the spectral lower bound in [conditional-locality.md,
CL12](conditional-locality.md). The results below develop its exact local
action, the joint fluctuation limit and the leading source correction.

## 2. Exact conditional product and retained action

Write
\[
 E=\{x\in\mathbb Z^3:x_1+x_2+x_3\text{ is even}\},\qquad
 O=\mathbb Z^3\setminus E,\qquad
 \mathcal O=\sigma(\sigma_y:y\in O).
 \tag{CB1}
\]
Every neighbor of an even vertex is odd. For x in E set
\[
 H_x=\beta_c\sum_{y:y\sim x}\sigma_y,\qquad
 m_x=\tanh H_x,\qquad v_x=1-m_x^2=\operatorname{sech}^2H_x.
 \tag{CB2}
\]
The finite-set DLR equations give, almost surely,
\[
 \mu(d\sigma_E\mid\mathcal O)
 =\bigotimes_{x\in E}
       \frac{e^{H_x\sigma_x}}{2\cosh H_x},
 \qquad s_c:=\operatorname{sech}^2(6\beta_c)\le v_x\le1.
 \tag{CB3}
\]
Indeed, conditional on all other spins, any finite subset of E has no
internal edges and its local fields depend only on O. Conditional
expectation onto O leaves that finite product unchanged. This identifies
all finite conditional marginals and hence the infinite product kernel.
No thermodynamic limit of a possibly nonunique hidden-spin system is
being assumed.

Let nu be the O marginal. Integrating the even spins on a finite graph
gives a product of factors 2 cosh H_x. Equivalently, the infinite marginal
has the local Gibbs specification with exponent
\[
 \sum_{x\in E} U_x(\sigma_{N(x)}),\qquad
 U_x(s)=\log\left[2\cosh\left(\beta_c\sum_{y\in N(x)}s_y\right)\right].
 \tag{CB4}
\]
For a finite change of odd spins only the finitely many factors meeting
that set enter the conditional density. This is the meaning of (CB4);
an infinite product is not asserted to be normalizable. Each factor
contains six odd spins within lattice diameter two.

Here is an explicit obstruction to retaining the class of ferromagnetic
pair actions. Write L_j=log cosh(j beta_c). The permutation-invariant
Walsh expansion of one factor is
\[
 U_x=\log2+u_0
    +u_2\sum_{|A|=2}\sigma_A
    +u_4\sum_{|A|=4}\sigma_A+u_6\sigma_{N(x)},
 \tag{CB5}
\]
where A runs over subsets of N(x), and
\[
 \begin{aligned}
 32u_0&=L_6+6L_4+15L_2,\\
 32u_2&=L_6+2L_4-L_2,\\
 32u_4&=L_6-2L_4-L_2,\\
 32u_6&=L_6-6L_4+15L_2.
 \end{aligned}
 \tag{CB6}
\]
These identities follow by averaging U_x sigma_A over the 64 equally
weighted sign configurations. In particular,
\[
 u_4=\frac1{32}\log
  \frac{\cosh(6\beta_c)}{\cosh^2(4\beta_c)\cosh(2\beta_c)}<0.
 \tag{CB7}
\]
For t>0 and c=cosh t,
\[
 c\cosh^2(2t)-\cosh(3t)=4c(c^2-1)^2>0,
\]
which proves the strict sign with t=2 beta_c. Marginal FKG and positive
spin-source inequalities inherited from the original model still hold;
they do not require all coefficients of this many-spin expansion to be
nonnegative. A nonlinear predictor-source tilt is a separate object and
does not automatically inherit those inequalities.

## 3. Pressure field and the eliminated residual

Use the already established conventions
\[
 b_a=P^{-1}(a^3),\qquad
 X_a(f)=b_a\sum_x f(ax)\sigma_x,\qquad
 \epsilon_a^2=b_a^2a^{-3}\le C a^{3/2}\longrightarrow0.
 \tag{CB8}
\]
The bound follows from P(h)>=c h^(4/3). The source estimates in
[source-growth.md](source-growth.md) give uniform exponential moments of
every fixed finite family of these Schwartz observables. In particular,
for every bounded set of real Schwartz tests and every fixed T,
sup E exp(T |X_a(f)|)<infinity. The more precise continuous seminorm
bounds used there are available throughout this note.

Define the actual retained predictor and its residual by
\[
 \begin{aligned}
 M_a(f)&=E[X_a(f)\mid\mathcal O]
   =b_a\sum_{y\in O}f(ay)\sigma_y
       +b_a\sum_{x\in E}f(ax)m_x,\\
 R_a(f)&=X_a(f)-M_a(f)
       =b_a\sum_{x\in E}f(ax)(\sigma_x-m_x).
 \end{aligned}
 \tag{CB9}
\]
These sums converge absolutely at each fixed mesh. Conditional Hoeffding
on the independent spins in (CB3) gives the all-record bound
\[
 E[e^{tR_a(f)}\mid\mathcal O]
 \le \exp\left(\frac{t^2b_a^2}{2}
                    \sum_{x\in E}f(ax)^2\right).
 \tag{CB10}
\]
Thus ||R_a(f)||_p<=C_(p,f) epsilon_a for every finite p. Jensen gives
uniform exponential moments for M_a(f) from those for X_a(f). All
pressure-tangent laws and all their mixed moments are therefore also
limits of the local, O-measurable predictors M_a.

For a real test f, the exact centered conditional log mgf at t=1 is
\[
 \begin{aligned}
 W_a(f)&=\log E[e^{R_a(f)}\mid\mathcal O]\\
 &=\sum_{x\in E}\{
  \log\cosh(H_x+b_af(ax))-\log\cosh H_x-b_af(ax)m_x\}.
 \end{aligned}
 \tag{CB11}
\]
It satisfies, for every retained record,
\[
 0\le W_a(f)\le\frac{b_a^2}{2}\sum_{x\in E}f(ax)^2,
 \qquad
 W_a(f)=\frac{b_a^2}{2}\sum_{x\in E}f(ax)^2v_x
               +O\left(b_a^3\sum_{x\in E}|f(ax)|^3\right).
 \tag{CB12}
\]
The remainder is uniform in the odd spins because the third derivative
of log cosh is uniformly bounded on the real line. The sampled Schwartz
sum makes it O_f(epsilon_a^2 b_a).

## 4. A deterministic local variance density

Put
\[
 \bar v=E_\mu v_0,\qquad s_c\le\bar v\le1.
 \tag{CB13}
\]
The critical-continuity input already used in this unit is
m^+(beta_c)=0 for the nearest-neighbor model in dimension three.
Its primary reference is Aizenman--Duminil-Copin--Sidoravicius,
[arXiv:1311.1937v3](https://arxiv.org/abs/1311.1937v3),
Theorem 1.2 and its reflection-positive application in Section 1.4;
Appendix B records the corresponding Gibbs-state consequence.

For clarity, the mixing needed here follows directly from that input.
Fix a bounded local A with support K. For a box Lambda containing K,
couple its plus and minus boundary laws monotonically. The probability
that the two configurations disagree somewhere in K is at most
\[
 \sum_{x\in K}\langle\sigma_x\rangle_\Lambda^+.
 \tag{CB14}
\]
Every other boundary law can be included between the same extreme
configurations. Critical continuity makes (CB14) tend to zero as Lambda
increases. The DLR equations consequently give
\[
 \|E[A\mid\sigma_{\Lambda^c}]-EA\|_\infty\longrightarrow0.
 \tag{CB15}
\]
The bound is meant for versions supplied by the finite-volume kernels.
For any bounded local B whose translated support is outside Lambda,
(CB15) bounds Cov(A,tau_z B) by the displayed norm times ||B||_infinity.
In particular Cov(v_0,v_z)->0 along the even sublattice. No summable
mixing rate is required.

For every Schwartz q, and every finite p,
\[
 a^3\sum_{x\in E}q(ax)v_x
       \longrightarrow\frac{\bar v}{2}\int_{\mathbb R^3}q(u)\,du
       \quad\hbox{in }L^p(\mu).
 \tag{CB16}
\]
The expectation converges by the density-1/2 Riemann sum. To bound the
variance, split pairs into |x-y|<=R and its complement. The first sum is
O_q(a^3 R^3); the second is bounded by
C_q sup_(|z|>R,z in E)|Cov(v_0,v_z)|. First send a to zero and then R to
infinity. Absolute summability of the sampled Schwartz weights also
gives a deterministic bound, so L^2 convergence extends to every finite
L^p. This proof includes complex q by separating real and imaginary
parts.

The same convergence holds under fixed bounded smooth-source families
whose densities have a uniformly bounded L^r(mu) norm for some r>1.
Hölder and (CB16) prove the statement. Such bounds hold for both the
original source tilts e^(X_a)/Z_X and predictor tilts e^(M_a)/Z_M, by
the source estimate and Jensen. This extension does not cover arbitrary
retained-record reweightings of unbounded entropy or unbounded density.

## 5. A white-noise limit independent of the retained field

At its own volume square-root normalization, define
\[
 \Xi_a(f)=a^{3/2}\sum_{x\in E}f(ax)(\sigma_x-m_x),
 \qquad R_a(f)=\epsilon_a\Xi_a(f).
 \tag{CB17}
\]
The conditional characteristic function has the uniform expansion
\[
 \log E[e^{i\Xi_a(f)}\mid\mathcal O]
 =-\frac{a^3}{2}\sum_{x\in E}f(ax)^2v_x+O_f(a^{3/2}).
 \tag{CB18}
\]
To justify the logarithm, use the analytic logarithm of cosh in a fixed
strip |Im z|<pi/4, valid for all real H_x, and take a small enough that
a^(3/2)||f||_infinity lies in that strip. The cubic sum is bounded by
C a^(9/2) sum_E |f(ax)|^3=O_f(a^(3/2)). Thus (CB16) yields
\[
 E[e^{i\Xi_a(f)}\mid\mathcal O]
     \longrightarrow
       \exp\left(-\frac{\bar v}{4}\int f^2\right)
       \quad\hbox{in }L^p(\mu),\quad p<\infty.
 \tag{CB19}
\]
For every family of O-measurable H_a with |H_a|<=1,
\[
 E[H_a e^{i\Xi_a(f)}]
 -E[H_a]\exp\left(-\frac{\bar v}{4}\int f^2\right)
 \longrightarrow0.
 \tag{CB20}
\]
Replacing f by any real linear combination of finitely many tests gives
the joint assertion. Applying conditional Hoeffding at this normalization
also gives a uniform continuous Schwartz second-moment bound and all
fixed moments. Characteristic-functional tightness in S', followed by
the just-proved identification, yields
\[
 \Xi_a\ \Rightarrow\ W,\qquad
 E[W(f)W(g)]=\frac{\bar v}{2}\int fg.
 \tag{CB21}
\]
This convergence holds along all meshes, with convergence of every
mixed Schwartz moment. W is centered Gaussian white noise.

Along any pressure-tangent subsequence X_(a_j)=>Phi,
\[
 (X_{a_j},\Xi_{a_j})\ \Rightarrow\ (\Phi,W),
          \qquad W\text{ is independent of }\Phi.
 \tag{CB22}
\]
Indeed, M_a is O measurable, so (CB20) factors the joint characteristic
function of (M_a,Xi_a); (CB10) transfers it to (X_a,Xi_a). Uniform moments
give all mixed-moment convergence as well. Phi may be zero. Equation
(CB22) is a limit of two differently normalized observables. It does
not put a white-noise covariance term inside Phi: the residual enters
X_a with the vanishing coefficient epsilon_a.

## 6. Leading source correction and connected cumulants

Combining (CB12) and (CB16) gives, in every finite L^p,
\[
 \frac{W_a(f)}{\epsilon_a^2}
       \longrightarrow c(f):=\frac{\bar v}{4}\int f^2.
 \tag{CB23}
\]
The preceding source-tilt extension applies. There is no asserted
polynomial rate in this little-o statement: the local variance-density
averaging used critical uniqueness without a quantitative mixing rate.

Let f_1,...,f_k be fixed real Schwartz tests, F_z=sum_j z_j f_j, and
\[
 Z_{X,a}(z)=E e^{X_a(F_z)},\qquad
 Z_{M,a}(z)=E e^{M_a(F_z)},\qquad
 c(z)=\frac{\bar v}{4}\int F_z(u)^2\,du.
 \tag{CB24}
\]
The square in c(z) is bilinear, without complex conjugation. For every
compact set of complex z,
\[
 Z_{X,a}(z)
      =e^{\epsilon_a^2c(z)}Z_{M,a}(z)+o(\epsilon_a^2),
 \tag{CB25}
\]
uniformly on that set. To see this, the strip argument used for (CB18)
gives the complex version of (CB12), uniformly on compact z sets. Its
quadratic coefficient is a finite sum of the variables in (CB16) with
q=f_i f_j. Thus W_a(F_z)-epsilon_a^2 c(z)=o_(L^p)(epsilon_a^2), uniformly
there, while |W_a(F_z)|<=C epsilon_a^2. The exact identity
Z_X=E[e^(M_a) e^(W_a)], Hölder, and the uniform exponential bound on
Re M_a prove (CB25).

Uniform exponential moments also give a common small complex
neighborhood of zero on which both partition functions stay away from
zero: bound |Z(z)-1| by E[|M_a(F_z)| exp(|M_a(F_z)|)], or its X version.
Taking analytic logarithms in (CB25) and using Cauchy estimates gives
the mixed-cumulant conclusion
\[
 \kappa_n(X_a(f_1),\ldots,X_a(f_n))
 -\kappa_n(M_a(f_1),\ldots,M_a(f_n))
       =o(\epsilon_a^2),\qquad n\ge3.
 \tag{CB26}
\]
For n=2 the exact conditional-variance identity is stronger:
\[
 \begin{aligned}
 &\operatorname{Cov}(X_a(f),X_a(g))
   -\operatorname{Cov}(M_a(f),M_a(g))\\
 &\hspace{1cm}=b_a^2\bar v\sum_{x\in E}f(ax)g(ax)
   =\epsilon_a^2\frac{\bar v}{2}\int fg+o(\epsilon_a^2).
 \end{aligned}
 \tag{CB27}
\]
Both first cumulants vanish by spin flip. Odd-order zero-source
cumulants vanish exactly. For example, the fourth-cumulant difference
is little-o of the explicit covariance correction, rather than just
bounded by a constant times that correction.

## 7. Two reconstruction kernels and their entropy costs

Fix a real f, suppress a, and let mu_f=e^X mu/Z_X. Its retained marginal
has density e^(M+W)/Z_X relative to nu. Its even-spin conditional law is
the product (CB3) with H_x replaced by H_x+b_a f(ax).

First use this exact source-dependent conditional kernel, but replace
the retained marginal by the predictor-source law e^M nu/Z_M. The
reconstructed full-spin law is exactly
\[
 d\widetilde\mu_f=\frac{e^{X-W}}{Z_M}\,d\mu.
 \tag{CB28}
\]
The relative-entropy chain rule reduces both divergences between mu_f
and tilde_mu_f to the divergences of their retained marginals. Set
F(t)=log E_nu exp(M+tW), 0<=t<=1. Then F''(t)=Var_(nu_t)(W), and
\[
 \begin{aligned}
 D(\mu_f\Vert\widetilde\mu_f)&=\int_0^1 t F''(t)\,dt,\\
 D(\widetilde\mu_f\Vert\mu_f)&=\int_0^1(1-t)F''(t)\,dt.
 \end{aligned}
 \tag{CB29}
\]
The measures nu_t have uniformly bounded L^2(nu) density, since W is
uniformly O(epsilon_a^2), E e^(2M) is bounded, and E e^M>=1.
Equation (CB23) in L^4 therefore gives
sup_t F''(t)=o(epsilon_a^4). Consequently
\[
 \boxed{\quad
 D(\mu_f\Vert\widetilde\mu_f)
 +D(\widetilde\mu_f\Vert\mu_f)=o(\epsilon_a^4),\qquad
 \|\mu_f-\widetilde\mu_f\|_{\rm TV}=o(\epsilon_a^2).
 \quad}
 \tag{CB30}
\]
The source-dependent kernel matters in this claim. The uniform
all-record bound alone would give O(epsilon_a^4) for the entropies;
the little-o improvement uses the actual retained law and its bounded
smooth-source tilts. Arbitrary retained-record weights can destroy
that improvement.

For comparison, let K_0 be the actual zero-source checkerboard
heat-bath kernel: it keeps O fixed and resamples E from (CB3). The law
mu_f K_0 keeps the exact source-dependent O marginal but resets the
conditional source. Direct Bernoulli relative entropy gives
\[
 \begin{aligned}
 D(\mu_f\Vert\mu_fK_0)
     &=\epsilon_a^2 c(f)+o(\epsilon_a^2),\\
 D(\mu_fK_0\Vert\mu_f)
     &=\epsilon_a^2 c(f)+o(\epsilon_a^2).
 \end{aligned}
 \tag{CB31}
\]
For the first line, the conditional entropy at x is
u_x tanh(H_x+u_x)-log cosh(H_x+u_x)+log cosh H_x, with u_x=b_a f(ax).
For the second it is log cosh(H_x+u_x)-log cosh H_x-u_x tanh H_x.
Both equal u_x^2 v_x/2+O(|u_x|^3). Average under the exact retained
source marginal and apply (CB16), whose use is justified by its uniform
L^2 density bound. This also identifies the leading information lost
by one genuine zero-source local integration.

## 8. What can and cannot be iterated

The exact dictionary for this step is
\[
 X_a=M_a+\epsilon_a\Xi_a,\qquad
 \log E[e^{X_a(f)}\mid\mathcal O]
    =M_a(f)+\epsilon_a^2 c(f)+o_{L^p}(\epsilon_a^2).
 \tag{CB32}
\]
It provides an explicit instance of local integration, a controlled
source correction, and a retained nonlinear action. The independent
ultraviolet fluctuation is harmless for the pressure field, even if the
pressure tangent eventually turns out to be non-Gaussian.

The next retained model is not the same nearest-neighbor bipartite
Ising model at a shifted coupling. Equations (CB5)--(CB7) exhibit
generated many-spin interactions already at the first step. Iterating
the algebra without a norm for these interactions would not prove
control across arbitrarily many scales. The complementary
[retained-entropy-flow.md](retained-entropy-flow.md) uses actual nested
separator conditional kernels to control a multi-step source entropy
budget; that budget also does not furnish a fixed-point interaction
norm or a noncollapse lower bound.

The pressure normalizer, full-mesh uniqueness, positive continuum
nonlinearity and special conformal covariance remain separate open
obligations. No result in this note changes the original target or the
current necessary range 1/2<Delta_sigma<3/4.
