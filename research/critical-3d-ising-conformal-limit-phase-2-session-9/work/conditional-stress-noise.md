# Conditional tensor noise, its even-field correction, and concentration in intervals

Date: 2026-10-29 (America/Los_Angeles). Twelfth exploration batch,
starting from main@5a8bc8259e5afcd988be58adbaf1f8c40a8467b2.
The full entry and root guide were reread. These are exploratory
author derivations, without independent certification or a claim of
literature priority.

## 1. What is additional to the existing noise theorems

[CN][CN] already constructs the Gaussian sector of fixed local
contacts, including nonlinear contacts and both lattice parities.
[WN][WN] already proves convergence of the conditional transform for
linear spin innovations under a weak interacting conditional kernel.
The existence of microscopic Gaussian noise is not a new conclusion.

Here the actual tensor and translation residual from [SP][SP] have
explicit one-parity conditional covariance formulas. The nonlinear
conditional transform is expanded through its first **random even-field
correction**, with a specified scalar third cumulant. The tensor and
residual noise have different raw scales and independent Gaussian
limits at those scales. Their stable comparison allows arbitrary
retained tests with the stated moment budget.

There are two quantitative additions:

* A fixed bounded interval captures at most \(C(1+r)a^{3/2}\) of a
  nonzero raw tensor test, uniformly in its center, even when that
  center is any retained-measurable function. The corresponding
  residual bound is \(C(1+ar)a^{3/2}\). This strengthens SP's fixed
  positive escape probability to probability tending to one.
* For spin-flip-even contact noise, magnetic-source factorization has
  error \(O(a)\) under M0. With local-even sources, retain the explicit
  order-\(a^{1/2}\) contact covariance; the remaining error is again
  \(O(a)\). This improves the undifferentiated absolute cross-source
  budget in CN, rather than changing the slow fields.

No stress scaling limit, signed Ward cancellation, or impossibility
of a renormalized stress is concluded. The changes concern the
microscopic contact part and its interaction with declared sources.

## 2. One fixed conditioning and the actual innovations

Keep the original critical nearest-neighbor free state
\(\mu=\nu K\), where \(K\) integrates one checkerboard parity \(I\)
and retains \(J=I^c\). The integrated spins are independent with
\[
m_u=\tanh\!\left(\beta_c\sum_{v\sim u}\sigma_v\right),\qquad
\xi_u=\sigma_u-m_u,\qquad q_u=1-m_u^2\ge q_*>0.
\tag{SN1}
\]
Every conditional expectation in this note uses this same parity.
The two checkerboard projections are not composed.

Let \(\mathcal T_a^0(h)\), \(P_j(x)\), and
\(\mathcal R_a^0(v)=a^{-1}\sum_{x,j}\bar v_{j,a}(ax)P_j(x)
-\mathcal T_a^0(\mathcal S_av)\) be exactly SP2, SP22--SP23.
All vertex/plaquette sampling conventions are preserved. Set
\[
\begin{split}
U_a^T(h)&=\mathcal T_a^0(h)-K\mathcal T_a^0(h),&
W_a^T(h)&=a^{3/2}U_a^T(h),\\
U_a^P(v)&=\sum_{x,j}\bar v_{j,a}(ax)\{P_j(x)-KP_j(x)\},&
W_a^P(v)&=a^{3/2}U_a^P(v),\\
W_a^R(v)&=a^{5/2}\{\mathcal R_a^0(v)-K\mathcal R_a^0(v)\}
         =W_a^P(v)-aW_a^T(\mathcal S_av).
\end{split}
\tag{SN2}
\]
These are conditional innovations, not a deterministic centering
of the raw fields. Tests in the concentration-in-intervals statement
are fixed, nonzero, compact and smooth. The conditional-transform
and field statements also allow Schwartz tests.

In the notation \(c_{uv}^h\) of SP3, the exact tensor expansion is
\[
U_a^T(h)=\sum_{u\in I}\ell_u^h\xi_u+
       \sum_{\{u,v\}\subset I}c_{uv}^h\xi_u\xi_v,\qquad
\ell_u^h=\sum_{v:\{u,v\}\subset I}c_{uv}^h m_v .
\tag{SN3}
\]
Only the original axial and face-diagonal pairs occur. Conditional
orthogonality gives, without a source tilt,
\[
K[U_a^T(h)U_a^T(k)]
=\sum_{u\in I}q_u\ell_u^h\ell_u^k+
 \sum_{\{u,v\}\subset I}c_{uv}^hc_{uv}^kq_uq_v .
\tag{SN4}
\]
In particular the linear conditional chaos is not omitted.

## 3. Conditional transforms and their first random correction

Consider any fixed finite family of bounded local even records
\(F^\alpha\), including the tensor components or \(P_j\), and put
\[
W_a=a^{3/2}\sum_{\alpha,x}w^\alpha_a(ax)
                 (F_x^\alpha-KF_x^\alpha).
\tag{SN5}
\]
Fixed parity masks and fixed shifts of smooth profiles are included.
The profiles and their required Schwartz seminorms are bounded;
they may contain fixed complex source parameters. Conditional on
\(J\), these summands have a dependency graph of bounded degree:
two sets of labels are independent if their integrated-spin
supports are disjoint. The bound is uniform in the retained record.

For compact profiles the standard dependency-graph cumulant bound
[FMN] gives, for every \(k\ge2\),
\[
|\kappa_k^K(W_a)|
\le C a^{-3}(C a^{3/2})^k k^{k-2}.
\tag{SN6}
\]
Its connected-tree proof roots one label and sums finitely many
neighbor choices for each additional label. With Schwartz profiles,
retain the root weight in the summation and bound the other weights
by their supremum; the same \(a^{-3}\) bound follows. Finite
truncations pass to the full sums. In particular the conditional
logarithm continued from zero obeys
\[
\log Ke^{W_a}=\tfrac12V_a+\tfrac16 C_{a,3}+O_\infty(a^3),
\qquad V_a=KW_a^2,\quad C_{a,3}=\kappa_3^K(W_a).
\tag{SN7}
\]
There is a common analytic neighborhood containing every fixed
noise-parameter compact for sufficiently small \(a\). This follows
from the factorially summable bound in SN6, not from an assertion
that arbitrary complex conditional partition functions have no zeros.

The coefficients of every fixed conditional cumulant are finite
local even functions of the retained spins. The previously proved
local-even moment bound [EA][EA] implies
\[
\|V_a-\nu V_a\|_p\le C_p a,\qquad
\|C_{a,3}-\nu C_{a,3}\|_p\le C_p a^{5/2},
\quad |\nu C_{a,3}|\le Ca^{3/2}.
\tag{SN8}
\]
Indeed a centered local sum at coefficient \(a^3\) is \(a\) times
an \(a^2\) even field; the cubic coefficient \(a^{9/2}\) is
\(a^{5/2}\) times that field. This uses only fixed local supports
at each of the two fixed cumulant orders.

Write
\[
\Gamma_a=\nu V_a,\qquad D_a=V_a-\Gamma_a,\qquad
p_{a,3}=\nu C_{a,3}/6 .
\tag{SN9}
\]
Exponentiating SN7, using the uniform boundedness of \(V_a\), gives
the useful conditional approximation
\[
\boxed{\quad
\left\|Ke^{W_a}
 -\exp\!\left(\tfrac12\Gamma_a+p_{a,3}+\tfrac12D_a\right)\right\|_p
\le C_p a^{5/2}.
\quad}
\tag{SN10}
\]
Equivalently, its expansion through order \(a^2\) is
\[
\boxed{\quad
Ke^{W_a}
=e^{\Gamma_a/2}
 \left(1+\tfrac12D_a+p_{a,3}+\tfrac18D_a^2\right)
 +O_{L^p}(a^{5/2}).
\quad}
\tag{SN11}
\]
The cross term \(p_{a,3}D_a\) has precisely the allowed order
\(a^{5/2}\); the remaining Taylor remainders are controlled by
the higher fixed even-field moments. The first random correction
is the explicit \(a^2\) even field \(D_a/a\), multiplied by \(a/2\).
It is not absorbed into an unspecified Gaussian error.

For fixed tests on the specified shifted grids (also allowing
finite coefficients with \(O(a)\) limits), finite covariance
range and periodic Riemann sums give \(\Gamma_a=\Gamma+O(a)\)
for an explicit deterministic bilinear form \(\Gamma\).
For a merely bounded mesh-dependent profile family, keep the
finite-mesh \(\Gamma_a\) instead; convergence of that family
is not assumed. Together with SN8, the fixed-test case gives
\[
\|Ke^{W_a}-e^{\Gamma/2}\|_p\le C_pa.
\tag{SN12}
\]
For every \(J\)-measurable \(A_a\), including functions of the
entire retained configuration,
\[
|\mu[A_ae^{W_a}]-e^{\Gamma/2}\nu A_a|
\le C_pa\|A_a\|_{p'} .
\tag{SN13}
\]
This is a moment-budget statement, not uniform independence from
unbounded retained tests. All fixed noise-source derivatives of
SN10--SN13 hold on smaller parameter compacts.

If the relevant \(a^2\) even fields tend to zero in every fixed
\(L^p\), then \(D_a=o_{L^p}(a)\). Thus the conditional transform,
compared with its exact finite-mesh covariance \(\Gamma_a\), has
error \(o(a)\). The order-\(a\) correction records the unresolved
even-field sector rather than proving its disappearance.

## 4. Actual tensor and residual covariance forms

For a constant symmetric matrix \(H\), define the local odd linear
coefficient
\[
\begin{split}
\mathscr L_H={}&-\frac{\beta_c}{2}\sum_iH_{ii}
                   (m_{2e_i}+m_{-2e_i})\\
&+\beta_c\sum_{i<j}H_{ij}
 (m_{e_i-e_j}+m_{-e_i+e_j}
  -m_{e_i+e_j}-m_{-e_i-e_j}).
\end{split}
\tag{SN14}
\]
This is the frozen-profile version of \(\ell_0^h\), with all
four face-diagonal neighbors retained. Put
\[
A_q=\mu(q_0q_{2e_1}),\qquad D_q=\mu(q_0q_{e_1+e_2}).
\tag{SN15}
\]
Freezing smooth profiles in SN4 and using the exact parity density
\(1/2\) gives the tensor intensity
\[
\boxed{\begin{split}
\Gamma_T(h,k)=\int_{\mathbb R^3}\bigg\{&
\frac12\mu[q_0\mathscr L_{h(r)}\mathscr L_{k(r)}]
+\frac{\beta_c^2A_q}{8}\sum_i h_{ii}(r)k_{ii}(r)\\
&+\beta_c^2D_q\sum_{i<j}h_{ij}(r)k_{ij}(r)\bigg\}\,dr .
\end{split}}
\tag{SN16}
\]
The second line is the conditional quadratic-chaos contribution;
there are two face diagonals per plaquette but only one in each
endpoint parity. This accounts for its coefficient. In particular
\[
\Gamma_T(h,h)\ge\beta_c^2q_*^2\int
\left(\tfrac18\sum_i h_{ii}^2+\sum_{i<j}h_{ij}^2\right)>0
\tag{SN17}
\]
for nonzero \(h\). Cubic symmetry is enough for this formula;
it does not require or establish rotational invariance of this
microscopic tensor noise.

For the score let \(Z_{j,x}=P_j(x)-KP_j(x)\). Its conditional
covariances vanish unless the two fixed integrated-spin supports
overlap. Define the finite sum
\[
\gamma^P_{jk}
=\frac12\sum_{r\in\{0,e_1\}}\sum_{d\in\mathbb Z^3}
               \mu[Z_{j,r}Z_{k,r+d}] .
\tag{SN18}
\]
The representatives are the two parity classes; the \(K\) in
every \(Z\) is the same fixed kernel. Coordinate reflections and
permutations preserve that kernel and make
\(\gamma^P_{jk}=\gamma_P\delta_{jk}\).
Hence
\[
\Gamma_P(v,w)=\gamma_P\int v\cdot w .
\tag{SN19}
\]
The unique degree-five sets in SP25--SP27 give the strict floor
\[
\gamma_P\ge\kappa_\beta^2v_5>0,\qquad
\kappa_\beta=\sinh^4(2\beta_c)/4,\qquad
v_5=\mu\prod_{u\in A_{0,1}^+}q_u\ge q_*^5 .
\tag{SN20}
\]
The same \(\Gamma_P\) is the limit for \(W_a^R\), because the
last term of SN2 is \(O_{L^p}(a)\). The contact-field moments
needed here follow from conditional SN6, independently of any
raw trace moment bound.

The mixed leading tensor/score intensity is zero. Central spatial
inversion preserves the parity conditioning, sends every tensor
component to its corresponding component at the reflected
vertex or plaquette, and sends \(P_j\) to its negative. The finite
covariance sum with constant profiles is therefore its own
negative. Smooth sampling leaves only an \(O(a)\) covariance.
The joint form is
\[
\Gamma((h,v),(k,w))=\Gamma_T(h,k)+\gamma_P\int v\cdot w .
\tag{SN21}
\]
Thus the tensor and residual **innovations** have independent
Gaussian limits at their respective \(a^{3/2}\) and \(a^{5/2}\)
normalizations. Their original unnormalized fields, or their
retained conditional means, are not asserted to be independent.
The same conditional estimates and the Schwartz covariance bound
give full tempered-distribution convergence as in CN Section 6.3.

## 5. Probability escapes every fixed bounded interval

The following argument needs finite positive temperature and the
conditional product kernel, but no critical decay estimate.

Let \(S\) be a centered sum of at most \(Cn\) uniformly bounded
local functions of independent spins, with a dependency graph of
bounded degree. Suppose its conditional variance is at least
\(cn\), uniformly in the retained record. SN6 before normalization
gives a conditional logarithm on a fixed disk and
\[
|Ke^{itS}|\le e^{-c'n t^2},\qquad |t|\le t_0,
\tag{SN22}
\]
with \(t_0>0\) independent of \(n\) and of that record. To see
this, the quadratic term is \(-t^2KS^2/2\), and the entire
remaining cumulant series has absolute value at most
\(Cn|t|^3\) on a smaller fixed disk.

For completeness a direct smoothing argument suffices. For
\(L\ge\max(r,2/t_0)\), the nonnegative function
\[
g_L(s)=\left(\frac{\sin(s/L)}{s/L}\right)^2
\tag{SN23}
\]
is bounded below by a positive constant on \([-r,r]\). Its
Fourier transform is a nonnegative triangular function supported
on \([-2/L,2/L]\) and bounded by \(CL\). Apply Fourier inversion
to \(K g_L(S-c)\), use SN22, and choose
\(L=\max(r,2/t_0)\). This proves, uniformly in \(c\),
\[
K\{|S-c|\le r\}\le C(1+r)n^{-1/2}.
\tag{SN24}
\]
Conditional centering merely changes \(c\), so the statement is
also uniform over arbitrary retained-measurable interval centers.

Apply this with \(n=a^{-3}\) to the tensor. Its conditional variance
is bounded below by the pair term in SN4, uniformly in \(J\);
the fixed nonzero profile and either parity give the positive
Riemann-sum floor. Therefore, for any \(J\)-measurable \(c_a\),
\[
\boxed{\quad
\mu\{|\mathcal T_a^0(h)-c_a|\le r\}
\le C_h(1+r)a^{3/2}.
\quad}
\tag{SN25}
\]
The same bound holds after adding a nearest-neighbor energy
counterterm with uniformly bounded coefficients, at most
\(Ca^{-3}\) edges, and arbitrary \(J\)-measurable coefficient
dependence. Conditional on \(J\), it is affine in the integrated
spins, so it cannot cancel the quadratic variance floor. The
bounded coefficients and label count are needed for SN22.
SP's weaker fixed positive escape bound remains the statement
for completely arbitrary counterterm strengths and supports.

For the residual apply SN24 to \(a\mathcal R_a^0(v)\). Its
local coefficients are bounded, and the quintic floor in
SP26--SP27 is at least \(ca^{-3}\) for fixed nonzero \(v\).
It follows that
\[
\boxed{\quad
\mu\{|\mathcal R_a^0(v)-c_a|\le r\}
\le C_v(1+ar)a^{3/2}.
\quad}
\tag{SN26}
\]
It also allows a bounded-range polynomial counterterm of
conditional degree at most four, with \(O(a^{-3})\) terms and
coefficients bounded by \(C/a\) after identical monomials have
been collected. Its quintic coefficient is
unchanged. In both SN25 and SN26, every fixed bounded interval
has probability tending to zero. This is stronger than variance
divergence and does not use a limiting law for the conditional mean.

## 6. The leading even-source contact covariance can be retained

This section applies more generally to any fixed family of
spin-flip-even contacts in CN2. Write their normalized fields as
\(W_a^\alpha=a^{3/2}\sum_x w^\alpha_a(ax)N_x^\alpha\),
including fixed masks. Let
\[
X_a=\Phi_a(H_z)+\sum_j s_j E_a^j,\qquad
E_a^j=a^2\sum_y f_j(ay)(F_y^j-\mu F^j),
\tag{SN27}
\]
where every \(F^j\) is bounded, local and even. Use the original
M0 magnetic domain, the fixed even-source Laplace neighborhood,
and the exponential reserves of CN. Define the exact finite-mesh
matrices
\[
(\Gamma_a)_{\alpha\delta}=\mu(W_a^\alpha W_a^\delta),
\qquad
(B_a)_{\alpha j}=a^{-1/2}\mu(W_a^\alpha E_a^j).
\tag{SN28}
\]
The second matrix is bounded: contact centering leaves only
finitely many relative offsets in the covariance. Explicitly
it is an \(a^3\) weighted sum of
\(\mu(N_x^\alpha F_y^j)\), with \(y-x\) in a fixed set.
It has the usual local Riemann-sum limit.

Revisit the exact local conditional expansion CN12--CN18. Its
noise/noise coefficient differs from \(\Gamma_a\) in \(L^p\)
by \(O(a)\). Its even-source coefficient \(J^{\alpha j}\) has
mean \(a^{1/2}(B_a)_{\alpha j}\), while
\[
\|J^{\alpha j}-\mu J^{\alpha j}\|_p=O(a^{3/2}).
\tag{SN29}
\]
This follows because it is \(a^{7/2}\) times a centered sum of
fixed local even records. The magnetic cross coefficient is
instead \(a^{3/2}b_a\) times a sum of fixed local **odd** records.
The original local-odd moment envelope under M0 gives
\[
\|J^{\alpha,\mathrm{mag}}\|_p=O(a^{3/2}).
\tag{SN30}
\]
No matching rate is used: this is the bounded-moment estimate
for \(b_a\sum O_x f(ax)\), multiplied by \(a^{3/2}\).
Replacing the entire cross coefficient by its supremum would
lose this cancellation.

The local quadratic remainder in CN18 is \(O(a^{3/2})\).
Hölder with the fixed noise and slow-source exponential envelopes
then gives, for \(Z_a(u,z,s)=\mu e^{u\cdot W_a+X_a}\),
\[
\partial_{u_\alpha}Z_a
=\left(\sum_\delta u_\delta(\Gamma_a)_{\alpha\delta}
       +a^{1/2}\sum_j s_j(B_a)_{\alpha j}\right)Z_a+O(a).
\tag{SN31}
\]
Integrating along the straight noise-parameter segment proves
\[
\boxed{\quad
\mu e^{u\cdot W_a+X_a}
=\exp\!\left(\tfrac12u^{\mathsf T}\Gamma_a u
                 +a^{1/2}u^{\mathsf T}B_as\right)\mu e^{X_a}
 +O(a).
\quad}
\tag{SN32}
\]
All parameter sets are fixed; every fixed mixed derivative has the
same error on smaller sets. With magnetic sources alone, the
explicit cross term is absent and the factorization error is
\(O(a)\). With even sources, discarding that generally nonzero
term gives only \(O(a^{1/2})\). SN32 applies to the actual tensor
and residual innovations of SN2, by their fixed local contact
representations.

## 7. Meaning for the stress hierarchy

The \(O(a^2)\) retained hierarchy in [RH][RH] preserves conditional
covariances at the raw tensor normalization. SN4 and SN16 give
an explicit positive microscopic part of those covariances.
SN10--SN11 identify the next random coefficient of its Gaussian
fluctuation experiment as an actual local-even field.
SN25--SN26 show that arbitrary retained centering cannot make
the remaining raw contact fluctuation tight.

These statements do not license deleting the conditional
covariances in RH14 or RH19. In particular an error for normalized
noise cannot be multiplied by arbitrary powers of \(a^{-3/2}\).
The complete finite conditional formulas, and their scalar and
Boolean contacts, remain necessary at raw stress strength.
The physical signed response is still the current/vector problem
in CW32 and CD20/CD32. The present microscopic noise theorem is
compatible with a renormalized insertion or response construction
and does not negate the original conformal-limit proposition.

## Sources

[FMN]: https://arxiv.org/pdf/1304.2934v4
[CN]: contact-gaussian-sector.md
[WN]: fixed-strength-contact-noise.md
[SP]: stress-contact-projection.md
[EA]: even-core-laplace-control.md
[RH]: retained-stress-hierarchy.md

The dependency-graph cumulant estimate is the published
Féray--Méliot--Nikeghbali bound (Theorems 9.7--9.8 of the
cited 2015 preprint; Theorem 9.1.7 in the 2016 book). The
conditional product law, local even/odd envelopes, noise
exponential bounds, tensor/score arrays and quintic floor are
the cited repository inputs. The concrete covariance formulas,
conditional correction, interval estimates and refined even-contact
source comparison are the derivations recorded here.
