# A quantitative critical shift from Gaussian comparison and edge transport

Date: 2026-10-28 (America/Los_Angeles). Status: author exploration with complete derivations below and identified published comparison inputs; not independently reviewed. The results concern the exact quartic family of this unit. They do not identify its infrared fixed point or prove the original conformal-limit proposition.

## 1. Results and conventions

**Third-batch continuation.** [critical-boundary-comparison.md](critical-boundary-comparison.md), BC4 and BC35, now proves the stronger two-sided rate \(\lvert\beta_c(g)-\beta_I\rvert=O(g^{-1})\) by comparison uniform over every FK edge record. Its method uses bounded-degree radial prefactors and fixed-order physical-moment factors. The explicit Gaussian/Wells bounds and the all-order Bernoulli-Wells obstruction below remain valid; that obstruction does not rule out the new FK comparison.

On a finite free graph of maximum degree at most \(D\), use the positive log weight

\[
 \beta\sum_{\{x,y\}\in E}\phi_x\phi_y
 -g\sum_x(\phi_x^2-1)^2.
 \tag{CQ1}
\]

Each unoriented edge is counted once. On \(\mathbb Z^3\), \(D=6\). Write \(\beta_I=\beta_c^{\rm Ising}\), with the same edge convention, and define both critical parameters through divergence of the free zero-field susceptibility, as in [DP, (1.3)].

The previous [critical-temperature.md](critical-temperature.md) proved qualitative convergence and an upper bound for \(\beta_c(g)\), leaving the quantitative lower bound open. This note supplies it. Put

\[
 v_g=\frac1{8g},\qquad A_g=1+v_g,\qquad
 b_I=D\beta_I,\qquad c_I=\frac{D\beta_I}{\tanh\beta_I}.
 \tag{CQ2}
\]

**Theorem CQ.** If \(g\ge1\) and \(c_Iv_g<1\), then

\[
 \boxed{\displaystyle
 \beta_c(g)\ge
 \beta_I\frac{(1-b_Iv_g)(1-c_Iv_g)}{(1+v_g)^2}.}
 \tag{CQ3}
\]

In particular,

\[
 (\beta_I-\beta_c(g))_+
 \le \frac{\beta_I(2+b_I+c_I)}{8g}.
 \tag{CQ4}
\]

Combining this with the all-order Wells estimate already proved in the companion, for \(g\ge64\) and the preceding lower-bound conditions,

\[
 \boxed{\displaystyle
 \beta_I\frac{(1-b_I/(8g))(1-c_I/(8g))}{(1+1/(8g))^2}
 \le\beta_c(g)\le
 \frac{\beta_I}{1-\log(2g)/(2g)}.}
 \tag{CQ5}
\]

Thus \(|\beta_c(g)-\beta_I|=O(\log g/g)\). The lower displacement has the stronger one-sided \(O(g^{-1})\) bound CQ4. Neither the sign of the shift nor an asymptotic coefficient is determined. Section 7 shows why replacing the existing all-order Wells margin by \(C/g\), for fixed \(C\), cannot work uniformly: sufficiently high odd shifted moments fail that condition.

The central new finite-volume result is an upper comparison of **all spin monomials** with a solvable Gaussian enlargement of an Ising model, followed by transport of every generated long edge to the original nearest-neighbor edges. All constants below are independent of the number of vertices. No critical exponent or correlation-length asymptotic is used.

## 2. An upper Wells comparison that retains the unbounded tails

Let \(\rho_g(dx)\propto e^{-g(x^2-1)^2}dx\). Define \(\nu_g\) as the law of

\[
 X=A_g\sigma+\eta,
 \qquad \mathbb P(\sigma=\pm1)=\tfrac12,
 \qquad \eta\sim N(0,v_g),
 \tag{CQ6}
\]

with \(\sigma,\eta\) independent. We will prove

\[
 \rho_g\preceq_W\nu_g\qquad(g\ge1).
 \tag{CQ7}
\]

This compares the original continuous fields, not only their signs.

### 2.1 A radial likelihood-ratio criterion

Let \(\rho,\nu\) be two even laws with strictly positive densities on the same symmetric interval. Suppose \(d\nu/d\rho\) is nondecreasing as a function of \(|x|\). Then \(\rho\preceq_W\nu\).

Here is the full moment argument. The Wells condition [MSW, (2.9)] asks for

\[
 \iint(x+y)^m(x-y)^n\,\nu(dx)\rho(dy)\ge0
 \tag{CQ8}
\]

for every pair of nonnegative integers \(m,n\). If \(m+n\) is odd, simultaneous sign reversal makes the integral zero. If both are even, it is pointwise nonnegative. When both are odd, symmetry under \(y\mapsto-y\) permits taking \(m\ge n\). Averaging over the independent signs of \(x,y\), and writing \(r=|x|,s=|y|\), gives the kernel

\[
 K_{m,n}(r,s)=\frac12(r^2-s^2)^n
       \big[(r+s)^{m-n}+(r-s)^{m-n}\big].
 \tag{CQ9}
\]

Its bracket is symmetric and nonnegative; the whole kernel is antisymmetric and nonnegative when \(r\ge s\). If \(f=d\nu/d\rho\) on the positive half-line, antisymmetrization rewrites CQ8 as

\[
 \frac12\iint K_{m,n}(r,s)[f(r)-f(s)]\,
              \rho_{|\cdot|}(dr)\rho_{|\cdot|}(ds)\ge0.
 \tag{CQ10}
\]

This proves every required moment inequality. The same proof applies after truncating both laws to any common interval \([-M,M]\), since their density ratio remains increasing after normalization. We will use precisely these compactly supported comparisons before removing the cutoff in Gibbs integrals.

### 2.2 The density ratio for the selected enlargement

Abbreviate \(v=1/(8g)\), \(A=1+v\). The density of CQ6 is proportional to

\[
 e^{-x^2/(2v)}\cosh(Ax/v).
\]

For \(x>0\),

\[
 \frac{d}{dx}\log\frac{d\nu_g}{d\rho_g}(x)
 =4g\big[x^3-3x+2A\tanh(Ax/v)\big].
 \tag{CQ11}
\]

The bracket is nonnegative for every \(x\ge0\) when \(g\ge1\). For \(0\le x\le1/2\), concavity of \(\tanh\) on the positive axis gives

\[
 \tanh(Ax/v)\ge2x\tanh(A/(2v))\ge\tfrac32x,
\]

because \(A/v=8g+1\ge9\) and \(\tanh(9/2)>3/4\). Hence the bracket in CQ11 is at least \(x^3+3(A-1)x\ge0\).

For \(x\ge1/2\), use \(\tanh z\ge1-2e^{-2z}\) and the exact factorization

\[
 x^3-3x+2=(x-1)^2(x+2)\ge0.
\]

The bracket is at least

\[
 (x-1)^2(x+2)+2v-4A e^{-A/v}\ge0.
 \tag{CQ12}
\]

For the last inequality, \(2A e^{-A/v}\le v\) follows from
\(e^{8g+1}\ge16g+2\), valid for \(g\ge1\). Thus the radial likelihood-ratio criterion proves CQ7, first for every common compact truncation.

### 2.3 Applying the comparison on a finite graph

Let \(K\) be the symmetric adjacency coupling matrix, \(K_{xy}=\beta\) on edges and zero otherwise, including \(K_{xx}=0\). The interaction is \(\tfrac12\phi^TK\phi\). If

\[
 s:=D\beta v<1,
 \tag{CQ13}
\]

the \(\nu_g\) Gibbs integral and every polynomial moment are finite. Indeed,

\[
 \tfrac12\phi^TK\phi\le\tfrac{D\beta}{2}\sum_x\phi_x^2,
\]

whereas the product density of \(\nu_g\) is bounded by a constant times
\(\exp[-\sum_x\phi_x^2/(2v)+(A/v)\sum_x|\phi_x|]\). The resulting quadratic coefficient is strictly negative by CQ13. Quartic confinement handles the \(\rho_g\) side without this restriction.

The compact-support Wells correlation theorem [MSW, Corollary 2.6, (2.11)] therefore applies to the common truncations. Dominated convergence at fixed graph removes the cutoff, yielding

\[
 \langle\phi_{x_1}\cdots\phi_{x_k}\rangle_{g,\beta}
 \le\langle X_{x_1}\cdots X_{x_k}\rangle_{\nu_g,\beta}
 \tag{CQ14}
\]

for every monomial, including repeated sites. No compact-support upper bound for the original \(\phi\) variables is asserted.

## 3. Exact Gaussian integration

In the enlarged system, introduce independent Ising variables \(\sigma_x\) and independent Gaussian variables \(\eta_x\), then set \(X=A\sigma+\eta\) before adding \(\tfrac12X^TKX\). Define

\[
 T=(I-vK)^{-1}=\sum_{j\ge0}v^jK^j.
 \tag{CQ15}
\]

CQ13 makes this matrix well defined. All its entries are nonnegative, and its row and column sums are at most \((1-s)^{-1}\).

Completing the Gaussian square gives the exact conditional laws

\[
 \mathbb E[X\mid\sigma]=A T\sigma,
 \qquad \operatorname{Cov}(X\mid\sigma)=vT,
 \tag{CQ16}
\]

and the exact effective sign log weight

\[
 \frac12\sigma^TQ\sigma,
 \qquad Q=A^2KT=A^2\sum_{\ell\ge1}v^{\ell-1}K^\ell.
 \tag{CQ17}
\]

The diagonal of \(Q\) contributes only a constant. Its off-diagonal entries are nonnegative. Thus its sign law is an ordinary zero-field ferromagnetic Ising model, with an explicitly summable walk expansion for all pair couplings.

If \(G_Q(x,y)=\langle\sigma_x\sigma_y\rangle_Q\), the two-point matrix of the enlargement is

\[
 G_\nu=vT+A^2T G_Q T.
 \tag{CQ18}
\]

This identity also specifies exactly which covariance and source smoothing arise in the comparison. They are not identified with those of the original soft model; CQ14 is an inequality between the two models.

## 4. Transporting a pair response along existing edges

The following elementary consequence of GKS is the mechanism that pays for every walk in CQ17 without assuming subcriticality.

### 4.1 An edge-removal identity

Consider any finite ferromagnetic Ising model and any spin monomials \(F,U,V\), where the positive log weight contains a term \(J U\) with \(J>0\). Remove just that term and use a subscript \(0\) for the resulting ferromagnetic expectation. Put \(t=\tanh J\). Reweighting by \(1+tU\) gives the exact identity

\[
\begin{aligned}
 \operatorname{Cov}_J(F,UV)
 ={}&t^{-1}\operatorname{Cov}_J(F,V)
 +\langle V\rangle_0\operatorname{Cov}_J(F,U)\\
 &-\frac{1-t^2}{t(1+t\langle U\rangle_0)}
                    \operatorname{Cov}_0(F,V).
\end{aligned}
 \tag{CQ19}
\]

For an explicit algebra check, set
\(a=\langle F\rangle_0,c=\langle U\rangle_0,d=\langle V\rangle_0,
e=\langle FU\rangle_0,f=\langle FV\rangle_0,
h=\langle FUV\rangle_0,k=\langle UV\rangle_0\).
Multiplication by \((1+tc)^2\) makes the difference of the first three terms in CQ19 equal to

\[
 -(1-t^2)(c+t^{-1})(f-ad),
\]

which is the displayed last term after cancellation.

GKS gives \(\operatorname{Cov}_0(F,V)\ge0\),
\(\operatorname{Cov}_J(F,U)\ge0\), and \(\langle V\rangle_0\le1\). Consequently,

\[
 \operatorname{Cov}_J(F,UV)
 \le\operatorname{Cov}_J(F,U)
       +t^{-1}\operatorname{Cov}_J(F,V).
 \tag{CQ20}
\]

The GKS input is the usual one for spin monomials; [MSW, Theorems 2.1–2.4 and (2.6)] recalls its Ginibre proof. All models obtained by removing the selected positive edge term remain within that class.

### 4.2 A walk sensitivity bound

Suppose every original graph edge has coupling at least \(J_0>0\), while any additional pair couplings are nonnegative. Set \(\tau=\tanh J_0\). For any graph walk
\(\gamma=(x_0,x_1,\ldots,x_\ell)\), repeated vertices and edges allowed, repeatedly use CQ20 with
\(U=\sigma_{x_i}\sigma_{x_{i+1}}\),
\(V=\sigma_{x_{i+1}}\sigma_{x_\ell}\). This gives

\[
 \boxed{\displaystyle
 \operatorname{Cov}(F,\sigma_{x_0}\sigma_{x_\ell})
 \le\sum_{i=0}^{\ell-1}\tau^{-i}
       \operatorname{Cov}(F,\sigma_{x_i}\sigma_{x_{i+1}}).}
 \tag{CQ21}
\]

The monomial identity \(UV=\sigma_{x_i}\sigma_{x_\ell}\) uses \(\sigma_{x_{i+1}}^2=1\). If an intermediate endpoint equals the final endpoint, the remaining covariance is zero. Thus no self-avoiding assumption is needed. The inequality holds at and on either side of criticality because it is finite-dimensional and uses only ferromagnetic correlation inequalities.

## 5. Summing the entire Gaussian walk interaction

Take \(J_0=A^2\beta\) and abbreviate

\[
 \tau=\tanh(A^2\beta),\qquad
 s=D\beta v,\qquad r=\frac{s}{\tau}.
 \tag{CQ22}
\]

Assume \(\beta>0\) and \(r<1\); this implies CQ13. Write the off-diagonal action in CQ17 as the nearest-neighbor coupling \(A^2\beta\) plus a nonnegative pair remainder \(R\). Every oriented length-\(\ell\) walk contributes \(A^2\beta^\ell v^{\ell-1}\); a factor \(1/2\) accounts for reversal when summing over its two endpoints. Walks whose endpoints coincide contribute constants and may be discarded.

For a fixed nearest-neighbor edge and a fixed position \(i\) in an oriented length-\(\ell\) walk, at most \(2D^{\ell-1}\) walks traverse that edge in either orientation at that position. Multiplication by the reversal factor \(1/2\) bounds its total incidence by \(D^{\ell-1}\). Apply CQ21 to each walk. In any ferromagnetic Ising model whose original edge couplings are at least \(A^2\beta\),

\[
\begin{aligned}
 \sum_{\{x,y\}}R_{xy}\operatorname{Cov}(F,\sigma_x\sigma_y)
 &\le A^2\beta\sum_{\ell\ge2}s^{\ell-1}
       \sum_{i=0}^{\ell-1}\tau^{-i}
       \sum_{e\in E}\operatorname{Cov}(F,\sigma_e)\\
 &=\delta\sum_{e\in E}\operatorname{Cov}(F,\sigma_e),
\end{aligned}
 \tag{CQ23}
\]

where \(\sigma_e\) denotes the product of spins at the edge endpoints, and

\[
 \delta=A^2\beta
       \left[\frac1{(1-s)(1-r)}-1\right].
 \tag{CQ24}
\]

The summation follows from

\[
 \sum_{\ell\ge1}s^{\ell-1}\sum_{i=0}^{\ell-1}\tau^{-i}
 =\sum_{i,j\ge0}(s/\tau)^i s^j
 =\frac1{(1-s)(1-r)}.
 \tag{CQ25}
\]

All terms are nonnegative. At a fixed finite graph the walk series converges absolutely, and CQ25 additionally bounds the sensitivity sum. No rearrangement of a conditionally convergent expansion is involved.

Now interpolate through ferromagnetic pair models

\[
 Q_t=(A^2\beta+t\delta)\,\text{nearest-neighbor edges}
                  +(1-t)R,
 \qquad 0\le t\le1.
 \tag{CQ26}
\]

Every original edge retains its baseline coupling. Differentiating any monomial expectation and using CQ23 gives

\[
 \frac{d}{dt}\langle F\rangle_{Q_t}
 =\delta\sum_{e\in E}\operatorname{Cov}_{Q_t}(F,\sigma_e)
  -\sum_{\{x,y\}}R_{xy}
                 \operatorname{Cov}_{Q_t}(F,\sigma_x\sigma_y)
 \ge0.
 \tag{CQ27}
\]

Hence every monomial correlation of the effective sign model is bounded above by the original graph's nearest-neighbor Ising correlation at

\[
 \boxed{\displaystyle
 \beta_+(g,\beta)=\frac{A^2\beta}{(1-s)(1-r)}.}
 \tag{CQ28}
\]

This is the step that replaces a susceptibility-dependent smallness condition by a direct temperature comparison.

Combining CQ14, CQ18, and CQ27 gives the volume-independent two-point envelope

\[
 \boxed{\displaystyle
 G_{g,\beta}\le
 vT+A^2T G_{I,\beta_+(g,\beta)}T
 \quad\text{entrywise on every finite free graph}.}
 \tag{CQ29}
\]

The Ising matrix on the right is for the same finite graph. In particular, for a finite free subgraph of \(\mathbb Z^3\), if \(\beta_+(g,\beta)<\beta_I\), volume monotonicity and the row-sum bounds on \(T\) imply

\[
 \sup_x\sum_yG_{g,\beta}(x,y)
 \le\frac{v}{1-s}
   +\frac{A^2}{(1-s)^2}\chi_I(\beta_+(g,\beta)).
 \tag{CQ30}
\]

Pass to free increasing-volume limits. Positivity permits summing by monotone convergence or taking the supremum over finite partial sums. Thus the soft susceptibility is finite under the displayed condition. The quartic critical susceptibility is infinite [DP, (1.3) and the critical sharp-length discussion], so such \(\beta\) is strictly below \(\beta_c(g)\).

## 6. The explicit critical lower bound and an earlier weaker certificate

The function \(u/\tanh u\) is increasing on \((0,\infty)\): its derivative has the sign of \(\sinh(2u)-2u>0\). For \(0<\beta\le\beta_I\),

\[
 s\le b_Iv,\qquad
 r=\frac{D\beta v}{\tanh(A^2\beta)}
 \le\frac{D\beta v}{\tanh\beta}
 \le c_Iv.
 \tag{CQ31}
\]

If \(c_Iv<1\), it follows that

\[
 \beta_+(g,\beta)
 \le\frac{(1+v)^2\beta}{(1-b_Iv)(1-c_Iv)}.
 \tag{CQ32}
\]

Every positive \(\beta\) strictly below the right side of CQ3 is therefore soft-subcritical by CQ30. Taking their supremum proves CQ3. To obtain CQ4, set \(b=b_I,c=c_I\) and note

\[
\begin{aligned}
 1-\frac{(1-bv)(1-cv)}{(1+v)^2}
 &=\frac{(2+b+c)v+(1-bc)v^2}{(1+v)^2}\\
 &\le(2+b+c)v.
\end{aligned}
 \tag{CQ33}
\]

The second inequality is immediate after multiplying by \((1+v)^2\): the difference is
\([2(2+b+c)-(1-bc)]v^2+(2+b+c)v^3\ge0\).

### A susceptibility-controlled certificate retained as an alternative

Before the edge-transport estimate was found, the same Gaussian comparison gave a weaker but useful general perturbation criterion. It is recorded because it applies to perturbations for which no available path budget closes.

For the effective pair model CQ17, let \(R\) be its off-diagonal remainder after removing \(A^2\beta\) nearest-neighbor coupling. Then

\[
 \sup_x\sum_y R_{xy}
 \le r_*:=\frac{A^2v(D\beta)^2}{1-D\beta v}.
 \tag{CQ34}
\]

For any finite zero-field ferromagnetic Ising model, the four-point Lebowitz inequality gives

\[
 0\le\operatorname{Cov}(\sigma_x\sigma_y,\sigma_u\sigma_v)
 \le G(x,u)G(y,v)+G(x,v)G(y,u).
 \tag{CQ35}
\]

The nonpositivity of the four-point Ursell function follows, for example, from the finite-volume current switching identity recalled in [ADC, Sections 2.1–2.2, (2.7), (2.11)]. Repeated-site cases follow directly from \(\sigma_x^2=1\), positivity, and GKS. Only the finite-graph inequality is used here; no four-dimensional conclusion is imported.

Interpolate the pair matrix as \(A^2\beta\) nearest-neighbor coupling plus \(tR\). If \(X(t)=\max_x\sum_yG_t(x,y)\), differentiation and CQ35 give the upper right Dini derivative bound

\[
 D^+X(t)\le r_*X(t)^2.
 \tag{CQ36}
\]

Indeed each row derivative is bounded by
\(\sum_uG_t(x,u)\sum_v R_{uv}\sum_yG_t(y,v)\le r_*X(t)^2\).
Therefore, with \(\chi_0=\chi_I(A^2\beta)\), if \(A^2\beta<\beta_I\) and \(r_*\chi_0<1\),

\[
 \chi_g(\beta)
 \le\frac{v}{1-s}
  +\frac{A^2\chi_0}{(1-s)^2(1-r_*\chi_0)}.
 \tag{CQ37}
\]

For the specific walk remainder CQ17, CQ30 is stronger because it gives a direct temperature displacement and does not ask for a susceptibility growth estimate near \(\beta_I\).

## 7. Why a fixed \(C/g\) all-order Wells margin fails

The existing upper critical bound uses Bernoulli lower comparison at squared amplitude \(q=1-\log(2g)/(2g)\). It is tempting to substitute \(q=1-C/g\). The following argument rules out that substitution for every fixed \(C\ge0\), along arbitrarily large \(g\).

Under \(t=\phi^2\), the unnormalized density is
\(W_g(t)=t^{-1/2}e^{-g(t-1)^2}\). Choose an odd integer \(n\) and set

\[
 g=\frac{n+2C}{2},\qquad q=1-\frac Cg,
 \qquad n=2gq.
 \tag{CQ38}
\]

As odd \(n\to\infty\), eventually \(q\ge1/2\), \(g\ge16\), and \(g^{-1/2}\le q/2\). Write the odd shifted moment as \(P-N\), where

\[
 N=\int_0^q(q-t)^nW_g(t)\,dt,
 \qquad
 P=\int_q^\infty(t-q)^nW_g(t)\,dt.
 \tag{CQ39}
\]

For \(0\le t\le g^{-1/2}\), use
\(\log(1-z)\ge-z-z^2\) for \(0\le z\le1/2\). Since \(n/q=2g\), the terms linear in \(t\) cancel, and

\[
\begin{aligned}
 n\log(q-t)-g(t-1)^2
 &\ge n\log q-g-\left(g+\frac n{q^2}\right)t^2\\
 &\ge n\log q-g-5gt^2.
\end{aligned}
 \tag{CQ40}
\]

Consequently,

\[
 N\ge2e^{-5}q^n e^{-g}g^{-1/4}.
 \tag{CQ41}
\]

For the positive side put \(u=t-q>0\), \(\delta=C/g\), and
\(F(u)=n\log u-g(u-\delta)^2\). Its unique maximum occurs exactly at \(u=1\): \(F'(1)=n-2g(1-\delta)=0\), and \(F''(u)=-n/u^2-2g\le-2g\). Hence

\[
\begin{aligned}
 P
 &\le q^{-1/2}e^{F(1)}\int_0^\infty e^{-g(u-1)^2}\,du\\
 &\le\sqrt{2\pi}\,g^{-1/2}e^{-g+2C-C^2/g}.
\end{aligned}
 \tag{CQ42}
\]

The elementary inequality \(q\log q\ge-(1-q)\) gives \(n\log q=2gq\log q\ge-2C\). Thus

\[
 P\le\sqrt{2\pi}\,e^{4C}q^n e^{-g}g^{-1/2}.
 \tag{CQ43}
\]

The ratio of CQ43 to CQ41 tends to zero. For example,

\[
 g^{1/4}>\frac{\sqrt{2\pi}}2e^{4C+5}
 \quad\Longrightarrow\quad P-N<0.
 \tag{CQ44}
\]

Therefore \(\int(\phi^2-q)^n\rho_g(d\phi)<0\) for one odd \(n\), so the all-order Wells condition fails. This does not rule out an \(O(g^{-1})\) upper critical shift by another method. It also does not prove optimality of the coefficient in the existing logarithmic margin. It shows a concrete obstruction to the proposed fixed-\(C/g\) replacement: odd moment orders of order \(g\) detect the singular endpoint of the squared-amplitude density.

## 8. A failed independent-chain replacement, and the actual resolution

A natural earlier attempt was to replace every generated pair coupling \(k\) along a length-\(\ell\) nearest-neighbor path by a separate Ising chain. Exact series reduction requires

\[
 j=\operatorname{arctanh}\big((\tanh k)^{1/\ell}\big).
\]

One can then identify each auxiliary chain spin with the original intermediate site by sending a ferromagnetic identification coupling to infinity; GKS increases original correlations. This is valid for a finite collection of chains.

It does not control the entire walk expansion CQ17. There \(k=A^2\beta^\ell v^{\ell-1}\), so for large \(\ell\), the replacement cost \(j\) approaches a positive value of order \(\beta v\), rather than retaining exponential decay in \(\ell\). The incidence of walks through an original edge grows like \(\ell D^{\ell-1}\). The resulting bound diverges at each fixed \(v>0\). Even grouping by displacement does not remove the loss caused by taking an \(\ell\)-th root.

The covariance transport CQ21 avoids that loss. It uses the positive nearest-neighbor couplings already present in the model, paying only a factor \(\tau^{-i}\) in a linear response. The original factor \(v^{\ell-1}\) remains intact and sums geometrically in CQ25. The argument is not a pointwise comparison between conditional sign kernels and is consistent with the obstruction recorded in LE29 of [local-effective-action.md](local-effective-action.md).

## 9. Consequences for the bridge and remaining limits

The previously uncontrolled thermal part of the crude finite-box action comparison now has an explicit sufficient budget. On a fixed bounded physical box with \(N(a)=O(a^{-3})\), the estimates of [finite-graph-hardening.md](finite-graph-hardening.md) give the sufficient condition

\[
 \frac{N(a)\log g(a)}{g(a)}\longrightarrow0,
 \qquad\text{in particular}\qquad
 \frac{g(a)a^3}{\log g(a)}\longrightarrow\infty.
 \tag{CQ45}
\]

This pays for both the sign hardening error and the difference between \(\beta_c(g(a))\) and \(\beta_I\). For example \(g(a)=a^{-3-\epsilon}\), any fixed \(\epsilon>0\), satisfies CQ45. The amplitudes can then be compared by the already established source estimates. This is a sufficient finite-box comparison window, not a common window with a proved soft critical infrared limit.

CQ29 may be useful away from the crude volume bound because it is a two-point envelope with explicit local smoothing. At the soft critical point, however, its comparison temperature need not be at or below \(\beta_I\); the upper model can be supercritical. Thus it does not identify critical covariance asymptotics or provide the required pure-power normalization. Correlation upper domination also does not give a lower bound on a normalized fourth cumulant.

The newly closed issue is the quantitative critical-parameter modulus. The central remaining tasks are the source-dependent response on growing scales, a compatible infrared theorem along the hardening window, a uniform non-Gaussian witness, and the fixed field normalization and conformal structure required by the original problem.

## Sources and dependency scope

- **[MSW]** J. Madrid, B. Simon, and D. R. Wells, *Comparison of Ising Models Under Change of Apriori Measure*, arXiv:2201.10128v1 (2022). [Primary PDF](https://arxiv.org/pdf/2201.10128); [version record](https://arxiv.org/abs/2201.10128v1). Used: the Wells moment definition (2.9), compact-support correlation comparison Corollary 2.6 and (2.11), and the GKS/Ginibre framework of Theorems 2.1–2.4. CQ10–CQ12 verify the comparison condition for this new Gaussian enlargement; common-cutoff removal is proved above. CQ19–CQ27 are derived here.
- **[DP]** H. Duminil-Copin and R. Panis, *New lower bounds for the (near) critical Ising and phi4 models' two-point functions*, arXiv:2404.05700v2 (10 January 2025). [Primary HTML](https://arxiv.org/html/2404.05700v2). Used only for the established free-state framework, critical susceptibility convention (1.3), and divergence at the quartic critical point as in the finite-set criterion following (1.10). No critical exponent estimate enters CQ3.
- **[ADC]** M. Aizenman and H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and phi4 models*, author manuscript dated 18 June 2020. [Primary PDF](https://www.ihes.fr/~duminil/publi/20194dising.pdf). Used only for the finite-graph switching framework, Sections 2.1–2.2, (2.7) and (2.11), implying CQ35. This input is needed only for the optional alternative CQ37, not for Theorem CQ.
- **Local dependencies:** the upper bound in CQ5 is the proved all-order comparison of [critical-temperature.md](critical-temperature.md); the finite-box implication CQ45 uses [finite-graph-hardening.md](finite-graph-hardening.md). The source and continuum obligations remain those in [source-matching.md](source-matching.md) and [infrared-frontier.md](infrared-frontier.md).
