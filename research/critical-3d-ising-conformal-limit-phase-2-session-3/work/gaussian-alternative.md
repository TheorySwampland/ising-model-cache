# A quantitative Gaussian alternative from one compact positive probe

Date: 2026-10-29 UTC. Research baseline:
ising-model-cache/main@56d8b6748f6528c962bb6f63b45124b61c485f04.
Status: author derivation, without independent review or a publication-novelty claim.

## 1. Result and provenance

Use the original critical nearest-neighbor zero-field free Ising state
on \(\mathbb Z^3\), and exactly the normalization of
[field-interface.md](field-interface.md). Fix a nonzero
\(f\ge0\) in \(C_c^\infty(\mathbb R^3)\), and set

\[
 M_R(g)=\sum_x g(x/R)\sigma_x,\qquad
 V_R=E M_R(f)^2,\qquad b_R=V_R^{-1/2},\qquad
 \Psi_R(g)=b_RM_R(g),\qquad
 B_R=-\kappa_4(\Psi_R(f)).
 \tag{GA1}
\]

The same \(b_R\) is used for every probe. All statements below are
uniform over sufficiently large real \(R\), without an exponent or
regular-variation assumption.

There is a fixed separable negative Hermite Hilbert space
\(\mathcal H\), continuously included in \(\mathcal S'(\mathbb R^3)\),
in which \(\mu_R=\mathcal L(\Psi_R)\) is supported. Let \(\gamma_R\)
be the centered Gaussian law in that space with **exactly the
covariance of \(\Psi_R\) at the same \(R\)**. No covariance convergence
is assumed. Define

\[
 d_{\mathrm{BL},\mathcal H}(\mu,\gamma)
 =\sup_{\substack{|F|\le1\\ \operatorname{Lip}_{\mathcal H}F\le1}}
       \left|\int F\,d\mu-\int F\,d\gamma\right|.
 \tag{GA2}
\]

**Quantitative theorem.** There are \(b_0>0,C<\infty\), depending only
on the fixed choices in this note, such that, whenever \(B_R\le b_0\),
with \(L_R=\log(1/B_R)\),

\[
 \boxed{\quad
 d_{\mathrm{BL},\mathcal H}(\mu_R,\gamma_R)
 \le C\,\frac{\log L_R}{L_R}.
 \quad}
 \tag{GA3}
\]

For every fixed \(p\ge1\), the Wasserstein distance for the Hilbert
norm satisfies

\[
 \boxed{\quad
 W_{p,\mathcal H}(\mu_R,\gamma_R)
 \le C_p\left(\frac{\log L_R}{L_R}\right)^{1/p}
               \sqrt{\log L_R}.
 \quad}
 \tag{GA4}
\]

In particular \(W_{2,\mathcal H}\le C\log L_R/\sqrt{L_R}\).
The metric in GA3 is bounded-Lipschitz distance on a specified Hilbert
space; it is not total variation. No uniform ellipticity of a
finite-dimensional covariance matrix is needed. The rates are
deliberately conservative.

There is also a finite-cylinder estimate uniform over arbitrary
physical placements and a quantitative range of relative physical scales;
see GA13--GA15. This keeps the same normalization even when the
probes move or their supports are mutually separated.

The qualitative assertion that small Binder deficit for one
positive probe makes the whole field Gaussian is **already in the
repository**. The positive fourth-root triangle inequality and
compact-probe domination are in [O1--O2]; all-order signed cumulant
control and the \(B^{-1/4}\) complex-source radius are in [O3].
The qualitative whole-field bounded-Lipschitz comparison with exact
prelimit covariance is LY20 of [O4]. Their proofs and relevant
statements were read. Sections 2--3 below record their interface at
the present compact-\(f\) variance normalization. The additional
result here is the explicit full-field metric modulus GA3--GA4,
including its dimension dependence and a proved transport
conversion. No claim is made that the generic Gaussian converse is
new.

## 2. The positive-source input and uniform domination

For a nonnegative summable lattice source \(a\), write

\[
 v(a)=\|M_a\|_2,\qquad
 Q(a)=\big[-\kappa_4(M_a)\big]^{1/4},\qquad
 M_a=\sum_xa_x\sigma_x.
 \tag{GA5}
\]

Both functions are monotone on the nonnegative cone, homogeneous,
subadditive and invariant under integer translations in the
infinite-volume state. For \(v\), these follow from \(G\ge0\) and the
\(L^2\) triangle inequality. Here is the specific input behind the
less elementary assertion for \(Q\).

Ding--Song--Sun, Corollary 1.3 [P1], gives, on every finite
ferromagnetic graph,
\(\operatorname{Cov}_h(\sigma_a,\sigma_b)\le G_{ab}\) for every real
external field \(h\). For a signed vector \(r\), differentiate twice
at the maximum \(h=tr,\ t=0\). It follows that

\[
 D^{ab}_{ij}=-\kappa_4(\sigma_i,\sigma_j,\sigma_a,\sigma_b)
 \quad\hbox{satisfies}\quad D^{ab}\succeq0.
 \tag{GA6}
\]

This is the deduction proved in [O1]. Repeated marks are included.
For \(P(a)=-\kappa_4(M_a)\), \(a\ge0\), its Hessian in a signed
direction \(r\) is
\(12\sum_{k,l}a_ka_l\,r^{\mathsf T}D^{kl}r\ge0\).
Thus \(P\) is convex on the positive cone. Its unit sublevel set is
convex and \(P\) has degree four, so its gauge \(Q=P^{1/4}\) is
subadditive there: normalize \(a,b\) by \(Q(a),Q(b)\), take the
corresponding convex combination, and multiply by \(Q(a)+Q(b)\).
Monotonicity uses the nonnegative four-point deficit kernel.
Furthermore \(P(a)\ge2\sum_xa_x^4\), so a nonzero positive source has
positive \(Q\). Finite-source, free-volume, then summable-source
limits preserve these conclusions. They do not define a norm on
arbitrary signed sources.

Fix an integer \(s>3\), and put
\(q_s(g)=\sup_u(1+|u|)^s|g(u)|\).
Choose \(a_*>0\) and a cube on which \(f\ge a_*\). At every
sufficiently large \(R\), an integer translate \(t_R+Q_{m_R}\),
\(Q_m=\{0,\ldots,m-1\}^3\), lies in the dilated cube, with
\(cR\le m_R\le CR\). Tile the lattice by \(Q_{m_R}+m_Rk\), and set

\[
 d_{R,k}(g)=\sup_{x\in Q_{m_R}+m_Rk}|g(x/R)|.
\]

On that tile,
\(a_*^{-1}f_R(x-m_Rk+t_R)\ge1\). Consequently

\[
 |g_R|
 \le a_*^{-1}\sum_k d_{R,k}(g)\,
                 \tau_{m_Rk-t_R}f_R,\qquad
 \sum_kd_{R,k}(g)\le C_{f,s}q_s(g).
 \tag{GA7}
\]

The second bound follows by summing \((1+|k|)^{-s}\); the physical
tile sides lie in a fixed positive compact interval. The envelope
is summable, and finite partial sums followed by an \(\ell^1\)
limit justify use of the triangle inequalities. With \(A=A_{f,s}\),

\[
 \boxed{\quad
 v(b_R|g_R|)\le A q_s(g),\qquad
 Q(b_R|g_R|)\le A q_s(g) B_R^{1/4}.
 \quad}
 \tag{GA8}
\]

This is the compact-\(f\) version of SD3--SD4 [O3], using the same
positive bump argument as [O2] and FI2--FI4. The envelope uses exact
integer translations; it has no \(R^{-1}\) translation remainder.

### 2.1 Arbitrarily placed probes and relative physical scales

The construction retains a useful bound which the weighted seminorm
of a translated test would obscure. Put

\[
 g_{t,\ell}(u)=g((u-t)/\ell),\qquad t\in\mathbb R^3,\quad\ell>0.
\]

Uniformly in \(t,\ell,R\),

\[
 \sum_kd_{R,k}(g_{t,\ell})
 \le C_{f,s}(1+\ell)^3q_s(g).
 \tag{GA9}
\]

To prove it, choose a tile nearest \(t\). Apart from a bounded number
of neighboring tiles, the distance from \(t\) to a tile at lattice
offset \(j\) is at least \(c(|j|_\infty-2)_+\). Hence its supremum
is at most
\(q_s(g)[1+c(|j|_\infty-2)_+/\ell]^{-s}\).
Summing shells bounds the sum by \(Cq_s(g)(1+\ell)^3\).
In particular there is no dependence on the physical center,
including a center which moves arbitrarily far with \(R\).

Thus GA8 remains true for \(g_{t,\ell}\) with \(q_s(g)\) replaced by
\((1+\ell)^3q_s(g)\). This uniformity is an envelope consequence of
the inherited triangle inequalities, rather than a separate
interaction lower bound. It concerns the common \(b_R\); it does not
standardize each moving probe by its own possibly small variance.

## 3. All-order cumulants and the characteristic-function estimate

For a nonnegative source \(a\), the Lee--Yang theorem and Newman's
product representation [P2] give

\[
 E e^{zM_a}
 =e^{\gamma_a z^2/2}\prod_j(1+\alpha_{j,a}z^2),
 \qquad\gamma_a,\alpha_{j,a}\ge0,\qquad
 Q(a)^4=12\sum_j\alpha_{j,a}^2.
\]

For \(n=2m\ge4\), differentiating the logarithm yields

\[
 |\kappa_n(M_a)|
 =\frac{n!}{m}\sum_j\alpha_{j,a}^m
 \le\frac{n!}{m}\,12^{-n/4}Q(a)^n.
 \tag{GA10}
\]

The last step is the \(\ell^m\)-to-\(\ell^2\) inequality for \(m\ge2\).
The Gaussian factor contributes nothing at these orders. Apply the
finite-source result first and pass to the free state and summable
sources; moments and generating functions converge on compact
complex sets since a fixed summable spin source is bounded.

For positive sources, polarization uses

\[
 \kappa_n(M_{a_1},\ldots,M_{a_n})
 =\frac1{n!}\sum_{S\subseteq[n]}(-1)^{n-|S|}
                  \kappa_n\!\left(M_{\sum_{i\in S}a_i}\right).
\]

Use subadditivity of \(Q\), then decompose each signed source into
its positive and negative parts. The subset sum and the signed
expansion each cost at most \(2^n\); \(n^n\le e^n n!\).
GA8 therefore gives a constant \(K=4eA12^{-1/4}\), independent of
order, scale and tests, such that

\[
 \boxed{\quad
 |\kappa_{2m}(\Psi_R(g_1),\ldots,\Psi_R(g_{2m}))|
 \le\frac{(2m)!}{m}K^{2m} B_R^{m/2}
                          \prod_{i=1}^{2m}q_s(g_i),
 \qquad m\ge2.
 \quad}
 \tag{GA11}
\]

Odd cumulants vanish by spin flip. This reproduces SD9--SD11 [O3]
at GA1's normalization. It is a bound for signed slots; it asserts
no Lee--Yang zero location or alternating cumulant sign for a
signed source. The order-uniform factorial is needed below.

For a finite collection \(g_1,\ldots,g_k\), let
\(X=(\Psi_R(g_1),\ldots,\Psi_R(g_k))\), and let \(Y\) be the centered
Gaussian vector with exactly its covariance. For real \(t\), put
\(r(t)=\sum_i|t_i|q_s(g_i)\) and \(u=K^2r(t)^2\sqrt{B_R}\).
The cumulant series, initially the logarithm near zero, has remainder

\[
 \left|\log E e^{i t\cdot X}
           +\tfrac12\operatorname{Var}(t\cdot X)\right|
 \le\sum_{m\ge2}\frac{u^m}{m}
 \le\frac{u^2}{2(1-u)}\qquad(u<1).
 \tag{GA12}
\]

For precision, form the same series in complex source coefficients.
It converges locally uniformly on the connected region \(u<1\).
Its exponential agrees with the entire generating function near
zero and hence everywhere in that region by the identity theorem.
This proves the existence of the displayed logarithm and justifies
GA12 without a signed-source Lee--Yang premise. This is the argument
of SD14--SD16.

When \(u\le1/2\), the remainder is at most \(1/4\), and
\(|e^z-1|\le e^{|z|}|z|\). Therefore

\[
 \left|E e^{i t\cdot X}-E e^{i t\cdot Y}\right|
 \le C B_R\,r(t)^4.
 \tag{GA13}
\]

By GA9, the same assertion holds for probes
\(g_{i,t_i,\ell_i}\), with arbitrary centers \(t_i\), after replacing
\(r\) by

\[
 \mathfrak r(\theta)
 =\sum_i|\theta_i|(1+\ell_i)^3q_s(g_i).
 \tag{GA14}
\]

The constants remain uniform in all centers and relative scales. For a
fixed number of fixed base probes, a scale-dependent dilation bound
\(\ell_i\le\Lambda_R\) thus gives a uniform characteristic-function
error tending to zero on bounded coefficient sets whenever

\[
 B_R(1+\Lambda_R)^{12}\longrightarrow0.
 \tag{GA15}
\]

For example \(\Lambda_R=o(B_R^{-1/12})\) is sufficient. Covariances
may still vary or grow in this statement; a limiting Gaussian law
for these expanding probes would also require covariance control.
For bounded relative scales, the estimate is uniform over all
placements, including arbitrarily separated supports.

## 4. A fixed Hilbert space with uniform Gaussian tails

Enumerate the real Hermite basis \((h_j)_{j\ge1}\) in increasing
eigenvalue \(\lambda_j\) of \(1-\Delta+|u|^2\) in dimension three.
Thus \(\lambda_j\asymp j^{1/3}\). As in FI8, choose an integer \(m_0\)
such that \(q_s(h_j)\le C\lambda_j^{m_0}\), and set

\[
 \alpha=m_0+5,\qquad e_j=\lambda_j^{-\alpha}h_j,\qquad
 \|\zeta\|_{\mathcal H}^2
       =\sum_{j\ge1}|\zeta(e_j)|^2.
 \tag{GA16}
\]

This coefficient space is a separable negative Hermite Hilbert
space. Its inclusion into the strong Schwartz dual is continuous:
the pairing with \(g\in\mathcal S\) is bounded by the Hilbert norm
times \((\sum_j\lambda_j^{2\alpha}|(g,h_j)|^2)^{1/2}\), a continuous
Schwartz seminorm, uniformly on bounded subsets of \(\mathcal S\).
Here \(e_j\) are coordinate tests; \(P_k\) below means truncation of
the corresponding first \(k\) coordinates of a distribution.

Let \(a_j=q_s(e_j)\). The physical dimension enters explicitly in
the estimates

\[
 a_j\le Cj^{-5/3},\qquad
 \sum_ja_j^2<\infty,\qquad
 \sum_{j>k}a_j^2\le Ck^{-7/3}.
 \tag{GA17}
\]

FI6--FI7, which follow from GHS for positive sources and GKS
absolute-source domination, imply
\(\|\Psi_R(g)\|_p\le C\sqrt p\,q_s(g)\) for \(p\ge2\).
Minkowski in \(L^{p/2}\) now gives

\[
 \left\|\,\|\Psi_R\|_{\mathcal H}\,\right\|_p
 \le\left(\sum_j\|\Psi_R(e_j)\|_p^2\right)^{1/2}
 \le C\sqrt p.
 \tag{GA18}
\]

In particular the covariance operator in \(\mathcal H\) is positive
and trace class, and so defines a centered Gaussian Borel law
\(\gamma_R\). Its coordinate covariance is that of \(\Psi_R\), and
continuity of all Schwartz evaluations makes the covariance exact
for every pair of Schwartz tests. Gaussian scalar moment bounds
give GA18 for \(Z_R\sim\gamma_R\) as well.

Expanding the exponential and using GA18 at \(p=2n\) proves, for some
\(c,C>0\),

\[
 \sup_R\left\{
 E e^{c\|\Psi_R\|_{\mathcal H}^2}
       +E e^{c\|Z_R\|_{\mathcal H}^2}\right\}\le C.
 \tag{GA19}
\]

Indeed the \(n\)-th term is at most
\(c^n(C\sqrt{2n})^{2n}/n!\), and \(n!\ge(n/e)^n\) makes this a
convergent geometric majorant when \(c\) is small. The coordinate
tail also satisfies

\[
 E\|\Psi_R-P_k\Psi_R\|_{\mathcal H}
       +E\|Z_R-P_kZ_R\|_{\mathcal H}
 \le Ck^{-7/6}\le C/k.
 \tag{GA20}
\]

These tails, together with bounded finite-dimensional second
moments, imply tightness of both families in \(\mathcal H\).
One can choose successive cutoffs so that the tail beyond the
\(j\)-th cutoff is at most \(1/j\) outside a set of arbitrarily small
total probability; the resulting closed bounded-coordinate,
vanishing-tail set is compact in \(\ell^2\). Thus norm tightness
does not rest on a bounded Hilbert second moment alone.

## 5. The dimension-explicit Fourier comparison

Let \(X_k=(\Psi_R(e_1),\ldots,\Psi_R(e_k))\) and
\(Y_k=(Z_R(e_1),\ldots,Z_R(e_k))\). Cauchy--Schwarz and GA17 give

\[
 q_s\!\left(\sum_{j=1}^kt_je_j\right)
 \le\left(\sum_ja_j^2\right)^{1/2}|t|
 \le C_0|t|,
\]

with \(C_0\) independent of \(k\). Applying GA12 to this single real
source, there are constants \(c_0,C>0\), independent of \(k,R\),
such that, with \(T=c_0B_R^{-1/4}\),

\[
 |\varphi_{X_k}(t)-\varphi_{Y_k}(t)|
 \le C B_R|t|^4\quad(|t|\le T).
 \tag{GA21}
\]

Globally the left side is at most two. Choosing \(c_0\) small ensures
the \(u\le1/2\) condition; no covariance inverse is used.

Add an independent standard \(k\)-dimensional Gaussian multiplied
by \(\eta=k^{-3/2}\) to each vector. For any test in GA2, this
smoothing changes the comparison by at most
\(2\eta E|N_k|\le2/k\). The smoothed laws have densities \(p_\eta\)
and \(q_\eta\). Fourier inversion, GA21 and the global bound two
give

\[
 \begin{split}
 \|p_\eta-q_\eta\|_\infty
 &\le (2\pi)^{-k/2}\eta^{-k}
 \left[
    C B_R\,k(k+2)\eta^{-4}
       +2\Pr\{|N_k|>\eta T\}
 \right],\\
 \Pr\{|N_k|>\eta T\}
 &\le2^{k/2}\exp(-\eta^2T^2/4).
 \end{split}
 \tag{GA22}
\]

The first line uses
\(E|N_k|^4=k(k+2)\) after integrating the quartic over all Fourier
space; extending that term outside \(|t|\le T\) only enlarges it.
The second follows from
\(E\exp(|N_k|^2/4)=2^{k/2}\) and Markov's inequality.

Integrate the density difference over the ball \(|x|\le\sqrt{k}\).
Its volume is at most \((2\sqrt{k})^k\). Outside this ball, the two
probabilities sum to at most

\[
 \frac{E|X_k|^2+E|Y_k|^2+2\eta^2k}{k}\le C/k
\]

by GA18 and independence of the smoothing noise. Combining these
bounds, and absorbing the explicit \(2^{k/2}\) into a constant to
the power \(k\), gives

\[
 \boxed{\quad
 d_{\mathrm{BL},\mathbb R^k}
       (\mathcal L(X_k),\mathcal L(Y_k))
 \le \frac Ck+
       (Ck^2)^k\left[
           C B_Rk^8+C\exp\!\left(-\frac{cB_R^{-1/2}}{k^3}\right)
                \right].
 \quad}
 \tag{GA23}
\]

Every \(C,c\) in GA23 is independent of the projection dimension
\(k\). In particular the density comparison has not silently treated
the volume or the smoothing normalizer as dimension independent.
Using GA20 adds at most \(C/k\) to compare the full Hilbert laws.

Write \(L=\log(1/B_R)\) and choose
\(k=\lfloor L/(16\log L)\rfloor\), for \(L\) sufficiently large.
The logarithm of the first bracket contribution in GA23 is at most

\[
 -L+8\log k+k(\log C+2\log k)+\log C\le -L/2.
\]

For the second it is at most
\(k(\log C+2\log k)+\log C-ce^{L/2}/k^3\), also at most \(-L/2\)
for all sufficiently large \(L\). Meanwhile
\(k^{-1}\le C\log L/L\). This proves GA3.

## 6. A transport conversion with its exponent proved

This section proves the implication used for GA4, rather than
replacing a Hilbert metric by a stronger one without an estimate.
Suppose \(\mu,\gamma\) satisfy the uniform exponential moment in
GA19 and \(\delta=d_{\mathrm{BL},\mathcal H}(\mu,\gamma)\le1/2\).
Equip \(\mathcal H\) with the bounded metric
\(d_1(x,y)=\min\{1,\|x-y\|_{\mathcal H}\}\).
Kantorovich--Rubinstein duality on this Polish metric space [P3]
implies

\[
 \inf_{\pi\in\Pi(\mu,\gamma)}E_\pi d_1(X,Y)\le\delta.
 \tag{GA24}
\]

Indeed a \(1\)-Lipschitz function for \(d_1\), after subtracting its
value at zero, has absolute value at most one and is \(1\)-Lipschitz
for the Hilbert norm. It is therefore an admissible GA2 test.
The bounded metric makes all first-moment hypotheses automatic.
One can use a coupling within any \(\varepsilon>0\) of the infimum;
no attainment claim is needed.

For every coupling let \(D=\|X-Y\|_{\mathcal H}\). GA19 and
\(D\le\|X\|+\|Y\|\) imply, uniformly over couplings,
\(\Pr(D>t)\le C e^{-ct^2}\). Integrating this tail gives, for fixed
\(p\ge1\) and \(A\ge1\),

\[
 E[D^p\mathbf1_{\{D>A\}}]\le C_p e^{-c_pA^2}.
\]

For clarity, integration gives
\(A^p\Pr(D>A)+\int_A^\infty pt^{p-1}\Pr(D>t)\,dt\);
polynomial factors are absorbed by reducing \(c_p\).
On \(D\le A\), \(D^p\le A^p\min(1,D)\).
Use a coupling from GA24 and then let \(\varepsilon\downarrow0\):

\[
 W_{p,\mathcal H}(\mu,\gamma)^p
 \le A^p\delta+C_pe^{-c_pA^2}.
\]

Taking \(A\) of order \(\sqrt{\log(e/\delta)}\) proves

\[
 \boxed{\quad
 W_{p,\mathcal H}(\mu,\gamma)
 \le C_p\,\delta^{1/p}\sqrt{\log(e/\delta)}.
 \quad}
 \tag{GA25}
\]

The zero-distance case is immediate. This uses bounded-metric
transport duality directly, not an unproved bounded-Lipschitz to
Prokhorov or total-variation conversion. Substitution of GA3 in
GA25 proves GA4, since the right side is increasing for sufficiently
small positive \(\delta\) and
\(\log(eL/\log L)\le C\log L\). For each fixed \(p\), enlarging
\(C_p\) covers any remaining interval \(0<B_R\le b_0\), using
the uniform \(p\)-th moments in GA18.

## 7. What this settles, and what still needs a 3D input

On any unbounded scale set, \(B_R\to0\) forces the whole field to be
close to its exact-covariance Gaussian comparison in GA3--GA4.
Every actual field tangent on that scale set is Gaussian. It is
nonzero, since FI9 passes \(\operatorname{Var}\Psi_R(f)=1\) to the
limit. Conversely a Gaussian field tangent forces \(B_R\to0\) on
its convergent subsequence by fourth-moment convergence. Hence every
tangent on a scale set is Gaussian if and only if \(B_R\to0\) there.
This qualitative alternative is the inherited converse, now equipped
with a uniform nonlinear field-metric rate.

The present argument supplies no exclusion of the Gaussian side.
The specific two-point inputs under consideration do not provide
such an exclusion:

- The infrared bound gives \(G(x)\le C|x|^{-1}\) in dimension three.
- Duminil-Copin--Panis [P4], Theorem 1.3, proves
  \(G(ne_1)\ge c/[\chi_{4n}+n\sum_{k\le4n}(k+2)G(ke_1)]\).
  Their Theorem 1.5 gives \(\eta\le1/2\) if that exponent exists.
- Their Theorem 1.8 gives divergence of the critical bubble, with
  the quantitative lower bound \(B^{\mathrm{bub}}_{16n}{}^2
  \ge c\log n\) in Remark 1.9.

To check precisely the information content of these inputs, a
long-distance power \(G(x)\asymp |x|^{-\rho}\) with
\(1\le\rho\le3/2\) respects them at the level of powers. The
denominator in the displayed lower bound has order \(n^{3-\rho}\),
so its restriction is \(n^{-\rho}\gtrsim n^{\rho-3}\), or
\(\rho\le3/2\). The corresponding bubble grows as
\(n^{3-2\rho}\) below \(3/2\), and as \(\log n\) at \(3/2\).

These powers are compatible with Gaussian covariance
distributions: \(C_\rho(x)=c|x|^{-\rho}\) has nonnegative spectral
density proportional to \(|k|^{\rho-3}\). This is locally
integrable at \(k=0\), has polynomial growth, and defines a
Gaussian tempered field. Even reflection positivity does not
separate these examples: for \(1<\rho\le3/2\), with
\(a=(3-\rho)/2\in[3/4,1)\),

\[
 (|k|^2)^{-a}
 =\frac{\sin(\pi a)}{\pi}
       \int_0^\infty\frac{t^{-a}}{|k|^2+t}\,dt.
 \tag{GA26}
\]

The integral is evaluated by \(t=|k|^2v\) and the beta integral.
It is a positive mixture of massive Gaussian free-field
covariances. Their reflection positivity follows, after Fourier
transform in the transverse coordinates, from the positive kernel
\(e^{-\omega(s+t)}/(2\omega)\) on positive times; positive mixtures
preserve this property. The endpoint \(\rho=1\) is the massless
Gaussian free field. This is only a compatibility calculation for
the listed covariance constraints. These Gaussian fields are not
claimed to be scaling limits or counterexamples for the original
nearest-neighbor Ising model.

Thus a positive Binder floor, or an equivalent positive original
current interaction floor, is still required to select the
non-Gaussian alternative. Neither bubble divergence nor a
conditional bound on \(\eta\) supplies it. This note establishes no
unique covariance, fixed-power normalization, all-scale field-law
uniqueness or conformal limit. Its forward use is sharper: if a
geometric argument were to make this one \(B_R\) small, its
consequences would extend uniformly to separated moving probes and
to the entire field with GA3--GA4's explicit errors.

## Sources

All historical repository imports below are pinned to
ising-model@ad44e35149b82033b1705c47aabe30227b469c73. The files were
read as proof sources, rather than inferred from navigation labels.

- **[O1]** [fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md),
  blob 0737ca3d32e3fbb2078b86e61830b2560bdb92c7.
  Rooted fourth-cumulant PSD from arbitrary-field domination and
  the positive-source fourth-root triangle inequality.
- **[O2]** [defect-norm-spatial-converse.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/defect-norm-spatial-converse.md),
  blob 89bc6c8a1a0dd6f2861d02f077dff9ab9f1bd7bf.
  Compact positive source domination and the spatial Gaussian
  converse.
- **[O3]** [schwartz-defect-tangent.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/schwartz-defect-tangent.md),
  blob 27ef8230523c78b41ca443801188119f90d42d78.
  SD3--SD11 provide the uniform envelope and signed all-order
  cumulants; SD14--SD17 provide the complex-source radius and
  exact-prelimit-covariance expansion.
- **[O4]** [lee-yang-history-criterion.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/lee-yang-history-criterion.md),
  blob d52eeb0590d7eadca6c9d28e588f1c6ee11d5e0a.
  LY20 and Section 6 already give qualitative whole-field
  bounded-Lipschitz comparison and the Gaussian alternative.
- **[P1]** Jian Ding, Jian Song and Rongfeng Sun,
  *A New Correlation Inequality for Ising Models with External
  Fields*, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
  Corollary 1.3, equation (1.4). Its arbitrary-real-field scope is
  essential for GA6.
- **[P2]** Charles M. Newman, *Inequalities for Ising Models and
  Field Theories which Obey the Lee--Yang Theorem*, Communications
  in Mathematical Physics 41 (1975), 1--9,
  [primary paper PDF](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf),
  Theorem 1 and Proposition 2. The positive-source product and its
  Gaussian factor give GA10.
- **[P3]** Cédric Villani, *Optimal Transport: Old and New*,
  Springer (2009), [DOI](https://doi.org/10.1007/978-3-540-71050-9),
  Theorem 5.10 and Particular Case 5.16, equation (5.11).
  Only Kantorovich--Rubinstein duality on a Polish space with a
  bounded metric is used.
- **[P4]** Hugo Duminil-Copin and Romain Panis,
  *New lower bounds for the (near) critical Ising and
  \(\varphi^4\) models' two-point functions*,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
  equation (1.6), Theorems 1.3, 1.5 and 1.8, and Remark 1.9.
