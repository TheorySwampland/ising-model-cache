# Spatial locality for exact signed quadratic Ising actions

Date: 2026-10-29, America/Los_Angeles. Eighteenth exploration batch.
Starting main: 14498d1dd732da587d4f1fb170b9e32a9ef8da6e.
Status: forward author derivation conditional on the inherited RT/HF
terminal-kernel premise; not independently reviewed. No
literature-priority claim.

## 1. Result

[MPA] admits signed microscopic pair actions through the exact
identity \(\sigma_x^2=1\), and preserves a uniform all-field covariance
operator bound. This note obtains a stronger, spatial conclusion
under a stronger, weighted absolute budget. If the original terminal
kernel has a common entrywise covariance majorant G, and the
microscopic quadratic action has a positive diagonal completion A,
then

\[
 \boxed{\quad
 |\operatorname{Cov}_{K_h^{\tau,J}}(\sigma_i,\sigma_j)|
 \le Q_{ij},\qquad
 Q=(I-G|A|)^{-1}G .
 \quad}
 \tag{QSL1}
\]

The inverse is a nonnegative entrywise Neumann series. The required
condition is a weighted row-and-column budget below one. It is
independent of the number of spins, the number of interacting blocks,
and the quadratic trace. A mobility-A auxiliary Langevin flow proves
QSL1 directly. No inference from Loewner order to entrywise order is
made.

For a record-independent pair action, QSL1 controls the actual
retained-pin influence, joint local total variation, hidden-kernel
uniqueness, and the conditional log odds of the retained spins. For
bounded-row signed block networks whose graph edges also have
microscopic length \(O(r)\), a growing-period schedule gives decay
on the mesoscopic distance r. A halo of radius \(O(r\log R)=o(R)\)
then reconstructs the physical field, under its exact changed prior,
at every polynomial block radius \(r=R^\theta\), \(0<\theta<1\).

These are conditional reconstruction and quasilocality statements.
They do not prove contraction or uniqueness of the full retained
law, identify a critical action, or close the full action under
spatial rescaling.

## 2. The inherited majorant and the strengthened action budget

Fix \(P=L\mathbb Z^3\), \(\Omega=\mathbb Z^3\setminus P\), and use
the original critical nearest-neighbor Ising model. The base is its
actual kernel \(K^\tau\) given \(\sigma|_P=\tau\). Finite hidden
subgraphs, the declared graph boundary, arbitrary further pins, and
all real fields are included. Adopt a symmetric nonnegative matrix G
on \(\Omega\) such that

\[
 \left|\operatorname{Cov}_{K_h^\tau}
                 (\sigma_i,\sigma_j)\right|\le G_{ij},\qquad
 G_{ii}=1 ,
 \tag{QSL2}
\]

uniformly in these choices. On a smaller free coordinate set the
restriction of the same G is used. This is supplied by [RT1--RT2][RT]
with its stated [HF13] dependencies: the single-pin coupling estimate
implies
\(\left|\operatorname{Cov}(\sigma_i,\sigma_j)\right|
\le \operatorname{Var}(\sigma_j)G_{ij}\le G_{ij}\).
The inherited exploratory current-surgery and periodic-sharpness
premises are retained, not independently proved here.

Use \(d(i,j)=|i-j|_1\). For a rectangular matrix on subsets of lattice
sites define

\[
 \begin{split}
 \|M\|_\kappa^{\rm rc}
 &=\max\left\{
   \sup_i\sum_j e^{\kappa d(i,j)}|M_{ij}|,
   \sup_j\sum_i e^{\kappa d(i,j)}|M_{ij}|
                   \right\},\\
 g_\kappa&=\|G\|_\kappa^{\rm rc}<\infty .
 \end{split}
 \tag{QSL3}
\]

The triangle inequality gives submultiplicativity for compatible
matrices. Schur's bound gives \(\|M\|_{\ell^2\to\ell^2}\le
\|M\|_\kappa^{\rm rc}\). For symmetric matrices the row and column
norms agree. From RT2, for example, one can choose a positive
\(\alpha_L\) and a finite \(H_L\ge1\) with
\(\|G_L\|_{\alpha_L}^{\rm rc}\le H_L\). No uniformity in L is
claimed. A common symmetric majorant need not be positive
semidefinite; entrywise positivity is what the spatial argument uses.

For the finite-dimensional proof let V be the free hidden set and
write the exact extra action as

\[
 \begin{split}
 U(\sigma)
   &=\tfrac12\sigma_V^{\mathsf T}J_{VV}\sigma_V
                          +h_\tau^{\mathsf T}\sigma_V+c_\tau,\\
 A&=J_{VV}+D\succeq0,\qquad D\text{ diagonal},\\
 \tfrac12\sigma_V^{\mathsf T}J_{VV}\sigma_V
   &=\tfrac12\sigma_V^{\mathsf T}A\sigma_V
                                   -\tfrac12\operatorname{Tr}D,\\
 a_\kappa&=\||A|\|_\kappa^{\rm rc},\qquad
 q_\kappa=g_\kappa a_\kappa<1 .
 \end{split}
 \tag{QSL4}
\]

Here \(|A|\) denotes entrywise absolute value. All retained-only
terms, all original boundary fields, and all new hidden-retained
cross terms are kept. If a global pair matrix J is given, its
restrictions and a single diagonal completion may be used so that
the same bounds hold after every further pin. For example, a common
absolute row bound \(\rho\) on symmetric J gives
\(J_{VV}+\rho I_V\succeq0\) for every V. A finite action only needs
this diagonal on its active coordinates; all other entries of A can
be zero.

QSL4 strengthens MPA's operator condition. A small operator norm
alone does not pay \(\||A|\|_\kappa^{\rm rc}\), and cannot by itself
give the distance estimates below. The diagonal is added to the
microscopic spin action, where it is constant, never to a normalized
block variable whose square is nonconstant.

## 3. Exact Gaussian lift with a spatial mobility

Absorb the original background and every real extra linear field
into h. Put
\[
 F(h)=\log K^\tau e^{h\cdot\sigma_V},\qquad
 M(h)=\nabla F(h),\qquad C(h)=D^2F(h).
\]
Thus \(|C(h)|\le G\) entrywise at every real h. For the moment assume
\(A>0\), and let \(\gamma_A\) denote the centered Gaussian law with
covariance A. The exact identities are

\[
 \begin{split}
 K^\tau \exp\{\tfrac12\sigma^{\mathsf T}J\sigma+h\cdot\sigma+c_\tau\}
   &=e^{c_\tau-\operatorname{Tr}D/2}
                      \int e^{F(h+y)}\gamma_A(dy),\\
 \pi_h(dy)&=
   \frac{e^{F(h+y)}\gamma_A(dy)}
        {\int e^{F(h+z)}\gamma_A(dz)},\\
 K_h^{\tau,J}&=\int K^\tau_{h+y}\,\pi_h(dy).
 \end{split}
 \tag{QSL5}
\]

The hidden coordinates outside a finite active action can be included
in V with zero rows of A, by the singular-limit argument below.
The original retained prior is changed by the full first line of
QSL5, including its diagonal constant and normalizer.

In whitened coordinates \(y=A^{1/2}z\), the posterior potential has
Hessian

\[
 I-A^{1/2}C(h+A^{1/2}z)A^{1/2}
       \succeq(1-q_\kappa)I.
 \tag{QSL6}
\]

Indeed C is a covariance matrix, \(\|C\|\le g_\kappa\), and
\(\|A\|\le a_\kappa\). Consequently the posterior has a spectral
gap in these coordinates, and its semigroup converges to equilibrium.
This is a statement about an auxiliary diffusion. It is not a
spectral-gap claim for the original critical Ising heat bath.

Use the reversible diffusion in the original y coordinates:

\[
 \begin{split}
 dY_t&=\{-Y_t+A M(h+Y_t)\}\,dt+\sqrt{2A}\,dB_t,\\
 \mathcal L f
   &=\operatorname{Tr}(A D^2f)
                  +(-y+A M(h+y))\cdot\nabla f,\\
 \pi_h(f(-\mathcal L)g)
   &=\pi_h\bigl((\nabla f)^{\mathsf T}A\nabla g\bigr).
 \end{split}
 \tag{QSL7}
\]

This choice of mobility is useful: the linear drift is exactly
\(-I\), while the nonlinear derivative contains \(AC\). The
Gaussian square root never has to satisfy an entrywise locality
bound. The functions M and C are smooth and bounded in finite
dimension, so the flow is globally defined and differentiable in
its initial point. For its Jacobian \(\mathcal J_t\),

\[
 \dot{\mathcal J}_t
   =\{-I+A C(h+Y_t)\}\mathcal J_t,\qquad \mathcal J_0=I .
 \tag{QSL8}
\]

Set \(N=|A|G\), an entrywise nonnegative matrix. Variation of
constants, followed by its convergent Picard expansion, gives the
pathwise entrywise estimate

\[
 |\mathcal J_t|
 \le e^{-t}I+
       \int_0^t e^{-(t-s)}N|\mathcal J_s|\,ds
 \le e^{-t}\exp(tN).
 \tag{QSL9}
\]

Let \(P_t\) be the diffusion semigroup. If
\(|\nabla f|\le b_f\) componentwise for a deterministic nonnegative
vector \(b_f\), differentiating the flow and transposing QSL9 gives

\[
 |\nabla P_t f|
   \le e^{-t}\exp(tG|A|)\,b_f .
 \tag{QSL10}
\]

The transpose is essential: \(N^{\mathsf T}=G|A|\), because G and
\(|A|\) are symmetric. In particular no commutation of G and A is
used.

For bounded smooth f,g with bounded gradients, reversibility and
semigroup convergence give

\[
 \operatorname{Cov}_{\pi_h}(f,g)
   =\int_0^\infty
       \pi_h\bigl((\nabla f)^{\mathsf T}A\nabla P_t g\bigr)\,dt .
 \tag{QSL11}
\]

To see the identity, differentiate \(\pi_h(fP_tg)\), use QSL7,
and integrate from zero to infinity. Its endpoints are
\(\pi_h(fg)\) and \(\pi_h f\,\pi_h g\). QSL6 supplies convergence;
QSL10 and \(q_\kappa<1\) supply absolute integrability for the
functions used here. This is the elementary semigroup form of the
standard covariance representation underlying the
Helffer--Sjöstrand/Brascamp--Lieb method; see [B, section 1.4][B].
The distance comparison QSL9--QSL10 is proved above rather than
imported from an operator-order covariance estimate.

Combining QSL10--QSL11 gives

\[
 \begin{split}
 |\operatorname{Cov}_{\pi_h}(f,g)|
 &\le b_f^{\mathsf T}|A|
           \left(\int_0^\infty e^{-t}\exp(tG|A|)\,dt\right)b_g\\
 &=b_f^{\mathsf T}|A|(I-G|A|)^{-1}b_g .
 \end{split}
 \tag{QSL12}
\]

The inverse exists by the weighted norm budget, with its
nonnegative series. For \(m_i(y)=M_i(h+y)\), the componentwise
gradient bound is \(|\nabla m_i|\le Ge_i\). Total covariance in
QSL5 now yields

\[
 \begin{split}
 |\operatorname{Cov}_{K_h^{\tau,J}}(\sigma_i,\sigma_j)|
 &\le G_{ij}
       +\bigl[G|A|(I-G|A|)^{-1}G\bigr]_{ij},\\
 Q&=G+G|A|(I-G|A|)^{-1}G\\
  &=(I-G|A|)^{-1}G
    =G(I-|A|G)^{-1}
    =\sum_{n\ge0}(G|A|)^nG .
 \end{split}
 \tag{QSL13}
\]

Each term in the last series is symmetric and nonnegative entrywise.
No positive-semidefiniteness assertion about G or Q is needed.
Submultiplicativity gives the spatial conclusions

\[
 \begin{split}
 \|Q\|_\kappa^{\rm rc}
     &\le\frac{g_\kappa}{1-q_\kappa},\\
 \sup_i\sum_{j:d(i,j)\ge s}Q_{ij}
     &\le\frac{g_\kappa}{1-q_\kappa}e^{-\kappa s}.
 \end{split}
 \tag{QSL14}
\]

The same estimates hold after every real field and every further
pin, with the same full majorant dominating each restriction.

## 4. Singular completions and the infinite hidden kernel

If A is singular, use

\[
 A_\varepsilon=A+\varepsilon I_V,\qquad
 D_\varepsilon=D+\varepsilon I_V,\qquad
 q_{\kappa,\varepsilon}\le
                   g_\kappa(a_\kappa+\varepsilon)<1 .
 \tag{QSL15}
\]

The actual spin law is exactly the same for every \(\varepsilon\):
the extra \(\varepsilon\sum_{i\in V}\sigma_i^2/2\) is canceled by
the extra diagonal constant. Apply the preceding proof, and let
\(\varepsilon\downarrow0\) in the finite-dimensional resolvent.
This proves QSL13 for singular A without assuming differentiability
or ergodicity of a degenerate diffusion. In particular, no auxiliary
regularization changes the physical action.

For a finite pair action on the original infinite hidden kernel,
first work on finite hidden graphs and include any finitely many
tested coordinates. Their majorants are bounded by the corresponding
entries of the full nonnegative series Q. The inherited convergence
of the original hidden kernel, and boundedness of a fixed finite
action, pass the covariance bounds to that actual changed kernel.

For a possibly infinite pair specification with summable rows,
uniform choices of G, A and the budget on every finite restriction
give finite-volume bounds first. The boundary estimates in the next
section then prove existence and uniqueness of its hidden kernel,
for each retained record. This does not posit an infinite-volume
limit of unconditional changed states.

## 5. Paying the actual retained-pin and boundary response

Return here to an original pair base, and assume J is
record-independent. Write the exact complete off-diagonal pair
couplings, including the graph boundary, as

\[
 \begin{split}
 W_{ij}
    &=\beta_c\mathbf1_{\{\{i,j\}\text{ is a present original edge}\}}
                         +J_{ij}\quad(i\ne j),\\
 B_{ij}&=|W_{ij}|,\qquad B_{ii}=0,\qquad
 b_\kappa=\|B\|_\kappa^{\rm rc}\\
 &\le6\beta_c e^\kappa+\|J\|_\kappa^{\rm rc}.
 \end{split}
 \tag{QSL16}
\]

The auxiliary diagonal completion is absent from W: it is not a
physical interaction. A missing original boundary edge remains
missing. Rectangular submatrices of B connect the free hidden set
to its retained or exterior pins. The bound on \(b_\kappa\) is an
additional locality assumption on the physical cross and
retained-only terms; MPA's covariance theorem by itself imposed no
such condition on them.

Flipping a pin y from -1 to +1 changes the hidden field by exactly
\(2W_{\cdot y}\). Integrate the derivative of the conditional mean
along this finite affine field segment. QSL13 gives

\[
 \begin{split}
 |m_i(\tau^{y,+})-m_i(\tau^{y,-})|
      &\le2\sum_{j\in V}Q_{ij}|W_{jy}|,\\
 \mathcal R&=Q B_{V,\mathrm{pin}},\qquad
 \|\mathcal R\|_\kappa^{\rm rc}
                \le\frac{g_\kappa b_\kappa}{1-q_\kappa},\\
 |m_i(\tau)-m_i(\tau')|
      &\le2\sum_{y:\tau_y\ne\tau'_y}\mathcal R_{iy}.
 \end{split}
 \tag{QSL17}
\]

All original and added pair cross fields enter this calculation.
The integration is over a finite field change, with uniform
all-field covariance. It neither divides by the variance of the
pinned spin nor integrates a constant covariance bound over an
infinite field interval.

The same estimate applies after any further hidden spins have
been fixed. Sequentially expose a finite local set S in two
kernels whose pin records differ on D. At each step where all
previously exposed spins agree, their common values are further
pins. The two Bernoulli conditional laws at the next site differ
in total variation by at most the corresponding sum of
\(\mathcal R_{iy}\). A maximal coupling at each such step and a
union bound prove the joint estimate

\[
 d_{\rm TV}(K^{\tau,J}|_S,K^{\tau',J}|_S)
   \le\min\left\{1,\sum_{i\in S}\sum_{y\in D}\mathcal R_{iy}\right\}.
 \tag{QSL18}
\]

Here total variation is half the \(L^1\) distance. This is a joint
local-law bound from sequential coupling. Signed interactions need
not have a monotone coupling or a simultaneous marginal
disagreement majorant of the ferromagnetic type in RT1.

If \(d(S,D)\ge s\), it follows that

\[
 \begin{split}
 d_{\rm TV}(K^{\tau,J}|_S,K^{\tau',J}|_S)
       &\le |S|\frac{g_\kappa b_\kappa}{1-q_\kappa}e^{-\kappa s},\\
 |K^{\tau,J}F-K^{\tau',J}F|
       &\le2\|F\|_\infty
              |S|\frac{g_\kappa b_\kappa}{1-q_\kappa}e^{-\kappa s}
       \quad(\operatorname{supp}F\subset S).
 \end{split}
 \tag{QSL19}
\]

For infinitely many changed pins, finite-volume approximation and
the summable row bound justify the same inequality. Taking D to
be the exterior of growing hidden volumes proves uniqueness of
the hidden Gibbs kernel for every retained record. A larger
finite-volume law is a mixture of laws with the smaller boundary
fixed, so the same estimate proves the Cauchy property of its
local marginals. Compactness supplies existence. Any compatible
full Gibbs state disintegrates through this unique hidden kernel;
the distribution of its retained record is not determined by this
argument.

Conditioning a local function on another finite spin set and using
QSL18 also proves local mixing. One convenient safe bound is

\[
 |\operatorname{Cov}_{K^{\tau,J}}(F_S,G_T)|
 \le4\|F_S\|_\infty\|G_T\|_\infty
              \sum_{i\in S,j\in T}(I+\mathcal R_{\rm hid})_{ij},
 \qquad
 \mathcal R_{\rm hid}=Q B_{\Omega\Omega}.
 \tag{QSL20}
\]

For disjoint sets this follows by comparing the conditional
expectations of \(F_S\) at two assignments on T and averaging.
The identity term covers overlap. All further pins are allowed,
so the same full Q bounds the intermediate conditional kernels.
The row and column norms give exponential decay with either
support cardinality when the supports are separated.

A general multispin base may have the all-field hypothesis QSL2,
and hence the quadratic covariance theorem. Its change of record
need not be an affine field change. QSL17--QSL20 in that setting
require an additional estimate for the non-affine change of the
base action. They are not inferred from covariance alone.

## 6. The retained conditional log odds stay quasilocal

For a retained site y, let \(w_i^y=W_{iy}\) on the hidden set.
Write \(h(\tau_{\ne y})\) for the exact hidden field with the
contribution of y omitted, and let \(Z_{\rm hid}\) be the partition
function containing the full hidden-hidden pair action. In a
finite graph, the half log odds at y under the changed law are
exactly

\[
 \begin{split}
 h_y^{\rm ret}(\tau_{\ne y})
   &=\ell_y+\sum_{z\in P\setminus\{y\}}W_{yz}\tau_z
       +\tfrac12\log
         \frac{Z_{\rm hid}(h(\tau_{\ne y})+w^y)}
              {Z_{\rm hid}(h(\tau_{\ne y})-w^y)}\\
   &=\ell_y+\sum_{z\in P\setminus\{y\}}W_{yz}\tau_z
       +\tfrac12\int_{-1}^1
              (w^y)^{\mathsf T}m(h(\tau_{\ne y})+t w^y)\,dt .
 \end{split}
 \tag{QSL21}
\]

Thus the conditional probability is
\((1+\exp(-2h_y^{\rm ret}))^{-1}\). The last line has a direct
infinite-volume meaning by summability of \(w^y\) and uniqueness
of the hidden kernel, so no infinite partition function is used.

Changing another retained spin z changes the hidden field by
\(2w^z\). Use QSL13 along that segment and then QSL21. With
\(\delta_z h_y^{\rm ret}\) denoting half the supremum of the
two resulting values' difference,

\[
 \begin{split}
 \delta_z h_y^{\rm ret}
      &\le |W_{yz}|+(|w^y|)^{\mathsf T}Q|w^z|,\\
 \mathcal C^{\rm ret}
      &=B_{PP}+B_{P\Omega}QB_{\Omega P},\\
 \|\mathcal C^{\rm ret}\|_\kappa^{\rm rc}
      &\le b_\kappa+
               b_\kappa^2\frac{g_\kappa}{1-q_\kappa}.
 \end{split}
 \tag{QSL22}
\]

Both direct retained interactions and the complete hidden-mediated
response are present. Telescoping the changed retained spins
outside distance s from y gives
\[
 |h_y^{\rm ret}(\tau)-h_y^{\rm ret}(\tau')|
   \le2\left(b_\kappa+
               b_\kappa^2\frac{g_\kappa}{1-q_\kappa}\right)e^{-\kappa s}.
\]
The retained conditional log odds and the corresponding
specification are quasilocal. QSL22 need not have row norm below
one. In particular this does not contradict the obstruction to
strict retained Dobrushin contraction at the original critical
point. The exact retained log integral can still contain many
multispin interactions, and no closed finite action parametrization
is asserted.

## 7. Geometrically local signed block networks

Use the original critical variance-normalized disjoint r-cubes
from [MIA] and [MPA18--MPA21][MPA]:

\[
 \begin{split}
 Z_b&=W_r^{-1/2}\sum_{x\in B_b}\sigma_x,\qquad
 W_r\asymp r^3\chi(r),\qquad \chi(r)\ge c r^{4/3},\\
 U_R&=\ell\cdot Z+\tfrac12 Z^{\mathsf T}\mathsf B_R Z,\qquad
 \mathsf B_R=\mathsf B_R^{\mathsf T},\\
 \sup_b\sum_c|(\mathsf B_R)_{bc}|&\le k,\qquad
 (\mathsf B_R)_{bc}\ne0\ \Longrightarrow\
           \sup_{x\in B_b,y\in B_c}d(x,y)\le c_0 r .
 \end{split}
 \tag{QSL23}
\]

The susceptibility lower bound is the adopted repository input
used in MIA and MPA, not a new critical exponent. Bounded degree
and bounded edge weights imply the row bound. The final geometric
condition is separately necessary for the displayed spatial scale:
a bounded-degree network may otherwise have arbitrarily long
edges. There is no sign constraint on \(\mathsf B_R\), and the
linear coefficients can be arbitrary.

For the exact microscopic matrix \(J=T^{\mathsf T}\mathsf B_RT\),
where T maps spins to Z, put
\(\rho_r=k r^3/W_r\). Since all blocks are disjoint and have
\(r^3\) sites,

\[
 \begin{split}
 \|J\|_0^{\rm rc}&\le\rho_r,\qquad
 \|J\|_\kappa^{\rm rc}
                      \le e^{c_0\kappa r}\rho_r,\\
 A&=J_{\rm hid}+\rho_r I_{\rm active,hid}\succeq0,\\
 a_\kappa&\le(1+e^{c_0\kappa r})\rho_r,\\
 q_\kappa&\le C k g_\kappa r^{-4/3}
                      \quad(\kappa r\le1),\\
 b_\kappa&\le6\beta_c e^\kappa+
                               e^{c_0\kappa r}\rho_r .
 \end{split}
 \tag{QSL24}
\]

The diagonal and every retained piece of the microscopic action
are still kept as in QSL4--QSL5. In particular the new pin
influence is paid even when a block intersects the retained set.
The number of blocks does not enter these bounds.

Fix \(0<\theta<1\) and \(r(R)=\lfloor R^\theta\rfloor\). At
each period \(L_j=2^j\), choose finite \(H_{L_j}\ge1\) and
\(\alpha_{L_j}>0\) with
\(\|G_{L_j}\|_{\alpha_{L_j}}^{\rm rc}\le H_{L_j}\).
Choose an increasing envelope \(E_j\) such that

\[
 \begin{split}
 E_j&\ge 1+2^j+
         \max_{i\le j}\{H_{L_i},\alpha_{L_i}^{-1}\},\\
 j(R)&=\max\{j:E_j\le R^{2\theta/3}\},\qquad
 L(R)=2^{j(R)},\qquad \kappa_R=r(R)^{-1}.
 \end{split}
 \tag{QSL25}
\]

The definition applies at all sufficiently large real R; the
finitely many smaller scales can be assigned the first period.
Every fixed \(E_j\) is finite, so \(j(R)\to\infty\).
Moreover \(\alpha_{L(R)}^{-1}\le R^{2\theta/3}=o(r(R))\);
thus eventually \(\kappa_R\le\alpha_{L(R)}\). Paying the inverse
base decay exponent in this envelope is what establishes the
actual mesoscopic distance scale. Paying only \(H_L\), as in a
covariance-operator schedule, would not prove this step.

Consequently, along every sufficiently large real R,

\[
 \begin{split}
 L(R)&\to\infty,\qquad L(R)/r(R)\le C R^{-\theta/3}\to0,\\
 q_R&\le CkR^{-2\theta/3}\to0,\qquad
 b_{\kappa_R}\le C,\\
 \|Q_R\|_{\kappa_R}^{\rm rc}
  +\|\mathcal R_R\|_{\kappa_R}^{\rm rc}
  +\|\mathcal C_R^{\rm ret}\|_{\kappa_R}^{\rm rc}
      &\le C H_{L(R)}\le C R^{2\theta/3},\\
 |m_i^J(\tau)-m_i^J(\tau')|
      &\le C H_{L(R)}e^{-s/r(R)}
       \quad\text{if the records agree within distance }s\text{ of }i .
 \end{split}
 \tag{QSL26}
\]

The corresponding local total variation and retained log-odds
tails follow from QSL19 and QSL22. This is a growing-period
family with a diverging number \(m\asymp R^{3(1-\theta)}\) of
blocks. It does not estimate the period constants at a prescribed
polynomial L.

As a useful extension, an actual microscopic thermal perturbation
\(\epsilon_R\sum_{\{i,j\}}\sigma_i\sigma_j\) adds at most
\(C|\epsilon_R|\) to \(a_{\kappa_R}\) and \(b_{\kappa_R}\).
For \(\epsilon_R=O(R^{-\zeta})\), \(\zeta>0\), replace the exponent
\(2\theta/3\) in QSL25 by
\(\eta=\min\{\zeta/2,2\theta/3\}\). Then
\(q_R\le C H_L(|\epsilon_R|+k r^{-4/3})\to0\), and the same
mesoscopic locality follows. This does not assert that the changed
unconditional action is critical.

## 8. A local halo predictor under the exact changed prior

For a finite block action, define
\(\mu^{U_R}=e^{U_R}\mu/\mu e^{U_R}\). Its exact retained action
and disintegration are
\[
 \mathcal A_R(\tau)=\log K^\tau e^{U_R},\qquad
 \mu^{U_R}(d\sigma)=
      \nu^{\mathcal A_R}(d\tau)K^{\tau,U_R}(d\sigma).
\]
No tangent replacement of \(\mathcal A_R\) is made. Let
\(m_i^J(\tau)=K^{\tau,U_R}\sigma_i\), with
\(m_i^J(\tau)=\tau_i\) for retained i.

Fix a common reference retained record, for example all plus.
For each hidden i, define \(m_i^{[h_R]}(\tau)\) by retaining
\(\tau\) within distance \(h_R\) of i and using the reference
record elsewhere in the same exact kernel. Retained coordinates
are kept equal to \(\tau_i\). Take

\[
 \begin{split}
 h_R&=\left\lceil(2+2\theta/3)r(R)\log R\right\rceil,\\
 \sup_{\tau,i}|m_i^J(\tau)-m_i^{[h_R]}(\tau)|
          &\le C R^{-2},\qquad h_R/R\longrightarrow0 .
 \end{split}
 \tag{QSL27}
\]

The error follows directly from QSL26 and
\(H_L\le R^{2\theta/3}\). Each predictor is an actual bounded
function of the retained spins in its finite halo; it may depend
on the specified action and original graph. This construction
does not supply a numerically efficient evaluation algorithm.

Use the physical field and Hilbert space \(\mathcal E\) of
[MPA13--MPA17][MPA] and [MIA22--MIA23][MIA], with the original critical
reference normalization:

\[
 \begin{split}
 X_R&=c_R\sum_{x\in\mathbb Z^3}\sigma_x\delta_{x/R},\qquad
 c_R^{-2}\ge c R^{13/3},\\
 X_R^{\rm halo}(\tau)
      &=c_R\sum_{x\in\mathbb Z^3}
                        m_x^{[h_R]}(\tau)\delta_{x/R},\\
 \sup_\tau\left\|
      K^{\tau,U_R}X_R-X_R^{\rm halo}(\tau)\right\|_{\mathcal E}
      &\le C c_R R^3 R^{-2}\le C R^{-7/6},\\
 \|X_R-X_R^{\rm halo}(\tau)\|_{L^p(\mu^{U_R};\mathcal E)}
      &\le C_p\left(R^{-(2-\theta)/3}+R^{-7/6}\right)
                    \quad(1\le p<\infty).
 \end{split}
 \tag{QSL28}
\]

The deterministic estimate uses
\(\sum_x\|\delta_{x/R}\|_{\mathcal E}\le C R^3\), the
weighted Hilbert point-evaluation estimate used in these physical
coordinates. The first term in the last line is the all-field
conditional-noise estimate MPA14, since QSL14 also gives
\(\|\operatorname{Cov}(\sigma)\|\le H_L/(1-q_R)\).
The last term is the deterministic halo replacement. These are
couplings under the exact changed retained law, and imply the
corresponding bounded-Lipschitz field-law comparison. They supply
neither uniform unconditional moments nor tightness of an
arbitrary family of changed priors.

The same local predictor works for real-source experiments under
one specified prior. For a bounded physical real-source ball put
\[
 S=X_R(f),\quad B=(K^{\tau,U_R}X_R)(f),\quad
 B_{\rm halo}=X_R^{\rm halo}(\tau)(f),\quad
 |B-B_{\rm halo}|\le\varepsilon_R=C_fR^{-7/6}.
\]
The all-field conditional variance parameter obeys
\(v_f\le C_f H_LR^{-4/3}\). MPA15--MPA16, followed by this
deterministic record-function replacement, give

\[
 \begin{split}
 -\varepsilon_R
  &\le\log\mu^{U_R}e^S
          -\log\nu^{\mathcal A_R}e^{B_{\rm halo}}
                  \le v_f/2+\varepsilon_R,\\
 d_{\rm TV}\left(
   \frac{e^S\mu^{U_R}}{\mu^{U_R}e^S},
   \frac{e^{B_{\rm halo}}\mu^{U_R}}
        {\mu^{U_R}e^{B_{\rm halo}}}\right)
  &\le\min\{1,\sqrt{v_f/2}+(e^{2\varepsilon_R}-1)/2\}.
 \end{split}
 \tag{QSL29}
\]

For the second line, first compare S with B by MPA16; the
normalized density ratio of the B and \(B_{\rm halo}\) source
laws then lies in \([e^{-2\varepsilon_R},e^{2\varepsilon_R}]\).
Every normalizer and the changed zero-source prior are retained.
This is not a comparison between different critical theories.

## 9. Scope and the next issue

QSL13 closes an entrywise spatial covariance majorant for a signed
quadratic action under a weighted absolute budget. QSL17 and
QSL22 pay the complete physical cross-pair response, and QSL27
replaces the exact conditional mean by a function of a
mesoscopic halo. Those conclusions repair the missing spatial
information in the operator-only block statement of MPA, for the
geometric network subclass in QSL23.

The result deliberately retains several distinctions:

* QSL2 and its fixed-period exponential constants inherit the
  stated RT/HF premises; this note does not remove those dependencies.
* The exact conditional action and retained prior are kept. A large
  quadratic trace is allowed, but a spatial absolute budget is still
  paid.
* Arbitrary bounded-operator block matrices remain in MPA's
  covariance class. Bounded degree without geometric control does
  not place them in the distance-local class here.
* Hidden uniqueness and retained quasilocality do not imply a
  small retained Dobrushin norm, uniqueness of the full critical
  law, an O1 identification, or a conformal scaling limit.
* The pin comparison uses record-independent pair couplings. A
  record-dependent pair matrix or a general multispin base needs
  additional action-variation control.
* A common record-only tilt leaves the hidden reconstruction
  estimates unchanged, when its normalizer exists. Its own
  influence must be added before asserting the retained log-odds
  bound QSL22.

One next route is to combine this spatial comparison with a
complete small multispin neighborhood, paying the latter's
non-affine pin variation explicitly. Another is to identify a
calibrated retained action for which the new halo predictor has a
closed scaling description. Neither step is established here.
The original full critical conformal-limit target remains open.

## Sources

[RT]: robust-terminal-kernels.md
[HF13]: heatbath-observable-quotient.md
[AGA]: auxiliary-gaussian-actions.md
[MPA]: microscopic-pair-action-closure.md
[MIA]: mesoscopic-interaction-actions.md
[B]: https://cims.nyu.edu/~bauerschmidt/teaching/darmstadt2018/darmstadt.pdf

* [RT, sections 1 and 5--7][RT]: the original fixed-terminal
  majorant, its all-field/further-pin scope, and the inherited
  exploratory dependencies.
* [HF13 and its discussion][HF13]: the adopted hidden-mass input;
  this note does not independently establish its current-surgery
  or periodic-sharpness premises.
* [AGA]: exact auxiliary mixtures and the operator covariance
  closure over the actual correlated kernel.
* [MPA, sections 2--6][MPA]: the microscopic diagonal identity,
  full retained action, signed block representation, and physical
  reconstruction under the changed prior.
* [MIA]: original normalized block variance and physical
  Hilbert-coordinate inputs.
* Roland Bauerschmidt, [A short course on spin systems][B],
  section 1.4, Theorem 1.15 and equations (1.42)--(1.48):
  the primary covariance/Dirichlet-form and uniform-convexity
  framework. QSL7--QSL13 give the spatial semigroup derivation
  needed here in full. The later Gaussian spin representation in
  section 2.3.1 also explains the standard microscopic diagonal
  freedom used in MPA.
