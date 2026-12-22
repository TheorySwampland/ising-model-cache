# Quadratic residual accuracy for the actual continuous observation channel

Date: 2026-10-27 (America/Los_Angeles). Phase 2, session 1. Author derivation; independent review is pending. The root AGENTS.md and the complete unit ENTRY.md were reread. This continuation studies an explicitly smoothed macroscopic observation of the original critical model. It does not seek to reconstruct the complete microscopic posterior. No numerical search or independent audit is used.

## 1. Outcome

Conditional centering improves the accuracy of a continuous observation channel by a full residual power. Let \(X\) be an original centered source, let \(Q\) be an actual retained record, and put
\[
 P=E[X\mid Q],\qquad r=X-P.
 \tag{TC1}
\]
Suppose only the **unconditional** bounds
\[
 Ee^{sX}\le e^{s^2/2},\qquad
 Ee^{sr}\le e^{\epsilon^2s^2/2},\qquad 0\le\epsilon\le1
 \tag{TC2}
\]
hold. There is no uniform sub-Gaussian assumption on a conditional fiber of \(Q\).

For the original source experiment
\[
 d\mu_\theta=Z_\theta^{-1}e^{\theta X}d\mu,\qquad |\theta|\le T,
 \tag{TC3}
\]
consider the actual observation \(Y=X+\tau Z\), where \(\tau>0\) and \(Z\) is an independent standard normal variable. The same, parameter-independent decoder
\[
 K(q,dy)=N(P(q),\tau^2)(dy)
 \tag{TC4}
\]
works for every \(\theta\). It is applied to the **exact original** marginal \(\mu_\theta^Q\); this marginal is not replaced by a law obtained by tilting \(P\).

Write \(\nu_\theta=\mathcal L_{\mu_\theta}(Q,Y)\) and
\(\bar\nu_\theta=\mu_\theta^Q K\). For \(\tau^2\ge8\epsilon^2\),
\[
 \boxed{\quad
 \chi^2(\nu_\theta\Vert\bar\nu_\theta)
 \le
 81T^2e^{9T^2}\frac{\epsilon^4}{\tau^2}
 +32\sqrt2\,e^{T^2}\frac{\epsilon^4}{\tau^4}.
 \quad}
 \tag{TC5}
\]
Consequently, for fixed \(T\) and \(8\epsilon^2\le\tau^2\le1\),
\[
 D(\nu_\theta\Vert\bar\nu_\theta)
       =O_T(\epsilon^4/\tau^4),\qquad
 \|\nu_\theta-\bar\nu_\theta\|_{\rm TV}
       +\mathsf H(\nu_\theta,\bar\nu_\theta)
       =O_T(\epsilon^2/\tau^2).
 \tag{TC6}
\]
Here total variation is one half of the \(L^1\) distance, and
\(\mathsf H^2(\alpha,\beta)=\int(\sqrt{d\alpha}-\sqrt{d\beta})^2\).
Dropping \(Y\) is exact, so (TC6) also bounds the Le Cam distance between the experiment observing \(Q\) and the experiment observing \((Q,Y)\). The result concerns the actual continuous target channel after the unobserved fine spins have been integrated out.

This pays a relative original-model statement. For a fixed nonzero nonnegative smooth compact profile, or a fixed Poisson profile
\[
 f(u)=(1+|u|^2)^{-s},\qquad 2<s<5/2,
\]
let
\[
 M_{R,c}=\sum_{x\in\mathbb Z^3}f((x-c)/R)\sigma_x,\qquad
 v_{R,c}=E M_{R,c}^2,\qquad
 X_{R,c}=M_{R,c}/\sqrt{v_{R,c}},
 \tag{TC7}
\]
under the prescribed zero-field critical free nearest-neighbor state on
\(\mathbb Z^3\). Retain the actual separator record with block side
\(m\asymp R^{1/2}\), including every separator spin and the full-cell block sums, and set
\(P_{R,c}=E[X_{R,c}\mid Q_m]\). Previously proved flow and variance estimates give
\(\epsilon_R^2=O(R^{-4/3})\).

The explicit noise variance
\[
 \tau_R^2=R^{-7/12}\log(2+R)
 \tag{TC8}
\]
tends to zero and yields, uniformly in real centers \(c\) and bounded \(\theta\),
\[
 \boxed{
 \begin{aligned}
 \chi^2(\nu_{\theta,R,c}\Vert\bar\nu_{\theta,R,c}),
 \ D(\nu_{\theta,R,c}\Vert\bar\nu_{\theta,R,c})
   &=O_T\!\left(\frac{R^{-3/2}}{\log^2(2+R)}\right),\\
 \|\nu_{\theta,R,c}-\bar\nu_{\theta,R,c}\|_{\rm TV}
   +\mathsf H(\nu_{\theta,R,c},\bar\nu_{\theta,R,c})
   &=O_T\!\left(\frac{R^{-3/4}}{\log(2+R)}\right).
 \end{aligned}}
 \tag{TC9}
\]
The existing Binder growth input
\[
 \inf_c R^{3/4}\log(2+R)B_{R,c}\longrightarrow\infty,
 \qquad B_{R,c}=-\kappa_4(X_{R,c}),
 \tag{TC10}
\]
makes the last error \(o(B_{R,c})\), uniformly in \(c\).

There is also a relative conclusion for a law-level Gaussian diagnostic.
Let \(d_{R,c}\) be the Hellinger distance of \(X_{R,c}+\tau_R Z\) from its matching centered Gaussian, and let \(\bar d_{R,c}\) be the corresponding distance for \(P_{R,c}+\tau_R Z\), using the latter's own exact variance. Then
\[
 \boxed{\qquad
 \sup_c\left|\frac{\bar d_{R,c}}{d_{R,c}}-1\right|
 \longrightarrow0.
 \qquad}
 \tag{TC11}
\]
The comparison keeps the true nonlinear predictor and the whole separator contribution. It does not use a pair-model replacement, a positive linear proxy, or a conditional GHS assertion.

The Binder quantity in (TC10) can still tend to zero. Thus (TC11) is relative retention of the actual non-Gaussian observation defect; it is not a positive limiting non-Gaussian floor or a construction of the required pure-power conformal field.

## 2. Adopted sources and the increment

The following manuscripts are used as existing inputs.

1. The session-2 manuscript [separator-response.md](https://github.com/TheorySwampland/ising-model-cache/blob/e6ef4ca8908ab62ccd4ea3d8b1d43c5f9724740e/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/separator-response.md), at commit e6ef4ca8908ab62ccd4ea3d8b1d43c5f9724740e, was read in full. Its fetched blob is exactly ee8cdaa4afb0c43a4e89023df40ad1b1b64347fc. In particular, (SR14)--(SR16) already prove quantitative reconstruction of the source-tilted full-spin experiment from retained records; (SR20)--(SR23) prove the exact Fisher loss and its bound; and (SR30)--(SR31) give the noisy-probe conditional-information identity and an inverse-noise energy budget. Quantitative approximate sufficiency itself is therefore not new here.
2. The same-unit [normalization-05.md](https://github.com/TheorySwampland/ising-model-cache/blob/e6ef4ca8908ab62ccd4ea3d8b1d43c5f9724740e/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/normalization-05.md), §§7--9.1, especially (T39), (T43)--(T46), and (T55)--(T57), supplies the unconditional residual proxy for the true conditional predictor, the variance lower bound, and compatibility with the exact separator record. The relevant sections were read in full. Its nonlinear-predictor full-Mellin transfer and finite-window quadratic error are not reclassified as new results here.
3. The same-unit [normalization-06.md](https://github.com/TheorySwampland/ising-model-cache/blob/e6ef4ca8908ab62ccd4ea3d8b1d43c5f9724740e/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/normalization-06.md), §10, was read in full. Its (NG13) is the profile-uniform original Binder estimate (TC10). The Gaussian Binder growth underlying that result is inherited from Phase 1 at frozen ad44e35149b82033b1705c47aabe30227b469c73, as documented there; this manuscript does not claim it as a new lower bound.
4. The exact local separator posterior and predictor are the existing session-2 results in [separator-flow.md](https://github.com/TheorySwampland/ising-model-cache/blob/9935bd98d1aa26489af94be5e428729115ac0a9b/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/separator-flow.md), (SF8)--(SF14), adopted through normalization-05 §9.1. That fixed session-2 manuscript was read in full in the earlier batch. The present decoder evaluates this actual predictor; it does not posit a new effective Hamiltonian.

The increment is the **quadratic residual accuracy in total variation and Hellinger distance for the continuous target experiment**, with a parameter-independent decoder and the unchanged source-dependent retained marginal. The proof works by integrating the fine source residual out before estimating the observation law. A Hermite expansion then removes its conditionally centered first-order term. Combining that estimate with (TC10) gives the relative law-level conclusion (TC11).

This distinction matters. Convexity applied before integrating the residual out gives only the familiar quadratic-residual KL bound, whose Pinsker consequence is linear in the residual standard deviation. The improvement proved here is a fourth-power residual bound for the output \(\chi^2\) and KL, hence a second-power bound for output total variation.

## 3. An exact Gaussian-mixture identity

We first prove the result in an abstract probability space carrying a bounded centered real \(X\) and a standard Borel record \(Q\). Boundedness is allowed to depend on the mesh and is used only to justify the elementary Gaussian integrals and series. Every source in (TC7) is bounded at each fixed \(R\), including the absolutely summable Poisson sources. All estimates below depend on (TC2), not on this mesh-dependent bound. If \(\epsilon=0\), then \(r=0\) almost surely and the channel comparison is exact; the proof below may therefore assume \(\epsilon>0\).

Let \(P,r,\mu_\theta\) be as in (TC1)--(TC3). Conditional on \(Q=q\), the actual output likelihood relative to \(N(P(q),\tau^2)\) is
\[
 L_{\theta,q}(z)
 =E_\theta\!\left[
   \exp\!\left\{\frac{zr}{\tau^2}-\frac{r^2}{2\tau^2}\right\}
   \,\middle|\,Q=q\right],
 \qquad z=y-P(q).
 \tag{TC12}
\]
This is an exact normalized likelihood, not an unnormalized source numerator.
For two conditionally independent residual copies \(r,r'\), Gaussian integration gives
\[
 \begin{aligned}
 \int L_{\theta,q}(z)^2\,N(0,\tau^2)(dz)
 &=E_{\theta,q}^{\otimes2}
      \exp\!\left\{\frac{rr'}{\tau^2}\right\},\\
 \chi^2\!\left(\mathcal L_\theta(Y\mid Q=q)
                    \,\Vert\,N(P(q),\tau^2)\right)
 &=\sum_{k\ge1}
      \frac{\bigl(E_\theta[r^k\mid Q=q]\bigr)^2}
           {k!\tau^{2k}}.
 \end{aligned}
 \tag{TC13}
\]
The bounded residual permits expansion and integration term by term. The resulting terms are nonnegative.

The two joint laws have exactly the same \(Q\) marginal. Therefore
\[
 \boxed{\quad
 \chi^2(\nu_\theta\Vert\bar\nu_\theta)
 =\sum_{k\ge1}\frac{
 E_\theta\bigl(E_\theta[r^k\mid Q]\bigr)^2}
 {k!\tau^{2k}}.
 \quad}
 \tag{TC14}
\]
This identity retains the full actual source-dependent record distribution.
There is no substitution of a reference field or an independent collection of output coordinates.

At zero source, \(E[r\mid Q]=0\), so the \(k=1\) term vanishes identically. The unconditional sub-Gaussian residual bound implies
\[
 \mu(|r|>u)\le2e^{-u^2/(2\epsilon^2)},\qquad
 E|r|^{2k}\le2(2\epsilon^2)^k k!.
 \tag{TC15}
\]
For example, the moment estimate follows by integrating
\(2k\int_0^\infty u^{2k-1}\mu(|r|>u)\,du\).
Conditional Jensen, followed by (TC15), yields
\[
 E\bigl(E[r^k\mid Q]\bigr)^2
 \le E r^{2k}\le2(2\epsilon^2)^k k!.
 \tag{TC16}
\]
With \(\eta=2\epsilon^2/\tau^2<1\), this proves the sharper zero-source estimate
\[
 \boxed{
 \chi^2(\nu_0\Vert\bar\nu_0)
 \le\frac{2\eta^2}{1-\eta}.
 }
 \tag{TC17}
\]
In particular, for \(\tau^2\ge4\epsilon^2\),
\[
 \chi^2(\nu_0\Vert\bar\nu_0)
 \le16\epsilon^4/\tau^4,\quad
 \mathsf H(\nu_0,\bar\nu_0)\le4\epsilon^2/\tau^2,\quad
 \|\nu_0-\bar\nu_0\|_{\rm TV}\le2\epsilon^2/\tau^2.
 \tag{TC18}
\]
All these bounds descend to the marginal output laws by data processing.

The argument never bounds a conditional moment by a uniform fiber proxy. The averaging in (TC16) is essential: an individual constrained Ising fiber may have neither GHS nor the needed centered moment bounds.

## 4. The source tilt and its actual conditional denominator

Conditional centering holds under \(\mu\), not under \(\mu_\theta\). To keep one decoder for the entire source experiment, its tilted conditional-mean error must be paid.

Define the \(Q\)-measurable variables
\[
 A_Q=E[e^{\theta r}\mid Q],\qquad
 N_Q=E[r e^{\theta r}\mid Q].
 \tag{TC19}
\]
Since \(E[r\mid Q]=0\), conditional Jensen gives \(A_Q\ge1\). The exact source-dependent marginal and conditional mean are
\[
 \frac{d\mu_\theta^Q}{d\mu^Q}
   =\frac{e^{\theta P}A_Q}{Z_\theta},
 \qquad
 E_\theta[r\mid Q]=\frac{N_Q}{A_Q}.
 \tag{TC20}
\]
Also \(Z_\theta\ge1\), because \(EX=0\). Hence the \(k=1\) numerator in (TC14) is exactly
\[
 E_\theta\bigl(E_\theta[r\mid Q]\bigr)^2
  =Z_\theta^{-1}
      E\left[e^{\theta P}\frac{N_Q^2}{A_Q}\right].
 \tag{TC21}
\]
Thus the actual conditional partition denominator has not been omitted.

Using centering again,
\[
 N_Q=E[r(e^{\theta r}-1)\mid Q],\qquad
 |N_Q|\le|\theta|E[r^2e^{|\theta||r|}\mid Q].
 \tag{TC22}
\]
Conditional Cauchy--Schwarz, \(A_Q\ge1\), and \(Z_\theta\ge1\) imply
\[
 E_\theta\bigl(E_\theta[r\mid Q]\bigr)^2
 \le\theta^2 E[e^{\theta P}r^4e^{2|\theta||r|}].
 \tag{TC23}
\]
The predictor \(P\) is unconditionally sub-Gaussian with proxy one by conditional Jensen. Applying Cauchy--Schwarz twice to the last expectation gives
\[
 \begin{aligned}
 E[e^{\theta P}r^4e^{2|\theta||r|}]
 &\le (Ee^{2\theta P})^{1/2}
       (Er^{16})^{1/4}
       (Ee^{8|\theta||r|})^{1/4}\\
 &\le e^{\theta^2}
      \bigl[2(2\epsilon^2)^8\,8!\bigr]^{1/4}
      \bigl[2e^{32\theta^2\epsilon^2}\bigr]^{1/4}\\
 &\le81e^{9T^2}\epsilon^4.
 \end{aligned}
 \tag{TC24}
\]
Here \(\epsilon\le1\), \(|\theta|\le T\), and
\((1024\cdot8!)^{1/4}<81\). This proves
\[
 E_\theta\bigl(E_\theta[r\mid Q]\bigr)^2
 \le81T^2e^{9T^2}\epsilon^4.
 \tag{TC25}
\]

For the terms \(k\ge2\), conditional Jensen and an unconditional change of measure suffice:
\[
 \begin{aligned}
 E_\theta\bigl(E_\theta[r^k\mid Q]\bigr)^2
 &\le E_\theta r^{2k}\\
 &\le (Ee^{2\theta X})^{1/2}(Er^{4k})^{1/2}\\
 &\le \sqrt2\,e^{T^2}
      (2\epsilon^2)^k\sqrt{(2k)!}.
 \end{aligned}
 \tag{TC26}
\]
The factor \(Z_\theta^{-1}\le1\) has been used in the second line. Since
\[
 \frac{\sqrt{(2k)!}}{k!}
   =\sqrt{\binom{2k}{k}}\le2^k,
\]
the sum in (TC14) over \(k\ge2\) is at most
\[
 \sqrt2\,e^{T^2}\sum_{k\ge2}
        \left(\frac{4\epsilon^2}{\tau^2}\right)^k
 \le32\sqrt2\,e^{T^2}\frac{\epsilon^4}{\tau^4}
 \quad\text{if }\tau^2\ge8\epsilon^2.
 \tag{TC27}
\]
Combining (TC25) and (TC27) proves (TC5). The inequalities
\[
 D(\nu\Vert\bar\nu)
 \le\log(1+\chi^2(\nu\Vert\bar\nu))
 \le\chi^2(\nu\Vert\bar\nu),\qquad
 \mathsf H^2(\nu,\bar\nu)\le\chi^2(\nu\Vert\bar\nu),
\]
and
\(\|\nu-\bar\nu\|_{\rm TV}\le\tfrac12\sqrt{\chi^2(\nu\Vert\bar\nu)}\)
give (TC6).

This proof does not use a conditional positive-field comparison. The entire source-tilted first-moment cost is (TC21)--(TC25); the higher moments are averaged under the exact \(\mu_\theta\) and paid by unconditional bounds.

## 5. Statistical experiment and decision interpretation

For fixed \(X,Q,T,\tau\), define
\[
 \mathcal E_Q=\{\mu_\theta^Q:|\theta|\le T\},\qquad
 \mathcal E_{Q,Y}=\{\nu_\theta:|\theta|\le T\}.
 \tag{TC28}
\]
A Markov kernel from \(Q\) to \((Q,Y)\) keeps the observed record and draws
\(Y\sim N(P(Q),\tau^2)\). The kernel depends on the known zero-source model and on the design parameters, but not on the unknown \(\theta\). It yields \(\bar\nu_\theta\). Projection from \((Q,Y)\) to \(Q\) gives the reverse experiment exactly. With the deficiency convention
\[
 \delta(\mathcal E,\mathcal F)
   =\inf_K\sup_\theta\|K P_\theta-Q_\theta\|_{\rm TV},
\]
we therefore have
\[
 \delta(\mathcal E_{Q,Y},\mathcal E_Q)=0,\qquad
 \Delta(\mathcal E_Q,\mathcal E_{Q,Y})
 \le\sup_{|\theta|\le T}\|\nu_\theta-\bar\nu_\theta\|_{\rm TV}.
 \tag{TC29}
\]
Every decision rule based on \((Q,Y)\), with loss in \([0,1]\), can be simulated from \(Q\) with its risk changed by no more than the right side. This is a concrete approximation of the target source experiment, not just a Fisher-information comparison at \(\theta=0\).

Dropping \(Q\) also gives a simulation of the \(Y\)-only experiment from \(Q\) with the same error. No converse reconstruction of \(Q\) from \(Y\) is asserted. In the translated-profile application, the center \(c\) is a known design parameter: the constants are uniform in \(c\), but the decoder is allowed to evaluate the corresponding known function \(P_{R,c}(Q)\). This does not assert a single parameter-free decoder for an experiment in which an arbitrary center is itself an unknown source parameter.

### The residual order is attained in an actual finite Ising example

Let \(\sigma\) be one zero-field Ising spin, let \(X=\epsilon\sigma\), and let \(Q\) be trivial. Then \(P=0\), the residual proxy is exactly \(\epsilon^2\), and at zero source
\[
 \chi^2\!\left(
    \tfrac12N(\epsilon,\tau^2)+\tfrac12N(-\epsilon,\tau^2)
       \,\Vert\,N(0,\tau^2)\right)
  =\cosh(\epsilon^2/\tau^2)-1
  =\frac{\epsilon^4}{2\tau^4}
     +O(\epsilon^8/\tau^8).
 \tag{TC30}
\]
This is the exact \(rr'\) calculation in (TC13). Thus fourth-power residual accuracy for \(\chi^2\) is the natural generic order for this conditional-mean decoder. More cancellation would require further matching or structure. This finite example is a calibration of the abstract channel estimate, not evidence about the critical cubic scaling limit.

## 6. Relative retention of the Gaussian Hellinger defect

Now assume, in addition to (TC2), that \(EX^2=1\), and write
\[
 B=-\kappa_4(X)>0,\qquad
 U=X+\tau Z,\qquad S=1+\tau^2,\qquad0<\tau^2\le1.
 \tag{TC31}
\]
Then \(U\) has variance \(S\), is sub-Gaussian with proxy \(S\), and
\(\kappa_4(U)=-B\).
For the fourth Hermite polynomial
\[
 H_4(z)=z^4-6z^2+3
\]
we have
\[
 E H_4(U/\sqrt S)=-B/S^2,\qquad
 E H_4(G/\sqrt S)=0,\quad G\sim N(0,S).
 \tag{TC32}
\]
The normalized variable \(U/\sqrt S\) is sub-Gaussian with proxy one.
The tail moment estimate used in (TC15) gives its eighth moment at most \(768\) and its fourth moment at most \(16\). Consequently
\[
 E H_4(U/\sqrt S)^2
 \le3(768+36\cdot16+9)=4059.
 \tag{TC33}
\]
For the standardized Gaussian, \(E H_4^2=24\).

For any common dominating measure, Cauchy--Schwarz applied to
\[
 \int F(\sqrt p-\sqrt q)(\sqrt p+\sqrt q)
\]
shows
\[
 |E_\alpha F-E_\beta F|
 \le\mathsf H(\alpha,\beta)
       \sqrt{2(E_\alpha F^2+E_\beta F^2)}.
 \tag{TC34}
\]
Using (TC32)--(TC33), \(2(4059+24)<8192\), and \(S\le2\), gives the conservative numerical bound
\[
 \boxed{\quad
 d:=\mathsf H(\mathcal L(U),N(0,S))\ge B/512.
 \quad}
 \tag{TC35}
\]
The witness is unbounded, but its required second moments have been explicitly paid.

The predictor satisfies the exact projection identities
\[
 EP=0,\qquad
 \delta^2:=Er^2\le\epsilon^2,\qquad
 EP^2=1-\delta^2.
 \tag{TC36}
\]
Let \(\bar U=P+\tau Z\), and compare it with its own matching Gaussian
\(N(0,S-\delta^2)\). If \(\epsilon^2\le1/2\), putting \(a=\delta^2/S\le1/2\) gives
\[
 \begin{aligned}
 D\bigl(N(0,S-\delta^2)\Vert N(0,S)\bigr)
 &=\tfrac12[-a-\log(1-a)]\\
 &\le a^2/2,
 \end{aligned}
 \tag{TC37}
\]
so the Hellinger distance of these two Gaussians is at most \(\delta^2\).

Assume also \(\tau^2\ge4\epsilon^2\). Data processing in (TC18), followed by the triangle inequality for Hellinger distance, gives
\[
 \boxed{
 \left|
  \mathsf H(\mathcal L(\bar U),N(0,S-\delta^2))
   -\mathsf H(\mathcal L(U),N(0,S))
 \right|
 \le5\epsilon^2/\tau^2.
 }
 \tag{TC38}
\]
The change in the matching Gaussian has been included. Thus
\[
 \left|\frac{
  \mathsf H(\mathcal L(\bar U),N(0,S-\delta^2))}
  {\mathsf H(\mathcal L(U),N(0,S))}-1\right|
 \le2560\,\frac{\epsilon^2}{\tau^2 B}.
 \tag{TC39}
\]
This is the finite-scale relative estimate that will be paid in the original model. The same conclusion holds for the ratio of squared Hellinger distances when its right side tends to zero.

Equivalently, each distance in (TC38) can be written as the distance of the corresponding exactly variance-normalized observation from \(N(0,1)\); Hellinger distance is invariant under a common invertible rescaling of its two arguments. The finite covariance loss \(\delta^2\) is therefore not being misidentified as a non-Gaussian effect.

## 7. Payment in the original critical cubic model

### 7.1 The actual record and the inherited unconditional proxy

For integer \(m\), use the full cells and separator
\[
 B_z=mz+\{0,\ldots,m-1\}^3,\qquad
 \Sigma_m=\{x\in\mathbb Z^3:\text{some }x_j\in m\mathbb Z\},
\]
and retain
\[
 Q_m=\sigma\!\left(
       \sigma_x:x\in\Sigma_m;\
       \sum_{x\in B_z}\sigma_x:z\in\mathbb Z^3\right).
 \tag{TC40}
\]
This is the degree-zero instance of the existing exact separator record. Since all separator spins are retained, full-cell block sums and interior block sums determine one another.

For the source in (TC7), the true conditional predictor is the known local posterior expression
\[
 P_{R,c}
 =v_{R,c}^{-1/2}
  \left[
  \sum_{x\in\Sigma_m} f((x-c)/R)\sigma_x
  +\sum_z\sum_{x\in B_z\setminus\Sigma_m}
       f((x-c)/R)
       \pi_{B_z\setminus\Sigma_m}^{s_{\partial I},t_I}(\sigma_x)
  \right].
 \tag{TC41}
\]
Here \(I=B_z\setminus\Sigma_m\) in each summand. The constrained posterior \(\pi^{s,t}\) is the actual original-model posterior, with the neighboring separator spins and the interior block sum fixed. Its conditional Hamiltonian may not have the inequalities of an unconstrained pair Ising model. No such assertion is used.

For nonnegative sources, the original zero-field GHS bound supplies
\[
 E e^{sX_{R,c}}\le e^{s^2/2}.
 \tag{TC42}
\]
The adopted actual variance lower bound is
\[
 v_{R,c}\ge c_f R^{13/3}.
 \tag{TC43}
\]
It follows from \(\chi_R\ge cR^{4/3}\), a positive ball in the fixed profile, and ferromagnetic covariance positivity; it does not assume the unknown critical exponent.

Set \(a=R^{-1}\), and let the physical block size be \(\ell=m/R\).
The existing Taylor/Neumann-flow bound, with source normalizer \(v_{R,c}^{-1/2}\), is
\[
 E\exp\{s(X_{R,c}-P_{R,c})\}
     \le\exp(\epsilon_{R,c}^2s^2/2),\qquad
 \epsilon_{R,c}^2
  \le C_f v_{R,c}^{-1}R^5\ell^4
  \le C_f R^{2/3}\ell^4.
 \tag{TC44}
\]
This is exactly (T39), (T46), and their separator continuation in normalization-05. Its proof uses an original-state mean-zero flow residual \(F\), then writes the new residual as \(F-E[F\mid Q_m]\). Conditional Jensen and Cauchy--Schwarz multiply the flow proxy by four. They do not assert monotonicity of sub-Gaussian proxies under arbitrary record enlargement.

Taking \(m\asymp R^{1/2}\) makes \(\ell\asymp R^{-1/2}\), so
\[
 \boxed{\epsilon_{R,c}^2\le C_f R^{-4/3}}
 \tag{TC45}
\]
uniformly for all real centers \(c\). Integer or dyadic rounding of \(m\) affects only a fixed constant. The direct separator term in (TC41) is included throughout.

### 7.2 An explicit vanishing-noise experiment

At every \(R,c\), define the actual source family
\[
 d\mu_{\theta,R,c}
  =\frac{e^{\theta X_{R,c}}}{E e^{\theta X_{R,c}}}\,d\mu,
 \qquad |\theta|\le T,
 \tag{TC46}
\]
and append the independent observation \(Y_{R,c}=X_{R,c}+\tau_R Z\).
Use the kernel \(N(P_{R,c}(Q_m),\tau_R^2)\) on the exact
\(\mu_{\theta,R,c}^{Q_m}\).

For the noise variance in (TC8), \(\tau_R^2\le1\) and
\(\tau_R^2\ge8\epsilon_{R,c}^2\) uniformly in \(c\), once \(R\) is large.
Moreover
\[
 \frac{\epsilon_{R,c}^2}{\tau_R^2}
   \le C_f\frac{R^{-3/4}}{\log(2+R)}.
 \tag{TC47}
\]
Substitution into (TC5)--(TC6) proves (TC9). By the existing Binder input (TC10),
\[
 \boxed{
 \sup_c\sup_{|\theta|\le T}
 \frac{\|\nu_{\theta,R,c}-\bar\nu_{\theta,R,c}\|_{\rm TV}}
      {B_{R,c}}\longrightarrow0.
 }
 \tag{TC48}
\]
The same is true with Hellinger distance or the corresponding Le Cam distance in the numerator. Thus the target experiment error is small relative to the full original normalized fourth defect, along all real scales covered by (TC10).

The simpler power choice
\[
 \tau_R^2=R^{-1/2}
 \tag{TC49}
\]
gives
\[
 \chi^2,\ D=O_T(R^{-5/3}),\qquad
 \mathsf H,\ {\rm TV},\ \Delta=O_T(R^{-5/6}),
 \tag{TC50}
\]
which also makes (TC48) true. More generally, any
\(\tau_R^2=R^{-\gamma}\) with \(0<\gamma<7/12\) works. The logarithmic choice (TC8) is an additional endpoint choice paid directly by the available Binder growth; it is not claimed to be an optimal necessary noise scale.

### 7.3 Relative non-Gaussian observation distance

The two matched Gaussian distances are, explicitly,
\[
 \begin{aligned}
 d_{R,c}
 &=\mathsf H\!\left(
    \mathcal L_\mu(X_{R,c}+\tau_R Z),
    N(0,1+\tau_R^2)\right),\\
 \bar d_{R,c}
 &=\mathsf H\!\left(
    \mathcal L_\mu(P_{R,c}+\tau_R Z),
    N(0,1+\tau_R^2-\delta_{R,c}^2)\right),\\
 \delta_{R,c}^2&=E(X_{R,c}-P_{R,c})^2.
 \end{aligned}
 \tag{TC51}
\]
All laws here are at zero source; the source-experiment assertion above is separately uniform in \(\theta\).
The lower bound (TC35) and the relative estimate (TC39) imply
\[
 d_{R,c}\ge B_{R,c}/512,\qquad
 \left|\frac{\bar d_{R,c}}{d_{R,c}}-1\right|
 \le C_f\,
  \frac{R^{-3/4}}
       {\log(2+R)B_{R,c}}
 \longrightarrow0
 \tag{TC52}
\]
uniformly in \(c\). This proves (TC11), and also the analogous ratio for squared Hellinger distances.

It follows, for example, that both observations have total-variation distance at least a constant times \(B_{R,c}^2\) from their matching Gaussians, for sufficiently large \(R\), since
\({\rm TV}\ge\mathsf H^2/2\). This is only a lower bound. Relative equivalence of their **total-variation distances to Gaussians** does not follow from (TC52): the experiment approximation is known to be \(o(B_{R,c})\), not necessarily \(o(B_{R,c}^2)\).

## 8. Why the tempting shorter routes do not give this conclusion

### 8.1 Keeping the fine spins loses the cancellation

If the output comparison retains the entire fine configuration \(\sigma\), then its conditional laws are individual Gaussians, and exactly
\[
 D\!\left(
 \mathcal L_\mu(\sigma,X+\tau Z)
 \,\Vert\,\mu(d\sigma)N(P(Q(\sigma)),\tau^2)(dy)\right)
 =\frac{Er^2}{2\tau^2}.
 \tag{TC53}
\]
This is the same componentwise energy behind the existing session-2 noisy-probe information identity. Conditional centering does not improve (TC53). Convexity gives this bound for the marginalized output as well, but then Pinsker supplies only an \(O(\epsilon/\tau)\) upper bound in total variation.

The proof of (TC5) first integrates out the unobserved residual within each actual record fiber. The resulting mixture has no first-order term at zero source, and its first-order term under a bounded source tilt is itself second order in the residual. This is the additional cancellation used here. It is compatible with the area-order microscopic posterior-information obstruction proved in retained-response-06.

### 8.2 Centering under the unknown tilt would change the experiment

The fiber predictor \(E_\theta[X\mid Q]\) would center the residual under each \(\mu_\theta\), but it would also make the decoder depend on the unknown source parameter. Such a family of kernels does not establish (TC29). The fixed zero-source predictor in (TC4) avoids this issue, and the complete extra cost is paid in (TC19)--(TC27).

Likewise, replacing the actual marginal \(\mu_\theta^Q\) by the law proportional to \(e^{\theta P}\mu^Q\) would discard the factor \(A_Q\) in (TC20). The present theorem makes no such replacement.

### 8.3 Fiberwise GHS is unnecessary and generally unavailable

The positivity or GHS properties of the original zero-field state are used only to pay the unconditional source proxy in (TC42). The residual proxy in (TC44) comes from the original-state flow and conditional centering. Exact block-moment constraints can give fibers with positive third or fourth cumulants, as the explicit actual-cube example in retained-response-06 shows. Neither (TC16) nor (TC26) requires the missing fiberwise inequality.

### 8.4 The observation noise is part of the conclusion

One cannot send \(\tau\) to zero at fixed residual size and retain (TC6). In the one-spin example (TC30), keeping \(\epsilon^2/\tau^2\) at a nonzero constant keeps the \(\chi^2\) error nonzero. At \(\tau=0\), the laws of \(\epsilon\sigma\) and its predictor \(0\) have total variation one for every \(\epsilon>0\), even though their \(L^2\) difference tends to zero.

For compactly supported finite-mesh sources, the original source law is atomic while its matching Gaussian is continuous; unsmoothed total variation and Hellinger distance from that Gaussian therefore do not supply the intended continuum diagnostic. The noise in (TC8) tends to zero jointly with the mesh, at a rate explicitly paid by the residual estimate. This is a continuous observation experiment with a specified resolution, not an assertion of unsmoothed total-variation convergence.

## 9. Scope for the original research goal

The result establishes an actual channel comparison, a bounded-source statistical-experiment comparison, and relative retention of a Gaussian Hellinger defect for the prescribed critical cubic state. Every comparison uses the original source-dependent record marginal and the true local nonlinear predictor. It retains both the overlapping record correlations and the normalized output likelihood.

It leaves the following issues open.

- The full record \(Q_m\) still includes every separator spin. Its microscopic alphabet has not been compressed, and no complete-spin reconstruction with a smaller alphabet is obtained.
- The bounded-\(T\) constants in (TC5) grow with \(T\). Uniform approximation over unbounded source parameters is not established.
- The Binder lower rate is a decaying quantitative bound. The estimate does not prove a positive limiting Binder quantity, a macroscopic fourth-defect floor, or a non-Gaussian limiting field.
- The variance normalization in (TC7) is a diagnostic for the actual law. It is not substituted for the unit's required pure-power normalization, and it does not identify the scaling dimension.
- A single known scalar profile is observed in the theorem. Uniformity in a known center does not establish full process convergence, conformal covariance, or a universal finite-dimensional limit.

The useful next object is therefore the exact retained predictor's continuously observed law at a paid vanishing noise scale. Its relative Gaussian Hellinger defect agrees with that of the original source even though the complete microscopic conditional law has an area-order information obstruction. The remaining problem is to obtain scale information about this retained observation law, rather than to infer it from source approximation alone.
