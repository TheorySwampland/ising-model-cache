# Mass-record density, logarithmic bubble growth, and peak–valley constraints

Date: 2026-10-28, America/Los_Angeles. Seventh exploration batch,
starting from main bf302bbe86c31ecef94fc7b8ae8ce0ceb0f332eb.
The complete unit entry and root guide were read in the parent research
context. Other units remain read-only. These are author derivations
from the named original-model inputs, without independent review or
a literature-priority claim.

## 1. Results and precise scope

All correlations below belong to the prescribed critical
nearest-neighbor Ising free state on \(\mathbb Z^3\). Put
\[
 G(x)=\langle\sigma_0\sigma_x\rangle,\qquad
 \chi_n=\sum_{|x|_\infty\le n}G(x),\qquad
 \mathcal B_n=\sum_{|x|_\infty\le n}G(x)^2.
 \tag{MD1}
\]
The bubble \(\mathcal B_n\) is an original two-point square sum.
It is not a Binder cumulant or a conditional FK cluster variance.

The finite history inequality SH3, proved in
[susceptibility-history-records.md](susceptibility-history-records.md),
has three further consequences.

**Improved density.** For every \(0<\delta<2/3\), there is
\(c_\delta>0\) such that
\[
 \boxed{\quad
 \liminf_{N\to\infty}\frac1N
 \#\{1\le j\le N:\chi_{2^j}\ge c_\delta2^{3j/2}\}
 \ge\delta.\quad}
 \tag{MD2}
\]
The previous SH4 conclusion allowed every density below \(1/2\).
The improvement uses monotonicity of the cumulative mass in addition
to its upper growth bound: a completed interval of large mass cannot
end immediately after its largest record.
The constant in (MD2) depends on the requested density. An assertion
at density exactly \(2/3\) with one common constant, an all-radius
\(n^{3/2}\) floor, and an optimality claim are not made.

**Bubble growth.** There are \(c>0,n_0<\infty\) such that
\[
 \boxed{\mathcal B_n\ge c\log n,\qquad n\ge n_0.}
 \tag{MD3}
\]
This follows directly from the discrete records already established
in SH14 and SH18; it does not require the improved density (MD2).
The proof identifies disjoint original annuli, each with a positive
bubble contribution. Bubble divergence was already proved by
Duminil-Copin--Panis. Their Remark 1.9 records the lower rate
\(\mathcal B_{16n}^2\ge c\log n\) in dimension three; (MD3) is a
further deduction using the susceptibility record estimates.
No converse from bubble divergence to a non-Gaussian field is used.
Section 5.1 also proves the uniform bound
\(\mathcal B_n(\beta)\ge c_{\beta_0}\log n\) for
\(\beta\in[\beta_0,\beta_c]\) and \(2\le n\le L(\beta)\).
Section 5.2 identifies the bubble, up to fixed multiplicative
constants, with the dyadic square-mass history; its regular-variation
consequences retain the separate angular-amplitude obligation.

**Finite peak–valley constraint.** Define
\[
 \alpha_n=\frac{\chi_n}{n^{3/2}},\qquad
 H_n=\max_{1\le k\le n}\frac{\chi_k}{k^{3/2}}.
 \tag{MD4}
\]
Then, for all sufficiently large \(n\),
\[
 \boxed{\alpha_n^2H_n\ge c.}
 \tag{MD5}
\]
If \(k_n\) attains the maximum in (MD4), it can be chosen so that
\[
 \frac{\chi_{k_n}}{k_n^{3/2}}\ge c\alpha_n^{-2},
 \qquad
 c\alpha_n^{-4}\le k_n\le Cn\alpha_n^2.
 \tag{MD6}
\]
Thus a sequence on which \(\alpha_n\to0\) necessarily has earlier,
diverging-amplitude peaks at radii \(k_n\to\infty\) with \(k_n/n\to0\).
The lower and upper bounds on \(k_n\) also recover the already-known
\(\chi_n\ge cn^{4/3}\); they do not improve that all-radius exponent.

## 2. Inputs and an exact growth envelope

The two inputs are SH3 and SH7:
\[
 \chi_n\left(\chi_n+n\sum_{k=1}^n\frac{\chi_k}{k^2}\right)
       \ge c n^3,\qquad
 \chi_L\le K(L/n)^2\chi_n\quad(L\ge n\ge1).
 \tag{MD7}
\]
The first uses the published reflected-current inequality at the
critical point, where its sharp length is infinite. The second is
the original sliding-scale infrared inequality. Its constant is
independent of the scale ratio. The ordinary infrared bound also
gives \(\chi_n\le Kn^2\).

Extend the mass to real radii by
\(\chi(R)=\chi_{\lfloor R\rfloor}\), \(R\ge1\), and define
\[
 A(R)=\sup_{r\ge R}(R/r)^2\chi(r).
 \tag{MD8}
\]
Integer rounding in (MD7) gives a fixed \(K_0<\infty\) such that
\[
 \chi(R)\le A(R)\le K_0\chi(R).
 \tag{MD9}
\]
The supremum is finite by the infrared bound; it need not be attained.
This is an auxiliary envelope of the original mass, not a new spin
state, a correlation function, or a substitute normalization.
Every final density statement below is transferred back to \(\chi\).

For \(R_2\ge R_1\), restricting the supremum gives
\(A(R_2)\le(R_2/R_1)^2A(R_1)\).
For the reverse monotonicity, take any \(r\ge R_1\). If \(r\ge R_2\),
its candidate in \(A(R_2)\) is at least its candidate in \(A(R_1)\).
If \(r<R_2\), then
\[
 (R_1/r)^2\chi(r)\le\chi(R_2)\le A(R_2).
\]
Taking the supremum proves
\[
 \boxed{A(R_1)\le A(R_2)\le(R_2/R_1)^2A(R_1).}
 \tag{MD10}
\]
Consequently \(u(t)=\log A(e^t)\), \(t\ge0\), is Lipschitz and
\[
 0\le u'(t)\le2\quad\hbox{for almost every }t.
 \tag{MD11}
\]
This exact Lipschitz bound removes the fixed multiplicative constant
that would otherwise be charged once per connected interval.

The discrete history bound transfers to this envelope. In fact,
for \(k\ge2\), (MD10) implies
\[
 \frac{\chi_k}{k^2}
 \le\frac{A(k)}{k^2}
 \le4\int_{k-1}^k\frac{A(r)}{r^2}\,dr.
\]
The \(k=1\) term is at most \(A(1)\). Apply (MD7) at
\(n=\lfloor R\rfloor\), then use \(R/2\le n\le R\), monotonicity,
and positivity. After a fixed enlargement of the initial radius,
\[
 \boxed{
 A(R)\left[
 A(R)+R\left(A(1)+\int_1^R\frac{A(r)}{r^2}\,dr\right)
 \right]\ge c_0R^3.}
 \tag{MD12}
\]
Only an upper bound on the old left side by a constant times the
new left side is used here.

## 3. Record growth and the amount of time occupied by large mass

Fix \(1<s<3/2\). In logarithmic coordinates set
\[
 p_s(t)=u(t)-st,\qquad
 m_s(t)=\max_{0\le v\le t}p_s(v),\qquad
 a_s=3/2-s>0.
 \tag{MD13}
\]
These functions are Lipschitz; \(m_s\) is nondecreasing.
Writing \(M_s(R)=e^{m_s(\log R)}\), one has
\(A(r)\le M_s(R)r^s\) for \(1\le r\le R\).
Thus
\[
 A(1)+\int_1^R A(r)r^{-2}\,dr
 \le C_sM_s(R)R^{s-1}.
\]
Insert this and \(A(R)\le M_s(R)R^s\) into (MD12):
\[
 M_s(R)\ge c_sR^{3/2-s},
 \qquad
 m_s(t)\ge a_st-C_s.
 \tag{MD14}
\]

At a contact with the running maximum,
\(p_s(t)=m_s(t)\), the same estimate uses
\(M_s(R)=A(R)/R^s\), so (MD12) gives
\[
 A(R)\ge b_s R^{3/2}
 \quad\hbox{at every such contact with }R\ge R_0,
 \tag{MD15}
\]
for a fixed \(b_s>0\).
Choose \(0<\varepsilon_s<b_s\), put \(t_0=\log R_0\), and let
\[
 E_s=\{t\ge t_0:u(t)>(3/2)t+\log\varepsilon_s\}.
 \tag{MD16}
\]
All increases of \(m_s\) after \(t_0\) occur in this open set.
Indeed, away from the running-maximum contact set, \(m_s\) is locally
constant. All its contacts after \(t_0\) belong to \(E_s\) by (MD15).
Absolute continuity therefore permits summing its increases over
the connected components of \(E_s\).

### 3.1 A completed component pays its own descending part

Consider a component \((a,b)\) of \(E_s\) with finite right endpoint.
If it crosses \(t_0\), clip its left endpoint to \(a=t_0\).
Write \(\ell=b-a\). At an ordinary endpoint,
\(u(a)=(3/2)a+\log\varepsilon_s\); at a clipped left endpoint,
the corresponding inequality is \(\ge\).
At the right endpoint equality always holds.
Consequently
\[
 u(b)-u(a)\le(3/2)\ell.
 \tag{MD17}
\]
For \(0\le r\le\ell\), monotonicity and the exact upper slope in
(MD10) give
\[
 u(a+r)-u(a)\le\min\{2r,(3/2)\ell\}.
 \tag{MD18}
\]
Subtract \(sr\). The maximum of
\(\min\{(2-s)r,(3/2)\ell-sr\}\) occurs at \(r=3\ell/4\).
Since \(m_s(a)\ge p_s(a)\),
\[
 \boxed{
 m_s(b)-m_s(a)
 \le \max_{a\le t\le b}(p_s(t)-p_s(a))
 \le k_s\ell,\qquad k_s=\tfrac34(2-s).}
 \tag{MD19}
\]
The factor \(3/4\) is the improvement over simply charging the
maximum record speed \(2-s\) throughout the component.
It uses both the ending mass and the nondecreasing original mass.

### 3.2 The unfinished terminal component causes no loss

If \(T\ge t_0\) is outside \(E_s\), all relevant components are
completed. Sum (MD19), using absolute continuity and (MD14):
\[
 |E_s\cap[t_0,T]|
 \ge\frac{m_s(T)-m_s(t_0)}{k_s}
 \ge\delta_s T-C_s',
 \qquad
 \delta_s=\frac{4}{3}\frac{3/2-s}{2-s}.
 \tag{MD20}
\]
This argument applies to countably many components by summing their
nonnegative increments and lengths.

Now suppose \(T\) lies inside a component beginning at \(a>t_0\).
Its left endpoint is outside \(E_s\), so (MD20) applies at \(a\).
The entire interval \((a,T]\) is good. Hence
\[
 \begin{split}
 |E_s\cap[t_0,T]|
 &=|E_s\cap[t_0,a]|+(T-a)\\
 &\ge\delta_sT-C_s'+(1-\delta_s)(T-a)
 \ge\delta_sT-C_s'.
 \end{split}
 \tag{MD21}
\]
For a component already containing \(t_0\), the same claim follows
from \(|E_s\cap[t_0,T]|=T-t_0\) after enlarging \(C_s'\).
The argument also covers an unbounded terminal component.
Thus (MD20) holds for every \(T\), not merely for a selected
sequence of completed intervals.

As \(s\downarrow1\), \(\delta_s\uparrow2/3\).
The threshold \(\varepsilon_s\) is fixed once \(s\) is fixed.
No limit in \(s\) is taken inside a single threshold assertion.

## 4. Return to the original dyadic lattice mass

If
\[
 t\in E_s\cap[(j-1)\log2,j\log2],
\]
then (MD9) and monotonicity give
\[
 \chi_{2^j}\ge\chi(e^t)
 \ge K_0^{-1}A(e^t)
 >\frac{\varepsilon_s}{K_0\,2^{3/2}}\,2^{3j/2}.
 \tag{MD22}
\]
Every logarithmic interval has length \(\log2\). Therefore, with
\(c_s^*=\varepsilon_s/(K_0\,2^{3/2})\), (MD20)--(MD21) imply
the finite-prefix estimate
\[
 \boxed{
 \#\{1\le j\le N:\chi_{2^j}\ge c_s^*2^{3j/2}\}
 \ge\delta_sN-C_s'',\qquad N\ge1.}
 \tag{MD23}
\]
Choosing \(s>1\) sufficiently close to one proves (MD2).
The future supremum in the proof has disappeared from the conclusion.

The same proof transfers to any fixed geometric grid, with a changed
threshold, because only monotonicity and the length of one log interval
were used in (MD22).

## 5. Each discrete mass record contributes a bubble annulus

For this consequence it suffices to use the previously proved discrete
record theorem. Fix an integer \(\lambda\ge2\) and \(1<s<3/2\).
Let \(n_j=\lambda^j\), and retain the strict records of
\(\chi_{n_j}/n_j^s\).
At such a record, SH14 and the record comparison give
\[
 \chi_{n_j}\ge c_{s,\lambda}n_j^{3/2},\qquad
 \chi_{n_{j-1}}\le\lambda^{-s}\chi_{n_j}.
 \tag{MD24}
\]
The annulus
\(\mathcal A_j=\{x:n_{j-1}<|x|_\infty\le n_j\}\)
therefore has original correlation mass at least
\((1-\lambda^{-s})\chi_{n_j}\). Its number of sites is at most
\(C n_j^3\). Cauchy--Schwarz gives
\[
 \sum_{x\in\mathcal A_j}G(x)^2
 \ge\frac{(\chi_{n_j}-\chi_{n_{j-1}})^2}{|\mathcal A_j|}
 \ge c'_{s,\lambda}>0.
 \tag{MD25}
\]
The annuli are disjoint, including when consecutive indices are records.
SH18 supplies at least
\[
 \frac{(3/2-s)N-D_{s,\lambda}}
 {2-s+\log_\lambda C_{\rm IR}}
 \tag{MD26}
\]
records through \(N\), before removal of the fixed initial exceptions.
The denominator is positive after taking \(C_{\rm IR}\ge1\).
Summing (MD25) gives
\[
 \mathcal B_{\lambda^N}\ge cN-C.
 \tag{MD27}
\]
For arbitrary \(n\), take \(N=\lfloor\log_\lambda n\rfloor\) and
use monotonicity of \(\mathcal B\). Enlarging the initial radius
absorbs the additive constant and proves (MD3).

Neither the lower-density mass theorem alone nor
\(\chi_n^2/|[-n,n]^3|\) alone would justify summing over scales:
they need not identify disjoint mass. The record comparison in
(MD24) supplies precisely the missing annular separation.

### 5.1 Uniform subcritical records up to the actual sharp length

Fix \(0<\beta_0<\beta_c\), and now let
\(\beta\in[\beta_0,\beta_c]\). Use the infinite-volume free-state
quantities \(G_\beta,\gamma_\beta,\chi_n(\beta)\) and
\(\mathcal B_n(\beta)\) at this actual coupling.
Let \(L(\beta)\) be the sharp length in Duminil-Copin--Panis,
Definition 1.1, with \(L(\beta_c)=\infty\).
There is a constant \(c=c(\beta_0)>0\) such that
\[
 \boxed{
 \mathcal B_n(\beta)\ge c\log n,\qquad
 \beta_0\le\beta\le\beta_c,\quad 2\le n\le L(\beta),\quad n\in\mathbb N.}
 \tag{MD27a}
\]
No constant shrink of the sharp-length horizon is necessary.
The following proof explains why the appearance of \(\chi_{4n}\)
in the reflected-current inequality does not impose \(4n\le L(\beta)\).

The primary Theorem 1.3 gives, uniformly for \(N_1\le n\le L(\beta)\),
\[
 \gamma_\beta(n)\ge
 \frac{c_1/\beta}
 {\chi_{4n}(\beta)+n\sum_{k=0}^{4n}(k+2)\gamma_\beta(k)}.
 \tag{MD27b}
\]
MMS gives
\(\gamma_\beta(k)\le C\chi_k(\beta)/k^3\).
The sliding infrared Theorem 5.6 applies at all pairs of scales
for every \(\beta\le\beta_c\), with a coefficient \(C/\beta\).
Consequently, on the fixed compact coupling interval,
\[
 \chi_L(\beta)\le K_{\beta_0}(L/\ell)^2\chi_\ell(\beta)
 \quad(L\ge\ell\ge1).
 \tag{MD27c}
\]
In particular \(\chi_{4n}(\beta)\le C_{\beta_0}\chi_n(\beta)\),
even if \(4n>L(\beta)\). The same estimate bounds
\(\sum_{n<k\le4n}\chi_k(\beta)/k^2\) by
\(C_{\beta_0}\chi_n(\beta)/n\). The \(k=0\) term is absorbed
by \(\chi_1(\beta)\), since \(G_\beta(0)=1\).
Thus (MD27b), followed by
\(\gamma_\beta(n)\le C\chi_n(\beta)/n^3\), gives
\[
 \chi_n(\beta)\left[
 \chi_n(\beta)+n\sum_{k=1}^n\frac{\chi_k(\beta)}{k^2}
 \right]\ge c_{\beta_0}n^3,
 \quad N_1\le n\le L(\beta).
 \tag{MD27d}
\]
The lower coefficient \(1/\beta\) in (MD27b) is at least
\(1/\beta_c\); all upper comparison coefficients are controlled
by \(1/\beta_0\).

Fix \(\lambda\ge2\) and \(1<s<3/2\), and stop the geometric grid
at any \(N\) with \(\lambda^N\le L(\beta)\).
All the discrete SH record arguments use only past scales and
the history inequality at the grid radius being considered.
More explicitly, at a record the bound
\(\chi_k(\beta)\le\lambda^s\chi_{\lambda^j}(\beta)
(k/\lambda^j)^s\), \(k\le\lambda^j\), inserted into (MD27d)
gives the uniform floor
\(\chi_{\lambda^j}(\beta)\ge c_{s,\lambda,\beta_0}
\lambda^{3j/2}\).
For the finite running maximum
\[
 M_j(\beta)=\max_{0\le i\le j}
 \frac{\chi_{\lambda^i}(\beta)}{\lambda^{si}},
\]
the same insertion gives
\(M_j(\beta)\ge c_{s,\lambda,\beta_0}\lambda^{(3/2-s)j}\).
The upper bound \(\chi_1(\beta)\le27\) controls its initial value
uniformly. Each logarithmic maximum increment is at most
\(2-s+\log_\lambda K_{\beta_0}\), by (MD27c).
Therefore the number of strict records satisfies
\[
 \#\mathcal R_\beta(N)
 \ge
 \frac{(3/2-s)N-D_{s,\lambda,\beta_0}}
 {2-s+\log_\lambda K_{\beta_0}},
 \qquad \lambda^N\le L(\beta),
 \tag{MD27e}
\]
after taking \(K_{\beta_0}\ge1\).

At every record beyond the fixed initial exceptions, the annular
argument (MD24)--(MD25) now pays a uniform positive bubble mass.
It follows that
\(\mathcal B_{\lambda^N}(\beta)\ge cN-C\) throughout the stopped
grid. For an arbitrary \(n\le L(\beta)\), choose
\(N=\lfloor\log_\lambda n\rfloor\). Monotonicity gives
\(\mathcal B_n(\beta)\ge c\log n-C\).
Enlarge a fixed initial radius to absorb the additive constant,
then use \(\mathcal B_n(\beta)\ge1\) to cover the remaining
finite range. This proves (MD27a).

This is a uniform finite-radius consequence, with the actual
temperature and sharp-length cutoff retained. It does not apply
the critical infinite-horizon density conclusion beyond
\(L(\beta)\), replace the sharp length by a pressure length,
or assert comparison of critical and subcritical field laws.

### 5.2 The bubble is equivalent to the square-mass history

There are fixed \(0<c<C<\infty\) such that
\[
 \boxed{
 c\sum_{j=0}^N\frac{\chi_{2^j}^2}{2^{3j}}
 \le\mathcal B_{2^N}
 \le C\sum_{j=0}^N\frac{\chi_{2^j}^2}{2^{3j}},
 \qquad N\ge0.}
 \tag{MD27f}
\]
Only positivity and MMS enter this comparison. In particular its
constants can be chosen uniformly for the nearest-neighbor free
states with \(\beta\le\beta_c\). The critical notation is used below.

For \(j\ge1\), let
\[
 a_j=\chi_{2^j}-\chi_{2^{j-1}},\qquad a_0=\chi_1.
\]
On the shell \(2^{j-1}<|x|_\infty\le2^j\), MMS and the
axis-to-interior-mass estimate give
\[
 G(x)\le C\frac{\chi_{2^j}}{2^{3j}}.
 \tag{MD27g}
\]
Multiply this supremum by the shell's correlation mass \(a_j\),
and use \(a_j\le\chi_{2^j}\). The initial cube has
\(\mathcal B_1\le\chi_1^2\). Summing proves the upper bound
in (MD27f).

For the converse, Cauchy--Schwarz on the disjoint shells, including
the initial cube, gives
\[
 \sum_{j=0}^N\frac{a_j^2}{2^{3j}}
 \le C\mathcal B_{2^N}.
 \tag{MD27h}
\]
Put \(d_j=2^{-3j/2}a_j\) and \(b_j=2^{-3j/2}\chi_{2^j}\).
The exact cumulative relation is
\[
 b_j=\sum_{k=0}^j2^{-3(j-k)/2}d_k.
 \tag{MD27i}
\]
The convolution kernel has \(\ell^1\) norm
\((1-2^{-3/2})^{-1}\). The elementary \(\ell^1\)-\(\ell^2\)
convolution inequality therefore gives
\[
 \sum_{j=0}^N b_j^2
 \le(1-2^{-3/2})^{-2}\sum_{j=0}^N d_j^2
 \le C\mathcal B_{2^N},
 \tag{MD27j}
\]
which proves the lower bound. The initial cube is essential:
it accounts for the correlation at the origin and the early
constant part of the cumulative mass.

Return now to the critical Euclidean mass
\(C(R)=\sum_{|x|_2\le R}G(x)\) used in RM1.
Fixed-factor cube/ball comparison and the original mass doubling
bound give \(C(R)\asymp\chi_{\lfloor R\rfloor}\) for \(R\ge2\).
Monotonicity on each dyadic interval, and the same fixed-factor
comparison for the final incomplete interval, turn (MD27f) into
\[
 \boxed{
 \mathcal B_{\lfloor R\rfloor}
 \asymp
 1+\int_1^R\frac{C(r)^2}{r^3}\,\frac{dr}{r},
 \qquad R\ge2.}
 \tag{MD27k}
\]
This is an equivalence up to constants, not an exact identity.

Suppose, as a separate premise, that \(C\) is regularly varying
with index \(\rho>3/2\). Then
\[
 \boxed{
 \mathcal B_{\lfloor R\rfloor}\asymp\frac{C(R)^2}{R^3}.}
 \tag{MD27l}
\]
One can see this directly on the dyadic sum. Choose
\(0<\epsilon<\rho-3/2\). Regular variation eventually gives
\(C(r/2)\le2^{-(\rho-\epsilon)}C(r)\).
Iterating backwards bounds the square-mass history relative to
its terminal term by the convergent geometric series with ratio
\(2^{-(2\rho-3-2\epsilon)}\). The finitely many early terms
are absorbed because \(C(R)^2/R^3\to\infty\). The terminal
term gives the reverse bound.

At the endpoint \(\rho=3/2\), write
\(\ell(R)=C(R)/R^{3/2}\). The correct conclusion retains its
whole history:
\[
 \boxed{
 \mathcal B_{\lfloor R\rfloor}
 \asymp1+\int_1^R\ell(r)^2\,\frac{dr}{r}.}
 \tag{MD27m}
\]
SH32 already forces \(\ell\) to be bounded below eventually
under this endpoint regular-variation premise.
If \(\ell(R)\to A\in(0,\infty)\), the integral in (MD27m) is
asymptotic to \(A^2\log R\), so
\(\mathcal B_{\lfloor R\rfloor}\asymp\log R\).
For a general slowly varying \(\ell\), the integral is not
replaced by \(\ell(R)^2\log R\).
None of (MD27k)--(MD27m) supplies an exact bubble amplitude:
the cube/ball and shell comparisons do not determine the
angular shape of the two-point function.

## 6. An endpoint valley requires a larger, earlier peak

Fix a sufficiently large integer \(n\), and abbreviate
\(\chi=\chi_n\), \(H=H_n\).
For \(1\le k\le n\), two distinct bounds are available:
\[
 \chi_k\le \min\{H k^{3/2},\chi\}.
 \tag{MD28}
\]
Let \(K=(\chi/H)^{2/3}\). Since
\(\chi/n^{3/2}\le H\le\chi\), one has \(1\le K\le n\).
Splitting the sum at \(K\), with integer rounding absorbed,
\[
 \begin{split}
 \sum_{k=1}^n\frac{\chi_k}{k^2}
 &\le H\sum_{k\le K}k^{-1/2}
       +\chi\sum_{k>K}k^{-2}\\
 &\le C H^{2/3}\chi^{1/3}.
 \end{split}
 \tag{MD29}
\]
Also \(\chi\le Hn^{3/2}\), so
\(\chi^2\le nH^{2/3}\chi^{4/3}\).
Inserting these upper bounds in the history inequality yields
\[
 cn^3\le CnH^{2/3}\chi^{4/3},
 \qquad
 H\chi^2\ge cn^3.
 \tag{MD30}
\]
This is (MD5).

Take an integer \(k_n\) attaining \(H_n\). Monotonicity gives
\[
 H_n k_n^{3/2}=\chi_{k_n}\le\chi_n
                 =\alpha_n n^{3/2}.
 \tag{MD31}
\]
Use \(H_n\ge c\alpha_n^{-2}\) in (MD31) to obtain
\(k_n\le Cn\alpha_n^2\).
The ordinary infrared bound gives
\(H_n=\chi_{k_n}/k_n^{3/2}\le Ck_n^{1/2}\),
which gives \(k_n\ge c\alpha_n^{-4}\).
Together these prove (MD6).

Combining the two radius restrictions gives
\(\alpha_n\ge cn^{-1/6}\), equivalently the earlier
\(n^{4/3}\) all-radius susceptibility bound.
Its historical attribution in SH10 and session 3's NE24--NE25
is unchanged. The additions here are the size and location of
the compensating peak, not that exponent.

## 7. Consequences and remaining normalization obligations

The mass-good scales in SH4 may now be chosen with every lower
density below \(2/3\). Accordingly, the original variance-normalized
iid prefix consequence SH29a--SH29c holds on these larger-density
sets: the inherited nonlinear response budget tends to one in
\(L_R=o(\chi_R)\) visits. The original conditional Ising weights
remain unchanged. This still does not bound \(L_R/W_R\), provide
an \(O(W_R)\) response prefix, or pay a fixed-time magnetic response.

At the endpoint normalization \(R^{-9/4}\), a fixed positive compact
source, and also the Gaussian source, has variance comparable to
\(\alpha_R\). These comparisons follow from the original
fixed-factor mass comparison and heat identity already used in
SH23 and RM33. Thus (MD6) also quantifies why endpoint variance
collapse at some scales is incompatible with uniformly bounded
endpoint variance on all earlier large scales.

The nonzero-tight pure-power restriction \(9/4\le q\le5/2\)
from SH5 is unchanged. Neither (MD2), (MD3), nor (MD5) proves
regular variation, a fixed nonzero amplitude, non-Gaussianity,
full-law uniqueness, angular covariance, or conformal invariance.
In particular, divergent bubble mass is not used as a converse
to a sufficient Gaussian-triviality criterion.

## 8. Source ledger

* [susceptibility-history-records.md](susceptibility-history-records.md),
  blob 4c19736b33f600e1bc1d1c208953879679452b04 in commit
  69d1536acfc2ee943bdc5aaec412ed5f2b7e5203: SH3, SH7,
  SH14 and SH18 are the adopted finite history and record inputs.
  Their reflected-current and earlier \(n^{4/3}\) provenance is
  retained. SH29a--SH29c supplies the already-attributed iid
  prefix consequence.
* Duminil-Copin--Panis,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
  Theorem 1.3, equation (1.13), and the critical sharp-length
  statement: the original reflected-current input. Theorem 1.8
  and Remark 1.9 prove bubble divergence and the stated explicit
  lower rate. No assumed pointwise exponent enters this note.
* Aizenman--Duminil-Copin,
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
  Proposition 5.1 and Theorem 5.6, equation (5.24):
  MMS and sliding-scale infrared control
  in every dimension greater than two, used here at the fixed
  three-dimensional critical coupling. No four-dimensional
  Gaussian conclusion is imported.
* [radial-mass-normalization.md](radial-mass-normalization.md),
  blob 3bb1e2c10b00ee658e79d4d845d137c095d43ffb:
  original radial/heat comparisons and the distinction between
  a cumulative mass estimate and an angular covariance theorem.

The growth-envelope construction, completed-interval record estimate,
annular bubble sum, and finite peak–valley calculation are derived
above. No independent review or claim of literature novelty is made.

## Eighth-batch continuation

[Actual replica overlap](replica-overlap-normalization.md) applies
the bubble and mass-history estimates to two independent copies
of the original model. Under canonical normalization
\(\sqrt{R^3B_R}\), the overlap has a full unit white-noise limit
exactly when the bubble is slowly varying. The note credits
session 1's existing signal-collapse equivalence and overlap FKG.
At radial mass index \(3/2\), it proves this canonical limit and
non-tightness of the naive product normalization. These are
composite-field results; they do not select the magnetic law.
