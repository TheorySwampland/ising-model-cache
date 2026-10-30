# A distinct-support obstruction with diffuse observed sources

Twenty-seventh exploration batch for phase-2-session-1. Date: 2026-10-31 (Asia/Shanghai). The repository guide and complete unit ENTRY.md were read. This is an author exploration derivation, without an independent audit or a literature-priority claim. It concerns the sufficient connected-support budget RS15 in [retained-response-25.md](retained-response-25.md), not the validity of the complete-response bound RS11.

## Outcome

The finite distinct-support bound RS11 need not have a size-uniform positive radius even in original free ferromagnetic Ising forests. This remains true when the observed source coefficients are diffuse, every observed coordinate has a strength uniformly bounded away from zero, the overlap covariance has bounded operator norm, the spin covariance has diverging operator norm, and the original signal A stays bounded below.

The example is a star with N leaves, a hidden central spin, edge parameter tanh J_N=N^{-1/4}, and the unchanged positive source equal to the sum of all leaf spins. Every fixed connected-support sector tends to zero. Nevertheless the support-N term alone diverges at every fixed positive radius along even N. Its factorial growth comes from different observed sites coupled to the same hidden binary variable; it is not the repeated-coordinate divergence already removed by RS.

The actual complete even posterior response tends to zero, uniformly in observation time, by contraction of the original source variance. Thus this is a limitation of the sufficient sum of squared distinct cumulants, not a failure of the physical response or a counterexample to the critical cubic problem.

## 1. The original star, source, and admissible observation

Let N be a positive integer, and take the free zero-field ferromagnetic Ising model on a star with center 0 and leaves 1,...,N. Give every edge the same finite coupling J>0. Write
\[
\theta=\tanh J,\qquad k=\theta^2,\qquad
B_N=1+(N-1)k,\qquad D_N=1+(N-1)k^2.
\tag{SS1}
\]
An exact construction of one replica is
\[
\sigma_i=\sigma_0\xi_i,\qquad
P(\sigma_0=\pm1)=\tfrac12,\qquad
P(\xi_i=\pm1)=\frac{1\pm\theta}{2},
\]
where the edge signs are independent of the center and of one another. This follows directly by substituting edge products into the free star Gibbs weight. Use an independent copy for the second replica. Then, on the observed leaf set,
\[
q_i=Q\eta_i,\qquad Q=\sigma_0\tau_0,
\qquad \eta_i=\xi_i\xi_i',\qquad E\eta_i=k,
\tag{SS2}
\]
with independent edge variables and an independent unbiased Q.

Keep the original nonnegative source
\[
X_N=\sum_{i=1}^N\sigma_i,\qquad
C_N=EX_N^2=N B_N,\qquad
F_N=X_N^2/C_N,\qquad f_N=F_N-1.
\tag{SS3}
\]
All source spins remain in the original model. The source is not replaced by the central spin. The center is simply outside the chosen leaf observation set, as permitted in RS.

The spin and overlap covariance matrices on the leaves are
\[
G_N=(1-k)I+k\mathbf1\mathbf1^{\mathsf T},\qquad
K_N=(1-k^2)I+k^2\mathbf1\mathbf1^{\mathsf T}.
\]
Their largest eigenvalues are B_N and D_N. Therefore the uniform strictly positive allocation
\[
u_N^2=D_N^{-1},\qquad
Y_i=\sqrt t\,u_Nq_i+Z_i
\tag{SS4}
\]
is admissible: \(u_N^2K_N\preceq I\), with equality on the constant direction. The source coefficient and original signal are exactly
\[
h_i=\frac{(EX_N\sigma_i)^2}{C_N}=\frac{B_N}{N},
\qquad
A_N=\sum_{i=1}^N u_N^2h_i^2
=\frac{B_N^2}{N D_N}.
\tag{SS5}
\]
The identity
\(N D_N-B_N^2=(N-1)(1-k)^2\)
also checks directly that \(A_N\le1\).

## 2. Exact distinct-site source cumulants

For any set S of m different leaves, the overlap moment depends only on m:
\[
\mu_m=E q_S=\begin{cases}k^m,&m\text{ even},\\0,&m\text{ odd}.\end{cases}
\]
The same exchangeability applies to
\(n_m=E[f_Nq_S]\)
and
\(c_m=\operatorname{cum}(f_N,(q_i)_{i\in S})\).
All odd entries vanish. For even \(2\le m\le N\), direct counting of the two source indices gives
\[
\boxed{\quad
n_m=\frac{1-k}{C_N}
\left[m(m-1)(1-k)k^{m-1}
+2m(N-1)k^m\right].
\quad}
\tag{SS6}
\]
Here is the count before simplification. In the first replica, a source pair can contain two indices in S, one in S, or none in S. Subtracting \(C_N E\sigma_S\) cancels the last case and the diagonal source terms. Multiplication by the second replica moment \(E\tau_S=\theta^m\) yields
\[
\frac{2}{C_N}\left[
\binom m2(\theta^{2m-2}-\theta^{2m+2})
+m(N-m)(\theta^{2m}-\theta^{2m+2})
\right],
\]
which is SS6. No independent approximation of the overlap prior is involved.

The following scalar formal series encode exchangeable distinct-label coefficients. They are not the moment-generating functions of the normalized leaf sum. All identities are needed only through order N:
\[
\mathcal M(z)=\sum_{m\ge0}\mu_m\frac{z^m}{m!}=\cosh(kz),
\]
\[
\mathcal N(z)=\sum_{m\ge0}n_m\frac{z^m}{m!}
=\frac{1-k}{C_N}
\left[(1-k)kz^2\cosh(kz)
+2(N-1)kz\sinh(kz)\right]
\pmod {z^{N+1}}.
\]
The marked-source moment--cumulant identity gives
\(n_m=\sum_{j=0}^m\binom mj c_j\mu_{m-j}\), with \(c_0=0\). Equivalently, it is the coefficient identity \(N/M\) in RS's finite squarefree algebra, specialized to an exchangeable list of distinct labels. Hence
\[
\boxed{\quad
\sum_{m\ge0}c_m\frac{z^m}{m!}
=\frac{\mathcal N(z)}{\mathcal M(z)}
=\frac{1-k}{C_N}
\left[(1-k)kz^2+2(N-1)kz\tanh(kz)\right]
\pmod {z^{N+1}}.
\quad}
\tag{SS7}
\]
The second-order coefficient is
\[
c_2=\frac{2(1-k)k}{C_N}
\left[(1-k)+2(N-1)k\right].
\tag{SS8}
\]
Write \(a_j=[z^j]\tanh z\), and define
\(\beta_N=2(N-1)(1-k)/C_N\).
For every even \(4\le m\le N\), the polynomial term in SS7 is absent, giving the exact formula
\[
\boxed{\qquad c_m=\beta_N\,m!\,k^m a_{m-1}.\qquad}
\tag{SS9}
\]
These are cumulants of m pairwise different observed leaves. The factorial is not produced by repeated labels, and the coefficients already include every vacuum subtraction.

For the RS12 budgets, exchangeability therefore gives
\[
\boxed{\quad
\mathcal J_m^{(N)}
=\binom Nm\,\beta_N^2(m!)^2
\left(\frac{k^2}{D_N}\right)^m a_{m-1}^2,
\qquad m\ge4\text{ even}.
\quad}
\tag{SS10}
\]
The pair sector is \(\binom N2 c_2^2/D_N^2\).

## 3. Diffuse observed source, positive allocation, and positive signal

Now choose the sequence of original finite Ising models
\[
\boxed{\qquad
\theta_N=N^{-1/4},\qquad k_N=N^{-1/2},\qquad N\ge4.
\qquad}
\tag{SS11}
\]
All couplings are finite and have the uniform upper bound
\(J_N\le\operatorname{arctanh}(4^{-1/4})\).
They tend to zero; the degree of the hidden center grows with N.

For this family,
\[
D_N=2-N^{-1},\qquad
B_N=\sqrt N+1-N^{-1/2},\qquad
u_N^2\longrightarrow\tfrac12,
\]
\[
\max_{i\in I_N}h_i=\frac{B_N}{N}\sim N^{-1/2},
\qquad
A_N=\frac{B_N^2}{N D_N}\longrightarrow\tfrac12.
\tag{SS12}
\]
In fact \(u_N^2\ge1/2\) and \(1/2\le A_N\le1\) for every such N. Also
\[
\|K_N\|_{\mathrm{op}}<2,\qquad
\|G_N\|_{\mathrm{op}}=B_N\sim\sqrt N,\qquad
(K_N)_{ij}=N^{-1}\quad(i\ne j).
\tag{SS13}
\]
Thus the positive signal is spread over many weakly correlated observed sites. Their diffuse source coefficients and uniformly positive observation strengths do not remove a coherent hidden variable.

An exactly size-independent choice \(u_i^2=1/2\) is also admissible on this sequence. It has the same signal limit and all the stated asymptotics; replace D_N by 2 in the budget formula SS10. The lower bound SS15 remains unchanged.

There remains a non-diffuse source coefficient at the unobserved center:
\(h_0=Nk_N/B_N\to1\).
Consequently this example does not establish a fully diffuse result over all original graph vertices. It also has unbounded degree and scale-dependent couplings, and it has no fixed cubic geometry. These limitations are essential boundaries of the counterexample.

## 4. Every fixed support sector vanishes; the complete positive sum has no uniform radius

From \(\beta_N\sim2/\sqrt N\), the fixed-m limit of SS10 is
\[
\boxed{\quad
\mathcal J_m^{(N)}
\sim\frac{4m!a_{m-1}^2}{2^m N}
\qquad(m\ge4\text{ fixed and even}).
\quad}
\tag{SS14}
\]
SS8 likewise gives \(\mathcal J_2^{(N)}\sim2/N\). Every fixed connected-support sector, including the four-distinct tensor, is therefore small relative to the nonvanishing A_N.

For growing support, use the two nearest poles of the elementary function \(\tanh z\). Put \(a=\pi/2\). They are at \(\pm ia\), with residue one. The function
\[
H(z)=\tanh z-\frac{2z}{z^2+a^2}
\]
is analytic in \(|z|<3a\). For any fixed \(R\in(a,3a)\), Cauchy's coefficient bound and the explicit rational expansion imply, for even m,
\[
a_{m-1}=2(-1)^{m/2-1}a^{-m}+O_R(R^{-(m-1)}).
\]
In particular, \(|a_{m-1}|\ge a^{-m}=(2/\pi)^m\) for all sufficiently large even m. This argument supplies a lower bound for every large even support, without a numerical coefficient scan.

For N even, take only the support consisting of all leaves in the nonnegative RS sum. The elementary estimates
\(\beta_N\ge1/(4\sqrt N)\), \(D_N\le2\), and \(N!\ge(N/e)^N\)
then give, for every fixed \(r>0\) and all sufficiently large even N,
\[
\boxed{\quad
\begin{aligned}
\sum_{k\ge1}r^{2k}\mathcal J_{2k}^{(N)}
&\ge r^N\mathcal J_N^{(N)}\\
&\ge\frac1{16N}
\left(\frac{2rN}{e^2\pi^2}\right)^N
\longrightarrow\infty.
\end{aligned}
\quad}
\tag{SS15}
\]
For clarity, \(\beta_N\ge1/(4\sqrt N)\) follows from \(N-1\ge N/2\), \(1-k_N\ge1/2\), and \(B_N\le2\sqrt N\). The factorial lower bound follows by integrating \(\log x\) over \([1,N]\).

Since A_N stays at most one, no constants \(r_0>0\) and \(L<\infty\) can make RS15 hold uniformly on this family. Uniform admissibility, bounded overlap covariance, uniform positive coordinate strengths, observed-source diffuseness, and a positive signal floor are jointly insufficient for that sufficient connected-support budget.

The fixed-sector statement SS14 and the growing-support statement SS15 also show why a finite list of connected tensor bounds does not by itself furnish a summation radius. The failure is in the factorial growth across many different sites coupled through one common latent sign.

## 5. The complete even response nevertheless tends to zero

The original source variance provides an exact comparison without invoking any connected expansion. Write \(S_N=\sum_i\xi_i\), so \(X_N^2=S_N^2\). Expanding the fourth moment of the independent edge signs, or centering each edge sign and collecting its four possible multiplicity patterns, gives
\[
\operatorname{Var}(S_N^2)
=2N(N-1)(1-k)\,[1+(2N-3)k].
\]
Therefore
\[
\boxed{\quad
\operatorname{Var}(F_N)
=\frac{2(N-1)(1-k)[1+(2N-3)k]}
{N B_N^2}
\sim\frac4{\sqrt N}
\quad\text{under SS11}.
\quad}
\tag{SS16}
\]
One direct derivation uses the centered one-edge cumulants
\(\kappa_2=1-k\), \(\kappa_3=-2\theta(1-k)\), and
\(\kappa_4=-2(1-k)(1-3k)\), which follow by evaluating the two possible edge-sign values. For the sum, these cumulants multiply by N. Substitution into
\(E S_N^4=(N\theta)^4+6(N\theta)^2N\kappa_2+4(N\theta)N\kappa_3+3N^2\kappa_2^2+N\kappa_4\)
and subtraction of \(C_N^2\) gives the displayed factorization.

For the complete original Gaussian leaf record, conditional expectation contracts variance:
\[
0\le\operatorname{Var}(E[F_N\mid Y_t])
\le\operatorname{Var}(F_N)\longrightarrow0,
\qquad\text{uniformly over all }t\ge0.
\tag{SS17}
\]
Meanwhile the inherited odd linear projection gives
\(E(E[X_NX_N'/C_N\mid Y_t])^2\ge tA_N/(1+t)\).
Thus at each fixed positive time there is a positive actual odd-minus-even response for all large N. The divergent upper sum SS15 does not diagnose a divergent or harmful physical even response.

RS11 remains a valid finite bound for every N and t. Its scalar channel resummation has removed repeated observed-coordinate nonlinearities. The star shows that a second collective resummation can be needed: the same hidden binary variable is represented through many distinct observed supports, and summing their squared connected coefficients separately loses the cancellations that keep the complete predictor small.

## 6. Dilution removes every large original source coefficient, but loses a signal floor

A separate corollary distinguishes diffuseness over observed sites from diffuseness over the entire original graph. Take M independent copies of the N-leaf star, with the same parameters as SS11, and retain the original positive source
\[
X_{N,M}=\sum_{a=1}^M X_N^{(a)},\qquad
C_{N,M}=M C_N.
\]
The model is an original free ferromagnetic forest. Its leaf allocation is the block-diagonal direct sum of SS4. For every original vertex v in copy a, including its center,
\[
h_v^{(N,M)}=\frac1M h_v^{(N)},\qquad
\max_v h_v^{(N,M)}\le\frac1M,\qquad
A_{N,M}=\frac{A_N}{M}.
\tag{SS18}
\]
The bound on h uses Cauchy--Schwarz in one original replica.

Write \(m_a=E[(X_N^{(a)})^2/C_N\mid q^{(a)}]\). Conditional on all overlaps, each cross-source term \(X_N^{(a)}X_N^{(b)}\), a different from b, has mean zero. Indeed simultaneous reversal of both replicas in component a preserves every overlap, preserves the original measure, and reverses that cross term. Consequently
\[
E[X_{N,M}^2/C_{N,M}-1\mid q]
=\frac1M\sum_{a=1}^M(m_a-1).
\tag{SS19}
\]
The component overlap vectors are independent. Joint cumulants vanish whenever their arguments divide into two nonempty independent groups. Therefore a distinct-support source cumulant is zero if its support meets multiple components, and is \(c_S/M\) if its support lies within one component. It follows exactly that
\[
\boxed{\qquad
\mathcal J_n^{(N,M)}=\frac1M\mathcal J_n^{(N)},\qquad
\frac{\sum_n r^n\mathcal J_n^{(N,M)}}{A_{N,M}}
=\frac{\sum_n r^n\mathcal J_n^{(N)}}{A_N}.
\qquad}
\tag{SS20}
\]
Thus the relative budget still has no uniform radius when M tends to infinity with N, even though every source coefficient on the full original forest tends to zero. The strictly positive coordinate allocation, bounded overlap Gram, and diverging spin Gram remain as in SS12--SS13.

For the complete Gaussian observation of all chosen leaves, the analogous independent-component conditional calculation gives
\[
\operatorname{Var}(E[X_{N,M}^2/C_{N,M}\mid Y])
=\frac1M\operatorname{Var}(E[F_N\mid Y^{(1)}])
\le\frac1M\operatorname{Var}(F_N).
\tag{SS21}
\]
This uses source symmetry and the actual independent component output laws, rather than a bound on the variance of the whole squared source. The latter need not vanish when M grows.

This corollary has \(A_{N,M}\to0\), so it does not combine full-graph source diffuseness with a positive signal floor. The primary single-star result combines observed-source diffuseness with that floor; the diluted forest combines full-graph diffuseness with failure of the relative budget. Neither is asserted to possess all features of the critical cubic source at once.

## Provenance and remaining target

* [retained-response-25.md](retained-response-25.md), RS11--RS16, supplies the complete Gaussian bound, the distinct-support budget, and its physical sufficient interface. SS15 addresses only the size-uniform sufficiency condition.
* [overlap-appell-24.md](overlap-appell-24.md), AP9--AP10, identified a different factorial obstruction in repeated observation slots of a two-spin model. The present calculation uses pairwise different sites throughout and keeps the RS finite-support resummation intact.
* The original critical mesh in [overlap-signal-24.md](overlap-signal-24.md) has additional geometric structure absent from the star. The algebraic properties listed in SS12--SS13 therefore cannot alone substitute for a proof of its actual connected-support budget. This note does not deny that such a budget, or another complete-response mechanism, may hold on the fixed critical cubic model.

No independent audit, numerical scan, change to the original source, or replacement of the actual overlap law was used. The companion [overlap-score-26.md](overlap-score-26.md) computes the actual complete-coordinate response limit by retaining the hidden sign likelihood and its nonlinear coordinate score. The critical cubic connected response, all-scale source signal, and the complete conformal-limit target remain open.
