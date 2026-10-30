# Reflection folding bounds the derivative-scale vector response

Date: 2026-10-29 (America/Los_Angeles). Twelfth exploration batch,
starting from `main@5a8bc8259e5afcd988be58adbaf1f8c40a8467b2`.
The complete unit entry and problem were read. These are author-level
exploratory derivations, not independently reviewed or formally certified
results. No literature-priority claim is made.

**Thirteenth-batch continuation.** [Reflected boundary estimates](reflected-current-boundary.md),
RB1--RB21, show that the positive dipole kernel has uniformly
bounded mass on every parallel plane. The entire slab of normal
height at most L costs \(CL^2/\chi(R)\), with no transverse cutoff.
Consequently the all-direction hypothesis DP27 can be weakened
to convergence as normal height tends to infinity, uniform in
transverse position. This relative limit is still open.
[Folded source hierarchy](folded-source-hierarchy.md) records the
separate restricted-source extension and the higher antisymmetric
source terms that it leaves unresolved.

**Fourteenth-batch continuation.** [Plane spectral response](plane-spectral-response.md),
PS2, proves that zero plane spectral atom is equivalent to
\(\chi(R)=o(R^2)\) and to the corresponding bubble deficit;
PS16b then pays the existing fixed local-even field consequences.
PS24--PS35 supplies finite same-plane covariance mass and a
signed spectral density for the plane-averaged one-spin response.
Its ratio converges in the positive-atom sector; the atomless
sector retains an explicit averaged endpoint condition. Neither
result proves the pointwise normal-height ratio of RB19.
[The cubic reflected source](cubic-reflected-source.md), CR3--CR4,
now bounds unrestricted fixed odd source order \(2k+1\) by
\(O((1+\log R)^k)\), retaining the complete reflection-even
source. CR22--CR23 pays the linear tangent comparison in the
larger window \(s_R=o((\log R)^{-1/2})\). This is not a
fixed-amplitude descendant theorem or a signed Ward cancellation.

## 1. Advance and precise scope

This note pays a bound that the ordinary-current mark representation
[CD] did not supply. For a fixed local spin polynomial \(O\) that is odd
under reflection in the \(j\)-coordinate plane, its **one-spin**
correlation is dominated by the positive spin-dipole correlation:

\[
\boxed{
 |\mu(O\sigma_y)|\le C_O\,
 \mu(D_j\sigma_0\,\sigma_y),\qquad y_j>0,
 \qquad D_j\sigma_0=(\sigma_{e_j}-\sigma_{-e_j})/2.
}
\tag{DP1}
\]

The right side is strictly positive. The constant depends on the fixed
record and coupling, not on \(y\). The proof folds the **original**
nearest-neighbor Ising state across a site reflection. Conditional on
which reflected pairs disagree, their difference signs form a zero-field
Ising model on that induced half-space graph. A finite path modification
of its FK expansion compares the finitely many local roots.

Consequently, under the same M0 budget as [CD],

\[
\left|Rb_R^2\sum_{u,y}\eta_{R,u}g(u/R)f(y/R)
                    \mu(O_u\sigma_y)\right|\le C_{O,f,g,M},
\qquad |\eta_{R,u}|\le1.
\tag{DP2}
\]

The bound includes the actual cubic/quintic vector
\(\mathcal A_j\), whose previously available absolute current estimate
was only \(O(R)\) in this experiment. Its one-source collision collar
now costs \(C\chi(L)/\chi(R)\). Taking \(L=R^{1/2}\) pays
\(O(R^{-1/3})\), and any fixed power \(L=R^\gamma\), \(\gamma<2/3\),
is allowed.

A **qualitative** all-direction limit of the ratio in DP1 identifies
the descendant coefficient and implies its derivative-scale one-source
formula. No qualitative error is multiplied by \(R\). The relevant
positive pinning experiment is a reflected/disagreement connection,
rather than the ordinary one-current IIC. Its required ratio limit is
not proved here. DP1--DP2 do not cover a complete magnetic exponential,
three or more external spins, tensor tightness, or the combined Ward
cancellation.

## 2. Exact folding in a finite free box

Fix \(\beta>0\); the application uses \(\beta=\beta_c\). Let
\(\Lambda\) be a finite free box invariant under
\(\theta(x)_j=-x_j\), with the other coordinates unchanged. Set
\(H=\{x\in\Lambda:x_j>0\}\) and
\(B=\{x\in\Lambda:x_j=0\}\). For \(x\in H\), put

\[
 p_x=(\sigma_x+\sigma_{\theta x})/2,\qquad
 m_x=(\sigma_x-\sigma_{\theta x})/2,\qquad
 D=\{x\in H:m_x\ne0\}.
\tag{DP3}
\]

Exactly one of \(p_x,m_x\) is a sign and the other is zero. Write
\(p_x=\alpha_x\) on \(H\setminus D\), and
\(m_x=\kappa_x\) on \(D\). The original Boltzmann exponent becomes

\[
\begin{split}
&2\beta\sum_{\substack{\{x,z\}\subset H\setminus D\\x\sim z}}
           \alpha_x\alpha_z
 +2\beta\sum_{\substack{\{x,z\}\subset D\\x\sim z}}
           \kappa_x\kappa_z\\
&\quad+2\beta\sum_{\substack{x\in H\setminus D,\ z\in B\\x\sim z}}
           \alpha_x\sigma_z
 +\beta\sum_{\substack{\{z,w\}\subset B\\z\sim w}}\sigma_z\sigma_w.
\end{split}
\tag{DP4}
\]

There are no edges directly joining a positive and a negative site:
the reflection plane passes through vertices. Conditional on \(D\),
the agreement signs, and the plane spins, the \(\kappa\) signs are
therefore an ordinary **zero-field** Ising model on the induced graph
\(D\), with coupling \(2\beta\) and free boundary. This is an exact
conditional representation; \(2\beta_c\) is not substituted for the
coupling of the original research problem.

Let \(W\) be a finite, reflection-invariant support of \(O\), and let
\(W_+=W\cap H\). Assume \(O\circ\theta=-O\). Reflection fixes
\(D,\alpha,\sigma_B\) and reverses every \(\kappa\) sign. Thus, for
each fixed conditioning, \(O\) is odd in those signs. If

\[
 O=\sum_Q c_Q\sigma_Q,\qquad L_O=\sum_Q|c_Q|,
\tag{DP5}
\]

then its conditional expansion in the \(\kappa\) variables has only
odd monomials and coefficient sum at most \(L_O\). Indeed each original
spin is either a fixed agreement/plane sign or a signed \(\kappa_x\);
each original monomial reduces to one monomial, and collecting equal
ones cannot increase the coefficient sum. This argument allows arbitrary
dependence of \(O\) on agreement and plane spins.

For a zero-field Ising model on any finite graph and an odd set \(A\),
the ordinary FK coloring identity gives

\[
0\le\langle\kappa_A\kappa_y\rangle
 \le\sum_{x\in A}\langle\kappa_x\kappa_y\rangle.
\tag{DP6}
\]

On every bond configuration contributing to the left side, the cluster
of \(y\) contains at least one of the odd-numbered marks in \(A\).
The union bound proves DP6, including a coincident mark \(y\in A\).
Since \(\mu(O p_y)=0\), conditioning in DP4 and applying DP6 yields

\[
 |\mu_\Lambda(O\sigma_y)|
 \le L_O\sum_{x\in W_+}
       \mu_\Lambda(m_xm_y),\qquad y\in H.
\tag{DP7}
\]

Terms with inactive sites are zero. Reflection invariance also gives

\[
 K_\Lambda(x,y):=\mu_\Lambda(m_xm_y)
 =\frac12\{\mu_\Lambda(\sigma_x\sigma_y)
                   -\mu_\Lambda(\sigma_{\theta x}\sigma_y)\}
 \ge0.
\tag{DP8}
\]

The covariance difference is positive because it is an averaged
ferromagnetic two-point function on \(D\). Exhausting by symmetric
free boxes gives, in the prescribed critical state,

\[
 K(x,y)=\frac12\{G(y-x)-G(y-\theta x)\}\ge0,
 \qquad x_j,y_j>0.
\tag{DP9}
\]

All statements so far pass through local spin correlations. No global
connection-event limit has been interchanged with the free-volume limit.

## 3. A finite path comparison gives a single dipole root

Here is an explicit uniform comparison for DP8. It is useful because
ordinary GKS applied directly to the signed spins \(m_x\) would not
justify this step.

Expand the conditional Ising model on \(D\) in FK bonds
\(\omega\subset E(D)\), with \(v=e^{4\beta}-1>0\), and sum its
cluster colors. With the agreement and plane signs retained, the
unnormalized joint weight is

\[
 w(D,\alpha,\sigma_B,\omega)
 =e^{H_+(D,\alpha,\sigma_B)}e^{-2\beta|E(D)|}
       v^{|\omega|}2^{k(D,\omega)}.
\tag{DP10}
\]

Here \(H_+\) is the sum of the first, third, and fourth terms in DP4;
\(k(D,\omega)\) counts all components, including isolated vertices.
In this positive finite measure,

\[
 K_\Lambda(x,y)=\mathbb P_\Lambda(x\leftrightarrow y
                         \text{ in the disagreement FK bonds}).
\tag{DP11}
\]

Fix a path \(P\subset H\) from \(e_j\) to \(x\). Let \(K_P\) be its
vertex set, \(s=|K_P|\), and \(\ell=|E(P)|\). Map each configuration
in \(\{x\leftrightarrow y\}\) to

\[
 D'=D\cup K_P,\qquad \omega'=\omega\cup E(P),
\tag{DP12}
\]

and erase the agreement signs on newly added sites. The plane signs
and every other bond and agreement sign are unchanged. This keeps
every old disagreement connection and creates an \(e_j\)-to-\(x\)
connection, so the image belongs to \(\{e_j\leftrightarrow y\}\).

At most \(6s\) agreement interaction terms are removed, each of
magnitude at most \(2\beta\), and at most \(6s\) edges enter \(E(D)\).
At most \(\ell\) bonds are added and the component count decreases
by at most \(\ell\). Therefore

\[
 \frac{w(D',\alpha',\sigma_B,\omega')}
      {w(D,\alpha,\sigma_B,\omega)}
 \ge e^{-24\beta s}\min(1,v)^\ell2^{-\ell}.
\tag{DP13}
\]

A target has at most \(2^{2s+\ell}\) preimages: the old membership
of the path vertices, their erased agreement signs, and the old
status of the path edges specify a preimage. Summing DP13 proves

\[
 K_\Lambda(x,y)\le C_\beta(P)K_\Lambda(e_j,y),\qquad
 C_\beta(P)=2^{2s+2\ell}e^{24\beta s}\min(1,v)^{-\ell}.
\tag{DP14}
\]

The same modification also shows strict positivity of
\(K_\Lambda(e_j,y)\), uniformly away from a box boundary for fixed
\(y\): force any fixed half-space path from \(e_j\) to \(y\) to be
active and open. Thus the infinite-volume \(K(e_j,y)\) is positive.
Taking the volume limit in DP14 and combining with DP7 proves DP1,
because

\[
 k_j(y):=K(e_j,y)
 =\mu(D_j\sigma_0\,\sigma_y)
 =\frac{G(y-e_j)-G(y+e_j)}2>0,\qquad y_j>0.
\tag{DP15}
\]

For the actual \(\mathcal A_j\), [VD] and [CD] give \(L_O\le90\).
Its positive reflected support is contained in the six sites

\[
 W_+=\{e_j,2e_j,e_j\pm e_k:k\ne j\}.
\tag{DP16}
\]

Each of the five sites other than \(e_j\) is one edge from \(e_j\)
inside the positive half-space. In particular a completely explicit
choice in DP1 is

\[
 C_{\mathcal A}
 =90\left[1+5\cdot
       \frac{64e^{48\beta_c}}{\min(1,e^{4\beta_c}-1)}\right].
\tag{DP17}
\]

The constant is deliberately crude; its finiteness and independence
of the remote spin are what the scaling estimate needs.

## 4. Smooth smearing pays the enhanced scale

Use exactly the original normalization assumptions from [CD]:

\[
 \Phi_R(f)=b_R\sum_xf(x/R)\sigma_x,\qquad
 b_R^2R^3\chi(R)\le C_M,\qquad
 cR^{4/3}\le\chi(R)\le CR^2.
\tag{DP18}
\]

The source tests \(f,g\) are Schwartz. The inherited sliding
convolution estimate [VC] bounds a rapidly decaying positive
weight of \(G\) by \(C\chi(R)\). Define

\[
 \mathscr B_R^\eta(O;g,f)
 =Rb_R^2\sum_{u,y}\eta_{R,u}g(u/R)f(y/R)
                            \mu(O_u\sigma_y).
\tag{DP19}
\]

Reflection gives \(\mu(O\sigma_{\theta y})=-\mu(O\sigma_y)\),
and the correlation vanishes on the plane. Thus the inner spin sum
is exactly

\[
 \sum_{y_j>0}
 [f((u+y)/R)-f((u+\theta y)/R)]\mu(O\sigma_y).
\tag{DP20}
\]

This reflection difference must be kept before taking absolute values.
Let \(q_N(z)=(1+|z|^2)^{-N}\), with \(N\) large. The odd divided
difference operator

\[
 f\longmapsto
 \frac{f(U+z)-f(U+\theta z)}{2z_j}
\tag{DP21}
\]

extends continuously to a Schwartz function across \(z_j=0\).
For \(|z_j|\le1\), use the integral of \(\partial_j f\); for
\(|z_j|\ge1\), divide the two Schwartz tails directly. Translation
changes its seminorms by at most a fixed power of \(1+|U|\).
Consequently DP20's test difference is bounded by

\[
 C_{f,N}(1+|u|/R)^M\frac{y_j}{R}q_N(y/R),\qquad y_j>0,
\tag{DP22}
\]

for fixed \(M,N\). Put \(W_R(y)=(y_j/R)q_N(y/R)\). For any fixed
positive root \(x\), exact reindexing in DP9 gives

\[
\begin{split}
\sum_{y_j>0}K(x,y)W_R(y)
 &=\frac14\sum_zG(z)[W_R(z+x)-W_R(z+\theta x)]\\
 &\le C_{x,N}\frac{\chi(R)}R.
\end{split}
\tag{DP23}
\]

The first equality uses the oddness of both \(K(x,\cdot)\) and
\(W_R\) across the plane. The bracket is bounded in absolute value
by \(C_xR^{-1}\) times a rapidly decaying envelope, since its two
arguments differ by the fixed displacement \(2x_je_j\). This is a
test-function difference estimate, not a derivative estimate for \(G\).

Combining DP7, DP20--DP23, and the summable Schwartz weight in \(u\)
proves

\[
 |\mathscr B_R^\eta(O;g,f)|
 \le C_{O,f,g}\,b_R^2R^3\chi(R)\le C_{O,f,g,M}.
\tag{DP24}
\]

This proves DP2. It is uniform for bounded masks and fixed bounded
sets of the test seminorms used above. The spin-flip oddness of the
actual vector is compatible with this argument; reflection oddness
is the essential property for the displayed one-spin estimate.

In the actual stress experiment \(g=v_jf\), the vector's coefficient
in the two-magnetic-source response is the sum of
\(\mathscr B_R^I(\mathcal A_j;v_jf,g)\) and
\(\mathscr B_R^I(\mathcal A_j;v_jg,f)\), summed over \(j\).
DP24 therefore bounds this whole vector contribution at order one.
The signed retained tensor/core contribution has not been estimated
by this argument.

## 5. The one-source collar can grow almost as \(R^{2/3}\)

Restrict DP19 to \(|y-u|_\infty\le L\), with \(1\le L\le R\),
and call the result \(\mathscr B_{R,\le L}^\eta\). The restricted
set is reflection invariant around \(u\), so DP20 still holds.
On this set the test difference is at most
\(C(1+|u|/R)^M|y_j-u_j|/R\). Dominate its indicator by a positive
rapidly decaying cutoff at scale \(L\), and apply DP23 with
\(W_{L,R}(y)=(y_j/R)q_N(y/L)\). Its derivative is bounded by
\(C/R\) times an envelope at scale \(L\). This proves

\[
\boxed{
 |\mathscr B_{R,\le L}^\eta(O;g,f)|
 \le Cb_R^2R^3\chi(L)
 \le C\frac{\chi(L)}{\chi(R)}
 \le C L^2R^{-4/3}.
}
\tag{DP25}
\]

For \(L=\lfloor R^{1/2}\rfloor\) the error is \(O(R^{-1/3})\).
More generally \(L=R^\gamma\), \(0<\gamma<2/3\), gives
\(O(R^{2\gamma-4/3})\). This is a **one-source** improvement of
CD17. The latter remains the applicable statement for a complete
magnetic exponential and all its fixed derivatives; no improved
multi-source collision estimate is claimed here.

## 6. A qualitative dipole ratio suffices for the descendant

DP1 makes the following ratio bounded on the positive half-space:

\[
 \rho_O(y)=\frac{\mu(O\sigma_y)}{k_j(y)},\qquad y_j>0.
\tag{DP26}
\]

Suppose, as a new unproved hypothesis, that there is a real \(d_O\)
such that

\[
 \epsilon_O(L):=
 \sup_{\substack{y_j>0\\|y|_\infty>L}}
        |\rho_O(y)-d_O|\longrightarrow0.
\tag{DP27}
\]

Apply the proof of DP24 to \(O-d_OD_j\sigma_0\) outside the collar,
where the multiplier of the positive kernel \(k_j\) is bounded by
\(\epsilon_O(L)\). Apply DP25 inside. Then

\[
\boxed{
 |\mathscr B_R^\eta(O;g,f)
      -d_O\mathscr B_R^\eta(D_j\sigma_0;g,f)|
 \le C\left\{\epsilon_O(L)+\frac{\chi(L)}{\chi(R)}\right\}.
}
\tag{DP28}
\]

First take \(R\to\infty\) at fixed \(L\), then \(L\to\infty\).
No quantitative rate in DP27 is needed. The extra derivative has
already been supplied by a positive reference dipole and exact
summation by parts, rather than by multiplying an ordinary local
matching error by \(R\).

For the actual parity mask \(I\), with \(J=I^c\), CD19 gives exactly

\[
 \mathscr B_R^I(D_j\sigma_0;g,f)
 =-\mu[\Phi_R^J(D_{j,R}g)\Phi_R(f)],\qquad
 D_{j,R}g(z)=\frac R2[g(z+e_j/R)-g(z-e_j/R)].
\tag{DP29}
\]

Therefore DP27 implies

\[
 \mathscr B_R^I(O;g,f)
 =-d_O\mu[\Phi_R^J(D_{j,R}g)\Phi_R(f)]+o(1)
 =-\frac{d_O}{2}\mu[\Phi_R(\partial_jg)\Phi_R(f)]+o(1).
\tag{DP30}
\]

Only the last equality uses the already established unamplified
parity fraction [QM]; \(D_{j,R}g-\partial_jg=O(R^{-2})\) in the
needed test seminorms. With both parities included the coefficient
is \(d_O\), with no parity-fraction step. Bounded masks remain valid
in DP28, although an arbitrary mask does not allow the smooth-test
form of DP29.

DP27 concerns one external spin and is weaker in its required
**rate** than CD21. It is not a substitute for CD21's source-number
scope. The all-packet current remainder and complete exponential
response remain open.

## 7. The positive dipole pinning experiment and a calibration

There is an exact finite-volume interpretation of the ratio.
In DP10, condition also on the disagreement bonds and color their
clusters fairly. The conditional first-color coefficient of \(O\)
at a disagreement cluster \(C\) is denoted \(a_C\). It vanishes
unless \(C\cap W_+\ne\varnothing\), and
\(\sum_C|a_C|\le L_O\). Put \(n_C=|C\cap W_+|\). Averaging the
cluster colors gives

\[
\begin{split}
 \mu_\Lambda(O\sigma_y)
 &=\sum_{x\in W_+}K_\Lambda(x,y)
    \mathbb E_{\Lambda}^{x\leftrightarrow y}
       \left[\frac{a_{C(x)}}{n_{C(x)}}\right],\\
 \left|\frac{a_{C(x)}}{n_{C(x)}}\right|&\le L_O.
\end{split}
\tag{DP31}
\]

Here the conditional law is the positive DP10 law given a
disagreement connection from \(x\) to \(y\). The coefficient can
depend on the agreement spins and on the partition of \(W_+\)
induced by the full disagreement bond configuration. Its spatial
connection information need not be determined by bonds inside
the finite support.

For each cluster containing \(y\), the sum of
\(\mathbf1_{\{x\in C(y)\}}/n_{C(y)}\) over \(x\in W_+\) is one.
This proves DP31 without changing the law or introducing an extra
vacuum current. DP14 controls its root-normalization ratios.
An all-direction limit of these bounded, finitely marked conditional
experiments and their root ratios would imply DP27. Neither that
limit nor its uniqueness is asserted. The finite-volume identity
is kept before any infinite-volume connection limit.

The normalization \(k_j(y)=[G(y-e_j)-G(y+e_j)]/2\) is a difference
of two nearby ordinary spin correlations. Thus ordinary local IIC
convergence for a current weighted by \(G(y)\) does not directly
give the conditional law in DP31: it would require control relative
to this smaller difference. In particular an error \(o(G(y))\)
need not be \(o(k_j(y))\). This is exactly the derivative information
that DP27 retains, while DP1 pays its absolute magnitude.

A scalar finite-scale calibration for a proposed \(d_O\) is

\[
 d_O(L)=
 \frac{\sum_{y_j>0}y_je^{-|y|^2/L^2}\mu(O\sigma_y)}
      {\sum_{y_j>0}y_je^{-|y|^2/L^2}k_j(y)}.
\tag{DP32}
\]

Both sums are finite at each \(L\), the denominator is positive,
and DP1 bounds \(|d_O(L)|\le C_O\). Its denominator tends to
infinity. To see this, reflection gives \(G(n,z)=G(-n,z)\), DP15
gives monotonicity along each parity of \(n\ge0\), and the adopted
infrared bound gives \(G(n,z)\to0\) at fixed transverse \(z\).
Telescoping the two parity sequences, with nonnegative sums, yields

\[
 2\sum_{y_j>0}y_j k_j(y)=\sum_{z\in\mathbb Z^3}G(z)=\infty.
\tag{DP33}
\]

The last equality follows from \(\chi(R)\ge cR^{4/3}\).
Monotone convergence now proves the denominator assertion. If
DP27 holds, split DP32 into a fixed finite ball and its complement;
the finite part is negligible relative to the growing denominator,
and the complement is within \(\epsilon_O(L_0)\) of \(d_O\).
Hence \(d_O(L)\to d_O\). The convergence of this calibration alone
does not imply DP27 or the full descendant relation.

## 8. What remains open

The unconditional gains are DP1's positive dipole domination,
DP24's order-one enhanced vector/two-point-response bound, and
DP25's larger paid one-source collar. They use the original
hard-spin law, its exact reflection symmetry, and the already
adopted M0 susceptibility estimates. They do not assume a critical
power, a continuum vector dimension, rotational covariance of a
new observable, or conformal symmetry.

The actual \(\mathcal A_j\) still needs its dipole ratio limit or
another signed argument. Even if DP27 is established, the present
result determines only its one-spin response. The higher magnetic
hierarchy, the signed retained tensor/core cancellation, a stress
construction, and the original full non-Gaussian conformal-limit
problem remain unresolved.

The complete-source extension was deliberately not inferred from
the folding: conditional on \(D\), additional spin insertions can
occupy both the agreement and disagreement sectors, and their
annealed correlations do not factor into DP8 and the ordinary
Gaussian moment envelope without a further argument.

## Inputs and provenance

- [CD], CD7, CD10--CD11, CD19--CD22: original current/dipole
  normalization, M0 budget, inherited susceptibility bounds, exact
  parity reindexing, and the previous enhanced current remainder.
- [VD], VD13--VD18: the actual vector and its reflection covariance;
  [CD], CD8a: its Walsh budget \(90\).
- [VC], VC9--VC10: the original sliding convolution estimate.
- [QM]: unamplified parity matching, used only after DP29.
- DP3--DP17 provide the full finite-volume folding and path
  comparison argument. The only FK input is its elementary
  finite-graph coloring expansion, explicitly used in DP6 and
  written as positive weights in DP10. No theorem about a reflected
  critical scaling limit is imported.

[CD]: stress-vector-current-dipole.md
[VD]: stress-vector-chain-defect.md
[VC]: stress-vector-color-reduction.md
[QM]: quasilocal-odd-matching.md


## Sixteenth-batch continuation: cylinder bounds and spectral root rigidity

[Lipschitz magnetic cylinders](cylinder-response-transport.md),
CY2--CY3, extends the present absolute one-spin response bound
to every finite magnetic cylinder with bounded first derivatives,
including all real characteristic-function frequencies. Its
constants are uniform in bounded masks and fixed test seminorms.
This is a response bound, with the complete reflected even
source retained; it does not identify a descendant coefficient
or prove tightness of the vector insertion.

[Dipole spectral scaling](dipole-spectral-scaling.md), DSS10,
proves that a fixed reflected root at normal height \(a\) has
\(a\) times the unit-root response in smooth transverse packets,
up to \(O(R^{-1})\) at macroscopic normal heights. The conditional
cluster mark in DP31 still requires control. DSS11--DSS22
transfers an assumed distributional bulk profile to the positive
dipole spectral profile; DSS24--DSS33 separately gives a rate-free
sufficient condition for the arbitrary local odd observable's
one-spin descendant. That condition is weak cancellation of a
source-weighted complex joint spectral measure, with infinite
energy retained as a possible contact contribution. It is not
deduced from the bulk two-point profile or the bounded-gradient
cylinder theorem, and remains open for the actual stress vector.
