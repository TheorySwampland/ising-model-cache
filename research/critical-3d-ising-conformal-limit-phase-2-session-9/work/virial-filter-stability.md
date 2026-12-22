# Shrinking-support filters can defeat a uniform virial-channel contraction

Date: 2026-10-28 (client date). Session 9 exploratory result.

**Status.** The transfer-space statements below have complete elementary proofs under their displayed spectral hypotheses. They are not estimates for the actual critical Ising virial sector. Their purpose is to sharpen which operator families a prospective contraction certificate may cover. The existing finite-star reduction and virial closure theorem are inherited results, not new claims here.

## 1. Research position and source boundary

The inherited `virial-source-audit.md`, §6, proposes the following sufficient test for an actual current approximating family: if its nonzero separated continuum channel has dimension \(\Delta\), and \(Q_a(2R)\leq\kappa Q_a(R)\) with \(\kappa<1/16\) uniformly along that family, then \(\Delta>2\). Its caution about unrestricted coefficients can be strengthened to an explicit shrinking-support counterexample to a broad, all-probes version of the test.

The inherited finite-star OS bridge proves an exact star-to-derivative reduction and states its additional approximation requirement in the same reflected norm. Neither the result below nor finite-basis certification supplies that approximation.

For primary-literature orientation: DTW's nonperturbative matching premise is Eq. (24) of [1501.01776v4](https://arxiv.org/pdf/1501.01776v4); its 2018 reply explicitly leaves that premise unproved beyond perturbation theory. Meneses et al. [1802.02319v5](https://arxiv.org/html/1802.02319v5), §2.3 and Appendix C, use operator matching for a numerical probe. The present calculation concerns one concrete uniformity requirement for such matching, without choosing a side in the broader debate.

Pinned inherited sources, read at `ad44e35149b82033b1705c47aabe30227b469c73` of `TheorySwampland/ising-model`:

* `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/virial-source-audit.md`, fully read; its quotient, quartic witness, kinematic mixing example, and contraction criterion are prior work.
* `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch22-finite-star-os-bridge.md`, §§3–7 read; in particular (OS39)–(OS40) are the prior closure obligations.
* `navigation/topic/ward.md`, entries `u333-fq-separated-polar-contraction-criterion`, `u333-fq-signed-polar-channel-decay-gap`, and `u336-os-virial-closure-condition` route those inputs.

No independent re-review of those results is claimed. We use no CFT unitarity bound or pre-assumed conformal symmetry.

## 2. Positive-transfer setting

Let \(\mathcal H\) be a Hilbert space, \(0\leq T\leq I\) a self-adjoint positive contraction, and \(q\in\mathcal H\). Its spectral measure is

\[
\mu(B)=\langle q,\mathbf1_B(T)q\rangle,
\qquad
Q(R)=\langle q,T^Rq\rangle=\int_0^1\lambda^R\,d\mu(\lambda).
\tag{F1}
\]

In a lattice OS application, a polynomial \(P(T)q\) is a finite signed sum of forward translates of the same source. If \(P\) has degree \(N\), its extra lattice support extent is at most \(N\). At macroscopic separation \(aR\asymp1\), the support still shrinks when \(N=o(R)\). This assertion presupposes that \(q\) is represented by a fixed local positive-half source; the abstract spectral argument itself does not need a lattice realization.

Its filtered channel is exactly

\[
Q_P(R)=\langle P(T)q,T^RP(T)q\rangle
=\int_0^1\lambda^R|P(\lambda)|^2\,d\mu(\lambda).
\tag{F2}
\]

We assume the following two-sided endpoint mass bound for some \(\alpha>0\), \(x_0>0\), and fixed positive constants:

\[
c_0x^\alpha\leq
\mu([1-x,1])\leq C_0x^\alpha,
\qquad 0<x\leq x_0.
\tag{F3}
\]

This is an explicit additional spectral premise. It has **not** been proved for an actual Ising virial source here. In particular, (F3) excludes an atom at \(\lambda=1\). A simple exact model is

\[
d\mu_\alpha(\lambda)=\alpha(1-\lambda)^{\alpha-1}\,d\lambda,
\qquad 0\leq\lambda\leq1.
\tag{F4}
\]

It defines a positive transfer channel by taking \(\mathcal H=L^2(\mu_\alpha)\), \(T\) multiplication by \(\lambda\), and \(q=1\). Its moments obey

\[
Q(R)=\alpha\int_0^1(1-x)^Rx^{\alpha-1}\,dx
\sim\Gamma(\alpha+1)R^{-\alpha}.
\tag{F5}
\]

Indeed substitute \(u=Rx\), use \((1-u/R)^R\leq e^{-u}\) on \([0,R]\), and apply dominated convergence. Thus the unfiltered dyadic ratio tends to \(2^{-\alpha}\); for \(\alpha>4\) it lies below the proposed dimension-two threshold.

## 3. Explicit short-support endpoint filters

Let \(T_j^{\rm Ch}\) denote the Chebyshev polynomial determined by \(T_j^{\rm Ch}(\cos\theta)=\cos(j\theta)\). Define the degree-\(n\) polynomial

\[
F_n(\lambda)
=1+2\sum_{j=1}^{n}\left(1-\frac{j}{n+1}\right)T_j^{\rm Ch}(\lambda)
=\frac1{n+1}
\left[\frac{\sin((n+1)\theta/2)}{\sin(\theta/2)}\right]^2,
\quad \lambda=\cos\theta.
\tag{F6}
\]

The last identity is the finite geometric-series identity for the squared modulus of \(\sum_{j=0}^ne^{ij\theta}\); no asymptotic theorem is used. For \(\lambda\in[0,1]\), put \(x=1-\lambda\). It gives

\[
0\leq F_n(\lambda)\leq
\min\left(n+1,\frac{2}{(n+1)x}\right).
\tag{F7}
\]

There are absolute \(c_1,c_2>0\) such that

\[
F_n(\lambda)\geq c_1(n+1)
\quad\text{if}\quad 0\leq x\leq c_2(n+1)^{-2}.
\tag{F8}
\]

For example, restrict \((n+1)\theta/2\) to a sufficiently small fixed subinterval of \([0,\pi/2]\), use \(\sin u\geq2u/\pi\), and \(\sin(\theta/2)\leq\theta/2\).

Fix an integer \(m\) with \(2m>\alpha+1\), and let

\[
P_n=F_n^m,
\qquad
Z_n=\int P_n(\lambda)^2\,d\mu(\lambda),
\qquad
q_n=Z_n^{-1/2}P_n(T)q.
\tag{F9}
\]

### Proposition F1: concentration, coefficient cost, and support

Under (F3),

\[
c n^{2m-2\alpha}\leq Z_n\leq C n^{2m-2\alpha},
\qquad
\frac1{Z_n}\int (1-\lambda)P_n(\lambda)^2\,d\mu(\lambda)
\leq Cn^{-2}.
\tag{F10}
\]

More explicitly, the probability measure
\(d\nu_n=Z_n^{-1}P_n^2d\mu\) satisfies

\[
\nu_n\{1-\lambda>L/n^2\}\leq C L^{\alpha-2m}
\quad (1\leq L\leq x_0n^2),
\tag{F11}
\]

after adjusting constants for the fixed endpoint cutoff. The filtered source has degree \(mn\). Its normalized polynomial coefficient \(\ell^1\) norm is at least

\[
c\,2^{mn}n^{\alpha-2m}.
\tag{F12}
\]

**Proof.** The lower bound in (F10) follows by combining (F8) with the lower mass bound on \(x\leq c_2(n+1)^{-2}\). For the upper bound split into \(x\leq n^{-2}\), dyadic shells
\(2^k n^{-2}<x\leq2^{k+1}n^{-2}\leq x_0\), and the remaining region. On the first region, (F7) and (F3) give \(Cn^{2m-2\alpha}\). On shell \(k\), the same bounds give

\[
\int_{\text{shell }k}P_n^2d\mu
\leq C n^{2m-2\alpha}2^{k(\alpha-2m)}.
\]

The geometric sum converges since \(2m>\alpha\). Outside the fixed endpoint neighborhood, (F7) gives a contribution \(O(n^{-2m})\), no larger than the stated bound. Inserting an additional factor \(x\) gives the shell exponent \(\alpha+1-2m<0\), proving the first-moment bound. Summing only shells beyond \(L/n^2\) proves (F11), including the exterior remainder by changing its constant.

For (F12), the leading coefficient of \(F_n\) is \(2^n/(n+1)\), because the leading coefficient of \(T_n^{\rm Ch}\) is \(2^{n-1}\). Thus the leading coefficient of \(P_n/\sqrt{Z_n}\) has magnitude at least \(c2^{mn}n^{\alpha-2m}\), using the upper bound on \(Z_n\). It is bounded by the full coefficient \(\ell^1\) norm. The degree is exactly \(mn\). ∎

### Proposition F2: shrinking support does not preserve contraction

Let \(R\to\infty\) through integers and choose

\[
n(R)=\lfloor R^q\rfloor,
\qquad \frac12<q<1.
\tag{F13}
\]

Then

\[
\langle q_{n(R)},T^Rq_{n(R)}\rangle\longrightarrow1,
\qquad
\frac{\langle q_{n(R)},T^{2R}q_{n(R)}\rangle}
{\langle q_{n(R)},T^Rq_{n(R)}\rangle}
\longrightarrow1.
\tag{F14}
\]

At mesh \(a=R^{-1}\), the added physical support extent is
\(ma n(R)=O(R^{q-1})\to0\).

**Proof.** For \(\lambda\in[0,1]\), Bernoulli's inequality yields
\(0\leq1-\lambda^R\leq R(1-\lambda)\). Equation (F10) gives

\[
1-C R/n^2
\leq\langle q_n,T^Rq_n\rangle\leq1.
\]

Here \(R/n(R)^2\to0\), and the same estimate applies with \(2R\). This proves both limits. The support statement follows from the polynomial degree. ∎

Consequently a uniform claim over *all* signed translate filters with merely shrinking physical support and bounded OS norm is false already in the elementary channel (F4), even if its unfiltered exponent satisfies \(\alpha>4\). The construction uses exponentially large coefficients. It shows that these two weak admissibility conditions do not rule out operators concentrating increasingly close to transfer eigenvalue one.

This counterexample does **not** establish a dimension-two Ising virial field. In fact its normalized continuum separated channel is constant rather than \(r^{-4}\). It disproves the proposed blanket certification of all such probes, not the inherited criterion for a specified family already having a dimension-two scaling channel. It does not assert full cubic covariance of the one-direction filtered source; finite normal-translate source spaces are the class addressed here.

## 4. A coefficient condition that restores the original channel

The counterexample suggests a simple explicit replacement for unrestricted coefficient growth.

Let

\[
A_R(\lambda)=\sum_{j=0}^{N_R}c_{j,R}\lambda^j,
\qquad
s_R=A_R(1)\ne0,
\qquad
M_{1,R}=\sum_{j=0}^{N_R}j|c_{j,R}|.
\tag{F15}
\]

The mean-value estimate for powers gives the exact inequality

\[
|A_R(\lambda)-s_R|\leq M_{1,R}(1-\lambda).
\tag{F16}
\]

Write \(I_j(L)=\int\lambda^L(1-\lambda)^j\,d\mu\). It follows without a scaling assumption that

\[
\left|\frac{Q_{A_R}(L)}{s_R^2 Q(L)}-1\right|
\leq
2\frac{M_{1,R}}{|s_R|}\frac{I_1(L)}{Q(L)}
+\frac{M_{1,R}^2}{s_R^2}\frac{I_2(L)}{Q(L)}.
\tag{F17}
\]

### Proposition F3: stability under tame signed filters

Suppose (F3) holds and \(Q(2R)/Q(R)\to\kappa_0\). If

\[
\eta_R:=\frac{M_{1,R}}{|s_R|R}\longrightarrow0,
\tag{F18}
\]

then

\[
\frac{Q_{A_R}(2R)}{Q_{A_R}(R)}\longrightarrow\kappa_0.
\tag{F19}
\]

In particular the strict \(1/16\) contraction is retained if \(\kappa_0<1/16\).

**Proof.** Endpoint lower mass on \(x\leq R^{-1}\) gives \(Q(R)\geq cR^{-\alpha}\). Endpoint upper mass, \((1-x)^R\leq e^{-Rx}\), and a split into intervals \(k/R\leq x<(k+1)/R\) give \(I_j(R)\leq CR^{-\alpha-j}\), for \(j=0,1,2\); the region \(x\geq x_0\) is exponentially small. Hence

\[
I_j(L)/Q(L)\leq C_jL^{-j},\qquad L\geq1.
\]

Applying (F17) with \(L=R,2R\) proves
\(Q_{A_R}(L)=s_R^2Q(L)(1+O(\eta_R+\eta_R^2))\). The scalar \(s_R^2\) cancels in the ratio. ∎

The simpler sufficient condition

\[
\frac{N_R\sum_j|c_{j,R}|}{R|\sum_jc_{j,R}|}\to0
\tag{F20}
\]

follows from \(M_{1,R}\leq N_R\sum_j|c_j|\). For nonnegative coefficients, it reduces to \(N_R=o(R)\). For signed coefficients, the ratio between absolute mass and net mass is an essential part of the budget. In physical notation (F18) is \(aM_{1,a}/|s_a|\to0\) at fixed macroscopic separation.

For a finite-scale quantitative version, let the right side of (F17) be at most \(e<1\) at both \(R\) and \(2R\). Then

\[
\frac{Q_{A_R}(2R)}{Q_{A_R}(R)}
\leq\frac{1+e}{1-e}\frac{Q(2R)}{Q(R)}.
\tag{F21}
\]

Thus if the original certified ratio is at most \(\kappa_0<1/16\), the strict gap survives whenever

\[
e<\frac{1-16\kappa_0}{1+16\kappa_0}.
\tag{F22}
\]

In the explicit model (F4), the needed moment ratios are exact:

\[
\frac{I_1(L)}{Q(L)}=\frac{\alpha}{L+\alpha+1},
\qquad
\frac{I_2(L)}{Q(L)}
=\frac{\alpha(\alpha+1)}{(L+\alpha+1)(L+\alpha+2)}.
\tag{F23}
\]

Consequently (F17) is a directly computable certificate, with no fit to an asymptotic exponent.

### Exact derivative filters

If \(P_R(\lambda)=(1-\lambda)^kA_R(\lambda)\), with fixed integer \(k\geq0\), apply the same argument to \(d\mu_k=(1-\lambda)^{2k}d\mu\). In the model (F4), its exponent is \(\alpha+2k\). Under (F18) for \(A_R\),

\[
\frac{Q_{P_R}(2R)}{Q_{P_R}(R)}
\longrightarrow2^{-(\alpha+2k)}.
\tag{F24}
\]

This preserves the derivative order rather than accidentally dividing by a zero net coefficient. In an application where (F3) alone is known, it gives the corresponding stability statement for the actual \(\mu_k\) channel; a limiting ratio for that channel is still needed.

### A finite matrix certificate without an endpoint premise

The stability calculation can also be implemented directly with finitely many measured or certified positive-transfer Gram matrices. This version does not assume (F3) or a power law.

Let \(q_1,\ldots,q_d\in\mathcal H\), and define the positive semidefinite matrices

\[
(M_L)_{ik}=\langle q_i,T^Lq_k\rangle.
\tag{F25}
\]

For finitely supported real coefficient vectors \(c_j\in\mathbb R^d\), put

\[
W=\sum_{j\geq0}T^j(c_j\cdot q),
\qquad s=\sum_jc_j,
\qquad S=s\cdot q.
\tag{F26}
\]

When \(s^{\mathsf T}M_Ls>0\), define

\[
\varepsilon_L=
\frac{4}{eL}
\frac{\sum_jj\sqrt{c_j^{\mathsf T}M_{L/2}c_j}}
{\sqrt{s^{\mathsf T}M_Ls}}.
\tag{F27}
\]

Use even integer \(L\) if only integer-distance Gram matrices are available.

**Proposition F4 (finite Gram extension).** One has

\[
(1-\varepsilon_L)_+^2s^{\mathsf T}M_Ls
\leq\langle W,T^LW\rangle
\leq(1+\varepsilon_L)^2s^{\mathsf T}M_Ls.
\tag{F28}
\]

If \(M_{2R}\preceq\kappa_0M_R\), \(\kappa_0<1/16\), and

\[
\max(\varepsilon_R,\varepsilon_{2R})
<\frac{1-4\sqrt{\kappa_0}}{1+4\sqrt{\kappa_0}},
\tag{F29}
\]

then the filtered source satisfies the strict dyadic contraction
\(\langle W,T^{2R}W\rangle<\frac1{16}\langle W,T^RW\rangle\).
The displayed relative certificate assumes both base forms in its denominators are nonzero. A zero-base-form case must instead be estimated directly using (F30).

**Proof.** The elementary estimates \(1-\lambda^j\leq j(1-\lambda)\) and

\[
\lambda^{L/2}(1-\lambda)^2
\leq\max_{x\geq0}e^{-Lx/2}x^2
=\left(\frac4{eL}\right)^2
\]

give, by spectral calculus,

\[
\|T^{L/2}(T^j-I)(c_j\cdot q)\|
\leq\frac{4j}{eL}\sqrt{c_j^{\mathsf T}M_{L/2}c_j}.
\tag{F30}
\]

Sum (F30), then apply the two triangle inequalities to
\(T^{L/2}W=T^{L/2}S+T^{L/2}(W-S)\). This proves (F28). If both relevant base forms are nonzero, (F28) and the assumed matrix contraction yield

\[
\frac{\langle W,T^{2R}W\rangle}{\langle W,T^RW\rangle}
\leq\kappa_0
\left(\frac{1+\varepsilon_{2R}}{1-\varepsilon_R}\right)^2.
\]

Condition (F29) makes this strictly smaller than \(1/16\). For a zero \(2R\) base form, \(T^RS=0\); this alone does **not** imply \(T^RW=0\) when the \(c_j\) are different basis directions. Such a zero-denominator case therefore requires the direct unnormalized estimate from (F30), and is excluded from the displayed relative certificate. ∎

The construction uses \(M_{R/2},M_R,M_{2R}\), the exact filter coefficients, and one matrix inequality. It makes no diagonalization or nonzero-overlap assumption for individual basis vectors. It explicitly excludes net-source cancellations that make its denominator vanish. The base matrix contraction remains an unproved Ising dynamical input; this proposition only controls its stability under the displayed translated mixtures.

## 5. Consequence for the next research step

A growing finite matrix of probe correlations may certify contraction on a chosen source space, but that space must carry quantitative admissibility conditions. Physical support shrinking and unit reflected norm are insufficient. One-direction signed translate filters already supply a counterexample. A useful next contract with an observable-RG construction is a bound of the form (F18), or a multichannel counterpart controlling the change of its spectral response, together with the actual same-norm approximation requirement.

This does not solve the main spectral estimate. It makes two obligations distinct:

1. A genuine dynamical contraction for a specified source or controlled operator sector.
2. Stability of that contraction under the mixing and coefficient growth generated by the construction.

The inherited star theorem addresses a specific controlled sector; the filtered example shows why extending it to arbitrary growing local families needs a quantitative condition. Actual current construction, stress Ward contact terms, exclusion of a non-improvable virial current, and all-mesh Ising scaling convergence remain open.

## 6. Verification scope

The proofs use the spectral theorem, a finite trigonometric identity, elementary dyadic estimates, and finite polynomial algebra. No simulation, fit, or repeated inherited-result audit was performed. No actual Ising spectral tail is asserted. The new proved content is the explicit obstruction (F10)–(F14), its coefficient-controlled repair (F17)–(F24), and the endpoint-free finite-matrix extension (F25)–(F30). These are author-level derivations, not independent review certificates.


## Pinned source links

- [Prior hard-spin quotient and separated-channel contraction criterion](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/virial-source-audit.md).
- [Prior finite-star OS transfer and same-norm closure obligations](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch22-finite-star-os-bridge.md).
- [DTW 2016 matching premise, Eq. (24)](https://arxiv.org/html/1501.01776v4).
- [DTW 2018 response](https://arxiv.org/abs/1802.07157).
- [Meneses et al. structural test](https://arxiv.org/abs/1802.02319).
