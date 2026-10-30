# Conditional functional inequalities from auxiliary actions

Date: 2026-10-29 (America/Los_Angeles). Eighteenth session-8 exploration
batch, starting from main 14498d1dd732da587d4f1fb170b9e32a9ef8da6e.
The root AGENTS and this unit's ENTRY were read in full. This is a forward
author derivation extending [AGA], not an independent review.

## 1. Result and scope

The auxiliary construction in [AGA] controls every conditional observable,
not only the covariance of the observed spin vector. Its same spectral
budget \(q<1\) gives

\[
\boxed{
\begin{aligned}
 \operatorname{Var}_{\bar K}F
   &\le \frac1{1-q}\int\operatorname{Var}_{K_y}F\,\pi(dy),\\
 \operatorname{Ent}_{\bar K}f
   &\le \frac1{1-q}\int\operatorname{Ent}_{K_y}f\,\pi(dy),
 \qquad f\ge0.
\end{aligned}}
\tag{AFI1}
\]

Here \(\bar K\) is the actual changed terminal kernel, \(K_y\) is an exact
linearly tilted base kernel, and \(\pi\) is the exact auxiliary posterior.
No factor depending on the number of spins, latent dimension, trace, or
external-field magnitude enters AFI1. The entropy assertion requires the
strong-convexity logarithmic Sobolev inequality for the continuous
auxiliary posterior; its precise use is proved below. It does not assume
a spin logarithmic Sobolev inequality.

There are three consequences with distinct premises.

1. The spin-to-auxiliary channel contracts relative entropy toward its
   fixed equilibrium reference by \(q\). One exact auxiliary Gibbs sweep
   contracts it by at least the same factor. This conclusion needs only
   the all-linear-tilt covariance hypothesis of [AGA].
2. An all-field heat-bath Poincare inequality for the base terminal kernel
   transfers with the multiplier \((1-q)^{-1}\). A concrete base constant
   is derived here from the overlapping-block contraction in [RT].
   This specialization retains RT1--RT2 and their exploratory [HF13]
   input. It applies to dense signed pair and convex latent block
   actions, even when the added action has no spatial decay.
3. A separately established entropy tensorization inequality transfers
   with the same multiplier. This base premise is paid exactly for the
   checkerboard terminal kernel of the nearest-neighbor model: the
   hidden parity is a product after fixing the other parity. For the
   sparse-period terminal kernels, [RT]'s coupling result alone is not
   asserted to pay it.

These are inequalities inside a fixed retained record. The critical
retained law, its entropy and response, and the spatial score problem
remain separate. No unconditional critical gap or O1 certificate is
claimed.

## 2. Exact conditional law and hypotheses

Fix a retained record \(\tau\), a finite hidden spin set \(V\), and a real
field background \(h\). Suppress \(\tau\) in the notation. Let \(K_h\) be
the strictly positive base spin law, and \(X=X(\sigma)\) an observation in
a finite-dimensional Euclidean space \(E\). Adopt the [AGA] hypothesis

\[
\begin{aligned}
 \Lambda_h(p)&=\log K_h e^{p\cdot X},\\
 C_h(p)&=D^2\Lambda_h(p)
       =\operatorname{Cov}_{(K_h)_p}(X)\preceq S
       \quad\text{for every }p\in E,\\
 (K_h)_p(d\sigma)&=
       e^{p\cdot X(\sigma)-\Lambda_h(p)}K_h(d\sigma).
\end{aligned}
\tag{AFI2}
\]

The deterministic positive semidefinite matrix \(S\) may be singular.
Uniformity in \(\tau,h,V\) means that the declared majorant has the same
uniformity. When applying [RT], \(X\) is linear in the hidden spins,
possibly a block map, so every \(p\cdot X\) is an allowed real linear
spin field. General nonlinear observations satisfying AFI2 are permitted
in AFI1, but do not automatically inherit the RT base inequalities.

Let \(y\in\mathbb R^d\), let \(L:E\to\mathbb R^d\), and let
\(\rho_U(dy)=Z_U^{-1}e^{-U(y)}dy\), with
\(U\in C^2\) and \(D^2U\succeq D\succ0\). Define

\[
\begin{aligned}
 V_{\rm act}(X)&=\log\int e^{y\cdot LX}\rho_U(dy),\\
 B&=D^{-1/2}LSL^*D^{-1/2},\qquad q=\|B\|<1,\\
 M&=D-LSL^*\succ0,\\
 \mathbb P(d\sigma,dy)&=
  \frac{K_h(d\sigma)e^{y\cdot LX(\sigma)}\rho_U(dy)}
       {K_h e^{V_{\rm act}(X)}},\\
 \bar K&=(K_h)^{V_{\rm act}},\qquad
 K_y=(K_h)_{L^*y},\\
 \pi(dy)&=
  \frac{e^{\Lambda_h(L^*y)}\rho_U(dy)}
       {K_h e^{V_{\rm act}(X)}}.
\end{aligned}
\tag{AFI3}
\]

All normalizers in AFI3 are retained. In particular,
\(\bar K=\int K_y\,\pi(dy)\), and the potential of \(\pi\) is
\(U-\Lambda_h\circ L^*\), up to a constant, with Hessian at least \(M\).
The construction is exact for a finite spin space. The matrix \(M\) is
constant; the entropy proof below does not replace it by a variable
inverse Hessian.

Integrating AFI2 along a line gives, at every \(y\),

\[
 K_y\exp\{z\cdot(X-K_yX)\}\le
             \exp\{z^TSz/2\},\qquad z\in E.
\tag{AFI4}
\]

This uniform centered subgaussian estimate is the only spin input in
the entropy part of AFI1.

## 3. Variance factorization for arbitrary observables

For a real spin function \(F\), put
\(g_F(y)=K_yF\) and \(c_F(y)=\operatorname{Cov}_{K_y}(F,X)\).
Differentiation in the exact tilted kernel yields
\(\nabla g_F=Lc_F\). Conditional Cauchy--Schwarz and AFI2 give

\[
 |z\cdot c_F(y)|^2
 \le \operatorname{Var}_{K_y}F\; z^TSz
 \quad(z\in E).
\tag{AFI5}
\]

Equivalently \(c_F=S^{1/2}v_F\), with a choice satisfying
\(\|v_F\|^2\le\operatorname{Var}_{K_y}F\). If \(S\) is singular,
AFI5 first implies that \(c_F\) lies in its range, and the minimum-norm
choice uses \(S^\dagger\). No inverse on a null direction is taken.

The inverse-Hessian variance inequality [BL, (1.3)] and the lower
Hessian bound \(M\) give

\[
\begin{aligned}
 \operatorname{Var}_\pi g_F
 &\le\int c_F^TL^*M^{-1}Lc_F\,d\pi\\
 &\le\frac q{1-q}
          \int\operatorname{Var}_{K_y}F\,d\pi.
\end{aligned}
\tag{AFI6}
\]

For the second line, the squared norm of
\(M^{-1/2}LS^{1/2}\) is \(q/(1-q)\). Indeed the nonzero eigenvalues
are those of \(B(I-B)^{-1}\), by the factorization
\(M=D^{1/2}(I-B)D^{1/2}\). No commutativity of \(D\), \(L\), and
\(S\) is required.

The total-variance identity completes the first half of AFI1 and also
gives the equivalent form

\[
\boxed{
 \operatorname{Var}_\pi(K_yF)
      \le q\,\operatorname{Var}_{\bar K}F.}
\tag{AFI7}
\]

The factor \((1-q)^{-1}\) in AFI1 cannot be improved under these
abstract hypotheses: a scalar Gaussian base, a Gaussian latent
variable, and a linear \(F\) attain it. This sharpness example is an
observation about the abstract inequality, not a claim that a finite
Ising example attains equality.

## 4. Entropy factorization and the auxiliary logarithmic Sobolev step

Use the convention
\(\operatorname{Ent}_\nu f=\nu(f\log f)-\nu f\log\nu f\) for \(f\ge0\).
First take \(f>0\), and write
\(g(y)=K_yf\), \(c(y)=\operatorname{Cov}_{K_y}(f,X)\).
The tilted spin law \(fK_y/g(y)\) has relative entropy
\(\operatorname{Ent}_{K_y}f/g(y)\) with respect to \(K_y\).
The variational entropy inequality and AFI4 imply

\[
\begin{aligned}
 z\cdot\left(\frac{K_y(fX)}{g(y)}-K_yX\right)
 &\le\frac{\operatorname{Ent}_{K_y}f}{g(y)}
                         +\frac12 z^TSz,\\
 c(y)^TS^\dagger c(y)
 &\le 2g(y)\operatorname{Ent}_{K_y}f .
\end{aligned}
\tag{AFI8}
\]

The second line follows by optimizing the first over \(z\).
Null directions of \(S\) give deterministic coordinates of \(X\)
under \(K_y\) and hence zero components of \(c(y)\).
This is a mean-versus-entropy bound; no transport or tensorization
theorem for the spin law has been imported.

The continuous logarithmic Sobolev theorem for a potential with
Hessian at least the identity, after the change of variables
\(z=M^{1/2}y\), says

\[
 \operatorname{Ent}_\pi a^2
       \le2\int(\nabla a)^TM^{-1}\nabla a\,d\pi .
\tag{AFI9}
\]

The source is [BGL, Theorem 4.1]. It applies to the auxiliary posterior
because AFI3 gives its constant positive Hessian lower bound \(M\).
This use of a continuous Gross inequality should not be confused with
a uniform discrete Gross inequality for the spins.

Apply AFI9 to \(a=\sqrt g\). Since \(\nabla g=Lc\), AFI8 and the same
matrix estimate used in AFI6 yield

\[
\begin{aligned}
 \operatorname{Ent}_\pi g
 &\le\frac12\int
       \frac{c^TL^*M^{-1}Lc}{g}\,d\pi\\
 &\le\frac q{1-q}\int\operatorname{Ent}_{K_y}f\,d\pi,\\
 \operatorname{Ent}_{\bar K}f
 &=\int\operatorname{Ent}_{K_y}f\,d\pi
                         +\operatorname{Ent}_\pi g .
\end{aligned}
\tag{AFI10}
\]

The last line is the exact conditional entropy identity. It proves the
second half of AFI1 and the useful equivalent inequality

\[
\boxed{
 \operatorname{Ent}_\pi(K_yf)
             \le q\,\operatorname{Ent}_{\bar K}f.}
\tag{AFI11}
\]

On a finite spin space the functions \(g\) and \(f\) are bounded; for
strictly positive \(f\), \(g\) is bounded away from zero. Cutoffs in
the strongly convex auxiliary measure justify AFI9 for \(\sqrt g\).
Replacing a nonnegative \(f\) by \(f+\delta\) and taking
\(\delta\downarrow0\) proves the asserted boundary case. Thus zero
spin densities create no hidden positivity assumption.

## 5. Exact channels, finite auxiliary sweeps, and the retained entropy

The spin-to-auxiliary conditional distribution in AFI3 is

\[
\begin{aligned}
 {\mathsf T}_\sigma(dy)
   &=e^{y\cdot LX(\sigma)-V_{\rm act}(X(\sigma))}\rho_U(dy),\\
 {\mathsf G}(\sigma,d\sigma')
   &=\int {\mathsf T}_\sigma(dy)\,K_y(d\sigma').
\end{aligned}
\tag{AFI12}
\]

This defines one exact auxiliary Gibbs sweep: draw the latent variable
conditional on the current spins, then draw the entire base tilted spin
kernel conditional on that latent variable. The second draw is
potentially a substantial sampling task; AFI12 does not claim a cheap
implementation or identify this sweep with a single-site heat-bath step.

Let \(P=f\bar K\) be any spin law, so \(\bar Kf=1\).
Its auxiliary marginal has density \(K_yf\) with respect to \(\pi\).
AFI7 and AFI11 therefore state

\[
\boxed{
\begin{aligned}
 D(P{\mathsf T}\Vert\pi)&\le qD(P\Vert\bar K),\\
 \chi^2(P{\mathsf T}\Vert\pi)&\le q\chi^2(P\Vert\bar K),\\
 D(P{\mathsf G}^{\,k}\Vert\bar K)&\le
                   q^kD(P\Vert\bar K),\qquad k\ge1 .
\end{aligned}}
\tag{AFI13}
\]

For the last line, the return channel \(y\mapsto K_y\) sends \(\pi\)
to \(\bar K\), so ordinary data processing gives
\(D(P{\mathsf G}\Vert\bar K)\le D(P{\mathsf T}\Vert\pi)\);
then iterate. The direction of relative entropy in AFI13 is
**starting law relative to the actual changed equilibrium kernel**.
It is not the reverse direction. The claim concerns contraction
toward this fixed reference, not pairwise contraction between arbitrary
two starting laws.

For completeness, the conditional expectation operator
\({\mathsf C}F(y)=K_yF\) has centered \(L^2\) norm at most \(\sqrt q\)
by AFI7. The Markov operator of the spin sweep is
\({\mathsf G}={\mathsf C}^*{\mathsf C}\), hence is positive and
self-adjoint, with centered norm at most \(q\). Consequently

\[
 \operatorname{Var}_{\bar K}({\mathsf G}^{\,k}F)
 \le q^{2k}\operatorname{Var}_{\bar K}F .
\tag{AFI14}
\]

All these statements are uniform in the retained record when AFI2--AFI3
are uniform. They have a precise limitation for the joint critical law.
Write that law as
\(\mathcal M(d\tau,d\sigma)=\nu^A(d\tau)\bar K^\tau(d\sigma)\),
and apply \({\mathsf G}^\tau\) while preserving \(\tau\).
For an arbitrary starting law \(P\), with retained marginal \(\rho\),
the relative-entropy chain rule gives

\[
\begin{aligned}
 D(P{\mathsf G}^{\,k}\Vert\mathcal M)
 &\le D(\rho\Vert\nu^A)
    +q^k\int D(P^\tau\Vert\bar K^\tau)\,\rho(d\tau),\\
 D(P\Vert\mathcal M)
 &=D(\rho\Vert\nu^A)
             +\int D(P^\tau\Vert\bar K^\tau)\,\rho(d\tau).
\end{aligned}
\tag{AFI15}
\]

The retained entropy is unchanged. It is not legitimate to remove it
by declaring the whole retained configuration to be a finite critical
mode projection. AFI13 is useful for constructing terminal
approximations, but AFI15 keeps the retained-action problem visible.

## 6. A paid all-field base Poincare inequality from RT

Now specialize to a linear spin observation and the [RT] neighborhood.
Let the retained set contain \(L_0\mathbb Z^3\), fix every retained
spin and any further hidden pins, and allow arbitrary real fields.
The base hidden kernel consists of nearest-neighbor couplings bounded
by \(\beta_c\) and a complete interaction \(\Phi\) with either RT3 norm
\(\varepsilon\le\varepsilon_*(L_0,\kappa)\). Adopt RT1--RT2,
including their stated [HF13] premise.

Choose \(\ell\ge\max(2,\lceil48\chi_{L_0}\rceil)\) as in RT4.
For every translated cube \(Q_z=z+\{0,\ldots,\ell-1\}^3\), let
\(B_z=Q_z\cap V\), omitting empty blocks. The positive block
heat-bath generator and its Dirichlet form are

\[
\begin{aligned}
 H_{\rm bl}&=\ell^{-3}\sum_z(I-E_{B_z}),\\
 \mathcal D_{\rm bl}(F)
 &=\ell^{-3}\sum_z K_h\operatorname{Var}_{B_z}F,\\
 \gamma&=1-q_\alpha\ge\tfrac12 .
\end{aligned}
\tag{AFI16}
\]

Every site belongs to exactly \(\ell^3\) translated cubes, even on a
finite irregular hidden graph; all centers whose cubes meet \(V\)
are used. This is the normalization in RT, not a center restriction
to the hidden graph.

The Hamming path coupling of RT15 contracts the corresponding
Lipschitz seminorm of \(e^{-tH_{\rm bl}}\) by \(e^{-\gamma t}\).
On a finite state space, a nonconstant eigenfunction of \(H_{\rm bl}\)
with eigenvalue \(\lambda\) has a positive Lipschitz seminorm, so the
same seminorm is both \(e^{-\lambda t}\operatorname{Lip}(F)\)
and at most \(e^{-\gamma t}\operatorname{Lip}(F)\).
Thus \(\lambda\ge\gamma\), and

\[
 \operatorname{Var}_{K_h}F
                  \le\gamma^{-1}\mathcal D_{\rm bl}(F).
\tag{AFI17}
\]

This is a finite-dimensional spectral deduction from the inherited
coupling. No entropy contraction has been inferred from it.

Fix the outside of one block \(B\). Put all single-spin fields,
including boundary pair fields, into an independent Bernoulli product
law \(\rho_B\). The remaining log density \(R_B\) contains the internal
nearest-neighbor edges and the complete perturbation terms meeting
the block. There are at most \(3\ell^3\) internal edges, and RT9
bounds the total perturbation norm by \(\varepsilon\ell^3\). Hence

\[
 \operatorname{osc}R_B
 \le2(3\beta_c+\varepsilon)\ell^3=:\Omega_{L_0},
 \qquad
 \frac{\sup(dK_B/d\rho_B)}
      {\inf(dK_B/d\rho_B)}\le e^{\Omega_{L_0}}.
\tag{AFI18}
\]

This comparison is independent of all external-field magnitudes.
To keep its cost explicit, let \(r_{\min}\le dK_B/d\rho_B\le r_{\max}\).
Product tensorization gives
\(\operatorname{Var}_{K_B}F
\le r_{\max}\operatorname{Var}_{\rho_B}F
\le r_{\max}\mathcal D_{\rho_B}(F)\).
For a fixed exterior configuration of site \(i\), write \(a,b\) for
the two full-configuration masses. Its heat-bath Dirichlet
coefficient is \(ab/(a+b)\). This function is increasing in both
arguments and homogeneous of degree one, so
\(\mathcal D_{K_B}(F)\ge r_{\min}\mathcal D_{\rho_B}(F)\).
Therefore the local cost is \(r_{\max}/r_{\min}\le e^{\Omega_{L_0}}\),
not its square.

Average over the block exterior in AFI17. Each site's one-spin
conditional variance is counted \(\ell^3\) times, cancelling the
block rate \(\ell^{-3}\). With
\(\mathcal D_\nu(F)=\sum_{i\in V}\nu\operatorname{Var}_{\nu_i}F\),
where \(\nu_i\) conditions on every spin except \(i\), this proves

\[
\boxed{
\begin{aligned}
 \operatorname{Var}_{K_h}F
   &\le C_{L_0}\mathcal D_{K_h}(F),\\
 C_{L_0}
   &=\gamma^{-1}e^{\,2(3\beta_c+\varepsilon)\ell^3}
     \le2e^{\,2(3\beta_c+\varepsilon)\ell^3}.
\end{aligned}}
\tag{AFI19}
\]

This is a conservative, finite, period-dependent constant, uniform
in volume, retained records, further pins, and arbitrary real fields.
At \(\varepsilon=0\) it applies to the original terminal kernel.
It makes no claim about its growth as \(L_0\to\infty\).

## 7. Transfer to the actual single-site dynamics and nonlinear scores

Suppose the base kernels \(K_y\) satisfy a common Poincare constant
\(C_0\). Under the exact joint law AFI3, conditioning first on
\((y,\sigma_{V\setminus\{i\}})\) and then just on
\(\sigma_{V\setminus\{i\}}\) gives

\[
\begin{aligned}
 \int\mathcal D_{K_y}(F)\,\pi(dy)
 &=\sum_i\mathbb E\operatorname{Var}
                  (F\mid Y,\sigma_{V\setminus\{i\}})\\
 &\le\sum_i\mathbb E\operatorname{Var}
                  (F\mid\sigma_{V\setminus\{i\}})
   =\mathcal D_{\bar K}(F),\\
 \boxed{\operatorname{Var}_{\bar K}F
   \le C_{\rm eff}\mathcal D_{\bar K}(F),\qquad
                C_{\rm eff}=\frac{C_0}{1-q}.}
\end{aligned}
\tag{AFI20}
\]

The site conditional law on the right is the actual changed spin
kernel. The inequality is concavity of integrated conditional
variance under mixing; replacing it by a fictitious unchanged
single-site kernel would be incorrect.

With \(C_0=C_{L_0}\) from AFI19, the actual unit-rate single-site
heat-bath spectral gap is at least
\((1-q)/C_{L_0}\). In the quadratic microscopic specialization of
[MPA], a signed pair action \(J\) is represented by
\(A=J+D_{\rm gauge}\succeq0\); the diagonal contributes its exact
constant because \(\sigma_i^2=1\). For a base covariance majorant
\(H_{L_0}I\), it suffices that
\(q=H_{L_0}\|A\|<1\). The convenient budget
\(2H_{L_0}\|J\|<1\) from [MPA] is one sufficient condition.
The same assertion applies to the convex latent block actions of
[AGA] with their matrix \(q\), including dense couplings.
No spatial decay of the changed interaction has been used or obtained.

Additional pins restrict the observation to its random coordinates;
their fixed contribution adds a linear term to the latent potential
and does not change its Hessian lower bound. The restricted covariance
budget is no worse when the same original majorant is retained.
Thus the uniformity in further pins needed for conditioning is preserved.

Let \(\delta_iF\) be half the maximal oscillation when spin \(i\)
is flipped. Since a binary conditional variance is at most the
squared half-oscillation, AFI20 implies

\[
\begin{aligned}
 \operatorname{Var}_{\bar K}F
   &\le C_{\rm eff}\sum_i(\delta_iF)^2,\\
 |\operatorname{Cov}_{\bar K}(F,G)|
   &\le C_{\rm eff}
        \left(\sum_i(\delta_iF)^2\right)^{1/2}
        \left(\sum_i(\delta_iG)^2\right)^{1/2},\\
 \operatorname{Var}_{\bar K}Q
   &\le C_{\rm eff}\sum_i
          \left(\sum_{S\ni i}\delta_iQ_S\right)^2,
       \qquad Q=\sum_S Q_S .
\end{aligned}
\tag{AFI21}
\]

The last line treats the actual complete finite interaction score,
with all labelled terms present. In particular
\(\delta_iQ_S\le\|Q_S\|_\infty\). For local extensive scores the
right side can be of volume order; it does not disappear merely
because the conditional gap is positive.

For disjoint blocks of \(r^3\) spins, let
\(Z_b=W_r^{-1/2}\sum_{i\in b}\sigma_i\), and
\(F=\sum_b a_b\psi_b(Z_b)\), with Lipschitz \(\psi_b\). Then

\[
 \operatorname{Var}_{\bar K}F
 \le \frac{C_0}{1-q}\frac{r^3}{W_r}
                         \sum_b a_b^2\operatorname{Lip}(\psi_b)^2 .
\tag{AFI22}
\]

This is a nonlinear conditional score estimate. Its mean is always the
actual \(\bar K F\), including every nonlinear action and record
contribution. It does not estimate an odd critical projection
coefficient or replace \(\bar K F\) by a Gaussian mean.

There is also a conditional Poisson consequence. Let
\(\bar H=\sum_i(I-\bar E_i)\) be the positive generator of the actual
single-site heat bath. For \(\bar K F=0\), set \(u=\bar H^{-1}F\).
On the finite hidden graph,

\[
\begin{aligned}
 \|u\|_{L^2(\bar K)}&\le C_{\rm eff}\|F\|_{L^2(\bar K)},\\
 \mathcal D_{\bar K}(u)
     &=\langle F,\bar H^{-1}F\rangle_{\bar K}
       \le C_{\rm eff}\operatorname{Var}_{\bar K}F
       \le C_{\rm eff}^2\mathcal D_{\bar K}(F),\\
 \|e^{-t\bar H}F\|_{L^2(\bar K)}
     &\le e^{-t/C_{\rm eff}}\|F\|_{L^2(\bar K)}.
\end{aligned}
\tag{AFI23}
\]

This pays an inverse-operator cost inside a fixed record. It does not
provide an exponential interaction norm for \(u\), or the inverse of
the full critical TQ/TBS operator. For infinite hidden graphs, a
cylinder Poincare inequality can be passed through the finite-volume
kernel limits already available in the base setup; AFI23 itself is
stated for the finite generator and does not assume an unconstructed
infinite-volume dynamics.

## 8. Entropy tensorization: the exact premise and a paid specialization

For a spin law \(\nu\), define the integrated site entropy
\(\mathcal E_\nu(f)=\sum_i\nu\operatorname{Ent}_{\nu_i}f\).
Assume, separately from a Poincare inequality, that

\[
 \operatorname{Ent}_{K_y}f
          \le C_{\rm ent}\mathcal E_{K_y}(f)
 \quad\text{for all }y,\ f\ge0 .
\tag{AFI24}
\]

For any \(i\), the conditional-entropy chain identity and convexity
of \(s\log s\) give
\(\mathbb E\operatorname{Ent}(f\mid Y,\sigma_{-i})
\le\mathbb E\operatorname{Ent}(f\mid\sigma_{-i})\).
Thus the integrated site entropy, like its variance counterpart,
is concave under mixing. Combining this with AFI1 proves

\[
\boxed{
 \operatorname{Ent}_{\bar K}f
       \le\frac{C_{\rm ent}}{1-q}\mathcal E_{\bar K}(f).}
\tag{AFI25}
\]

AFI24 is not inferred from AFI19. In particular, the RT Hamming
coupling and the eigenfunction argument pay a spectral gap, but
the present note has not derived an all-field, volume-independent
entropy tensorization constant for the sparse-period hidden graph.

There is nevertheless an exact original-model specialization.
Retain one parity of the cubic lattice and hide the other. Every
nearest-neighbor edge has one endpoint of each parity. After fixing
the retained record, the hidden spins are independent Bernoulli
variables, at arbitrary record-induced and added real fields.
For this checkerboard terminal kernel,

\[
 S=I,\qquad C_0=1,\qquad C_{\rm ent}=1.
\tag{AFI26}
\]

Product variance and entropy tensorization establish AFI26 directly;
it needs neither RT1--RT2 nor [HF13]. Consequently every auxiliary
action satisfying \(q<1\), and every signed pair action represented
with that budget, has the actual single-site Poincare constant and
entropy tensorization constant at most \((1-q)^{-1}\), uniformly
in record, volume, fields, and latent dimension. Fixing further hidden
spins preserves this assertion. The setting is the original pair
model before the added auxiliary action; an additional arbitrary
multispin perturbation would need its own base entropy premise.

Here is the modified logarithmic Sobolev convention and its exact
consequence. For \(f>0\), let
\(\mathcal I_{\bar K}(f)=
 \sum_i\bar K\operatorname{Cov}_{\bar K_i}(f,\log f)
 =\langle\bar Hf,\log f\rangle_{\bar K}\).
At each site,
\(\operatorname{Ent}_{\bar K_i}f
\le\operatorname{Cov}_{\bar K_i}(f,\log f)\), by Jensen's inequality
for \(\log\). Therefore AFI25 implies

\[
\begin{aligned}
 \operatorname{Ent}_{\bar K}f
    &\le\frac{C_{\rm ent}}{1-q}\mathcal I_{\bar K}(f),\\
 \operatorname{Ent}_{\bar K}(e^{-t\bar H}f)
    &\le e^{-(1-q)t/C_{\rm ent}}
                             \operatorname{Ent}_{\bar K}f.
\end{aligned}
\tag{AFI27}
\]

This is a modified logarithmic Sobolev inequality and the resulting
relative-entropy decay for the actual single-site heat bath. The
convention and the implication from tensorization agree with
[CMT, Proposition 1.1]. The checkerboard case pays
\(C_{\rm ent}=1\); the general sparse-period case remains conditional
on AFI24.

Entropy tensorization also yields a genuinely nonlinear concentration
consequence in the cases where AFI24 is paid. For a real spin function
\(F\), let \(b^2=\sum_i(\delta_iF)^2\). A one-site cumulant function
has second derivative at most \((\delta_iF)^2\); integrating
\(t\Lambda'(t)-\Lambda(t)\) gives
\(\operatorname{Ent}_{\bar K_i}e^{tF}
\le(t^2/2)(\delta_iF)^2\bar K_i e^{tF}\).
AFI25 and the elementary Herbst integration then give

\[
\boxed{
 \log\bar K e^{t(F-\bar KF)}
 \le\frac{C_{\rm ent}}{2(1-q)}t^2
                         \sum_i(\delta_iF)^2,\quad t\in\mathbb R.}
\tag{AFI28}
\]

For example, the actual changed checkerboard kernel gives this bound
for nonlinear block functions with
\(b^2\le(r^3/W_r)\sum_ba_b^2\operatorname{Lip}(\psi_b)^2\).
As in AFI22, the centering is its exact changed conditional mean.
Concentration does not control how this mean varies under the
critical retained law.

One cannot replace the modified inequality by a uniform discrete
Gross inequality. Already a single Bernoulli spin with rare-state
probability \(p\) and \(F={\bf1}_{\rm rare}/\sqrt p\) gives

\[
 \operatorname{Ent}(F^2)=\log(1/p),\qquad
 \operatorname{Var}F=1-p.
\tag{AFI29}
\]

Thus \(\operatorname{Ent}(F^2)\le C\operatorname{Var}F\) has no
external-field-uniform \(C\) as \(p\downarrow0\), despite exact
entropy tensorization constant one and the modified inequality in
AFI27. The continuous auxiliary Gross inequality in AFI9 has a
different gradient and a different state space; it has not been
transferred as a discrete Gross inequality.

## 9. A simultaneous real-scale schedule and the remaining gates

The new conditional gap can coexist with the growing-period schedule
of [MPA/AGA]. For disjoint variance-normalized blocks,
\(W_r\gtrsim r^{13/3}\), and a bounded signed block quadratic action,
the diagonal gauge gives
\(q\le CkH_{L_0}r^{-4/3}\), where \(k\) bounds the block matrix norm.
Let \(r=R^\theta\), \(0<\theta<1\). Choose a strictly increasing
finite envelope \(W_j^*\) dominating
\(L_j+\max(H_{L_j},C_{L_j})\), with \(L_j=2j\).
At sufficiently large real \(R\), take the last \(j\) for which
\(W_j^*\le R^{2\theta/3}\). Then

\[
\begin{aligned}
 L(R)&\longrightarrow\infty,\qquad L(R)/r\longrightarrow0,\\
 q_R&=O(R^{-2\theta/3}),\\
 C_{\rm eff}(R)&=O(R^{2\theta/3}),\qquad
 \operatorname{gap}(\bar H_R)\gtrsim R^{-2\theta/3}.
\end{aligned}
\tag{AFI30}
\]

For integer block sizes replace \(r\) by its integer part; the bounds
are unchanged for large \(R\). This is a diagonal schedule based on
finite period constants, not a polynomial estimate for those constants
as functions of period, and not a critical dynamical exponent.
Each finite hidden graph uses the exact changed law. The trace of
its block action can grow arbitrarily; neither AFI20 nor AFI30
requires a small trace.

The new closure is therefore an actual conditional dynamics statement:
spectral covariance control of an auxiliary action upgrades a paid
base conditional Poincare inequality to an arbitrary-observable
conditional gap, and upgrades a paid base entropy tensorization
inequality to conditional entropy decay. Independently, the exact
auxiliary sweep has the relative-entropy contraction AFI13 even
without either base functional inequality.

The remaining work is specific. Sparse-period entropy tensorization
needs an additional all-field argument, not a change of terminology.
Conditional Poisson solutions need spatial or complete-interaction
control before they can address the full score inverse. The retained
entropy in AFI15 and the variation of changed conditional means still
have to be handled in the critical law. None of these steps is paid
by a conditional spectral gap. The full three-dimensional conformal
limit, thermal calibration, and O1 remain open in the unit's stated
scope.

## Sources and internal dependencies

- [AGA] [Auxiliary Gaussian and convex actions beyond a small trace
  budget](auxiliary-gaussian-actions.md): exact mixture, all-linear-
  tilt covariance majorant, convex latent potential, and its real-scale
  block budget. No earlier score gap is adopted from that note.
- [MPA] [Signed pair actions through the exact Ising diagonal
  freedom](microscopic-pair-action-closure.md):
  exact diagonal gauge for signed microscopic and block pair actions.
- [RT] [Robust fixed-terminal kernels](robust-terminal-kernels.md),
  especially RT1--RT7 and RT14--RT15: inherited hidden pin-coupling
  premise and actual normalized overlapping-block contraction.
- [HF13] [Balaban hidden flow](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-hidden-flow.md),
  HF13, as inherited through RT: exploratory local current-surgery and
  periodic-sharpness premise. This note does not independently prove it.
- [BL] E. A. Carlen, D. Cordero-Erausquin, E. H. Lieb,
  [Asymmetric covariance estimates of Brascamp--Lieb type and related
  inequalities](https://arxiv.org/pdf/1106.0709), equation (1.3).
  Primary text checked for the inverse-Hessian variance inequality.
- [BGL] S. G. Bobkov, I. Gentil, M. Ledoux,
  [Hypercontractivity of Hamilton--Jacobi
  equations](https://www.math.univ-toulouse.fr/~ledoux/HamiltonJacobi.pdf),
  Journal de Mathematiques Pures et Appliquees 80 (2001), 669--696,
  Theorem 4.1. Primary text checked for the logarithmic Sobolev inequality
  under a constant Hessian lower bound. This is the additional analytic
  input used in AFI9.
- [CMT] P. Caputo, G. Menz, P. Tetali,
  [Approximate tensorization of entropy at high
  temperature](https://www.numdam.org/item/10.5802/afst.1460.pdf),
  Proposition 1.1. Primary text checked for the approximate-tensorization
  and modified-logarithmic-Sobolev conventions; the needed implication
  is proved directly above. No high-temperature criterion from that
  paper has been silently applied to the sparse critical hidden graph.

[AGA]: auxiliary-gaussian-actions.md
[MPA]: microscopic-pair-action-closure.md
[RT]: robust-terminal-kernels.md
[HF13]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-hidden-flow.md
