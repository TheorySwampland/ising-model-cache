# Complete non-Gaussian latent actions from a fixed-center coupling path

Date: 2026-10-29, America/Los_Angeles. Nineteenth exploration batch.
Starting main: be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1.
Status: forward author derivation from [AGA], [AFI] and [FSA];
not independently reviewed. No literature-priority claim.

## 1. Result

[FSA] reconstructs the complete quadratic retained action using
finite auxiliary sweeps. This note extends the construction to
AGA's non-Gaussian, uniformly convex latent-integral actions.
The path scales the centered latent coupling. It does not assume
that a fractional power of an arbitrary latent moment generating
function is itself a moment generating function.

For the operator budget \(q\le q_0<1\) and trace \(\delta\)
defined below, k exact sweeps at each of N coupling values
give a complete action approximation satisfying

\[
 \begin{split}
 e_k&=\frac{\delta q^k}{2(1-q_0)},\\
 \sup_\tau|\widehat{\mathcal A}_\tau-\mathcal A_\tau|
   &\le\alpha_{k,N}
      =C_{q_0}\delta(\sqrt{e_k}+e_k)
                          +C_{q_0}(\delta+\delta^2)/N,\\
 D(\widehat\mu\Vert\mu^V)&\le\alpha_{k,N}^2/2+e_k,\\
 d_{\rm TV}(\widehat\mu,\mu^V)
   &\le\min\{1,\alpha_{k,N}/2+\sqrt{e_k/2}\}.
 \end{split}
 \tag{CLA1}
\]

No small total trace is required. The construction covers growing
networks of non-Gaussian latent vertex and edge interactions,
including a simultaneous signed microscopic pair action whose
exact diagonal completion is retained. Every polynomial block
radius \(r=R^\theta\), \(0<\theta<1\), has the same finite-sweep
polynomial-accuracy regime as FSA. The extra \(\delta/N\)
term pays curvature of the coupling path.

The approximate law keeps the original retained prior and its
complete approximate action. Exact conditional draws and
expectations are mathematical operations here; no polynomial
running time or Monte Carlo precision theorem is claimed.
The critical retained law, the actual generated critical
remainder, and the conformal-limit target remain separate.

## 2. Actual law and latent curvature

Work first with a finite actual Ising law
\(\mu(d\sigma)=\nu(d\tau)K^\tau(d\sigma)\), disintegrated over
the declared retained spins. Let X be a finite vector of linear
spin observations. Every real linear tilt of the base kernel
is assumed to have covariance at most S, uniformly in the
record and in every further pin. Define

\[
 \begin{split}
 F_\tau(p)&=\log K^\tau e^{p\cdot X},\qquad D^2F_\tau(p)\preceq S,\\
 \rho_U(dy)&=Z_U^{-1}e^{-U(y)}dy,\qquad D^2U\succeq D\succ0,\\
 \psi(u)&=\log\int e^{y\cdot u}\rho_U(dy),\\
 V_\tau(X)&=c_\tau+b_\tau\cdot X+\psi(LX),\\
 K_{\rm curv}&=L^*D^{-1}L,\qquad
 B=D^{-1/2}LSL^*D^{-1/2},\\
 q&=\|B\|\le q_0<1,\qquad
 \delta=\operatorname{Tr}B=\operatorname{Tr}(K_{\rm curv}S).
 \end{split}
 \tag{CLA2}
\]

The dimension of the latent vector may grow. D is a matrix,
not necessarily a scalar or diagonal one. Strict convexity
of U ensures that all its linear exponential moments exist.
Finite-spin X ensures every changed spin normalizer is finite.
For the sparse terminal set, the all-field premise retains
the RT/HF exploratory dependencies; a checkerboard product
base is exact without that premise.

The Brascamp--Lieb variance inequality, applied to every
linear tilt of \(\rho_U\), gives

\[
 D^2\psi(u)=\operatorname{Cov}_{\rho_{U,u}}(y)
          \preceq D^{-1},\qquad
 \rho_{U,u}(dy)=e^{y\cdot u-\psi(u)}\rho_U(dy).
 \tag{CLA3}
\]

This is the primary uniform-convexity input in [B,
Theorem 1.15][B], also used explicitly in AGA. It proves
that \(\psi\) is convex with controlled Hessian; no
symmetry or Gaussian form of the latent law is assumed.

All affine retained contributions stay in \(c_\tau,b_\tau\).
Additional real backgrounds can be absorbed into the
base kernel. If such a background is part of the requested
change of the original law, its exact conditional log
normalizer must also be included in \(c_\tau\). This
bookkeeping is required before comparing full normalizers.

## 3. One self-consistent reference for the whole path

Set \(T=D^{-1/2}L\), \(Z=TX\) and
\(\varphi(z)=\psi(D^{1/2}z)\). Then
\(D^2\varphi\preceq I\) and the covariance of Z in every
linear tilt is at most B. Define
\(\widetilde F_{\tau,b}(v)=\log K^\tau_b e^{v\cdot Z}\).
The map
\[
 z\longmapsto
       \nabla\widetilde F_{\tau,b}(\nabla\varphi(z))
\]
has Lipschitz constant at most q: its derivative is a
covariance matrix of norm at most q times a Hessian of
norm at most one. Thus it has a unique fixed point.
Equivalently there is a uniquely determined reference

\[
 \begin{split}
 m_\tau&=Q_\tau X,\qquad
 \bar y_\tau=\nabla\psi(Lm_\tau),\\
 p_\tau&=b_\tau+L^*\bar y_\tau,\qquad
 Q_\tau=K^\tau_{p_\tau},\\
 T_\tau^{\rm act}
    &=c_\tau+F_\tau(p_\tau)+\psi(Lm_\tau)
                                      -\bar y_\tau\cdot Lm_\tau .
 \end{split}
 \tag{CLA4}
\]

No inverse of S is used. The contraction takes place in
the whitened latent observation Z, so singular features
and noncommuting covariance matrices cause no difficulty.
The fixed point also gives measurable dependence on the
record through iteration. We do not identify this mean
construction with a non-Gaussian auxiliary mode.

Put \(Y_\tau=X-m_\tau\). Direct algebra gives

\[
 \begin{split}
 V_\tau(X)&=c_\tau+p_\tau\cdot X
        +\psi(Lm_\tau)-\bar y_\tau\cdot Lm_\tau+R_{\tau,1}(X),\\
 R_{\tau,1}(X)&=\psi(Lm_\tau+LY_\tau)-\psi(Lm_\tau)
                                      -\bar y_\tau\cdot LY_\tau,\\
 \mathcal A_\tau&=\log K^\tau e^{V_\tau}
                   =T_\tau^{\rm act}+\log Q_\tau e^{R_{\tau,1}} .
 \end{split}
 \tag{CLA5}
\]

This is an exact action identity. In particular, the
latent normalizer \(\psi(Lm_\tau)\) has not been omitted.

Tilt the latent prior at \(Lm_\tau\), and then center it:

\[
 y\sim\rho_{U,Lm_\tau},\qquad z=y-\bar y_\tau,\qquad
 \bar\rho_\tau=\operatorname{Law}(z),\qquad
 \bar\psi_\tau(u)=\log\bar\rho_\tau e^{z\cdot u}.
 \tag{CLA6}
\]

This centered law has mean zero and a potential with
Hessian at least D. Its normalizer and centering are
specified by CLA3--CLA4. Consequently
\(\bar\psi_\tau(0)=0\), \(\nabla\bar\psi_\tau(0)=0\), and
\(0\preceq D^2\bar\psi_\tau\preceq D^{-1}\).

## 4. Scaling the coupling preserves an exact latent representation

For \(0\le s\le1\) define

\[
 \begin{split}
 H_\tau&=\tfrac12Y_\tau^TK_{\rm curv}Y_\tau,\\
 R_{\tau,s}(X)&=\bar\psi_\tau(sLY_\tau),\\
 0&\le R_{\tau,s}(X)\le s^2H_\tau,\\
 r_\tau(s)&=\log Q_\tau e^{R_{\tau,s}},\qquad
 \mu_{\tau,s}=e^{R_{\tau,s}-r_\tau(s)}Q_\tau .
 \end{split}
 \tag{CLA7}
\]

The endpoints are Q and the exact changed kernel
\(K^{\tau,V}\). The same Q and m are used for every s.
In general \(R_{\tau,s}\ne sR_{\tau,1}\) and
\(R_{\tau,s}\ne s^2R_{\tau,1}\). A generic positive
latent law need not be infinitely divisible, so these
alternative interpolations are not substituted.

The exact thermodynamic score along this path is

\[
 \begin{split}
 W_{\tau,s}(X)&=\partial_s R_{\tau,s}(X)
       =\nabla\bar\psi_\tau(sLY_\tau)\cdot LY_\tau,\\
 0&\le W_{\tau,s}(X)\le2sH_\tau,\\
 0&\le\partial_s W_{\tau,s}(X)
       =(LY_\tau)^TD^2\bar\psi_\tau(sLY_\tau)(LY_\tau)
       \le2H_\tau .
 \end{split}
 \tag{CLA8}
\]

The signs follow by integrating the positive Hessian along
the ray from zero. In particular there is no singular
derivative at s=0 and no third- or fourth-cumulant
assumption on the latent law.

The exact joint probability at s is
\[
 \mathbb P_{\tau,s}(d\sigma,dz)
     =e^{-r_\tau(s)}
       Q_\tau(d\sigma)\bar\rho_\tau(dz)
                            e^{s z\cdot LY_\tau(\sigma)} .
\]
Its alternating conditional draws are

\[
 \begin{split}
 z\mid\sigma&\sim
   e^{s z\cdot LY_\tau-R_{\tau,s}(X)}\bar\rho_\tau(dz),\\
 \sigma'\mid z&\sim(Q_\tau)_{sL^*z},\\
 G_{\tau,s}(\sigma,d\sigma')&=
     \int\mathbb P_{\tau,s}(dz\mid\sigma)(Q_\tau)_{sL^*z}(d\sigma').
 \end{split}
 \tag{CLA9}
\]

The first draw is a linearly tilted, uniformly convex
continuous law. Equivalently sample
\(y\sim\rho_{U,Lm_\tau+sLY_\tau}\) and subtract
\(\bar y_\tau\). The second draw is the complete
linearly tilted actual base-spin kernel. At s=1 its
spin field is exactly \(b_\tau+L^*y\), as in AGA.
No Gaussian approximation to either draw has been made.

The spin marginal is \(\mu_{\tau,s}\), and the auxiliary
posterior Hessian is at least \(D-s^2LSL^*\).
[AFI13][AFI] therefore gives, for every starting law P,

\[
 D(PG_{\tau,s}^k\Vert\mu_{\tau,s})
       \le(s^2q)^kD(P\Vert\mu_{\tau,s}).
 \tag{CLA10}
\]

This is the same directed entropy contraction toward the
exact equilibrium as in AFI. It does not mean that two
arbitrary initial references contract relative entropy.

## 5. Initial entropy and a quadratic-envelope moment

Under Q the vector \(Y_\tau\) is centered and subgaussian
with matrix S, by the all-field covariance premise.
Gaussian integration gives
\[
 \log Q_\tau e^{uH_\tau}
       \le-\tfrac12\log\det(I-uB)
       \le\frac{u\delta}{2(1-uq)}
                 \quad(u\ge0,\ uq<1).
\]
Using CLA7,

\[
 \begin{split}
 D(Q_\tau\Vert\mu_{\tau,s})
   &=r_\tau(s)-Q_\tau R_{\tau,s}
     \le\frac{s^2\delta}{2(1-s^2q)},\\
 \rho_{\tau,s,k}&=Q_\tau G_{\tau,s}^k,\qquad
 D(\rho_{\tau,s,k}\Vert\mu_{\tau,s})
                      \le e_k=\frac{\delta q^k}{2(1-q_0)} .
 \end{split}
 \tag{CLA11}
\]

The next lemma controls H, not merely the smaller
non-Gaussian remainder. Let \(a=(1-q_0)/2\). Then

\[
 \boxed{\quad
 \sup_{\tau,\,0\le s\le1}
   \mu_{\tau,s}e^{aH_\tau/\delta}
       \le M_{q_0}
        =\exp\!\left\{\frac{1+q_0}{2(1-q_0)}\right\}.
 \quad}
 \tag{CLA12}
\]

If \(\delta=0\), then \(H_\tau=0\) Q-almost surely.
The latent coupling to the random part of X is zero,
every remainder is zero and the construction is exact.
Assume below that \(\delta>0\), so \(0<q\le\delta\).

For fixed s, put
\(\Phi(u)=\log Q_\tau e^{R_{\tau,s}+uH_\tau}\),
\(h=a/q\), and \(u_*=a/\delta\le h\).
Convexity and \(\Phi(0)\ge0\) imply

\[
 \begin{split}
 \Phi(u_*)-\Phi(0)
  &\le\frac{q}{\delta}\{\Phi(h)-\Phi(0)\}\\
  &\le\frac{q}{\delta}\log Q_\tau e^{(s^2+h)H_\tau}\\
  &\le\frac{s^2q+a}{2(1-s^2q-a)}
   \le\frac{1+q_0}{2(1-q_0)} .
 \end{split}
 \tag{CLA13}
\]

The Gaussian bound is applicable since
\((s^2+h)q\le q_0+a<1\). This proves CLA12,
without a lower comparison between \(R_{\tau,s}\)
and H. More generally the proof applies to any remainder
between zero and \(s^2H\). It does not assert an
auxiliary sampling representation for every such remainder.

CLA12 and \(0\le W_{\tau,s}\le2H_\tau\) give
uniform polynomial moments and a centered exponential
moment of \(W_{\tau,s}/\delta\). The entropy variational
argument used in FSA12--FSA13 consequently gives

\[
 \begin{split}
 \mu_{\tau,s}H_\tau^j&\le C_j\delta^j,\qquad j\ge1,\\
 |\rho W_{\tau,s}-\mu_{\tau,s}W_{\tau,s}|
    &\le C\delta(\sqrt d+d),\qquad
                  d=D(\rho\Vert\mu_{\tau,s})<\infty,\\
 \operatorname{Var}_{\mu_{\tau,s}}W_{\tau,s}
    &\le C\delta^2 .
 \end{split}
 \tag{CLA14}
\]

For clarity, centering the exponential moment and expanding
its generating function bounds
\(\log\mu e^{\lambda(W-\mu W)}\le C\delta^2\lambda^2\)
when \(|\lambda|\le c/\delta\). Applying the entropy
inequality with both signs of \(\lambda\) and choosing
\(\lambda\) of order
\(\min\{\sqrt d,1\}/\delta\) proves the middle line.
There is no deterministic spin-count supremum in this step.

## 6. Thermodynamic quadrature and the complete action

Finite-spin X and the all-tilt latent moment bounds
justify differentiation. The actual path has

\[
 \begin{split}
 r_\tau(1)&=\int_0^1 f_\tau(s)\,ds,\qquad
 f_\tau(s)=\mu_{\tau,s}W_{\tau,s},\\
 f_\tau'(s)&=
    \mu_{\tau,s}\partial_sW_{\tau,s}
           +\operatorname{Var}_{\mu_{\tau,s}}W_{\tau,s},\\
 0&\le f_\tau'(s)\le C(\delta+\delta^2).
 \end{split}
 \tag{CLA15}
\]

The first term in the derivative is essential. Omitting it
would incorrectly reuse FSA's quadratic-action path
estimate for a changing non-Gaussian remainder.

At \(s_i=i/N\), \(i=0,\ldots,N-1\), define

\[
 \widehat r_{\tau;k,N}
     =N^{-1}\sum_{i=0}^{N-1}\rho_{\tau,s_i,k}W_{\tau,s_i},
 \qquad
 \widehat{\mathcal A}_\tau
       =T_\tau^{\rm act}+\widehat r_{\tau;k,N}.
 \tag{CLA16}
\]

Each expectation is specified by the original linearly
tilted base law, the latent conditional draws in CLA9,
and the exact score in CLA8. A final additional latent
draw at fixed spin also evaluates that score in expectation:
\(W_{\tau,s}(X)=\mathbb E[z\cdot LY_\tau\mid X]\).
This observation does not include a statistical sampling
error estimate.

CLA14 pays replacement of the equilibrium expectation by
the finite-sweep expectation. CLA15 pays the left-grid
quadrature error. Therefore

\[
 \boxed{\quad
 |\widehat{\mathcal A}_\tau-\mathcal A_\tau|
   \le C\delta(\sqrt{e_k}+e_k)
                   +C(\delta+\delta^2)/N
   =\alpha_{k,N}.
 \quad}
 \tag{CLA17}
\]

All constants depend only on \(q_0\), and the bound is
uniform in the record, additional real fields and
allowed pins. An exact integral over s removes the last
term. The finite version reconstructs the entire
non-Gaussian retained correction, including an extensive
one; it is not a determinant replacement.

Set \(\widehat Z=\nu e^{\widehat{\mathcal A}}\),
\(Z_V=\nu e^{\mathcal A}\), and
\[
 \widehat\mu(d\sigma)
   =\nu^{\widehat{\mathcal A}}(d\tau)\rho_{\tau,1,k}(d\sigma).
\]
The same retained interpolation and entropy chain rule
as FSA17--FSA19 give

\[
 \begin{split}
 |\log\widehat Z-\log Z_V|&\le\alpha_{k,N},\\
 D_{\rm sym}(\nu^{\widehat{\mathcal A}},\nu^{\mathcal A})
                                  &\le\alpha_{k,N}^2,\\
 D(\widehat\mu\Vert\mu^V)&\le\alpha_{k,N}^2/2+e_k,\\
 d_{\rm TV}(\widehat\mu,\mu^V)
       &\le\min\{1,\alpha_{k,N}/2+\sqrt{e_k/2}\}.
 \end{split}
 \tag{CLA18}
\]

Indeed an action error bounded by \(\alpha\) has variance
at most \(\alpha^2\) along every retained interpolation.
Each direction of retained entropy is at most
\(\alpha^2/2\). The conditional entropy is then bounded
by CLA11 in the displayed forward direction. The reverse
full entropy remains unpaid.

## 7. Growing non-Gaussian block networks

Let \(Z_b=W_r^{-1/2}\sum_{i\in B_b}\sigma_i\) for disjoint
r-cubes, with the original critical variance W_r.
Use the adopted MIA/MPA comparison
\(W_r\asymp r^3\chi(r)\), \(\chi(r)\ge cr^{4/3}\).
For a positive semidefinite block quadratic \(A_{\rm bl}\)
and a non-Gaussian latent coupling \(\mathsf L_R\), consider

\[
 \begin{split}
 V_R(Z)&=c+b\cdot Z+\tfrac12Z^TA_{\rm bl}Z
                                 +\psi_R(\mathsf L_RZ),\\
 D^2U_R&\succeq D_R>0,\qquad
 k=\sup_R\|A_{\rm bl}+\mathsf L_R^*D_R^{-1}\mathsf L_R\|<\infty,\\
 q_R&\le CkH_L/\chi(r),\qquad
 \delta_R\le CkH_L\,m_R/\chi(r),\qquad
 m_R\asymp(R/r)^3 .
 \end{split}
 \tag{CLA19}
\]

The independent Gaussian representing \(A_{\rm bl}\)
can be stacked with the non-Gaussian latent variables.
The operator budgets add as quadratic forms; no action
term is dropped. The trace counts block coordinates in
this representation.

A concrete nonquadratic class uses independent latent
densities proportional to
\(\exp(-d_a y_a^2/2-\lambda_a y_a^4)\), with
\(d_a\ge d_*>0\), \(\lambda_a\ge0\). Writing their
normalized log-Laplace functions as \(\psi_a\), one can take

\[
 \begin{split}
 \psi_R(\mathsf L_RZ)
   &=\sum_b\psi_b(u_bZ_b)
       +\sum_{e=\{b,c\}}\psi_e(v_{e,b}Z_b+v_{e,c}Z_c),\\
 \sup_b\deg(b)&\le d_{\rm gr},\qquad
 |u_b|+|v_{e,b}|+|v_{e,c}|\le C_*,\\
 \|\mathsf L_R^*D_R^{-1}\mathsf L_R\|
       &\le C(d_{\rm gr},C_*,d_*).
 \end{split}
 \tag{CLA20}
\]

The bounded-degree and coefficient bounds pay the operator
norm by the sum of squared local linear forms.
Positive \(\lambda_a\) give non-Gaussian latent laws and
nonquadratic physical log-Laplace interactions. These are
not arbitrary physical quartic potentials: the entire
log-Laplace function, its normalization and its bounded
Hessian remain part of the action. No geometric bound on
the graph edges is needed for CLA18; spatial decay has
separate hypotheses.

A signed block quadratic \(Z^T\mathsf B_RZ/2\) is also
allowed. In microscopic coordinates write
\(J=T_{\rm bl}^*\mathsf B_RT_{\rm bl}\), and use the
exact Ising completion \(A_{\rm mic}=J+D_{\rm mic}\succeq0\).
Keep \(-\operatorname{Tr}D_{\rm mic}/2\) in c.
Stack its Gaussian representation with the nonlinear
block coupling. If \(\|\mathsf B_R\|\le k_2\) and the
nonlinear budget is \(k_{\rm nl}\), then

\[
 \begin{split}
 q_R&\le C(2k_2+k_{\rm nl})H_L/\chi(r),\\
 \delta_R&\le d_R q_R,\qquad
 d_R\le CR^3
             \quad\text{for the microscopic representation}.
 \end{split}
 \tag{CLA21}
\]

Retained-only terms and cross terms are kept in the
record-dependent action and fields. The diagonal is
constant on microscopic Ising spins, not on normalized
block variables. A sharper active trace may be used,
but the conservative microscopic count in CLA21 is
sufficient below.

For every \(r=\lfloor R^\theta\rfloor\), \(0<\theta<1\),
choose the growing terminal period by the existing
envelope \(H_{L(R)}\le R^{2\theta/3}\).
Then, uniformly along all sufficiently large real R,

\[
 q_R\le CR^{-\beta},\qquad
 \delta_R\le CR^{d_0-\beta},\qquad
 \beta=2\theta/3,\qquad
 d_0=
 \begin{cases}
 3(1-\theta),&\text{positive block representation},\\
 3,&\text{signed microscopic completion}.
 \end{cases}
 \tag{CLA22}
\]

With \(e_{k,R}\le1\), the action error is bounded by
\[
 \alpha_{k,N,R}\le
   CR^{3d_0/2-\beta(k+3)/2}
      +C\{R^{d_0-\beta}+R^{2(d_0-\beta)}\}/N .
\]
Thus for any p>0 it is sufficient to choose

\[
 \beta(k+1)>d_0+2p,\qquad
 \beta(k+3)>3d_0+2p,\qquad
 N_R\ge R^{2d_0+p}.
 \tag{CLA23}
\]

This gives action and total-variation error \(O(R^{-p})\)
and directed full entropy \(O(R^{-2p})\), with fixed k.
The term linear in \(\delta\) does not change this sufficient
grid size. No particular polynomial rate for the terminal
period L is assumed.

For a checkerboard product base the microscopic covariance
majorant is S=I. The same theorem then holds without RT/HF,
with \(q_R\le C r^{-4/3}\) and
\(\beta=4\theta/3\) in CLA22--CLA23. Its retained set is
dense and its retained critical law remains nontrivial.

## 8. Complete source experiments and composition boundaries

All preceding bounds are uniform over additional real
linear fields. Reconstructing separately at h gives

\[
 \left|\log\frac{\widehat Z_h}{\widehat Z_0}
           -\log\frac{Z_h}{Z_0}\right|\le2\alpha .
 \tag{CLA24}
\]

This family of reconstructed laws need not be the
exponential family generated by one zero-source surrogate.
For that latter comparison, FSA21's exact common-tilt
inequality applies:
\[
 D(P^S\Vert Q^S)\le e^{\operatorname{osc}S}D(P\Vert Q).
\]
It follows by attaching the same acceptance indicator
with probability \(e^{S-\sup S}\) to both measures and
using the entropy chain rule.

In the regime CLA22, take

\[
 k_R=\lceil R\rceil,\qquad N_R=\lceil e^R\rceil.
 \quad\Longrightarrow\quad
 \alpha_R+
 D(\widehat\mu_R\Vert\mu_R^V)+
 d_{\rm TV}(\widehat\mu_R,\mu_R^V)\le e^{-cR}
 \tag{CLA25}
\]

for some c>0 and all sufficiently large R.
The original physical normalization gives
\(|X_R(f)|\le C_fR^{5/6}\) for each fixed Schwartz test.
Consequently this one surrogate pays the following
same-prior experiments:

\[
 \begin{split}
 \sup_{\zeta\in C_{\mathbb C}}
 \left|\widehat\mu_Re^{\sum_j\zeta_jX_R(f_j)}
        -\mu_R^Ve^{\sum_j\zeta_jX_R(f_j)}\right|&\longrightarrow0,\\
 \left|\widehat\mu_R\prod_jX_R(f_j)^{n_j}
        -\mu_R^V\prod_jX_R(f_j)^{n_j}\right|&\longrightarrow0,\\
 \sup_{h\in C_{\mathbb R}}
 D\!\left(\widehat\mu_R^{\,\sum_jh_jX_R(f_j)}
       \,\middle\Vert\,
       (\mu_R^V)^{\,\sum_jh_jX_R(f_j)}\right)&\longrightarrow0 .
 \end{split}
 \tag{CLA26}
\]

Here the compact source sets, the tests and the moment
orders are fixed. Real log-normalizer differences vanish
uniformly as well. The proof is FSA's deterministic
\(e^{CR^{5/6}}\) source bound versus the exponential
error in CLA25. It does not assume a common Gaussian
moment envelope for the changing retained prior.
Nor does it establish a limit or bounded moments for
the exact sequence \(\mu_R^V\).

There are two useful composition rules with different
content. Independent latent actions can be stacked
before this construction, paying the sum of their
curvature matrices as in CLA19. Alternatively one can
apply the theorem over an exact changed base kernel
whose all-field covariance has already been paid, for
example a base in [CSA]'s complete multispin neighborhood.
Its actual retained prior and every previous action
normalizer must then be retained. An approximate base
kernel cannot be substituted without a separate
propagation-of-error argument; CLA18 does not provide
that argument automatically.

## 9. Scope and remaining critical problem

The new step is the fixed-center scaled-coupling path
for a non-Gaussian latent action. It stays inside the
exact auxiliary class, has a regular thermodynamic
score, and supplies a finite complete-action construction
with controlled full-law error at large trace.

The following boundaries remain:

* A positive log-Laplace representation with a uniformly
  convex latent potential and q<1 is an actual premise.
  General bounded-Hessian physical potentials need not
  have such a representation. No fractional convolution
  law is assumed.
* Sparse-terminal applications retain RT/HF's declared
  covariance premise. The conditional base is always
  the actual correlated kernel, not an independent
  surrogate substituted by analogy.
* Conditional draws and the score expectations may
  require substantial computation. No finite-precision
  algorithm or stochastic estimator guarantee is
  asserted here.
* The full original retained law is kept. A more
  accurate conditional surrogate does not solve that
  law or identify an autonomous critical action map.
* FSA's exact smooth generated-star representation
  fails the critical operator budget. [LCI] further
  studies whether linear latent conditioning can
  repair that specified representation. Neither
  result is evaded by the interpolation in CLA7.
* The critical thermal direction, ordered filtered
  response, cross-prior universality and same-model
  spatial scale convergence still need their own
  estimates. The full original conformal-limit
  proposition remains open.

For a fixed finite active action the formulas pass to
the already constructed infinite terminal kernel by
finite-volume approximation: X is bounded, the latent
moments have the displayed common bounds, and all
normalizers remain explicit. This does not define an
uncontrolled infinite extensive action or an infinite
retained partition function.

## Sources

[AGA]: auxiliary-gaussian-actions.md
[AFI]: auxiliary-functional-inequalities.md
[FSA]: finite-sweep-action-reconstruction.md
[MPA]: microscopic-pair-action-closure.md
[MIA]: mesoscopic-interaction-actions.md
[CSA]: coupled-spatial-action-stability.md
[LCI]: latent-conditioning-index.md
[B]: https://cims.nyu.edu/~bauerschmidt/teaching/darmstadt2018/darmstadt.pdf

* [AGA]: exact positive latent-integral actions and all-field
  covariance transfer with the complete retained normalizer.
* [AFI12--AFI15][AFI]: exact auxiliary sweep and its directed
  relative-entropy contraction.
* [FSA][FSA]: the quadratic predecessor, the convex-increment
  idea, retained entropy interpolation and complete-source
  comparison. CLA7--CLA17 supply the non-Gaussian extension.
* [MPA][MPA] and [MIA][MIA]: microscopic diagonal completion,
  normalized block observations and physical-field scales.
* [CSA][CSA] and [LCI][LCI]: the other nineteenth-batch
  action-stability and representation-boundary developments.
* Roland Bauerschmidt, [A short course on spin systems][B],
  section 1.4, Theorem 1.15: the inverse-Hessian variance
  inequality applied to the tilted continuous latent prior.
  The coupling path, score and error derivations are
  supplied explicitly in this note.
