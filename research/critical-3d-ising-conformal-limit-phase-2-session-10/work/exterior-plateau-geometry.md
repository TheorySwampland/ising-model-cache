# Exterior witnesses, collar geometry, and an unavoidable Riesz plateau

Date: 2026-10-30 (UTC). Read baseline:
`main@6a41cfee1244e2ca767db896370cc0484056e14f`.
The complete unit ENTRY, fixed problem and relevant BP, NF and BC
notes were read. This is a new author derivation and conditional
geometry calculation. It does not establish the original critical
power-law covariance premise used in its asymptotic applications.
No unchanged checker or Ising spin sum was rerun.

## 1. Outcome and the conditional boundary

BC constructs a fully paid approximation to interior conditional
expectation but leaves the actual exterior-predictable variance q
unchanged. The present note gives quantitative **lower** tests for
that plateau. The finite witness inequality is unconditional in the
original physical law. Its explicit scale-independent constants
below assume the integrated two-point scaling required by the
problem's proposed limit.

For any exterior-measurable centered T and interior source S,

\[
 \boxed{\quad
 q_\Lambda:=E[E(S\mid\Lambda^c)^2]
       \ge\frac{E(ST)^2}{ET^2}.
 \quad}
 \tag{EP1}
\]

Use S equal to the sum of spins in the Euclidean ball of radius L,
and update the ball of radius lambda L. Under an integrated Riesz
two-point limit with kernel `|x-y|^{-p}`, `1<p<2`, two new exact
rational interval calculations give

\[
 \begin{array}{c|c|c}
 \text{update radius/source radius}&
       \text{exterior annulus/source radius}&
       \displaystyle\liminf_{L\to\infty}q_\Lambda/ES^2\\\hline
 7/5 &[7/5,7/4]&>1/9\\
 5/2 &[5/2,25/8]&>1/36.
 \end{array}
 \tag{EP2}
\]

The proved lower constants are approximately `0.1169953` and
`0.03190358`; those decimals are orientation only. All powers and
logarithms in the certificate are enclosed by exact rational
arithmetic, over 128 exponent cells covering the entire closed
interval `1<=p<=2` for each geometry. Thus the BP `1/9` target and
NF `1/36` target cannot persist at these respective collar ratios
if the requested two-point scaling holds.

For a source which fills its update ball, an analytic calculation
of the **optimal linear exterior prediction** is stronger:

\[
 \boxed{\quad
 \liminf_{L\to\infty}\frac{q_{B_L}}{E S_L^2}
    \ge 1-R\!\left(\frac{3-p}{2}\right)
    >1-\frac{\pi^2}{16}>\frac{75}{196}>\frac13.
 \quad}
 \tag{EP3}
\]

Here R is the explicit gamma ratio in EP24. This uses a classical
fractional-Laplacian torsion formula, with constants checked in the
primary papers cited below. The argument is a covariance-Hilbert-space
calculation. It does **not** assume that the Ising limit is Gaussian
or that its full conditional mean is linear. Nonlinear exterior
prediction can only make q larger.

These geometries are Euclidean balls and the specified annuli.
The numbers are not substituted for the earlier rectangular
32-spin merge, for a differently weighted source, or for a finite
free-prism experiment. No original critical plateau upper bound,
all-scale Binder bound, or conformal limit is proved.

## 2. An actual-law witness and an affine obstruction row

Work first in any original finite free ambient graph, or directly
in the specified infinite critical free state. Let S be supported
in a finite Lambda, and let T depend on finitely many exterior
spins. Global spin flip makes linear sources centered. Put
`m=E(S|Lambda^c)`. Conditional expectation gives `E(ST)=E(mT)`;
Cauchy--Schwarz proves EP1. If `ET^2=0`, its numerator is zero
and that witness contributes no bound.

The equivalent variational form retains fixed coefficients:

\[
 \boxed{\quad
 q_\Lambda\ge 2a E(ST)-a^2ET^2\qquad(a\in\mathbb R).
 \quad}
 \tag{EP4}
\]

It is simply `E(m-aT)^2>=0`. Therefore any proposed plateau
bound `q_\Lambda<=rho ES^2` must obey every one-copy affine row

\[
       E\{\rho S^2-2aST+a^2T^2\}\ge0.
 \tag{EP5}
\]

A negative row is a valid obstruction before introducing BP's
conditionally independent second interior. The physical exterior
law, source and coupling are unchanged. These are necessary rows;
their positivity alone is not sufficient for the plateau bound.

For exterior probes `T_1,...,T_k`, let
`b_i=E(ST_i)` and `C_ij=E(T_iT_j)`. Optimizing EP4 over their
linear combinations gives

\[
 q_\Lambda\ge b^T C^\dagger b.
 \tag{EP6}
\]

The vector b lies in the range of C: every null combination of
the T_i is zero in L2 and hence has zero inner product with S.
Thus the pseudoinverse is legitimate. This is an exterior Gram
certificate in one common actual law, not a replacement of the
exterior by independent spins.

If `Lambda_1 subset Lambda_2` both contain the source, then
conditioning outside Lambda_1 reveals more, so

\[
                        q_{\Lambda_1}\ge q_{\Lambda_2}.
 \tag{EP7}
\]

Consequently every lower bound proved for an update ball also
holds for a smaller update domain containing the same source.
This monotonicity does not convert the radial source into a
uniform cubical source.

## 3. The precise two-point premise and its relation to the target

The asymptotic results use the following premise, denoted RS.
There are `c>0` and `p=2Delta in (1,2)` such that, for every pair
of real compactly supported smooth functions,

\[
 \begin{split}
 Z_L(f)&=cL^{-3+p/2}\sum_x\sigma_x f(x/L),\\
 \lim_{L\to\infty}E[Z_L(f)Z_L(g)]
   &=\mathcal E_p(f,g)
     :=\iint f(x)g(y)|x-y|^{-p}\,dx\,dy.
 \end{split}
 \tag{EP8}
\]

Only this two-point assertion is used. It is not an established
property of the original critical model in this unit. The complete
problem, if proved as stated, would imply RS; the full-mesh
normalization rules out a hidden contact covariance.

Here are the details of that last implication. Write
`f_lambda(x)=lambda^{-3}f(x/lambda)`. The lattice definition gives
the exact identity

\[
                  \Phi_a(f_\lambda)
                         =\lambda^{-\Delta}\Phi_{a/\lambda}(f).
 \tag{EP9}
\]

Full-mesh second-moment convergence therefore makes the limiting
covariance homogeneous with degree `-2Delta=-p`. Translation
invariance also passes from the lattice: approximate a fixed
translation by a lattice translation, and use equicontinuity of
the convergent covariance forms on Schwartz space. This
equicontinuity follows from uniform boundedness; equivalently,
the linear maps from test functions into their L2 random variables
have closed graphs and the pointwise convergent covariance family
is uniformly bounded on the resulting test seminorms.

The difference between the stationary limiting covariance
distribution and the locally integrable kernel `|x-y|^{-p}` is
supported on the diagonal, because the problem specifies the
separated two-point function. In the difference coordinate it is
a finite sum of derivatives of delta at the origin. Such terms
have homogeneity degrees `-3-k`, k a nonnegative integer, none
equal to `-p` for `1<p<2`. Exact dilation covariance makes every
coefficient zero. This supplies EP8 from the full target rather
than assuming away contact terms using the separated kernel alone.

### Nonnegative indicator sources can be reached by smooth bounds

For the original zero-field ferromagnet, every two-point function
is nonnegative. Approximate a ball or annulus indicator from below
and above by nonnegative smooth compactly supported functions.
Their original second and mixed moments sandwich the corresponding
indicator moments, since their weights and covariance entries are
nonnegative. Under RS, the limiting Riesz energy gap between the
upper and lower smooth bounds tends to zero: the indicators have
compact support, and `p<3` makes the kernel locally integrable.

Thus EP8 extends to the ball and annulus indicators used here.
No convergence of conditional expectations or of q is inferred
from weak convergence of the fields. We apply EP1 to each fixed
finite probe first, pass only its ordinary two-point moments to
the limit, and obtain a liminf lower bound for q.

## 4. Exact radial geometry of the shell witnesses

Let `B_a={x:|x|<a}` and write `V=|B_1|=4pi/3`. Define the
dimensionless pair integral

\[
 M_p(a,b)=V^{-2}\iint_{B_a\times B_b}|x-y|^{-p}\,dx\,dy.
 \tag{EP10}
\]

For `0<a<=b`, set `D=b-a` and `A=a+b`. The overlap volume of
the two balls at center separation r is

\[
 |B_a\cap(B_b+re_1)|=
 \begin{cases}
 4\pi a^3/3,&0\le r\le D,\\
 \displaystyle\frac{\pi}{12r}(A-r)^2
                    [r^2+2Ar-3D^2],&D<r<A,\\
 0,&r\ge A.
 \end{cases}
 \tag{EP11}
\]

This follows by adding the two spherical-cap volumes on their
intersection plane; it can also be obtained by integrating their
circular cross sections. Integrating `4pi r^(2-p)` times EP11
gives

\[
 \begin{split}
 M_p(a,b)
 &=\frac{3a^3D^{3-p}}{3-p}
    +\frac3{16}\left[
       I_6-3(A^2+D^2)I_4
       +(2A^3+6AD^2)I_3-3A^2D^2I_2\right],\\
 I_k&=\frac{A^{k-p}-D^{k-p}}{k-p}.
 \end{split}
 \tag{EP12}
\]

When `k=p`, use `I_k=log(A/D)`. If D=0, the coefficient of
I_2 is zero, so no `log 0` occurs. The same formula with the
appropriate interval endpoints gives the contribution from any
specified separation range. In particular,

\[
                  M_p(1,1)
       =\frac{9\,2^{3-p}}{(3-p)(4-p)(6-p)}.
 \tag{EP13}
\]

Choose the exterior annulus `A_(lambda,mu)=B_mu\setminus B_lambda`
with `1<=lambda<mu`. Its source cross energy and self energy are

\[
 \begin{split}
 C_p&=M_p(1,\mu)-M_p(1,\lambda),\\
 T_p&=M_p(\mu,\mu)+M_p(\lambda,\lambda)-2M_p(\lambda,\mu),\\
 r_p(\lambda,\mu)&=\frac{C_p^2}{M_p(1,1)T_p}.
 \end{split}
 \tag{EP14}
\]

Both energies refer to nonnegative indicator functions, so
`C_p>0` and `T_p>0`. Their convolution integrands are likewise
nonnegative, even though EP12 expands them with signed polynomial
coefficients. For the original equal-spin ball source and the
actual exterior annulus spin sum, EP1 and RS give

\[
        \liminf_{L\to\infty}\frac{q_{B_{\lambda L}}}{E S_L^2}
                          \ge r_p(\lambda,\mu).
 \tag{EP15}
\]

The normalization c and all volume factors cancel. Whether a
lattice point exactly on a spherical boundary is included has no
effect on the limiting indicator energies; smooth bounds cover
that convention as well.

### Whole-exponent certification, not endpoint extrapolation

The new checker partitions `[1,2]` into 128 rational cells
`[p_i,p_(i+1)]`. For separation `0<r<=1`, the kernel `r^{-p}`
increases with p; for `r>=1`, it decreases. The positive overlap
integrands therefore yield a cross-energy lower bound on a cell
by using p_i below one and p_(i+1) above one. Self-energy upper
bounds use the reverse choices. This bounds EP14 uniformly for
every exponent in the cell.

Every integral is evaluated by EP12 restricted at separation one.
For a rational base x and nonnegative rational exponent `m/n`,
the checker encloses `x^(m/n)` on the mesh `10^(-24)` by integer
n-th roots. The two inequalities defining the root interval are
checked with integers. The few logarithms use the positive series

\[
 \log x=2\sum_{j=0}^{N-1}\frac{z^{2j+1}}{2j+1}+R_N,
 \quad z=\frac{x-1}{x+1},\quad
 0\le R_N\le\frac{2z^{2N+1}}{(2N+1)(1-z^2)},
 \tag{EP16}
\]

for x>=1, with N=160. The reciprocal handles x<1. Signed
polynomial coefficients are paid by interval arithmetic.

For every cell the saved record contains rational bounds
`C_lower`, `S_upper`, `T_upper`, and the accepted lower ratio
`C_lower^2/(S_upper T_upper)`. The minimum of these rational
ratios is strictly greater than the displayed target:

\[
 \begin{array}{c|c|c|c}
 \lambda&\mu&\text{minimum certified ratio, diagnostic}&
                         \text{strict exact target}\\\hline
 7/5&7/4&0.1169953157\ldots&1/9\\
 5/2&25/8&0.0319035831\ldots&1/36.
 \end{array}
 \tag{EP17}
\]

No monotonicity of the normalized correlation in p is assumed.
Endpoint calculations at p=1,3/2,2 are only diagnostics. The
closed exponent interval is used for a uniform proof; RS itself
requires the open interval `(1,2)`.

## 5. Every fixed radial collar leaves a positive fraction under RS

There is also a simple analytic bound which needs no numerical
integration. Take the exterior annulus `[lambda,2lambda]` with
lambda>=1. Every source-to-annulus distance is at most
`1+2lambda`. The annulus volume is `7lambda^3 V`. Positivity
bounds its self energy by that of the entire outer ball. Therefore

\[
 r_p(\lambda,2\lambda)
 \ge \frac{49\lambda^p}
  {M_p(1,1)^2\,2^{6-p}(1+2\lambda)^{2p}}.
 \tag{EP18}
\]

The expression in EP13 is increasing for `1<=p<=2`, because
its logarithmic derivative is
`-log 2+1/(3-p)+1/(4-p)+1/(6-p)>0` already at p=1 and increases.
Thus `M_p(1,1)<=9/4`. Also `2^(6-p)<=32` and
`lambda/(1+2lambda)^2<1`. Uniformly on `[1,2]`,

\[
 \boxed{\quad
 r_p(\lambda,2\lambda)
    \ge\frac{49}{162}\frac{\lambda^2}{(1+2\lambda)^4}>0.
 \quad}
 \tag{EP19}
\]

Hence RS excludes `q/s->0` for any fixed radial collar ratio.
This does not exclude a sufficiently small positive plateau at a
large fixed ratio, and it does not quantify a sufficient ratio.
The lower bound behaves like a constant times `lambda^{-2}`;
it is deliberately crude compared with the exact thresholds EP17.
An increasing collar ratio escapes this fixed-ratio obstruction,
but BC's implementation cost and any free-merge transfer on that
new geometry must still be paid.

## 6. The optimal linear prediction for a filled ball

This section supplies an additional analytic result. It is kept
separate from the executed shell arithmetic. Work in the covariance
Hilbert space with inner product `E_p(f,g)` from EP8, without any
assumption on the random field's higher moments.

Put `s=(3-p)/2`, so `1/2<s<1`. The Riesz normalization and its
inverse are

\[
 C f(x)=\int|x-y|^{2s-3}f(y)\,dy,
 \quad C=\gamma_3(2s)(-\Delta)^{-s},
 \quad P=C^{-1}=\gamma_3(2s)^{-1}(-\Delta)^s,
\]
\[
 \gamma_3(2s)
   =\frac{2^{2s}\pi^{3/2}\Gamma(s)}{\Gamma(3/2-s)}.
 \tag{EP20}
\]

The normalization is checked in Dyda--Kuznetsov--Kwasnicki,
[Eqs. (7)--(12)](https://arxiv.org/pdf/1509.08529). The power
formula in Dyda [Theorem 1](https://arxiv.org/pdf/1103.3387), or
the n=l=0 specialization of Eq. (6) in the former paper, gives

\[
 (-\Delta)^s(1-|x|^2)^s_+
   =\frac{2^{2s}\Gamma(s+1)\Gamma(s+3/2)}{\Gamma(3/2)}
                          \qquad(|x|<1).
 \tag{EP21}
\]

These are the only special-function inputs taken from those
papers. The following exterior-prediction argument is an author
derivation. Set

\[
 u(x)=A_s(1-|x|^2)^s_+,
 \quad A_s=\frac{\pi^{3/2}\Gamma(3/2)}
      {s\Gamma(3/2-s)\Gamma(s+3/2)},
 \quad f=\mathbf1_{B_1},\quad t=f-Pu.
 \tag{EP22}
\]

By EP20--EP21, `Pu=f` in the ball, so t is supported outside.
Outside the ball u is zero and the singular-integral definition
of `(-Delta)^s` gives `Pu<=0`; hence t is a nonnegative exterior
density. It has an integrable boundary singularity of order at
most `distance^{-s}` and a decaying tail. Equivalently, its
exterior formula is a positive constant times
`integral_(B_1) u(y)|x-y|^{-3-2s}dy`.
There is no omitted boundary measure for s<1. In the truncated
singular-integral formula, the integrated contribution of a boundary
layer of width epsilon is `O(epsilon^(1-s))`; the interior
truncation error has the same bound using
`|D^2u|=O(distance^(s-2))`. Both vanish. Thus the pointwise
interior and exterior formulas also represent the distribution Pu.

The zero extension of u belongs to H^1 for `s>1/2`, hence has
finite H^s energy. Consequently Pu and t have finite covariance
norm. Since `C(Pu)=u`, every compact smooth exterior g obeys
`E_p(Pu,g)=integral u g=0`. The nonnegative t can be truncated
away from the boundary and infinity and smoothly approximated
by exterior tests in the covariance norm. Monotone convergence
of its positive Riesz energies proves this approximation; no
conditional-law limit is needed.

Thus `f=Pu+t` is the orthogonal decomposition into the residual
and the closed exterior linear span. In particular,

\[
 \mathcal E_p(t,t)=\mathcal E_p(f,t)
       =\mathcal E_p(f,f)-\int_{B_1}u(x)\,dx.
 \tag{EP23}
\]

This proves optimality within the exterior **linear** span. In
an arbitrary field with this covariance, its full exterior
conditional expectation can have a larger norm. Apply EP1 to
the finite smooth approximants, pass L to infinity under RS,
and then increase the approximants. This transfers the lower
bound to the original lattice liminf.

### The residual fraction and a uniform strict lower plateau

The beta integral of `(1-|x|^2)^s` is
`pi^(3/2) Gamma(s+1)/Gamma(s+5/2)`. Dividing EP23's residual
by the full ball variance `V^2 M_p(1,1)` gives

\[
 \boxed{\quad
 R(s)=\frac{\int_{B_1}u}{\mathcal E_p(f,f)}
 =\frac{\pi^{3/2}\Gamma(s+1)}
 {4\,2^{2s}(s+1/2)\Gamma(3/2-s)\Gamma(s+1/2)^2}.
 \quad}
 \tag{EP24}
\]

At the limiting endpoints,

\[
                         R(1/2)=\frac{\pi^2}{16},
                  \qquad R(1)=\frac16.
 \tag{EP25}
\]

The ratio decreases strictly on `[1/2,1]`. Indeed, for the
digamma function psi,

\[
 (\log R)'=
 \psi(s+1)-2\log2-\frac1{s+1/2}
       +\psi(3/2-s)-2\psi(s+1/2).
 \tag{EP26}
\]

The positivity of `psi'(x)=sum_(n>=0)(n+x)^{-2}` and
`psi(2)-psi(1)=1` bound the right side by
`1-2log2-1/(s+1/2)<=1/3-2log2<0`.
Thus `R(s)<pi^2/16` in the actual open range. The elementary
inequality `pi<22/7` gives
`1-pi^2/16>75/196>1/3`; it can be certified, for example, from
the positive integral
`integral_0^1 x^4(1-x)^4/(1+x^2) dx=22/7-pi`.
This proves EP3 with exact constants.

The p=1 endpoint is the ordinary Coulomb covariance and has
explained fraction 5/6; the p=2 endpoint has explained fraction
`1-pi^2/16`. These endpoints are limiting checks on the analytic
formula, not alternative candidates for the problem's open
exponent interval.

## 7. What this changes in the capture program

BC31 separates a compiled scan's residual as
`q+epsilon^2(s-q)`. The present lower witnesses show that q is
not simply an implementation error that more interior sweeps
must remove. Under the intended two-point scaling, a source
which fills its update ball cannot meet even BP's weaker
`q/s<=1/3` threshold asymptotically. A collar of width `2L/5`
still fails the `1/9` target for a radius-L source ball; a collar
of width `3L/2` fails the `1/36` target. The exact claims concern
the radial geometries and the original critical exterior record.

These lower tests do not invalidate BP's sufficient transfer
theorem, its finite 32-spin free anchor, or NF's finite free-prism
certificate. They constrain which growing geometry could supply
the needed premise. A larger collar changes the free reference
and its merge data; it cannot be inserted while keeping the
old finite gate without another comparison. Even when a plateau
bound is possible geometrically, it remains to prove an upper
bound in the original law and to pay the conditional solver.

The exact shell calculations and the analytic linear optimum use
only second moments of a potential limit. They neither establish
nor contradict its non-Gaussianity. The strict positive plateau
is compatible with any higher-order field law having the stated
covariance, and nonlinear prediction only strengthens it.

## 8. New record and provenance

The new [checker](exterior-plateau-certificate.py) and
[record](exterior-plateau-certificate.json) passed. From the unit:

```sh
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/exterior-plateau-certificate.py
```

They certify 256 exponent cells, exact root/log enclosures, and
the geometric ball-self identity. The gamma monotonicity proof
is analytic in EP26; the checker does not replace it by numerical
sampling. No Ising states or previous calculation are enumerated.

Dependencies:

- [BP](boundary-predictability-transfer.md), BP1--BP10: the
  original exterior record, plateau definition and threshold scopes.
- [NF](nonlinear-capture-flow.md), NF2 and NF8--NF10: the distinct
  finite free-prism target and the exact dynamical plateau.
- [BC](block-capture-hierarchy.md), BC27--BC32: the paid growing
  conditional projector and its unchanged exterior term.
- [Fixed problem](../input/problem.md): the unproved full-mesh,
  all-Schwartz second-moment target used only to explain RS.
- B. Dyda, *Fractional calculus for power functions*,
  [arXiv:1103.3387v2](https://arxiv.org/abs/1103.3387), Theorem 1:
  the ball power formula with the sign convention converted to
  the positive fractional Laplacian.
- B. Dyda, A. Kuznetsov and M. Kwasnicki,
  *Fractional Laplace operator and Meijer G-function*,
  [arXiv:1509.08529v1](https://arxiv.org/abs/1509.08529),
  Eqs. (6)--(12): the same specialization, Riesz normalization and
  Fourier inverse convention. The cited primary formulas were
  checked directly in this continuation.

The original two-point scaling premise, actual growing-collar
upper plateau, all-scale Binder bound and full conformal-limit
proposition remain open. No independent review is claimed.
