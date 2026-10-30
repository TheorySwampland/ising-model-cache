# Signed pair actions through the exact Ising diagonal freedom

Date: 2026-10-29, America/Los_Angeles. Seventeenth exploration batch.
Starting main: 6a41cfee1244e2ca767db896370cc0484056e14f.
Status: author derivation with the inherited RT/HF terminal-kernel
premise; not independently reviewed. No literature-priority claim.

## 1. Result and distinction from the previous action class

The auxiliary Gaussian argument in [AGA] preserves all-field
conditional covariance under a positive quadratic tilt when an
operator budget is below one. Its total curvature trace can diverge.
For the actual Ising spins, a diagonal quadratic term is constant.
This gives an exact extension to **signed microscopic pair actions**.
The action and its retained marginal are kept in full.

In particular, an arbitrary finite signed pair perturbation with
matrix J is admitted if a diagonal D can be chosen so that
\(A=J+D\succeq0\) and \(H_L\|A\|<1\). Here \(H_L\) is the inherited
all-record, all-field hidden covariance constant. A sufficient
condition is \(2H_L\|J\|<1\). Neither the number of spins nor
\(\operatorname{Tr}(H_LA)\) occurs in this condition. A small actual
nearest-neighbor thermal perturbation is included, with the simple
sufficient budget \(12H_L|\epsilon|<1\).

The same construction extends the positive block-quadratic class in
[AGA] to **every signed quadratic form of disjoint variance-normalized
block sums with bounded operator norm**. The diagonal is added to the
microscopic spin matrix, where it is constant; it is not added to the
block coordinate matrix. Consequently any polynomial block radius
\(r=R^\theta\), \(0<\theta<1\), admits a growing retained period and a
diverging number of signed interacting blocks. This covariance/action
representation does not give STA's small-TV tangent approximation.

These results concern exact conditional actions over the original
critical Ising prior, or a declared RT-admissible base. They do not
make an untuned thermal perturbation critical, compare the resulting
retained priors, or close the generated multispin critical action under
spatial rescaling.

## 2. Actual kernel and finite pair action

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\) be the original model, fix
\(P=L\mathbb Z^3\), and write its actual disintegration as
\(\mu(d\sigma)=\nu(d\tau)K^\tau(d\sigma)\), with \(\tau=\sigma|_P\).
We use [RT1--RT2 and RT18--RT23][RT], retaining [HF13]'s exploratory
dependencies. In particular, for every further real finitely supported
field h, every finite hidden coordinate set, and every signed vector u,
\[
 \operatorname{Var}_{K^\tau_h}\!\left(\sum_{x\notin P}u_x\sigma_x\right)
       \le H_L\sum_{x\notin P}u_x^2 .
 \tag{MPA1}
\]
Finite hidden graphs, additional pins, and the stated infinite hidden
kernel are allowed. This is an operator bound supplied by the inherited
kernel theorem, not a signed-direction interpretation of the public
Ding--Song--Sun entrywise inequality.

Let W be a finite set of original sites, \(I=W\cap P\), and
\(B=W\setminus P\). A real symmetric pair matrix J on W, an arbitrary
linear field \(\ell\), and a constant define
\[
 \begin{split}
 U(\sigma)&=\tfrac12\sigma_W^{\mathsf T}J\sigma_W
                       +\ell^{\mathsf T}\sigma_W+c,\\
 U(\sigma)&=\tfrac12\sigma_B^{\mathsf T}J_{BB}\sigma_B
                       +b_\tau^{\mathsf T}\sigma_B+c_\tau,\\
 b_\tau&=\ell_B+J_{BI}\tau_I,\qquad
 c_\tau=c+\ell_I^{\mathsf T}\tau_I+
                         \tfrac12\tau_I^{\mathsf T}J_{II}\tau_I .
 \end{split}
 \tag{MPA2}
\]
No sign, range, sparsity, translation invariance, or smallness
restriction is imposed on the retained-only part or the cross part.
They are respectively an exact retained potential and an exact
record-dependent linear field. Constants from diagonal entries of J
may be included in c; both conventions below give the same law.

At this finite W, \(\mu^U=e^U\mu/\mu e^U\) is a specified finite-region
tilt of the original infinite-volume critical state. Its normalizer is
finite. This definition requires no new infinite-volume state choice.
For a sequence \(W\uparrow\mathbb Z^3\), no existence or uniqueness of
the unconditional limiting changed state is inferred.

## 3. Exact Gaussian lift and its covariance

Choose a real diagonal matrix D on B with
\[
 A=J_{BB}+D\succeq0,\qquad
 q=H_L\|A\|<1,\qquad
 \tfrac12\sigma_B^{\mathsf T}J_{BB}\sigma_B
     =\tfrac12\sigma_B^{\mathsf T}A\sigma_B-\tfrac12\operatorname{Tr}D .
 \tag{MPA3}
\]
The last identity uses \(\sigma_x^2=1\) exactly. No continuous-spin
or normalized-block version of that identity is asserted.

Put \(F_\tau(p)=\log K^\tau e^{p\cdot\sigma_B}\), let \(\gamma_B\)
be standard Gaussian measure on \(\mathbb R^B\), and retain
\[
 \begin{split}
 \mathcal A_\tau
    &=\log K^\tau e^U\\
    &=c_\tau-\tfrac12\operatorname{Tr}D+
        \log\int\exp F_\tau(b_\tau+A^{1/2}y)\,\gamma_B(dy),\\
 \pi_\tau(dy)
    &=\frac{\exp F_\tau(b_\tau+A^{1/2}y)\,\gamma_B(dy)}
            {\int\exp F_\tau(b_\tau+A^{1/2}z)\,\gamma_B(dz)},\\
 K^{\tau,U}
    &=\int K^\tau_{b_\tau+A^{1/2}y}\,\pi_\tau(dy).
 \end{split}
 \tag{MPA4}
\]
These are full identities, including the Gaussian normalizer and the
diagonal constant. They remain valid for singular A, because a
standard Gaussian and its square root are used; no \(A^{-1}\) appears.
All integrals are finite for finite Ising coordinate sets. The Gaussian
posterior potential has Hessian
\[
 \nabla^2 V_\tau(y)=I-A^{1/2}C_\tau(y)A^{1/2}
              \succeq I-H_LA\succeq(1-q)I,
 \quad
 C_\tau(y)=\operatorname{Cov}_{K^\tau_{b_\tau+A^{1/2}y}}(\sigma_B).
 \tag{MPA5}
\]
This is the positive auxiliary mixture mechanism in [AGA]. The
classical inverse-Hessian Brascamp--Lieb variance inequality used
there is recorded in [BL], equation (1.3). Gaussian auxiliary
representations with diagonal freedom for fixed-length spins are
standard; [B], section 2.3.1, is one explicit source. The extension here
uses the actual correlated terminal kernel in place of a product
single-spin prior.

For clarity, the covariance step is given explicitly. For a finite
hidden vector X containing \(\sigma_B\), let T select B, and write C
for its covariance under the relevant linearly tilted base kernel.
For a scalar \(u\cdot X\), total covariance and Brascamp--Lieb give
\[
 \begin{split}
 \operatorname{Var}_{K^{\tau,U}}(u\cdot X)
 &\le E_{\pi_\tau}\,u^{\mathsf T}
 \left[
 C+CT^{\mathsf T}A^{1/2}
 (I-A^{1/2}TCT^{\mathsf T}A^{1/2})^{-1}
 A^{1/2}TC
 \right]u .
 \end{split}
 \tag{MPA6}
\]
The derivative of the conditional mean is \(A^{1/2}TCu\).
It is essential to keep the variable C in the posterior Hessian
before combining the two terms.

Here is the needed matrix monotonicity without any commuting
assumption. Set \(M=T^{\mathsf T}AT\). For positive definite C the
bracket in MPA6 is \((C^{-1}-M)^{-1}\). If \(0<C\preceq H_LI\),
then \(C^{-1}-M\succeq H_L^{-1}I-M>0\), so inverse order gives
the bound \((H_L^{-1}I-M)^{-1}\). Singular C follows by replacing
C by \(C+\eta I\), taking \(\eta\downarrow0\), and using the
continuous square-root/resolvent expression. Equivalently this is
the monotonicity established in [AGA] for a general S. Hence
\[
 \boxed{\quad
 \operatorname{Cov}_{K^{\tau,U}}(X)
 \preceq H_L(I-H_L T^{\mathsf T}AT)^{-1}
 \preceq H'_L I,\qquad H'_L=\frac{H_L}{1-q}.
 \quad}
 \tag{MPA7}
\]
The first bound retains the improved directions outside the span of
the added pair action. It is a covariance upper bound, not a claim
that their actual covariance entries stay unchanged.

An additional real field only changes the base linear background
in MPA4. Thus MPA7 holds after every further real linear tilt,
uniformly in the original record and the background field. Finite
coordinate approximations pass to the inherited infinite hidden
kernel, since U is a bounded function of finitely many spins and
the tested coordinates are finite. Absolutely summable physical
fields then follow by bounded convergence at a fixed mesh.

## 4. Choosing the diagonal and the microscopic thermal direction

The most direct choice is \(D=\|J_{BB}\|I\), which gives
\[
       A\succeq0,\qquad \|A\|\le2\|J_{BB}\|,
       \qquad q\le2H_L\|J_{BB}\|.
 \tag{MPA8}
\]
A more economical finite-dimensional budget is
\[
 \begin{split}
 d_*(J)&=\min\{t:\ D\text{ diagonal},\
                              0\preceq J+D\preceq tI\},\\
 H_Ld_*(J_{BB})&<1 .
 \end{split}
 \tag{MPA9}
\]
This is a finite semidefinite optimization, not a computational
certificate claimed to have been evaluated. The minimum is attained:
after removing the fixed diagonal of J, feasible D has each diagonal
entry in \([0,t]\), and a minimizing sequence is compact for bounded t.
For zero-diagonal J, the scalar shift
\(D=-\lambda_{\min}(J)I\) gives
\(d_*(J)\le\lambda_{\max}(J)-\lambda_{\min}(J)\).
Also \(D_{xx}=\sum_y|J_{xy}|\) works, because its quadratic form
is a sum of \(|J_{xy}|(u_x+\operatorname{sgn}(J_{xy})u_y)^2\);
then \(d_*(J)\le2\max_x\sum_y|J_{xy}|\).

There is an exact answer on a bipartite support, including every
nearest-neighbor cubic-lattice subgraph, with arbitrarily signed
edge weights:
\[
                   d_*(J)=2\|J\| \qquad(J_{xx}=0,\ J\text{ bipartite}).
 \tag{MPA10}
\]
Indeed let E be the diagonal bipartition involution, so \(EJE=-J\),
and choose a unit eigenvector u with \(Ju=\rho u\),
\(\rho=\|J\|\). The spectrum is symmetric. If
\(0\preceq J+D\preceq tI\), positivity on Eu gives
\(u^{\mathsf T}Du\ge\rho\), whereas the upper bound on u gives
\(t\ge\rho+u^{\mathsf T}Du\ge2\rho\).
The scalar shift \(D=\rho I\) attains equality. This calculation
prevents an artificial gain from optimizing a nonconstant diagonal
on the nearest-neighbor thermal direction.

For the actual finite-region thermal action
\[
 U_\epsilon(\sigma)=
          \epsilon\sum_{\{x,y\}\in E(W),\,|x-y|_1=1}\sigma_x\sigma_y,
 \qquad
 q\le12H_L|\epsilon|,\qquad
 H'_L\le\frac{H_L}{1-12H_L|\epsilon|},
 \tag{MPA11}
\]
use the matrix with off-diagonal entry \(\epsilon\) on each listed
edge. Its hidden restriction has operator norm at most \(6|\epsilon|\).
Edges incident to retained sites are kept as the fields and
retained action in MPA2. Both signs of epsilon are admitted within
the stated budget. The proof does not require the changed pair
interaction to be ferromagnetic.

MPA11 is a conditional covariance neighborhood. Unlike [RT], it
does not supply exponential quasilocality or a spatial pin-coupling
estimate for arbitrary long-range J. Unlike [STA], it does not give
small full-configuration TV to a single linear kernel. Those are
different conclusions with different required inputs.

## 5. Complete changed prior and conditional physical sources

The exact joint law and retained law are
\[
 \mu^U(d\tau,d\sigma)=\nu^{\mathcal A}(d\tau)K^{\tau,U}(d\sigma),
 \qquad
 \nu^{\mathcal A}(d\tau)=
       \frac{e^{\mathcal A_\tau}\nu(d\tau)}{\nu e^{\mathcal A}} .
 \tag{MPA12}
\]
Equivalently one can keep y as an auxiliary coordinate with joint
law \(\nu^{\mathcal A}(d\tau)\pi_\tau(dy)
K^\tau_{b_\tau+A^{1/2}y}(d\sigma)\).
The conditional posterior is strongly log-concave. The joint
record/auxiliary law is not asserted to be log-concave, or close
to its untilted counterpart. The whole auxiliary integral in
MPA4 is retained even when it has a volume-order logarithm.

Use the original reference normalization and physical Hilbert space
from [NMT] and [MIA]:
\[
 X_R=c_R\sum_x\sigma_x\delta_{x/R}\in\mathcal E,\qquad
 \mathcal E=\{f:\langle z\rangle^4f\in H^2(\mathbb R^3)\}^*,
 \quad c_R^{-2}=
 \mu\left(\sum_x f_0(x/R)\sigma_x\right)^2\ge cR^{13/3}.
 \tag{MPA13}
\]
The bump \(f_0\ge0\) is fixed. The lower bound and evaluation
estimate are the already adopted original-model inputs in
[MIA22--MIA23][MIA]. Normalization is not recomputed under the changed
prior without an additional argument.

Let \(m_\tau^U=K^{\tau,U}X_R\) be the **exact** changed conditional
mean. From MPA7 at all real fields, integrate the log-partition
Hessian and use the Hilbert Gaussian-integral argument of [NMT]:
\[
 \begin{split}
 S_X^U&=H'_L c_R^2
                \sum_{x\notin P}\delta_{x/R}\otimes\delta_{x/R},\\
 D_X^U&=\operatorname{Tr}S_X^U\le C H'_L R^{-4/3},\\
 \sup_\tau K^{\tau,U}\|X_R-m_\tau^U\|_{\mathcal E}^p
                           &\le C_p(D_X^U)^{p/2}\quad(1\le p<\infty).
 \end{split}
 \tag{MPA14}
\]
These estimates do not assume unconditional moments of \(m_\tau^U\).
At each fixed R all the sampled Hilbert sums are deterministically
bounded; the limits and integrability assertions used here are
therefore well-defined even if U grows with R.

For a real f, put \(S=X_R(f)\), \(B=m_\tau^U(f)\), and
\(v_f=\langle f,S_X^Uf\rangle\). Pointwise conditional Jensen and
the centered exponential bound give the complete normalizer estimate
\[
 0\le \log\mu^U e^S-\log\nu^{\mathcal A}e^B
                                      \le\tfrac12 v_f .
 \tag{MPA15}
\]
For completeness, the associated full-configuration source experiments
also have a direct bound at every finite \(v_f\), not just \(v_f\le1\).
Let \(P_1=e^S\mu^U/\mu^Ue^S\) and
\(P_0=e^B\mu^U/\mu^Ue^B\). Write \(Y=S-B\).
Under \(P_0\), the conditional law at a record is still
\(K^{\tau,U}\), so \(E_{P_0}Y=0\). Under \(P_1\), the conditional
expectation of Y is
\(\partial_t\log K^{\tau,U}e^{tY}|_{t=1}\), which lies in
\([0,v_f]\): it starts at zero and its derivative is a variance
bounded by \(v_f\), by the all-field version of MPA7. Consequently
\[
 \begin{split}
 D(P_1\Vert P_0)+D(P_0\Vert P_1)
       &=E_{P_1}Y-E_{P_0}Y\le v_f,\\
 \|P_1-P_0\|_{\rm TV}&\le\min\{1,\sqrt{v_f/2}\}.
 \end{split}
 \tag{MPA16}
\]
The entropy identity retains both exact normalizers; the displayed
TV bound uses Pinsker and \(D(P_1\Vert P_0)\le v_f\).
This is a comparison of two sources under the same changed prior.
It is not a comparison of \(\mu^U\) with the original \(\mu\).

Using the actual joint law in MPA12 couples \(X_R\) directly to
\(m_\tau^U\), giving
\[
 d_{\rm BL}\bigl(\operatorname{Law}_{\mu^U}(X_R),
                \operatorname{Law}_{\nu^{\mathcal A}}(m_\tau^U)\bigr)
                 \le C\sqrt{H'_L}\,R^{-2/3}.
 \tag{MPA17}
\]
For any further common record-only tilt for which the normalizers
exist, MPA14--MPA17 remain valid. No global Gaussian envelope,
uniform complex-source envelope, or tightness for the arbitrary
changed prior is concluded from these conditional estimates.

## 6. Signed quadratic block networks: every positive polynomial radius

Take disjoint r-cubes \(B_b\) in an R-scale region, with
\(m\asymp(R/r)^3\), and use their actual original critical variance
\(W_r=\mu(\sum_{x\in B_r}\sigma_x)^2\).
The adopted bound is
\(W_r\asymp r^3\chi(r)\), \(\chi(r)\ge cr^{4/3}\).
Let T be the microscopic-to-block map,
\[
 Z_b=W_r^{-1/2}\sum_{x\in B_b}\sigma_x,\qquad Z=T\sigma,\qquad
 \|T\|^2=\frac{r^3}{W_r},\qquad
 V(Z)=\ell\cdot Z+\tfrac12 Z^{\mathsf T}BZ,\quad B=B^{\mathsf T},
 \quad \|B\|\le k .
 \tag{MPA18}
\]
No positivity of B is needed. A bounded-degree quadratic interaction
network is one example; an arbitrary dense symmetric B with the
stated operator bound is also admitted.

The exact microscopic pair matrix is \(J=T^{\mathsf T}BT\), including
its constant diagonal. Its hidden restriction is
\(J_{\rm hid}=T_{\rm hid}^{\mathsf T}BT_{\rm hid}\), hence
\[
 \|J_{\rm hid}\|\le k\,\frac{r^3}{W_r},\qquad
 q\le2kH_L\,\frac{r^3}{W_r}
          \le C k H_L r^{-4/3}.
 \tag{MPA19}
\]
The term \(\ell\cdot Z\) and all retained contributions are incorporated
exactly as in MPA2. Apply MPA3 to the microscopic spins, adding
\(\|J_{\rm hid}\|I\) there. The resulting diagonal contribution
is a constant even though the block-diagonal action
\(\sum_b Z_b^2\) is not constant. This is why MPA19 genuinely
extends [AGA]'s positive block-quadratic result to signed B.

Fix \(r(R)=\lfloor R^\theta\rfloor\), \(0<\theta<1\). Set
\(L_j=2^j\), choose an increasing finite envelope
\[
 W_j^*\ge 1+2^j+\max_{i\le j}H_{L_i},\qquad
 j(R)=\max\{j:W_j^*\le R^{2\theta/3}\},\qquad L(R)=L_{j(R)}.
 \tag{MPA20}
\]
The finitely many small R can be assigned the first period. Then,
along every sufficiently large real R,
\[
 \begin{split}
 L(R)&\longrightarrow\infty,\qquad
 L(R)/r(R)\le C R^{-\theta/3}\longrightarrow0,\\
 q_R&\le CkR^{-2\theta/3}\longrightarrow0,\qquad
 H'_L\le(1+o(1))H_L,\\
 D_X^U&\le C R^{-4/3+2\theta/3}\longrightarrow0,\qquad
 m\asymp R^{3(1-\theta)}\longrightarrow\infty .
 \end{split}
 \tag{MPA21}
\]
Thus the exact conditional covariance and physical reconstruction
hold for a diverging number of signed interacting blocks at every
positive polynomial radius. The field BL bound is
\(O(R^{-2/3+\theta/3})\); on a bounded physical real-source ball
the complete log-normalizer and symmetric-entropy bounds are
\(O(R^{-4/3+2\theta/3})\).
These are reconstruction errors under the exact changed retained
law, not distances between distinct critical field laws.

No polynomial growth estimate on \(H_L\) was used: MPA20 is a
diagonal selection from the finite period constants. It may choose
a very slowly growing period. The microscopic auxiliary dimension
can be the volume of all blocks, and its total quadratic trace
can diverge. Therefore the conclusion does not assert the
vanishing full-law tangent approximation proved in MIA under
the stronger \(9/13<\theta<1\) trace budget.

## 7. Combining actual microscopic pairs with block nonlinearities

Both action types can be present simultaneously. If \(J_0\) is an
additional arbitrary microscopic pair matrix on the union of sites,
then the total quadratic matrix and a sufficient budget are
\[
 J_{\rm tot}=J_0+T^{\mathsf T}BT,\qquad
 q_{\rm tot}\le
       2H_L\left(\|(J_0)_{\rm hid}\|+k\,r^3/W_r\right)<1 .
 \tag{MPA22}
\]
All cross and retained terms remain exact. In particular the actual
finite-region thermal action can be combined with every signed
quadratic block network:
\[
 q_{\rm tot}\le12H_L|\epsilon|+
                         CkH_L r^{-4/3}.
 \tag{MPA23}
\]
For \(\epsilon_R=R^{-\alpha}\), \(\alpha>0\), choose the envelope
cutoff in MPA20 to be \(R^\eta\), where
\(\eta=\min\{\alpha/2,\,2\theta/3\}>0\).
Then \(q_{\rm tot}\to0\), \(L/r\to0\), and
\(D_X^U=O(R^{-4/3+\eta})\to0\), while the microscopic thermal
action itself need not have a small total oscillation. A fixed
nonzero thermal coefficient may be used at any fixed period whose
budget is satisfied; no growing-period conclusion for fixed
epsilon follows from the available \(H_L\).

After a signed pair tilt satisfying \(q\le q_0<1\), the full-field
covariance hypothesis for STA is available with \(H'_L\) in place
of \(H_L\). Consequently an additional arbitrary \(C^{1,1}\)
block potential W with \(\operatorname{Lip}(DW)\le k\) can be
treated by STA/MIA whenever
\[
 \delta_{\rm add}
       =k\,\operatorname{Tr}S_{\rm block}^{U}
       \le Ck\,\frac{H_L}{1-q_0}\,\frac{m}{\chi(r)}
                                  \longrightarrow0 .
 \tag{MPA24}
\]
This is a genuine mixed action class: the potentially extensive
microscopic signed-pair action is kept exactly, and only the
additional nonlinear active trace is required to be small.
The actual prior after the pair tilt replaces the base prior in
STA's disintegration. All gradients, full linear partition
functions, and retained tilts are retained as prescribed there.
No unconditional moment envelope of that base is needed.
Alternatively, AGA's uniformly convex latent-action class can
be added with its own operator budget, retaining its integral.

For a finite list of pair increments one may always combine their
matrices first and apply MPA3 to the total. This respects cancellations
and avoids a separate error for each integration step. A conservative
successive scalar bound is
\[
 H_{\rm final}\le
       \frac{H_L}{1-H_L\sum_j\|A_j\|},
 \qquad H_L\sum_j\|A_j\|<1,
 \tag{MPA25}
\]
where each \(A_j=J_j+D_j\succeq0\) acts on the same hidden spin
space (zero-extended when necessary). It follows by iterating
\(H_{\rm new}^{-1}\ge H_{\rm old}^{-1}-\|A_j\|\).
This is a conditional covariance calculation at a fixed terminal
record. It does not identify an autonomous spatial renormalization
map or control a changed retained marginal.

## 8. The retained and critical gates remain explicit

The exact total covariance decomposition illustrates what is still
unpaid. For a physical scalar source S,
\[
 \operatorname{Var}_{\mu^U}(S)
   =E_{\nu^{\mathcal A}}\operatorname{Var}_{K^{\tau,U}}(S)
       +\operatorname{Var}_{\nu^{\mathcal A}}(K^{\tau,U}S).
 \tag{MPA26}
\]
The first term is controlled by MPA7. The second contains the
changed retained law, thermal response, and long-wavelength field.
It can be large even when \(q=0\): choose U to depend only on two
retained spins. Their joint law changes, while every conditional
hidden kernel is identical and the quadratic hidden budget is zero.
Thus the new operator closure cannot on its own imply a distance
contraction between full priors.

For an actual differentiable interaction path \(U_t\), the exact
retained score is
\[
       \partial_t\mathcal A_{t,\tau}
               =K^{\tau,U_t}(\partial_tU_t).
 \tag{MPA27}
\]
The complete nonlinear log integral in MPA4 does not bound the
macroscopic response of this record function. In particular,
admitting the original microscopic energy as a small pair
perturbation does not prove its calibrated critical shape response
small. The time/block-response quotients [TQ] and [TBS] address that
separate question and still retain a filtered slow response.

The immediate useful extension is therefore precise: the lack of
a small **microscopic trace** is no longer a covariance obstruction
for signed pair actions. The unresolved action obstacles are the
complete generated higher-spin terms, the evolution of the exact
record-dependent action, and actual critical calibration/state
selection. A block quadratic form need not be local after the
microscopic Gaussian lift, and MPA7 supplies no missing spatial
locality theorem. Full real-mesh uniqueness, fixed pure-power
normalization, strict transverse contraction O1, and the complete
conformal-limit target remain open.

## Sources and lineage

- [AGA], this batch: exact auxiliary mixtures, inverse-Hessian
  covariance transfer, and positive block/convex latent actions.
- [RT18--RT23][RT] and [HF13]: inherited actual hidden covariance
  hypothesis, with its exploratory current-surgery and periodic
  sharpness dependencies unchanged.
- [STA] and [MIA]: previous-batch self-consistent action and
  trace-small nonlinear block class; original physical normalization.
- [BL], equation (1.3): classical inverse-Hessian Brascamp--Lieb
  variance inequality. It is used only on the finite-dimensional
  strongly log-concave auxiliary posterior.
- [B], section 2.3.1: standard Hubbard--Stratonovich representation
  and diagonal freedom for fixed-length spins. The matrix,
  disintegration, schedules, and scope calculations above are
  written out here; no novelty claim is made for the transform.

[AGA]: auxiliary-gaussian-actions.md
[RT]: robust-terminal-kernels.md
[HF13]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-hidden-flow.md
[STA]: self-consistent-terminal-actions.md
[MIA]: mesoscopic-interaction-actions.md
[NMT]: nonlinear-macroscopic-tilts.md
[TQ]: thermal-response-quotient.md
[TBS]: thermal-block-semigroup.md
[BL]: https://webusers.imj-prg.fr/~dario.cordero/Docs/articles/Carlen_CE_Lieb_IHP.pdf
[B]: https://cims.nyu.edu/~bauerschmidt/teaching/math253x/spin.pdf
