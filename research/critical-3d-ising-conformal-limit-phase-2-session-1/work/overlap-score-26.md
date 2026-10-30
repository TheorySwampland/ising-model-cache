# The complete coordinate record of a weak coherent Ising star

Twenty-seventh exploration batch for phase-2-session-1. Date: 2026-10-31 (Asia/Shanghai). Starting main: d1e25d579a822913b0a8e4f9221e7c42dd119034; preceding own batch: dd15808b4f67f67dffdb8ea0bb2d49b7379f0ee0. The repository guide and complete ENTRY.md were read. This is an author exploration derivation, without an independent audit or a literature-priority claim.

## Outcome

An original finite Ising family can have a diffuse observed source, a positive signal, uniformly positive observation strengths, and an unbounded spin covariance mode, while its distinct-support cumulant bound has no uniform positive radius. The companion [support obstruction](overlap-support-26.md) proves the last assertion. Here the actual complete Gaussian record is solved asymptotically in that family, without summing those cumulants.

For a parameter \(\lambda>0\), the exact limiting even response is zero and the exact limiting odd response at every fixed \(t>0\) is
\[
\boxed{\qquad
\eta\!\left(\lambda\eta\!\left(\frac{t}{1+\lambda}\right)\right),
\qquad
\eta(s)=E\tanh^2(s+\sqrt{s}Z),\quad Z\sim N(0,1).
\qquad}
\]
The full record combines the one-coordinate nonlinear scores \(\tanh(\sqrt{s}Y_i)\). Their sum retains strictly more limiting source information than the ordinary linear average, whose limit is \(\eta(\lambda s/(1+s))\). Exact finite-record sufficiency for a hidden sign and an explicit source approximation pay the passage to the complete predictor. A weak joint central limit theorem alone is not being used to infer posterior convergence.

This identifies a productive alternative to an absolute sum of increasingly large connected supports: retain and infer an actual collective latent variable before expanding its normalization. The example is a changing-coupling star with unbounded degree, not the fixed critical cubic graph. Its hidden root has a nonvanishing source factor; that feature is explicitly retained.

## 1. The unchanged original source on the star

Fix \(\lambda>0\). For integers \(N>\lambda\), take the zero-field free ferromagnetic star with root 0 and leaves \(1,\ldots,N\), with every original edge coupling
\[
\theta_N=\tanh J_N=(\lambda/N)^{1/4},\qquad
k_N=\theta_N^2=\sqrt{\lambda/N}.
\tag{LS1}
\]
The root spin \(\sigma_0\) is fair. The relative spins
\(\varepsilon_i=\sigma_i\sigma_0\) are independent of it and independent across leaves, with \(E\varepsilon_i=\theta_N\). This follows directly by changing variables in the original star Hamiltonian. Use an independent second replica with root \(\tau_0\) and relative spins \(\varepsilon'_i\).

Keep the positive original source and its original variance:
\[
X_N=\sum_{i=1}^N\sigma_i=\sigma_0 S_N,
\qquad S_N=\sum_i\varepsilon_i,
\qquad
C_N=EX_N^2=NB_N,
\qquad B_N=1+(N-1)k_N.
\tag{LS2}
\]
The observation set consists of all leaves; the root is unobserved. The root overlap is \(Q=\sigma_0\tau_0\), and
\[
q_i=Q\zeta_i,\qquad
\zeta_i=\varepsilon_i\varepsilon'_i,
\qquad E\zeta_i=k_N.
\tag{LS3}
\]
The \(\zeta_i\)'s are independent, and independent of the fair Q. This is an exact hidden-variable representation of the original two replicas, not a replacement of their observed law by independent unbiased inputs. Unconditionally the leaves remain correlated through Q.

For distinct leaves, \(G_{ij}=k_N\) and \(K_{ij}=k_N^2\). Choose the original admissible uniform allocation
\[
D_N=1+(N-1)k_N^2,
\qquad u_N^2=D_N^{-1},
\qquad U_N K U_N\preceq I.
\]
Indeed D_N is the largest eigenvalue of K. The unchanged source factors and signal are
\[
h_i=\frac{(EX_N\sigma_i)^2}{C_N}=\frac{B_N}{N},
\qquad
A_N=\frac{B_N^2}{ND_N}.
\tag{LS4}
\]
Consequently
\[
u_N^2\longrightarrow\frac1{1+\lambda},\qquad
\max_{i\in I_N}h_i\longrightarrow0,\qquad
A_N\longrightarrow\frac{\lambda}{1+\lambda}>0,
\qquad
\|G_{I_N}\|_{\rm op}=B_N\sim\sqrt{\lambda N}.
\tag{LS5}
\]
The off-diagonal squared row norm of \(U_NKU_N\) is
\((N-1)u_N^4k_N^4=O_\lambda(N^{-1})\). Thus local off-diagonal smallness coexists with a coherent source-bearing mode. At the hidden root,
\[
h_0=\frac{(EX_N\sigma_0)^2}{C_N}
=\frac{Nk_N}{B_N}\longrightarrow1.
\tag{LS6}
\]
Observed-source diffuseness does not make this latent factor disappear.

## 2. The original normalized source becomes a hidden sign

Put
\[
F_N=X_N^2/C_N,\qquad
R_N=X_NX'_N/C_N.
\]
Direct expansion of the independent relative spins gives
\[
\boxed{\quad
\operatorname{Var}F_N
=\frac{2(N-1)(1-k_N)[1+(2N-3)k_N]}{NB_N^2}
\sim\frac4{\sqrt{\lambda N}},
\quad
E(R_N-Q)^2=\frac{2(1-k_N)}{B_N}.
\quad}
\tag{LS7}
\]
For the first identity, expand \(S_N^4\) by multiplicity type and subtract \((ES_N^2)^2\). For the second, \(ER_N^2=EQ^2=1\), while
\(E[R_NQ]=(ES_N)^2/C_N=Nk_N/B_N\).
No approximation of the source support or its variance is made.

For every observation sigma-field \(\mathcal H\), conditional expectation is an L2 contraction, so
\[
\operatorname{Var}(E[F_N\mid\mathcal H])\le\operatorname{Var}F_N,
\]
\[
\left|E(E[R_N\mid\mathcal H])^2-
E(E[Q\mid\mathcal H])^2\right|
\le2\sqrt{\frac{2(1-k_N)}{B_N}}.
\tag{LS8}
\]
The error is uniform over observation channels and their times. The physical original fourth deficit also has the exact value
\[
\delta_{X_N}=\frac{3-EF_N^2}{2}
=1-\frac12\operatorname{Var}F_N\longrightarrow1.
\tag{LS9}
\]
Thus it remains to infer Q from the complete actual leaf record. Although the source approaches a hidden sign, the observation is not allowed to reveal that sign for free.

## 3. The exact finite-record likelihood and its nonlinear score

Observe every original leaf coordinate at time t:
\[
Y_i=\sqrt{s_N}\,q_i+Z_i,
\qquad s_N=tu_N^2,
\qquad Z_i\text{ independent }N(0,1).
\]
For a single unbiased binary Gaussian coordinate define
\[
p_s(y)=\tfrac12\phi(y-\sqrt{s})+\tfrac12\phi(y+\sqrt{s}),
\qquad b_s(y)=\tanh(\sqrt{s}y),
\qquad a(s)=\int b_s(y)^2p_s(y)\,dy.
\tag{LS10}
\]
Both \(p_s\) and \(b_s^2\) are even. By the elementary binary Gaussian posterior formula,
\(a(s)=\eta(s)\), with eta as defined in the outcome. Conditional on Q, the coordinates are independent with the exact densities
\[
p_{N,Q}(y)=p_{s_N}(y)[1+Qk_N b_{s_N}(y)].
\tag{LS11}
\]
The common reference density cancels in the likelihood ratio. Therefore
\[
L_N(Y)=\sum_{i=1}^N\operatorname{arctanh}
       (k_Nb_{s_N}(Y_i)),
\qquad
\boxed{\ E[Q\mid Y]=\tanh L_N(Y).\ }
\tag{LS12}
\]
This identity uses the complete finite observed vector. The nonlinear scalar L_N is exactly sufficient for Q under this actual model.

One can also use the simpler score sum
\[
T_N(Y)=k_N\sum_i b_{s_N}(Y_i).
\]
For all sufficiently large N, \(k_N\le1/2\). Since
\(|\operatorname{arctanh}x-x|\le2|x|^3\) on that interval,
\[
\boxed{\quad
|L_N-T_N|\le2Nk_N^3=2\lambda^{3/2}N^{-1/2},
\qquad
\|E[Q\mid Y]-\tanh T_N\|_2
\le2\lambda^{3/2}N^{-1/2}.
\quad}
\tag{LS13}
\]
The bound holds for every output, without a posterior covariance hypothesis. Combining it with LS8 pays an explicit asymptotically optimal predictor of the original odd source. This is a nonlinear coordinate preprocessing followed by a scalar sum; it is not a fixed linear projection of Y.

## 4. Complete-predictor convergence

Fix a finite \(t>0\), and put \(s=t/(1+\lambda)\). Conditional on Q, the summands in LS12 are independent and identically distributed within each N. Let \(H_N=\operatorname{arctanh}(k_Nb_{s_N}(Y_1))\). The symmetry in LS10 and density LS11 give
\[
E[H_N\mid Q]=Qk_N^2a(s_N)+O(k_N^4),
\]
\[
\operatorname{Var}(H_N\mid Q)=k_N^2a(s_N)+O(k_N^4),
\qquad E[|H_N|^3\mid Q]\le Ck_N^3.
\tag{LS14}
\]
The remainder constants can be chosen independently of s_N, because \(|b_s|\le1\). For example, the term without Q in the mean is zero, and the Q term is
\(Qk_NE_{p_{s_N}}[b_{s_N}\operatorname{arctanh}(k_Nb_{s_N})]\).
The second moment's term with Q is odd and integrates to zero.

Taylor expansion of the characteristic function of H_N through order two, followed by its logarithm, now proves the triangular-array limit directly: \(Nk_N^2=\lambda\), \(Nk_N^3\to0\), and \(Nk_N^4\to0\), while \(a(s_N)\to a(s)\). Thus
\[
L_N\mid Q\ \Longrightarrow\
\lambda a(s)Q+\sqrt{\lambda a(s)}Z.
\tag{LS15}
\]
Here and below Z is independent of the fair Q. Since the exact predictor is the bounded continuous function \(\tanh L_N\), LS12 and LS15 imply convergence of its complete explained variance. LS8 then transfers that conclusion to the unchanged original source:
\[
\boxed{\quad
\begin{aligned}
\operatorname{Var}(E[F_N\mid Y])&\longrightarrow0,\\
E(E[R_N\mid Y])^2
&\longrightarrow\eta(\lambda\eta(s)),\\
\Delta_N^{\rm G}(t)
&\longrightarrow\eta(\lambda\eta(s))>0,
\qquad s=\frac{t}{1+\lambda}.
\end{aligned}
\quad}
\tag{LS16}
\]
The exact sufficiency and L2 estimates, not weak convergence of an arbitrary statistic alone, justify the full-predictor assertion. Taking the smaller record \(T_N\) also gives the same limiting source information: its explicit predictor \(\tanh T_N\) approximates \(E[Q\mid Y]\) in L2 by LS13, and conditional expectation onto T_N is the best such predictor.

The universal original coordinate physical inequality continues to apply at each N. In this example its limiting right side is now explicit. The elementary linear projection bound for one binary Gaussian channel is
\(\eta(v)\ge v/(1+v)\). Applying it twice yields
\[
\boxed{\quad
\eta\!\left(\lambda\eta\!\left(\frac{t}{1+\lambda}\right)\right)
\ge\frac{\lambda}{1+\lambda}\frac{t}{1+t}.
\quad}
\tag{LS17}
\]
This is positive at every fixed positive t. Its small-t leading term is \(t\lambda/(1+\lambda)\), since \(\eta(v)/v\to1\) as v decreases to zero. The already paid forest theorem supplies finite-size response windows in this structural class; LS16 is a more precise description of the particular collective limit, not a new proof for the critical cubic family.

## 5. Why the linear average loses information

Consider the normalized linear average
\[
\overline Y_N=N^{-1/2}\sum_iY_i.
\]
Given Q, \(N^{-1/2}\sum_iq_i\) has mean \(Q\sqrt\lambda\), variance \(1-k_N^2\), and converges to that mean plus a standard Gaussian. The independent channel-noise average is itself a standard Gaussian. Hence the conditional limit is
\[
\overline Y_N\mid Q\ \Longrightarrow\
Q\sqrt{s\lambda}+\sqrt{1+s}Z.
\tag{LS18}
\]
Here complete-predictor convergence needs an additional argument. Let \(p_N^Q\) be the actual density of the average conditional on Q. It is the convolution of a probability law with the standard Gaussian density. Weak convergence of the shift law therefore gives pointwise convergence of \(p_N^Q\) to the Gaussian density in LS18. All are probability densities, so the pointwise convergence implies L1 convergence: the integrals of \(\min(p_N^Q,p^Q)\) tend to one by dominated convergence, and \(\|p_N^Q-p^Q\|_1=2-2\int\min(p_N^Q,p^Q)\).

For a fair binary latent variable the explained variance is
\[
\int\frac{(p^+(y)-p^-(y))^2}{2(p^+(y)+p^-(y))}\,dy.
\]
The integrand as a function of its two nonnegative arguments is Lipschitz, with each partial derivative bounded in absolute value by 3/2 away from the origin and with the continuous value zero at the origin. Thus the two L1 density limits imply convergence of this functional. Applying LS8 once more proves
\[
\boxed{\quad
E(E[R_N\mid\overline Y_N])^2
\longrightarrow
\eta\!\left(\frac{\lambda s}{1+s}\right).
\quad}
\tag{LS19}
\]
The complete even term again tends to zero.

For every \(s>0\),
\[
\eta(s)>\frac{s}{1+s}.
\]
Indeed \(b_s(Y)=E[q\mid Y]\) is the L2 projection of q onto all functions of Y. Its linear projection has squared norm \(s/(1+s)\). Equality would force \(\tanh(\sqrt{s}Y)\) to be a linear function of Y almost surely, which is impossible under a strictly positive density. The function eta is strictly increasing: a strictly longer Gaussian observation supplies a nonzero conditional covariance with a nondegenerate remaining binary spin, hence strictly increases its explained variance. Equivalently, apply the conditional linear-projection bound to a positive additional Brownian observation time.

It follows that
\[
\boxed{\quad
\eta(\lambda\eta(s))>
\eta\!\left(\frac{\lambda s}{1+s}\right)
\qquad(\lambda>0,\ s>0).
\quad}
\tag{LS20}
\]
This is a strict comparison of complete limiting source information for these two specified records. It does not claim that every arbitrary nonlinear compression has the physical deficit upper comparison. Here exact root sufficiency and the vanishing even source pay the compression error asymptotically. The finite-record warning in PX remains valid in general.

## 6. What this mechanism does and does not transfer

The companion [overlap-support-26.md](overlap-support-26.md) proves that at \(\lambda=1\), even the distinct-site source sum in RS15 diverges along this sequence at every fixed positive radius. Each fixed even support sector tends to zero; the growing-support end causes the failure. LS7 and LS16 show simultaneously that the actual complete even predictor vanishes and the actual odd predictor has a positive limiting value. The obstruction is therefore to that sufficient absolute-coefficient bound, not to the original physical response mechanism.

An actual collective latent representation can preserve the normalization which an absolute cumulant sum loses. In this star the representation is exact and one-dimensional. The nonlinear score exposes precisely how information from weakly biased leaves adds before the final bounded posterior function is applied. The complete output law remains correlated at every finite N; conditioning on Q, rather than declaring the unconditional coordinates independent, is essential.

This calculation does not construct an analogous sufficient latent variable for a critical cubic mesh. Its growing-degree graph and scale-dependent couplings are outside the fixed original model, and the hidden root has the macroscopic source factor LS6. The proof uses all observed leaf coordinates but does not observe that hidden root. Finite observed marginals being close to independent, bounded overlap covariance, small off-diagonal squared rows, diffuse observed source factors, and a positive A do not by themselves select the correct latent representation.

Provenance within this unit: RS is [retained-response-25.md](retained-response-25.md); its complete-coordinate theorem is retained exactly as a finite-set bound. The support obstruction and the present likelihood calculation were developed jointly in this batch, with their distinct conclusions recorded separately. The original coordinate physical comparison and forest response results are inherited from GA/FC/FT/QP as recorded in [retained-response-22.md](retained-response-22.md). The nonlinear-versus-linear distinction does not contradict the fixed-rank vanishing theorem [overlap-compression-25.md](overlap-compression-25.md), since here A has a positive limit and the sufficient score is nonlinear in the coordinates. No external theorem about Ising critical scaling is imported.

The fixed critical three-dimensional problem still needs its own complete-response bound, all-scale source signal, fixed pure-power normalization, all-real-spacing field and Schwartz mixed-moment convergence, complete OS properties, and Möbius/SCT covariance.
