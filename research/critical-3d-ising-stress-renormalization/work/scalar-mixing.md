# Cancel the scalar coefficient while keeping a positive Ward charge

Consider the cubic score $P$ of the mesoscopic construction. There is a second cubic score $D$, in the original state and in the same representation of the cubic group, for which one can remove the entire zero-momentum coefficient of the linear Wick part while keeping the averaged contact strictly positive. The resulting residual before inserting sources is still purely quartic after the quadratic flux is removed. A physical thermal projection of the remaining operator requires a mixed-correlation estimate.

## The second cubic direction

Index the six neighbors by signed axes. Put
$$
H=4\sum_{i,j\,\text{opposite}}\sigma_i\sigma_j-
\sum_{i,j\,\text{orthogonal}}\sigma_i\sigma_j,
\qquad D=H(\sigma_0-\tanh(\beta_c s)),\qquad w_D=H(1-\tanh^2(\beta_c s)),
$$
with each unordered pair counted once. The coefficient matrix of $H$ has zero row sums. In $H\tanh(\beta_c s)$ the only Walsh coefficients are on triples: $u=\tanh(2\beta_c)$ for the 12 triples containing an opposite pair and $-3u/2$ for the 8 triples on three distinct axes. For example these coefficients follow by summing $2^{-6}\sum_{z\in\{\pm1\}^6}H(z)\tanh(\beta_c\sum z)\prod_{j\in I}z_j$; $H$ vanishes at $s=\pm4,\pm6$, and the factor $\tanh$ vanishes at zero. Cubic transitivity and zero permutation average of $H$ give zero for all singleton and five-slot coefficients.

For an odd cubic $Q$ let $\lambda_Q$ be the sum of its coefficients at linear Wick degree with normal ordering in the original state. Each distinct-site cubic contributes its Walsh coefficient times the sum of its three pair covariances. Write $G_o=G(2e_1)$, $G_d=G(e_1+e_2)$. The center-containing triples of $D$ contribute $12(G_o-G_d)$, since the center-to-neighbor pair contributions sum to zero. The neighbor-only triples contribute $-12u(G_o-G_d)$: each opposite pair is contained in four triples of coefficient $-u$, and the coefficient sums over all pairs add up to zero. Hence
$$
\lambda_D=12(1-u)(G_o-G_d)<0,\qquad
1+u\ \le\ \frac{\mathbb E w_D}{\lambda_D}\ \le\ (1-u)^{-1}.             \tag{1}
$$

To prove both assertions, for $i<j$ and $\epsilon=\pm1$ form
$A=\sigma_{e_i}-\sigma_{\epsilon e_j}$, $B=\sigma_{-e_i}-\sigma_{-\epsilon e_j}$. The sum of the six products $AB$ is $H$. Reflection in $x_i+\epsilon x_j=0$ gives $B=-\theta A$ and the remaining pair of neighbors is on that plane. On $AB\ne0$, $s$ equals the sum of the remaining pair. Thus the factor $1-\tanh^2(\beta_c s)$ in $AB w_D/H$ (i.e. the weight multiplying each $AB$) can be taken plane-measurable with values in $[1-u^2,1]$. Conditional independence of the reflected halves in a symmetric finite free box makes $\langle A\theta A\rangle$ a conditional square. The same holds with either bound subtracted from the plane weight. Passing to the free state brackets $\mathbb E w_D$ between $\mathbb E H$ and $(1-u^2)\mathbb E H$, where $\mathbb E H=12(G_o-G_d)$.

Strictness follows by testing the plane trace of $A$ against $Y=\sigma_{e_i-\epsilon e_j}$. In the infinite state $\langle AY\rangle=G(e_1)-G(2e_1+e_2)>0$. Reflection Cauchy–Schwarz across a coordinate site plane gives $G(2e_1+e_2)\le G(2e_1)$. The positive axial sequence $G(ne_1)$ is log-convex by site and bond reflection positivity and tends to zero by the infrared bound or critical clustering. Its first two positive terms therefore satisfy $G(e_1)>G(2e_1)$. Finite-box Cauchy–Schwarz for $Y$ followed by the infinite limit gives $\langle A\theta A\rangle\ge\langle AY\rangle^2>0$.

## The determinant from the infrared bound

Keep $c,p,q$ of the cubic construction, $m(s)=\tanh(\beta_c s)$, $w_0=(1+cs^2)(1-m(s)^2)$. Write $A_0=1+6c-6(p+16q)$. Then
$$
\lambda_P=\mathbb E\left[A_0+(c-12q)(s^2-6)+10c\,s m(s)\right].             \tag{2}
$$
Indeed $s^3=16s+6\sum_{i<j<k}\sigma_i\sigma_j\sigma_k$. The center-containing triples contract to $(c)(\mathbb E s^2-6)+60c G(e_1)$; the neighbor-only triples contribute $-12q(\mathbb E s^2-6)$. Single-site conditioning gives $6G(e_1)=\mathbb E[s m(s)]$.

With unit unordered bond coupling, write $S(k)=2\sum_{j=1}^3\cos k_j$ and $I=\int (6-S(k))^{-1}\,dk/(2\pi)^3<127/500$. The subcritical infrared bound $\widehat G_\beta\le[\beta(6-S)]^{-1}$, applied to $s$, gives
$$
\mathbb E s^2\le (36I-6)/\beta_c\le 786/(125u).
$$
Take the subcritical limit of the local moments, or apply the critical bound with zero magnetization. The identity for the integral of $S^2/(6-S)$ uses $\int S=0$. The same bound integrated for a single spin at subcritical $\beta$ gives $\beta_c\le I$. The high-temperature self-avoiding-path bound $5\tanh\beta_c\ge1$ and the upper bound on $I$ imply $3/8\le u\le12/25$. The scalar Watson integral has the closed form $I=(\sqrt3-1)[\Gamma(1/24)\Gamma(11/24)]^2/(192\pi^3)=0.252731009858663\ldots$. Sources: [infrared bound](https://math.caltech.edu/SimonPapers/65.pdf), [critical continuity](https://unige.ch/~duminil/publi/Ising3d.pdf), [Watson integral](https://www.mat.univie.ac.at/~slc/wpapers/s65vortrag/guttmann.pdf).

Define $g(s)=(1-u)w_0(s)-[A_0+(c-12q)(s^2-6)+10c s m(s)]$ and let $l(z)=g(2)+(z-4)(g(4)-g(2))/12$. On the allowed interval of $u$, the following four differences are positive:
$$
g(2)-g(4),\quad g(0)-l(0),\quad g(6)-l(36),\quad l(786/(125u))-1/25.
$$
One exact arithmetic certificate follows. Each ordered expression is $N/D$ in reduced primitive form, with $D>0$ on the interval. Use $m(2)=u,m(4)=2u/(1+u^2),m(6)=u(3+u^2)/(1+3u^2)$. For each numerator and denominator $T$ form $(1+t)^{\deg T}T((3/8+(12/25)t)/(1+t))$. With the overall coefficient taken in the numerator and the polynomial denominator primitive up to its ordinary integer prefactor (or equivalently after canceling the content common to $N,D$), the following are the minimum coefficients of those polynomials:
 
| expression | minimum for $N$ | minimum for $D$ |
|---|---:|---:|
| first | $5827005/2097152$ | $21389/4096$ |
| second | $255555/524288$ | $64167/4096$ |
| third | $578745/131072$ | $5839197/262144$ |
| fourth | $4282802742/244140625$ | $8020875/2048$ |

The endpoints follow from the constant and leading coefficients. Thus $g(s)\ge l(s^2)$ for all seven possible $s$. The negative slope and the infrared estimate give
$$
(1-u)\mathbb E w_0-\lambda_P=\mathbb E g(s)>1/25.                         \tag{3}
$$

Take $P_*=P-(\lambda_P/\lambda_D)D$ and $w_*=w_0-(\lambda_P/\lambda_D)w_D$. Its linear Wick part has coefficient sum zero. Equations (1) and (3) give $\mathbb E w_*>0$ when $\lambda_P>0$; when $\lambda_P\le0$ use $\mathbb E w_*\ge \mathbb E w_0>0$. Therefore use $L_{*,x}=P_{*,x}d_{b,x}/\mathbb E w_*$ in all tests of the mesoscopic construction. The local $w_*$ can change sign; its boundedness, the FKG bound for the variance of its block average, and the positive mean are all that its contact proof requires. Cubic symmetry makes the linear Wick polynomial of $P_*$ a multiple of the discrete Laplacian of $\sigma$. In Wick-expanding $P_*d_b$, cross-contractions with the displaced slot still contribute local bilinears, and the quartic response and full insertion bounds remain to be estimated.

The Laplacian coefficient is strictly nonzero. Only contractions between two neighbors leave the central spin in a cubic Walsh monomial. Thus the central linear Wick coefficients of $P$ and $D$ are respectively $1+c\mathbb E s^2$ and $\mathbb E H=\lambda_D/(1-u)$. The central coefficient of $P_*$ is at least $\mathbb E w_0-\lambda_P/(1-u)>1/[25(1-u)]$. For $\Delta\sigma_x=\sum_{|e|=1}\sigma_{x+e}-6\sigma_x$, the multiple is less than $-1/[150(1-u)]$ before division by $\mathbb E w_*$.
