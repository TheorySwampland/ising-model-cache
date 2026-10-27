# Smooth-source information in the retained law

Date: 2026-10-27 (America/Los_Angeles). Forward exploration from main 9935bd98d1aa26489af94be5e428729115ac0a9b. The complete unit ENTRY.md was reread. This note develops a source-sensitive information norm for the exact retained law; it does not re-audit the separator construction or the earlier observable bounds.

## 1. Result and scope

The separator record can contain substantial information about the original configuration even when its direct smooth-field contribution is small. The relevant narrower assertion can now be proved: **after the block magnetizations are known, the additional information in the separators about a bounded family of macroscopic source perturbations tends to zero**.

The result is uniform over an infinite-dimensional weighted Sobolev ball of sources. It gives:

* an operator-norm bound for the exact Fisher information gained by revealing separator spins after the block sums;
* a quantitative bound between the conditional separator channels associated with any two sources in that ball;
* one source-independent reconstruction channel for the entire source experiment, with a uniform error;
* a conditional mutual-information bound for any prior on that source ball;
* a response estimate under arbitrary reweightings whose cost is measured by relative entropy, rather than a supremum over interface states.

Two block records must be distinguished. Let U_B be the full-cell magnetization and T_B its interior magnetization. Put

\[
\alpha_a=b_a a^{-5/2}\ell^2,\qquad
\rho_a=\frac{b_a a^{-3/2}}{\ell},
\qquad \ell=am\le1.
\tag{SR1}
\]

For the full-cell record U the information defect is O(alpha_a squared). For the interior record T it is O((alpha_a+rho_a) squared). Thus the direct separator scale rho_a and the separator's additional predictive information after U are genuinely different quantities.

At pressure normalization and ell comparable to a^(1/3), both scales are O(a^(5/12)). The exact Fisher loss and conditional source-channel entropy are O(a^(5/6)), while reconstruction in total variation costs O(a^(5/12)). These are actual-model estimates; no nonzero tangent or pressure exponent is assumed.

They do not control the zero-source conditional separator law itself. Sampling that law from block sums alone can still be nonlocal, and the growing interface interaction is not made small. All information assertions below specify the probe or source parameter whose information is being measured.

## 2. Source space and the two observed block records

Use the same cells, separator set Sigma_m and interiors I_B as in SF4. Define

\[
U_B=\sum_{x\in B}\sigma_x,\qquad
T_B=\sum_{x\in I_B}\sigma_x,\qquad
\mathcal U=\sigma(U_B:B),\qquad
\mathcal T=\sigma(T_B:B).
\tag{SR2}
\]

The full local retained sigma-field is

\[
\mathcal Q=\sigma(\sigma_x:x\in\Sigma_m;\ T_B:B)
          =\sigma(\sigma_x:x\in\Sigma_m;\ U_B:B).
\tag{SR3}
\]

Both U and T are countable arrays of finite-valued coordinates. Full-cell sums are nested under dyadic blocking. The enlarged separator record is the exact local record from separator-flow.md.

### A uniform infinite-dimensional source class

Let H be the real Hilbert space with norm

\[
\|f\|_{\mathcal H}
=\|(1+|x|^2)^3 f(x)\|_{H^4(\mathbb R^3)}.
\tag{SR4}
\]

One may initially work with Schwartz f and then take the completion. Fourier inversion and Cauchy--Schwarz bound the first two uniform derivatives of an H^4 function in three dimensions. Applying this to (1+|x| squared) cubed f, and differentiating the weight, gives

\[
\sup_x(1+|x|)^6\bigl(|f(x)|+|\nabla f(x)|\bigr)
\le C\|f\|_{\mathcal H}.
\tag{SR5}
\]

These are the weighted seminorms needed for the source envelope, the block-Neumann estimate, and the sparse-plane estimate. Completion therefore preserves the lattice evaluations, absolute summability at every fixed mesh, and the estimates below. The original problem's Schwartz tests remain a subclass; the target test-function requirement is not changed.

Set

\[
X_a(f)=b_a\sum_x f(ax)\sigma_x,\qquad b_a=P^{-1}(a^3).
\]

For every fixed R, the original pressure source bound gives

\[
\sup_{0<a\le1,\ \|f\|_{\mathcal H}\le R}
E e^{2X_a(f)}\le C_R.
\tag{SR6}
\]

The same statement holds for blockwise-averaged source coefficients, or their versions vanishing on the separators. Their coefficient envelopes are bounded by C R times the same integrable spatial weight because ell<=1.

### Exact residual source bounds

Write bar f_B for the full-cell average of f(ax), and define

\[
V_{\mathcal U}(f)=b_a\sum_B\bar f_B U_B,\qquad
V_{\mathcal T}(f)=b_a\sum_B\bar f_B T_B.
\tag{SR7}
\]

For A equal to U or T let r_A(f)=X_a(f)-V_A(f). The flow and separator estimates SO3 and SO17--SO19 give, uniformly over H,

\[
E e^{s r_A(f)}
\le\exp\{C s^2\varepsilon_A^2\|f\|_{\mathcal H}^2/2\},
\quad s\in\mathbb R,
\tag{SR8}
\]

where

\[
\varepsilon_{\mathcal U}=\alpha_a,\qquad
\varepsilon_{\mathcal T}=\alpha_a+\rho_a.
\tag{SR9}
\]

All residuals are centered under the zero-source state. Equation (SR8) is the actual source-sensitive small norm used in this note. It has no interface-alphabet factor.

## 3. Conditional source channels are uniformly close

For f in H define the original full-spin source family

\[
\frac{d\mu_f}{d\mu}
=\frac{e^{X_a(f)}}{Z_a(f)},\qquad
Z_a(f)=Ee^{X_a(f)}.
\tag{SR10}
\]

Let P_f^A be its observed block-record law, and let K_f^A(d sigma|A) be its conditional full-spin channel given A. Its pushforward to Q, or just to the separator spins, is denoted by the corresponding conditional retained channel.

For f,g in the radius-R H ball, put h=f-g and introduce the comparison law

\[
\frac{d\eta_{g,h,A}}{d\mu}
\propto e^{X_a(g)+V_A(h)}.
\tag{SR11}
\]

Its conditional distribution given A is exactly K_g^A, because V_A(h) is A-measurable.

Interpolate between (SR11) and mu_f with the exponent

\[
L_t=X_a(g)+V_A(h)+t r_A(h),\qquad 0\le t\le1.
\]

This remains an original linear spin source, with a coefficient envelope controlled uniformly by R. Spin-flip symmetry gives E exp(L_t)>=1. Equations (SR6)--(SR8) and Cauchy--Schwarz imply

\[
\operatorname{Var}_{L_t}(r_A(h))
\le E_{L_t}r_A(h)^2
\le C_R\varepsilon_A^2\|h\|_{\mathcal H}^2.
\tag{SR12}
\]

Indeed the fourth moment of the residual is O(epsilon_A to the fourth power times ||h|| to the fourth power), while E exp(2L_t) is bounded. Integrating the two second-derivative Bregman remainders proves

\[
D(\mu_f\|\eta_{g,h,A})
+D(\eta_{g,h,A}\|\mu_f)
\le C_R\varepsilon_A^2\|f-g\|_{\mathcal H}^2.
\tag{SR13}
\]

The entropy chain rule and the exact conditional law of eta now give the quantitative channel statement

\[
\boxed{\quad
\int P_f^A(dA)\,
D\bigl(K_f^A(\cdot\mid A)\|
       K_g^A(\cdot\mid A)\bigr)
\le C_R\varepsilon_A^2\|f-g\|_{\mathcal H}^2.
\quad}
\tag{SR14}
\]

Applying a deterministic observation to the conditional spin law gives the same bound for the separator channel K_f^(Sigma|A). Swapping f and g gives the corresponding reverse bound averaged under P_g^A. The two averages should not be silently replaced by a common arbitrary block-record law.

This is uniform on the entire H ball. No covering net of source profiles, finite-dimensional truncation, or source-parameter entropy appears. It is a uniform statistical error bound, not an expectation of a pathwise supremum over all sources.

## 4. One source-independent reconstruction and source-parameter information

Use the zero-source conditional channel K_0^A and the exact source-dependent block marginal:

\[
\overline\mu_f(d\sigma)
=\int P_f^A(dA)\,K_0^A(d\sigma\mid A).
\tag{SR15}
\]

The record is a deterministic function of sigma, so

\[
D(\mu_f\|\overline\mu_f)
=\int P_f^A(dA)
 D(K_f^A(\cdot\mid A)\|K_0^A(\cdot\mid A)).
\]

By (SR14) and Pinsker,

\[
\boxed{\quad
\sup_{\|f\|_{\mathcal H}\le R}
D(\mu_f\|\overline\mu_f)\le C_R\varepsilon_A^2,
\qquad
\sup_{\|f\|_{\mathcal H}\le R}
\|\mu_f-\overline\mu_f\|_{\rm TV}
\le C_R\varepsilon_A.
\quad}
\tag{SR16}
\]

Thus A is asymptotically sufficient, in this quantitative reconstruction sense, for the entire bounded smooth-source experiment. The channel K_0^A is generally not local when separators are omitted; no computability or interaction-norm claim is attached to it.

Alternatively the explicit coarse exponential family with density proportional to exp(V_A(f)) relative to the original block marginal, followed by K_0^A, reconstructs the full-spin law eta_(0,f,A). Equation (SR13) gives the same order of error for that family.

### Any prior on the source ball

Let Theta be any random H-valued source supported in the radius-R ball, and conditional on Theta=f sample sigma from mu_f. Its mean f_bar belongs to that ball. Conditional mutual information satisfies

\[
\begin{split}
I(\Theta;\sigma\mid A)
&\le E_\Theta\int P_\Theta^A(dA)\,
 D(K_\Theta^A(\cdot\mid A)\|
       K_{f_{\rm bar}}^A(\cdot\mid A))\\
&\le C_R\varepsilon_A^2
 E\|\Theta-f_{\rm bar}\|_{\mathcal H}^2.
\end{split}
\tag{SR17}
\]

For the first inequality, expanding the average relative entropy to any fixed reference channel equals the conditional mutual information plus a nonnegative relative entropy of the mixture conditional law to that reference. This also proves the formula for continuous or infinite-dimensional priors.

In particular,

\[
\boxed{\quad
I(\Theta;\Sigma_m\mid A)
\le I(\Theta;\sigma\mid A)
\le C_R\varepsilon_A^2
 E\|\Theta-E\Theta\|_{\mathcal H}^2 .
\quad}
\tag{SR18}
\]

The claim is about information concerning the chosen smooth source parameter. It is not a bound for the zero-source mutual information I(Sigma_m;A), nor for the entropy of the separator configuration.

## 5. Exact Fisher information and a controlled retained response norm

For the family (SR10), the score in direction g is

\[
s_f(g)=X_a(g)-E_fX_a(g).
\]

After observing A, the score is

\[
s_f^A(g)=E_f[X_a(g)\mid A]-E_fX_a(g).
\tag{SR19}
\]

These identities follow by differentiating a bounded fixed-mesh source and its conditional expectation. The H-space source bounds justify the resulting bilinear forms uniformly on bounded source sets.

Define the Fisher forms

\[
\begin{split}
\mathcal I_{\rm full}(f)[g,h]
 &=\operatorname{Cov}_f(X_a(g),X_a(h)),\\
\mathcal I_A(f)[g,h]
 &=\operatorname{Cov}_f(E_f[X_a(g)\mid A],
                       E_f[X_a(h)\mid A]).
\end{split}
\]

Conditional covariance gives the exact loss

\[
(\mathcal I_{\rm full}-\mathcal I_A)(f)[g,h]
=E_f\operatorname{Cov}_f(X_a(g),X_a(h)\mid A).
\tag{SR20}
\]

Since V_A(g) is A-measurable,

\[
E_f\operatorname{Var}_f(X_a(g)\mid A)
\le E_f r_A(g)^2
\le C_R\varepsilon_A^2\|g\|_{\mathcal H}^2.
\]

Thus, as bounded nonnegative operators on H,

\[
\boxed{\quad
0\preceq \mathcal I_{\rm full}(f)-\mathcal I_A(f)
\preceq C_R\varepsilon_A^2\,I_{\mathcal H},
\qquad \|f\|_{\mathcal H}\le R.
\quad}
\tag{SR21}
\]

This is an operator-norm bound. It is not an unqualified trace bound over infinitely many unit-norm source directions.

### The information specifically supplied by the separator

Because A is contained in Q, the increment from revealing Q after A is exactly

\[
(\mathcal I_Q-\mathcal I_A)(f)[g,h]
=E_f[J_f^A(g)J_f^A(h)],
\]

\[
J_f^A(g)=E_f[X_a(g)\mid Q]-E_f[X_a(g)\mid A].
\tag{SR22}
\]

Therefore

\[
\boxed{\quad
0\preceq\mathcal I_Q(f)-\mathcal I_A(f)
\preceq C_R\varepsilon_A^2 I_{\mathcal H}.
\quad}
\tag{SR23}
\]

For A=U this uses alpha_a squared alone; no sparse-plane covariance bound is required. For A=T it uses (alpha_a+rho_a) squared. Even if the available estimate for the direct separator field rho_a is not small, the separator's additional information after full-cell sums can already be small when alpha_a tends to zero.

These are absolute loss bounds. They do not prove that the information retained in A is bounded below, or that a relative fraction of a nonzero signal is preserved. Such a conclusion would require the still-unpaid nondegeneracy input.

### The local score represented by the exact retained law

The first term in (SR22) is genuinely local in the separator representation. Under source f, each finite constrained interior law acquires its known site fields b_a f(ax), while different interiors remain independent given Q. Thus its probe score is a sum of the explicit separator term and local derivatives of

\[
\log Z_{I_C}(s_{\partial I_C},t_C;\
                b_af+b_au g)
\]

at u=0. Equation (SR23) bounds the component of this actual local retained score which cannot be inferred from block sums. The growing number of interface bits does not enter the bound.

## 6. Reweighting measured by entropy instead of a boundary supremum

The original source estimate (SR8) also controls states which need not be ferromagnetic. Let nu be any law absolutely continuous with respect to mu and put H_nu=D(nu||mu). For a direction g write v_g=C epsilon_A squared ||g||_H squared for the Gaussian variance proxy in (SR8).

Gaussian integration gives

\[
E_\mu\exp\{r_A(g)^2/(4v_g)\}\le\sqrt2
\tag{SR24}
\]

when v_g>0. To see this, use an independent standard Gaussian Z and
E exp(lambda r squared)=E_Z E exp(sqrt(2 lambda) Z r), then apply (SR8). The case v_g=0 means the residual vanishes.

The entropy variational inequality, applied to r_A(g) squared/(4v_g), therefore yields

\[
\boxed{\quad
E_\nu r_A(g)^2
\le4v_g\bigl(H_\nu+\tfrac12\log2\bigr).
\quad}
\tag{SR25}
\]

One can first truncate the nonnegative observable in this variational argument. At each fixed mesh it is bounded anyway.

For any family formed by tilting a fixed background nu by the smooth sources, its Fisher loss at that background obeys

\[
0\preceq \mathcal I_{\rm full}^{\nu}
            -\mathcal I_A^{\nu},
\qquad
(\mathcal I_{\rm full}^{\nu}
            -\mathcal I_A^{\nu})[g,g]
\le C\varepsilon_A^2(1+H_\nu)\|g\|_{\mathcal H}^2.
\tag{SR26}
\]

The same bound controls the separator increment I_Q^nu-I_A^nu. The proof uses only conditional variance minimization and (SR25); no GKS, GHS, or Lee--Yang property is assumed for nu.

This defines a useful source-sensitive response class: a retained perturbation may have large microscopic complexity, but its smooth-response loss is bounded by its relative entropy cost times epsilon_A squared. This is a quantitative estimate, not a claim that all record weights have a small entropy cost.

### Expressing the cost in terms of the retained law

Suppose

\[
d\nu=\frac{F(Q)e^{X_a(f)}}{E[F(Q)e^{X_a(f)}]}\,d\mu,
\tag{SR27}
\]

where F is an arbitrary nonnegative record weight for which the normalization exists. Its conditional law given Q is the original constrained product law tilted by the known smooth source. The polynomial part of that source is Q-measurable. The bounded-range argument SF25--SF29 shows that the conditional log-mgf of its remaining part has second derivative at most

\[
U_f^2\le C_f b_a^2a^{-6}\ell^5
\tag{SR28}
\]

at every real interpolation parameter and every feasible record. Here the degree-zero block record in (SR3) is used, so the constant polynomial is the part fixed by the moments. The finite interior factors remain independent under this source tilt, and each source remainder retains the same bounded range.

Integrating the conditional entropy remainder gives, uniformly in Q,

\[
D(\nu(\cdot\mid Q)\|\mu(\cdot\mid Q))
\le\tfrac12 U_f^2.
\]

The entropy chain rule consequently gives

\[
\boxed{\quad
D(\nu\|\mu)
\le D(\nu^Q\|\mu^Q)+\tfrac12U_f^2 .
\quad}
\tag{SR29}
\]

The coarse entropy on the right is the actual entropy of the perturbed retained law relative to its original retained law. For f=0 this is equality without the source term.

Combining (SR25)--(SR29) pays the smooth Fisher loss by the retained entropy alone, plus an explicitly controlled conditional source cost. It allows arbitrary rare-record concentration to the extent that its entropy budget is paid; it does not give the all-record supremum bound that such concentration can violate.

## 7. Predictive information for noisy smooth observations

There is a complementary statement about a smooth observable rather than a source parameter. Let nu be any law as in Section 6, and observe

\[
Y=X_a(g)+\tau Z,\qquad \tau>0,
\]

with Z an independent standard Gaussian. This noise is only an information diagnostic; it is not added to the target continuum field.

Compare the joint law of (sigma,Y) with the law having the same sigma marginal nu but conditional observation N(V_A(g),tau squared). The Gaussian relative entropy formula gives their total entropy as E_nu r_A(g) squared/(2 tau squared). Disintegrating over A gives the exact identity

\[
\frac{E_\nu r_A(g)^2}{2\tau^2}
=I_\nu(Y;\sigma\mid A)
 +E_{\nu^A}D\!\left(
      \mathcal L_\nu(Y\mid A)
       \,\middle\|\,N(V_A(g),\tau^2)\right).
\tag{SR30}
\]

Since Q is a function of sigma,

\[
\boxed{\quad
I_\nu(Y;\Sigma_m\mid A)
\le I_\nu(Y;\sigma\mid A)
\le
\frac{C\varepsilon_A^2(1+D(\nu\|\mu))}
     {\tau^2}\,\|g\|_{\mathcal H}^2 .
\quad}
\tag{SR31}
\]

For several probe directions and an independent nondegenerate Gaussian noise covariance, replace the scalar squared residual by its inverse-noise quadratic form. The bound depends on the sum of the H norms squared of the noise-whitened directions. Thus increasing the number of probes is allowed if that total energy is controlled.

No noiseless mutual-information conclusion is inferred from a small L2 field error. A real-valued deterministic observable can encode much more microscopic information than its L2 norm reveals. Equation (SR31) explicitly includes the observation noise scale.

## 8. Actual rates and the remaining retained-law obligation

For scalar block sums and ell comparable to a^(1/3), the actual pressure lower bound gives

\[
\varepsilon_{\mathcal U},
\varepsilon_{\mathcal T}=O(a^{5/12}).
\]

Consequently, uniformly over each fixed H source ball:

\[
\begin{array}{ll}
\hbox{conditional source-channel KL} & O(a^{5/6}),\\
\hbox{full-minus-block Fisher operator norm} & O(a^{5/6}),\\
\hbox{separator incremental Fisher operator norm} & O(a^{5/6}),\\
\hbox{source-independent reconstruction TV} & O(a^{5/12}),\\
I(\Theta;\Sigma_m\mid A)
 & O(a^{5/6})\,E\|\Theta-E\Theta\|_{\mathcal H}^2 .
\end{array}
\tag{SR32}
\]

All of these are absolute estimates and permit a zero continuum field.

In the same degree-zero separator representation the uniform conditional source cost in (SR28) is O(a^(1/6)). Thus for a record-weighted source state (SR27) with retained entropy H_a,

\[
\mathcal I_{\rm loss}^{\nu}[g,g]
\le C_R a^{5/6}(1+H_a)\|g\|_{\mathcal H}^2
\tag{SR33}
\]

for small a, provided the source lies in the fixed H ball. In particular the loss still vanishes for any paid entropy budget H_a=o(a^(-5/6)). The noisy-observation information has the same factor divided by tau squared. This permits some diverging entropy budgets; a generic area-order interface perturbation is not asserted to lie in that class.

For full-cell sums U alone, alpha_a tends to zero whenever ell=a^theta with theta>1/8. The associated source-channel and Fisher sufficiency statements need no separate claim that the direct separator field disappears. For interior sums T, the additional rho_a term pays the missing separator contribution. This is the useful separation between direct source amplitude and additional predictive information.

The principal open issue is now precise. The source-sensitive norm and entropy budget above do not control the original zero-source conditional channel mu(Sigma_m|A), nor prove that the large retained interaction lies in a mesh-uniform contractive norm. They show that changes caused by bounded smooth sources can be described through block sums with an explicit small loss. A nonzero, unique critical retained law and its scaling behavior still require new input.

In particular there is no bound here on I(Sigma_m;A), no general approximation by independent blocks without conditioning on separators, and no proof of the fixed-power conformal-limit proposition.

## Source and derivation record

* [separator-observables.md](separator-observables.md), SO3, SO6 and SO12--SO19: actual subGaussian bounds for the separator field and the scalar block approximation.
* [separator-flow.md](separator-flow.md), SF9--SF19 and SF25--SF29: the exact local conditional product, local score representation, and uniform bounded-range conditional source variance.
* [source-growth.md](source-growth.md): original arbitrary-source pressure domination and the actual pressure normalization.
* The weighted Sobolev implementation, uniform conditional-channel entropy, source-prior mutual information, Fisher loss operator, entropy-budget response bound, retained-entropy decomposition and noisy-observation identity are derived above.

This is forward exploratory mathematics. No independent audit, numerical experiment, formal verification, or claim of literature novelty is made.
