# Linear conditioning and the negative index of the exact star lift

Date: 2026-10-29 (America/Los_Angeles). Nineteenth session-8 exploration
batch, starting from main be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1.
The root AGENTS and this unit's ENTRY were reread in full. This is a
new author derivation about a proposed repair of FSA31--FSA32, not an
independent review of that note.

## 1. Result and precise scope

The exact Gaussian-smoothed checkerboard star representation of [FSA]
cannot acquire uniformly convex conditional auxiliary potentials by
conditioning only a subextensive number of linear features.

On an even periodic cubic graph, let \(N\) be the number of retained
spins. For the independent isotropic star smoothings of FSA31, with
arbitrary admissible variances at different stars, the auxiliary
posterior Hessian at zero has **exactly \(N\) negative eigenvalues**.
Every linear conditioning of rank \(r<N\) leaves at least \(N-r\)
negative directions on its zero-record fiber. This also fails on an
open set of records of positive probability, so it is not an
exceptional-record artifact.

The count is sharp for this class: conditioning the \(N\) effective
fields \(L^*Y\) makes the spin log partition function constant on each
fiber. What remains there is the strongly convex latent prior.
Consequently extensive conditioning can restore convexity, but the
nontrivial field marginal remains to be controlled.

The obstruction extends to growing free boxes, with a boundary loss.
It also survives independent diagonal anisotropic Gaussian smoothing.
For that larger class, a trace argument gives at least \(N/6\)
negative directions on the torus, including at least
\(\lfloor N/11\rfloor\) directions with curvature at most \(-1/2\)
in the declared Euclidean auxiliary coordinates. Subextensive linear
conditioning still leaves an extensive negative subspace.

These statements concern this exact star lift, its product retained
reference, and linear conditioning of its auxiliary variables. They
do not exclude different latent representations, explicit
counterterms, nonlinear conditioning, or methods that do not require
convex auxiliary conditional potentials. The proof uses finite
matrix calculations and an elementary critical-temperature lower
bound; it does not use RT/HF or a critical scaling hypothesis.

## 2. Original law and every normalization

Let \(G=(P,H,E)\) be a finite bipartite subgraph of the cubic lattice,
or an even periodic cubic graph with six distinct neighbors at each
site. The retained and hidden parities are \(P\) and \(H\).
Write \(n_P=|P|\), \(n_H=|H|\), and let \(d_x\) be the degree of
hidden star \(x\). Let \(Q_P,Q_H\) be the uniform product spin laws.
For the zero-field original pair model, define

\[
\begin{aligned}
 {\cal Z}_G(\beta)
 &=Q_PQ_H\exp\left\{
        \beta\sum_{(x,i)\in E}\sigma_x\tau_i\right\}
   =2^{-(n_P+n_H)}Z_G(\beta),\\
 (B\tau)_x&=\sum_{i:i\sim x}\tau_i,\\
 \nu_G(d\tau)
 &=\frac{Q_P(d\tau)\prod_{x\in H}\cosh(\beta(B\tau)_x)}
             {{\cal Z}_G(\beta)},\\
 \mu_G(d\tau,d\sigma)
 &=\nu_G(d\tau)
   \prod_{x\in H}
     \frac{\exp\{\beta\sigma_x(B\tau)_x\}}
          {2\cosh(\beta(B\tau)_x)} .
\end{aligned}
\tag{LCI1}
\]

Here \(Z_G\) is the counting-measure Ising partition function.
Thus the original hidden spins, all factors of two, and the complete
retained normalization are specified. Isolated hidden stars
contribute one to the product of coshes and may be omitted from the
auxiliary construction.

For each nonempty hidden star, choose \(v_x>d_x\beta^2\), and let
\(Y_x=\beta\epsilon_x{\bf1}_{d_x}+\sqrt{v_x}\,G_x\), with a fair
sign \(\epsilon_x\) and an independent standard Gaussian \(G_x\).
Different stars are independent. The exact normalized density is

\[
\begin{aligned}
 \rho_x(dy)
 &=(2\pi v_x)^{-d_x/2}
     \exp\left\{-\frac{|y|^2+d_x\beta^2}{2v_x}\right\}
     \cosh\left(\frac{\beta}{v_x}{\bf1}^Ty\right)dy
     =e^{-U_x(y)}dy,\\
 U_x(y)
 &=\frac{|y|^2}{2v_x}
       -\log\cosh\left(\frac{\beta}{v_x}{\bf1}^Ty\right)
       +\frac{d_x}{2}\log(2\pi v_x)
       +\frac{d_x\beta^2}{2v_x},\\
 D_x&=v_x^{-1}I_{d_x}
               -\beta^2v_x^{-2}{\bf1}{\bf1}^T\succ0,\qquad
 D^2U_x(y)\succeq D_x,\quad D^2U_x(0)=D_x .
\end{aligned}
\tag{LCI2}
\]

Use one auxiliary coordinate for each incident pair \((x,i)\in E\).
The neighbor selector \(L:\mathbb R^P\to\mathbb R^E\) is
\((La)_{x,i}=a_i\). Put
\(\rho=\bigotimes_x\rho_x\),
\(c_v=\frac12\sum_xd_xv_x\), and
\(\Lambda(a)=\sum_{i\in P}\log\cosh a_i\).
Because every \(\tau_i^2=1\),

\[
\begin{aligned}
 \int e^{y\cdot L\tau}\rho(dy)
       &=e^{c_v}\prod_x\cosh(\beta(B\tau)_x),\\
 {\cal Z}_{\rm lat}
       &=Q_P\int e^{y\cdot L\tau}\rho(dy)
         =e^{c_v}{\cal Z}_G(\beta),\\
 {\mathbb P}(d\tau,dy)
       &=\frac{Q_P(d\tau)e^{y\cdot L\tau}\rho(dy)}
                    {{\cal Z}_{\rm lat}},\\
 K_y(d\tau)
       &=e^{\tau\cdot L^*y-\Lambda(L^*y)}Q_P(d\tau),\\
 \pi(dy)
       &=\frac{e^{\Lambda(L^*y)}\rho(dy)}
                    {{\cal Z}_{\rm lat}} .
\end{aligned}
\tag{LCI3}
\]

The spin marginal in LCI3 is exactly \(\nu_G\) of LCI1. In
particular, the Gaussian factor \(e^{c_v}\) has not been discarded
from a normalizer. The conditional \(K_y\) is the exact product
spin law at effective fields \(L^*y\).

The auxiliary posterior potential and its Hessian at zero are

\[
\begin{aligned}
 W(y)&=\sum_xU_x(y_x)-\Lambda(L^*y),\qquad
       \pi(dy)={\cal Z}_{\rm lat}^{-1}e^{-W(y)}dy,\\
 \nabla W(0)&=0,\qquad
 {\cal H}:=D^2W(0)=D-LL^*,\qquad D=\operatorname{diag}(D_x).
\end{aligned}
\tag{LCI4}
\]

Both terms of this Hessian identity are exact: the prior lower
Hessian is attained at zero, and the product spin covariance at
zero field is the identity. The posterior has Gaussian tails up
to linear exponential factors. Its restriction to every affine
fiber below is therefore integrable.

## 3. The isotropic negative subspace fills the retained dimension

We use the elementary bound \(\beta_c\ge1/6\) already recorded in
FSA32. A slightly stronger form of the same argument will make
the curvature estimate uniform over admissible variances:

\[
 \beta_c\ge\beta_*:=\operatorname{arctanh}(1/6)>1/6,\qquad
 \kappa_*:=6-\frac1{6\beta_*^2}>0 .
\tag{LCI5}
\]

Indeed, flipping one neighbor changes a single-site Bernoulli
conditional by at most \(\tanh\beta\). A stationary maximal coupling
of two finite-volume heat-bath laws gives the disagreement
inequality with coefficient \(\tanh\beta\) on each of six edges.
Iterating it to boundary distance \(r\) bounds disagreement by
\((6\tanh\beta)^r\). For \(6\tanh\beta<1\), plus and minus
infinite-volume limits coincide. This proves LCI5 without a
numerical estimate of \(\beta_c\). Only the weaker \(1/6\) bound
is needed for the negative-index conclusions.

First take a regular even periodic cubic graph, with side lengths
at least four. Then \(n_P=n_H=N\), the auxiliary dimension is
\(6N\), and

\[
 L^*L=6I_P,\qquad
 \sum_x\left(\sum_{i\sim x}a_i\right)^2=\|Ba\|^2 .
\tag{LCI6}
\]

For a common variance \(v>6\beta_c^2\), take \(z=La\). Directly
from LCI4,

\[
\begin{aligned}
 z^T{\cal H}z
 &=6(v^{-1}-6)\|a\|^2
                  -\beta_c^2v^{-2}\|Ba\|^2,\\
 \|z\|^2&=6\|a\|^2,\\
 z^T{\cal H}z&\le
       -(6-v^{-1})\|z\|^2
       \le-\kappa_*\|z\|^2
       \qquad(z\in\operatorname{ran}L).
\end{aligned}
\tag{LCI7}
\]

Thus the negative directions are not confined to one constant or
low-frequency mode. Every retained vector \(a\), including an
arbitrary spatially oscillating one, produces a negative auxiliary
direction \(La\). The incidence term in the first line only makes
the curvature more negative.

The conclusion survives independent variances at the stars. If
each \(v_x>6\beta_c^2\), then

\[
\begin{aligned}
 (La)^T{\cal H}(La)
 &=\sum_{i\in P}
       \left(\sum_{x\sim i}v_x^{-1}-36\right)a_i^2
       -\beta_c^2\sum_xv_x^{-2}
                       \left(\sum_{i\sim x}a_i\right)^2\\
 &\le-\kappa_*\|La\|^2 .
\end{aligned}
\tag{LCI8}
\]

Each \(i\) has six incident stars, and each inverse variance is
less than \(1/(6\beta_c^2)\), which proves the last line.

The rank of \(L\) is \(N\), so LCI7 or LCI8 supplies an
\(N\)-dimensional negative subspace. On the other hand,
\({\cal H}=D-LL^*\), with \(D\succ0\), is positive on
\(\ker L^*\), a subspace of dimension \(5N\). Therefore

\[
\boxed{
 \operatorname{ind}_-({\cal H})=N,\qquad
 \operatorname{ind}_+({\cal H})=5N,\qquad
 \ker{\cal H}=\{0\}.
}
\tag{LCI9}
\]

Here \(\operatorname{ind}_-\) counts negative eigenvalues with
multiplicity. An invertible linear change of auxiliary coordinates
does not change this count: it maps negative subspaces bijectively.

## 4. Exact linear conditioning and the sharp rank threshold

Let \(T:\mathbb R^E\to\mathbb R^r\) have full row rank. Redundant
record coordinates are first removed, so \(r=\operatorname{rank}T\).
Let \(A=TY\), choose
\(y_a=T^*(TT^*)^{-1}a\), and let
\(J_T=\sqrt{\det(TT^*)}\). Define

\[
\begin{aligned}
 Z_T(a)&=\int_{\{y:Ty=a\}}e^{-W(y)}
                       \,d{\cal H}^{|E|-r}(y),\\
 \pi_A(da)&=
     \frac{Z_T(a)}{J_T{\cal Z}_{\rm lat}}\,da,\\
 \pi(dy\mid A=a)&=
     \frac{e^{-W(y)}}{Z_T(a)}
        \,d{\cal H}^{|E|-r}(y)\big|_{\{Ty=a\}} .
\end{aligned}
\tag{LCI10}
\]

The coarea factor \(J_T^{-1}\) appears in the record density and
cancels in the conditional law. \(Z_T(a)\) is finite and strictly
positive for every finite \(a\). The fiber Hessian is the restriction
of \(D^2W(y)\) to the fixed tangent space \(\ker T\); the
record normalizer contributes no tangent derivative.

At record zero, the origin belongs to the fiber and

\[
\begin{aligned}
 \dim(\operatorname{ran}L\cap\ker T)&\ge N-r,\\
 z^TD^2(W|_{\{Ty=0\}})(0)z
      &\le-\kappa_*\|z\|^2
         \quad(z\in\operatorname{ran}L\cap\ker T).
\end{aligned}
\tag{LCI11}
\]

Every rank \(r<N\) conditioning therefore fails convexity, not
merely a particular positive-curvature lower estimate. At least
\(N-r\) directions survive. Fixing any finite or subextensive list
of Fourier coefficients is a special case; no frequency
assumption is required.

There is no escape through the fact that an exact zero record has
probability zero. Choose an \((N-r)\)-dimensional subspace of the
intersection in LCI11. Continuity of \(D^2W\) gives

\[
 z^TD^2W(y_a)z\le-\tfrac12\kappa_*\|z\|^2
 \quad\text{for all sufficiently small }a
 \text{ and all }z\text{ in that subspace}.
\tag{LCI12}
\]

Every such \(y_a\) belongs to its own affine fiber. The record
density in LCI10 is strictly positive, so these records form a
set of positive probability. Thus almost-every-record uniform
convexity also fails. The size of this open set may depend on
the chosen map \(T\); no dimension-free lower probability is
asserted.

The same tangent obstruction applies if a twice differentiable
penalty depending only on \(Ty\) is added to the posterior
potential: its Hessian quadratic form vanishes on \(\ker T\).
This observation concerns linear-feature penalties and does not
assert a theorem about nonlinear conditioning or marginalization.

The rank threshold is attained by a concrete extensive record.
Take \(\eta=L^*Y\), which has rank \(N\). On each fiber
\(\{L^*y=a\}\), \(\Lambda(L^*y)=\Lambda(a)\) is constant.
Consequently

\[
\begin{aligned}
 \pi(dy\mid L^*Y=a)&=\rho(dy\mid L^*Y=a),\\
 z^TD^2(W|_{\{L^*y=a\}})(y)z
    &=z^TD^2\!\left(\sum_xU_x\right)(y)z
      \ge z^TDz>0
      \quad(0\ne z\in\ker L^*),\\
 \pi_\eta(da)
    &=\frac{e^{\Lambda(a)}\rho_\eta(da)}
                   {e^{c_v}{\cal Z}_G(\beta_c)} .
\end{aligned}
\tag{LCI13}
\]

Here \(\rho_\eta\) is the exact pushforward of the normalized
prior \(\rho\). A common fixed admissible variance gives a
volume-independent positive Hessian constant on these fibers.
Arbitrary varying variances retain the displayed matrix bound,
without an additional uniform lower bound if their margins
degenerate.

Thus, for the isotropic family on a regular critical torus,
the minimum number of linear features needed for convex
conditional potentials on every affine fiber is exactly \(N\).
This says nothing favorable about the remaining field marginal
\(\pi_\eta\): its factor \(e^{\Lambda(a)}\) and its complete
normalizer remain in LCI13. The representation has moved the
nontrivial law into an extensive record. It has not established
a full-law contraction.

## 5. Growing free boxes and separate isotropic variances

For a free box let \(d_i\) denote the degree of retained vertex
\(i\), and define a deep retained set

\[
 I=\{i\in P:d_i=6
               \text{ and }d_x=6\text{ for every }x\sim i\},
 \qquad N_I=|I|.
\tag{LCI14}
\]

For increasing cubic boxes,
\(N_I=n_P-O(\text{boundary area})\). The same conclusion holds
along van Hove boxes with a negligible fixed-width boundary
layer and balanced parity densities. The torus calculation is
not being substituted for the free-state model.

For \(a\) supported on \(I\), \(L^*La=6a\) and
\(\|La\|^2=6\|a\|^2\). Every star meeting its support has degree
six and hence \(v_x>6\beta_c^2\). Repeating LCI8 gives

\[
\begin{aligned}
 (La)^T{\cal H}(La)&\le-\kappa_*\|La\|^2
                       \quad(a\in\mathbb R^I),\\
 N_I\le\operatorname{ind}_-({\cal H})
       &\le n_{\rm active},\\
 \operatorname{ind}_-\!\left(
       D^2(W|_{\{Ty=0\}})(0)\right)
       &\ge (N_I-r)_+ .
\end{aligned}
\tag{LCI15}
\]

Here \(n_{\rm active}\) is the number of retained vertices with
positive degree, equal to \(\operatorname{rank}L\).
The upper bound follows from positivity on \(\ker L^*\).
The lower bound includes independent choices
\(v_x>d_x\beta_c^2\) at all boundary stars; those that are not
complete do not meet the chosen negative subspace.

In particular, any sequence \(r=o(n_P)\) leaves
\(n_P-o(n_P)\) negative directions in growing free boxes.
More generally a rank fraction bounded away from one leaves
a positive fraction, after the boundary loss. Conditioning
all \(n_{\rm active}\) effective fields still gives the
convex-fiber construction LCI13. The necessary and sufficient
counts therefore agree to leading order for the isotropic
class. No identical finite-size count is asserted for tiny
free graphs.

## 6. Diagonal anisotropic smoothing still requires extensive conditioning

Allow each star to have its own diagonal Gaussian covariance
\(V_x=\operatorname{diag}(v_{xi})\), with positive entries,
while retaining the same fair shift
\(\beta_c\epsilon_x{\bf1}\). Write
\(w_{xi}=v_{xi}^{-1}\), \(w_x=(w_{xi})_{i\sim x}\), and
\(s_x=\sum_iw_{xi}\). The exact density and Hessian lower bound are

\[
\begin{aligned}
 \rho_x(dy)
 &=\frac{\exp\{-\tfrac12y^TV_x^{-1}y
                     -\tfrac12\beta_c^2s_x\}
           \cosh(\beta_c{\bf1}^TV_x^{-1}y)}
             {(2\pi)^{d_x/2}\det(V_x)^{1/2}}\,dy,\\
 D_x&=\operatorname{diag}(w_{xi})
                    -\beta_c^2w_xw_x^T,\\
 D^2U_x(y)&\succeq D_x,\qquad D^2U_x(0)=D_x,\qquad
 D_x\succ0\ \Longleftrightarrow\ \beta_c^2s_x<1 .
\end{aligned}
\tag{LCI16}
\]

The final equivalence follows by conjugating \(D_x\) with
\(\operatorname{diag}(w_{xi})^{-1/2}\): the resulting rank-one
perturbation is \(I-\beta_c^2uu^T\), with \(\|u\|^2=s_x\).
We restrict to this uniformly convex prior class.

The representation remains exact with just a known constant:

\[
 \int e^{y_x\cdot\tau_{N(x)}}\rho_x(dy_x)
 =\exp\left\{\tfrac12\sum_{i\sim x}v_{xi}\right\}
                  \cosh\left(\beta_c\sum_{i\sim x}\tau_i\right).
\tag{LCI17}
\]

Thus LCI1--LCI4 and LCI10 hold unchanged after replacing
\(c_v\) by \(\frac12\sum_{x,i}v_{xi}\), and \(U_x,D_x\)
by their present exact expressions. No anisotropic term is
discarded from a normalizer.

For this independent Gaussian smoothing of one star, an
off-diagonal covariance would produce
\(\frac12\tau^TV_x\tau\). It is constant on every
\(\{\pm1\}^{d_x}\) configuration only if its off-diagonal
entries vanish: multiply by each character \(\tau_i\tau_j\)
and average under the uniform spin law. Diagonal smoothing
therefore includes all choices in this particular starwise
Gaussian family that preserve each factor up to a constant.
Correlated stars, different shifts, and explicit pair
counterterms are outside this assertion.

For anisotropic smoothing we do not assume that the form is
negative on all of \(\operatorname{ran}L\). The following
trace argument supplies its own extensive bound. On a regular
torus, Cauchy--Schwarz and \(s_x<\beta_c^{-2}\) give

\[
\begin{aligned}
 \operatorname{Tr}D_x
 &=s_x-\beta_c^2\sum_{i=1}^6w_{xi}^2\\
 &\le s_x-\frac{\beta_c^2s_x^2}{6}
 \le\frac5{6\beta_c^2}.
\end{aligned}
\tag{LCI18}
\]

The scalar function in the last line is increasing over
\(0\le s_x\le\beta_c^{-2}\). This estimate holds for arbitrary
independent anisotropies, without ellipticity ratios.

Let \(J=L/\sqrt6\), an isometric embedding of
\(\mathbb R^P\), and compress the exact posterior Hessian:

\[
\begin{aligned}
 K&=J^*{\cal H}J=\tfrac16L^*DL-6I_P,\\
 K&\succeq-6I_P,\\
 \operatorname{Tr}K
 &=\tfrac16\sum_x\operatorname{Tr}D_x-6N
 \le-\alpha_\beta N,\\
 \alpha_\beta&=6-\frac5{36\beta_c^2}\ge1 .
\end{aligned}
\tag{LCI19}
\]

The trace identity holds because each auxiliary slot selects
one retained coordinate. The lower matrix bound uses \(D\succ0\).
The last inequality needs only \(\beta_c\ge1/6\).

Let \(n_\eta(K)\) count eigenvalues at most \(-\eta\), for
\(0<\eta<\alpha_\beta\). Each of those eigenvalues is at least
\(-6\), and each remaining eigenvalue is at least \(-\eta\).
Comparing the resulting lower trace bound with LCI19 gives

\[
\boxed{
\begin{aligned}
 \operatorname{ind}_-({\cal H})
   &\ge\operatorname{ind}_-(K)
     \ge\frac{\alpha_\beta}{6}N\ge\frac N6,\\
 n_\eta(K)&\ge
       \frac{\alpha_\beta-\eta}{6-\eta}N,\\
 n_{1/2}(K)&\ge\frac N{11}.
\end{aligned}}
\tag{LCI20}
\]

The integer counts can equivalently be rounded down for a
conservative dimension statement. The first inequality in
the first line is the negative-subspace characterization of
the index: if \(K\) is negative on a subspace, \({\cal H}\)
is negative on its image under \(J\). The first trace bound
also follows directly by assigning every negative eigenvalue
the lower bound \(-6\) and every nonnegative one the lower
bound zero.

In particular there is a subspace
\({\cal V}_{1/2}\subset\operatorname{ran}L\), of dimension at
least \(\lfloor N/11\rfloor\), on which
\({\cal H}\preceq-\frac12 I\). For a rank \(r\) linear
feature map \(T\),

\[
\begin{aligned}
 \dim({\cal V}_{1/2}\cap\ker T)
       &\ge\bigl(\lfloor N/11\rfloor-r\bigr)_+,\\
 \operatorname{ind}_-\!\left(
        D^2(W|_{\{Ty=0\}})(0)\right)
       &\ge\bigl(\lfloor N/6\rfloor-r\bigr)_+ .
\end{aligned}
\tag{LCI21}
\]

The open-record argument LCI12 applies to either subspace.
Thus arbitrary diagonal anisotropy cannot make a
subextensive linear conditioning repair succeed. The
stronger exact count \(N\) is asserted for isotropic
smoothing only; LCI20 is the paid bound for the larger class.

## 7. Anisotropic free boxes and the boundary loss

Use the deep set \(I\) from LCI14 and let
\[
 n_{\rm inc}(I)=\#\{x\in H:N(x)\cap I\ne\varnothing\}.
\]
For regular growing free boxes,
\(N_I=n_P-O(\text{boundary area})\) and
\(n_{\rm inc}(I)=n_P+O(\text{boundary area})\).
Let \(L_I\) be \(L\) restricted to retained vectors supported
on \(I\), and put \(K_I=(L_I/\sqrt6)^*{\cal H}(L_I/\sqrt6)\).
The deep-set definition gives
\[
\begin{aligned}
 K_I&\succeq-6I_I,\\
 \operatorname{Tr}K_I
 &\le\frac5{36\beta_c^2}\,n_{\rm inc}(I)-6N_I
 \le5n_{\rm inc}(I)-6N_I .
\end{aligned}
\tag{LCI22}
\]

To verify the trace estimate, a star meeting \(I\) contributes
the sum of only some of its diagonal Hessian entries. Since
\(D_x\succ0\), this partial trace is at most its full trace.
Every such star is complete and LCI18 applies. No boundary
matrix is replaced by its periodic counterpart.

The same eigenvalue counting argument yields

\[
\begin{aligned}
 \operatorname{ind}_-({\cal H})
   &\ge\left(N_I-\frac56n_{\rm inc}(I)\right)_+
     \ge\frac{n_P}{6}-C b_G,\\
 n_{1/2}(K_I)
   &\ge\left(N_I-\frac{10}{11}n_{\rm inc}(I)\right)_+
     \ge\frac{n_P}{11}-C' b_G.
\end{aligned}
\tag{LCI23}
\]

Here \(b_G\) counts a fixed-width boundary layer; it is of
surface order for cubic boxes, and \(C,C'\) are finite
geometric constants. As before, floor the expressions when
specifying an integer subspace dimension. Conditioning \(r\)
linear features costs at most \(r\) dimensions from either subspace.
Thus \(r=o(n_P)\) cannot rescue growing free boxes even with
independent diagonal anisotropic smoothing at every star.

## 8. What has and has not been excluded

FSA31 supplies an exact continuous positive latent
representation, and FSA32 exhibits the failure of its small
curvature budget at criticality. The new obstruction is
different: the negative curvature of that posterior has an
extensive index. Selecting a few linear modes and conditioning
on their values cannot isolate all the troublesome directions.
The conclusion persists for arbitrary mode choices, for
separate isotropic variances, and, in the quantified weaker
form, for diagonal anisotropic variances.

The complete record distributions and their normalizers
remain in LCI10 and LCI13. Conditioning all effective fields
does give convex fibers, but their field marginal remains an
extensive nonlinear law. No contraction or score calibration
for that marginal follows. An extensive linear record is not
a finite physical critical-mode projection.

This is a limitation of the specified representation and
conditioning scheme, not a negative answer to the original
Ising conformal-limit problem. It does not exclude correlated
or differently structured latent variables, counterterms with
a separately controlled base law, nonlinear conditioning,
nonconvex functional inequalities, or a proof that directly
controls the retained marginal. Those alternatives need
their own complete actions and estimates. Full critical
convergence, thermal calibration, and O1 remain open.

## Dependencies

- [FSA] [Finite auxiliary sweeps reconstruct the complete
  quadratic action](finite-sweep-action-reconstruction.md), FSA29--FSA32:
  the exact original checkerboard star, its Gaussian-smoothed
  continuous lift, and the initial failed curvature budget.
  This note extends that concrete construction.
- [AGA] [Auxiliary Gaussian and convex actions beyond a small
  trace budget](auxiliary-gaussian-actions.md): the
  positive-curvature auxiliary interface whose possible
  repair motivates the conditioning question.
- [AFI] [Conditional functional inequalities from auxiliary
  actions](auxiliary-functional-inequalities.md): the
  conditional variance, entropy, and Gibbs-sweep consequences
  available when the curvature budget is paid.

All negative-index, conditioning-rank, and anisotropic trace
estimates above are derived here. No external critical
functional-inequality theorem and no RT/HF hidden-mass input
is used.

[FSA]: finite-sweep-action-reconstruction.md
[AGA]: auxiliary-gaussian-actions.md
[AFI]: auxiliary-functional-inequalities.md
