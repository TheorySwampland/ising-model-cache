# Discrete random fields and the magnetic prediction

Author derivation, 2026-11-30. At \(t=1\) the independent sign field has the same Binder test as the independent Gaussian field. If \(d=D_R\to0\) on the strict records, its conditional magnetic mean differs from \(u\cdot\varepsilon/2\) by \(o_{\mathbb P}(1)\), and its conditional magnetic variance tends to \(1/2\). The entire mean vector and Hilbert–Schmidt covariance also have the Gaussian predictions for any fixed symmetric iid disorder of finite variance, or any fixed centered unit-variance iid disorder of finite third absolute moment. The full test tolerates symmetric sparse pulses with activation probability \(\rho_R\gg1/\chi_R\). At \(\rho_R=c/\chi_R\) with small fixed \(c>0\), genuinely bounded physical pulses of the prescribed site variances can instead leave the mean thermal variance close to one, independently of \(d\).

## A one-site comparison at fixed strength

Use \(Y=a\cdot\sigma\) with zero-field variance one, \(F_i=(Ga)_i\), \(w_i=a_i/F_i\) on the positive support, \(X_i=\sqrt{w_i}\sigma_i\), \(u_i=\sqrt{a_iF_i}\), and \(K=\mu(XX^{\mathsf T})\). Then \(Y=u\cdot X\), \(|u|=1\), \(Ku=u\), and \(\|K\|=1\). Put \(B=\operatorname{Tr}K^2\), \(C_t=K(I+tK)^{-1}\), \(w_*=\max w_i\) and \(H_2=\sum w_i^2\). The geometry of the strict records gives \(B=O(1)\), \(w_*\le C/\chi_R\), \(H_2\asymp1/J_R\) with \(J_R=\chi_R^2/R^3\), and \(\chi_R\ge cR^{3-p'}\) for a fixed \(p'<3/2\). In particular \(J_R\) grows at least as a positive power of \(R\). Use the true nearest-neighbor law in ordinary field \((v+\sqrt t\,z)\cdot X\), with fixed \(t>0\) and \(\|v\|\le L\), and denote its mean and covariance of \(X\) by \(m,H\). The predictions are \(C_t(v+\sqrt t\,z)\) and \(C_t\). The iid field \(z\) is sampled with its original product weights. [Gaussian-disorder theorem (3)–(4)](observation-heat.md) · [Record normalization](vertical-response.md)

For a single varying *physical* field \(x\) at site \(i\), conditional on all the other fields,
\[
 \begin{split}
 m(x)&=\bar m+b_i\tanh(\lambda+x),\\
 H(x)&=\bar H+D_i\tanh(\lambda+x)
                         +b_i b_i^{\mathsf T}\operatorname{sech}^2(\lambda+x).
 \end{split}
 \tag{1}
\]
Here \(\bar m,b_i\) are the average and half-difference of the two mean vectors under pinning \(\sigma_i=\pm\), and \(\bar H,D_i\) are the corresponding average and half-difference of their covariance matrices. The fixed deterministic bias at \(i\) may be included in \(\lambda\). This is the two-component variance formula. Define \(\alpha_i=\|K e_i\|/\sqrt{w_i}\le1\), where \(e_i\) is the coordinate unit vector. Adjusting the field at \(i\) to make its sign unbiased identifies \(b_i\) with \(\operatorname{Cov}(X,\sigma_i)\) there. Coordinatewise ferromagnetic covariance comparison gives \(\|b_i\|\le\alpha_i\). It also gives \(0\le H_{jk}\le K_{jk}\) in every ordinary field, including either pin by taking limits. Thus \(\|\bar H\|_{\rm HS},\|D_i\|_{\rm HS}\le\sqrt B\), and \(\|H\|\le1\). Finally \(\|C_te_i\|\le\|Ke_i\|\) by functional calculus. These estimates do not use \(\operatorname{Tr}K\). [Ding–Song–Sun, Corollary 1.3](https://arxiv.org/abs/2107.09243)

Set \(\mathcal R(z)=(m-C_t(v+\sqrt t z),\,H-C_t)\) in the Euclidean and Hilbert–Schmidt product space. For a bounded test \(\psi\) with bounded Fréchet derivatives through order four, (1) gives \(|\partial_{z_i}^4\psi(\mathcal R(z))|\le C_{t,B}\|\psi\|_{C^4}w_i^2\). Indeed the \(k\)-th derivative of either output has norm at most \(C_{k,t,B}w_i^{k/2}\), \(1\le k\le4\). For independent symmetric \(z_i\) of variance one and independent standard Gaussians \(g_i\), one-coordinate Taylor replacement through degree three proves
\[
 |\mathbb E\psi(\mathcal R(z))-\mathbb E\psi(\mathcal R(g))|
 \le C_{t,B}\|\psi\|_{C^4}\sum_i w_i^2(3+\mathbb E z_i^4).
 \tag{2}
\]
It suffices that each third moment vanish. In particular residual norms go to zero in probability whenever the Gaussian-disorder result applies and the right side tends to zero. The covariance residual is deterministically bounded in Hilbert–Schmidt norm. For fixed bounded iid laws and bounded biases the mean comparison also holds in every fixed finite moment. In fact changing the \(i\)-th disorder coordinate changes the mean vector by at most \(C_t\|Ke_i\|\) times the coordinate change. Hilbert-space Efron–Stein bounds its total variance, and bounded differences concentrate the residual norm with variance parameter \(O_{t,B}(1)\). Its center is bounded under convergence in probability.

## The sharp scale for a symmetric sparse magnetic test

For the full mean residual, and for the covariance applied to any preassigned unit vector, the physical scale \(w_*\) suffices. Let \(\mathcal M=m-C_t(v+\sqrt t z)\). For independent symmetric variance-one fields, set
\[
 \Lambda_R=\sup_i\mathbb E[z_i^2\min(1,t w_*z_i^2)] .
\]
For smooth tests of the mean vector one has
\[
 |\mathbb E\psi(\mathcal M(z))-\mathbb E\psi(\mathcal M(g))|
       \le C_{t,L,B}\|\psi\|_{C^4}(\Lambda_R+w_*).
 \tag{3}
\]
This includes every fixed symmetric iid distribution of finite variance by dominated convergence. For the active sign \(z_i=\delta_i\varepsilon_i/\sqrt{\rho_R}\), with independent Bernoulli activity and fair signs, \(\Lambda_R=\min(1,tw_*/\rho_R)\).

To prove (3), replace one coordinate at a time, the other coordinates having their current symmetric product law. Put \(s_i=\tanh\lambda\) at zero fresh field at the replaced coordinate. By the comparison in (1), changing any other unit input coordinate \(z_j\) changes this spin mean at Lipschitz rate at most \(\sqrt{t w_j}G_{ij}\). Zero deterministic bias gives zero disorder mean by global sign reversal. A bias of norm at most \(L\) changes the spin mean by at most \(L\alpha_i\). Efron–Stein therefore yields \(\mathbb E|s_i|\le C_{t,L}\alpha_i\), uniformly at every replacement, using only the variance of the disorder. For the function \(f(x)=\psi(\mathcal M(x))\) of the physical increment \(x\), one has
\[
 \left|\frac{f(x)+f(-x)}2-f(0)-\frac{x^2}2 f''(0)\right|
 \le C\|\psi\|_{C^4}(\alpha_i^2+\alpha_i|s_i|)
                                      \min(x^4,x^2).
 \tag{4}
\]
For the term linearized in the vector increment at \(x=0\), the linear predictor cancels in the even difference. The even increment in \(\tanh(\lambda+x)\) equals \(-s_i(1-s_i^2)\tanh^2 x/(1-s_i^2\tanh^2 x)\). Subtracting its quadratic term gives \(O(|s_i|\min(x^4,x^2))\), uniformly also for \(|x|\ge1\) since \((1-s_i^2)/(1-s_i^2\tanh^2 x)\le1\). For the remaining test-function Taylor error, the first through fourth vector derivatives have norms at most \(C\alpha_i\). Its fourth derivative on \([-1,1]\) is \(O(\|\psi\|_{C^4}\alpha_i^2)\), including the term with the change of first test derivative since the linearization at zero was subtracted. Outside that interval its absolute value and its subtracted quadratic term are \(O(\|\psi\|_{C^4}\alpha_i^2 x^2)\). This proves (4). At \(x=\sqrt{tw_i}z_i\) the quadratic means match. Sum (4) using \(\sum_i w_i\alpha_i^2=B\) to obtain (3).

If \(d\to0\) and \(\Lambda_R\to0\), (3) transfers the complete mean prediction. For a deterministic unit direction \(b\), approximate \(Hb\) by \([m(v+s b)-m(v-s b)]/(2s)\) in the *same* realization, keeping the same disorder argument in both means. The error in vector norm is \(Cs^2\) uniformly in the field. Indeed its pairing with any unit \(c\) uses the fourth cumulant of \(c\cdot X,b\cdot X,b\cdot X,b\cdot X\), uniformly bounded by Hölder and uniform centered sub-Gaussian moments because every ordinary-field covariance has operator norm at most one. The two shifted predictions differ by \(2s C_t b\). First holding \(s>0\) fixed, then decreasing it, gives \(\|(H-C_t)b\|\to0\) in probability, uniformly in choices of a deterministic direction. In particular the actual magnetic predictions at \(t=1,v=0\) are \(u\cdot z/2\) and \(1/2\) under \(\rho_R\gg1/\chi_R\). The following heat-flow argument yields the full matrix norm at this same sparsity.

For an arbitrary centered fixed law of finite third absolute moment the analogous mean-vector replacement through degree two costs at most \(C_{t,B}\|\psi\|_{C^3}(1+\mathbb E|z_1|^3)\sqrt{H_2}\). Indeed the \(k\)-th one-coordinate mean-residual derivative is bounded by \(C_{k,t}w_i^{(k-1)/2}\|Ke_i\|\), including the linear prediction at \(k=1\). The sum of the absolute third test derivatives is bounded coordinatewise before replacing, using \(\sum_i w_i\|Ke_i\|\le\sqrt{B H_2}\) and \(\|Ke_i\|\le\sqrt{w_i}\). The same finite difference thus gives the magnetic variance comparison for these skew fields as well.

## Recovering the complete covariance by adding ordinary field noise

Let \(B_s\) be independent Brownian field coordinates and set \(h_s=v+\sqrt t\,z+B_s\), \(0\le s\le1\), in the scaled \(X\) coordinates. Write \(m_s=m(h_s)\), \(H_s=H(h_s)\), \(J_s=C_{t+s}\), \(r_s=m_s-J_sh_s\). If \(d\to0\), then in either the symmetric regime of (3) or the fixed finite-third-moment regime,
\[
        \mathbb E\|r_0\|^2\longrightarrow0,\qquad
        \mathbb E\|H_0-C_t\|_{\rm HS}^2\longrightarrow0 .
 \tag{4a}
\]
Indeed at each fixed \(s\) the coordinates after combining the two independent fields, divided by \(\sqrt{t+s}\), still meet the same hypotheses. In the symmetric case their tail parameter in (3) is at most \(C_t(\Lambda_R+w_*)\), by splitting the sum according to its larger summand. The mean residual thus tends to zero in probability. Its squares are uniformly integrable. Here are details that also cover infinite fourth disorder moment. The mean map has coordinate Lipschitz constants \(L_i\le C_t\|Ke_i\|\), with \(\sum_i L_i^2\le C_tB\) and \(\max L_i^2\le C_tw_*\). Its Doob increments in the independent normalized disorder coordinates \(y_i\) are bounded in norm by \(L_i(|y_i|+1)\), with conditional second moments at most \(C L_i^2\). Truncate the increments at norm one and conditionally recenter them. The sum of discarded centered increments has squared mean norm at most \(C\sum_i L_i^2\sup_j\mathbb E[(|y_j|+1)^2\mathbf1_{\{(\max_i L_i)(|y_j|+1)>1\}}]=o(1)\) by the stated tail condition, also valid for a fixed finite-third-moment law. The sum of truncated increments has uniformly bounded fourth moment by a stepwise expansion of the fourth power of its Hilbert norm using the bound two for each increment and its deterministic conditional variance bound \(C L_i^2\). The terms quadratic in the old martingale have a bounded sum by its second moment bound, and the linear and constant terms are bounded by the same variance sum. The mean of \(m_s\) is bounded by \(L\) for symmetric disorder, using spin reversal and the bias Lipschitz bound. For skew disorder direct replacement for the vector \(m\) costs \(C(1+\mathbb E|y_1|^3)\sqrt{BH_2}\) by the same one-coordinate proof, bounding its third derivative in norm. The linear predictor has the same square-integrability argument. This proves the asserted uniform integrability and \(\mathbb E\|r_s\|^2\to0\) for fixed \(s\). The second moments of \(m_s,J_sh_s,r_s\) are bounded uniformly in \(0\le s\le1\).

The hard-spin identity \(\Delta\log\mu e^{h\cdot X}=\operatorname{Tr}K-|m(h)|^2\) gives the evolution under the additional ordinary field noise,
\[
  dr_s=(H_s-J_s)dB_s-
               [H_s r_s+(H_s-J_s)J_s h_s]\,ds,\qquad
  dH_s=\sum_i T_i\,dB_{s,i}-[H_s^2+T[m_s]]\,ds ,
\]
where \(T_i=\partial_i H_s\) and \(T[m_s]=\sum_i m_{s,i}T_i\). Here \(J_s'=-J_s^2\). The first squared-norm identity, integrated from zero to one, yields \(\int_0^1 f(s)\,ds\to0\), \(f(s)=\mathbb E\|H_s-J_s\|_{\rm HS}^2\). The two drift pairings are bounded by \(C(\mathbb E\|r_s\|^2+\sqrt{\mathbb E\|r_s\|^2})\), using the uniform second moment of the predicted mean and the operator bounds. The second squared-norm identity gives
\[
  f'(s)\ge-C f(s)-\mathbb E[|m_s|^2\|H_s-J_s\|_{\rm HS}^2]\ge-C_{t,L,B}.
\]
In fact the positive term \(\sum_i\|T_i\|_{\rm HS}^2\) absorbs \(2\langle H_s-J_s,T[m_s]\rangle\) by completing the square, and \(\|H_s^2-J_s^2\|_{\rm HS}\le2\|H_s-J_s\|_{\rm HS}\). The deterministic Hilbert–Schmidt bound \(\|H_s-J_s\|_{\rm HS}\le2\sqrt B\) pays the last expectation. These calculations are legitimate first in finite dimension, where the higher spin derivatives are bounded. The final constants are dimension-independent. If \(f(0)\) were bounded below, the derivative bound would force a positive integral on a fixed initial interval. This proves (4a). Since the covariance residual is uniformly bounded, it tends to zero in every fixed finite moment. [Underlying ordinary-field differential identities](disorder-force.md)

## Full covariance for skew fields

A dimension-independent disorder derivative estimate up to a logarithm controls the skew correction to the complete matrix. At any scaled ordinary field \(h\), take two iid physical spin configurations. Given their disagreement set \(D=\{i:\sigma_i\ne\sigma_i'\}\) and the agreeing values, the first spins on \(D\) have the *zero-field* Ising law on \(D\) at doubled coupling. Crossing-edge and field terms cancel in the product Gibbs density. Consequently
\[
 H_{jk}(h)=\mathbb E_h U_{jk},\qquad
 U_{jk}=2\sqrt{w_jw_k}\mathbf1_{\{j,k\in D\}}G_{D,2\beta_c}(j,k)
             \in[0,2\sqrt{w_jw_k}].
\]
For all unit \(b\), \(\partial_b H_{jk}\) is the covariance of \(U_{jk}\) with \(b\cdot(X+X')\). Size-biasing by \(U_{jk}\) costs relative entropy at most \(\log(2\sqrt{w_jw_k}/H_{jk})\). The latter linear variable, centered, is sub-Gaussian uniformly in \(h,b\). The exponential entropy inequality, optimized in its scalar parameter, therefore gives
\[
 \|\nabla H_{jk}\|\le C K_{jk}\sqrt{\log(2e/G_{jk})},\qquad
 E_3:=\sum_r\|\partial_r H\|_{\rm HS}^2
       \le C\sum_{jk}K_{jk}^2\log(2e/G_{jk})\le C B\log(2+R).
 \tag{5}
\]
Zero entries are omitted. Monotonicity of \(x\sqrt{\log(eM/x)}\) on \((0,M]\) and \(H_{jk}\le K_{jk}\) give the first bound. The last inequality uses the strict record's lower two-point bound \(G_{jk}\ge c\chi_R/R^3\) on the fixed probe support. The derivatives in (5) are in \(X\)-field coordinates, before multiplying by the fixed \(\sqrt t\).

For iid centered variance-one \(z_i\) with third moment \(\gamma_3\) and fourth moment \(M_4\), one gets the full test bound
\[
 |\mathbb E\psi(\mathcal R(z))-\mathbb E\psi(\mathcal R(g))|
 \le C_{t,B}\|\psi\|_{C^4}\left[(3+M_4)H_2+
  |\gamma_3|\{\sqrt{w_*}\log(2+R)+\sqrt{H_2\log(2+R)}\}\right].
 \tag{6}
\]
To see the cancellations, interpolate every coordinate independently with the common mixture \((1-s)\gamma+s\,\mathcal L(z_1)\), \(0\le s\le1\). Differentiate the product expectation in \(s\), then Taylor-expand the one-coordinate difference at zero. The unmatched third terms are \(\gamma_3/6\) times the third derivatives at vectors with that coordinate zeroed. Move each derivative to the common hybrid field inside the expectation. The error, by the pointwise fourth bound preceding (2) and the first absolute moment, is \(O((3+M_4)H_2)\) with the factors in (6). This step permits summing the signed derivatives in the same realization.

Write \(c_i=He_i\), \(T_i=\partial_i H\), \(m_i=\mu_h X_i\). Since \(X_i^2=w_i\), differentiation gives
\[
 \partial_i^2m=-2m_ic_i,\qquad
 \partial_i^2 H=-2m_iT_i-2c_i c_i^{\mathsf T},\qquad
 \partial_i^3H=(6m_i^2-2w_i)T_i+12m_i c_i c_i^{\mathsf T}.
\]
For \(b_i=6m_i^2-2w_i\), \(|b|\le C\sqrt{H_2}\). Thus \(\sum_i\partial_i^3 H\) has norm at most \(C\sqrt{E_3 H_2}+C\sqrt{w_*}B\), and \(\sum_i\partial_i^3m=Hb\). In the third derivative of a test, terms with three first derivatives are bounded after summation by \(C\sqrt{w_*}(B+E_3)\), since their largest individual norm is \(O(\sqrt{w_*})\) by (1) and the sum of their squared norms is \(O(B+E_3)\). For terms with a first and a second derivative use the displayed second derivative identities. Terms with \(m_i\) cost \(C\sqrt{w_*}(B+E_3)\) by Cauchy–Schwarz. Those with \(c_ic_i^{\mathsf T}\) cost \(C\sqrt{w_*}\sum_i\|c_i\|^2\). Multiplying by the fixed strength factors completes (6). Both errors vanish for a fixed fourth-moment law on the strict records. The fourth norm or third moment may vary with \(R\) if the displayed errors still vanish.

## A bounded-pulse failure at the sparse scale

Set \(t=1,v=0\) and \(\rho=c/\chi_R\), with \(c>0\) a small fixed number. The physical fields \(h_i=\delta_i\varepsilon_i\sqrt{w_i/\rho}\) are bounded uniformly in \(R\). The positive plateau alone contains \(\asymp R^3/\chi_R\) active sites in expectation, which diverges. Nevertheless for \(h_R=\chi_R/R^3\),
\[
 \mathbb E_{\rm iid} (\mu_hY)^2\le Cc,\qquad
 \mathbb E_{\rm iid}\operatorname{Var}_hY\ge1-Cc-o_R(1).
 \tag{7}
\]
This estimate holds on the strict records independently of the zero-field deficit.

For the first inequality, varying just the \(i\)-th physical field moves the conditional magnetic mean in an interval of width at most \(2F_i\), from the scalar version of (1) and the two-point bound. A new independent site pulse differs from the inactive case with probability \(\rho\), so its conditional variance is at most \(4\rho F_i^2\). Efron–Stein and sign symmetry give the result since \(\sum F_i^2\le C\chi_R\) on the support. Its fourth moment is at most \(C(c^2+c h_R)\). In fact in the coordinate revelation martingale of \(\mu_hY\) each increment is bounded by \(2F_i\) and has conditional variance at most \(4\rho F_i^2\), by applying the same coordinate argument before averaging the unrevealed inputs. Expanding the fourth power stepwise, the second-order terms sum to \(O(c^2)\), the fourth-order terms to \(O(c\max F_i^2)\), and the third-order terms to \(O(c^{3/2}\max F_i)\) by the second moment bound on each partial martingale. Use \(\max F_i^2\le C h_R\).

For the second inequality of (7), put \(q_i=\tanh\sqrt{w_i/\rho}\). The actual binary observation experiment activates a site with probability \(\rho\), then reports its planted spin through a binary symmetric channel of fidelity \(q_i\). Its likelihood relative to the independent pulse experiment is
\[
 L=\mu\prod_i(1+\delta_i q_i\varepsilon_i\sigma_i),\qquad
 \mathbb E_{\rm iid}L^2
    =\mu^{\otimes2}\prod_i(1+\rho q_i^2\sigma_i\sigma_i')\le1+C c^2 .
 \tag{8}
\]
Indeed \(r_i=\operatorname{artanh}(\rho q_i^2)\le2\rho\) for large \(R\). Bound the product by \(\exp(\sum_i r_i\sigma_i\sigma_i')\). The zero-field Wick comparison for two independent replicas bounds the exponential moment by \(\det(I-K_r^2)^{-1/2}\), \(K_r=\operatorname{diag}(\sqrt r)\,G\,\operatorname{diag}(\sqrt r)\). The support row sum and the strict squared bubble respectively give \(\|K_r\|\le C\rho\chi_R\le Cc\) and \(\operatorname{Tr}K_r^2\le C\rho^2R^3 J_R\le Cc^2\). Choose \(c\) small. In the planted experiment posterior averaging returns the original spin law, so \(\mathbb E_{\rm planted}\operatorname{Var}_hY=1-\mathbb E_{\rm iid}[L(\mu_hY)^2]\). The latter correction is \(O(c+\sqrt{c h_R})\) by the fourth moment and (8). The two disorder laws have total variation \(O(c)\), and \(0\le\operatorname{Var}_hY\le1\) in every ordinary field. This proves (7). [Two-replica determinant bound](vertical-response.md)

In particular for small enough fixed \(c\), under the independent pulse law the thermal variance exceeds \(3/4\) with probability bounded away from zero. The predicted magnetic mean \(u\cdot z/2\) has limiting law \(N(0,1/4)\), since \(\max_i u_i/\sqrt{\rho}=O_c(\sqrt{h_R})\to0\) and the linear summands have total variance one before division by two. The first bound in (7) therefore also gives a persistent mean-prediction error with positive probability. These discrepancies can arise from the pulse distribution alone, even under the Gaussianizing hypothesis. The prescribed site variances give an invalid Binder test if the standardized rare pulses are left unrestricted.

## Calibrating finite-amplitude pulses by their actual spin response

There is a corrected comparison even at and beyond the sparse scale. Let \(x_i\) denote the independent *physical* symmetric fields, with \(\mathbb E x_i^2\le T w_i\), \(T\) fixed. Give the zero-field system no deterministic bias in this section. Write
\[
 q_i=\tanh x_i,\quad b_i=\mathbb E q_i^2,\quad
 \widehat h_i=q_i/\sqrt{w_i},\qquad D_{ii}^2=b_i/w_i,\qquad
 J=K-KD(I+DKD)^{-1}DK ,
\]
where \(D\) is nonnegative diagonal. On the strict records, \(d\to0\) implies
\[
 \mathbb E\|m-J\widehat h\|^2\longrightarrow0,\qquad
 \mathbb E\|H-J\|_{\rm HS}^2\longrightarrow0 .
 \tag{8a}
\]
Here \(m,H\) are measured in the actual fields \(x_i\). In particular the sparse iid-activity example of (7) has \(D_{ii}^2=(\rho/w_i)\tanh^2\sqrt{w_i/\rho}\). All matrix entries and the predicted input are known before any posterior sampling.

First compare the mean with a Gaussian ordinary field whose individual \(\tanh\) variances match \(b_i\). Choose \(\tau_i\ge0\) by \(\mathbb E\tanh^2(\sqrt{\tau_i}g_i)=b_i\), with \(\tau_i=0\) for \(b_i=0\). Since \(b_i\le T w_i=o(1)\), \(\tau_i=b_i+O(b_i^2)\) uniformly by the one-dimensional Gaussian expansion and monotonicity. In replacing first one field by the other, use the product coordinates \(q_i\) themselves. Conditional on the remaining fields, write \(s_i=\mu_{x_i=0}\sigma_i\), \(c_i=\operatorname{Cov}_{x_i=0}(X,\sigma_i)\). For \(y\in[-1,1]\), the mean at \(\tanh x_i=y\) is exactly
\[
                     m(y)=m(0)+c_i\,y/(1+s_i y).
\]
Here \(|s_i|\le\tanh(6\beta_c)<1\) by finite energy at the site with zero external field. Moreover \(\|c_i\|\le\alpha_i\), \(\mathbb E s_i^2\le C_T\alpha_i^2\) by Efron–Stein as in (4), valid for every hybrid product. The linear predictor in the variable \(y\) has derivative \(Je_i/\sqrt{w_i}\) of norm \(O_T(\alpha_i)\), by \(J=K-JD^2K\), \(\|J\|\le1\). The residual's higher \(k\)-th derivatives in \(y\) have norms \(O_{k,\beta}(\alpha_i|s_i|^{k-1})\) for \(k\ge2\). For a bounded \(C^4\) test, the fourth derivative is therefore bounded by
\[
 C_{T,\beta}\|\psi\|_{C^4}
     (\alpha_i^4+\alpha_i^3|s_i|+\alpha_i^2s_i^2+\alpha_i|s_i|^3).
\]
Its expectation over the remaining fields is \(O(\|\psi\|_{C^4}\alpha_i^3)\). Both replaced \(q_i\)'s are symmetric with matching second moment and fourth moments at most \(b_i\). Thus their full mean-residual test discrepancy is \(O_{T,\beta}(\|\psi\|_{C^4}\sum_i b_i\alpha_i^3)=O_{T,\beta}(B\|\psi\|_{C^4}\max_i\alpha_i)\). The strict bubble gives \(\max_i\alpha_i^2=\max_i\sum_j w_jG_{ij}^2\le C\chi_R/R^3\to0\).

For the matched Gaussian field the diagonal observation theorem yields \(H-J'\to0\) in mean-square Hilbert–Schmidt norm for \(J'\) defined by the profile \(\tau_i/w_i\). Indeed that profile is uniformly bounded. The residual \(m-J'\operatorname{diag}(\sqrt{\tau_i/w_i})g\) is odd and its Gaussian gradient is \((H-J')\operatorname{diag}(\sqrt{\tau_i/w_i})\). Gaussian Poincaré gives convergence of the whole mean. The resolvent identity gives \(\|J'-J\|_{\rm HS}\le C_T\sqrt B\,w_*\), and after applying \(J\), replacing \(\sqrt{\tau_i}g_i/\sqrt{w_i}\) by \(\tanh(\sqrt{\tau_i}g_i)/\sqrt{w_i}\) costs \(O_T(\sqrt B\,w_*)\) in \(L^2\). This uses centering and independence of the differences and \(|x-\tanh x|\le C|x|^3\). The resulting comparison proves convergence in probability of the corrected mean. For the upgrade to \(L^2\), symmetry centers the means at zero bias. Their coordinate increments have uniformly bounded range \(C\alpha_i\) and conditional variances at most \(C_T\|Ke_i\|^2\), by the bounded hyperbolic-tangent representation and Efron–Stein on the single coordinate. The linear predictors have the same bounds. The fourth-moment martingale estimate used after (4a) now applies without truncation. [Ordinary independent Gaussian fields with an arbitrary deterministic diagonal observation mask, equation (2)](conditioned-noise.md)

For the complete covariance start a Brownian field \(B_s\) as in (4a), so the physical fields at added time \(s\) are \(x_i(s)=x_i+\sqrt{w_i}B_{s,i}\). Put \(q_i(s)=\tanh x_i(s)\), \(b_i(s)=\mathbb E q_i(s)^2\), and \(J_s=J(I+sJ)^{-1}\). On \(0\le s\le1\),
\[
 b_i'(s)=w_i\,\mathbb E[1-4q_i(s)^2+3q_i(s)^4]
             =w_i+O_T(w_i^2),\quad
 \mathbb E|q_i(s)-q_i(0)-\sqrt{w_i}B_{s,i}|^2\le C_Tw_i^2 .
\]
The derivative is the scalar Brownian generator, using \(b_i(s)\le (T+1)w_i\). For the second bound integrate \((\tanh)'(x+r)-1\) from \(0\) to \(y=\sqrt{w_i}B_{s,i}\), giving an absolute error at most \(2|y|q_i(0)^2+2|y|^3/3\). The errors are centered and independent between sites. The covariance predicted by the profile \(b_i(s)/w_i\) differs from \(J_s\) by \(O_T(\sqrt B\,w_*)\) in Hilbert–Schmidt norm. Applying the proved mean comparison at each fixed \(s\), followed by these two estimates and \(\|J_s\|_{\rm HS}\le\sqrt B\), gives \(m_s-J_s(\widehat h+B_s)\to0\) in \(L^2\). This residual has exactly the stochastic differential displayed after (4a), with \(J_s\) in place of \(C_{t+s}\) and \(\widehat h+B_s\) as its prediction input. The true spins still use \(x_i(s)\). Hence the same integrated energy and lower derivative bound give the second assertion of (8a) at \(s=0\).

For an explicit homogeneous calibration in the scaled coordinates, activate site \(i\) with probability \(w_i/\lambda^2\), and if active choose physical field \(\pm\lambda\sqrt t\) fairly, with fixed \(\lambda>0\). Each site's prescribed physical field variance is \(t w_i\). Write \(z_i\) for its standardized input. Then \(D^2=t_{\rm eff}I\) and \(\widehat h=\sqrt{t_{\rm eff}}\,z\), where \(t_{\rm eff}=\tanh^2(\lambda\sqrt t)/\lambda^2\). The corrected scalar predictions are \(\sqrt{t_{\rm eff}}\,u\cdot z/(1+t_{\rm eff})\) and \(1/(1+t_{\rm eff})\). The activity probabilities in this explicit example vary with \(i\). Common activity gives the matrix profile displayed above. Deviations from the corrected predictions on an unbounded sequence certify a positive Binder subsequence even for finite-amplitude pulses.

## A single fixed asymmetric finite-variance law

The symmetry assumption in the finite-variance version has content even if the iid input law is required to be fixed once for all scales. Suppose there exists a Gaussianizing sequence of strict records. There is a further sequence and a single centered variance-one, asymmetric iid law for which the nominal unit-strength magnetic mean has a uniformly negative error in probability along that sequence. The construction uses unbounded, very rare physical fields.

Let \(n_R\asymp R^3\) be the positive support size, and fix numbers \(v_j=2^{-j-2}\) for \(j\ge1\). Independently in each disorder coordinate take a symmetric sign of variance \(1-\sum_jv_j\) and add independent centered variables \(B_j(b_j)-\delta_j\), where \(B_j(b_j)\) takes \(b_j\) with probability \(p_j\) and zero otherwise. Choose a strict record \(R_k\) inductively, set \(n_k=n_{R_k},\ \delta_k=n_k^{-1/2}\), and take \(p_k=\delta_k^2/(v_k+\delta_k^2)\), \(b_k=\delta_k/p_k\). The centered level has exactly variance \(v_k\). Choose the subsequence so sparse that \(\delta_{k+1}\le\delta_k/2,\ p_{k+1}\le p_k/2\) and \(\sqrt{\chi_{R_k}/n_k}/v_k\to0\). The resulting infinite independent sum converges in \(L^2\) and defines a single distribution. Its third absolute moment can be made infinite by taking \(v_k b_k\to\infty\), since conditional Jensen on the single \(k\)-th level bounds the third absolute moment of the sum below by that of the centered level.

At step \(k\), the head \(z^{<k}\) comprising the initial sign and all earlier levels is a fixed bounded centered law of variance \(s_k^2=1-\sum_{j\ge k}v_j\). Take \(R_k\) large enough also that the finite-third-moment comparison for this head, at strength \(s_k^2\), has probability of mean error above \(1/k\) less than \(1/k\) uniformly for every deterministic bias of norm at most two. This is allowed inductively since the head is already determined. The deterministic offset of all omitted levels in the scaled field is \(-d_k\mathbf1\), with \(\delta_k\le d_k=\sum_{j\ge k}\delta_j\le2\delta_k\), so it is such a bias. In the full disorder realization, adding back all omitted positive pulses has expected absolute effect on the thermal magnetic mean at most
\[
 2\sum_iF_i\sum_{j\ge k}p_j
 \le C\sqrt{n_k\chi_{R_k}}\,p_k
 \le C\,\frac{\sqrt{\chi_{R_k}/n_k}}{v_k}\longrightarrow0 .
\]
Each active site changes the mean by at most \(2F_i\), whatever the total amplitude or the other fields, by (1). Meanwhile the raw linear prediction from the centered tail \(u\cdot(z-z^{<k})\) has variance \(\sum_{j\ge k}v_j\to0\). The head prediction therefore gives, in the original model under the stated Gaussianizing hypothesis,
\[
         \mu_{\sqrt W z}Y-\tfrac12 u\cdot z
        =-\frac{d_k\sum_i u_i}{1+s_k^2}+o_{\mathbb P}(1).
 \tag{8b}
\]
On the positive probe plateau \(u_i\ge c/\sqrt{n_k}\), so the right side is bounded away from zero on its negative side with probability tending to one. The law is chosen using the subsequence and then held fixed. The argument exhibits the accumulated bias left by saturating the rare asymmetric compensating pulses. It makes no assertion that a Gaussianizing sequence actually exists in three dimensions.

## A finite-field certificate and true sign switches

For deviations of the covariance matrix, or of the scalar thermal variance, by \(0<a\le1\), use a smooth cutoff of its squared distance from the prediction, equal to one above \(a\) and zero below \(a/2\). Its first four derivatives have dimension-independent bounds \(C a^{-4}\). Let \(E_{\rm dis}\) denote the bracket on the right of (6), or just \(\sum_iw_i^2(3+\mathbb E z_i^4)\) in (2). The Gaussian finite-scale estimate and replacement imply
\[
 \mathbb P_z\big(\|H-C_t\|_{\rm HS}\ge a\big)
       \le \frac{C_{t,L}}{a\sqrt{\log(e+1/d)}}+ C_{t,L,B}a^{-4} E_{\rm dis}.
 \tag{9}
\]
Constants in the first term also depend on the specified strict-record envelope. Thus a verified probability \(b\) exceeding the additive disorder error certifies \(d\ge c\exp[-C/(a^2(b-C'a^{-4}E_{\rm dis})^2)]\). The same Gaussian pre-change-of-measure argument tests the vector mean residual using the first rather than the second log-likelihood derivative. For the scalar variance under (3), use the centered finite difference in the magnetic direction with \(s=c_0\sqrt a\). A deviation of the variance then forces one of the two mean-vector residuals at biases \(v\pm su\) above \(c a^{3/2}\). Applying the Gaussian mean certificate and (3) at that threshold gives the weaker but applicable bound \(C_t/[a^{3/2}\sqrt{\log(e+1/d)}]+C_t a^{-6}(\Lambda_R+w_*)\). In particular a fixed-probability deviation under sparsity \(\rho_R\gg w_*\) on an unbounded sequence certifies a positive Binder lower limit along that sequence. These are distributional bounds for the actual model on the scale where the inputs hold. [Gaussian finite-scale estimate (4)–(5)](observation-rate.md)

For the fully calibrated symmetric pulse experiment (8a) there is also an explicit finite-scale estimate. Write \(\mathcal L=\log(e+1/d)\), \(\eta=\max_i\alpha_i+w_*\), and use constants depending on the fixed strength bound and strict-record envelope. Uniformly over all the permitted symmetric field laws,
\[
 \mathbb P(\|m-J\widehat h\|\ge a)\le C[a^{-1}\mathcal L^{-1/2}+a^{-4}\eta],
 \qquad
 \mathbb P(\|H-J\|_{\rm HS}\ge a)\le C a^{-2}[\mathcal L^{-1/20}+\eta^{1/16}].
 \tag{9a}
\]
For the needed Gaussian estimate with a bounded diagonal strength profile, generate the masked observation followed by one unit of full observation by garbling the first segment of a sufficiently strong isotropic observation. The entropy of the true full path relative to its Gaussian reference equals the terminal entropy by sufficiency, at most \(C/\mathcal L\) from the finite Gaussian rate. Data processing gives the same bound on the two-segment experiment. On the second segment the mean residual \(r_s\) under the planted output satisfies that \((I+sJ)r_s\) is a martingale, with martingale integrand \((I+sJ)(H_s-J_s)\), by the innovation equations. The entropy chain rule bounds \(\int_0^1\mathbb E\|r_s\|^2ds\le C/\mathcal L\), so the starting residual has squared mean at most \(C/\mathcal L\) by martingale monotonicity. This starting residual is a function of the first output only. Passing first to the matched Gaussian data and then to ordinary white noise gives the bound \(C/(a\sqrt{\mathcal L})\), since the reverse white-data density has second moment at most \(e^{C_T B}\) and the two data laws have entropy \(O(1/\mathcal L)\). This is uniform over the profiles used in (8a). The matched-\(\tanh\) replacement above costs \(C a^{-4}\max_i\alpha_i\), and the Gaussian matrix and input corrections cost \(O(w_*^2/a^2)\). This gives the first bound. [Masked observation and its innovation martingale](conditioned-noise.md) · [Finite isotropic entropy and change of measure](observation-rate.md)

For the second bound, at every \(0\le s\le1\) use the same mean probability estimate for the added Brownian field in (8a). The correction from \(\widehat h(s)\) to \(\widehat h+B_s\) costs at most \(Cw_*/a^2\) in probability. The resulting \(r_s\) have uniformly bounded fourth moments by the bounded single-site \(\tanh\) increments and the fourth-moment argument above, also allowing the independent Gaussian term in their linear prediction. Hence
\[
 \sup_s\mathbb E\|r_s\|^2
 \le C[a^2+a^{-1/2}\mathcal L^{-1/4}+a^{-2}\eta^{1/2}]
 \le C[\mathcal L^{-1/5}+\eta^{1/4}]
\]
on taking \(a=\max(\mathcal L^{-1/10},\eta^{1/8})\) in the nontrivial range. Integration of the first stochastic differential in (4a) gives \(\int_0^1 f(s)\,ds\le C(\sup_s\mathbb E\|r_s\|^2)^{1/2}\). Since \(f'\ge-C\) and \(f\) is bounded, \(f(0)^2\le C'\int_0^1 f(s)\,ds\). Markov's inequality gives (9a). In particular, even for the bounded physical pulses of (7), a verified probability \(b\) of a covariance deviation \(a\) from the *corrected* matrix yields \(d\ge c\exp[-C/(a^2b-C'\eta^{1/16})^{20}]\) whenever the denominator's base is positive.

For fair signs let \(M(\varepsilon)=\mu_hY\), \(b_i^{\rm opt}=\mathbb E[\varepsilon_i M]\), with no deterministic bias. Suppress the \(i\)-th random field while retaining all the others. In that background denote \(r_i=\mu_0\sigma_i\), \(g_i=\operatorname{Cov}_0(Y,\sigma_i)\), \(\ell_i=\sqrt{t w_i}\), and \(q_i=\tanh\ell_i\). Ordinary one-site Gibbs reweighting gives the *exact* two physical samples
\[
 \frac{M(+)-M(-)}2=\frac{q_i g_i}{1-q_i^2r_i^2},\qquad
 \operatorname{Cov}_{\pm}(Y,\sigma_i)
           =g_i\,\frac{1-q_i^2}{(1\pm q_i r_i)^2}.
 \tag{10}
\]
The expectation of the first expression is \(b_i^{\rm opt}\). Its ratio to \(\ell_i\) times the average of the two covariances is \(q_i(1-q_i^2r_i^2)/[\ell_i(1-q_i^2)(1+q_i^2r_i^2)]=1+O_t(w_i)\), interpreted by continuity if \(g_i=0\). Since \(g_i\le F_i\), this yields \(\|b^{\rm opt}-\sqrt t\,\mathbb E[Hu]\|\le C_t w_*\). It also identifies \(\mathbb E(M-b^{\rm opt}\cdot\varepsilon)^2=\mathbb E(M-\sqrt t\,u\cdot\varepsilon/(1+t))^2-\|b^{\rm opt}-\sqrt t\,u/(1+t)\|^2\). Every difference in (10) is a flip of an actual site field of the original Ising model.

There is an exact three-site alternative to Gaussian cubic integration by parts. Put
\[
 W_3(\varepsilon)=
  \sum_{\substack{i,j,k\\\mathrm{distinct}}}u_i u_j u_k\,\varepsilon_i\varepsilon_j\varepsilon_k
  =(u\cdot\varepsilon)^3-3u\cdot\varepsilon+2\sum_i u_i^3\varepsilon_i .
\]
It is orthogonal to every linear predictor, and its squared norm is at most six. Then \(\mathbb E[W_3 M]\) is exactly the weighted sum over ordered distinct \(i,j,k\) of the signed eight-field contrast \(2^{-3}\sum_{\delta_i,\delta_j,\delta_k}\delta_i\delta_j\delta_k M(\delta)\), averaged over the other signs. Each contrast also equals \(t^{3/2}\) times the uniform average of \(\kappa_h(Y,X_i,X_j,X_k)\) as the three normalized sign coordinates vary independently in \([-1,1]\). This follows by integrating the three derivatives, or directly by finite differencing. A nonvanishing signed contrast on strict records therefore rules out \(d\to0\) by the \(L^2\) mean comparison for signs. All three switched physical locations are distinct.

There is also a direct, two-sided, finite-strength Binder certificate using only this contrast. There exist \(t_B>0,C_B<\infty\) uniformly for \(\operatorname{Tr}K^2\le B\) and \(\|K\|\le1\), such that
\[
 \left| -t^{-3/2}\mathbb E_\varepsilon[W_3 M]
             -\left[d-6\sum_i u_i^4+4\sum_i w_i u_i^4\right]\right|
                  \le C_B t,\qquad 0<t\le t_B .
 \tag{10a}
\]
For the proof use the exact sign numerator and denominator \(N=\mu[Y\prod_i(1+\theta_i\varepsilon_iX_i)]\), \(L=\mu[\prod_i(1+\theta_i\varepsilon_iX_i)]\), \(\theta_i=\tanh\sqrt{tw_i}/\sqrt{w_i}\le\sqrt t\). Write \(N_k,L_k\) for their homogeneous Walsh degrees. The squared norms of the degree \(k\) terms are at most \(t^k/k!\) times the corresponding full \(k\)-th tensor squared norms, allowing repeated sites for this upper bound. For \(I=X\cdot X'\) from two independent spin replicas these norms are \(\mu^{\otimes2}I^k\) and \(\mu^{\otimes2}[YY'I^k]\), respectively for the unweighted and magnetic-weighted tensors. The two-replica exponential bound gives a uniform \(\mathbb E[(1+|YY'|)e^{s|I|}]\) at a small absolute \(s>0\), by Hölder and the original magnetic moments. Thus the \(L^2\) norm of either degree is \(O_B((t/s)^{k/2})\). Walsh hypercontractivity gives the same geometric tail in each fixed \(L^p\), after decreasing the available \(t_B\). Also \(\|M\|_4\le C\sqrt t\) by symmetry and bounded differences with rates \(2\sqrt t\,u_i\). The exact identity \(M=N[1-(L-1)]+M(L-1)^2\), and the fact that \(N\) is odd and \(L\) even, now give
\[
       \|M-N_1-N_3+N_1L_2\|_2\le C_B t^{5/2}.
\]
This division does not require negative moments of \(L\). [Two-replica exponential bound](vertical-response.md) · [Bonami's product hypercontractivity](https://www.numdam.org/articles/10.5802/aif.357/)

A conservative computable choice is \(t_B=1/112,\ C_B=10^6e^B\). At \(s=1/4\) the determinant at strength \(1/2\) gives \(\mathbb E[(1+|YY'|)e^{|I|/4}]\le2\sqrt2 e^{B/12}\). Each degree has \(L^8\) norm at most \(A(28t)^{k/2}\), \(A=2e^{B/24}\). Sum the even and odd geometric tails with \(\sqrt{28t}\le1/2\) and use \(\|M\|_4\le3\sqrt t\) from bounded differences. The terms in the displayed \(L^2\) error are bounded in units of \(t^{5/2}\) by \(5600A\) for \(N-N_1-N_3\), and by \(19000A^2\) in total for \((N-N_1)(L-1),\,N_1(L-1-L_2),\,M(L-1)^2\). Multiplying by \(\|W_3\|_2\le\sqrt6\) and allowing the small multiplier correction below gives the stated constants.

Pair with \(W_3\). For each triple of distinct indices the degree-three coefficient of \(N_3-N_1L_2\) is precisely \(\theta_i\theta_j\theta_k\,\kappa(Y,X_i,X_j,X_k)\), since the three subtracted products are the Wick pairings. The multiplier \(\theta_i\theta_j\theta_k/t^{3/2}\) differs from one by \(O(tw_*)\). All these fourth cumulants are nonpositive for the positive probe, so the resulting contraction error is at most \(Ctw_*d\). Contracting *all* triples with \(u_i u_j u_k\) gives \(-d\). The repeated-index magnitude is exactly \(6\sum_i u_i^4-4\sum_iw_i u_i^4\), by \(-\kappa(Y,X_i,X_i,X_j)=2u_iK_{ij}\), \(Ku=u\), and inclusion–exclusion of the triply repeated term. This proves (10a). The diagonal correction is \(O(R^{-3})\) on the strict three-dimensional records. For every preassigned \(t_R\downarrow0\), the normalized signed three-site switch test in (10a) consequently has exactly the same upper limit as \(D_R\). This statement concerns the disorder average, with the \(t_R^{-3/2}\) amplification paid in any measurement.

The fourth-moment correction is especially simple at weak strength. For symmetric iid inputs with finite sixth moment, at fixed finite graph and \(v=0\),
\[
 \mathbb E_z\operatorname{Var}_{\sqrt{tW}z}Y-(1+t)^{-1}
  =t^2\left[B_{\rm G}+\tfrac23\,\kappa_4(z_1)\sum_i a_i^2\right]+O_{\Gamma,z}(t^3),
 \qquad t\downarrow0 .
 \tag{11}
\]
Here \(B_{\rm G}\) is the Gaussian coefficient from the earlier finite-box calculation. Taylor expansion of the independent coordinates adds \(\kappa_4(z_1)\sum_i\partial_i^4 V(0)/24\) to the Gaussian coefficient. With only coordinate \(i\) active, \(V(xe_i)=1-F_i^2\tanh^2(\sqrt{w_i}x)\) exactly by zero-field reversal and the binary mixture. Thus \(\partial_i^4 V(0)=16w_i^2F_i^2=16a_i^2\). For ordinary signs the offset is \(-4\sum a_i^2/3\), whereas for sparse signs its magnitude can stay finite at \(\rho\asymp1/\chi_R\). Equation (7) gives the corresponding actual unit-strength example by a separate argument. [Gaussian weak-field coefficient (1)](../output/quenched-probe.md)

## Enumeration at unit sign strength

Using the same two free boxes, constant magnetic probe, and numerical coupling \(\beta=0.221654626\) as the existing Gaussian calculation gives the following exhaustive sign-field averages. Both the disorder and the thermal configurations were enumerated. In these boxes the sign-field mean variance is slightly below \(1/2\), while the Gaussian-field means of \(0.57827(5),0.57388(4)\) are above \(1/2\). The reported excess compares finite graphs with appreciable individual field weights. [Existing finite-box calibration](../output/quenched-probe.md)

| Free box | \(H_2=\sum w_i^2\) | \(\mathbb E_\varepsilon V_h\) | \(\mathbb P_\varepsilon(\lvert V_h-1/2\rvert>0.1)\) | \(\mathbb E(M-b^{\rm opt}\cdot\varepsilon)^2\) | \(\mathbb E(W_3 M)/\sqrt6\) |
| --- | ---: | ---: | ---: | ---: | ---: |
| \(2\times2\times2\) | 1.78909 | 0.486337 | \(50/256\) | 0.0008734 | −0.0195361 |
| \(2\times2\times3\) | 2.04841 | 0.492697 | \(674/4096\) | 0.0010578 | −0.0201735 |

To reproduce the entries, for each of the \(2^n\) sign vectors use the zero-field probabilities and \(X,u\) from the existing finite-box routine. Normalize the \(2^n\) thermal weights \(\mu(\sigma)\exp(\varepsilon\cdot X(\sigma))\), compute \(M,V_h\) with \(Y=u\cdot X\), and sum the displayed signals with equal sign weights. The optimal slopes use \(2^{-n}\sum_\varepsilon\varepsilon_iM(\varepsilon)\). The two weak-strength sign coefficients in (11) evaluate to \(0.027192,0.064885\), respectively. In the eight-site box the off-diagonal Binder target of (10a) is \(0.27515069\). The normalized sign contrast is \(0.27508001\) at \(t=10^{-4}\) and \(0.27514363\) at \(t=10^{-5}\). Summing the eight actual sign changes for each triple agrees with the Walsh measurement to \(10^{-14}\) absolute precision at both strengths and at \(t=1\). The finite sums have only floating-point rounding error at the stated coupling. [Free-box routine](quenched-probe.py)
