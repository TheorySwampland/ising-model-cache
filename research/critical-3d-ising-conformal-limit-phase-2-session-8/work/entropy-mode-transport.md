# One common response space for an entropy ball of retained-record laws

Date: 2026-10-28 (America/Los_Angeles).
Source snapshot: main at 9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5.
Status: exploratory mathematical derivations with proofs below; no independent
review, formal verification, or claim of literature novelty.

## 1. Result and its exact scope

The fixed-record spectral budget in
[session 2, boundary action](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-retained-action.md)
does not select a common subspace for every boundary record. A common
subspace *can* be selected for a quantitatively specified family of
record laws. This note proves the following extension of that budget.

Fix a cube of side parameter \(m\), a probability law \(\pi\) of its
boundary/background record, and an entropy radius \(D_0<\infty\).
For each accuracy \(\epsilon>0\), there is a deterministic projection
\(P=P_{m,\pi,\epsilon,D_0}\), of rank bounded independently of \(m\),
which controls the averaged conditional boundary Hessian simultaneously
for every record law \(\nu\) satisfying
\(D(\nu\Vert\pi)\le D_0\). The projection is allowed to depend on the
reference law \(\pi\), but not on \(\nu\). The resulting rank bound is
exponential in \(D_0/\epsilon\).

This is an **original-law average statement**, not an all-record
statement. It keeps the conditional Ising kernel associated with a
given record unchanged. It does not compare the total covariance of a
mixture, which has an additional covariance of conditional means.
It controls quadratic boundary response, not a distance between full
retained laws or the transverse RG contraction O1.

The distinction from the earlier averaging observation is the order
of quantifiers:

\[
\text{earlier: }\quad
 \forall\nu\ \exists P_\nu;
\qquad
\text{here: }\quad
 \forall\pi,D_0,\epsilon\ \exists P\
 \forall\nu\text{ with }D(\nu\Vert\pi)\le D_0.
\tag{EM1}
\]

The constants are uniform in finite box size, boundary record, and
signed real magnetic backgrounds at the same fixed Ising couplings.
They are not asserted uniform under arbitrary changes of those couplings.

## 2. The exact matrix class being used

Use the finite cube, boundary observables \(B_u\), and Hessian
\(H_m(t;h)=\operatorname{Cov}_{t,h}(B)\) of BA3--BA5 in the source note.
Write \(r=(t,h)\), or restrict to binary \(t\) and a fixed \(h\) when
using an actual retained boundary law. The already derived estimates are

\[
 H(r)\succeq0,\qquad
 0\le H(r)_{uv}\le C(1+|u-v|)^{-1},\qquad
 \|H(r)\|_{\rm op}\le C_0m .
\tag{EM2}
\]

Every average \(M_\pi=\int H(r)\,\pi(dr)\) obeys

\[
 \operatorname{tr}M_\pi^3\le C_3m^3.
\tag{EM3}
\]

The averaging in EM3 follows from the same entrywise envelope and
geometric trace proof as for an individual Hessian. No unjustified
Loewner comparison with the zero-field covariance is used.

Let \(P_k\) project onto \(k\) largest eigenvalues of \(M_\pi\),
and let \(Q_k=I-P_k\). Then

\[
 \|Q_kM_\pi Q_k\|_{\rm op}\le
 m\left(\frac{C_3}{k+1}\right)^{1/3}.
\tag{EM4}
\]

For \(k\) at least the boundary dimension take \(P_k=I\).
Otherwise define

\[
 \delta_k=\min\left\{1,\
 \frac{C_3^{1/3}}{C_0(k+1)^{1/3}}\right\}.
\tag{EM5}
\]

Thus for every unit vector \(q\) in the range of \(Q_k\), the
record function

\[
 Y_q(r)=\frac{q^{\mathsf T}H(r)q}{C_0m}
\tag{EM6}
\]

takes values in \([0,1]\) and has \(\pi\)-mean at most \(\delta_k\).
The deterministic bound by one is the key additional resource in the
entropy argument.

## 3. A scalar entropy transport lemma, with the optimal universal modulus

For \(0<\delta<1\) and \(D\ge0\), define

\[
 \Psi(D,\delta)=
 \inf_{s>0}
 \frac{D+\log\!\left(1+\delta(e^s-1)\right)}s,
\tag{EM7}
\]

and cap the right side by one if necessary. Equivalently,
\(\Psi(D,\delta)\) is the largest \(x\in[\delta,1]\) with

\[
 {\rm kl}(x\Vert\delta)
 =x\log\frac{x}{\delta}
 +(1-x)\log\frac{1-x}{1-\delta}\le D;
\tag{EM8}
\]

it is one when \(D\ge\log(1/\delta)\). At \(D=0\) it is \(\delta\).
Set \(\Psi(D,0)=0\), since finite relative entropy implies absolute
continuity, and \(\Psi(D,1)=1\).

**Lemma.** If \(0\le Y\le1\), \(\pi Y\le\delta\), and
\(D(\nu\Vert\pi)\le D\), then

\[
 \nu Y\le\Psi(D,\delta)
 \le\min\left\{1,\
       \frac{D+\log 2}{\log(1/\delta)}\right\}.
\tag{EM9}
\]

**Proof.** Convexity of the exponential on the unit interval gives

\[
 e^{sY}\le 1+Y(e^s-1),\qquad
 \pi e^{sY}\le1+\delta(e^s-1).
\]

For completeness, put \(w=d\nu/d\pi\). Jensen's inequality applied
under \(\nu\) gives

\[
 s\nu Y-D(\nu\Vert\pi)
 =\nu\log(e^{sY}/w)\le\log\pi e^{sY}.
\]

The usual restriction to the support of \(w\), followed by
approximation if needed, justifies the identity when \(w\) can vanish.
This proves EM7. Taking \(s=\log(1/\delta)\) makes the logarithmic
term at most \(\log 2\), proving EM9.

The equivalence with EM8 can also be obtained without a minimax
argument. Given a record \(r\), generate a Bernoulli variable with
success probability \(Y(r)\), using the same Markov kernel under
\(\pi\) and \(\nu\). Relative entropy decreases under this operation
and under marginalization. If \(p=\pi Y\) and \(x=\nu Y\), then
\({\rm kl}(x\Vert p)\le D\). When \(x>\delta\ge p\),
\({\rm kl}(x\Vert\delta)\le{\rm kl}(x\Vert p)\); when
\(x\le\delta\) the conclusion is automatic. Finally, the example
\(Y=1_A\), \(\pi(A)=\delta\), with constant likelihood ratios on
\(A\) and its complement attains every allowed Bernoulli value.
Thus the modulus is optimal using only the hypotheses of this lemma.
\(\square\)

## 4. A deterministic subspace for the whole entropy ball

Define

\[
 M_\nu=\int H(r)\,\nu(dr).
\]

Applying EM9 to EM6 for every unit \(q\in\operatorname{ran}Q_k\)
proves the simultaneous estimate

\[
 \boxed{
 \sup_{D(\nu\Vert\pi)\le D_0}
 \frac{\|Q_kM_\nu Q_k\|_{\rm op}}m
 \le C_0\Psi(D_0,\delta_k).
 }
\tag{EM10}
\]

There is no entropy net, union bound over directions, or boundary-area
factor. The scalar lemma is uniform in \(q\), so the supremum defining
the operator norm can be taken after applying it.

In particular, to make the right side at most \(C_0\epsilon\),
it suffices to choose

\[
 \delta_k\le
 \exp\!\left[-\frac{D_0+\log2}{\epsilon}\right].
\tag{EM11}
\]

One possible rank bound is therefore

\[
 k+1\ge
 \frac{C_3}{C_0^3}
 \exp\!\left[\frac{3(D_0+\log2)}{\epsilon}\right].
\tag{EM12}
\]

The dimension is large but independent of \(m\) for fixed \(D_0\)
and \(\epsilon\).

The mixed block of the response matrix is also controlled. Positive
semidefiniteness implies, for any positive matrix \(M\),

\[
 \|QMP\|_{\rm op}^2
 \le\|QMQ\|_{\rm op}\,\|PMP\|_{\rm op}.
\tag{EM13}
\]

Indeed the scalar Cauchy--Schwarz inequality in the quadratic form
of \(M\) bounds \(|x^{\mathsf T}My|^2\) by
\((x^{\mathsf T}Mx)(y^{\mathsf T}My)\).
Since \(M_\nu\preceq C_0mI\), EM10 gives, with
\(\eta=\Psi(D_0,\delta_k)\),

\[
 \|M_\nu-P_kM_\nu P_k\|_{\rm op}
 \le C_0m(\eta+\sqrt{\eta}).
\tag{EM14}
\]

To see the coefficient in EM14, decompose into the \(P_k,Q_k\)
blocks. The off-diagonal self-adjoint matrix has norm
\(\|Q_kM_\nu P_k\|\), and the remaining lower diagonal block has
norm at most \(C_0m\eta\).

### 4.1 All integration stages, without a new stage-count cost

The earlier positive allocation is
\(H(r)=\sum_j A_j(r)\), \(A_j(r)\succeq0\), for deterministic
nested interior spin sets and each fixed outer record. Thus

\[
 \left\|\sum_j Q_k
       \left[\int A_j(r)\,\nu(dr)\right]Q_k\right\|_{\rm op}
 \le C_0m\Psi(D_0,\delta_k).
\tag{EM15}
\]

This controls the combined discarded quadratic response at all
stages using the same \(P_k\), for every record law in the entropy
ball. The normalization is the same outer side \(m\) at every
stage. Replacing it by each stage's smaller side is not justified.

## 5. Why bounded entropy gives only a logarithmic rank modulus

The slow modulus is not simply a defect of the proof for the abstract
matrix class. Reuse the geometric Walsh construction of BA22.
On one \(m\) by \(m\) face let \(n=m^2\), with \(m\) a power of two.
Let \(u\) be the constant unit vector and \(v_1,\ldots,v_{n-1}\)
the other normalized Walsh vectors. Set

\[
 A_\alpha=\frac m2
       (uu^{\mathsf T}+v_\alpha v_\alpha^{\mathsf T}).
\tag{EM16}
\]

The matrices are positive, have entries either zero or \(1/m\),
obey the inverse-distance envelope, and satisfy
\(\operatorname{tr}A_\alpha^3=m^3/4\).
Let the reference law be uniform in \(\alpha\).

For any rank-\(k\) projection \(P\), some \(\alpha\) has
\(\|Pv_\alpha\|^2\le k/(n-1)\).
Tilt the reference record law so that this \(\alpha\) has
probability \(p\), keeping the others uniform. Its entropy is
\({\rm kl}(p\Vert1/(n-1))\), while

\[
 \frac1m\|(I-P)E_\nu A_\alpha(I-P)\|_{\rm op}
 \ge\frac p2\left(1-\frac{k}{n-1}\right).
\tag{EM17}
\]

Choose \(n\) between fixed multiples of \(k+1\), using the available
powers of four, so that the bracket stays bounded away from zero.
For any fixed \(D_0>0\) and sufficiently large \(n\), take
\(p=D_0/[2\log(n-1)]\). Then

\[
 {\rm kl}(p\Vert1/(n-1))
 \le p\log(n-1)-\log(1-1/(n-1))\le D_0.
\]

Consequently the worst residual is at least
\(cD_0/\log(k+1)\). A polynomial decay in rank cannot follow
uniformly from EM2--EM3 and a bounded entropy radius alone.

These are **abstract admissible matrices**, not a construction of
critical Ising boundary Hessians. They do not contradict a stronger
actual-model theorem based on spatial structure or source restrictions.
They distinguish what the present assumptions pay from what they do
not pay.

In particular, the preexisting session-2
[boundary-mode note](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-boundary-mode.md),
BM10--BM11, already gives the actual zero-field law a geometric
projection and a small *Gaussian proxy* on its complement. That
stronger input leads to a polynomial-rank full-law entropy-ball
bound in [infrared-average-coordinates.md](infrared-average-coordinates.md).
The logarithmic lower example here is not an obstruction to that
actual-law result.

## 6. Actual magnetic reweightings and the separate thermal obligation

Let \(\mu\) be a finite original ferromagnetic Ising measure at the
fixed couplings, with any real background fields. Let \(R\) denote
the retained exterior record of the cube. If a perturbation \(F(R)\)
depends only on that record, then

\[
 d\mu_s=\frac{e^{sF(R)}}{\mu e^{sF(R)}}\,d\mu
\tag{EM18}
\]

changes its record law but keeps every interior conditional law
unchanged. Therefore EM10 applies with the actual record laws
\(\pi=\mathcal L_\mu(R)\), \(\nu_s=\mathcal L_{\mu_s}(R)\),
as soon as their relative entropy is bounded.

For a retained magnetic source
\(F=\sum_xv_x\sigma_x\), the arbitrary-real-field comparison of
[Ding--Song--Sun, Corollary 1.3](https://arxiv.org/html/2107.09243v3)
gives, on the same original finite graph \(D\),

\[
 \frac{d^2}{ds^2}\log\mu e^{sF}
 =\operatorname{Var}_{\mu_s}F
 \le \mathcal D_D(v):=
 \sum_{x,y}|v_x|G_D^{\mathrm f,0}(x,y)|v_y|.
\tag{EM19}
\]

Both the signs of \(v\) and of the background are allowed.
Only entrywise covariance domination is used.
Writing \(K(s)=\log\mu e^{sF}\), differentiation gives

\[
 D(\mu_s\Vert\mu)=sK'(s)-K(s)
 =\int_0^s rK''(r)\,dr
 \le \tfrac12s^2\mathcal D_D(v).
\tag{EM20}
\]

The integral formula is valid for negative \(s\) as well.
Marginalization cannot increase relative entropy. If \(F\) is
record-measurable, the full and record entropies in fact agree.
Thus EM10 supplies a common averaged response space on every
retained magnetic-source ball with
\(s^2\mathcal D_D(v)\le2D_0\).

For a source supported on the \(O(m^2)\) faces of a cube, the
homogeneous inverse-distance envelope yields
\(\mathcal D_D(v)\le Cm\|v\|_2^2\).
Hence an \(\ell^2\) source ball of radius \(O(m^{-1/2})\) has a
scale-uniform entropy budget. This is a concrete local source
application. It does not establish the same budget for an extensive
macroscopic smooth source under the normalization in the original
problem.

For an arbitrary bounded record observable \(F\), including a
retained-retained bond energy, there are elementary bounds

\[
 D(\nu_s\Vert\pi)\le |s|\,\operatorname{osc}F,\qquad
 D(\nu_s\Vert\pi)\le
 \frac{s^2(\operatorname{osc}F)^2}{8}.
\tag{EM21}
\]

The first follows by bounding the expectation and logarithmic
normalizer by the range of \(sF\); the second uses
\(\operatorname{Var}_{\nu_s}F\le(\operatorname{osc}F)^2/4\)
in EM20. These bounds normally grow with the number of perturbed
bonds. They do not give a useful scale-uniform thermal direction.

A change of the original temperature affects interior bonds and
the conditional Hessian itself. It is not a record-only weight,
and increasing couplings beyond their allowed envelope is not
covered here. Thermal closure remains a separate Ising estimate.

### 6.1 A common projection for the linear record-density response

There is a sharper infinitesimal consequence in a specified score
norm. Let \(\pi_t=e^{tF}\pi/\pi(e^{tF})\) on a finite record space,
let \(M_t=\int H\,d\pi_t\), and center \(F\) under \(\pi\).
Then

\[
 \dot M_0=\int F(r)H(r)\,\pi(dr).
\tag{EM22}
\]

The same \(P_k\), independent of \(F\), obeys

\[
 \boxed{
 \|\dot M_0-P_k\dot M_0P_k\|_{\rm op}
 \le 2C_0m\sqrt{\delta_k}\,\|F\|_{L^2(\pi)} .
 }
\tag{EM23}
\]

To prove the lower diagonal block estimate, fix a unit
\(q\in\operatorname{ran}Q_k\). The variable \(Y_q\) in EM6 has
\(\pi Y_q^2\le\pi Y_q\le\delta_k\), so
\(|\pi(FY_q)|\le\sqrt{\delta_k}\|F\|_2\).
For a unit \(p\in\operatorname{ran}P_k\), positivity gives

\[
 |q^{\mathsf T}H(r)p|^2
 \le(q^{\mathsf T}H(r)q)(p^{\mathsf T}H(r)p)
 \le C_0^2m^2Y_q(r).
\]

Cauchy--Schwarz therefore gives the same bound for
\(|q^{\mathsf T}\dot M_0p|\). The diagonal-plus-off-diagonal
block decomposition used in EM14 proves EM23.

Thus the derivative of the averaged quadratic response has a common
finite-rank approximation, with an \(O(k^{-1/6})\) error in the
centered \(L^2\) score norm. This explicitly couples the projection
to retained magnetic or retained bond-energy density scores when
their variances are bounded. The observable norm in O1 is a
different, potentially much weaker norm; no uniform bound of
\(\|F\|_2\) by that norm is available. EM23 is not an O1 estimate.

## 7. What is still excluded

1. **Pointwise compression over every binary record.** A point mass
   at a rare record has entropy \(\log(1/\pi(r))\), which can grow
   with the boundary area. The fixed-radius theorem does not cover
   all such records.
2. **Compression of the unconditional covariance.**
   \(\operatorname{Cov}_\mu(B)
   =E_\pi H(R)+\operatorname{Cov}_\pi(E[B\mid R])\).
   This note controls the first term. The second can carry the
   critical long-distance field.
3. **Arbitrary changes of the conditional kernel.** The companion
   [adaptive mode note](adaptive-mode-budget.md) treats joint
   reweighting under additional likelihood or common-envelope
   assumptions. It is a different statement.
4. **A scale-independent RG coordinate system.** The projection may
   depend on \(m\) and on the reference law. Its compatibility across
   successive physical scales is still unproved.
5. **Contraction of distinct field laws.** EM10 is an approximation
   estimate for response matrices. It gives no factor
   \(\rho<1\) for the law distance in O1.

## 8. Handoff and provenance

The new usable input is EM10, together with the exact entropy
modulus EM7--EM9, the no-stage-loss form EM15, and the actual
retained-source application EM18--EM20. It partially pays the
record-dependence problem in an explicitly averaged formulation.

The next task is to identify a class of *actual successive retained
laws*, on a common record space or under a specified coupling, with
a uniform entropy/likelihood budget and a closed rescaling of the
source ball. An entropy comparison between unspecified laws is
not available from this theorem. The critical conditional-mean
covariance and the noncontracting directions must then be handled,
not absorbed into the finite response projection by definition.

Sources actually used:

- Session 2 boundary-action note, BA3--BA10, BA12--BA16, and BA22:
  actual Hessian model, cubic trace, stage allocation, and abstract
  Walsh family, read at the source snapshot stated above.
- Ding--Song--Sun, arXiv:2107.09243v3, Corollary 1.3, equation (1.4):
  same-graph arbitrary-real-field entrywise covariance comparison.
  The primary statement was read directly during this continuation.
- The scalar entropy argument, common-space theorem, rank sharpness
  argument, and source-budget application are derived in this note.

The original joint scaling-limit problem remains open.
