# An all-order, all-state hardening bridge with an explicit Ising boundary budget

**Fifteenth-batch continuation.** [SCB](source-weighted-completion-boundary.md), SCB19–SCB30, replaces the rare sitewise boundary budget for field and entire-source comparison by a weighted boundary-mean budget. It obtains common Gaussian marginal envelopes and small fixed-\(L^p\) field differences for all completion orders and states; a vanishing Gaussian norm of the difference is not asserted. A conditional boundary power then gives a single-exponential-in-radius universal pure-power entire-source band, while the actual dimension-three boundary power remains open.

**Fourteenth-batch continuation.** [SCH](static-completion-hardening.md), SCH16–SCH38, replaces the finite heatbath cost by the static all-order, all-state term \(C|\Lambda_L|/g\), retaining the original Ising boundary term \(|\Lambda_K|m_I^+(L-K-1)\). Its common per-site coupling removes the extra \(|\Lambda_K|\) inside the mismatch probability used for weighted transport. A separate cheaper band pays field laws and all fixed moments through the same Ising boundary modulus; its conditional quasipolynomial form assumes an explicit boundary power bound and does not automatically carry the stronger entire-source or tilted-law conclusions.

Date: 2026-10-29, America/Los_Angeles. Thirteenth exploration batch.
Starting main: 2b532354e5aa6f78bc9cc850e06634421e28062e.
The complete [ENTRY.md](../ENTRY.md) was read.
Status: author derivations using the CH/BP/GT inputs specified below;
not independent review, formal certification or a priority claim.

CH proves that every critical quadrature Gibbs state tends locally
to critical Ising as hardness tends to infinity, uniformly over
every quadrature order. The present note turns that limit into an
all-order field comparison and exposes a quantitative local budget
behind it. The proof uses the one-site DLR equations and a finite
Ising heatbath. It does not require an attractive completion FK
kernel or a completion GHS inequality.

The main distinction from GT is that the alphabet need not grow.
A sufficiently large hardness at each observation scale works
simultaneously for every order, even order one, and every completion
critical state. The required hardness cutoff remains qualitative
because the critical Ising boundary modulus is not assigned an
unproved rate.

## 1. Models and retained uniform inputs

Use exactly CH1's positive radial quadrature
\[
 \rho_g(dr)=Z_g^{-1}e^{-g(r^2-1)^2}\mathbf1_{r>0}\,dr,\qquad
 Q_{g,N}=\sum_{j=1}^N p_{j,N}\delta_{r_{j,N}},\qquad N\ge1 .
 \tag{UCH1}
\]
The physical prior is its symmetrization, and the nearest-neighbor
interaction is \(\beta\sum_{\{x,y\}}\phi_x\phi_y\), each edge once.
Write \(\beta_{g,N}=\beta_c^{[N]}(g)\) for the infinite free
susceptibility threshold. Let \(\mathcal G_{g,N}^{\rm c}\)
contain all Gibbs states at that coupling. A state in this class
need not be translation invariant, spin-flip symmetric, or the
infinite free state.

Set \(r_x=|\phi_x|>0\), \(s_x=\operatorname{sign}\phi_x\),
and \(u_x=r_x-1\). The original nearest-neighbor critical Ising
law is denoted by \(\mu_I\), with coupling \(\beta_I\).
For sufficiently large \(g\), BP31--BP32 and CH24--CH28 give
\[
 \begin{gathered}
 |\beta_{g,N}-\beta_I|\le C/g,\qquad
 Q_{g,N}e^{g(r-1)^2/2}\le C,\qquad
 m_g:=Q_{g,N}r=\rho_g r=1+O(g^{-1}),\\
 \sup_{\nu\in\mathcal G_{g,N}^{\rm c},\,x}
 E_\nu |u_x|^2\le C/g,\qquad
 E_\nu e^{b\sum_{x\in A}\phi_x^4}\le e^{C|A|}.
 \end{gathered}
 \tag{UCH2}
\]
The constants are independent of \(N\), the state, and the location
of the finite set \(A\). The equality defining \(m_g\) uses exact
integration of the first moment, including at \(N=1\).

Every argument below also applies to the designated actual
continuous critical free state \(\mu_g^{\rm c}\), with
\(\beta_{g,\infty}:=\beta_c(g)\) and \(Q_{g,\infty}:=\rho_g\).
Its radial and quartic bounds are included in CH. The symbol
\(N=\infty\) in this note refers only to that designated law;
it is not a new assertion about arbitrary untempered continuous
Gibbs states.

## 2. A uniform Gaussian radial-error bound

UCH2 upgrades to a useful exponential estimate:
\[
 \boxed{
 \sup_{N\ge1,\,\nu\in\mathcal G_{g,N}^{\rm c},\,x}
       E_\nu e^{c g(|\phi_x|-1)^2}\le C,\qquad
 \||\phi_x|-1\|_{\psi_2}\le Cg^{-1/2}.}
 \tag{UCH3}
\]
Here \(\|X\|_{\psi_2}=\inf\{t:Ee^{|X|^2/t^2}\le2\}\).

To prove the first estimate, condition on the other physical
spins, so that the one-site field is
\(h=\beta_{g,N}\sum_{y\sim x}\phi_y\).
The conditional radius law has density proportional to
\(\cosh(hr)\) relative to \(Q_{g,N}\). Jensen gives
\[
 Q_{g,N}\cosh(hr)\ge\cosh(hm_g)\ge\tfrac12 e^{|h|m_g}.
\]
On the other hand, with \(u=r-1\),
\[
 \begin{split}
 Q_{g,N}[e^{g u^2/4}\cosh(hr)]
 &\le e^{|h|} Q_{g,N}e^{g u^2/4+|h||u|}\\
 &\le C e^{|h|+h^2/g}.
 \end{split}
 \tag{UCH4}
\]
The last step uses \(|h||u|\le g u^2/4+h^2/g\) and UCH2.
Division by the conditional normalizer bounds the conditional
expectation by \(C e^{C|h|/g+h^2/g}\). Its expectation is
uniformly bounded by the six-neighbor quartic estimate in UCH2:
both powers of \(h\) can be absorbed into the available quartic
weight plus a constant. This proves UCH3 with \(c=1/4\).
Reducing \(c\) once, using
\(Ee^{c g u^2/t}\le(Ee^{cgu^2})^{1/t}\), gives the displayed
Luxemburg-norm bound.

Consequently, under any coupling which retains the physical
marginal, for finitely supported scalar or Hilbert coefficients,
\[
 \left\|\left\|\sum_x h_x(\phi_x-s_x)\right\|_{\mathcal H}
                         \right\|_{\psi_2}
       \le {C\over\sqrt g}\sum_x\|h_x\|_{\mathcal H}.
 \tag{UCH5}
\]
This uses the pointwise norm bound and the Orlicz triangle
inequality; no independence of the radial errors is assumed.

## 3. The sign marginal is an approximate critical Ising DLR law

The exact probability of a positive sign at a one-site field \(h\)
is
\[
 p_{g,N}(h)
   ={Q_{g,N}e^{hr}\over2Q_{g,N}\cosh(hr)}
   ={1+E^{\cosh(hr)}_{Q_{g,N}}\tanh(hr)\over2}.
 \tag{UCH6}
\]
The critical Ising update at the same neighboring signs is
\[
 p_I(s_{x^c})={1+\tanh h_I\over2},\qquad
 h_I=\beta_I\sum_{y\sim x}s_y .
\]
The probability in UCH6 conditions on the complete outside
physical configuration. It is not asserted to be the conditional
probability given only the outside signs.

Let
\(\epsilon_x(\phi)=|p_{g,N}(h_x)-p_I(s_{x^c})|\).
The Lipschitz property of \(\tanh\) gives
\[
 2\epsilon_x
 \le |h_x|E[|u_x|\mid\phi_{x^c}]+|h_x-h_I|.
\]
After expectation, the first term is at most
\((E h_x^2)^{1/2}(E u_x^2)^{1/2}\le Cg^{-1/2}\).
For the second use
\[
 |h_x-h_I|
 \le6|\beta_{g,N}-\beta_I|
       +\beta_{g,N}\sum_{y\sim x}|u_y|.
\]
Thus
\[
 \boxed{
 \sup_{N,\nu,x}E_\nu\epsilon_x\le Cg^{-1/2}.}
 \tag{UCH7}
\]
This averaged update error is uniform over arbitrary critical
states. It avoids conditioning on a radial boundary record with
an uncontrolled maximum amplitude.

### 3.1 A finite Ising Poisson equation with a uniform boundary bound

Let \(D=\Lambda_L=\{x:|x|_\infty\le L\}\), \(M=|D|\), and
fix any sign boundary \(\zeta\in\{\pm1\}^{\partial D}\).
Let \(P_t^\zeta\) be continuous-time critical Ising heatbath
dynamics in \(D\), each interior site having update rate one.
Its invariant measure is the finite Ising law
\(\pi_D^\zeta\).

Every single-site update has probability at least
\[
 q={1\over1+e^{12\beta_I}}>0
 \tag{UCH8}
\]
to choose \(+1\), uniformly in the interior configuration and
boundary. During a unit time interval the event that each of
the \(M\) clocks rings exactly once has probability \(e^{-M}\).
If each corresponding uniform random number is at most \(q\),
the final configuration is all plus, irrespective of its
initial condition. Therefore
\[
 P_1^\zeta(s,\cdot)\ge\varepsilon_L\delta_{\boldsymbol +},
 \qquad \varepsilon_L=(q/e)^M .
 \tag{UCH9}
\]
This finite-state minorization yields
\[
 \sup_s|P_t^\zeta F(s)-\pi_D^\zeta F|
       \le(1-\varepsilon_L)^{\lfloor t\rfloor}
            \quad(0\le F\le1).
\]
The Poisson solution
\[
 U_\zeta(s)=\int_0^\infty
        [P_t^\zeta F(s)-\pi_D^\zeta F]\,dt
\]
is finite, satisfies
\(-\mathcal L_I^\zeta U_\zeta=F-\pi_D^\zeta F\), and obeys
\[
 \|U_\zeta\|_\infty\le\varepsilon_L^{-1},\qquad
 \sup_x\operatorname{osc}_x U_\zeta\le2\varepsilon_L^{-1}.
 \tag{UCH10}
\]
This is an explicit exponentially costly finite-box estimate,
not a critical spectral-gap hypothesis.

Now use \(\zeta=s_{\partial D}\) under the completion state.
The function \(U_{s_{\partial D}}(s_D)\) depends on finitely many
signs and is bounded uniformly over its boundary. The physical
DLR equation says that its expectation is unchanged by a
one-site physical update at any \(x\in D\). Subtract that update
from the Ising update in the Poisson identity. UCH7--UCH10 give
\[
 \left|
 E_\nu F(s_D)
   -E_\nu[\pi_D^{s_{\partial D}}F]\right|
     \le C M e^{C M}g^{-1/2}.
 \tag{UCH11}
\]
The boundary is held fixed when an interior site is updated.
No stationarity of a hypothetical sign-only completion
heatbath, and no completion FK ordering, entered this argument.

### 3.2 The only remaining local modulus is an original-Ising boundary one

Define the actual critical plus-boundary magnetization
\[
 m_I^+(r)=E_{\Lambda_r,\beta_I}^{+}\sigma_0 .
\]
It tends to zero by uniqueness of the original critical Ising
Gibbs state, the ADS input already adopted in CH29.
No decay rate is inferred from the infrared bound.

For \(K<L\), an attractive Ising coupling sandwiches every
\(\pi_D^\zeta\), and every Ising conditional law with random
boundary, between the all-minus and all-plus finite laws.
At \(x\in\Lambda_K\), the probability that the two extremal
spins differ equals \(E_D^+\sigma_x\), which is at most
\(m_I^+(L-K)\) by domain monotonicity. A union bound gives
\[
 \sup_\zeta
 \|\pi_D^\zeta|_{\Lambda_K}-\mu_I|_{\Lambda_K}\|_{\rm TV}
       \le |\Lambda_K|m_I^+(L-K).
\]
Combining this with UCH11 proves
\[
 \boxed{
 \|\mathcal L_\nu(s_{\Lambda_K})
            -\mathcal L_{\mu_I}(\sigma_{\Lambda_K})\|_{\rm TV}
 \le
 C|\Lambda_L|e^{C|\Lambda_L|}g^{-1/2}
       +|\Lambda_K|m_I^+(L-K).}
 \tag{UCH12}
\]
The right side can be capped at one. Every constant is
independent of \(N\) and the chosen critical state.

This supplies a concrete quantitative separation of the local
hardening and boundary costs. For example, when
\(L=\lfloor c_0(\log g)^{1/3}\rfloor>K\), choose \(c_0>0\)
small enough in terms of the constant in UCH12. Then
\[
 \|\mathcal L_\nu(s_{\Lambda_K})-\mu_I|_{\Lambda_K}\|_{\rm TV}
 \le C(\log g)g^{-1/4}
      +|\Lambda_K|m_I^+(L-K).
 \tag{UCH13}
\]
This is a modulus formula involving the actual Ising boundary
function. It is not an asserted power law for that function.

## 4. A local exponential transport cost, with a displayed budget

Let \(\delta_{K,L,g}\) be the minimum of one and the right side
of UCH12. Use a maximal coupling of the two sign restrictions,
then recover the physical marginal by its conditional radial
law. Under this coupling the signs differ somewhere in
\(\Lambda_K\) with probability at most \(\delta_{K,L,g}\).
For a Bernoulli event of probability \(\delta\),
\[
 \|A\mathbf1_E\|_{\psi_2}
       ={A\over\sqrt{\log(1+1/\delta)}}.
\]
UCH3 and the triangle inequality therefore give
\[
 \boxed{
 \inf_\pi
 \left\|\|\phi_{\Lambda_K}-\sigma_{\Lambda_K}\|_1
                                    \right\|_{\psi_2;\pi}
 \le {C|\Lambda_K|\over\sqrt g}
   +{2|\Lambda_K|\over
                  \sqrt{\log(1+1/\delta_{K,L,g})}} .}
 \tag{UCH14}
\]
The second term is zero at \(\delta=0\).
All finite restrictions have regular conditional laws, so this
coupling extends to the complete two configurations. The bound
does not depend on how the extension is chosen.

For each fixed \(K\), first increase \(L\) to pay the critical
Ising boundary term, then increase \(g\) to pay the explicit
finite-box term. This recovers the local exponential transport
limit in the hard endpoint of CH. Unlike a bare compactness
argument, UCH14 identifies the precise remaining boundary input.

## 5. One hardness cutoff pays every order and every critical state

Fix \(f_0\in C_c^\infty(\mathbb R^3)\), \(f_0\ge0\), with
\(f_0\ge1\) on \([-2,2]^3\). Let
\[
 v_{I,a}=E_{\mu_I}
       \left(\sum_xf_0(ax)\sigma_x\right)^2,\qquad
 \Psi_{I,a}(f)={\sum_xf(ax)\sigma_x\over\sqrt{v_{I,a}}},
 \qquad
 \Psi_{\nu,a}(f)={\sum_xf(ax)\phi_x\over\sqrt{v_{I,a}}}.
 \tag{UCH15}
\]
These use the same original-Ising variance. Put
\[
 P(f)=\sum_{z\in\mathbb Z^3}\sup_{x\in z+[0,1]^3}|f(x)|,\qquad
 S_4(f)=\sup_x(1+|x|)^4|f(x)|.
\]
Use GT2's Hermite norm \(\|\cdot\|_{-s}\).

**Theorem.** For any sequence \(0<\eta_n\le1\) tending to zero,
there is a nondecreasing hardness cutoff \(G_n\ge n\) such that
for every real \(0<a\le1/2\), \(n=\lceil1/a\rceil\), every
\(g\ge G_n\), every \(N\ge1\), and every
\(\nu\in\mathcal G_{g,N}^{\rm c}\), one coupling of the complete
configurations satisfies
\[
 \boxed{
 \|\Psi_{\nu,a}(f)-\Psi_{I,a}(f)\|_{\psi_2}
             \le C\eta_n S_4(f),\qquad
 \left\|\|\Psi_{\nu,a}-\Psi_{I,a}\|_{-5}\right\|_{\psi_2}
             \le C\eta_n .}
 \tag{UCH16}
\]
The same cutoff includes the actual continuous critical free law.
It does not depend on an alphabet choice or a selected Gibbs state.

The two field families have common Gaussian source bounds and
Gaussian tails in \(H_{-19/4}\):
\[
 \|\Psi_{\nu,a}(f)\|_{\psi_2}
       +\|\Psi_{I,a}(f)\|_{\psi_2}\le CP(f),\qquad
 E e^{\|\Psi_{\nu,a}\|_{-19/4}^2/A^2}
       +E e^{\|\Psi_{I,a}\|_{-19/4}^2/A^2}\le4.
 \tag{UCH17}
\]
Consequently they are tight in \(H_{-5}\). Their differences
have \(L^p(H_{-5})\) norm at most \(C\sqrt p\,\eta_n\).

### 5.1 The cutoff can be specified through the Ising boundary modulus

Let
\[
 V_{I,n}=E_{\mu_I}
             \left(\sum_{x\in\Lambda_n}\sigma_x\right)^2,\quad
 R_n=\eta_n^{-1},\quad K_n=\lceil4nR_n\rceil,\quad
 M_n=|\Lambda_{K_n}|.
\]
Set
\[
 d_n=\eta_n\sqrt{V_{I,n}},\qquad
 \delta_n=\exp[-64M_n^2/d_n^2].
 \tag{UCH18}
\]
Choose a finite integer \(L_n>K_n\) with
\[
 M_n m_I^+(L_n-K_n)\le\delta_n/2 .
\]
Such a choice exists by critical Ising uniqueness. Choose
\(\widetilde G_n\) so large that, for all \(g\ge\widetilde G_n\),
\[
 C|\Lambda_{L_n}|e^{C|\Lambda_{L_n}|}/\sqrt g\le\delta_n/2,
 \qquad C M_n/\sqrt g\le d_n/4 .
 \tag{UCH19}
\]
One may take the maximum of the squares of the corresponding
displayed ratios, the fixed lower hardness threshold, and \(n\).
Finally put \(G_n=\max_{2\le j\le n}\widetilde G_j\).

UCH14 gives a coupling on \(\Lambda_{K_n}\) whose
\(\ell^1\) error has \(\psi_2\) norm at most \(d_n/2\);
enlarging harmless constants gives the target \(d_n\).
The construction uses no unestimated completion-state
boundary quantity. Its non-effective part is the inverse
of the actual critical Ising function \(m_I^+\).

### 5.2 Source envelopes, spatial tails, and the full field

For \(n=\lceil1/a\rceil\), \(an\le2\); positivity of Ising
correlations and the plateau of \(f_0\) give
\(v_{I,a}\ge V_{I,n}\).
For \(u\in[-1,1]^{\Lambda_n}\), Ising GHS gives
\[
 \left\|{\sum_{\Lambda_n}u_x\sigma_x\over\sqrt{V_{I,n}}}
                          \right\|_{\psi_2}\le2.
\]
Indeed the ordinary signed-source moment expansion is bounded
by its positive-source expansion, whose variance is at most
\(V_{I,n}\). A scalar Gaussian integral gives the displayed
exponential-norm bound.

The local coupling constructed above consequently implies
\[
 \left\|{\sum_{\Lambda_n}u_x\phi_x\over\sqrt{V_{I,n}}}
                          \right\|_{\psi_2}\le3 .
 \tag{UCH20}
\]
Every translate of a completion Gibbs state is another member
of the same class. Thus this marginal bound holds on all
translated cubes, even for a nontranslation-invariant state.
Every physical unit cube fits inside one such lattice cube.
Partitioning space into physical unit cubes and using the
Orlicz triangle inequality gives UCH17's source bound.
For real sources one may use the common square-exponential
parameter \(\theta=1/16\):
\(Ee^{\theta(\Psi(f)/P(f))^2}\le2\).

Extend the central local coupling to complete configurations.
For a cutoff \(\zeta(\cdot/R_n)\), equal to one on the physical
cube of radius \(R_n\) and supported on twice that cube,
the core error is at most \(\eta_n\|f\|_\infty\).
The two tails have \(\psi_2\) norm bounded by
\(CP((1-\zeta(\cdot/R_n))f)\le C\eta_n S_4(f)\).
This proves the source part of UCH16.

GT19 gives \(S_4(e_\gamma)\le C(1+|\gamma|)^3\), and the
number of degree-\(m\) Hermite indices is \(O((m+1)^2)\).
The weighted Hölder/Fatou summation GT20--GT21 therefore
gives the \(H_{-5}\) error and the \(H_{-19/4}\) Gaussian
tails. The compact inclusion \(H_{-19/4}\hookrightarrow
H_{-5}\) proves tightness. Uniform local quartic tails
ensure that all lattice sums define tempered distributions.

## 6. Normalizers, entire sources, and actual tilted laws

The coupling implies, for every bounded complex Schwartz set
\(\mathcal F\),
\[
 \sup_{f\in\mathcal F}
 |E_\nu e^{\Psi_{\nu,a}(f)}
          -E_{\mu_I}e^{\Psi_{I,a}(f)}|
                 \le C_{\mathcal F}\eta_n .
 \tag{UCH21}
\]
Use
\(|e^A-e^B|\le|A-B|(e^{\operatorname{Re}A}
+e^{\operatorname{Re}B})\), UCH16, and UCH17.
Cauchy's formula on slightly larger source polydiscs pays
every fixed complex source derivative and all mixed moments.

There is no exact zero-mean assumption on \(\nu\). Nevertheless,
write \(M_{\nu,a}=\sum_xf_0(ax)\phi_x\). The first and second
moment comparison gives
\[
 {E_\nu M_{\nu,a}\over\sqrt{v_{I,a}}}=O(\eta_n),\qquad
 {E_\nu M_{\nu,a}^2\over v_{I,a}}=1+O(\eta_n),\qquad
 {\operatorname{Var}_\nu M_{\nu,a}\over v_{I,a}}
                                  =1+O(\eta_n).
 \tag{UCH22}
\]
Thus, for sufficiently large \(n\), normalization by either
the completion's own positive-bump second moment or its
actual centered variance preserves UCH16--UCH21, with
adjusted constants. Centering the whole completion field
also changes it by only \(O(\eta_n)\) in \(H_{-5}\).
No uniqueness of the finite-alphabet critical state follows.

For real tests \(f_1,\ldots,f_k\), set \(Y=(\Psi(f_i))\),
\(P_2=\sum_iP(f_i)^2\), and
\[
 U(Y)=t\cdot Y+\tfrac12Y^\mathsf T K Y,\qquad K=K^\mathsf T,
 \qquad {1\over2}\max\{\lambda_{\max}(K),0\}
                         <{\theta\over P_2},\quad\theta=1/16 .
 \tag{UCH23}
\]
The case \(P_2=0\) is trivial. On compact parameter families
with a uniform strict margin, UCH17 gives
\(Ee^{rU}<\infty\) uniformly for some \(r>1\). Jensen and
the uniform first/second moments bound both normalizers
\(Ee^U\) away from zero.

GT25's weighted density calculation applies to the common
coupling: the difference of the two normalized densities,
weighted by any fixed Hilbert moment, is \(O(\eta_n)\),
while the \(p\)-th distance on their common subcoupling is
\(O(\eta_n^p)\). Coupling the equal remaining masses gives
\[
 W_p^{H_{-5}}
   \bigl(\mathcal L(\Psi_{\nu,a})^U,
                     \mathcal L(\Psi_{I,a})^U\bigr)
                  \le C_{p,U}\eta_n^{1/p},\qquad p\ge1 .
 \tag{UCH24}
\]
Tilted mixed moments and \(W_1\) have error \(O(\eta_n)\).
Fixed negative quadratic forms are allowed. The strict
positive-quadratic margin is retained; unrestricted positive
quadratic or quartic tilts are not covered.

## 7. A single band also pays the original fixed-power comparisons

Choose the preceding cutoff with \(\eta_n=e^{-n}\).
This choice is independent of a proposed exponent or amplitude.
For fixed \(c>0\), \(1/2<\Delta<1\), let
\[
 \Phi_{\nu,a}=c a^{3-\Delta}\sum_x\phi_x\delta_{ax},\qquad
 \Phi_{I,a}=c a^{3-\Delta}\sum_x\sigma_x\delta_{ax}.
\]
The original critical infrared bound gives
\(v_{I,a}\le C a^{-5}\). Hence
\[
 d_a:=c a^{3-\Delta}\sqrt{v_{I,a}}
      \le C_c a^{1/2-\Delta},\qquad
 \left\|\|\Phi_{\nu,a}-\Phi_{I,a}\|_{-5}\right\|_{\psi_2}
      \le C_c a^{1/2-\Delta}e^{-\lceil1/a\rceil}.
 \tag{UCH25}
\]
This is smaller than every power of \(a\).
The marginal \(L^p(H_{-5})\) norms are bounded by
\(C_{p,c}a^{1/2-\Delta}\), so telescoping products proves
unconditional agreement of every fixed mixed Schwartz
moment, even without assuming either moment converges.

There is also absolute agreement of the entire functions
on every fixed bounded complex Schwartz set. The same
exponential-difference estimate used in UCH21 gives
\[
 \sup_{f\in\mathcal F}
 |E_\nu e^{\Phi_{\nu,a}(f)}
           -E_{\mu_I}e^{\Phi_{I,a}(f)}|
 \le C_{\mathcal F,c}d_a e^{-\lceil1/a\rceil}
                             e^{C_{\mathcal F}d_a^2}
                    \longrightarrow0 .
 \tag{UCH26}
\]
The reason is \(d_a^2\le C_c a^{-(2\Delta-1)}\), with
\(2\Delta-1<1\). The negative exponent \(-1/a\) dominates
on every such fixed source set. Cauchy's formula again gives
all fixed source derivatives. No bounded target variance is
silently inserted into this conclusion.

If either fixed-power field family has a full or subsequential
law limit in tempered distributions, the norm difference in
UCH25 transfers the same limit to the other. The moment
comparisons transfer convergence of all mixed moments as well.
This does not construct either limit or identify \(c,\Delta\).
The cutoff \(G_n\) is specified through UCH18--UCH19, not by
an explicit elementary growth function.

## 8. Order one is an exact, substantially sharper subclass

The first positive radial Gaussian rule is
\(Q_{g,1}=\delta_{m_g}\), because it integrates constants
and the first moment. The change \(\phi_x=m_g\sigma_x\)
therefore gives exactly ordinary Ising at coupling
\(\beta m_g^2\). In particular
\[
 \boxed{
 \beta_c^{[1]}(g)={\beta_I\over m_g^2},\qquad
 \nu_{g,1}^{\rm c}=\mathcal L_{\mu_I}(m_g\sigma).}
 \tag{UCH27}
\]
Critical Ising uniqueness identifies all critical states in
this subclass. This conclusion is valid for every \(g>0\),
not just a hardening interval.

With the common original-Ising normalization,
\(\Psi_{g,1,a}=m_g\Psi_{I,a}\). Consequently, for all meshes
and sufficiently large \(g\),
\[
 \left\|\|\Psi_{g,1,a}-\Psi_{I,a}\|_{-5}\right\|_{\psi_2}
                         \le C/g .
 \tag{UCH28}
\]
Every fixed source derivative and mixed moment has the same
order of error on bounded source sets. With its own variance
normalizer, the order-one field equals the original Ising
normalized field exactly, at every mesh and every hardness.
The same exact equality holds for corresponding normalized
source tilts.

Thus arbitrary slow \(g(a)\to\infty\) suffices for order-one
variance-normalized comparison. No corresponding claim is
made for all finite orders. Moreover this algebraic order-one
identity does not compare a fixed-hardness actual quartic
macroscopic field with Ising; that remains the cross-prior
problem.

## 9. A joint alphabet/hardness alternative for approximating the actual model

Combine the present theorem with GT. For any selected
\(\eta_n\to0\), choose GT's alphabet cutoff \(N_n\) and the
present hardness cutoff \(G_n\), reducing the input accuracy
by a fixed constant if necessary. Then, for all sufficiently
large \(n\), a completion and the actual quartic critical
free field at the same \(g>0\), using the common actual
positive-bump normalizer, have the GT4--GT7 full-field and
entire-source error \(O(\eta_n)\) whenever
\[
 \boxed{\qquad N\ge N_n\quad\hbox{or}\quad g\ge G_n.\qquad}
 \tag{UCH29}
\]
In the first case use GT directly. In the second, include
both the completion and the actual continuous law in
UCH16, glue their couplings over the common original-Ising
configuration, and use the Orlicz triangle inequality.
UCH22 for the continuous law gives \(v_{g,a}/v_{I,a}=1+O(\eta_n)\),
so conversion to the actual normalizer costs only a bounded
factor. Entire functions and the admissible tilted-law
statements follow with a common, possibly smaller Gaussian
margin.

This allows the alphabet to remain bounded on sufficiently
hard portions of an otherwise arbitrary parameter sequence.
Neither cutoff has an effective alphabet-versus-scale rate.
For an explicit original-Ising comparison when \(N\ge N_n\),
GT can still be combined with the actual-model HH window
\(a^2g(a)\to\infty\); the required alphabet condition is then
retained. UCH29 does not remove that condition at arbitrary
prescribed hardnesses.

## 10. The remaining effective boundary question

BP29 is a uniform finite-free FK sandwich. It does not state
a comparison under arbitrary imposed radial boundaries, and
it does not give the uniform completion free-box capture used
by the actual-quartic HH proof. The arbitrary critical states
in the present theorem can also have nonzero means before
the selected hardening limit. These scopes cannot be erased
by the critical-temperature bracket alone.

UCH12 identifies a sufficient replacement interface:
quantitative control of the original critical Ising boundary
magnetization, together with a sharper finite response or
mixing bound if an efficient hardening window is desired.
The present explicit heatbath factor is exponentially costly
in the whole ambient volume. Even assigning a power bound
to \(m_I^+\) would not automatically recover HH's
\(a^2g\to\infty\) window through this argument.

The completed result is an all-order, all-state hardening
diagonal with entire functions, controlled normalizers and
actual full-field tilted laws, plus the explicit local DLR
budget and the order-one exact subclass. An effective
\(a^2g\)-type theorem for arbitrary completion states,
fixed-alphabet universality at fixed hardness, a homogeneous
infrared construction and the original conformal-limit
proposition remain open.

### Sources and read scope

- [CH](completion-compactified-hardness.md), CH21--CH35:
  all-order normalized quartic bounds, all-state radial
  concentration, hard-endpoint DLR passage and the already
  adopted critical Ising uniqueness scope. The relevant
  sections were read; unchanged proofs were not re-audited.
- [BP](bond-parameter-comparison.md), BP29--BP33:
  prior centered exponential moments, signed first moment,
  conditional finite-free comparison and all-order critical
  brackets. The finite-free restriction is retained.
- [GT](global-completion-transport.md), GT12--GT26:
  translated-state source envelopes, one full-configuration
  coupling, Hermite summation, entire-source passage and
  density-weighted transport of admissible tilts. The full
  note was read and these parameter-free operations are
  reused after UCH14 supplies the different local input.
- [HH](homogeneous-hardening-window.md), read in full:
  the actual critical quartic/Ising \(a^2g\to\infty\) theorem
  and its stronger explicit band use their stated
  free-boundary capture input. They are not assigned to
  finite-alphabet critical states here.
- UCH3--UCH14 give the new one-site and finite Ising heatbath
  derivation. No external mixing theorem or unproved
  critical plus-boundary decay rate is used.
