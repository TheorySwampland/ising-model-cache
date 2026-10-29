# What microscopic support controls in a transfer-filter test

Date: 2026-10-28 (America/Los_Angeles). Session 9, second exploration batch, starting from `main@56d8b6748f6528c962bb6f63b45124b61c485f04`.

**Status.** The statements below are proved for the displayed abstract positive-transfer model. They are not a construction or exclusion theorem for an actual Ising virial current. The session's full local `ENTRY.md` was reread before this continuation. No other unit was modified.

**Main conclusion.** Degree $n=o(\sqrt R)$ alone does **not** preserve a uniform dyadic ratio bound. A degree-one filter with coefficients growing only linearly in $R$ already defeats the $1/16$ threshold in a channel whose unfiltered exponent is five. The scale $\sqrt R$ instead controls retention of an order-one separated amplitude after unit OS normalization. A further positive result is that uniformly bounded degree, together with an actual homogeneous limit at every macroscopic separation, cannot lower the spectral power exponent.

This continues, rather than rechecks, the prior [virial-filter-stability.md](virial-filter-stability.md): that batch constructed degree $n\gg\sqrt R$ Fejér filters with unit OS norm and order-one separated amplitude, and gave coefficient conditions preserving a known contraction. This note studies arbitrary coefficients with a degree restriction alone.

## 1. Exact model and normalization-invariant quantity

Fix $\alpha>0$ and the probability measure

$$
d\mu_\alpha(\lambda)=\alpha(1-\lambda)^{\alpha-1}\,d\lambda,
\qquad 0\leq\lambda\leq1.
\tag{D1}
$$

Take $\mathcal H=L^2(\mu_\alpha)$, let $T$ multiply by $\lambda$, and take the cyclic source $q=1$. Then $T$ is a positive self-adjoint contraction. For a nonzero real polynomial $P$,

$$
Q_P(L)=\langle P(T)q,T^LP(T)q\rangle
=\alpha\int_0^1\lambda^L P(\lambda)^2(1-\lambda)^{\alpha-1}\,d\lambda>0.
\tag{D2}
$$

Define

$$
\mathcal R_R(P)=\frac{Q_P(2R)}{Q_P(R)}.
\tag{D3}
$$

Multiplying $P$ by any nonzero scalar leaves this ratio unchanged. Thus every example can be normalized to $\|P(T)q\|=1$; allowing unit OS normalization does not remove it. The strictly positive density in (D1) makes every denominator in (D2) positive for a nonzero polynomial, including polynomials with $P(1)=0$.

The unfiltered channel is

$$
Q_1(R)=\alpha B(R+1,\alpha)
\sim\Gamma(\alpha+1)R^{-\alpha},
\qquad \mathcal R_R(1)\to2^{-\alpha}.
\tag{D4}
$$

In a transfer realization by lattice translates, a degree-$n$ polynomial has additional support extent at most $n$. At mesh $a=1/R$, its added physical extent is at most $n/R$. The calculations themselves only require (D1)–(D2); no Ising realization is asserted.

## 2. A degree-one counterexample

Set

$$
P_R(\lambda)=1-\frac{R}{\alpha+1}(1-\lambda).
\tag{D5}
$$

Its degree is one, its coefficient sum is one, and its absolute coefficients grow linearly in $R$. With $x=R(1-\lambda)$, dominated convergence gives

$$
R^\alpha Q_{P_R}(rR)
\longrightarrow
\alpha\int_0^\infty e^{-rx}
\left(1-\frac{x}{\alpha+1}\right)^2x^{\alpha-1}\,dx
\tag{D6}
$$

for every fixed $r>0$. Integer rounding of $rR$ has the same limit. Expanding the square gives

$$
\lim_{R\to\infty}\mathcal R_R(P_R)
=2^{-\alpha}\frac{\alpha+4}{4}.
\tag{D7}
$$

In particular, at $\alpha=5$,

$$
\lim\mathcal R_R(1)=\frac1{32},
\qquad
\lim\mathcal R_R(P_R)=\frac9{128}>\frac1{16}.
\tag{D8}
$$

Thus even **one lattice step** of additional support can spoil the dimension-two contraction threshold. No growing degree or exponential coefficient growth is required.

For clarity, the full separated profile normalized at $r=1$ is

$$
\frac{Q_{P_R}(rR)}{Q_{P_R}(R)}
\longrightarrow
h_\alpha(r)
=r^{-\alpha}\left[1+\alpha(1-r^{-1})^2\right].
\tag{D9}
$$

This is not a pure power. The counterexample defeats a proposed uniform ratio certificate, not the inherited criterion applied to an independently justified homogeneous current family.

**Proof of (D6)–(D9).** After the change of variables the integrand is
$(1-x/R)^{rR}(1-x/(\alpha+1))^2x^{\alpha-1}$ on $[0,R]$. For fixed $r$, sufficiently large $R$ and integer rounding, it is bounded by a constant times $e^{-rx/2}(1+x)^2x^{\alpha-1}$. Its pointwise limit is the displayed integrand. The elementary gamma moments are
$\int e^{-rx}x^{\alpha+j-1}dx=\Gamma(\alpha+j)r^{-\alpha-j}$. At $r=1$ the bracket from the square is $1/(\alpha+1)$; at $r=2$ their ratio is (D7). Dividing the general expression by the $r=1$ value gives (D9). ∎

Under unit OS normalization, this example's separated amplitude tends to zero. At $\alpha=5$, it is asymptotic to $1008R^{-7}$. Consequently it does not contradict the amplitude bound in §6.

## 3. The sharp fixed-degree asymptotic problem

For an integer $N\geq0$, let

$$
\kappa_N(R;\alpha)=
\sup_{0\ne P\in\mathbb R[\lambda],\ \deg P\leq N}
\mathcal R_R(P).
\tag{D10}
$$

At each $R$, this includes arbitrary $R$-dependent coefficients, zeros anywhere, arbitrarily small coefficient sums, and unit-normalized filters.

Define the $(N+1)$-by-$(N+1)$ matrices

$$
D_{jk}=\Gamma(\alpha+j+k),
\qquad
E_{jk}=2^{-(\alpha+j+k)}\Gamma(\alpha+j+k),
\quad 0\leq j,k\leq N.
\tag{D11}
$$

### Theorem D1: uniform fixed-degree limit

$$
\lim_{R\to\infty}\kappa_N(R;\alpha)
=\kappa_N(\alpha)
:=\lambda_{\max}(D^{-1/2}ED^{-1/2})
=\sup_{0\ne p\in\mathbb R[x],\ \deg p\leq N}
\frac{\int_0^\infty e^{-2x}p(x)^2x^{\alpha-1}\,dx}
{\int_0^\infty e^{-x}p(x)^2x^{\alpha-1}\,dx}.
\tag{D12}
$$

For every fixed $N$, $0<\kappa_N(\alpha)<1$.

**Proof.** Every polynomial $P$ of degree at most $N$ is uniquely written
$P(\lambda)=p(R(1-\lambda))$. In the monomial basis for $p$, the exact denominator and numerator Gram matrices, multiplied by $R^\alpha/\alpha$, have entries

$$
D^{(R)}_{jk}=R^{\alpha+j+k}B(R+1,\alpha+j+k),
\qquad
E^{(R)}_{jk}=R^{\alpha+j+k}B(2R+1,\alpha+j+k).
\tag{D13}
$$

The same change of variables and dominated convergence used in §2 gives entrywise convergence to (D11). The matrix $D$ is strictly positive definite because a nonzero polynomial has positive square integral against $e^{-x}x^{\alpha-1}dx$. Finite-dimensional matrix convergence therefore implies convergence of the generalized largest eigenvalue, uniformly over all coefficient vectors after denominator normalization. This handles coefficients depending on $R$, not only a fixed filter.

The final quotient in (D12) is the expectation of multiplication by $e^{-x}$ in a finite-dimensional subspace of $L^2(e^{-x}x^{\alpha-1}dx)$. It lies strictly between zero and one for each nonzero polynomial. Compactness of its normalized unit sphere makes its maximum strictly smaller than one. ∎

For degree one there is a closed formula. In the orthonormal basis proportional to
$1$ and $(\alpha-x)/\sqrt\alpha$, the numerator matrix is

$$
2^{-\alpha}
\begin{pmatrix}
1&\sqrt\alpha/2\\
\sqrt\alpha/2&(\alpha+1)/4
\end{pmatrix}.
$$

Hence

$$
\boxed{
\kappa_1(\alpha)
=2^{-\alpha}
\frac{\alpha+5+\sqrt{(\alpha+1)(\alpha+9)}}8.
}
\tag{D14}
$$

At $\alpha=5$ this is $(5+\sqrt{21})/128$, which is larger than the simple witness $9/128$. Fixed degree is therefore amenable to an exact finite-dimensional certificate, but the certificate is generally weaker than the unfiltered exponent alone would suggest.

## 4. Any unbounded degree allowance permits ratios approaching one

### Theorem D2: no nontrivial ratio-only degree threshold

For every $\alpha>0$,

$$
\kappa_N(\alpha)\uparrow1
\quad(N\to\infty).
\tag{D15}
$$

Consequently, for every integer-valued allowance $b(R)\to\infty$, there exists a polynomial family with $\deg P_R\leq b(R)$ and

$$
\mathcal R_R(P_R)\longrightarrow1.
\tag{D16}
$$

The family may be normalized to unit OS norm. In particular $b(R)$ can grow arbitrarily slowly while satisfying $b(R)=o(\sqrt R)$.

**Constructive proof of (D15).** Write $w_\alpha(x)=e^{-x}x^{\alpha-1}$. Define the Laguerre polynomials by the finite formula

$$
L_k^{\alpha-1}(x)
=\sum_{j=0}^k\frac{(-x)^j}{j!}
\frac{\Gamma(k+\alpha)}{\Gamma(\alpha+j)(k-j)!}.
\tag{D17}
$$

Their Rodrigues formula and integration by parts give

$$
\int_0^\infty L_k^{\alpha-1}L_\ell^{\alpha-1}w_\alpha\,dx
=\frac{\Gamma(k+\alpha)}{k!}\mathbf1_{k=\ell}.
\tag{D18}
$$

For completeness, the Rodrigues expression is
$x^{1-\alpha}e^x(k!)^{-1}\frac{d^k}{dx^k}(e^{-x}x^{k+\alpha-1})$. Integrating it against a polynomial of degree below $k$ proves orthogonality; integrating against $L_k$, whose leading coefficient is $(-1)^k/k!$, proves its stated norm. Boundary terms vanish for $\alpha>0$.

Summing the finite coefficients by the binomial series yields, for $0<z<1$,

$$
\sum_{k=0}^\infty z^kL_k^{\alpha-1}(x)
=(1-z)^{-\alpha}\exp\left(-\frac{zx}{1-z}\right).
\tag{D19}
$$

Let $t>0$, $z=t/(1+t)$, and approximate $f_t(x)=e^{-tx}$ by the degree-$N$ polynomial

$$
p_{N,t}(x)=(1-z)^\alpha\sum_{k=0}^Nz^kL_k^{\alpha-1}(x).
\tag{D20}
$$

Using (D18) and the scalar binomial series, its relative squared $L^2(w_\alpha)$ error is

$$
\delta_{N,t}^2
=\frac{\sum_{k>N}\frac{\Gamma(k+\alpha)}{k!}z^{2k}}
{\sum_{k\geq0}\frac{\Gamma(k+\alpha)}{k!}z^{2k}}
\leq (1+z)^\alpha z^N
\leq2^\alpha e^{-N/(1+t)}.
\tag{D21}
$$

Indeed $z^{2k}\leq z^Nz^k$ for $k>N$, and the full series is $\Gamma(\alpha)(1-z)^{-\alpha}$. Orthogonal series convergence follows from the square-summability of these coefficients; (D19) identifies its sum.

The normalized Rayleigh quotient of $f_t$ for multiplication by $e^{-x}$ is

$$
\rho_t=\left(\frac{1+2t}{2+2t}\right)^\alpha\longrightarrow1.
\tag{D22}
$$

Replacing a normalized vector by a vector with relative norm error $\delta<1/2$ changes the expectation of this norm-one multiplication operator by at most $8\delta$, by the triangle inequality and Cauchy–Schwarz. Choose $t=\sqrt N$ in (D21). Then $\delta_{N,t}$ decays exponentially in $\sqrt N$, while $\rho_t\to1$. This proves (D15) with an explicit polynomial family. One can instead choose $t=N/(K\log N)$ with fixed sufficiently large $K$, obtaining a lower bound $1-O_\alpha(\log N/N)$; no sharp rate is claimed.

**Proof of (D16).** For each integer $N$, Theorem D1 supplies a threshold $R_N$ after which $\kappa_N(R;\alpha)\geq\kappa_N(\alpha)-1/N$. Increase these thresholds so that $b(R)\geq N$ for every $R\geq R_N$, and so that $R_N$ is strictly increasing. On $[R_N,R_{N+1})$ choose a maximizing polynomial of degree at most $N$. Such a maximizer exists by finite-dimensional positive definiteness. Then $N\to\infty$, the degree stays within the allowance, and the ratios tend to one by (D15). ∎

This diagonal construction does not claim a uniform asymptotic expansion for rapidly growing degrees. It does not need one: it proves failure even under any prescribed arbitrarily slow diverging allowance.

## 5. Bounded degree cannot manufacture a lower homogeneous exponent

The ratio counterexamples must be separated from the existence of a current with one scaling dimension.

### Theorem D3: classification of bounded-degree homogeneous profiles

Suppose $\deg P_R\leq N$ for one fixed $N$, and that for every $r>0$,

$$
\frac{Q_{P_R}(\lfloor rR\rfloor)}{Q_{P_R}(R)}
\longrightarrow r^{-\beta}.
\tag{D23}
$$

Then

$$
\boxed{\beta=\alpha+2k\quad\text{for some }k\in\{0,\ldots,N\}.}
\tag{D24}
$$

In particular $\beta\geq\alpha$. This conclusion allows arbitrary $R$-dependent signed coefficients, arbitrary zeros, and vanishing net coefficients.

**Proof.** Write $P_R(\lambda)=p_R(R(1-\lambda))$, and multiply $p_R$ by a scalar so that its quadratic form for $D^{(R)}$ from (D13) equals one. Since $D^{(R)}\to D\succ0$, the coefficient vectors are uniformly bounded. Every subsequence has a further subsequence converging to a nonzero polynomial $p$ of degree at most $N$, with $\int e^{-x}p^2x^{\alpha-1}dx=1$.

For each fixed $r>0$, convergence of the finite Gram matrices at $\lfloor rR\rfloor$ identifies the subsequential profile as

$$
h_p(r)=\int_0^\infty e^{-rx}p(x)^2x^{\alpha-1}\,dx.
\tag{D25}
$$

If $p(x)^2=\sum_{\ell=0}^{2N}a_\ell x^\ell$, then

$$
h_p(r)=\sum_{\ell=0}^{2N}a_\ell\Gamma(\alpha+\ell)r^{-\alpha-\ell}.
\tag{D26}
$$

Under (D23), this equals $r^{-\beta}$ for every $r>0$. Thus a polynomial in $z=1/r$ equals $z^{\beta-\alpha}$ on $(0,\infty)$. Its smallest and largest nonzero exponents must agree, so it is a monomial. Since all gamma factors are nonzero, $p(x)^2$ is a monomial. A nonzero real polynomial whose square is a monomial is $cx^k$; hence $\beta-\alpha=2k$, proving (D24). ∎

More generally, even without (D23), every subsequential normalized macroscopic profile of a uniformly bounded-degree family is of the form (D25)–(D26). This finite-dimensional classification is what bounded microscopic support actually supplies in this single-channel model. Equation (D9) is the simplest nonhomogeneous example.

For an actual virial application, Theorem D3 would need a representation of the candidate by a uniformly bounded-degree translate filter of a known channel. It does not show that an arbitrary local Ising operator has such a representation. Allowing increasing numbers of independent local shapes is a different enlargement from bounded-degree filtering of one cyclic source.

## 6. Where the square-root support scale really enters

Here assume $\alpha\geq1$, which includes the relevant counterexample and $\alpha>4$ regime.

### Theorem D4: unit-norm amplitude bound

For every polynomial $P$ of degree at most $N$ and every integer $R\geq1$,

$$
\boxed{
Q_P(R)\leq
\min\left\{1,
C_\alpha\left(\frac{(N+1)^2}{R}\right)^\alpha\right\}
\|P\|_{L^2(\mu_\alpha)}^2.
}
\tag{D27}
$$

Consequently, among unit-OS-norm filters, $N=o(\sqrt R)$ forces $Q_P(R)\to0$ uniformly over all coefficients. To retain $Q_P(R)\geq\delta>0$, one needs $N+1\geq c_{\alpha,\delta}\sqrt R$.

**Elementary proof.** We first establish the rough Markov estimate

$$
\|P'\|_{\infty,[0,1]}
\leq4N^2\|P\|_{\infty,[0,1]},\qquad N\geq1.
\tag{D28}
$$

At the endpoint 1 of $[-1,1]$, interpolate a degree-$N$ polynomial at the Chebyshev extrema $t_k=\cos(k\pi/N)$. The derivatives at 1 of their Lagrange cardinal functions have signs $(-1)^k$, including a positive derivative for $k=0$. Their sum of absolute values therefore equals $T_N'(1)=N^2$: interpolate the Chebyshev polynomial, whose node values are $(-1)^k$, and differentiate. Hence the endpoint derivative is at most $N^2$ times the supremum norm. An affine change of interval gives the endpoint bound $2N^2M/\ell$ on an interval of length $\ell$. At any $x\in[0,1]$, one of $[0,x]$ and $[x,1]$ has length at least $1/2$ and has $x$ as an endpoint. This proves (D28).

Let $M=\|P\|_\infty$, attained at $\lambda_0$. On an interval of length at least $\delta_N=(8N^2)^{-1}$ next to $\lambda_0$, (D28) implies $|P|\geq M/2$. For $\alpha\geq1$, the smallest $\mu_\alpha$ mass of an interval of length $\delta_N$ is the mass next to $\lambda=1$, namely $\delta_N^\alpha$. Thus

$$
\|P\|_{L^2(\mu_\alpha)}^2
\geq\tfrac14M^2\delta_N^\alpha,
\qquad
M^2\leq4(8N^2)^\alpha\|P\|_{L^2(\mu_\alpha)}^2.
\tag{D29}
$$

Finally,

$$
Q_P(R)\leq M^2Q_1(R),
\qquad
Q_1(R)\leq\Gamma(\alpha+1)R^{-\alpha},
$$

where the last inequality follows from $(1-x)^R\leq e^{-Rx}$. This proves the second bound in (D27), treating $N=0$ separately by $N+1$. The first bound follows from $0\leq T^R\leq I$. ∎

The previous batch's Fejér construction supplies the complementary order of magnitude: for degree a sufficiently large constant multiple of $\sqrt R$, its normalized spectral first moment is $O(N^{-2})$, and Bernoulli's inequality retains a fixed positive separated amplitude. With $N/\sqrt R\to\infty$, that amplitude tends to one. Thus $\sqrt R$ is the support scale for **order-one amplitude retention in unit OS norm**, up to constants, although it is not a ratio-stability threshold.

Ordinary scaling fields with positive dimension themselves have vanishing separated correlations relative to their microscopic norm. Therefore the order-one amplitude condition is an additional restriction; it cannot be silently imposed on a physical virial candidate to obtain a spectral gap.

## 7. Scope beyond the exact beta density

The fixed-degree matrix limit, the degree-one example, and the bounded-degree homogeneous-profile classification extend to finite positive measures satisfying

$$
d\mu(1-x)=w(x)\,dx,
\qquad w(x)=c x^{\alpha-1}(1+o(1))\quad(x\downarrow0),
\quad c>0,
\tag{D30}
$$

with no atom at $\lambda=1$, and arbitrary finite mass away from that endpoint. For fixed degrees, the outside region is exponentially suppressed, and the finite Gram matrices have the same gamma limits up to a common constant. A merely two-sided mass comparison without an asymptotic coefficient need not give these exact matrix limits.

The amplitude estimate (D27) extends directly, with changed constants, when the density is globally bounded above and below by positive multiples of the beta density. A local endpoint assumption alone does not justify the global supremum-versus-norm step in (D29) if the measure has uncontrolled holes elsewhere.

## 8. Research implication

There are three different facts relevant to the session's prospective virial certificate:

| Restriction | What it proves in this channel | What it does not prove |
| --- | --- | --- |
| One-step or bounded-degree support only | An explicit finite-dimensional family of possible macroscopic profiles | Preservation of the original dyadic ratio or the $1/16$ threshold |
| Uniformly bounded degree plus a full homogeneous separated limit | The exponent is $\alpha+2k$, hence cannot decrease | A representation theorem for a general Ising local operator |
| Degree $o(\sqrt R)$ plus unit microscopic OS norm | The separated amplitude vanishes uniformly | A nontrivial uniform ratio bound |

The next operator-RG interface must control coefficients or spectral-profile stability, or establish a genuinely homogeneous current limit within a sufficiently controlled representation. Shrinking geometric support by itself does not replace that input. None of these abstract results supplies the actual Ising stress tensor, its Ward contact normalization, operator completeness, or a non-improvable virial exclusion.

The new proofs are finite beta-moment calculations, finite-dimensional compactness, an explicit orthogonal-polynomial approximation derived from its defining formulas, and an elementary interpolation estimate. No numerical fit or independent review is claimed.
