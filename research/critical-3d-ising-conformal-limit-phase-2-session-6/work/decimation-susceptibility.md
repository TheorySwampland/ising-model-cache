# Susceptibility drift transfers through exact decimation

Date: 2026-10-28, America/Los_Angeles. Phase 2, session 6,
direction 6. This is a forward extension of
[decimation-drift-transfer.md](decimation-drift-transfer.md). The imported
pressure comparison is used with its stated provenance and conventions;
the original cell-flow argument is not independently rechecked.

## 1. Outcome and exact objects

Let \(P\) be the magnetic pressure of the prescribed critical
nearest-neighbor Ising model, and let

\[
 Q_L(h)=L^{-3}P_{\mathrm{dec},L}(L^3h),\qquad
 D_L(h)=K L^{3/2}\frac{h}{\sqrt{P(h)}},\qquad
 K=\sqrt{\frac{29}{2\beta_c}},
 \tag{DS1}
\]

where \(P_{\mathrm{dec},L}\) is the pressure per retained site of the
**exact** marginal \(\tau_z=\sigma_{Lz}\), with integer \(L\ge2\).
Adopt the established comparison

\[
 P(h)\le Q_L(h)\le P(h)(1+D_L(h))^2.
 \tag{DS2}
\]

Write

\[
 r_F(h)=\frac{hF''(h)}{F'(h)},\qquad F=P\ \text{or}\ Q_L.
 \tag{DS3}
\]

The new actual-model estimates are

\[
 \boxed{
 |F^{(k)}(h)|\le(k-1)!\frac{F'(h)}{h^{k-1}}
       \le2(k-1)!\frac{F(h)}{h^k},\qquad k\ge2,
 }
 \tag{DS4}
\]

and, for \(D=D_L(h)\le1/16\),

\[
 \boxed{
 \frac{h^2|Q_L''(h)-P''(h)|}{P(h)}\le37\sqrt D,
 \qquad |r_{Q_L}(h)-r_P(h)|\le50\sqrt D.
 }
 \tag{DS5}
\]

Thus the susceptibility defect in
[pressure-amplitude.md](pressure-amplitude.md),
\(r_P(h)-(p-1)\), transfers to the exact coarse marginal with an
absolutely integrable error. No magnetic exponent, V3, or limiting
amplitude is assumed in these estimates. The constants are not optimized.

## 2. A derivative hierarchy from finite-volume Lee–Yang products

### Lemma 2.1

Let \(X=\sum_x c_x\sigma_x\), with \(c_x\ge0\), be a bounded weighted
spin sum in a finite zero-field ferromagnetic Ising system, and let
\(V>0\). Set

\[
 F_V(h)=V^{-1}\log\mathbb E e^{hX}.
 \tag{DS6}
\]

Then (DS4) holds for \(F_V\) at every \(h>0\).

**Proof.** Spin-flip symmetry makes the moment generating function even.
The finite-volume Lee–Yang theorem for nonnegative weighted spin sums
places all its zeros on the imaginary axis. This version allows some
\(c_x=0\); it also follows by adding a small positive coefficient at
those sites and using Hurwitz's theorem. Boundedness of \(X\) gives an
entire function of exponential type. Pairing its zeros gives

\[
 \mathbb E e^{zX}=\prod_j(1+z^2/\rho_j^2),\qquad
 \rho_j>0,\qquad \sum_j\rho_j^{-2}<\infty.
 \tag{DS7}
\]

Multiplicity is included. In the general Lee–Yang product there can be a
factor \(e^{Bz^2}\), \(B\ge0\); boundedness here forces \(B=0\).
Indeed the product is at least one on the real axis, so \(B>0\) would
contradict the exponential-type bound. The constant is fixed by the
value at zero, and evenness removes a linear factor. This is the same
bounded-variable product used in the earlier pressure-scaling note.

For \(f_\rho(h)=\log(1+h^2/\rho^2)\) and \(k\ge1\),

\[
 f_\rho^{(k)}(h)=(-1)^{k-1}(k-1)!
   \bigl[(h-i\rho)^{-k}+(h+i\rho)^{-k}\bigr].
 \tag{DS8}
\]

For \(k\ge2\),

\[
 \begin{aligned}
 |f_\rho^{(k)}(h)|
 &\le2(k-1)!(h^2+\rho^2)^{-k/2}\\
 &\le(k-1)!\frac{f_\rho'(h)}{h^{k-1}},
 \qquad f_\rho'(h)=\frac{2h}{h^2+\rho^2}>0.
 \end{aligned}
 \tag{DS9}
\]

The second inequality is equivalent to
\([h^2/(h^2+\rho^2)]^{(k-2)/2}\le1\). Summing (DS9) and dividing
by \(V\) gives the first inequality in (DS4). The sums and all their
derivatives converge uniformly on compact positive intervals, by
\(\sum_j\rho_j^{-2}<\infty\) and the displayed domination.
Finally,

\[
 h f_\rho'(h)=\frac{2h^2}{h^2+\rho^2}
              \le2\log(1+h^2/\rho^2)=2f_\rho(h),
 \tag{DS10}
\]

which proves the second inequality in (DS4) after summation.
\(\square\)

In particular,

\[
 |F_V'''(h)|\le\frac{2F_V'(h)}{h^2}
                  \le\frac{4F_V(h)}{h^3},\qquad
 |F_V^{(4)}(h)|\le\frac{6F_V'(h)}{h^3}
                  \le\frac{12F_V(h)}{h^4}.
 \tag{DS11}
\]

The fourth-derivative estimate will give a square-root transfer error
for susceptibility, improving the cube-root error obtainable by using
only the third derivative and a generic second-difference remainder.

### Passage to the actual infinite-volume pressures

The finite-volume realizations of \(P\) use the homogeneous ray
\(c_x=1\); those of \(Q_L\) use the sparse nonnegative ray
\(c_x=L^3\mathbf1_{\{x\in L\mathbb Z^3\}}\), per original volume.
One can use compatible finite periodic boxes, so their maximal weighted
spin sums divided by volume are one. Both finite pressures therefore
obey \(0\le F_V(h)\le h\). Their thermodynamic limits and their
identification with (DS1) are the imported exact-marginal inputs.

On each compact positive interval, (DS4), the bound \(F_V\le h\),
and the analogous first-derivative bound give uniform bounds on every
derivative. Bounds at the next order give equicontinuity. Arzelà–Ascoli
and the fundamental theorem of calculus therefore identify every
derivative subsequential limit with the corresponding derivative of
the pointwise pressure limit. Uniqueness identifies the full sequence.
It follows that \(P,Q_L\) are \(C^\infty\) on \((0,\infty)\), and
(DS4) passes to both of them. The factorial bounds also imply real
analyticity on each positive-field interval by Taylor's remainder
formula. This establishes the regularity needed below even though the
sparse ray has zero field at the omitted sites.

Convexity and GHS, along either nonnegative ray, also pass to the limit:

\[
 F''\ge0,\quad F'''\le0,\quad F(0)=0,\quad
 1\le\frac{hF'}F\le2,\quad 0\le r_F\le1.
 \tag{DS12}
\]

The upper bound on \(r_F\) also follows directly from (DS4) at \(k=2\)
and convexity. The retained marginal need not admit a ferromagnetic
pair-interaction presentation; the source ray is evaluated in the
original ferromagnetic model.

## 3. Second-derivative transfer by central differences

Fix \(h>0\), abbreviate \(Q=Q_L\), \(D=D_L(h)\), and suppose
\(0<D\le1/16\). Set

\[
 \delta=D^{1/4}\le\tfrac12,\qquad t=\delta h,
 \qquad
 S_F=\frac{F(h+t)-2F(h)+F(h-t)}{t^2}.
 \tag{DS13}
\]

The existing drift-transfer note proves
\(D_L(y)\le\sqrt{3/2}D\) on \([h/2,3h/2]\), and hence

\[
 0\le\varepsilon(y):=Q(y)-P(y)\le4D P(y)
           \quad(h/2\le y\le3h/2).
 \tag{DS14}
\]

At the center one also has \(\varepsilon(h)\le3DP(h)\). The
nonnegativity of \(\varepsilon\) gives

\[
 -6DP(h)\le
   \varepsilon(h+t)-2\varepsilon(h)+\varepsilon(h-t)
 \le4D\,[P(h+t)+P(h-t)]\le13DP(h).
 \tag{DS15}
\]

In the last step use \(P(h+t)\le(3/2)^2P(h)\) and
\(P(h-t)\le P(h)\). Consequently,

\[
 |S_Q-S_P|\le\frac{13D}{\delta^2}\frac{P(h)}{h^2}.
 \tag{DS16}
\]

To control the central-difference remainders, convexity and \(F(0)=0\)
give \(F(y)\le(y/h)F(h)\) for \(y\le h\), while the pressure
scale bound gives \(F(y)\le(y/h)^2F(h)\) for \(y\ge h\). Thus (DS11)
implies

\[
 \sup_{h/2\le y\le3h/2}|F^{(4)}(y)|
       \le96\frac{F(h)}{h^4}.
 \tag{DS17}
\]

Taylor's formula at \(h\), applied at \(h+t\) and \(h-t\), cancels
the odd terms and gives

\[
 |S_F-F''(h)|\le\frac{t^2}{12}
          \sup_{h-t\le y\le h+t}|F^{(4)}(y)|
       \le8\delta^2\frac{F(h)}{h^2}.
 \tag{DS18}
\]

Since \(Q(h)\le(1+D)^2P(h)\le2P(h)\), combining (DS16)–(DS18)
gives

\[
 \frac{h^2|Q''(h)-P''(h)|}{P(h)}
       \le24\delta^2+\frac{13D}{\delta^2}
       =37\sqrt D.
 \tag{DS19}
\]

This is the first assertion in (DS5).

For the normalized response, use the already derived first-derivative
estimate DT12:

\[
 \frac{h|Q'(h)-P'(h)|}{P(h)}\le13\sqrt D.
 \tag{DS20}
\]

Convexity gives \(Q'(h)\ge Q(h)/h\ge P(h)/h\), and \(r_P\le1\).
Therefore

\[
 \begin{aligned}
 |r_Q-r_P|
 &\le\frac{h|Q''-P''|}{Q'}
       +r_P\frac{|Q'-P'|}{Q'}\\
 &\le37\sqrt D+13\sqrt D=50\sqrt D.
 \end{aligned}
 \tag{DS21}
\]

This proves (DS5). It is an absolute estimate for the dimensionless
susceptibility ratio. It does not claim a relative estimate for
\(Q''/P''\), which would require a positive lower bound for \(r_P\).

## 4. The susceptibility primitive changes by an integrable error

The adopted actual magnetic lower bound is

\[
 P(h)\ge A h^{4/3}\qquad(0<h\le h_*),\qquad A>0.
 \tag{DS22}
\]

It yields

\[
 D_L(h)\le C_D L^{3/2}h^{1/3},\qquad C_D=K A^{-1/2}.
 \tag{DS23}
\]

For fixed \(L\), take \(h_0\le h_*\) with
\(C_D L^{3/2}h_0^{1/3}\le1/16\). Equation (DS5) gives

\[
 \boxed{
 \int_0^{h_0}|r_{Q_L}(h)-r_P(h)|\frac{dh}{h}
 \le300\sqrt{C_D}\,L^{3/4}h_0^{1/6}<\infty.
 }
 \tag{DS24}
\]

For **every** candidate \(p>1\), it follows that

\[
\begin{split}
 &\int_0^{h_0}[r_P(h)-(p-1)]\frac{dh}{h}
     \text{ converges as a finite signed improper integral}\\
 &\hspace{2em}\Longleftrightarrow
 \int_0^{h_0}[r_{Q_L}(h)-(p-1)]\frac{dh}{h}
     \text{ converges as a finite signed improper integral},
\end{split}
\tag{DS25}
\]

and also

\[
 \int_0^{h_0}|r_P(h)-(p-1)|\frac{dh}{h}<\infty
 \quad\Longleftrightarrow\quad
 \int_0^{h_0}|r_{Q_L}(h)-(p-1)|\frac{dh}{h}<\infty.
 \tag{DS26}
\]

The pressure-amplitude criterion PA3 and its absolute sufficient
version PA8 therefore transfer to the exact retained marginal with a
proved summable error. The statement is independent of whether either
criterion actually holds.

### Retained-site source units

Put \(H=L^3h\). Differentiation of (DS1) gives

\[
 Q_L'(h)=P_{\mathrm{dec},L}'(H),\qquad
 Q_L''(h)=L^3P_{\mathrm{dec},L}''(H),\qquad
 r_{Q_L}(h)=r_{\mathrm{dec},L}(H).
 \tag{DS27}
\]

Thus (DS25)–(DS26) can be written using
\(r_{\mathrm{dec},L}(H)-(p-1)\) and \(dH/H\) on
\((0,L^3h_0]\). The source rescaling is part of the transfer; it must
not be suppressed by comparing mismatched field arguments. If the
pressure amplitude eventually exists, the same conversion gives
\(P_{\mathrm{dec},L}(H)\sim A_P L^{3-3p}H^p\) when
\(P(h)\sim A_P h^p\).

### Optional comparison at matched inverse normalizers

With the notation of the drift-transfer note, let
\(b(a)=P^{-1}(a^3)\), \(\beta_L(a)=Q_L^{-1}(a^3)\), and
\(d_L(a)=D_L(b(a))\). Differentiating \(r_F\), and using GHS and
(DS4) at \(k=3\), gives

\[
 \frac{dr_F}{d\log h}
      =r_F(1-r_F)+\frac{h^2F'''(h)}{F'(h)},\qquad
 -2\le\frac{dr_F}{d\log h}\le\frac14.
 \tag{DS28}
\]

Hence \(r_F\) is 2-Lipschitz in logarithmic field. Since
\(\beta_L\le b\), \(D_L\) is increasing, and DT14 gives
\(|\log(\beta_L/b)|\le2d_L\), (DS5) yields

\[
 |r_{Q_L}(\beta_L(a))-r_P(b(a))|
       \le50\sqrt{d_L(a)}+4d_L(a)
       \le54\sqrt{d_L(a)}
 \tag{DS29}
\]

whenever \(d_L\le1/16\). The mesh bound
\(d_L(a)\le C_0L^{3/2}a^{3/4}\), \(C_0=K A^{-3/4}\), then gives

\[
 \int_0^{a_0}
 |r_{Q_L}(\beta_L(a))-r_P(b(a))|\frac{da}{a}
 \le144\sqrt{C_0}L^{3/4}a_0^{3/8},
 \tag{DS30}
\]

under the corresponding small-mesh condition. This is a comparison of
responses at equal pressure, in addition to (DS24)'s equal-source
comparison.

## 5. What has and has not been paid

The exact decimation error now transfers the pressure, its elasticity,
and its dimensionless susceptibility, with integrable errors. In
particular, a summable estimate for the susceptibility defect in a
retained-law construction can be carried back to the actual original
model by (DS24)–(DS27). The Lee–Yang input has a constructive use here:
it supplies uniform derivative bounds that prevent a small pressure
error from hiding an uncontrolled second-derivative error.

No estimate of \(r_{Q_L}-(p-1)\) itself has been proved. The original
and retained descriptions can still share the same nonsummable slow
drift. Establishing a convergent primitive, selecting an exponent, or
showing that a retained critical law has the needed stability remains
an independent research task. This note therefore does not prove fixed
amplitude, V3, full-law uniqueness, or the conformal-limit conjecture.

## 6. Sources and provenance

* [Decimation drift transfer](decimation-drift-transfer.md), DT1–DT8,
  DT12, DT14, and DT17: exact objects, imported cell-flow pressure
  comparison, positive-field scalar inequalities, first-derivative
  estimate, inverse comparison, and magnetic lower-bound provenance.
* [Pressure amplitude](pressure-amplitude.md), Proposition 2.1:
  susceptibility primitive and its relationship to fixed amplitude.
* [Session-2 pressure scaling](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-scaling.md),
  Section 2.3: the previously used bounded-variable Lee–Yang product.
* C. M. Newman and W. Wu, *Lee–Yang Property and Gaussian Multiplicative
  Chaos*, [arXiv:1708.08820v3](https://arxiv.org/html/1708.08820v3),
  Section 1 and Proposition 13: the nonnegative weighted-spin Lee–Yang
  property and the paired-zero product. The general product permits a
  Gaussian factor; boundedness removes it in Lemma 2.1.

The derivative hierarchy, central-difference transfer, and integrable
susceptibility comparisons are derived in this note. They are written
exploratory proofs, not an independent audit or a claim that the full
research goal has been solved.
