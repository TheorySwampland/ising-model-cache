# Small-source FK entropy, conditional covariance, and cluster Gaussian limits

Date: 2026-10-28, America/Los_Angeles. Phase 2, session 6, direction 6.
Continuation from main `019237b81ace44cb09e2da689831736680094289`.
The complete ENTRY.md was reread. This note continues the weighted-source
results in [fk-magnetic-elasticity.md](fk-magnetic-elasticity.md), without
changing the target model or its pressure normalization.

## 1. Results and scope

Let \(b(a)=P^{-1}(a^3)\), fix \(f\ge0\) in the real Schwartz space,
and set \(X_a=\Psi_a(f)\). In the actual zero-field ordinary FK law,
give every cluster \(C\) the mass

\[
 m_C=m_{a,C}(f)=b(a)\sum_{x\in C}f(ax),\qquad
 B_a=\sum_Cm_C^2,\qquad D_a=\sum_Cm_C^4.
 \tag{ST1}
\]

Let \(\mathcal H_a(t)\) be the ordinary-FK relative entropy produced
by the spatial source \(t b(a)f(ax)\), and \(\mathcal I_a(t)\) its
Fisher information in \(t\). The main deductions are:

1. **A uniform entropy expansion.** For every fixed \(t_0<\infty\),
   with \(C_6=\sup_a\mathbb E[|X_a|^6e^{t_0|X_a|}]<\infty\),

   \[
   \left|\mathcal H_a(t)-\frac{t^4}{8}\operatorname{Var}B_a\right|
       \le\frac{C_6}{6}t^6,\qquad0\le t\le t_0.
   \tag{ST2}
   \]

2. **One finite source detects covariance fluctuations.** Along any
   mesh sequence, \(\mathcal H_a(t_*)\to0\) for one fixed
   \(t_*>0\) if and only if \(\operatorname{Var}B_a\to0\).
   The latter implies entropy convergence to zero at every fixed
   source amplitude. Explicit two-sided comparison moduli are proved
   below; this implication is stronger than a formal Taylor expansion.

3. **Signed covariance control and a quantitative Gaussian limit.**
   If \(g\ge|f|\) is a nonnegative Schwartz envelope, then

   \[
   \left|\mathbb E e^{it\Psi_a(f)}
      -e^{-t^2\operatorname{Var}(\Psi_a(f))/2}\right|
      \le\frac{t^4}{4}\mathbb E D_a(g).
   \tag{ST3}
   \]

   The statement has a finite-dimensional version for signed test
   families. Vanishing \(\mathbb E D_a(g)\) is equivalent to the
   largest \(g\)-weighted FK cluster mass tending to zero in probability.

4. **An entropy-based fourth-cumulant certificate.** For \(f\ge0\),

   \[
   \left|
    -\kappa_4(X_a)-
      \left(2\mathbb E D_a-24\frac{\mathcal H_a(t)}{t^4}\right)
   \right|\le4C_6t^2,\qquad0<t\le t_0.
   \tag{ST4}
   \]

These are estimates for the actual pressure-normalized family. They do
not prove that a cluster mass vanishes or persists, that an entropy
vanishes, or that a variance has a unique limit. In particular, none
selects an exponent or a fixed pure-power amplitude. They distinguish
new geometric observables in every field subsequence while keeping
those missing asymptotics explicit.

## 2. Exact objects and uniform moments

At fixed mesh the weights are absolutely summable. Conditional on the
zero-field ordinary FK configuration, the cluster signs are independent
fair signs and

\[
 X_a=\sum_Cm_C\varepsilon_C,
 \quad\mathbb E[X_a^2\mid\omega]=B_a,
 \quad\mathbb E[X_a^4\mid\omega]=3B_a^2-2D_a.
 \tag{ST5}
\]

All these identities can first be proved for a finite source in a finite
free box, then passed to the actual critical free state and summable
source. The critical zero-field state and its Edwards–Sokal coupling
are those already used in the preceding note.

For the rest of a calculation suppress \(a,f\), and write

\[
 V_t=\sum_C\log\cosh(tm_C),\qquad
 T_t=\sum_Cm_C\tanh(tm_C),\qquad
 Z_t=\mathbb E_0e^{V_t}=\mathbb E_0e^{tX}.
 \tag{ST6}
\]

The source-tilted ordinary FK law has density \(e^{V_t}/Z_t\), denoted
by \(\varphi_t\); expectations and covariances in this law carry a
subscript \(t\). The functions \(B\), \(B^2\), \(V_t\), and \(T_t\)
are increasing under cluster mergers. The law \(\varphi_t\) is FKG
for \(t\ge0\), by the positive ghost-source construction, including
nonconstant vertex weights. The derivative identities are

\[
 \frac{d}{dt}\mathbb E_tF=\operatorname{Cov}_t(F,T_t)
 \quad(F\text{ independent of }t),\qquad
 \mathcal H'(t)=\operatorname{Cov}_t(V_t,T_t),\qquad
 \mathcal I(t)=\operatorname{Var}_t(T_t).
 \tag{ST7}
\]

The existing actual arbitrary-source comparison gives a constant
\(C_f\) such that, uniformly for \(0<a\le1\),

\[
 \log\mathbb E e^{uX_a}\le C_f(|u|+u^2),\qquad u\in\mathbb R.
 \tag{ST8}
\]

Indeed \(P(b(a))=a^3\) and the actual pressure ratio inequalities
bound each summand by
\(a^3\max(|u|f(ax),u^2f(ax)^2)\). The resulting Riemann sums are
uniformly bounded. Thus every quantity

\[
 C_{k,t_0}:=\sup_{0<a\le1}
   \mathbb E[|X_a|^k e^{t_0|X_a|}]
 \tag{ST9}
\]

is finite. For \(k=6\), one may take
\(1440\exp\{C_f[(t_0+1)+(t_0+1)^2]\}\).

For all positive integers \(k\), conditional Jensen gives
\(B^k\le\mathbb E[X^{2k}\mid\omega]\) at zero source. At positive
source the independent cluster colors have nonnegative means. Expanding
the even power shows that its conditional moment is at least the one
with fair colors: terms with odd occurrences on distinct clusters are
nonnegative. Consequently,

\[
 \mathbb E_t B^k
 \le\mathbb E_{\mu_t}X^{2k}
 =\frac{\mathbb E_0[X^{2k}e^{tX}]}{\mathbb E_0e^{tX}}
 \le\mathbb E_0[|X|^{2k}e^{t|X|}].
 \tag{ST10}
\]

In particular, \(\sup_{a,\,0\le t\le t_0}\mathbb E_tB^3\le C_6\).
This bound justifies the uniform remainders below without assuming
exponential moments of a quadratic cluster observable as a new input.

## 3. Uniform entropy and Fisher expansions

For \(u\ge0\), elementary integration of
\(0\le u-\tanh u\le u^3/3\) gives

\[
 0\le\frac{t^2}2B-V_t\le\frac{t^4}{12}D
       \le\frac{t^4}{12}B^2,
 \qquad
 0\le tB-T_t\le\frac{t^3}{3}D\le\frac{t^3}{3}B^2.
 \tag{ST11}
\]

For nonnegative powers of \(B\), Hölder gives
\(\mathbb E_t B^2\,\mathbb E_t B\le\mathbb E_tB^3\). Applying
\(|\operatorname{Cov}(Y,Z)|\le\mathbb E|YZ|+
\mathbb E|Y|\mathbb E|Z|\) to the remainders in (ST11) yields

\[
 \left|\mathcal H'(t)-\frac{t^3}{2}\operatorname{Var}_tB\right|
       \le\frac{t^5}{2}\mathbb E_tB^3.
 \tag{ST12}
\]

For completeness, decompose the difference as
\(\operatorname{Cov}_t(V_t-t^2B/2,T_t)
+(t^2/2)\operatorname{Cov}_t(B,T_t-tB)\).
The two bounds are \(t^5\mathbb E_tB^3/6\) and
\(t^5\mathbb E_tB^3/3\), respectively.

The changing FK law must also be included in the leading variance.
By (ST7),

\[
 \frac{d}{dt}\operatorname{Var}_tB
 =\operatorname{Cov}_t(B^2,T_t)
       -2\mathbb E_tB\operatorname{Cov}_t(B,T_t).
 \tag{ST13}
\]

Both covariances on the right are nonnegative by FKG. Since
\(T_t\le tB\), their two nonnegative contributions are bounded by
\(t\mathbb E_tB^3\) and \(2t\mathbb E_tB^3\). Thus

\[
 \left|\frac{d}{dt}\operatorname{Var}_tB\right|
       \le2t\mathbb E_tB^3,
 \qquad
 |\operatorname{Var}_tB-\operatorname{Var}_0B|\le C_6t^2.
 \tag{ST14}
\]

Combining (ST12)–(ST14) gives
\(|\mathcal H'(t)-(t^3/2)\operatorname{Var}_0B|\le C_6t^5\).
Integration from zero proves (ST2), with its stated uniform constant.
The same covariance decomposition applied to
\(\operatorname{Var}_t(T_t)-t^2\operatorname{Var}_tB\) gives

\[
 \left|\mathcal I_a(t)-t^2\operatorname{Var}_0B_a\right|
       \le\frac73 C_6t^4.
 \tag{ST15}
\]

Finite-source limits and source truncations preserve these inequalities,
by (ST9)–(ST10). They are uniform expansions of actual source-tilted
laws, not a Taylor expansion with a mesh-dependent unknown remainder.

## 4. Vanishing entropy at one fixed source is equivalent to covariance concentration

The expansion alone controls a subsequent small-\(t\) limit. The
following additional argument works at one prescribed \(t>0\).

### 4.1 Upper comparison

When clusters of masses \(m,n\) merge,

\[
 \Delta B=2mn,\qquad
 \Delta V_t=\log[1+\tanh(tm)\tanh(tn)]
             \in[0,t^2mn].
 \tag{ST16}
\]

Therefore both \((t^2/2)B+V_t\) and \((t^2/2)B-V_t\) are
merger-increasing. FKG at zero source implies

\[
 \operatorname{Var}_0V_t\le\frac{t^4}{4}\operatorname{Var}_0B.
 \tag{ST17}
\]

For a general nonnegative random variable \(V\), with
\(Z=\mathbb E e^V\), the entropy of its exponential tilt obeys

\[
 H\le\frac{\operatorname{Cov}(e^V,V)}Z
     \le\frac{(\mathbb E e^{2V})^{1/2}}Z
                         (\operatorname{Var}V)^{1/2}.
 \tag{ST18}
\]

The first inequality uses \(\log Z\ge\mathbb EV\).
Since \(V_t\ge0\), \(Z_t\ge1\); also convexity of log cosh gives
\(2V_t\le V_{2t}\). Thus

\[
 \boxed{
 \mathcal H_a(t)
  \le\frac{t^2}{2}
       \exp\!\left(\frac{K_a(2t)}2\right)
       (\operatorname{Var}B_a)^{1/2},
 \quad K_a(t)=\log\mathbb E e^{tX_a}.
 }
 \tag{ST19}
\]

The exponential factor is uniform in the mesh for every fixed \(t\).

### 4.2 Reverse comparison using truncated cluster covariance

For \(R>0\), put \(B_R=\min(B,R)\) and

\[
 c(t,R)=\frac{\tanh^2(t\sqrt R)}{4R}>0.
 \tag{ST20}
\]

The functions \(V_t\pm c(t,R)B_R\) are merger-increasing. For the
minus sign, when \(B\ge R\) the truncated quantity does not change.
When \(B<R\), the merging masses satisfy \(m,n\le\sqrt R\).
Concavity of tanh and \(\log(1+x)\ge x/2\), \(0\le x\le1\), give

\[
 \Delta V_t\ge
  \frac12\frac{\tanh^2(t\sqrt R)}{R}mn
     =c(t,R)\Delta B\ge c(t,R)\Delta B_R.
 \tag{ST21}
\]

FKG therefore implies
\(c(t,R)^2\operatorname{Var}B_R\le\operatorname{Var}V_t\).

A scalar entropy lower bound completes the comparison. For \(V\ge0\),
write \(\psi(s)=\log\mathbb E e^{sV}\). Then

\[
 H=\int_0^1s\psi''(s)\,ds
    \ge\frac{\operatorname{Var}_0V}{2Z^2}.
 \tag{ST22}
\]

Indeed, with \(V'\) an independent copy,
\(\psi''(s)=\mathbb E[e^{s(V+V')}(V-V')^2]/(2Z_s^2)
\ge\operatorname{Var}_0V/Z^2\), since \(Z_s\le Z\) on \([0,1]\).
Finally,
\(\operatorname{Var}B\le2\operatorname{Var}B_R+
2\mathbb E[(B-R)_+^2]\), and
\(\mathbb E[(B-R)_+^2]\le\mathbb EB^3/R\). Hence

\[
 \boxed{
 \operatorname{Var}B_a
  \le4c(t,R)^{-2}e^{2K_a(t)}\mathcal H_a(t)
         +\frac{2\mathbb E B_a^3}{R}.
 }
 \tag{ST23}
\]

All constants except the freely chosen \(R\) are bounded uniformly
in the mesh. Taking \(a\) to its limit first and then \(R\to\infty\)
proves the reverse implication. Quantitatively, when
\(0<\mathcal H_a(t)\le\min(1,t^6)\), take
\(R=\mathcal H_a(t)^{-1/3}\). Then

\[
 \operatorname{Var}B_a
 \le\left[
 \frac{64e^{2K_a(t)}}{\tanh^4 1}+2\mathbb E B_a^3
 \right]\mathcal H_a(t)^{1/3}.
 \tag{ST24}
\]

The zero-entropy case follows directly from (ST23) by letting
\(R\to\infty\). Thus, under the already proved uniform source
moments, the three statements are equivalent along any mesh sequence:

* \(\mathcal H_a(t_*)\to0\) for one fixed \(t_*>0\);
* \(\operatorname{Var}B_a\to0\);
* \(\mathcal H_a(t)\to0\) for every fixed \(t\ge0\).

This is concentration of a conditional covariance. Its mean
\(\mathbb E B_a=\operatorname{Var}X_a\) can still have several scale
limits; no statement about its amplitude or regular variation is implied.

## 5. Signed covariance domination and a quantitative cluster Gaussian theorem

### 5.1 The exact fourth-moment balance

Taking expectations in (ST5) gives

\[
 \kappa_4(X_a)=3\operatorname{Var}B_a-2\mathbb E D_a.
 \tag{ST25}
\]

For nonnegative weights, the bounded finite-volume Lee–Yang product
gives \(\kappa_4\le0\); the source moment bounds pass this to the
actual free-state source. Therefore

\[
 0\le\operatorname{Var}B_a\le\frac23\mathbb E D_a.
 \tag{ST26}
\]

This sign is used only for a nonnegative source. It is not asserted
for an arbitrary signed spin sum.

### 5.2 An FK variance bound for signed quadratic forms

For real functions \(f,k\), define

\[
 B_a(f,k)=\sum_Cm_{a,C}(f)m_{a,C}(k).
 \tag{ST27}
\]

Choose a nonnegative Schwartz envelope \(g\ge|f|,|k|\). A merger
changes \(B_a(g,g)\) by \(2m_g(C)m_g(D)\), while the absolute
change of \(B_a(f,k)\) is no larger. Thus
\(B_a(g,g)\pm B_a(f,k)\) are both increasing bond observables.
FKG gives

\[
 \boxed{
 \operatorname{Var}B_a(f,k)
   \le\operatorname{Var}B_a(g,g)
   \le\frac23\mathbb E D_a(g).
 }
 \tag{ST28}
\]

This also shows that entropy convergence for one positive envelope
forces all the dominated signed conditional covariances to concentrate,
by Section 4. Such an envelope exists for every fixed finite Schwartz
family; for compactly supported tests one may simply use a sufficiently
large smooth bump.

### 5.3 Gaussian approximation

For any real \(u\), Taylor's remainder gives

\[
 |\cos u-e^{-u^2/2}|\le u^4/6.
 \tag{ST29}
\]

Conditional independence of the cluster signs and a telescoping
product therefore imply, for real \(f\),

\[
 \left|\mathbb E e^{it\Psi_a(f)}
            -\mathbb E e^{-t^2B_a(f,f)/2}\right|
      \le\frac{t^4}{6}\mathbb E D_a(f).
 \tag{ST30}
\]

For a nonnegative random variable \(B\), Taylor's formula for
\(e^{-uB}\) around \(\mathbb EB\) gives

\[
 0\le\mathbb E e^{-uB}-e^{-u\mathbb EB}
       \le\frac{u^2}{2}\operatorname{Var}B,\qquad u\ge0.
 \tag{ST31}
\]

Take \(u=t^2/2\), use (ST28), and note that
\(D_a(f)\le D_a(g)\) when \(g\ge|f|\). This proves (ST3).

For a finite real Schwartz family \(f_1,\ldots,f_m\), choose
\(g\ge\max_i|f_i|\), write \(X_a^i=\Psi_a(f_i)\), and let
\(\Sigma_a=(\mathbb E X_a^iX_a^j)\). For every \(u\in\mathbb R^m\),

\[
 \boxed{
 \left|\mathbb E e^{i u\cdot X_a}
             -e^{-u^\mathsf T\Sigma_a u/2}\right|
       \le\frac{\|u\|_1^4}{4}\mathbb E D_a(g).
 }
 \tag{ST32}
\]

Therefore, if \(\mathbb E D_a(g)\to0\) and
\(\Sigma_a\to\Sigma\) along a mesh sequence, the vector converges
to the centered Gaussian with covariance \(\Sigma\). Covariance
convergence is an explicit hypothesis; the covariance may be degenerate.
The conditional covariance matrix also concentrates, by (ST28).

### 5.4 Equivalent largest-cluster condition

Let \(m_{*,a}(g)=\sup_Cm_{a,C}(g)\). Pointwise,

\[
 m_{*,a}(g)^4\le D_a(g)\le m_{*,a}(g)^2B_a(g,g)
                          \le B_a(g,g)^2.
 \tag{ST33}
\]

The uniform source moments make \(B_a^2\) uniformly integrable.
It follows that

\[
 \mathbb E D_a(g)\to0
 \quad\Longleftrightarrow\quad m_{*,a}(g)\to0
                    \text{ in probability}.
 \tag{ST34}
\]

For a quantitative version, for every \(\varepsilon>0\),

\[
 \mathbb E D_a(g)
 \le\varepsilon^2\mathbb E B_a(g,g)
   +(\mathbb E B_a(g,g)^4)^{1/2}
       \mathbb P(m_{*,a}(g)>\varepsilon)^{1/2}.
 \tag{ST35}
\]

Thus a genuinely small-cluster estimate would force Gaussian behavior
of the corresponding pressure-normalized field tangents. Conversely,
an established non-Gaussian marginal requires failure of (ST34) for a
positive envelope of its test. This is a necessary geometric
consequence, not a proof that the required large clusters exist.

## 6. What entropy concentration does not imply, and a non-Gaussian certificate

Equation (ST25) separates two effects. Random conditional covariance
contributes \(+3\operatorname{Var}B\), while discrete cluster colors
contribute \(-2\mathbb ED\). A small FK entropy suppresses the first
effect, not the second. Even one Ising spin with weight one has
\(B=D=1\), zero FK entropy, and \(\kappa_4=-2\). Thus entropy
concentration alone is not a Gaussianity criterion, even in the finite
ferromagnetic class. This example makes no assertion about which
regime occurs in the specified three-dimensional scaling family.

Combining (ST2) and (ST25) proves (ST4). It is a finite-source
certificate with a uniform error: if, along some mesh family,

\[
 \mathbb E D_a\ge d_0>0,\qquad
 \frac{\mathcal H_a(t)}{t^4}\le h_0,
 \qquad 2d_0-24h_0-4C_6t^2>0,
 \tag{ST36}
\]

then the negative fourth cumulant has that strictly positive uniform
lower bound. Existing pressure-family moment convergence carries it
to any field tangent selected from that family. Neither lower bound
on \(D_a\) nor the required entropy estimate is assumed proved here.

In particular, if entropy vanishes at one fixed source amplitude and
\(\liminf\mathbb ED_a>0\), Section 4 and (ST25) give

\[
 \liminf[-\kappa_4(X_a)]
       =2\liminf\mathbb E D_a>0.
 \tag{ST37}
\]

Persistent cluster fourth mass alone is insufficient for this
conclusion: the positive covariance-fluctuation term must still be
controlled. The present estimates do not exclude cancellation of the
two terms.

## 7. Conditional covariance records survive field subsequences

The construction gives more than scalar estimates. For a fixed
nonnegative source, \(B_a,D_a\) have uniformly bounded moments of
every fixed order, because \(D_a\le B_a^2\) and (ST10) applies.
The triples \((X_a,B_a,D_a)\) are therefore tight. After extraction,
let their joint limit be \((X,B,D)\). All fixed joint moments pass,
and (ST5), multiplied first by bounded continuous functions of
\((B_a,D_a)\), gives

\[
 \boxed{
 \mathbb E[X^2\mid B,D]=B,
 \qquad \mathbb E[X^4\mid B,D]=3B^2-2D.
 }
 \tag{ST38}
\]

For a finite test family, the random positive semidefinite matrices
\(B_a(f_i,f_j)\) are likewise tight: their traces have uniformly
bounded moments by conditional Jensen and the field's uniform mixed
moments. A further joint subsequence retains their interpretation as
conditional covariance matrices. No uniqueness of this extra record
or of the field law is inferred.

The entropy functions also have bounded derivatives on every fixed
source interval, from the preceding note's
\(0\le\mathcal H_a'(t)\le C_{4,t_0}t^3/2\). They can be extracted
locally uniformly along the same subsequence. The uniform expansion
then identifies the fourth-order coefficient of every such entropy
limit as \(\operatorname{Var}B/8\).

These records separate three issues still requiring actual scale
estimates: convergence of the mean covariance, concentration or
fluctuation of the conditional covariance, and persistence of
cluster-color fourth mass. The original fixed-amplitude and
full-law uniqueness problems remain separate from these subsequential
statements.

## 8. Sources, nonduplication, and open work

* [FK magnetic elasticity](fk-magnetic-elasticity.md), particularly
  Sections 2 and 6.1: the actual weighted-source FK tilt, its FKG
  property, entropy derivative, and pressure-family exponential
  bound. Its primary Edwards–Sokal and field-FK sources remain in
  force. This note develops the small-source coefficients and their
  consequences rather than re-establishing that coupling.
* [Pressure scaling](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-scaling.md),
  Section 2.3, and Newman–Wu,
  [arXiv:1708.08820v3](https://arxiv.org/html/1708.08820v3), Section 1
  and Proposition 13: the nonnegative weighted-spin Lee–Yang product.
  At fourth order it supplies precisely the sign used in (ST26).
* [Session-3 status](../../critical-3d-ising-conformal-limit-phase-2-session-3/output/status.md)
  was consulted at the continuation snapshot. That unit treats
  original-current separation and a variance-normalized field
  interface. None of its unproved positive Binder amplitudes is
  imported here, and its normalizer is not substituted for \(b(a)\).
* [Session-1 status](../../critical-3d-ising-conformal-limit-phase-2-session-1/output/status.md)
  was consulted for overlap. Its replica-observation and retained
  response results concern different observables. The quadratic FK
  envelope inequality (ST28) is derived directly above; no
  literature-priority claim is made.

The remaining work is to estimate these actual FK observables along
the prescribed mesh family. Neither a vanishing entropy nor a
persistent cluster fourth mass has been obtained. The note therefore
does not prove a non-Gaussian pressure tangent, V3, pure-power
normalization, full-sequence convergence, or conformal covariance.
