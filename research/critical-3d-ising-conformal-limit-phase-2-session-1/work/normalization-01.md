# Three-site imaginary covariance and every signed cumulant order

Date: 2026-10-27. Unit: `critical-3d-ising-conformal-limit-phase-2-session-1`.

## Result and scope

This batch extends the source-Hessian branch of Phase 1 in two directions.

* A nonnegative imaginary magnetic field on **three** sites, anywhere before the first zero in the region specified below, increases the covariance matrix in Loewner order relative to zero field. The direction can be any real signed linear spin source on the complete graph.
* At an **equal-weight three-site source**, every even cumulant order has the alternating signed-Hessian sign. There is an exact positive rational generating-function decomposition and a sharp lower comparison with the fourth-order matrix.

These are actual zero-field ferromagnetic pair-Ising inequalities. They pass to the prescribed critical free state on the original three-dimensional lattice, with arbitrary summable signed direction sources. The source sites can be arbitrarily far apart. The proof does not assume a critical exponent, scale convergence, permutation symmetry of the three-site marginal, or a bound on the ambient graph size.

Phase 1 `uniqueness-mechanism.md` proves sixth-order signed positivity for arbitrary nonnegative sources supported on at most three sites, and imaginary-field covariance comparison for two source sites. It does **not** claim the three-site imaginary-field comparison or the all-order equal-weight conclusion proved here. The present all-order result retains equal weights; it does not establish the macroscopic positive-source Hessian conjecture. Fixed pure-power normalization and full-sequence convergence remain open.

The derivation is complete at the level written below and has one exact finite-graph algebra check. No separate independent review is claimed.

## 1. Retained fourth-order input

Work first on a finite graph with finite nonnegative pair couplings, zero external field, and expectation \(E\). Let \(\sigma_i\in\{-1,1\}\). For two marked sites define

\[
D^{ij}(Z,W)=-\kappa_4(Z,W,\sigma_i,\sigma_j),
\qquad G_{ij}=E\sigma_i\sigma_j.
\tag{N1}
\]

Here \(Z,W\) are arbitrary signed linear combinations of the graph's spins. The retained DSS consequence is

\[
D^{ij}(Z,Z)\ge0.
\tag{N2}
\]

Precisely, Ding–Song–Sun's comparison of a fixed pair covariance in arbitrary real external fields with its zero-field value makes zero field a maximum along the real field direction defining \(Z\). Taking the second derivative gives (N2). This is the existing Phase 1 input, not a new proof or additional review of that theorem.

Spin flip and \(\sigma_i^2=1\) give

\[
D^{ij}(Z,Z)=G_{ij}EZ^2+2(EZ\sigma_i)(EZ\sigma_j)
                -E[Z^2\sigma_i\sigma_j],
\quad
D^{ij}(\sigma_k,\sigma_k)=2G_{ik}G_{jk}.
\tag{N3}
\]

For three marked sites let

\[
s_i=EZ\sigma_i,\qquad b=EZ\sigma_1\sigma_2\sigma_3,
\quad d=-\kappa_4(Z,\sigma_1,\sigma_2,\sigma_3).
\]

Then

\[
b=G_{23}s_1+G_{13}s_2+G_{12}s_3-d,
\quad d=D^{ij}(Z,\sigma_k)\quad(\{i,j,k\}=\{1,2,3\}).
\tag{N4}
\]

Consequently the **same** signed number \(d\) obeys three simultaneous bounds:

\[
d^2\le2G_{ik}G_{jk}D^{ij}(Z,Z).
\tag{N5}
\]

Using all three bounds together is the useful step in this batch. No sign is assigned to \(d\).

## 2. Three arbitrary nonnegative imaginary phases

Let \(0\le\theta_i<\pi/2\), put \(u_i=\tan\theta_i\), and define

\[
a_i=G_{jk}u_ju_k\quad(\{i,j,k\}=\{1,2,3\}),
\quad A=a_1+a_2+a_3<1.
\tag{N6}
\]

The normalized characteristic function is exactly

\[
F=E e^{i\sum_i\theta_i\sigma_i}
  =\prod_i\cos\theta_i\,(1-A)>0.
\tag{N7}
\]

Define the algebraic tilted covariance using this nonzero denominator:

\[
\operatorname{Cov}_{i\theta}(Z,Z)=
\frac{E[Z^2e^{i\theta\cdot\sigma}]}{F}
-\left(\frac{E[Ze^{i\theta\cdot\sigma}]}{F}\right)^2.
\]

It is real, but it is not a probabilistic variance under a positive tilted measure.

**Theorem N1.** Under (N6),

\[
\boxed{\operatorname{Cov}_{i\theta}(Z,Z)\ge EZ^2}
\tag{N8}
\]

for every signed linear source \(Z\). Thus the assertion is a Loewner comparison on the complete ambient spin covariance matrix.

### Proof

Set

\[
v_i=u_is_i,\quad B=\sum_i v_i,\quad C=\sum_i a_iv_i,
\quad e=d\,u_1u_2u_3,
\quad W=\sum_{i<j}u_iu_jD^{ij}(Z,Z),\quad\delta=1-A.
\]

Expanding the three factors \(\cos\theta_i+i\sigma_i\sin\theta_i\), using spin flip, and then (N3)–(N4), gives the exact identity

\[
\delta^2[\operatorname{Cov}_{i\theta}(Z,Z)-EZ^2]
=(B-C+e)^2+\delta\{W+\|v\|^2-B^2\}.
\tag{N9}
\]

Let \(p=a_1a_2a_3\), \(q=a_1a_2+a_1a_3+a_2a_3\). If \(p>0\), summing (N5) with the displayed source weights yields

\[
W\ge\frac{Ae^2}{2p}.
\tag{N10}
\]

Minimize the resulting quadratic expression in the real number \(e\). Writing \(w_i=1-a_i\) and

\[
c=\frac{A}{2p+\delta A},
\]

the right side of (N9) is at least

\[
\delta\{\|v\|^2-B^2+c(w\cdot v)^2\}.
\tag{N11}
\]

The matrix in braces is positive semidefinite. Indeed, put \(M=I+cww^{\mathsf T}\). The Cauchy–Schwarz inequality in the \(M\)-metric shows that \(M-\mathbf1\mathbf1^{\mathsf T}\succeq0\) is equivalent to

\[
\mathbf1^{\mathsf T}M^{-1}\mathbf1
=3-\frac{c(3-A)^2}{1+c\|w\|^2}\le1.
\]

After multiplication by positive denominators, this is exactly

\[
A(1-A^2+4q)-4p\ge0.
\tag{N12}
\]

It holds because \(0<A<1\), the \(a_i\) are nonnegative, and \(Aq\ge p\). This proves (N8) when \(p>0\).

If \(p=0<A\), then \(e=0\): either one \(u_i\) vanishes, or one pair correlation vanishes and (N5) forces \(d=0\). Now \(W\ge0\) and (N11) follows directly from (N9) with \(c=1/\delta\). The same matrix calculation proves positivity. If \(A=0\), all \(a_i\) vanish and again \(e=0\); (N9) reduces to \(W+\|v\|^2\ge0\). All zero cases are therefore included without dividing by a vanishing parameter. QED.

On a nonnegative ray \(\theta_i=t h_i\), the portion preceding the first positive zero lies in this region: before any phase reaches \(\pi/2\), (N7) identifies every zero; at the first coordinate to reach \(\pi/2\), the original sine/cosine expansion is nonpositive. The formula is best used with the explicit conditions (N6), which avoid any ambiguity at multiple or endpoint zeros.

## 3. Equal phase: an exact positive decomposition

Now take \(H=\sigma_1+\sigma_2+\sigma_3\) and the imaginary field \(i\theta H\). Put

\[
t=(G_{23},G_{13},G_{12}),\quad S=t_1+t_2+t_3,
\quad p=t_1t_2t_3,\quad q=t_1t_2+t_1t_3+t_2t_3,
\]

\[
B=s_1+s_2+s_3,\quad D=\sum_{i<j}D^{ij}(Z,Z),
\quad Q_1=D+\|s\|^2,
\]

\[
Q_2=S(Q_1+B^2)-2Bb,\qquad R=SB-b.
\tag{N13}
\]

**Lemma N2.** Both \(Q_1\) and \(Q_2\) are nonnegative quadratic forms in the complete signed source \(Z\).

The first assertion follows from (N2). For \(p>0\), the three (N5) give

\[
D\ge\frac{S d^2}{2p}.
\]

Use \(b=t\cdot s-d\) in \(Q_2\), complete the square in \(d\), and then complete a Euclidean square in \(s\). The result is

\[
\boxed{
Q_2\ge
S\left\|s-\frac{B}{S}t\right\|^2
+\frac{2(Sq-p)}{S^2}B^2\ge0.
}
\tag{N14}
\]

Here \(Sq\ge p\). If \(p=0<S\), (N5) gives \(d=0\), and the same calculation with \(D\ge0\) gives (N14) with \(p=0\). If \(S=0\), (N5) gives \(d=b=0\) and \(Q_2=0\).

Let \(u=\tan^2\theta\), with \(0\le u<1/S\), using \(1/S=\infty\) if \(S=0\). Directly from (N7) and the three-site sine/cosine expansion,

\[
\boxed{
\operatorname{Cov}_{i\theta H}(Z,Z)-EZ^2
=Q_1u+Q_2\frac{u^2}{1-Su}
+R^2\frac{u^3}{(1-Su)^2}.
}
\tag{N15}
\]

For an algebra check, before simplifying the right side is

\[
\frac{u}{1-Su}
  \left(D-2\sum_{i<j}s_is_j\right)
+\frac{u(B-ub)^2}{(1-Su)^2}.
\]

Multiplying by \((1-Su)^2\) and using (N13) gives (N15). Thus the simplification keeps the actual tilted means and their square.

All three coefficients in (N15) are positive semidefinite quadratic forms. Every Taylor coefficient in \(u\) is therefore positive semidefinite. Explicitly, the coefficient of \(u\) is \(Q_1\), the coefficient of \(u^2\) is \(Q_2\), and for \(m\ge3\) it is

\[
S^{m-2}Q_2+(m-2)S^{m-3}R^2.
\tag{N16}
\]

This is stronger than pointwise positivity along the equal-phase interval. It also shows that all derivatives with respect to \(u\ge0\) are positive semidefinite where the formula is finite.

## 4. Every cumulant order and a sharp fourth-order comparison

The power series of \(\tan\theta\) has nonnegative coefficients. Consequently (N15) also has nonnegative quadratic-form coefficients in \(\theta^{2m}\). On the other hand, local analyticity at zero gives

\[
\operatorname{Cov}_{i\theta H}(Z,Z)-EZ^2
=\sum_{m\ge1}\frac{(-1)^m\theta^{2m}}{(2m)!}
  \kappa_{2m+2}(Z,Z,\underbrace{H,\ldots,H}_{2m}).
\tag{N17}
\]

**Theorem N3.** For every \(n\ge2\),

\[
\boxed{(-1)^{n-1}\kappa_{2n}(Z,Z,H,\ldots,H)\ge0.}
\tag{N18}
\]

There is a more quantitative statement. Let \(r_n=(-1)^{n-1}\kappa_{2n}(\varepsilon)\), where \(\varepsilon\) is one symmetric sign. Equivalently

\[
r_n=(2n-2)!\,[\theta^{2n-2}]\tan^2\theta,
\quad r_2=2,\quad r_3=16,\quad r_4=272.
\]

Keeping just the first term of (N15) gives

\[
\boxed{
(-1)^{n-1}\kappa_{2n}(Z,Z,H,\ldots,H)
\ge r_n Q_1
=\frac{r_n}{2}\big[-\kappa_4(Z,Z,H,H)\big].
}
\tag{N19}
\]

The last identity follows either from (N17) at order \(\theta^2\) or directly from (N3). For three independent marked spins and \(Z\) in their linear span, equality holds. Thus the comparison constant cannot be increased for this class of graphs. A common factor \(h\ge0\) in the base source multiplies the left side by \(h^{2n-2}\); the fourth-order comparison has the corresponding factor \(h^{2n-4}\). The unscaled form (N19) avoids conventions at \(h=0\).

The algebra also allows repeated **occurrence** labels: all expansions retain the three formal factors and only use \(\sigma_i^2=1\). In particular the equal-occurrence theorem covers \(H=2\sigma_a+\sigma_b\) and \(H=3\sigma_a\). It does not cover arbitrary unequal coefficients at three distinct sites merely by continuity or polarization.

## 5. Passage to the target state

For fixed marked sites and finite signed source \(Z\), all coefficients in (N1)–(N19) are finite polynomials in bounded spin moments, except the explicitly nonzero tilted denominator. Free-box exhaustion therefore passes the statements to the prescribed critical free state. Conditions (N6) refer to the limiting pair correlations; under their strict inequality the denominators in sufficiently large boxes stay nonzero. Alternatively (N9)–(N14) can be evaluated directly using the limiting fourth-order PSD forms.

For \(Z=\sum_xz_x\sigma_x\) with \(z\in\ell^1\), deterministic truncation gives uniform convergence of \(Z\), its fixed powers, and all displayed mixed moments. The same conclusion follows. No infinite-volume complex-field Gibbs measure is required: the tilt is by one bounded finite-support function inside the fixed original probability law.

The source locations and the support of \(Z\) may depend on an application scale, but the theorem alone supplies no decay when that scale grows. It gives no estimate for a Gaussian base source with order \(N^3\) active sites.

## 6. Exact calculation and next obstruction

One finite rational calculation checked the new identity and its coefficient extraction. On five spins use edges

\[
(01),(12),(23),(34),(40),(02),(14),
\]

all with \(\tanh J=1/2\), source \(H=\sigma_0+\sigma_1+\sigma_2\), and
\(Z=2\sigma_0-3\sigma_1+\sigma_2+4\sigma_3-2\sigma_4\).
The integer spin weight is \(3^{\#\text{ aligned edges}}\), its partition sum is \(6144\), and exact enumeration gives

\[
S=19/8,\quad Q_1=25537/1024,\quad Q_2=312039/4096,
\quad R=1647/256.
\]

The lower bound in (N14) equals \(747064539/47316992\), below \(Q_2\). Independent moment-series division and (N15) agree exactly through order \(\theta^{12}\), hence mixed cumulant orders four through fourteen. For example the alternating cumulants at orders four, six, and eight are respectively

\[
25537/512,\qquad1140413/512,\qquad982995791/4096.
\]

The universal theorem rests on the analytic derivation, not on this check. A preliminary floating-point search found no useful counterexample to the broader sixth-order conjecture and was stopped; those negative search results are not mathematical evidence for a general sign.

For the same rational graph and signed source, the unequal-phase choice
\((u_1,u_2,u_3)=(1/10,1/6,1/8)\) also verifies (N9) exactly by a direct three-factor spin expansion. Its covariance increment is \(23523321/54405376>0\). This separately checks the phase weights in the general theorem; it is not an additional universal hypothesis.

At four source sites the characteristic function gains the term
\(E[\sigma_1\sigma_2\sigma_3\sigma_4]\prod_i\tan\theta_i\), and its second signed-source derivative retains
\(E[Z^2\sigma_1\sigma_2\sigma_3\sigma_4]\).
The three-site proof works because all even monomials reduce to the identity and pairs; (N4) is then the only odd residual. The new argument does not eliminate the four-site exterior parity term already isolated in Phase 1 `source-hessian-batch-02.md`, equations (27)–(31). That term, or an alternative bound for genuinely macroscopic positive sources, is the next structural obstacle. Averaging three-site theorems does not produce the Hessian of an averaged base source: mixed base legs would be missing.

Even a future macroscopic raw-Hessian theorem would still leave the variance-normalization compensation in the actual scale derivative. Nothing here makes that signed drift integrable or Cauchy, and nothing selects a fixed amplitude or exponent.

## Source record

The unit `ENTRY.md`, `input/problem.md`, `input/README.md`, and repository `AGENTS.md` were read fully. The cache starting commit was `5b2252df6a749e69eb1236098d55866b6faebc68`. All Phase 1 sources below were read at frozen commit `ad44e35149b82033b1705c47aabe30227b469c73`, with no modifications.

* [Phase 1, uniqueness-mechanism.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/uniqueness-mechanism.md): retained fourth PSD input; sixth-order theorem for up to three source sites; two-site imaginary comparison; macroscopic candidate and its scope. Read in full.
* [Phase 1, source-hessian-batch-02.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/source-hessian-batch-02.md): four-site tetrahedral theorem and exterior parity obstruction, §§1–6 inspected; used to identify the unchanged next obstruction, not as an input to (N8) or (N18).
* [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/abs/2107.09243): the arbitrary-real-field covariance comparison used in Phase 1 to establish (N2). This batch adopts the already read Phase 1 statement and proof dependency; a new independent review of the primary theorem was not performed.
* [Phase 1, lattice-deficit-dissipation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/lattice-deficit-dissipation.md): the competing raw dissipation and variance-normalization compensation; consulted for route selection, not a premise of the new theorem.

During route selection the old one-leg deficit propagation gap was matched to the already proved Theorem 1 of Phase 1 `exact-singleton-product-transport.md`. That match was communicated to the lead and the non-Gaussian branch; it is a cross-unit update, not a new theorem of this manuscript. No historical priority claim is made for the inequalities proved here.
