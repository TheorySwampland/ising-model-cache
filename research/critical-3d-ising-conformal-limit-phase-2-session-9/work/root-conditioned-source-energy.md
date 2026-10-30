# Exact cluster partition factors for full reflected magnetic sources

Date: 2026-10-29 (America/Los_Angeles). Fifteenth exploration batch,
starting from main@6a41cfee1244e2ca767db896370cc0484056e14f.
The unit entry was read in full. These are author-level exploratory
derivations, without independent review, formal certification, or a
literature-priority claim. The original conformal-limit problem is open.

## 1. A subpolynomial bound at every fixed source amplitude

The logarithm in [CR] arose after replacing the exact conditional
cluster partition function by an exponential of its random variance.
Keeping the partition function itself gives a stronger full-source
estimate. It is valid on every fixed compact complex source domain,
without CR22's small-amplitude restriction.

Retain the original critical free nearest-neighbor Ising state,
M0, and the notation of CR1--CR2. Thus \(O\) is a fixed local
reflection-odd spin polynomial, \(A_{R,u}(f)\) is the reflection-odd
part of the magnetic source, and \(E_{R,u}(z)\) is its complete
reflection-even background. Define

\[
\mathscr F_R^\eta(s,z)
 =Rb_R\sum_u\eta_{R,u}g(u/R)
       \mu[O_u e^{E_{R,u}(z)}\sinh(sA_{R,u}(f))],
\qquad |\eta_{R,u}|\le1.
\tag{RSE1}
\]

The global spin-flip parity of \(O\) is unrestricted. Reflection
identifies RSE1 with the response to
\(e^{E_{R,u}(z)+sA_{R,u}(f)}\). For every real \(p\ge1\),

\[
\boxed{
|\mathscr F_R^\eta(s,z)|
\le C|s|\exp\left\{
 \frac{V_E}{2}\|z\|_1^2+\frac{\ell_R}{p}
                    +\frac{pV_f}{2}|s|^2\right\},
\qquad
\ell_R=\log(c_*R^4/\chi(R))\ge1 .
}
\tag{RSE2}
\]

The constants are independent of \(p,R,s,z,\eta\). They depend
on the fixed records, tests and normalization budget. In particular,
the same bound holds for the actual vector record \(\mathcal A_j\).
The variance envelopes \(V_f,V_E>0\) are those of the original
positive magnetic tests, not an annealed disagreement covariance.

Writing \(q=|s|\sqrt{V_f}\), optimization over \(p\ge1\) gives
the exponent \(q\sqrt{2\ell_R}\) when \(q\le\sqrt{2\ell_R}\),
and \(\ell_R+q^2/2\) otherwise. A convenient bound valid everywhere is

\[
\boxed{
|\mathscr F_R^\eta(s,z)|
\le C|s|\exp\left\{
 \frac{V_E}{2}\|z\|_1^2
 +|s|\sqrt{2V_f\ell_R}
 +\frac{V_f}{2}|s|^2\right\}.
}
\tag{RSE3}
\]

Since \(cR^{4/3}\le\chi(R)\le CR^2\), this is
\(\exp(O_K(\sqrt{\log R}))=R^{o(1)}\) on each fixed compact
source domain \(K\). It improves both the previous ordinary
\(O(R)\) source bound and CR22's fixed-small-amplitude power
of \(R\). It does not prove an \(O(1)\) bound or a matching limit.

Every fixed source derivative has the same subpolynomial
envelope, by Cauchy's formula on an enlarged compact domain.
There is also an explicit count budget. The entire even function
\(H_R(s,z)=\mathscr F_R^\eta(s,z)/s\), extended at zero, satisfies
for every integer \(n\ge1\) and real \(p\ge1\),

\[
|\partial_s^n H_R(0,z)|
\le C n!\left(\frac{epV_f}{n}\right)^{n/2}
          \exp\left\{\frac{\ell_R}{p}
                       +\frac{V_E}{2}\|z\|_1^2\right\}.
\tag{RSE4}
\]

Odd derivatives here vanish. The choice
\(p=\max(1,2\ell_R/n)\) gives the optimized displayed family.
This retains Gaussian-order source counts when \(n\) is large,
rather than a finite-radius power-series estimate. In particular,
for every \(\epsilon>0\), fixed derivative multi-index \(\alpha\),
and compact source domain,

\[
R^{-\epsilon}
\sup_{(s,z)\in K}
       |\partial^\alpha\mathscr F_R^\eta(s,z)|
                    \longrightarrow0.
\tag{RSE5}
\]

This is a statement about magnetic response experiments. It
does not assert tightness of the enhanced local vector as a
random distribution or identify its continuum dimension.

Finitely many independent reflection-odd source profiles are
included as well. On a fixed complex parameter compact,
replace \(a_y\) below by the sum of the absolute profile
envelopes with their fixed amplitude bounds. The deterministic
mass, rooted mean and physical variance budgets retain their
form, with constants depending on that family. Cauchy's
formula then pays every fixed mixed derivative in those
parameters. For the original source, set its even and odd
parameters equal after obtaining the joint bound.

## 2. Keep the exact minus-cluster partition function

Work first in a finite reflection-symmetric free box with
finite source supports. Use the same disagreement set \(D\),
minus-FK graph \(\omega\), and independent cluster colors
\(\varepsilon_C\) as [FS] and [CR]. For nonnegative source
weights \(a_y\), let

\[
a_C=\sum_{y\in C}a_y,\qquad
Y_a=\sum_Ca_C\varepsilon_C,\qquad
Z_\omega(t)=\prod_C\cosh(t a_C),\qquad
W_\omega=\sum_{x\in W_+}a_{C_x}.
\tag{RSE6}
\]

Here \(t\ge0\), \(W_+\) is the fixed positive reflected support
of \(O\), and a root outside \(D\) contributes zero. Repeated
roots in one cluster are counted in \(W_\omega\), which only
enlarges the bound.

Given the graph and the agreement/plane signs, \(O\) is an
odd Walsh polynomial in the minus-cluster colors, with total
absolute coefficient sum at most \(L_O\). For each odd cluster
set \(S\) that occurs,

\[
\mathbb E_\varepsilon[
       \varepsilon_S e^{tY_a}]
 = Z_\omega(t)\prod_{C\in S}\tanh(t a_C).
\tag{RSE7}
\]

Choose any cluster in \(S\). It meets the fixed local support,
so \(\prod_{C\in S}\tanh(t a_C)\le tW_\omega\).
Replacing arbitrary complex source coefficients by their
absolute values in the color expansion proves

\[
\left|\mathbb E_\varepsilon[
       Oe^{s\sum_y c_y m_y}]\right|
\le L_O|s|W_\omega Z_\omega(|s|),
\qquad a_y=|c_y|.
\tag{RSE8}
\]

This is the place where the exact product of coshes is retained.
No bound by \(\exp(s^2V_\omega/2)\) has been made.

Both \(W_\omega\) and \(Z_\omega(t)\) increase when
disagreement vertices or open edges are added. For the latter,
joining two clusters uses
\(\cosh(t(a+b))\ge\cosh(ta)\cosh(tb)\), \(a,b\ge0\).
Thus CR6's original disagreement-set FKG suppression applies
to their product. For any complex reflection-even source \(P\),

\[
|\mu[Oe^{P+s\sum c_ym_y}]|
\le L_O|s|\mu(e^{P^+})
           \mathbb E[W_\omega Z_\omega(|s|)].
\tag{RSE9}
\]

The expectation on the right is in the original zero-field
folded graph law. Its even-source factor is the same one
already paid in FS18.

## 3. Every real moment of the partition factor has a Gaussian budget

For every real \(p\ge1\), conditional Jensen gives

\[
Z_\omega(t)^p
 =\bigl(\mathbb E_\varepsilon e^{tY_a}\bigr)^p
 \le\mathbb E_\varepsilon e^{ptY_a}
 =Z_\omega(pt).
\tag{RSE10}
\]

Define the original positive spin source
\[
Q_a=\frac12\sum_y a_y(\sigma_y+\sigma_{\theta y}),
\qquad v_a=\mu(Q_a^2).
\]
Taking absolute coefficients in the original physical-spin
moment expansion, and then using its Gaussian envelope, gives

\[
\boxed{
\mathbb E Z_\omega(t)^p
 \le\mu(e^{ptY_a})
 \le\mu(e^{ptQ_a})
 \le e^{p^2t^2v_a/2},
\qquad p\ge1 .
}
\tag{RSE11}
\]

The identity underlying the first expectation is a conditional
color identity, and the last bound concerns the original Ising
source \(Q_a\). A Gaussian rule for the tilted disagreement
covariance is not needed; FS26--FS27's counterexample to that
different rule remains valid.

The required probability estimate is elementary. If
\(0\le W\le M\), \(\mathbb EW\le B\), and \(Z\ge0\), then
Hölder gives

\[
\mathbb E[WZ]
\le M^{1/p}B^{1-1/p}(\mathbb EZ^p)^{1/p},
\qquad p\ge1.
\tag{RSE12}
\]

For \(p=1\), use \(W\le M\); for \(p>1\), use
\(W^{p/(p-1)}\le M^{1/(p-1)}W\).
Only an upper bound on \(\mathbb EW\) is required. In particular
there is no division by a pointwise Green dipole.

For the reflected test, choose the weights CR15,
\[
a_{R,u}(y)=b_R|f(y/R)-f(\theta_u y/R)|.
\]
The variance \(v_a\le V_f\) uniformly in \(R,u\), while the
mixed-center probability space of CR18 has the chosen budgets

\[
0\le W_R\le\overline M_R:=C_M'b_RR^3,\qquad
\mathbb EW_R\le\overline B_R:=C_B'b_R\chi(R)/R.
\tag{RSE13}
\]

This mixed space weights the centers by
\(|g(u/R)|/(C_gR^3)\) and includes a zero-source dummy state
for the remaining mass. The reflected test difference is kept
until DP20--DP24 pay the factor \(1/R\).

Use RSE11--RSE13 with
\(\overline M_R/\overline B_R\le c_*R^4/\chi(R)\).
The outer factor \(Rb_RC_gR^3\) times \(\overline B_R\)
is \(Cb_R^2R^3\chi(R)\), paid by M0. This proves RSE2.
For RSE3 one may choose
\(p=1+\sqrt{2\ell_R}/q\) when \(q>0\); the case \(q=0\)
follows by continuity. The exact piecewise optimization gives
the slightly sharper statement preceding RSE3. Applying
Cauchy's formula to \(H_R\) on the radius
\(\sqrt{n/(pV_f)}\) proves RSE4.

All arguments are first for finite boxes, finite sources and a
finite center sum. At fixed finite supports, the expectations
of \(W\) are finite sums of the local reflected spin kernel, so
their free-volume limits are specified without a nonlocal
connectivity-limit assertion. Original positive magnetic
moments bound the variance and exponential terms uniformly.
Then remove the source and center cutoffs using the original
Schwartz envelopes. This is the same order of limits as CR;
no global FK event is inferred from local convergence.

## 4. Deleting every odd source factor in a grazing slab

The complete source estimate has a useful geometric consequence.
Let \(1\le L\le R\), and split

\[
A_{R,u}=A^{\mathrm{in}}_{R,u,L}
                  +A^{\mathrm{out}}_{R,u,L},
\qquad
A^{\mathrm{in}}_{R,u,L}
 =b_R\sum_{0<y_j-u_j\le L}
       [f(y/R)-f(\theta_u y/R)]m_{u,y}.
\tag{RSE14}
\]

The entire reflection-even source \(E_{R,u}\) stays in place.
Replace \(A\) in RSE1 by \(A^{\mathrm{out}}\) to define
\(\mathscr F^{\eta,\mathrm{out}(L)}_R\). On each fixed
compact complex source domain \(K\),

\[
\boxed{
\sup_K|\mathscr F_R^\eta-
              \mathscr F_R^{\eta,\mathrm{out}(L)}|
\le C_K\frac{L^2}{\chi(R)}
       (1+\sqrt{\log R})e^{C_K\sqrt{\log R}} .
}
\tag{RSE15}
\]

Every fixed source derivative has the same bound after
enlarging \(K\). Thus for every fixed \(0<\alpha<2/3\),
\(L=\lfloor R^\alpha\rfloor\) gives error
\[
R^{2\alpha-4/3+o(1)}\longrightarrow0.
\tag{RSE16}
\]
In particular \(L=R^{1/2}\) costs \(R^{-1/3+o(1)}\).
This removes all reflection-odd source couplings in the slab
inside the complete fixed-amplitude exponential, including
all higher odd source orders. It is stronger than FS20a's
one distinguished odd insertion. It does not delete the
reflection-even source there, or establish a pointwise
normal-height descendant limit.

### The conditional color derivative has two terms

Use \(a_y\) for the full positive envelope and
\(d_y=a_y\mathbf1_{\{0<y_j-u_j\le L\}}\) for the slab part.
Write \(d_C=\sum_{y\in C}d_y\), and set

\[
W_{\mathrm{in}}=\sum_{x\in W_+}d_{C_x},\qquad
V_{\mathrm{in}}=\sum_Cd_C^2,\qquad
V=\sum_Ca_C^2,\qquad
V_{\mathrm{cross}}=\sum_Cd_Ca_C\le\sqrt{V_{\mathrm{in}}V}.
\tag{RSE17}
\]

All these variables are nonnegative increasing graph
functionals. Differentiating RSE7 with respect to the
source \(B=\sum_Cd_C\varepsilon_C\) yields

\[
\begin{split}
\mathbb E_\varepsilon[
 \varepsilon_S B e^{tY_a}]
=Z_\omega(t)\bigg[
 &\sum_{C\in S}d_C\,\operatorname{sech}^2(t a_C)
              \prod_{D\in S\setminus C}\tanh(t a_D)\\
 &+\left(\sum_Cd_C\tanh(t a_C)\right)
              \prod_{D\in S}\tanh(t a_D)\bigg].
\end{split}
\tag{RSE18}
\]

The first sum is bounded by \(W_{\mathrm{in}}\), since all
clusters in \(S\) meet the local support. In the second,
retain one such root factor and use
\(\tanh(t a_C)\le t a_C\). Hence the local-record bound is

\[
\left|\mathbb E_\varepsilon[
  O A^{\mathrm{in}}e^{sA_\tau}]\right|
\le L_O[W_{\mathrm{in}}
             +|s|^2W V_{\mathrm{cross}}]Z_\omega(|s|),
\qquad
A_\tau=A^{\mathrm{out}}+\tau A^{\mathrm{in}},
\quad 0\le\tau\le1 .
\tag{RSE19}
\]

For complex coefficients, take their absolute values in
the color expansion first and dominate by the full positive
envelope. This avoids division by a complex hyperbolic
function. The first term is the direct root/slab attachment;
the second is the change of the complete cluster partition
factor. It cannot be omitted in a full-source collar.
CR6 removes the even source from both increasing terms.

### The slab has a small original positive-source variance

The mean-value estimate and the complete plane-row bound RB2
give, uniformly in the reflection center,

\[
0\le W_{\mathrm{in}}\le Cb_RL^2R,\qquad
\mathbb EW_{\mathrm{in}}\le Cb_RL^2/R.
\tag{RSE20}
\]

For the deterministic bound, the transverse Schwartz sum
costs \(R^2\), and the sum of normal heights costs \(L^2\).
For the mean bound, the finite root comparison DP14 reduces
the root sum to a fixed multiple of the positive dipole.
Its complete transverse row has mass at most \(C\), so
the same height sum has no \(R^2\) factor.

The positive physical source \(Q_{\mathrm{in}}\) associated
with \(d_y\), as in RSE11, has variance

\[
v_{\mathrm{in}}=\mu(Q_{\mathrm{in}}^2)
                    \le Cb_R^2L^4R.
\tag{RSE21}
\]

Here is a direct infrared proof. Its coefficients are supported
on a slab of width \(2L\) and bounded by
\(Cb_R(L/R)q(y_\perp/R)\), for a fixed positive Schwartz
envelope \(q\) in two transverse dimensions. Their total mass
is at most \(Cb_RL^2R\). The bound
\(G(x-y)\le C/(1+|x-y|)\) gives, at each normal height,
the uniform transverse convolution
\[
\sup_{x_\perp}\sum_{y_\perp}
 \frac{q(y_\perp/R)}{1+|x_\perp-y_\perp|}
 \le CR.
\]
Summing the \(O(L)\) heights and the maximal coefficient
therefore bounds the potential by \(Cb_RL^2\).
Multiplication by the total coefficient mass proves RSE21.

Conditional Jensen and the original Wick envelope, exactly
as in CR12, imply
\[
\|V_{\mathrm{in}}\|_p\le Cp\,v_{\mathrm{in}},
\qquad \|V\|_p\le Cp\,V_f,\qquad p\ge1.
\]
Consequently, using RSE11 at \(2p\),

\[
\|V_{\mathrm{cross}}Z_\omega(t)\|_p
\le Cp\sqrt{v_{\mathrm{in}}V_f}\,
                         e^{p t^2V_f},\qquad p\ge1.
\tag{RSE22}
\]

For noninteger \(p\), the moment bounds follow by increasing
to the next integer. All constants in RSE22 are independent
of \(p,R,L\).

Finally integrate
\[
e^{sA}-e^{sA^{\mathrm{out}}}
 =s\int_0^1 A^{\mathrm{in}}e^{sA_\tau}\,d\tau.
\]
Use RSE12 for \(W_{\mathrm{in}}Z\), and for
\(W(V_{\mathrm{cross}}Z)\), with
\(p=\sqrt{1+\log R}\). For the first term choose the
deterministic and mean budgets in RSE20, whose ratio is
\(O(R^2)\); for the second use RSE13.
Their exponent losses and RSE22 cost at most
\((1+\sqrt{\log R})e^{C_K\sqrt{\log R}}\).
After the outer enhanced normalization, the first term
costs \(CL^2/\chi(R)\). The second costs
\(\sqrt{v_{\mathrm{in}}}\), and M0 plus the infrared
susceptibility bound give

\[
\sqrt{v_{\mathrm{in}}}
\le Cb_RL^2\sqrt R
\le C\frac{L^2}{R\sqrt{\chi(R)}}
\le C\frac{L^2}{\chi(R)}.
\tag{RSE23}
\]

This proves RSE15 with every partition-factor derivative
term retained. The finite-volume and cutoff order is the
one specified after RSE13.

## 5. The remaining fixed-amplitude condition is an exact rooted ratio

There is a sharper interface than requiring an exponential
moment of the whole random variance. In any of the finite
folded experiments, including the mixed-center construction,
let \(B_*=\mathbb EW>0\) and form the graph law weighted by
\(W/B_*\). Keep its independent symmetric cluster colors.
Define

\[
\mathcal Z^W_R(t)
 =\frac{\mathbb E[WZ_\omega(t)]}{B_*},\qquad
\mathcal Z_R(t)=\mathbb E Z_\omega(t).
\tag{RSE24}
\]

If \(B_*=0\), the associated response vanishes and no
conditioning is needed. Uniform boundedness of
\(\mathcal Z^W_R(S)\), for every fixed \(S\) and the
specified test family, would upgrade RSE3 to a uniform
full-source bound on each compact domain. The outer
normalization still uses only \(B_*\le Cb_R\chi(R)/R\).
This sufficient condition is not proved here, and is not
asserted necessary for a signed local-record response.

Let \(\mathbb P_t\) be the original colored folded law
tilted by \(e^{tY_a}\), and let \(\mathbb P^W_t\) be the
corresponding \(W\)-weighted law with the same tilt.
The exact graph change of measure gives

\[
\frac{\mathbb E_tW}{\mathbb EW}
 =\frac{\mathcal Z^W_R(t)}{\mathcal Z_R(t)},\qquad
\log\frac{\mathcal Z^W_R(S)}{\mathcal Z_R(S)}
 =\int_0^S(S-t)
   \left[
     \operatorname{Var}_{\mathbb P^W_t}(Y_a)
       -\operatorname{Var}_{\mathbb P_t}(Y_a)
   \right]dt,\quad S\ge0 .
\tag{RSE25}
\]

Both means are zero at \(t=0\), because \(W\) depends only
on the graph and the colors remain symmetric. Therefore
the second identity is just twice-integrated differentiation
of the two finite partition functions. Since
\(\mathcal Z_R(S)\le e^{S^2V_f/2}\), a uniform bound on
the integral of the positive part of the variance difference
in RSE25 is sufficient for the desired rooted partition
bound. A uniform bound on the tilted rooted variance is
one stronger sufficient input.

At zero source the difference in RSE25 is
\(\mathbb E_W V-\mathbb EV\), exposing precisely the
source-energy bias underlying the cubic coefficient.
At nonzero source it retains the full color partition
function and its changed graph distribution. This
root-weighted law is not an ordinary Ising model obtained
by adding an external field, so a covariance theorem for
that different class cannot simply be assigned to it.

RSE24--RSE25 are finite-experiment identities. A uniform
sufficient hypothesis is to be imposed before the free-box
and source-cutoff limits if it is used. No new infinite-volume
rooted-connection limit has been assumed.

## 6. What advances and what remains open

The full fixed-amplitude enhanced magnetic response now
has a subpolynomial envelope on every compact complex
source domain. The entire odd source in a polynomially
growing grazing slab can be removed with a vanishing
error, while retaining the complete reflection-even
background. Both conclusions include all fixed source
derivatives and bounded outer masks.

The remaining \(O(1)\) or matching problem is a genuinely
root-weighted source response, made explicit by RSE24--RSE25.
The new bound does not identify a descendant coefficient,
prove pointwise normal-height pinning, remove the signed
calibrated tensor exterior, or settle the conformal-limit
proposition. The zero-source plane atom and the full
source-conditioned rooted law remain distinct objects.

## Inputs and provenance

- [CR], CR5--CR6 and CR15--CR18: the original increasing
  minus-FK functional suppression, complete even-source
  envelope, mixed-center construction and derivative-scale
  rooted mass. RSE7--RSE12 supply the new exact partition
  factor and all-real-moment argument.
- [FS], FS4--FS18: the finite-volume reflection folding,
  disagreement-set FKG law and agreement/plane source
  treatment. Its counterexample to a different covariance
  Gaussian rule is not changed.
- [DP], DP14 and DP20--DP24: fixed local root comparison
  and the reflected test difference before absolute
  summation.
- [RB], RB2: the uniform complete transverse dipole-row
  mass, used for RSE20. The inherited pointwise infrared
  bound gives the independent slab variance estimate RSE21.
- M0 and the original physical-spin Gaussian moment
  envelope are retained throughout. No new current
  convergence rate or parallel-unit result is adopted.

[CR]: cubic-reflected-source.md
[FS]: folded-source-hierarchy.md
[DP]: rooted-dipole-response.md
[RB]: reflected-current-boundary.md

## Sixteenth-batch continuation

[RSG2--RSG6](reflected-source-response-geometry.md) sharpen the
source geometry: the complete purely imaginary magnetic response
is uniformly bounded by a linear function of all frequencies,
and the complex-source loss depends only on the real odd-source
parameters. A tube of real width O((log R)^(-1/2)) is uniformly
controlled; odd-source derivatives retain their stated logarithmic
costs. [The cylinder transport theorem](cylinder-response-transport.md)
extends the uniform response to bounded-gradient cylinder tests.

RSG12--RSG18 improve the full odd-source slab error in the imaginary
sector to (L^2/chi(R)) times O(sqrt(log R)), with explicit frequency
and derivative budgets and the complete even source retained.
RSG22--RSG23 give a fixed-center nonnegative graph-covariance
criterion and the remaining variance decomposition. A uniform
fixed-real-source O(1) bound and descendant matching remain open;
RSE's unrestricted complex-source estimate remains valid.
