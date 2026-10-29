# Surface-fiber source transport and a weak-tail phase obstruction

Date: 2026-10-28 (America/Los_Angeles). Third session-8 exploration batch.

## Status and scope

This note adds a finite-difference, source-local comparison of **two conditional
surface-fiber laws with the same exact retained records**. Its cost is the
variation of the source inside each block. The bound holds for every record and
every real source background, with an arbitrary strong core. It uses Dobrushin
mixing between whole fibers, not ferromagnetism inside a constrained fiber.

There is also an actual-model obstruction: an arbitrarily small positive
distance-two pair tail, added to the original nearest-neighbor model at its
original critical temperature, makes the resulting free state supercritical.
Consequently, a small or contracting distant tail alone cannot imply critical
field tightness or agreement of the full retained laws.

The conditional comparison is a new transport estimate. The moment-preserving
smooth-source construction below is an interface to it; it does not settle the
retained-law comparison. No full-law uniqueness or conformal-limit claim is
made.

Repository inputs are read at commit
b83eb6c751a756325e393432cc83e0efe33dc5e1:

- [SF: surface-fiber renormalization](../../critical-3d-ising-conformal-limit-phase-2-session-5/work/surface-fiber-renormalization.md),
  especially the product conditional core, the uniform fiber Dobrushin
  estimate, repeated tail contraction, and retained additive moments.
- [LA: local-core absorption](../../critical-3d-ising-conformal-limit-phase-2-session-5/work/local-core-absorption.md).
- [CF: conditional fluctuation](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-fluctuation.md),
  sections on the already established block-magnetization Gaussian source estimate.

These are repository exploration results, not independently reviewed inputs.
The argument below proves its added estimates conditional on the explicit SF
representation and Dobrushin bound.

## 1. Fixed core, two weak tails, the same fibers

Work first in a finite union of aligned blocks of an SF-admissible side
\(b\ge16\). The old site
alphabet can be arbitrary and finite. Let the complete positive log weight be

\[
 H^{(i)}=H_0+W^{(i)},\qquad i=0,1,
\tag{ST1}
\]

where \(H_0\) has range at most one in the old lattice, and the two tails use a
common complete labelled interaction representation. Neither a change of
strong core nor a change of interaction gauge is included in this comparison.
Both laws use the same boundary prescription. Free boundaries and arbitrary
common fixed boundaries are allowed whenever the SF product-core fiber
representation holds; no comparison of different retained boundary laws is
asserted.

The SF block map retains the collar and the additive mark

\[
 T_z=(\tau_z,M_z),\qquad
 M_z=\sum_{x\in B_z}m_x(s_x),\qquad |m_x|\le N.
\tag{ST2}
\]

The same proof works when more additive marks are retained. For any allowed
output record \(\eta\), the conditional law of the core is exactly
\(\bigotimes_z p_z^{\eta_z}\). Each \(p_z^{\eta_z}\) can have hard constraints
and arbitrarily strong internal dependence.

Write \(V^{(i)}\) for the grouped tails on the block lattice and set

\[
 V^u=(1-u)V^{(0)}+uV^{(1)},\quad
 F=V^{(1)}-V^{(0)},\quad
 K_{u,\eta}(ds)=
 \frac{e^{V^u(s)}\prod_zp_z^{\eta_z}(ds_{B_z})}
      {\int e^{V^u}\prod_zp_z^{\eta_z}},\qquad 0\le u\le1.
\tag{ST3}
\]

Here \(F\) is the total score, including every labelled term of the difference.
It can be extensive; no small total oscillation of \(F\) is assumed.

For the interaction norm in SF, use \(\alpha>0\) to distinguish its exponent
from the physical mesh \(a\). Suppose

\[
 \max_i\|W^{(i)}\|_\alpha\le\varepsilon,\qquad
 D_b=e^{8\alpha}b^3,\qquad
 \theta=2K_{4\alpha}D_b\varepsilon<1,
\quad
 K_t=\sup_{n\ge0}(n+1)^3e^{-tn}.
\tag{ST4}
\]

SF chooses a smaller ball with \(\theta\le1/2\). The grouped interaction satisfies
\(\|V^u\|_{8\alpha}\le D_b\varepsilon\). Define the symmetric majorant

\[
 C^u_{zw}=2\sum_{J\ni z,w}\|V^u_J\|_\infty\quad(z\ne w),
 \qquad C^u_{zz}=0,\qquad
 D^u=(I-C^u)^{-1}.
\tag{ST5}
\]

The SF estimate gives

\[
 \sup_z\sum_w e^{4\alpha d_\infty(z,w)}C^u_{zw}\le\theta,
 \qquad
 \sup_z\sum_w e^{4\alpha d_\infty(z,w)}D^u_{zw}
       \le\frac1{1-\theta}.
\tag{ST6}
\]

This bound is uniform over \(\eta\), the finite volume, and the arbitrary
internal fiber probabilities.

A key stability point is that adding any real source
\(\sum_zR_z(s_{B_z})\) only changes the one-block reference probabilities.
The same \(C^u,D^u\) remain valid. In particular, the constants do not require
FKG for the constrained fibers or for the full strong core.

## 2. Source-local comparison of the two conditional laws

Let

\[
 X_h=\sum_xh_xm_x(s_x).
\]

Choose any real constants \(c_z\), and remove the retained part:

\[
 Y_c(\eta)=\sum_zc_zM_z,\qquad
 R_h=X_h-Y_c=\sum_zR_{h,z},\qquad
 R_{h,z}=\sum_{x\in B_z}(h_x-c_z)m_x(s_x).
\tag{ST7}
\]

All oscillations below are taken over allowed configurations in the fixed
fibers. Set

\[
 r_z=\operatorname{osc}_{B_z}R_{h,z}
       \le2N\sum_{x\in B_z}|h_x-c_z|,
\qquad
 q_z=\operatorname{osc}_{B_z}F
       \le2\sum_{J\ni z}\|\Delta V_J\|_\infty.
\tag{ST8}
\]

The exact oscillations may be used in place of the displayed upper bounds.

### Proposition ST-A: nonlinear conditional source comparison

For

\[
 \Gamma_i(h;\eta)=\log K_{i,\eta}(e^{X_h}),\qquad
 \overline D=\int_0^1D^u\,du,
\]

one has

\[
 \boxed{\;
 |\Gamma_1(h;\eta)-\Gamma_0(h;\eta)|
 \le\frac14\,q^{\mathsf T}\overline D\,r.
 \;}
\tag{ST9}
\]

In particular, with
\(\delta=\|W^{(1)}-W^{(0)}\|_\alpha\),

\[
 \boxed{\;
 \sup_\eta|\Gamma_1(h;\eta)-\Gamma_0(h;\eta)|
 \le
 \frac{b^3N\delta}{1-\theta}
 \sum_x|h_x-c_{\pi(x)}|.
 \;}
\tag{ST10}
\]

This is a finite two-tail comparison, not only a tangent estimate. The volume
cost is the source variation on its support; it is not the volume of the
ambient Gibbs system. In particular, a fixed compactly supported source can be
compared in arbitrarily large volumes with the same constant.

The same estimates hold with both \(K_{i,\eta}\) replaced by
\(K_{i,\eta}^{G}\) for any common real block-local background
\(G=\sum_zG_z(s_{B_z})\). Thus the cost depends on the additional source
\(h\), and is uniform in the size and signs of this background.

**Proof.** First prove the covariance bound needed here. Under any real
block-local source background, infinitesimally tilting one block by
\(vR_{h,z}\) changes its single-block conditional law in total variation at
speed at most \(r_z/4\). Indeed, for a random variable \(A\) with range of
length \(r_z\),

\[
 \frac12\,\mathbb E|A-\mathbb EA|\le\frac{r_z}{4}.
\]

Dobrushin comparison with the majorant \(C^u\) therefore gives

\[
 \left|\operatorname{Cov}_{K_{u,\eta}^{\,tR_h}}(F,R_h)\right|
 \le \frac14 q^{\mathsf T}D^u r,\qquad t\in\mathbb R.
\tag{ST11}
\]

For completeness, the comparison follows by a coupling of the two block
specifications: their disagreement probabilities satisfy
\(p\le C^up+|v|\,r/4+o(|v|)\). Thus
\(|\Delta\mathbb EF|\le q^{\mathsf T}p\); divide by \(|v|\) and let \(v\to0\).
All spaces are finite at this stage.

Now differentiate the two normalized conditional partition functions. The
retained term \(Y_c\) is constant on the fiber, so

\[
\begin{aligned}
 \Gamma_1-\Gamma_0
 &=\int_0^1\bigl(K_{u,\eta}^{\,R_h}F-K_{u,\eta}F\bigr)\,du\\
 &=\int_0^1\int_0^1
    \operatorname{Cov}_{K_{u,\eta}^{\,tR_h}}(F,R_h)\,dt\,du.
\end{aligned}
\tag{ST12}
\]

This proves ST9. Grouping the old interaction does not increase the
unweighted per-block sum beyond the number of old sites in a block:

\[
 \sup_z q_z
 \le2\sup_z\sum_{X:X\cap B_z\ne\varnothing}
              \|\Delta W_X\|_\infty
 \le2b^3\delta.
\tag{ST13}
\]

Because \(D^u\) is symmetric, ST6 controls its column sums as well. Substituting
ST8 and ST13 into ST9 yields ST10. \(\square\)

The proof also covers a general block-local source
\(X=\sum_zX_z\): subtract any record-measurable part, and use the resulting
\(r_z\) in ST9. Summable sources on the infinite block lattice follow by
finite-volume approximation whenever \(q^{\mathsf T}\overline Dr<\infty\);
the uniform Dobrushin bound determines the corresponding conditional Gibbs
law.

### Spatial separation

If \(q\) is supported on \(A\), \(r\) is supported on \(B\), and their block
distance is at least \(d\), then symmetry and ST6 imply

\[
 |\Gamma_1-\Gamma_0|
 \le\frac{e^{-4\alpha d}}{4(1-\theta)}
 \min\{\|q\|_\infty\|r\|_1,\ \|q\|_1\|r\|_\infty\}.
\tag{ST14}
\]

Thus a change of weak tail far from a nonconstant source is exponentially
screened at the conditional-fiber level. The retained record law is still
free to change.

## 3. Exact moment neutrality of changing-kernel source terms

There is a useful algebraic consequence beyond a bound on their size. For
any score \(F\), any record, and any real source background, define

\[
 a_{F,x}(\eta;h)=
 \operatorname{Cov}_{K_\eta^{\,h}}(F,m_x).
\]

Since the block sum is fixed on a fiber,

\[
 \boxed{\quad
 \sum_{x\in B_z}a_{F,x}(\eta;h)=0
 \quad\text{for every }z,\eta,h.
 \quad}
\tag{ST15}
\]

If the record retains integer polynomial moments
\(\sum_{x\in B_z}r_x^\kappa m_x\) for \(|\kappa|\le p\), then also

\[
 \sum_{x\in B_z}r_x^\kappa a_{F,x}(\eta;h)=0,
 \qquad|\kappa|\le p.
\tag{ST16}
\]

These are identities because the covariance with a fixed quantity is zero.
Their algebraic validity does not need smallness of the score. The quantitative
source-local estimate uses the weak-tail and Dobrushin hypotheses of §1.

The corresponding nonlinear statement is exact. Whenever \(X_h\) is a linear
combination of the retained moments,

\[
 \Gamma_1(h;\eta)=\Gamma_0(h;\eta)=X_h(\eta).
\tag{ST17}
\]

Consequently, a changing conditional decoder cannot generate a block-constant
linear magnetic source term in this representation. Its linear source
response has the vanishing moments ST15–ST16. This identifies the cancellation
responsible for the source-gradient gain in ST10, without assigning a
hypothetical scaling dimension to the resulting term.

## 4. What can be compared after averaging records

Let the two actual zero-source laws be

\[
 \mu_i=\nu_i K_i,\qquad \nu_i=T_*\mu_i.
\]

ST9 is uniform in the record. Therefore it survives integration against any
**common** nonnegative retained weight. For example, if \(\nu\) is a
probability on the allowed records and
\(\widehat\mu_i=\nu K_i\), then

\[
 \left|\log\widehat\mu_1(e^{X_h})
       -\log\widehat\mu_0(e^{X_h})\right|
 \le \sup_\eta|\Gamma_1(h;\eta)-\Gamma_0(h;\eta)|.
\tag{ST18}
\]

This is a genuine comparison of two different full laws, with their retained
marginal deliberately held fixed. Starting from \(\mu_0,\mu_1\), the matched
law \(\widehat\mu_1=\nu_0K_1\) is obtained in finite volume by the exact retained
potential correction

\[
 \frac{d\widehat\mu_1}{d\mu_1}(s)
 =\frac{d\nu_0}{d\nu_1}(T(s)).
\tag{ST19}
\]

ST19 is a description of the matching operation, not a claim that its
potential is small, local, or generated by a known critical tuning.

For the original two laws, the missing term can be displayed exactly:

\[
\begin{aligned}
 \log\mu_1(e^{X_h})-\log\mu_0(e^{X_h})
 =&\ \bigl[\log\nu_1(e^{\Gamma_0})
           -\log\nu_0(e^{\Gamma_0})\bigr]\\
 &+\bigl[\log\nu_1(e^{\Gamma_1})
           -\log\nu_1(e^{\Gamma_0})\bigr].
\end{aligned}
\tag{ST20}
\]

The second bracket is bounded by ST9–ST10. The first bracket is the full
retained-law response. It is not removed by conditional mixing, by retaining
more moments, or by the tail contraction in SF.

At each stage \(j\) of SF, ST10 has the explicit stagewise constant

\[
 \frac{b^3N_j\delta_j}{1-\theta_j}.
\tag{ST21}
\]

For microscopic total magnetization \(N_j\le L_j^3\). SF does not give a
uniform bound on \(N_j\), does not compare the two strong cores generated by
different tails, and does not keep the exact adjoint of a general source
linear. Thus a sum of ST21 over stages is **not** by itself a full source-flow
estimate. The following terminal interface avoids a stage count for source
approximation only.

## 5. Terminal smooth-source interface with retained moments

SF already allows any fixed finite list of integer additive observables,
including polynomial moments. The additional point recorded here is an
all-configuration terminal source bound, hence one valid for the complete
perturbed SF class and every real source tilt.

For an aligned microscopic block of side \(L\), retain

\[
 M_{z,\kappa}=\sum_{x\in B_{L,z}}(x-Lz)^\kappa\sigma_x,
 \qquad|\kappa|\le p.
\tag{ST22}
\]

These marks compose exactly under nested blocking by the binomial formula.
For \(r>3\), define

\[
 \mathcal N_{p+1,r}(f)=
 \max_{|\kappa|=p+1}\sup_y
       (1+|y|)^r|\partial^\kappa f(y)|.
\]

For \(0<a\le1\), \(aL\le1\), let \(P_{z,p}f\) be the degree-\(p\) Taylor
polynomial at the physical block corner \(aLz\), and put

\[
 X_a(f)=b(a)\sum_x f(ax)\sigma_x,\qquad
 Y_{a,L}^{(p)}(f)=b(a)\sum_z\sum_{x\in B_{L,z}}
                          P_{z,p}f(ax)\sigma_x.
\tag{ST23}
\]

The second quantity is an exact function of ST22. Taylor's theorem and a
weighted lattice-sum estimate give

\[
 \boxed{\quad
 \sup_\sigma|X_a(f)-Y_{a,L}^{(p)}(f)|
 \le d_{a,L,p}(f):=
 C_{p,r}b(a)a^{-3}(aL)^{p+1}\mathcal N_{p+1,r}(f),
 \quad}
\tag{ST24}
\]

where one explicit, nonoptimal choice is

\[
 C_{p,r}=
 \frac{8\pi\,3^{p+1}(1+\sqrt3)^{2r}}
 {(p+1)!(r-1)(r-2)(r-3)}.
\tag{ST25}
\]

Indeed, the pointwise remainder is bounded by
\((3aL)^{p+1}(p+1)!^{-1}\mathcal N_{p+1,r}(f)\) times
\((1+\sqrt3)^r(1+|ax|)^{-r}\). Integrating this lattice majorant over the
unit-cell partition gives
\(\sum_x(1+|ax|)^{-r}\le
a^{-3}(1+\sqrt3)^r8\pi/[(r-1)(r-2)(r-3)]\).

If \(T_J\) is any finite sequence of exact SF compressions whose terminal
records retain ST22, and \(K_J\) is its complete zero-source decoder, then

\[
 \sup_\eta
 \left|\log K_J(e^{X_a(f)}\mid\eta)-Y_{a,L}^{(p)}(f)(\eta)\right|
 \le d_{a,L,p}(f).
\tag{ST26}
\]

There is no factor for the number of stages. This is the pointwise inequality
\(e^{-d}e^Y\le e^X\le e^de^Y\) integrated on each terminal fiber. It remains
true under every nonnegative terminal weight. Two arbitrary decoders on the
same terminal fibers and with the same terminal marginal differ in their
source log partition functions by at most \(2d_{a,L,p}(f)\).

A useful source-experiment version follows on the full original space. Let
\(\mu^X,\mu^Y\) be the two tilts of the same zero-source law by \(X_a\) and
\(Y_{a,L}^{(p)}\). Since the range of \(X_a-Y_{a,L}^{(p)}\) is at most \(2d\),
bounded-variable variance and interpolation yield

\[
 D_{\mathrm{KL}}(\mu^X\Vert\mu^Y)\le\frac{d^2}{2},\qquad
 D_{\mathrm{KL}}(\mu^Y\Vert\mu^X)\le\frac{d^2}{2},\qquad
 \|\mu^X-\mu^Y\|_{\mathrm{TV}}\le\frac d2.
\tag{ST27}
\]

The same bounds hold after pushing forward to any retained records.
Here \(\mu^Y\) is exactly the retained \(Y\)-tilt followed by the original
zero-source decoder. Thus ST27 does not assume a source-independent decoder
for the true \(X\)-tilt.

For the candidate normalization \(b(a)=c\,a^{3-\Delta}\),

\[
 d_{a,L,p}(f)\le
 cC_{p,r}\mathcal N_{p+1,r}(f)\,
 a^{-\Delta}(aL)^{p+1}.
\tag{ST28}
\]

If \(L\le C a^{-\gamma}\), \(\gamma<1\), the errors are summable on geometric
meshes whenever \((p+1)(1-\gamma)>\Delta\). Under the upper bound
\(b(a)\le C a^{9/4}\), the sufficient condition is instead
\((p+1)(1-\gamma)>3/4\). These are terminal source-approximation errors, not
errors between two different critical retained laws.

The number of moment labels in ST22 is \(\binom{p+3}{3}\), each has absolute
value at most \(L^{3+|\kappa|}\), and their total logarithmic alphabet cost is
\(O_p(\log L)\). The SF collar recursion therefore retains its
\(O(L^{\log_b(6b^2-12b+8)})\) bound for the logarithm of the alphabet size,
with a constant depending on \(p\). The unperturbed direct microscopic-collar
benchmark likewise remains \(\exp(O_p(L^2))\). These alphabet facts follow
from the moment extension already stated in SF.

For comparison, taking \(p=0,L=b\) in the source residual of ST10 yields

\[
 \sup_\eta|\Gamma_1-\Gamma_0|
 \le
 \frac{C_{0,r}N b^4\delta}{1-\theta}\,
 b(a)a^{-2}\mathcal N_{1,r}(f).
\tag{ST29}
\]

At a fixed block scale this is \(O(a^{1-\Delta}\delta)\) for the target
normalization, or \(O(a^{1/4}\delta)\) under \(b(a)\le C a^{9/4}\).
This is the quantitative smooth-source gain of the changing-kernel theorem.
CF already gives an original-state Gaussian estimate for block averaging
in a different scope; ST24–ST29 require no Gaussian domination for an arbitrary perturbed
strong core.

## 6. Actual free-state obstruction to tail-only critical stability

The failure of a full-law conclusion from a contracting distant tail is not
only a bookkeeping concern. Let \(\beta_c\) be the original nearest-neighbor
critical inverse temperature, and, for \(t>0\), consider the translation
invariant finite-range ferromagnetic model with positive log weight

\[
 H_t(\sigma)=
 \beta_c\sum_{\langle x,y\rangle}\sigma_x\sigma_y
 +t\sum_x\sigma_x\sigma_{x+2e_1}.
\tag{ST30}
\]

The nearest-neighbor strong core is unchanged. In the SF norm its labelled
distance-two tail has exactly

\[
 \|W_t\|_\alpha=2e^{2\alpha}t.
\tag{ST31}
\]

It therefore belongs to every sufficiently small SF ball when \(t\) is small.

Here two classical inputs apply directly:

1. Aizenman–Grimmett, *Strict Monotonicity for Critical Points in Percolation
   and Ferromagnetic Models* (1991), Theorem 2, proves strict increase of the
   critical temperature in each finite-range ferromagnetic coupling when the
   positive couplings generate the lattice. Their statement explicitly covers
   increasing a previously zero coupling.
2. Bodineau, *Translation invariant Gibbs states for the Ising model*
   (2006), §§2.1–2.3, treats finite-range ferromagnetic interactions and shows
   that above the critical inverse temperature all translation invariant
   Gibbs states are mixtures of the plus and minus phases.

To apply the first input, write ST30 at inverse temperature \(\beta_c\) with
physical couplings \(J_{\pm e_i}=1\) and \(J_{\pm2e_1}=t/\beta_c\).
The nearest-neighbor couplings already generate \(\mathbb Z^3\).
Adding the new coupling strictly increases \(T_c(J)\), so
\(\beta_c(J_t)<\beta_c(J_0)=\beta_c\). Thus the state in ST30 is strictly
supercritical and its plus-state magnetization \(m_t\) is positive.

Its infinite-volume free state is translation invariant and spin-flip
symmetric. The second input therefore gives

\[
 \mu_t^{\mathrm f}
 =\tfrac12\mu_t^++\tfrac12\mu_t^-.
\tag{ST32}
\]

Choose any nonnegative smooth compactly supported \(f\) with
\(I_f=\int f>0\). Ergodicity of the plus/minus phases and the weighted spatial
ergodic theorem imply

\[
 a^3\sum_x f(ax)\sigma_x
 \longrightarrow \pm m_t I_f
 \quad\text{in probability under }\mu_t^\pm.
\tag{ST33}
\]

The weighted form follows by approximating \(f\) with finitely many rectangular
step functions and using bounded spins. Ergodicity of the plus state can also
be read from Aizenman–Duminil-Copin–Sidoravicius, Appendix A, Proposition A.1.

Consequently, for any positive normalization satisfying
\(b(a)a^{-3}\to\infty\),

\[
 \boxed{\qquad
 \left|b(a)\sum_xf(ax)\sigma_x\right|
 \longrightarrow\infty
 \quad\text{in }\mu_t^{\mathrm f}\text{-probability}
 \quad(t>0\text{ fixed}).
 \qquad}
\tag{ST34}
\]

In particular this holds for every candidate
\(b(a)=c a^{3-\Delta}\), \(\Delta\in(1/2,1)\). Its source pressure also obeys
the direct Jensen lower bound

\[
 \log\mu_t^{\mathrm f}
       \exp\!\left(b(a)\sum_xf(ax)\sigma_x\right)
 \ge b(a)m_t\sum_xf(ax)-\log2.
\tag{ST35}
\]

This obstruction can be put in a vanishing-tail sequence. Choose any
\(t_n\downarrow0\). For each \(n\), first use ST33 for this fixed \(t_n\);
then choose \(a_n\downarrow0\) sufficiently small that the field in ST34
exceeds \(n\) in absolute value with probability at least \(1-1/n\).
Thus \(\|W_{t_n}\|_\alpha\to0\) while the fields along \((t_n,a_n)\) are not
tight. No assertion about a particular power-law relation between \(t_n\)
and \(a_n\) is needed.

This does **not** negate the fixed-model problem: ST30 changes that model.
It disproves an untuned, uniform critical-stability statement for the full SF
small-tail class, even when both the strong core and the added interaction
are ferromagnetic. SF remains consistent: its tail contracts while the
induced strong core and true retained law carry the changed phase.

The conditional comparison also remains consistent. Block-constant magnetic
sources are retained exactly, so all their changed long-wavelength behavior
in ST30 appears in the first bracket of ST20, where no contraction has been
proved. A useful two-law critical theorem must control this term and identify
the necessary thermal matching; tail contraction by itself cannot supply
either step.

## 7. Consequence for the next transport problem

The positive result is a controlled, moment-neutral derivative of the
conditional decoder and its finite nonlinear extension, ST9–ST17. It is
uniform in all records and real sources, and it does not pay a global
likelihood-ratio cost. The smooth-source remainder can be made terminal and
summable without a stage count.

The remaining comparison is specifically the retained term in ST20 along
two correctly matched critical trajectories. An admissible next theorem must
say which retained thermal/normalization coordinates are matched, control the
change of the complete strong core, and then compare the remaining source
response. The counterexample in §6 shows why replacing these requirements
with smallness of the distant tail is false.

## External sources

- Michael Aizenman and Geoffrey Grimmett, *Strict Monotonicity for Critical
  Points in Percolation and Ferromagnetic Models*, Journal of Statistical
  Physics **63** (1991), 817–835, Theorem 2 and its discussion of vanishing
  couplings on pp. 821–822.
  [Author-hosted PDF](https://www.statslab.cam.ac.uk/~grg1000/papers/jsp63-817.pdf).
- Thierry Bodineau, *Translation invariant Gibbs states for the Ising model*,
  Probability Theory and Related Fields **135** (2006), 153–168.
  [arXiv:math/0409079](https://arxiv.org/abs/math/0409079),
  [PDF](https://arxiv.org/pdf/math/0409079), §§2.1–2.3.
- Michael Aizenman, Hugo Duminil-Copin and Vladas Sidoravicius, *Random
  Currents and Continuity of Ising Model's Spontaneous Magnetization*.
  [arXiv:1311.1937, v3](https://arxiv.org/html/1311.1937v3),
  Appendix A, Proposition A.1.

