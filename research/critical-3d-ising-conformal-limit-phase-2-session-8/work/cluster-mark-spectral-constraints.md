# The exact scalar zero mode and the stronger cluster-walk mixing question

Date: 2026-10-28, America/Los_Angeles. Eleventh exploration batch.
Starting main: 89a25c04e947ccdd0e4eee49ca8d233b15c1842e.
The root guide and complete unit ENTRY were reread.
Status: author derivations with the stated inherited inputs; no
independent audit, numerical certification, or priority claim.

## 1. Main result and the distinction it resolves

[CM](conditional-amplitude-mark-matching.md) paid growing-time
smoothing of the complete amplitude mark and constructed its possible
random empirical rooted limits. Session 6's new
[one-source projection theorem, GS][GS], read in full, proves that
one product-sech source suffices for the whole physical/own-sign
Schwartz field. Its complete quasilocal companion [QC][QC] was also
read; its higher-color results are not repeated here.

This note makes the remaining one-source question spectral, using
the actual cluster law throughout.

- A walk with rates
  \(\omega_{xy}\sqrt{w_y/w_x}\) is exactly reversible for the
  cluster's source-weighted empirical root. The complete scalar
  error is its **exact spectral mass at zero**, up to the already
  paid physical-to-mark error.
- This walk and the ordinary open-edge walk have whole-path
  relative entropy \(O(t/R^2)\) and total variation
  \(O(\sqrt t/R)\), uniformly in the cluster and starting point.
  A concrete ordinary-walk mark autocorrelation at times
  \(t\to\infty\), \(t=o(R^2)\), therefore supplies a sufficient
  scalar-matching criterion.
- The degree/intensity and all polynomial radial Ward constraints
  give quantitative bounds on their zero-mode projections.
  They can be combined with a Poisson corrector in an explicit
  finite approximation certificate.
- Weak convergence of the walk's spectral measures need not preserve
  their atom at zero. Here the excess atom is exactly the invariant
  variation **inside** a limiting empirical rooted law. The desired
  scalar error concerns variation of its mark mean **between**
  the empirical laws. This identifies why full walk mixing is
  stronger than the matching problem.

No decay of the scalar atom or of the stated autocorrelation is
proved. In particular the entire Ward hierarchy is not declared
complete merely because every one of its empirical means vanishes.

## 2. The exact mark and one source

Fix sufficiently large finite \(g\), put \(v=(8g)^{-1}\), and use
the actual critical quartic law at \(\beta=\beta_c(g)\), with
\(\phi_x=r_xs_x\). Retain its actual FK bonds \(\omega\).
All critical clusters are finite and their colors are independent
fair signs.

Session 7's [CC][CC], adopted in CM, defines
\[
 \rho_x(\omega)=E[r_x\mid\omega],\quad
 k_x(\omega)=\sum_{y\sim x}\omega_{xy},\quad
 I_x(\omega)=\sum_{y\sim x}
        E[1-e^{-2\beta r_xr_y}\mid\omega],
\]
\[
 q_x(\omega)=\rho_x(\omega)
      +v b_\beta[I_x(\omega)-k_x(\omega)],\qquad
 b_\beta=\beta(1+\coth\beta).
 \tag{SC1}
\]
It is a complete bounded continuous bond mark, including every
hardening order, with
\[
 q_x=z_{g,\beta}+q_x^\circ,\qquad
 z_{g,\beta}=1+v(6\beta-\tfrac32),\qquad
 \|q_0^\circ\|_\infty+\sum_e e^{\kappa\,{\rm dist}(0,e)}
                                  \delta_e q_0^\circ\le C_\kappa v^2.
 \tag{SC2}
\]

Choose exactly the product-sech source from GS39:
\[
 \theta(z)=\prod_{j=1}^3\operatorname{sech}z_j,\qquad
 w_R(x)=\theta(x/R),\qquad |\nabla\log\theta|\le L=\sqrt3.
\]
Write
\[
 S_R=\sum_xw_R(x)s_x,\quad X_R=\sum_xw_R(x)\phi_x,\quad
 Y_R=\sum_xw_R(x)s_xq_x,\quad
 V_R=E S_R^2,\quad \chi_R=V_R/\|w_R\|_2^2.
 \tag{SC3}
\]
The inherited replacement is
\[
 \frac{\|X_R-Y_R\|_p}{\sqrt{V_R}}\le\epsilon_{R,p},\qquad
 \epsilon_{R,p}\le C_{g,p}
 \left[\sqrt{\frac v{\chi_R}}+\frac v{\sqrt{\chi_R}}
                           +vR^{-2}+v^2R^{-1}\right]\longrightarrow0.
 \tag{SC4}
\]
The actual lower bound \(\chi_R\ge c_gR^{4/3}\) is available.
In particular \(\epsilon_{R,p}=O_{g,p}(R^{-2/3})\).

GS39--GS46 already prove that fixed-scalar strong matching for this
one source is equivalent to the whole Schwartz-field matching,
in a fixed negative Hermite norm and at every fixed moment order.
It uses the strictly positive Fourier transform of \(\theta\).
That passage and its real-scale phase control are inherited here.

For each finite cluster C put
\[
 M_C=\sum_{x\in C}w_R(x),\qquad
 \eta_{C,R}(F)=M_C^{-1}\sum_{x\in C}w_R(x)F(\tau_x\omega),
\]
\[
 \mathbb Q_R(d\omega,C)=\frac{M_C^2}{V_R}\mathbb P_\omega(d\omega).
 \tag{SC5}
\]
These are exactly CM9 and CM23. Define an additional sampled root x
by the conditional distribution \(w_R(x)/M_C\), and let
\[
 \mathbb P_R(d\omega,C,x)
 =\mathbb Q_R(d\omega,C)\frac{w_R(x)}{M_C}\mathbf1_{\{x\in C\}}.
 \tag{SC6}
\]
All three variables, including the absolute root position, remain
in this probability space. The cluster is not selected using
a different reference law.

## 3. An exactly reversible walk and its scalar atom

On each observed C define
\[
 (\mathcal L_R^wF)(\omega,C,x)
  =\sum_{y\sim x}\omega_{xy}
       \sqrt{\frac{w_R(y)}{w_R(x)}}
                      [F(\omega,C,y)-F(\omega,C,x)] .
 \tag{SC7}
\]
Detailed balance is exact:
\[
 \frac{w_R(x)}{M_C}\omega_{xy}\sqrt{\frac{w_R(y)}{w_R(x)}}
                  =\frac{\omega_{xy}\sqrt{w_R(x)w_R(y)}}{M_C}.
\]
The right side is symmetric in x,y. Thus
\(A_R=-\mathcal L_R^w\) is a bounded nonnegative self-adjoint
operator on \(\mathcal H_R=L^2(\mathbb P_R)\), with
\[
 \langle F,A_RF\rangle_R
  =E_{\mathbb Q_R}\frac1{M_C}
      \sum_{\{x,y\}\subset C:\,\omega_{xy}=1}
              \sqrt{w_R(x)w_R(y)}[F(y)-F(x)]^2 .
 \tag{SC8}
\]
Each edge is counted once. CM7 gives
\[
 e^{-L/(2R)}\le\sqrt{w_R(y)/w_R(x)}\le e^{L/(2R)},\qquad
                    \|A_R\|\le 2D e^{L/(2R)},\quad D=6.
 \tag{SC9}
\]

Each finite cluster is connected, so the kernel of \(A_R\)
consists exactly of functions constant in x for fixed
\((\omega,C)\). Its orthogonal projection is
\[
 \Pi_RF(\omega,C,x)
       =\frac1{M_C}\sum_{y\in C}w_R(y)F(\omega,C,y).
 \tag{SC10}
\]
This assertion is at finite R on finite clusters. It makes
no claim about the ergodicity of an infinite rooted limit.

Let \(Q(\omega,C,x)=q_x(\omega)\). For a fixed real c define
the positive spectral measure
\[
 \nu_{R,c}(B)
       =\langle Q-c,\mathbf1_B(A_R)(Q-c)\rangle_R .
 \tag{SC11}
\]
Conditional coloring and SC10 give the exact identity
\[
 \boxed{
 \nu_{R,c}(\{0\})
   =E_{\mathbb Q_R}[\eta_{C,R}(q_0)-c]^2
   =\frac{E(Y_R-cS_R)^2}{V_R}.}
 \tag{SC12}
\]
Therefore
\[
 \boxed{
 \left|
 \sqrt{\frac{E(X_R-cS_R)^2}{V_R}}
           -\sqrt{\nu_{R,c}(\{0\})}
       \right|\le\epsilon_{R,2}.}
 \tag{SC13}
\]

For the running scalar set
\[
 m_R=E_{\mathbb P_R}Q=E_{\mathbb Q_R}\eta_{C,R}(q_0),\qquad
 e_R^2=\nu_{R,m_R}(\{0\})
       =\operatorname{Var}_{\mathbb Q_R}(\eta_{C,R}(q_0)).
 \tag{SC14}
\]
If \(c_R=E(X_RS_R)/V_R\) and
\(d_R^2=E(X_R-c_RS_R)^2/V_R\) are the physical regression
quantities, SC4 and contraction of orthogonal regression imply
\[
                  |m_R-c_R|\le\epsilon_{R,2},\qquad
                  |e_R-d_R|\le\epsilon_{R,2}.
 \tag{SC15}
\]
In particular all \(m_R\) lie within \(Cv^2\) of \(z_{g,\beta}\).
Combining SC13--SC15 with the adopted GS theorem proves
\[
 \boxed{
 \text{strong fixed-c whole-field physical/own-sign matching}
 \quad\Longleftrightarrow\quad
                 \nu_{R,c}(\{0\})\longrightarrow0.}
 \tag{SC16}
\]
For a running scalar this is \(e_R\to0\); selecting a fixed
scalar also requires \(m_R\to c\).
SC16 concerns the original common coupling and its moments.
It does not assert an independent existence theorem for a
continuum field or compare the quartic signs with original
Ising spins.

## 4. Whole-path comparison with the ordinary cluster walk

Let \(\mathcal L^0\) be the ordinary open-edge walk with rate one
on each open edge. At a directed open edge put
\[
 h_{xy}=\tfrac12\log(w_R(y)/w_R(x)),\qquad
                         |h_{xy}|\le L/(2R).
 \tag{SC17}
\]
The rates in SC7 are \(e^{h_{xy}}\), while those of
\(\mathcal L^0\) are one.

Start both walks at the same fixed \((\omega,C,x)\). For a path
with jumps \(x_{i-1}\to x_i\) up to time t, the log likelihood
of the weighted-rate law relative to the ordinary law is
\[
 \sum_i h_{x_{i-1}x_i}
     -\int_0^t\sum_{y\sim X_s}\omega_{X_sy}
                                      (e^{h_{X_sy}}-1)\,ds .
 \tag{SC18}
\]
This follows by multiplying the jump-rate densities and
holding-time exponential factors. There is no division by a
closed-edge rate: closed transitions are absent under both laws.

Taking expectations by the jump compensator gives
\[
 D(P_{x,t}^{w}\Vert P_{x,t}^{0})
 =E^{w}_x\int_0^t\sum_{y\sim X_s}\omega_{X_sy}
             [e^{h_{X_sy}}h_{X_sy}-e^{h_{X_sy}}+1]\,ds,
\]
\[
 D(P_{x,t}^{0}\Vert P_{x,t}^{w})
 =E^{0}_x\int_0^t\sum_{y\sim X_s}\omega_{X_sy}
                         [e^{h_{X_sy}}-1-h_{X_sy}]\,ds .
\]
Both brackets are bounded by \(C_Lh^2\) on the allowed interval.
Consequently, uniformly in every C, \(\omega\), and x,
\[
 \boxed{
 D_{\rm sym}(P_{x,t}^{w},P_{x,t}^{0})\le C_LD\,t/R^2,\qquad
 \|P_{x,t}^{w}-P_{x,t}^{0}\|_{\rm TV}
                   \le\min\{1,C_L\sqrt t/R\}.}
 \tag{SC19}
\]
The same estimates hold for the full joint laws obtained by first
sampling \((\omega,C,x)\) under SC6. Their initial marginal is
identical, so the relative entropies simply average.

These are estimates on the **entire auxiliary walk path**.
They allow any bounded collection of observations along that path
without a separate cost per observation. They are not a relative
entropy estimate between two physical Gibbs measures.

## 5. A paid ordinary-walk autocorrelation criterion

Write \(a=Q-c\), with \(B_c=\|q_0-c\|_\infty\), and define
\[
 H_R(t;c)=\langle a,e^{-tA_R}a\rangle_R
     =\|e^{-tA_R/2}a\|_R^2
     =\int e^{-t\lambda}\,d\nu_{R,c}(\lambda).
 \tag{SC20}
\]
Thus \(H_R(t;c)\ge0\), it decreases in t, and
\[
                  \lim_{t\to\infty}H_R(t;c)=\nu_{R,c}(\{0\}).
 \tag{SC21}
\]
The time limit in SC21 is taken at a fixed R. Interchanging it
with \(R\to\infty\) needs a separate estimate.

The ordinary-walk quantity is concrete:
\[
 C_R^0(t;c)
   =E_{\mathbb P_R}\!
      \left[(q_x-c)E_x^\omega(q_{X_t}-c)\right],
 \tag{SC22}
\]
where the expectation inside uses rates \(\omega_{xy}\).
The initial root law is generally not stationary for that
ordinary walk, so nonnegativity of SC22 is not assumed.
The whole-path comparison SC19 gives
\[
 \boxed{
 |C_R^0(t;c)-H_R(t;c)|
          \le C_L B_c^2\min\{1,\sqrt t/R\}.}
 \tag{SC23}
\]
It follows that
\[
 \boxed{
 \nu_{R,c}(\{0\})
       \le [C_R^0(t;c)]_+
                   +C_LB_c^2\min\{1,\sqrt t/R\}.}
 \tag{SC24}
\]

Consequently, if a fixed c and times \(t_R\to\infty\) obey
\[
 t_R=o(R^2),\qquad C_R^0(t_R;c)\longrightarrow0,
 \tag{SC25}
\]
then SC13, SC16 and SC24 prove whole-field fixed-scalar matching.
For example its one-source error is bounded by
\[
 \epsilon_{R,2}
   +\left([C_R^0(t_R;c)]_+
                         +C_LB_c^2\sqrt{t_R}/R\right)^{1/2}.
 \tag{SC26}
\]
If c is replaced by \(m_R\), the same argument pays the
running-scalar projection, with the separate amplitude obligation
unchanged. In that case \(B_{m_R}\le Cv^2\), so the transport
term inside the square root is \(O(v^4\sqrt t/R)\).

There is a corresponding mark-specific low-frequency criterion.
For every \(\lambda>0\),
\[
 e^{-t\lambda}\nu_{R,c}([0,\lambda])
      \le H_R(t;c)
      \le\nu_{R,c}([0,\lambda])
                       +e^{-t\lambda}\nu_{R,c}([0,\infty)).
 \tag{SC27}
\]
If
\[
 \lambda_R\downarrow0,\quad R^2\lambda_R\longrightarrow\infty,
 \quad \nu_{R,c}([0,\lambda_R])\longrightarrow0,
 \tag{SC28}
\]
choose \(t_R=R/\sqrt{\lambda_R}\). Then
\(t_R/R^2\to0\) and \(t_R\lambda_R\to\infty\), proving SC25
through SC23 and SC27. This asks for a spectral estimate for
the complete mark, not a spectral gap for all cluster functions.

SC25 and SC28 are sufficient criteria. They are deliberately
not called necessary: positive eigenvalues can tend to zero
while the exact finite-R scalar atom tends to zero. Section 8
identifies that possible extra mass exactly.

## 6. Ward constraints as quantitative zero-mode information

Let
\[
 B(\omega)=k_0(\omega)-I_0(\omega)
\]
and use the complete radial moments
\[
 \rho_j(\omega)=E_{\pi_\omega}r_0^j,\qquad
 m_{k,e}(\omega)=E_{\pi_\omega}[r_e^{2k}r_0].
\]
CM33 defines, for \(k\ge0\),
\[
 F_k(\omega)
 =4g(\rho_{2k+3}-\rho_{2k+1})
      -2k\rho_{2k-1}
      -\beta\sum_{|e|_1=1}m_{k,e}.
 \tag{SC29}
\]
The middle term is omitted when \(k=0\).
These functions are bounded and continuous, with complete
quasilocal finite-integral approximants, by the fixed-bond
expansion of CC. No product replacement of the mixed moments
is made.

For a bond function F let \(F^\sharp(\omega,C,x)=F(\tau_x\omega)\).
CM31 and CM36 give the inherited actual-law bounds
\[
 \boxed{
 \|\Pi_R B^\sharp\|_R\le C_g\tau_R,\qquad
 \|\Pi_RF_k^\sharp\|_R\le C_{g,k}\tau_R,\qquad
 \tau_R=\chi_R^{-1/2}+R^{-1}=O_g(R^{-2/3}).}
 \tag{SC30}
\]
Equivalently, the scalar spectral atoms of these contact marks
are \(O_{g,k}(\tau_R^2)\). Their *total* \(L^2(\mathbb P_R)\)
norms need not tend to zero.

For any invariant random variable \(Z_R=Z_R(\omega,C)\),
Cauchy--Schwarz and SC10 give
\[
 |\langle Z_R,F_k^\sharp\rangle_R|
       \le C_{g,k}\tau_R\|Z_R\|_R,
 \qquad
 |\langle Z_R,B^\sharp\rangle_R|
       \le C_g\tau_R\|Z_R\|_R.
 \tag{SC31}
\]
Thus the constraints are small against the whole finite-R
invariant sector, not merely after taking their unconditional mean.

### 6.1 A Poisson--Ward approximation certificate

Let \(W_1,\ldots,W_m\) be any finite selection from
\(B,F_0,F_1,\ldots\), with constants \(K_j\) in SC30.
For any \(H_R\in\mathcal H_R\), coefficients \(a_j\), and scalar c,
\(\Pi_RA_RH_R=0\). Hence
\[
 \boxed{
 \sqrt{\nu_{R,c}(\{0\})}
 \le
 \left\|Q-c-A_RH_R-\sum_{j=1}^m a_jW_j^\sharp\right\|_R
               +\tau_R\sum_{j=1}^mK_j|a_j|.}
 \tag{SC32}
\]
This is an actual sufficient estimate with a paid contact cost.
It does not assert that a useful approximation \(H_R,a_j\) exists.

There is an exact unregularized variational identity without
the Ward terms:
\[
 \boxed{
 \nu_{R,c}(\{0\})
      =\inf_{H_R\in\mathcal H_R}
                          \|Q-c-A_RH_R\|_R^2.}
 \tag{SC33}
\]
Indeed the closure of the range of the bounded self-adjoint
operator \(A_R\) is the orthogonal complement of its kernel.
No bounded inverse or Poincare inequality is inferred.
The resolvent candidate
\(H_R=(A_R+\lambda)^{-1}(Q-c)\) gives the explicit residual
\[
 \|Q-c-A_RH_R\|_R^2
     =\int\left(\frac{\lambda}{\lambda+s}\right)^2
                                            d\nu_{R,c}(s).
 \tag{SC34}
\]
This retains, rather than hides, any low-frequency cost.

A local version can be checked on finite bond patterns. For a
bounded local bond function H put
\[
 \mathcal A_0H=-\mathcal LH,\qquad
 \mathcal LH(\omega)=
       \sum_{|e|_1=1}\omega_{0e}[H(\tau_e\omega)-H(\omega)].
\]
The rate bound SC17 gives
\[
       \|A_RH^\sharp-(\mathcal A_0H)^\sharp\|_\infty
                                  \le C_L\|H\|_\infty/R.
\]
Therefore SC32 implies
\[
 \boxed{
 \sqrt{\nu_{R,c}(\{0\})}
 \le\|q_0-c-\mathcal A_0H-\sum_j a_jW_j\|_{L^2(\mathbb P_R)}
        +C_L\|H\|_\infty/R
        +\tau_R\sum_jK_j|a_j|.}
 \tag{SC35}
\]
The notation in the first norm includes evaluation at the sampled
root, as in \(F^\sharp\).

To make this finite, use the uniform finite-integral approximants
\(q^{[\ell]}\), \(W_j^{[\ell]}\) supplied by CC:
\[
 \|q_0-q^{[\ell]}\|_\infty\le\delta_{q,\ell}\to0,\qquad
 \|W_j-W_j^{[\ell]}\|_\infty\le\delta_{j,\ell}\to0.
\]
For each fixed j the errors decay exponentially, with its
fixed-moment constant retained. If a specified bounded local H
and coefficients obey the finite-pattern inequality
\[
 \sup_\omega
 |q^{[\ell]}-c-\mathcal A_0H-\sum_j a_jW_j^{[\ell]}|
                                                     \le\zeta,
\]
then
\[
 \boxed{
 \sqrt{\nu_{R,c}(\{0\})}
 \le\zeta+\delta_{q,\ell}+\sum_j|a_j|\delta_{j,\ell}
       +C_L\|H\|_\infty/R+\tau_R\sum_jK_j|a_j|.}
 \tag{SC36}
\]
The supremum only uses the finite union of the stated bond supports.
The approximants are the prescribed finite radial integrals,
not an unrecorded hardening truncation.

In particular a sequence of such certificates, with common c
and first three terms tending to zero, would prove fixed-scalar
matching by first sending R to infinity at a fixed certificate
and then refining it. A growing certificate can instead use the
explicit last two budgets. No such vanishing certificate is
constructed here. Failure of this sufficient *uniform* certificate
would not disprove matching under the actual cluster distribution.

## 7. Amplitude drift lies in the same scalar sector

GS already separates projection from amplitude drift. For the
complete mark this distinction has an exact zero-mode expression.

Let
\[
 h_R(x)=\frac{\partial_{\log R}w_R(x)}{w_R(x)}
       =\sum_{j=1}^3\frac{x_j}{R}\tanh(x_j/R),\qquad
 b_R(\omega,C)=\eta_{C,R}(h_R).
 \tag{SC37}
\]
The last expression means the empirical average of the displayed
absolute-position function; \(h_R\) is not a bond mark.
The cube/source envelope of GS gives
\[
 E_{\mathbb P_R}h_R^2
  =\frac{E[S(w_R)S(w_Rh_R^2)]}{V_R}\le C,\qquad
                                  \|b_R\|_R\le C.
 \tag{SC38}
\]
Here \(h(z)^2\theta(z)\) is a fixed nonnegative Schwartz
profile. All source sums and their derivatives are absolutely
convergent.

The corrected field \(s_xq_x\) and the sign field are stationary
and reflection covariant. Differentiating their regression
coefficient gives, as in GS32,
\[
 \frac{dm_R}{d\log R}
       =\frac{2E[(Y_R-m_RS_R)S(w_Rh_R)]}{V_R}.
\]
Conditional coloring identifies the right side exactly as
\[
 \boxed{
 \frac{dm_R}{d\log R}
       =2\langle\Pi_R(Q-m_R),b_R\rangle_R,\qquad
 \left|\frac{dm_R}{d\log R}\right|\le C e_R.}
 \tag{SC39}
\]
Thus the amplitude drift sees the scalar zero mode, not the
entire mark variance or all its positive spectrum.
An absolutely convergent budget
\(\int_1^\infty e_R\,dR/R<\infty\) pays a fixed scalar.
Without such a budget, the exact signed integral must still
converge. This is the existing GS amplitude obligation expressed
in the complete mark coordinates.

## 8. The exact excess zero atom in an empirical rooted limit

Let \(\Lambda_R\) be CM's law of the random measure
\(\eta_{C,R}\). Along a subsequence write
\(\Lambda_R\Rightarrow\Lambda\). CM proves that almost every
\(\eta\) under \(\Lambda\) is reversible for the ordinary
root-walk generator \(\mathcal L\), satisfies mass transport,
has an infinite root cluster, and obeys
\(\eta(B)=\eta(F_k)=0\) for all k.

For a fixed c let \(\nu_{\eta,c}\) be the spectral measure of
\(q_0-c\) for \(\mathcal A_0=-\mathcal L\) on \(L^2(\eta)\).
These measures have support in \([0,2D]\), and set
\[
                       \nu_{\Lambda,c}
                                  =\int\nu_{\eta,c}\,d\Lambda(\eta).
 \tag{SC40}
\]
This averaged measure is well defined, for example by its
bounded polynomial moments or Laplace transforms.

**Proposition.**
Along the same subsequence,
\[
 \boxed{\nu_{R,c}\Rightarrow\nu_{\Lambda,c},}
 \tag{SC41}
\]
but its finite zero atom has the separate limit
\[
 \boxed{
 \lim_R\nu_{R,c}(\{0\})
                 =E_\Lambda[\eta(q_0)-c]^2.}
 \tag{SC42}
\]

For SC41, the uniform rate difference is \(O(R^{-1})\).
For every fixed n, telescoping the bounded powers shows that
\(A_R^n(Q-c)\) differs uniformly from
\((\mathcal A_0^n(q_0-c))^\sharp\) by \(O_n(R^{-1})\).
The latter is a bounded continuous bond function, because
\(q_0\) is continuous and \(\mathcal L\) is a bounded
Feller generator. Consequently
\[
 \langle Q-c,A_R^n(Q-c)\rangle_R
 \longrightarrow
 E_\Lambda\eta[(q_0-c)\mathcal A_0^n(q_0-c)].
\]
The spectra have a common compact interval by SC9. Polynomial
approximation therefore proves weak convergence of the positive
spectral measures. SC42 follows independently from SC12:
\(\eta\mapsto[\eta(q_0)-c]^2\) is bounded and continuous.

Let \(\Pi_\eta\) be the invariant projection of the ordinary
root walk on \(L^2(\eta)\). The atom in the limiting spectral
measure is
\[
 \nu_{\Lambda,c}(\{0\})
             =E_\Lambda\|\Pi_\eta(q_0-c)\|_{L^2(\eta)}^2.
\]
Since \(\eta(\Pi_\eta q_0)=\eta(q_0)\), SC42 gives the exact
nonnegative difference
\[
 \boxed{
 \nu_{\Lambda,c}(\{0\})-\lim_R\nu_{R,c}(\{0\})
       =E_\Lambda\operatorname{Var}_{\eta}(\Pi_\eta q_0)
       \ge0.}
 \tag{SC43}
\]
Equivalently, after centering by the limiting \(m_R\),
\[
 \boxed{
 \nu_{\Lambda,m}(\{0\})
  =\operatorname{Var}_\Lambda(\eta(q_0))
       +E_\Lambda\operatorname{Var}_{\eta}(\Pi_\eta q_0).}
 \tag{SC44}
\]
The first term is exactly the limiting best-scalar defect.
The second is additional invariant variation inside individual
empirical laws.

This is the precise possible failure of interchanging the limits
in SC21. Positive eigenvalues may accumulate at zero and account
for the second term. No occurrence or positive size of that term
in the actual model is asserted. If it vanishes, the zero atom
is continuous along this subsequence. If it does not, proving
full mark autocorrelation decay would remove more than the
scalar matching problem requires.

The same distinction applies to the Ward hierarchy. From SC30,
the exact finite atom for each \(F_k\) tends to zero, and CM
already gives \(\eta(F_k)=0\). Nevertheless its weak spectral
limit has atom
\[
                  E_\Lambda\|\Pi_\eta F_k\|_{L^2(\eta)}^2
                =E_\Lambda\operatorname{Var}_{\eta}(\Pi_\eta F_k).
 \tag{SC45}
\]
It is not proved zero by its vanishing empirical mean alone.
Thus the full list of Ward means cannot silently be promoted
to constraints on every ergodic component of every rooted limit.
A separate control of spectral mass approaching zero, or an
actual completeness argument such as a vanishing SC36
certificate, would be needed for that further conclusion.

### 8.1 A concurrent Ward correction exposes the quadratic-degree atom

The prepublication refresh at
b2c4eaf1beab10d122b1e41e585ef6ad4ede2864 added session 7's
[bond-observable response, BD][BD], read in full. Its
BD38--BD47 gives an improved **complete actual-quartic** mark.
This can be inserted into the present spectral construction
without changing the scalar target.

For \(p_\beta=1-e^{-2\beta}\), put
\[
 h_\beta=e^{-2\beta}b_\beta^2,\qquad
 D_1=b_\beta(24\beta+\tfrac{15}{2})+\tfrac32h_\beta,
 \qquad
 Z_\beta=162\beta^2+36\beta-\tfrac{87}{8}
                                      +36\beta^2/p_\beta.
\]
The new exact mark and its relation to SC1 are
\[
 q_0^{[2]}=(\tfrac32+6\beta v)\rho_1-\tfrac12\rho_3
                                      +v^2D_1(I_0-k_0),
\]
\[
 \boxed{
 q_0^{[2]}-q_0=-vF_0+(v b_\beta-v^2D_1)B.}
 \tag{SC46}
\]
The second line is direct substitution of SC29 at \(k=0\).
BD43 pays the all-fixed-moment physical replacement by this
mark, with its explicit vanishing source error. BD45 also
retains the exact higher-order remainder:
\[
 \boxed{
 q_0^{[2]}
   =z_{g,\beta}+v^2[Z_\beta-\tfrac32b_\beta^2 k_0^2]
                                      +r_0^{[3]},\qquad
 \|r^{[3]}\|_{{\rm bond},\kappa}\le C_\kappa v^3.}
 \tag{SC47}
\]
The two-hop geometric terms have been removed by the actual
Ward and opening-intensity contacts, not by substituting an
ordinary-Ising bond law.

Keep exactly the same \(\mathbb P_R,A_R,\Pi_R\), and let
\(\nu_{R,c}^{[2]}\) use \(q^{[2]}\) as its spectral vector.
SC30 and SC46 give
\[
 \|\Pi_R(Q^{[2]}-Q)\|_R
 \le\left[vC_{g,0}
           +|v b_\beta-v^2D_1|C_g\right]\tau_R,
\]
\[
 \boxed{
 \left|\sqrt{\nu_{R,c}^{[2]}(\{0\})}
              -\sqrt{\nu_{R,c}(\{0\})}\right|\longrightarrow0,
 \qquad \eta(q_0^{[2]})=\eta(q_0)
                   \quad\Lambda\text{-almost surely}.}
 \tag{SC48}
\]
The two exact physical replacements also give
\(\|\Pi_R(Q^{[2]}-Q)\|_R
\le\epsilon_{R,2}+\epsilon^{[2]}_{R,2}\), where the latter
error is BD43. Conditional coloring identifies the projected
norm with the normalized difference of the two mark fields.
Thus the exact zero-atom criterion SC16 is unchanged.

There is a useful leading-order spectral diagnostic. Put
\(K(\omega)=k_0(\omega)^2\),
\(\bar K_R=E_{\mathbb P_R}K^\sharp\), and
\(m_R^{[2]}=E_{\mathbb P_R}Q^{[2]}\). Let
\(\nu^K_{R,\bar K_R}\) be the spectral measure of
\(K^\sharp-\bar K_R\) for the same operator. Orthogonal
projection of the complete expansion SC47 gives
\[
 \boxed{
 \left|
 \sqrt{\nu_{R,m_R^{[2]}}^{[2]}(\{0\})}
 -\tfrac32b_\beta^2v^2
                      \sqrt{\nu^K_{R,\bar K_R}(\{0\})}
 \right|\le C_gv^3.}
 \tag{SC49}
\]
This is BD's degree-square reduction expressed in the exact
zero-mode coordinates. The \(O(v^3)\) term is retained: at
fixed g it is not a vanishing mesh error. The full target
remains the atom for the complete \(q^{[2]}\).

The ordinary-Ising six-dimensional degree reduction in
BD1--BD25 is not imported into the quartic law. Only the
actual-quartic representative, its contact replacement and
complete expansion are adopted here.

One distinction from SC43 remains relevant. SC48 preserves
the finite scalar atom asymptotically and every attainable
empirical mark mean. It does not assert equality of the
*weak limiting* spectral atoms for q and \(q^{[2]}\):
the invariant projections of the Ward terms inside a
nonergodic empirical law need not vanish by SC45. The
ordinary-walk autocorrelation test can therefore be easier
for one complete representative than for another, while
both test the same physical scalar question.

## 9. What this advances and what remains

The actual scalar problem now has the exact positive spectral
form SC12--SC16. The reversible weighting is explicit, and its
entire auxiliary path has a paid comparison with the ordinary
cluster walk. This supplies the concrete sufficient test SC25
and the mark-specific low-frequency test SC28 without demanding
a cluster-wide spectral gap.

The Ward constraints pay a finite-R zero-mode budget and a
Poisson--Ward approximation mechanism. Their completeness is
unproved. SC43--SC45 isolate the additional invariant variation
that can appear when positive eigenvalues collapse to zero;
it is distinct from the required common empirical mark mean.

The unresolved task is still to force the scalar atom to vanish
and its mean to converge, or to prove an appropriate approximation
certificate. The one-product-sech-to-whole-field implication is
already paid by GS. No full quartic/Ising universality bridge,
local-IIC uniqueness, same-model scale convergence, transverse
contraction O1, or non-Gaussian conformal limit is claimed.

## Sources and work record

- [CM](conditional-amplitude-mark-matching.md), published in
  581647a3f1438600ed03cb349662f6169a96bf9d: actual complete mark,
  squared-source-mass empirical laws, ordinary-walk smoothing,
  root reversibility, and the degree/radial Ward budgets. Those
  proofs were not independently re-audited.
- [GS], read in full at the starting revision, blob
  2c51a5fd286ac99cca625f0f41e6691e2ec8e3ed: the one-Gaussian
  whole-source theorem, product-sech bridge GS39--GS46, and
  the separate amplitude-drift obligation. SC16 explicitly
  uses that completed theorem.
- [QC], read in full at the starting revision, blob
  42d9cc75374e87cbcd53b9e1b343ff39a341ad98: complete quasilocal
  higher-color reduction and its surviving first-color scope.
  No higher-color estimate is claimed as new here.
- [CC], read in full in the preceding batch: uniform fixed-bond
  complete amplitude expansion, finite-integral approximants,
  exact degree contact and corrected mark. Its hypotheses and
  fixed-g scope remain explicit.
- [BD], read in full at the prepublication revision pinned
  below, blob 70247f5f5a1e6b412e4bff3001d40acf4f2de86c:
  BD38--BD47 supply the concurrent actual-quartic Ward
  correction, all-moment replacement and complete
  squared-degree expansion used in SC46--SC49. The current
  CC edit adds only an introductory continuation pointer;
  its adopted proofs are unchanged. No independent
  re-audit of BD's expansion was undertaken.
- The positive spectral theorem, conditional orthogonal
  projection, and jump-path likelihood formulas used here are
  applied with their operators, kernels, and finite rate bounds
  displayed above. No external mixing theorem is assumed.

The new derivations are analytic. No finite simulation or
numerical spectral extrapolation is used to certify an
infrared assertion. Only this new note was written; prior
notes and other units remain unchanged.

[GS]: https://github.com/TheorySwampland/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/gaussian-scalar-projection.md
[QC]: https://github.com/TheorySwampland/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/quasilocal-color-reduction.md
[CC]: https://github.com/TheorySwampland/ising-model-cache/blob/cda7b232ea2e2dd6aaf430f2127e4e5f292209d8/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/cluster-coefficient-response.md
[BD]: https://github.com/TheorySwampland/ising-model-cache/blob/b2c4eaf1beab10d122b1e41e585ef6ad4ede2864/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/bond-observable-response.md

