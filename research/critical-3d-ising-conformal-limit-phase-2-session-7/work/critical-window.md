# Uniform radial concentration and the unscaled critical hardening limit

Date: 2026-10-28 (client date). Status: author derivation, not independently
reviewed. The external input used below is the critical uniqueness theorem for
the nearest-neighbor Ising model on $\mathbb Z^3$ [ADCS]. The local-limit
proof below uses a prescribed coupling limit; it does not itself prove that
coupling limit.

**Subsequent advance in this batch.** The separate
[critical-temperature.md](critical-temperature.md) and
[subcritical-stability.md](subcritical-stability.md) now prove
$\beta_c(g)\to\beta_c^{\rm Ising}$. Thus Theorem 6.1 below also applies at
the moving soft critical parameters; its previously isolated parameter
hypothesis is now discharged. The separate
[source-matching.md](source-matching.md) improves the amplitude-removal
windows using conditional means and covariances. The elementary bounds and
their original scope below are retained.

## 1. Result and scope

**Third-batch continuation.** [infinite-volume-diagonal.md](infinite-volume-diagonal.md) uses the actual infinite-volume local convergence below to construct one nonconstructive hardening band for all real meshes, all Schwartz sources, and every fixed mixed moment. Along any faster band, the two full critical fields admit a superalgebraically small coupling in a fixed weighted negative Sobolev norm. No rate for the growing-region local total-variation modulus, or overlap with a proved soft infrared construction, is supplied.

For the exact double-well family in `input/direction.md`, radial concentration
can be made uniform in graph volume without any assumption about correlation
decay. In particular, for every fixed $p>0$,

$$
\sup_{\Lambda,x}\|\,|\phi_x|-1\,\|_{L^p}
\le C_p(B,D,H)g^{-1/2},\qquad g\ge1,
\tag{1.1}
$$

on graphs of maximum degree $D$, with $0\le\beta\le B$ and $|h_x|\le H$.
This yields two consequences.

1. Along any joint sequence of free boxes $\Lambda_j\uparrow\mathbb Z^3$,
   $g_j\to\infty$, and $\beta_j\to\beta_c^{\rm Ising}$, the **unscaled**
   soft-spin local laws and all their fixed local polynomial moments converge
   to those of the critical Ising state. No relation between $g_j$ and the
   box sizes is needed.
2. At a shrinking lattice spacing, replacing soft spins by their own signs
   costs at most $C_{p,f}a^{-\Delta}/\sqrt g$ in $L^p$. Thus
   $g(a)a^{2\Delta}\to\infty$ removes the amplitudes at the field level.
   This concerns the signs under the soft-spin law; it does not identify their
   law with the critical nearest-neighbor Ising law at growing scales.

The first point resolves an unscaled thermodynamic/hardening interchange at
the fixed Ising critical point. It does not establish a critical infrared
limit, a moving-critical-point limit $\beta_c(g)$, or universality.

## 2. Exact setting and constants

Let $G=(V,E)$ be any finite simple graph with maximum degree $D$, and use free
boundary conditions:

$$
d\mu_{G,\beta,g,h}(\phi)
=Z^{-1}\exp\left\{
\beta\sum_{\{x,y\}\in E}\phi_x\phi_y
+\sum_{x\in V}h_x\phi_x
-g\sum_{x\in V}(\phi_x^2-1)^2
\right\}\prod_{x\in V}d\phi_x.
\tag{2.1}
$$

Assume $g\ge1$, $0\le\beta\le B$, and $|h_x|\le H$. Write

$$
r_x=|\phi_x|,\quad \sigma_x=\operatorname{sgn}\phi_x,
\quad K=BD+H,
\quad C_{\rm tail}=\exp\left\{\frac{(K+4)^2}{32}\right\}
+\frac{3e\sqrt\pi}{2}.
\tag{2.2}
$$

The choice of sign at zero is immaterial because every finite-volume
one-site marginal is absolutely continuous. All integrations by parts below
have vanishing boundary terms because the quartic onsite potential dominates
the quadratic interaction and linear field.

## 3. A volume-independent moment estimate

**Lemma 3.1.** For every integer $p\ge1$,

$$
\max_{x\in V}\mathbb E|\phi_x|^{2p}
\le\left(1+\frac{2p-1+K}{4g}\right)^p.
\tag{3.1}
$$

**Proof.** Put $M_p=\max_x\mathbb E|\phi_x|^{2p}$ and choose a maximizing
site $x$. Integration by parts with the multiplier $\phi_x^{2p-1}$ gives

$$
4g\left(\mathbb E|\phi_x|^{2p+2}-M_p\right)
=(2p-1)\mathbb E|\phi_x|^{2p-2}
+\beta\sum_{y:y\sim x}\mathbb E(\phi_x^{2p-1}\phi_y)
+h_x\mathbb E\phi_x^{2p-1}.
\tag{3.2}
$$

Hölder's inequality bounds the right-hand side above by

$$
(2p-1)M_p^{(p-1)/p}+BDM_p+HM_p^{1-1/(2p)}.
$$

The left-hand side is at least $4g(M_p^{1+1/p}-M_p)$. With
$Q=M_p^{1/p}>0$, division by $M_p$ therefore gives

$$
4g(Q-1)\le\frac{2p-1}{Q}+BD+\frac H{\sqrt Q}.
\tag{3.3}
$$

For $Q\ge1$, its right-hand side is at most $2p-1+K$; for $Q<1$, (3.1)
already holds. This proves the claim. No ferromagnetic correlation inequality
is used in this proof. $\square$

In particular,

$$
\sup_{G,x}\mathbb E r_x^2
\le M:=1+\frac{1+K}{4},\qquad g\ge1.
\tag{3.4}
$$

## 4. Two-sided radial tails

**Lemma 4.1.** For all $t\ge0$,

$$
\mathbb P(|r_x-1|\ge t)
\le C_{\rm tail}\exp(-gt^2/8),
\tag{4.1}
$$

uniformly in $G,x,\beta,g,h$ in the parameter range above. Consequently,

$$
\mathbb E|r_x-1|^p
\le C_{\rm tail}\Gamma(1+p/2)(8/g)^{p/2}
\qquad(p>0).
\tag{4.2}
$$

**Upper tail.** Put $s=2t+t^2$, so $r_x\ge1+t$ implies $r_x^2\ge1+s$.
If $gs\ge K+4$, choose the integer $p=\lfloor gs/2\rfloor$. Then
$p\ge gs/4$, and (3.1) implies

$$
\begin{aligned}
\mathbb P(r_x^2\ge1+s)
&\le\left(\frac{1+(2p-1+K)/(4g)}{1+s}\right)^p\\
&\le\left(\frac{1+s/2}{1+s}\right)^p\\
&\le\exp\left\{-\frac{gs^2}{8(1+s)}\right\}
\le e^{-gt^2/8}.
\end{aligned}
\tag{4.3}
$$

The last step uses $s^2/(1+s)=t^2(2+t)^2/(1+t)^2\ge t^2$.
If $gs<K+4$, then $t\le s/2<(K+4)/(2g)$, so
$gt^2/8\le(K+4)^2/32$ for $g\ge1$. The trivial probability bound by one
therefore yields

$$
\mathbb P(r_x\ge1+t)
\le\exp\{(K+4)^2/32\}e^{-gt^2/8}
\tag{4.4}
$$

in this remaining case as well.

**Lower tail.** Conditional on all other soft spins, set
$T_x=\beta\sum_{y\sim x}\phi_y+h_x$. The conditional law of $r_x$ has
density proportional to

$$
e^{-g(r^2-1)^2}\cosh(T_xr)\,\mathbf1_{r\ge0}\,dr.
\tag{4.5}
$$

Since $r\mapsto\cosh(T_xr)$ is increasing on $[0,\infty)$ for every real
$T_x$, this conditional law stochastically dominates the untilted radial law

$$
\nu_g(dr)=A_g^{-1}e^{-g(r^2-1)^2}\mathbf1_{r\ge0}\,dr.
$$

This elementary one-dimensional comparison follows, for example, by writing
the covariance of two increasing functions as the integral of the product
of their two-point differences. It needs no global stochastic domination.

For $g\ge1$, restriction to $1\le r\le1+1/(3\sqrt g)$ gives
$A_g\ge e^{-1}/(3\sqrt g)$, because
$(r^2-1)^2=(r-1)^2(r+1)^2\le9(r-1)^2\le1/g$ there. For $0\le t\le1$,

$$
\begin{aligned}
\mathbb P(r_x\le1-t)
&\le\nu_g([0,1-t])\\
&\le3e\sqrt g\int_t^\infty e^{-gu^2}\,du\\
&\le\frac{3e\sqrt\pi}{2}e^{-gt^2}.
\end{aligned}
\tag{4.6}
$$

Here $(r^2-1)^2\ge(r-1)^2$, and the Gaussian tail bound follows after
writing $u=t+v$ and dropping the nonnegative term $2gtv$. For $t>1$, the
lower-tail event is empty. Summing (4.4) and (4.6) proves (4.1), and layer-cake
integration gives (4.2). $\square$

For later use define

$$
A_p=\sqrt8\,[C_{\rm tail}\Gamma(1+p/2)]^{1/p},
\qquad \|r_x-1\|_p\le A_pg^{-1/2}.
\tag{4.7}
$$

The same argument also gives $\mathbb E\exp\{g(r_x-1)^2/16\}\le1+C_{\rm tail}$.
Indeed, integrate the tail of $(r_x-1)^2$ against the derivative of the
exponential. No independence between different amplitudes is asserted.

## 5. Approximate Ising DLR identities

Conditional on the full amplitude vector $r$, the signs form a ferromagnetic
Ising model with edge couplings $\beta r_xr_y$ and fields $h_xr_x$. For any
bounded function $F$ of signs other than $\sigma_x$,

$$
\mathbb E[\sigma_xF]
=\mathbb E\left[
F\tanh\left(\beta\sum_{y\sim x}r_xr_y\sigma_y+h_xr_x\right)
\right].
\tag{5.1}
$$

Since $\tanh$ is one-Lipschitz,

$$
\left|\mathbb E\left[
F\left\{\sigma_x-\tanh\left(\beta\sum_{y\sim x}\sigma_y+h_x\right)\right\}
\right]\right|
\le\frac{C_{\rm DLR}}{\sqrt g}\|F\|_\infty,
\tag{5.2}
$$

where one explicit choice is

$$
C_{\rm DLR}
=A_2\bigl[BD(\sqrt M+1)+H\bigr].
\tag{5.3}
$$

To see this, use

$$
\mathbb E|r_xr_y-1|
\le\mathbb E[r_x|r_y-1|]+\mathbb E|r_x-1|
\le(\sqrt M+1)A_2g^{-1/2}.
$$

This is an averaged identity against arbitrary bounded exterior sign tests.
It does not claim a bound on conditional probabilities uniformly over every
atypical exterior sign configuration. A separate exact effective-potential
construction in this session can improve the sign-specification control to
$O(1/g)$; the argument here remains self-contained and does not depend on
that construction.

## 6. Joint thermodynamic/hardening limit at a uniqueness point

**Theorem 6.1.** Let $\Lambda_j\uparrow\mathbb Z^3$ be finite free boxes,
$g_j\to\infty$, $\beta_j\to\beta\in[0,B]$, and $h=0$. Every subsequential
local limit of the sign laws of $\mu_{\Lambda_j,\beta_j,g_j,0}$ is a
nearest-neighbor Ising DLR state at inverse temperature $\beta$.

If the Ising DLR state at $\beta$ is unique, the full sequence of sign laws
converges locally to it. The soft-spin laws have the same local limit and all
their fixed local polynomial moments converge as well.

**Proof.** The space $\{-1,1\}^{\mathbb Z^3}$ is compact; signs outside the
finite box can be filled in arbitrarily for the compactness argument. For a
fixed site $x$ and a bounded exterior cylinder function $F$, the entire
support and all neighbors of $x$ lie in $\Lambda_j$ eventually. The error in
(5.2) tends to zero, and replacing $\beta_j$ by $\beta$ costs at most
$D|\beta_j-\beta|\|F\|_\infty$. Hence every limit $\mu$ satisfies

$$
\mathbb E_\mu[\sigma_x\mid\sigma_y:y\ne x]
=\tanh\left(\beta\sum_{y\sim x}\sigma_y\right).
\tag{6.1}
$$

The extension from cylinder functions to bounded functions of all exterior
signs follows by the monotone class theorem. The strictly positive one-site
conditional probabilities in (6.1) determine the finite-volume Ising
specification: conditional on the complement of a finite set, the ratios of
weights of configurations differing by one spin agree with the Ising ratios,
and the single-spin-flip graph on that finite set is connected. Thus $\mu$ is
an Ising DLR state.

Uniqueness identifies all subsequential limits. Equation (4.2) shows that
each finite vector $\phi-\sigma$ tends to zero in every fixed $L^p$, so the
soft-spin local laws have the same limit. The uniform moments in (3.1), with
an exponent larger than the degree of any specified polynomial, give uniform
integrability; Hölder's inequality and a telescoping product also directly
show convergence of local monomials. $\square$

**Corollary 6.2 (the fixed Ising critical point).** For nearest-neighbor unit
couplings in $\mathbb Z^3$, the unique Ising state at $\beta_c^{\rm Ising}$
is the free-boundary state in `input/problem.md`. Therefore

$$
\mu^{\rm soft}_{\Lambda_j,\beta_j,g_j,0}
\ \xrightarrow[\mathrm{local}]{}\ 
\mu^{\rm f}_{\beta_c^{\rm Ising}}
\quad\text{whenever}\quad
\Lambda_j\uparrow\mathbb Z^3,\quad g_j\to\infty,\quad
\beta_j\to\beta_c^{\rm Ising}.
\tag{6.2}
$$

The external theorem [ADCS] proves the needed vanishing of spontaneous
magnetization and uniqueness at criticality; its Theorem 1.2 and subsequent
reflection-positive application cover this exact lattice model. Uniqueness
can also be deduced from the stated vanishing magnetization: the ordered
coupling of the plus and minus states has zero probability of a disagreement
at any fixed site, hence no disagreements on the countable lattice, and all
Gibbs states are stochastically between these two states.

The corollary permits the thermodynamic limit to precede hardening, provided
the soft infinite-volume measures are obtained from these free finite boxes.
For fixed $g$, local subsequences exist by (3.1); all estimates pass to them.
There is no need to assume a unique soft-spin Gibbs state. An equivalent
diagonal statement follows by approximating finitely many cylinder tests
inside sufficiently large free boxes.

**Missing critical tuning.** If one wishes to set $\beta_j=\beta_c(g_j)$,
the hypothesis $\beta_c(g_j)\to\beta_c^{\rm Ising}$ must be established
separately. Neither (6.1) nor (6.2) proves it. A family may have a small
positive order parameter at a fixed subcritical parameter which vanishes in
the hardening limit; pointwise convergence of that order parameter does not
locate its zero set.

## 7. Field-scale amplitude removal

For any deterministic summable real coefficients $\lambda_x$, Minkowski's
inequality and (4.7) imply, for $p\ge1$,

$$
\left\|\sum_x\lambda_x(\phi_x-\sigma_x)\right\|_p
\le\frac{A_p}{\sqrt g}\sum_x|\lambda_x|.
\tag{7.1}
$$

This applies in finite volume and to any free-box infinite-volume limit
obtained above. In the latter case, the sums exist in $L^p$ whenever
$\lambda\in\ell^1$, by (3.1).

For $f\in\mathcal S(\mathbb R^3)$, $0<a\le1$, and a fixed trial exponent
$\Delta\in(1/2,1)$, put

$$
X_{a,g}(f)=c\,a^{3-\Delta}\sum_x\phi_xf(ax),\qquad
Y_{a,g}(f)=c\,a^{3-\Delta}\sum_x\sigma_xf(ax).
$$

The Schwartz seminorms bound $a^3\sum_x|f(ax)|\le C_f$ uniformly in
$0<a\le1$. Therefore

$$
\|X_{a,g}(f)-Y_{a,g}(f)\|_p
\le cA_pC_f\frac{a^{-\Delta}}{\sqrt g}.
\tag{7.2}
$$

Thus $g(a)a^{2\Delta}\to\infty$ removes radial amplitudes simultaneously
for every fixed $p$ and every fixed finite list of Schwartz tests. If, for
example, $g(a)=a^{-q}$, the sufficient condition is $q>2\Delta$.

This also controls characteristic functions by

$$
\left|\mathbb E e^{i\sum_i t_iX_{a,g}(f_i)}
-\mathbb E e^{i\sum_i t_iY_{a,g}(f_i)}\right|
\le\frac{cA_1a^{-\Delta}}{\sqrt g}\sum_i|t_i|C_{f_i}.
\tag{7.3}
$$

To infer convergence of mixed moments from (7.2), assume in addition that one
of these two normalized field families has uniform moments of every fixed
order on every fixed finite test list. The other then inherits those bounds,
and the telescoping product identity with Hölder's inequality transfers all
mixed moments. Small $L^p$ differences alone do not bound products with
variables whose moments diverge.

For a fixed nonzero bump, if $\mathbb E Y_{a,g}^2\ge v_0>0$ and its fourth
and higher moments are uniformly bounded, (7.2) also transfers its normalized
fourth defect to $X_{a,g}$. This is conditional on a nondegenerate field-scale
variance and does not produce that nondegeneracy or a positive defect.

## 8. The remaining bridge and a window obstruction

The estimates separate the problem into the following distinct errors:

| Comparison | What is available here | What it does not settle |
| --- | --- | --- |
| Soft field versus its signs | (7.2), with $g\gg a^{-2\Delta}$ | The distribution of the signs |
| Soft signs versus fixed Ising local observables | (5.2), (6.2) | Uniformity for supports growing like $a^{-3}$ |
| $\beta_c(g)$ versus $\beta_c^{\rm Ising}$ | No theorem here | Critical tuning and its finite-scale effect |
| Fixed-coupling soft model versus an infrared fixed point | No theorem here | Uniformity as $g\to\infty$ |
| Candidate field versus the complete target | No theorem here | Pure-power normalization, full-law uniqueness, OS, Möbius covariance |

The separate finite-graph hardening estimate in this session has a
volume-dependent error. If it is used in a box with $N(a)$ lattice sites,
its smallness requires $N(a)/g(a)\to0$. A direct comparison of Ising
parameters $\beta_c(g)$ and $\beta_c^{\rm Ising}$ additionally costs at
most $|E|\,|\beta_c(g)-\beta_c^{\rm Ising}|$ in the unnormalized
Hamiltonian. Thus a sufficient finite-volume route also demands
$N(a)|\beta_c(g(a))-\beta_c^{\rm Ising}|\to0$, unless a better thermal
response estimate replaces this crude bound. The approximation of the
infinite-volume fields by those boxes is a further error.

There is no logical principle that supplies a compatible infrared/hardening
window from the two iterated limits. For a simple illustration, let
$P_*$ be a centered Gaussian law, $P_0$ a symmetric two-point law, and

$$
P_{a,g}=(1-w(a,g))P_*+w(a,g)P_0,
\qquad w(a,g)=\frac{a^qg}{1+a^qg},\quad q>0.
\tag{8.1}
$$

Every fixed $g$ has infrared limit $P_*$ as $a\downarrow0$, and every fixed
$a$ has hardening limit $P_0$ as $g\to\infty$, with convergence of all
moments in both statements. An infrared error tending to zero requires
$a^qg\to0$, whereas hardening requires $a^qg\to\infty$. This example is
only a counterexample to an interchange inference; it is not a counterexample
to the Ising problem or evidence that its actual windows conflict.

The strongest next target is a scale-dependent response estimate for the
small effective sign perturbation, after tuning its thermal component. Such
an estimate would act directly on the gap left by (6.2) and (7.2). A bound on
unscaled local conditional probabilities, by itself, is insufficient at a
critical point where long-range responses can accumulate.

## Source

[ADCS] Michael Aizenman, Hugo Duminil-Copin, and Vladas Sidoravicius,
*Random Currents and Continuity of Ising Model's Spontaneous Magnetization*,
Communications in Mathematical Physics **334**, 719–742 (2015).
[arXiv:1311.1937v3](https://arxiv.org/abs/1311.1937v3),
[DOI](https://doi.org/10.1007/s00220-014-2093-y),
[author PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf).
Theorem 1.2 gives uniqueness under its long-range-order criterion; the
reflection-positive application covers the nearest-neighbor $\mathbb Z^3$
model. It supplies the critical uniqueness input in Section 6 only. The
finite-graph radial and approximate-DLR estimates above are derived here.
