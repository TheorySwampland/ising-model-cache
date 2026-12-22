# A finite-strength obstruction to coefficient-one retained-response transfer

Date: 2026-10-27. Phase 2, session 1. Author proof and exact rational certificate. This note is a targeted continuation of [the disagreement-set comparison](non-gaussian-01.md). It does not alter that theorem.

## Result

The new coefficient-one order for a two-terminal elimination **does not extend to its Gaussian allocation posterior variance at every strength**, even on a five-spin ferromagnetic tree with a nonnegative two-spin source.

The counterexample uses exactly the same original and retained observation law and exactly the same output density. At the explicit finite strength \(t=48\),

\[
\boxed{
\operatorname{Var}(m_Y)>
\alpha^2\operatorname{Var}(m_{*,Y}),\qquad
\alpha=C_*/C.}
\tag{RR1}
\]

Here \(m_Y=\mathbb E(X^2/C\mid Y)\) is the original source response, and \(m_{*,Y}=\mathbb E(X_*^2/C_*\mid Y)\) is the response of its exact retained conditional mean. The new coefficient inequality DG23–DG25 continues to hold in this example.

The mechanism is a negative Gram entry between two actual conditional edge-energy predictors when a common hidden overlap spin is inferred from its leaves. This happens within an ordinary Ising model; no abstract substitute kernel or altered observation denominator is introduced.

## 1. Retained four-spin star and actual observation

Start with the zero-field star on vertices \(0,1,2,3\), centered at \(0\), with

\[
\tanh J_{01}=\tanh J_{02}=\frac12,
\qquad \tanh J_{03}=\frac9{10}.
\tag{RR2}
\]

Equivalently, \(e^{2J_{01}}=e^{2J_{02}}=3\) and \(e^{2J_{03}}=19\). Let \(\sigma,\tau\) be independent replicas of this retained law and \(q_i=\sigma_i\tau_i\).

Only the leaf overlaps are observed. At finite strength \(t\),

\[
Y_i=\sqrt t\,q_i+N_i,\quad i=1,2,3,
\tag{RR3}
\]

with independent standard normal noises, independent of the spins. There is no observation of \(q_0\).

For any retained spin observable \(A(\sigma)\), define its complete-leaf predictor by

\[
e_A(q_1,q_2,q_3)=\mathbb E[A(\sigma)\mid q_1,q_2,q_3]-\mathbb E A.
\]

In particular write \(e_{ij}\) for \(A=\sigma_i\sigma_j\). The complete-leaf Gram matrix is

\[
K_{ij,kl}=\mathbb E[e_{ij}e_{kl}].
\]

The three entries needed below are

\[
\begin{aligned}
K_{01,02}&=-\frac{25761549}{30876200000}<-\frac1{1200},\\
K_{02,02}&=\frac{1506459837}{15438100000},\\
K_{02,12}&=\frac{265281}{4940192}.
\end{aligned}
\tag{RR4}
\]

Thus the sought entrywise Gram positivity already fails at complete leaf observation.

## 2. Exact derivation of the negative entry

For a general zero-field star, let \(t_i=\tanh J_{0i}\) and \(s_i=t_i^2\). The edge spins \(\eta_i=\sigma_0\sigma_i\) are mutually independent, with mean \(t_i\). The corresponding second-replica edge spins are independent copies. Their products \(U_i=\eta_i\eta_i'\) are independent, with mean \(s_i\), and

\[
q_i=q_0U_i,
\]

where \(q_0\) is an independent fair sign. Given \(U_i\),

\[
\mathbb E(\eta_i\mid U_i)
=\frac{t_i}{1+s_i}(1+U_i).
\tag{RR5}
\]

Consequently, putting \(m(q)=\mathbb E(q_0\mid q_1,q_2,q_3)\),

\[
\mathbb E(\eta_i\mid q)
=\frac{t_i}{1+s_i}(1+q_i m(q)).
\tag{RR6}
\]

To sum explicitly, global flip permits setting \(q_3=+1\) and writing \(r_1=q_1q_3,\ r_2=q_2q_3\). The four possible relative-sign patterns have probabilities \(D(r_1,r_2)/4\), where

\[
\begin{aligned}
D(r_1,r_2)
&=1+s_1s_2r_1r_2+s_1s_3r_1+s_2s_3r_2,\\
N(r_1,r_2)
&=s_1r_1+s_2r_2+s_3+s_1s_2s_3r_1r_2,\\
m&=N/D.
\end{aligned}
\tag{RR7}
\]

All denominators are positive. For (RR2), \(s_1=s_2=1/4,\ s_3=81/100\), and the predictors needed in (RR4) are

\[
\begin{aligned}
e_{01}&=\frac25r_1m-\frac1{10},\\
e_{02}&=\frac25r_2m-\frac1{10},\\
e_{12}&=\frac4{25}\big[1+r_1r_2+(r_1+r_2)m\big]-\frac14.
\end{aligned}
\tag{RR8}
\]

The last expression follows because, given the whole edge-product vector \(U\), the first-replica edge spins remain independent, and \(U_1U_2=q_1q_2\). Summing \((D/4)e_Ae_B\) over four sign patterns gives exactly (RR4).

The sign is not a floating-point accident. For general \(s_1,s_2,s_3\), independence of the unobserved edge products gives

\[
K_{01,02}
=-\frac{t_1t_2}{(1+s_1)(1+s_2)}
\,\mathbb E[q_1q_2\operatorname{Var}(q_0\mid q)].
\tag{RR9}
\]

Moreover,

\[
D^2-N^2=\prod_{i=1}^3(1-s_i^2),
\]

and the sign of the expectation in (RR9) is the sign of

\[
(2-s_1^2-s_2^2)s_3^2+s_1^2s_2^2-1.
\tag{RR10}
\]

For equal \(t_1=t_2=t\), the Gram entry is negative whenever

\[
t_3^4>\frac{1+t^4}{2}.
\]

The chosen \(t=1/2,\ t_3=9/10\) satisfies this inequality. Equations (RR7)–(RR8), rather than this simplified sign criterion, supply all numerical fractions used in the counterexample.

## 3. Genuine two-terminal elimination realizing the failure

Now replace the retained edge \(02\) by a path \(0-z-2\), adding one physical spin \(z\). The original five-spin model has only the following edges:

\[
\begin{array}{c|c}
\text{edge}&\tanh J\\ \hline
01&1/2\\
03&9/10\\
0z&249/250\\
z2&125/249
\end{array}
\tag{RR11}
\]

All couplings are strictly positive and finite. The product of the two path transmissions is \(1/2\). Summing \(z\) therefore gives precisely the retained star (RR2), with no change to any other edge.

Choose the original nonnegative source

\[
X=\sigma_z+\sigma_1.
\tag{RR12}
\]

Conditioning on all retained spins gives

\[
X_*=\mathbb E(X\mid\sigma_0,\sigma_1,\sigma_2,\sigma_3)
=a\sigma_0+b\sigma_2+\sigma_1,
\]

where the standard degree-two Ising conditional mean gives

\[
a=\frac{92752}{93375},\qquad
b=\frac{499}{93375}.
\tag{RR13}
\]

Both coefficients are positive and \(a+b<1\). Directly,

\[
\begin{aligned}
\mathbb E(X^2\mid\sigma_R)
&=2+2a\sigma_0\sigma_1+2b\sigma_1\sigma_2,\\
X_*^2
&=1+a^2+b^2+
2a\sigma_0\sigma_1+2b\sigma_1\sigma_2
+2ab\sigma_0\sigma_2.
\end{aligned}
\tag{RR14}
\]

Thus the eliminated component has \(\nu_1=-2ab\), saturating the lower endpoint of DG20. The original centered quadratic coefficients are nonnegative and no larger than the corresponding retained-source coefficients: the \(02\) coefficient is reduced from \(2ab\) to zero, and the other two coefficients agree. This is an actual realization of the new coefficient-one comparison.

The original variance and retained variance are

\[
C=\mathbb E X^2=\frac{749}{250},
\qquad
C_*=\mathbb E X_*^2=\frac{17368247627}{5812593750},
\qquad
\alpha=\frac{17368247627}{17414530875}.
\tag{RR15}
\]

Since the retained one-replica marginal is exactly (RR2), its two-replica leaf-overlap distribution is also exactly the same in the original and retained experiments.

## 4. Positive variance gap under complete leaf observation

Define the centered complete-leaf responses

\[
F=\mathbb E[X^2-C\mid q_1,q_2,q_3],
\qquad
G=\mathbb E[X_*^2-C_*\mid q_1,q_2,q_3].
\]

By (RR14),

\[
F=2ae_{01}+2be_{12},
\qquad
G=F+2ab e_{02}.
\tag{RR16}
\]

Let \(d=2ab\). Using (RR4),

\[
\begin{aligned}
\Delta_\infty
&:=\operatorname{Var}F-\operatorname{Var}G\\
&=-2d\big(2aK_{01,02}+2bK_{02,12}\big)
-d^2K_{02,02}\\
&=\frac{146826481347896379533548}
{12224893264584569549560546875}
>\frac1{100000}.
\end{aligned}
\tag{RR17}
\]

This is approximately \(1.2010451\times10^{-5}\), but the proof uses the exact fraction and its rational comparison with \(1/100000\).

Adding a nonnegative \(02\) coefficient decreases the variance here because its cross Gram entry with the dominant \(01\) channel is negative. Hence positivity and order of the source coefficients cannot by themselves order the projected quadratic functional.

## 5. Explicit finite Gaussian strength with the common density retained

Let \(Y\) be the exact Gaussian observation (RR3). Every response uses the common output density

\[
p_t(y)=
\sum_{q\in\{-1,1\}^3}
\pi(q)\prod_{i=1}^3
\frac{1}{\sqrt{2\pi}}
\exp\!\left[-\frac12(y_i-\sqrt t\,q_i)^2\right],
\tag{RR18}
\]

where \(\pi\) is the actual retained-star leaf-overlap law. For example,

\[
\mathbb E(F\mid Y=y)=
\frac{\sum_q\pi(q)F(q)\prod_i\varphi(y_i-\sqrt t\,q_i)}
{p_t(y)}.
\]

No replacement, factorization, or approximation of this density is made.

Set

\[
\Delta_t=
\operatorname{Var}\mathbb E(F\mid Y)
-
\operatorname{Var}\mathbb E(G\mid Y).
\]

Total variance gives the exact relation

\[
\Delta_t
=\Delta_\infty
-\mathbb E\operatorname{Var}(F\mid Y)
+\mathbb E\operatorname{Var}(G\mid Y)
\geq
\Delta_\infty-\mathbb E\operatorname{Var}(F\mid Y).
\tag{RR19}
\]

The original source obeys \(0\leq X^2\leq4\), so \(F\) has oscillation at most four. Decode each leaf overlap by \(\widehat q_i=\operatorname{sign}Y_i\). Conditional expectation minimizes mean-square error, hence

\[
\begin{aligned}
\mathbb E\operatorname{Var}(F\mid Y)
&\leq\mathbb E\big(F(q)-F(\widehat q)\big)^2\\
&\leq16\,\mathbb P(\widehat q\neq q)\\
&\leq48\,\Phi(-\sqrt t)
\leq24e^{-t/2}.
\end{aligned}
\tag{RR20}
\]

The union bound is independent of correlations among the leaf overlaps. The standard bound \(\Phi(-x)\leq\frac12e^{-x^2/2}\), \(x\geq0\), follows directly from the Gaussian tail derivative comparison.

At \(t=48\), using only \(e>2\),

\[
\Delta_{48}
>
\frac1{100000}-\frac{24}{2^{24}}
=
\frac{56161}{6553600000}
>0.
\tag{RR21}
\]

Finally, by the tower property in the original and retained two-replica experiments,

\[
\begin{aligned}
\operatorname{Var}(m_Y)
-\alpha^2\operatorname{Var}(m_{*,Y})
&=\frac{\Delta_t}{C^2},\\
\operatorname{Var}(m_Y)
-\alpha^2\operatorname{Var}(m_{*,Y})
&>
\frac{40115}{42018013184}
\quad\text{at }t=48.
\end{aligned}
\tag{RR22}
\]

This proves (RR1) at a specified finite strength with a strictly positive rational lower bound.

The earlier negative Gram entry itself also persists at finite strength. Using the same decoder and the oscillation-two bound for each centered energy predictor gives
\(\lvert K_{01,02}(t)-K_{01,02}(\infty)\rvert\leq6e^{-t/2}\).
Thus (RR4) stays negative already at \(t=32\). The five-spin source counterexample uses \(t=48\) to keep its separate variance-gap proof elementary and explicit.

## 6. Reproducible rational certificate

The following short certificate computes the star predictors from its eight actual leaf-overlap outcomes by directly summing all pairs of its sixteen spin configurations. It checks the relevant Gram entries, the source coefficients, and the strict rational variance gap. There is no current truncation or numerical integration.

~~~python
from fractions import Fraction as F
from itertools import product, combinations

spin = list(product((-1, 1), repeat=4))
pair = list(combinations(range(4), 2))
weight = [
    3 ** (s[0] == s[1])
    * 3 ** (s[0] == s[2])
    * 19 ** (s[0] == s[3])
    for s in spin
]
Z = sum(weight)
assert Z == 640
mean = [
    sum(F(w, Z) * s[i] * s[j] for s, w in zip(spin, weight))
    for i, j in pair
]
record = {}
for sigma, w in zip(spin, weight):
    for tau, z in zip(spin, weight):
        q = tuple(sigma[i] * tau[i] for i in (1, 2, 3))
        row = record.setdefault(q, [0] * (1 + len(pair)))
        row[0] += w * z
        for k, (i, j) in enumerate(pair):
            row[k + 1] += w * z * sigma[i] * sigma[j]
assert sum(row[0] for row in record.values()) == Z * Z
K = [
    [
        sum(
            F(row[0], Z * Z)
            * (F(row[i + 1], row[0]) - mean[i])
            * (F(row[j + 1], row[0]) - mean[j])
            for row in record.values()
        )
        for j in range(len(pair))
    ]
    for i in range(len(pair))
]
i01, i02, i12 = map(pair.index, [(0, 1), (0, 2), (1, 2)])
assert K[i01][i02] == F(-25761549, 30876200000)
assert K[i02][i02] == F(1506459837, 15438100000)
assert K[i02][i12] == F(265281, 4940192)

t0, t2 = F(249, 250), F(125, 249)
assert t0 * t2 == F(1, 2)
a = t0 * (1 - t2 * t2) / F(3, 4)
b = t2 * (1 - t0 * t0) / F(3, 4)
assert (a, b) == (F(92752, 93375), F(499, 93375))
d = 2 * a * b
gap = (
    -2 * d * (2 * a * K[i01][i02] + 2 * b * K[i12][i02])
    - d * d * K[i02][i02]
)
assert gap == F(
    146826481347896379533548,
    12224893264584569549560546875,
)
assert gap > F(1, 100000)
assert F(1, 100000) - F(24, 2**24) == F(56161, 6553600000)
C = F(749, 250)
assert (F(1, 100000) - F(24, 2**24)) / C**2 == F(
    40115, 42018013184
)
print("Exact finite Ising source and Gaussian-strength certificate passed.")
~~~

## 7. Research consequence and scope

This counterexample rules out the universal coefficient-one, all-strength transfer
\(\operatorname{Var}(m_Y)\leq\alpha^2\operatorname{Var}(m_{*,Y})\)
under the same broad two-terminal hypotheses as TP. It also rules out proving that transfer by universal entrywise positivity of the actual pair-source posterior Gram matrix.

It does not contradict the coefficient order DG23–DG25 or its zero-strength source-Hessian consequence. It does not rule out a larger comparison constant, a source-dependent remainder, or a special critical-cubic estimate. The exact energy insertion and the sign of its projected cross response must still be retained.

The finite tree has heterogeneous couplings and is not the specified homogeneous critical three-dimensional lattice. It is a counterexample to the proposed general transfer mechanism, not to the original conformal scaling-limit problem.

The relevant prior finite-strength identity is TP19–TP23 in [Phase 1 unit 3.3.6, batch13-two-terminal-source.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch13-two-terminal-source.md). This note preserves its common normalized observation law exactly. All new identities and the counterexample are derived above; no external numerical observation or unreproduced helper is a proof premise.

