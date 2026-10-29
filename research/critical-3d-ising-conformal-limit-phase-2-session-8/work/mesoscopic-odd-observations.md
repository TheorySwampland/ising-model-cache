# Mesoscopic odd observations with algebraic whole-field error

Date: 2026-10-29, America/Los_Angeles. Fourteenth exploration batch.
Starting main: 2b532354e5aa6f78bc9cc850e06634421e28062e.
Status: author derivations using the inherited inputs below;
not independently reviewed or formally verified. No priority claim.

## 1. The growing-support question and the model

[AO] and [OSC] identify fixed local odd observables and controlled
quasilocal classes. Their generic endpoint argument does not give
an algebraic bound when a block grows polynomially with the
observation scale. This note proves such a bound for a specified
class of smooth functions of positive block averages. The
additional structure is the positive averaging kernel and a
controlled absolute Taylor derivative.

The law is either the original critical nearest-neighbor Ising
free state, with field denoted by phi, or the actual critical
quartic free state at a fixed g>0. For the uniform statements
take g in [g0,infinity], g0>0, adjoining the original Ising law
at infinity as in [CQ]. Each law retains its own actual
correlation G and variance normalization. No comparison of
the macroscopic laws of different priors is made.

The adopted inputs are nonnegative correlations, translation
invariance, the physical repeated-label Wick inequality, the
physical Gaussian source bound, and the critical infrared upper
bound. [QMC], [PR], [OSC] and [CQ] state these inputs at the
required scopes. In particular,
\[
 0\le\mu\prod_{i=1}^{2m}\phi_{z_i}
 \le \sum_{\pi\ {\rm pairing}}\prod_{\{i,j\}\in\pi}G(z_i,z_j),
 \qquad
 G(z)\le {C\over1+|z|}.
 \tag{MBO1}
\]
Repeated labels are allowed. Constants in the last bound can be
taken uniform on [g0,infinity], using CQ's positive critical
coupling corridor and its uniform moment bound. These are
inherited physical statements, not a Gaussian approximation to
the law.

Use the fixed nonnegative compact reference profile f0 of [LD],
positive on a neighborhood of a unit cube, and set
\[
 V_R=\mu\left(\sum_x f_0(x/R)\phi_x\right)^2,\quad
 c_R=V_R^{-1/2},\quad
 \Phi_R^\phi(f)=c_R\sum_x f(x/R)\phi_x .
 \tag{MBO2}
\]
The scalar c_R in this note is only a normalization. It is
unrelated to CI's physical/own-sign coefficient c_g.
All limits are through real R tending to infinity.

Let p be a finitely supported probability on the lattice, and
write
\[
 M_x=\sum_zp(z)\phi_{x+z},\qquad
 Q(x,y)=\mu(M_xM_y),\qquad v=Q(x,x).
 \tag{MBO3}
\]
The kernel is nonnegative. Summing MBO1 against its coefficients
gives exactly the Wick bound with covariance Q for every mixed
moment of the M variables. Let Z_x be an auxiliary centered
Gaussian family with that covariance. It is used only as a
moment majorant.

## 2. A polynomial comparison followed by a Gaussian rotation

Let
\[
 r(t)=\sum_{k\ge1}a_{2k+1}t^{2k+1},\qquad
 r_{\rm abs}(t)=\sum_{k\ge1}|a_{2k+1}|t^{2k+1}.
 \tag{MBO4}
\]
First take a polynomial and finitely supported real w. For
every even integer q>=2, expand the q-th power, take absolute
values of its coefficients and apply MBO1. Term by term,
\[
 \left\|\sum_xw_xr(M_x)\right\|_{L^q(\mu)}
 \le
 \left\|\sum_x|w_x|r_{\rm abs}(Z_x)\right\|_{L^q(\gamma_Q)} .
 \tag{MBO5}
\]
Every remaining Gaussian moment has a nonnegative Wick
expansion, since Q is nonnegative. The physical model is not
assumed to satisfy a Gaussian functional inequality.

Here is the elementary Gaussian estimate needed on the right.
Let Z' be an independent copy of Z, and put
\[
 Z_\theta=Z\cos\theta+Z'\sin\theta,\qquad
 Y_\theta=-Z\sin\theta+Z'\cos\theta .
\]
For every theta, these two Gaussian vectors are independent,
each with covariance Q. For a smooth centered F,
conditional Jensen, integration from 0 to pi/2, and Minkowski
give
\[
 \begin{split}
 \|F(Z)\|_q
 &\le \|F(Z)-F(Z')\|_q\\
 &\le {\pi\over2}\|N(0,1)\|_q
       \left\|(\nabla F(Z)^TQ\nabla F(Z))^{1/2}\right\|_q .
 \end{split}
 \tag{MBO6}
\]
The second step conditions the scalar product with Y_theta
on Z_theta. This derivation also handles singular Q by a
finite Gaussian linear representation.

Apply it to the odd, hence centered, function
\(F(Z)=\sum_x|w_x|r_{\rm abs}(Z_x)\).
All entries of Q are nonnegative. Hölder and Minkowski give
\[
 \begin{split}
 \left\|\nabla F^TQ\nabla F\right\|_{q/2}
 &\le\sum_{x,y}|w_xw_y|Q(x,y)
       \|r_{\rm abs}'(Z_x)r_{\rm abs}'(Z_y)\|_{q/2}\\
 &\le \|r_{\rm abs}'(\sqrt v\,N)\|_q^2
                    \sum_{x,y}|w_xw_y|Q(x,y).
 \end{split}
 \tag{MBO7}
\]
Thus, for even q,
\[
 \boxed{\quad
 \left\|\sum_xw_xr(M_x)\right\|_q
 \le C\sqrt q\, B_q(v;r)
       \left(\sum_{x,y}|w_xw_y|Q(x,y)\right)^{1/2},
 \quad
 B_q(v;r)=\|r_{\rm abs}'(\sqrt v\,N)\|_q .
 \quad}
 \tag{MBO8}
\]
For a non-even fixed p, take any even q>=max(p,2).
The estimate requires no separation of the averaging blocks.
Overlaps and all pairwise collisions are retained.

The same assertion holds for an odd entire series whenever
the absolute derivative in MBO8 is in Lq. Indeed, apply the
polynomial estimate to two partial sums. Their absolute
derivative tails tend to zero in Gaussian Lq by dominated
convergence. This makes the physical sums Cauchy in Lq.
Pointwise convergence of the entire series identifies the
limit. This passage uses a fixed q; it does not exponentiate
an arbitrary unbounded observable.

There is also a useful one-point version. Expanding with one
external physical spin and using the Gaussian Wick identity,
\[
 |\mu(r(M_0)\phi_y)|
 \le B_1(v;r)\sum_zp(z)G(y-z),\qquad
 B_1(v;r)=E\,r_{\rm abs}'(\sqrt v\,N).
 \tag{MBO9}
\]
The derivative is nonnegative. For finite kernels, UD's
fixed-shift ratio and CI's coefficient theorem therefore give
\[
 |\ell(\psi(M_0))-\psi'(0)|\le B_1(v;r),
 \qquad r(t)=\psi(t)-\psi'(0)t,
 \tag{MBO10}
\]
whenever psi is in CI's local envelope class and the displayed
derivative is integrable. In particular, every globally
Lipschitz odd psi has the required local physical envelope.

## 3. Two complete nonlinear families

For lambda>=0 define, with the continuous lambda=0 convention,
\[
 \psi_\lambda^{\sin}(t)={\sin(\lambda t)\over\lambda},
 \qquad
 \psi_\lambda^{\rm erf}(t)=
             \int_0^t e^{-\lambda^2u^2}\,du .
 \tag{MBO11}
\]
Both are odd, have derivative one at zero, and satisfy
\(|\psi_\lambda'(t)|\le1\) and
\(|\psi_\lambda(t)|\le|t|\) on the real line.
For their remainders r=psi-id the exact absolute derivatives are
\[
 (r_{\rm abs}^{\sin})'(t)=\cosh(\lambda t)-1,\qquad
 (r_{\rm abs}^{\rm erf})'(t)=e^{\lambda^2t^2}-1 .
 \tag{MBO12}
\]
Put kappa=lambda^2 v. Gaussian integration gives
\[
 \begin{split}
 B_q(v;r^{\sin})&\le C_q\kappa e^{C_q\kappa},\\
 B_q(v;r^{\rm erf})&\le C_q\kappa
                         \quad\hbox{if }\kappa\le(8q)^{-1}.
 \end{split}
 \tag{MBO13}
\]
For example use
\(\cosh u-1\le \tfrac12u^2e^{|u|}\) and
\(e^u-1\le ue^u\) for u>=0, followed by the ordinary
Gaussian exponential integral. Every fixed q is admissible
eventually along a path kappa tending to zero.

The endpoint coefficient errors have the more explicit bounds
\[
 \begin{split}
 |\ell(\psi_\lambda^{\sin}(M_0))-1|
       &\le e^{\kappa/2}-1,\\
 |\ell(\psi_\lambda^{\rm erf}(M_0))-1|
       &\le(1-2\kappa)^{-1/2}-1
                           \quad(2\kappa<1).
 \end{split}
 \tag{MBO14}
\]
These bounds use actual v; they do not replace it by a
Gaussian prediction. The coefficient need not equal one at
finite block radius.

More generally, the argument works for any odd entire psi
with a common real Lipschitz bound and
\(B_q(v;\psi-\psi'(0){\rm id})\to0\) for every fixed q.
Finite combinations and suitable integrals of the two families
are examples when their displayed derivative budgets are
summable. A claim about every bounded smooth function, a sharp
majority, or a variance-standardized nonlinear block observable
does not follow.

## 4. The field estimate is uniform in block support

Write
\[
 \|f\|_{\mathcal H_j}
       =\|\langle z\rangle^4f\|_{H^j(\mathbb R^3)} .
\]
The inherited absolute-source estimate is
\[
 \left\|c_R\sum_x|f(x/R)|\phi_x\right\|_2
                         \le C\|f\|_{\mathcal H_2}.
 \tag{MBO15}
\]
Its constant can be chosen uniformly in the present family.
One direct explanation is to partition the lattice into cubes
of side comparable with R: each cube sum has covariance norm
bounded by a fixed multiple of sqrt(V_R), by positivity and
the lower bound on f0 in a cube. Translation invariance and
the triangle inequality sum the weighted cube suprema. The
weighted H2 norm bounds those suprema in dimension three.
No critical power or lower susceptibility exponent is used.

Convolution with a nonnegative probability does not increase
this covariance norm:
\[
 \left\|\sum_x|w_x|M_x\right\|_2
 \le \sum_zp(z)
        \left\|\sum_x|w_x|\phi_{x+z}\right\|_2
 =\left\|\sum_x|w_x|\phi_x\right\|_2 .
 \tag{MBO16}
\]
Combining MBO8 and MBO15--MBO16, then exhausting the Schwartz
sum by finite sums, gives
\[
 \left\|c_R\sum_x f(x/R)
         [\psi(M_x)-\psi'(0)M_x]\right\|_p
 \le C_p B_{q(p)}(v;r)\|f\|_{\mathcal H_2},
 \quad q(p)\ {\rm even},\ q(p)\ge\max(p,2).
 \tag{MBO17}
\]
This estimate is independent of the cardinality of supp(p).
It is a special positive-average argument, not a dimension-free
deconvolution theorem for arbitrary local observables.

Suppose now that p is supported in a ball of radius L,
\(\sum_z zp(z)=0\), and 1<=L<=R. Define
\[
 f_{p,R}(u)=\sum_zp(z)f(u-z/R).
\]
The exact linear identity and centered Taylor bound are
\[
 \Phi_R^M(f)=\Phi_R^\phi(f_{p,R}),\qquad
 \|f_{p,R}-f\|_{\mathcal H_2}
          \le C(L/R)^2\|f\|_{\mathcal H_4}.
 \tag{MBO18}
\]
Translations by at most one are bounded on the weighted norms.
The linear term cancels by the first moment of p. No spatial
regularity of the random field is used. Without centering, the
corresponding cost is \(C(L/R)\|f\|_{\mathcal H_3}\).

Let
\[
 {\cal Y}_{R,p}^{\psi}
        =c_R\sum_x\psi(M_x)\delta_{x/R}.
\]
Physical Gaussian moments and MBO17--MBO18 show
\[
 \|{\cal Y}_{R,p}^{\psi}(f)
            -\psi'(0)\Phi_R^\phi(f)\|_p
 \le C_p\left[B_{q(p)}(v;r)
                +|\psi'(0)|(L/R)^2\right]\|f\|_{\mathcal H_4}.
 \tag{MBO19}
\]
For the three-dimensional Hermite functions,
\(\|h_\alpha\|_{\mathcal H_4}\le C(1+|\alpha|)^4\).
Consequently
\[
 \sum_\alpha(1+|\alpha|)^{-12}
                      \|h_\alpha\|_{\mathcal H_4}^2<\infty:
\]
there are \(O(n^2)\) indices of degree n, leaving an
\(O(n^{-2})\) series. Minkowski for p>=2, and then L2
monotonicity for p<2, gives the same estimate as a whole field
in \(L^p(\mu;\mathscr H_{-6})\).

## 5. Polynomially growing blocks and algebraic rates

For the uniform probability p_L on the symmetric lattice box
B_L, the actual block variance satisfies
\[
 v_L={1\over |B_L|^2}\sum_{x,y\in B_L}G(x-y)
 \le {1\over |B_L|}\sum_{z\in B_{2L}}G(z)
 \le {C\over L}.
 \tag{MBO20}
\]
For either family in MBO11, put
\[
 \epsilon_{R,L,\lambda}
             =\lambda^2v_L+(L/R)^2 .
\]
If L/R tends to zero and lambda^2 v_L tends to zero, MBO13
and MBO19 prove, for every fixed p<infinity,
\[
 \boxed{\quad
 \|{\cal Y}_{R,p_L}^{\psi_\lambda}
                    -\Phi_R^\phi\|_{L^p(\mathscr H_{-6})}
       \le C_p\epsilon_{R,L,\lambda}.
 \quad}
 \tag{MBO21}
\]
For the erf family the inequality holds once the fixed-p
condition in MBO13 is met; along the stated path it is met
eventually. The constants are uniform for the original Ising
law and for g in [g0,infinity]. The parameter lambda may
depend on R. A sufficient explicit condition is
\(\lambda_R^2/L_R\to0\).

For lambda in a fixed bounded interval, choose
\(L_R=\lfloor R^{2/3}\rfloor\). Then
\[
 \boxed{\quad
 \sup_\lambda
 \|{\cal Y}_{R,p_{L_R}}^{\psi_\lambda}
                    -\Phi_R^\phi\|_{L^p(\mathscr H_{-6})}
                        \le C_pR^{-2/3}.
 \quad}
 \tag{MBO22}
\]
More generally \(L_R\asymp R^\theta\), 0<theta<1, gives
error \(C_p[R^{-\theta}+R^{-2(1-\theta)}]\).
For a noncentered kernel only the first-order transport bound
is available; the corresponding balanced choice is
\(L_R\asymp R^{1/2}\), with error \(O(R^{-1/2})\).

The direct coefficient bound MBO14 also gives
\(|\ell(\psi_\lambda(M_{L,0}))-1|\le C\lambda^2v_L\).
Thus replacement by its exact local endpoint scalar instead
of one has the same error. The coefficient is defined at each
finite L; no moving-window endpoint theorem is being presumed.

Every fixed mixed Schwartz moment inherits the MBO21 error
by telescoping products and using the fixed higher moment
bounds. There is no interpolation loss in p: the rotation
estimate pays every fixed moment at the same small-parameter
order. Uniformity over a fixed finite collection of such
kernels and nonlinearities follows by the triangle inequality.

The normalization can also be chosen from the nonlinear observation
itself. MBO21 at f0 and the uniform second moment bound show that
the ratio of its reference variance to \(V_R\) is
\(1+O(\epsilon_{R,L,\lambda})\). Dividing its field by the
square root of that ratio preserves the same comparison rate.
This is a comparison of two actual reference variances; no
fixed pure-power normalization is inferred.

## 6. Complete finite sources have the same TV rate and squared entropy rate

The real derivative bound in MBO11 pays a different estimate
from its absolute Taylor series. Flipping the sign at u in
\(\psi(M_x)\) changes the observable by at most
\(2p(u-x)|\phi_u|\). Thus [OSC8][OSC] applies with a=0 and b=p.
For any finite coefficients h_x,
\[
 \mu\exp\!\left(\sum_xh_x\psi(M_x)\right)
 \le \exp\!\left(\tfrac12
           \sum_{u,v}J_uG(u,v)J_v\right),\qquad
 J_u=\sum_x|h_x|p(u-x).
 \tag{MBO23}
\]
Convolution and MBO15 bound this uniformly for normalized
Schwartz source profiles, regardless of L or lambda.
For a general real Lipschitz bound D, multiply J by D.
This is why this section does not exponentiate the Gaussian
Taylor majorant or apply to arbitrary polynomial observations.

Fix finitely many profiles f_j and source parameters t in a
compact real set. Let
\[
 A=\sum_jt_j{\cal Y}_{R,p_j}^{\psi_j}(f_j),\qquad
 B=\sum_jt_j\psi_j'(0)\Phi_R^\phi(f_j),\qquad D=A-B,
\]
and denote their exactly normalized physical tilts by mu_A,
mu_B. Let epsilon bound the corresponding finite sum of
MBO21 errors. For every fixed q,
\[
 \|D\|_q\le C_q\epsilon,\qquad
 \mu e^{qA}+\mu e^{qB}\le C_q,\qquad
 Z_A,Z_B\ge1 .
 \tag{MBO24}
\]
The last inequality uses oddness and spin-flip symmetry.
The same bound holds along B+sD, 0<=s<=1.

Using \(|e^A-e^B|\le|D|(e^A+e^B)\), including the exact
normalizers, gives
\[
 |Z_A-Z_B|+|\log Z_A-\log Z_B|
                  +\|\mu_A-\mu_B\|_{\rm TV}\le C\epsilon .
 \tag{MBO25}
\]
These are full physical-configuration laws. No projection
onto a finite set of field coordinates is used in the TV
statement.

The complete symmetric relative entropy is
\[
 \begin{split}
 {\cal J}(\mu_A,\mu_B)
 &=E_{\mu_A}D-E_{\mu_B}D\\
 &=\int_0^1\operatorname{Var}_{\mu_{B+sD}}D\,ds\\
 &\le\mu[D^2(e^A+e^B)]\le C\|D\|_4^2
                                      \le C\epsilon^2 .
 \end{split}
 \tag{MBO26}
\]
Unlike the generic fixed-window interpolation in OSC, MBO21
pays the L4 error at the same order as L2. There is therefore
no strict-exponent loss in this squared bound.

The same elementary exponential difference inequality works
on compact complex source sets, with absolute real parts in
the Gaussian envelope. The finite generating functions are
entire, converge with error C epsilon on compact sets, and
their fixed derivatives have the same rate by Cauchy.
No statement about complex logarithms across zeros is made.

Hölder with MBO24 transfers MBO21 to either actual tilted law,
at every fixed p and with the same epsilon rate. The same is
true after a fixed local defect from PR21: its likelihood has
all fixed moments, and Jensen gives a uniform positive lower
normalizer even when the defect breaks spin-flip symmetry.
For comparisons under the common defect, all interpolating
normalizers retain that fixed lower bound, so MBO25--MBO26
still apply.

With fixed lambda and L_R of order R^(2/3), the resulting
whole-field and source TV errors are O(R^(-2/3)), and the
complete symmetric entropy error is O(R^(-4/3)).
These bounds hold directly for the original critical Ising
model as well as uniformly over the stated actual quartic
family. No changing-prior field comparison is inserted.

## 7. Scope of this closure mechanism

The support of the nonlinear observable grows polynomially
with R. Its weighted coordinate-oscillation norms can grow,
so OSC's fixed weighted-ball completion is not the proof
here. Positive convolution, the actual small block variance,
and the absolute Taylor derivative supply a separate uniform
budget. The finite support can be much larger than a generic
growing-window current-deconvolution budget.

The nonlinear observation is weak on its typical input:
lambda^2 v_L tends to zero. At the variance-standardized
strength lambda of order v_L^(-1/2), the estimate leaves an
order-one error. Sharp majority and a nonlinear transformation
of a variance-normalized block are not covered. In particular
this note does not prove closure of the full strong critical
coarse action, strict transverse contraction O1, or uniqueness
of the original scaling limit.

It does give a concrete family of growing nonlinear records
whose complete magnetic experiments can be replaced inside
the actual law, with algebraic rates and the original common
variance normalization. The exact source transformation,
symmetry cancellation and entropy normalizers are all
retained.

The companion [TPI] proves that the actual terminal conditional
cell predictor escapes every fixed positive weighted influence
ball, even in coarse coordinates. Its covariance contraction
nevertheless survives. Together these results separate a
specific failed absolute-influence closure proposal from the
positive-average mechanism proved here; neither supplies the
remaining strong critical-action evolution.

[AO]: actual-local-odd-projection.md
[OSC]: odd-source-contraction.md
[CQ]: compact-quartic-projection.md
[CI]: quartic-current-limit-identification.md
[UD]: unrestricted-source-decoupling.md
[QMC]: quartic-multisource-comparison.md
[PR]: pinned-current-physical-response.md
[LD]: local-defect-field-decoupling.md
[TPI]: terminal-predictor-influence.md
