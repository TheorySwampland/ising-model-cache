# Even boundary information and the remaining extensive response

Date: 2026-10-29, America/Los_Angeles. Seventeenth exploration batch.
Starting main: be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1.
The complete [ENTRY.md](../ENTRY.md) was read.
Status: author derivations from finite ferromagnetic comparison,
the stated primary covariance inequality and the retained ERC
source convention; not independent certification.

[ERC24](exterior-response-channel.md) bounds a local conditional
score uniformly over the boundary by one critical plus-boundary
magnetization. Evenness gives a stronger statement after averaging
over the **actual free exterior**: the conditional score's
\(L^1\) fluctuation costs the square of that magnetization.
The pointwise bound and the averaged bound together give
\(L^p\) cost \(m^{1+1/p}\).

The full local spin record modulo a common sign flip consequently
has averaged conditional TV error \(O(m^2)\) and chi-square
information \(O(m^3)\) about the entire exterior. Fixed local
even reweightings change the exterior law by the same TV and
chi-square orders. These are actual Ising estimates, not
assumptions on a putative critical flow.

For the variance-normalized entire response of one exterior
score, the cost is nearly quadratic in \(m\). The extensive sum
in ERC25 still needs a spatially summed estimate. The result is
an Ising endpoint statement; the complete soft sign action is
not assumed to satisfy its ferromagnetic comparison hypotheses.

## 1. Finite free law, a local carrier and its boundary record

Let \(G\) be a finite graph with nonnegative pair couplings,
zero field and free boundary. Write its law as \(\mu_G\).
Take a block \(B\subset G\) and a finite connected set
\(K\subset B\), with a spanning tree \(T\) whose edge
couplings are at least \(j_0>0\). Put
\[
 k=|K|,\qquad \vartheta=\tanh j_0,\qquad
 b_a=E_{\mu_G}[a\mid\sigma_{G\setminus B}],\qquad
 \bar b_a=b_a-E_{\mu_G}a .
 \tag{EBR1}
\]
The observable \(a\) depends only on \(K\) and is even under
the common sign flip. A connected carrier may contain sites
on which \(a\) does not actually depend.

Let \(\langle\cdot\rangle_B^0\) be the isolated free-block law.
Let \(\langle\cdot\rangle_B^+\) retain every edge from \(B\)
to \(G\setminus B\) with its exterior endpoint fixed plus,
and write \(m_B^+(u)=\langle\sigma_u\rangle_B^+\).
For a fixed exterior record \(\eta\), the conditional field is
\[
 h_u^\eta=\sum_{\substack{v\notin B\\v\sim u}}J_{uv}\eta_v,
 \qquad |h_u^\eta|\le h_u^+ .
\]
No claim that an arbitrary even observable is increasing is used.

For the original model, take \(J_{uv}=\beta_I\),
\(B=B_L(x)\) and \(K\subset B_{r_0}(x)\).
For all sufficiently large ambient graphs containing that block,
\[
 m_B^+(u)\le m_I^+(L-r_0-1)=:m_L,\qquad u\in K,
\]
by plus-boundary domain monotonicity. The retained critical
continuity theorem gives \(m_I^+(r)\downarrow0\).
No rate for this modulus is inserted.

## 2. Ferromagnetic comparison propagates pair gaps to even monomials

Here is the precise comparison input. For finite spin systems
with interactions \(J_A\ge |J'_A|\), put
\(M_A=\langle\sigma_A\rangle_J\),
\(M'_A=\langle\sigma_A\rangle_{J'}\), and \(D_A=M_A-M'_A\).
Lebowitz's comparison inequality, equations (4)--(7) of [L77],
gives
\[
 D_A\ge0,\qquad
 D_A\ge
 \left|M_BD_{A\triangle B}-M_{A\triangle B}D_B\right|.
 \tag{EBR2}
\]
For completeness, the finite mechanism is short. For two
independent spin records set \(t=\sigma\sigma'\).
The conditional \(\sigma\)-interaction is
\(J_A+J'_At_A\ge0\), so its monomial trace is nonnegative
by GKS. The inequalities
\(1-t_{B\triangle C}\ge\pm(t_B-t_C)\), multiplied by that
trace and summed, give EBR2. This also proves the domination
for arbitrary mixed-sign boundary fields.

Apply it first with the plus-block law and the conditional law
at \(\eta\). For every monomial,
\[
 \langle\sigma_A\rangle_B^\eta
                  \le\langle\sigma_A\rangle_B^+.
 \tag{EBR3}
\]
Apply it next with plus and free block laws, and write
\[
 d_A=\langle\sigma_A\rangle_B^+
                      -\langle\sigma_A\rangle_B^0\ge0.
\]
Since \(0\le M_{A\triangle e}\le1\), EBR2 implies
\[
 d_{A\triangle e}
       \le\frac{d_A+d_e}{\langle\sigma_e\rangle_B^+}
       \le\vartheta^{-1}(d_A+d_e),\qquad e\in T .
 \tag{EBR4}
\]
The last inequality follows from GKS after deleting every
interaction except that tree edge.

For \(e=\{u,v\}\), GKS and the covariance domination in
Ding--Song--Sun, Corollary 1.3 [DSS], give
\[
 \boxed{0\le d_e\le m_B^+(u)m_B^+(v).}
 \tag{EBR5}
\]
Indeed
\(\langle\sigma_u\sigma_v\rangle_B^+
 \le\langle\sigma_u\sigma_v\rangle_B^0
      +m_B^+(u)m_B^+(v)\).
Only the nonnegative boundary field is needed for this
particular application.

Every even \(A\subset K\) is the odd-degree vertex set of
a unique subset \(T_A\) of the tree. Thus
\(\sigma_A=\prod_{e\in T_A}\sigma_e\).
Iterating EBR4, beginning with \(d_\varnothing=0\), gives
\[
 \boxed{
 d_A\le\vartheta^{-(k-1)}
             \sum_{e=\{u,v\}\in T_A}m_B^+(u)m_B^+(v)
 \le\vartheta^{-(k-1)}\mathfrak b_{K,B},\quad
 \mathfrak b_{K,B}:=\sum_{\{u,v\}\in T}m_B^+(u)m_B^+(v).}
 \tag{EBR6}
\]
The constant depends on a microscopic carrier, not on the
block or ambient volume. This is a finite comparison
calculation; no assumption of independent boundary arms
or BK inequality for FK is made.

## 3. Actual exterior averaging gives the square

For a monomial \(\sigma_A\), let
\(b_A=\langle\sigma_A\rangle_B^\eta\) with \(\eta\)
sampled from the actual free ambient law.
Then \(E b_A=\langle\sigma_A\rangle_G\).
GKS domain monotonicity gives
\(\langle\sigma_A\rangle_G\ge
  \langle\sigma_A\rangle_B^0\).
Since EBR3 is a pointwise upper bound,
\[
 \begin{split}
 E_{\mu_G}|b_A-\langle\sigma_A\rangle_G|
 &=2E_{\mu_G}(b_A-\langle\sigma_A\rangle_G)_+\\
 &\le2\{\langle\sigma_A\rangle_B^+
                   -\langle\sigma_A\rangle_G\}
 \le2d_A .
 \end{split}
 \tag{EBR7}
\]
The middle equality uses the zero mean of the centered
quantity. Arbitrary boundary records have been averaged
with their actual probabilities; none are discarded.

Expand the even observable in its Walsh basis:
\(a=\sum_{A\subset K,\ |A|\ {\rm even}}\widehat a_A\sigma_A\).
Combining EBR6--EBR7 proves
\[
 \boxed{
 \|\bar b_a\|_{L^1(\mu_G)}
 \le2\vartheta^{-(k-1)}
          \left(\sum_A|\widehat a_A|\right)\mathfrak b_{K,B}.}
 \tag{EBR8}
\]
The coefficient sum is at most \(2^{k/2}\|a\|_\infty\).
For the fixed original-Ising carrier in Section 1,
\[
 \boxed{\|\bar b_a\|_1\le C_{K,\beta_I}\|a\|_\infty m_L^2.}
 \tag{EBR9}
\]

Independently, the monotone plus/minus coupling used in ERC24
gives the pointwise estimate
\[
 \|\bar b_a\|_\infty
     \le2\sum_{u\in K}\delta_u a\,m_B^+(u)
     \le C_K\|a\|_\infty m_L ,
 \qquad
 \delta_u a=\tfrac12\sup_\sigma|a(\sigma)-a(\sigma^u)|.
 \tag{EBR10}
\]
The ambient marginal is another mixture between the same
plus/minus specifications, so this bound also holds at finite
\(G\). Interpolation now yields, for every fixed \(1\le p<\infty\),
\[
 \boxed{\|\bar b_a\|_p
                \le C_{K,\beta_I}\|a\|_\infty m_L^{1+1/p}.}
 \tag{EBR11}
\]
The \(L^2\) exponent is \(3/2\). The \(L^\infty\) statement
remains EBR10. The averaged quadratic estimate is not a
uniform quadratic bound over all prescribed exterior records.

All these assertions pass first through free graph exhaustion
at fixed \(B,K\). The exact conditional function depends only
on the finite nearest-neighbor shell, so the DLR limit needs no
new infinite-volume conditional construction. Then \(L\) may
increase, including along ERC's source-radius schedule.

## 4. The complete local even record has a small information budget

Let \(\mathcal Z_K=\{\pm1\}^K/\{\sigma\sim-\sigma\}\).
Record \(Z_K=[\sigma_K]\), so its observables are exactly
the even local functions. For an orbit \(z\), put
\[
 p_z=P(Z_K=z),\qquad
 p_z^\eta=P(Z_K=z\mid\sigma_{G\setminus B}=\eta).
\]
The indicator of an orbit is even and has Walsh coefficient
sum exactly one. There are \(2^{k-1}\) orbits. Therefore EBR8
gives
\[
 \boxed{
 E\|\mathcal L(Z_K\mid\sigma_{G\setminus B})
                      -\mathcal L(Z_K)\|_{\rm TV}
                          \le C_{K,\beta_I}m_L^2.}
 \tag{EBR12}
\]
This is TV on the finite local record, averaged over the full
exterior law.

A local finite-energy bound supplies \(p_z\ge c_{K,\beta_I}>0\).
For example, at maximum degree six one may take
\(p_z\ge2(1+e^{12\beta_I})^{-k}\).
EBR10 gives
\(\sup_\eta|p_z^\eta-p_z|\le C_Km_L\), whereas EBR9
gives \(E|p_z^\eta-p_z|\le C_Km_L^2\). Hence
\[
 \boxed{\begin{split}
 \chi^2\!\left(
  \mathcal L(Z_K,\sigma_{G\setminus B})
      \,\middle\|\,
  \mathcal L(Z_K)\otimes\mathcal L(\sigma_{G\setminus B})
                    \right)
 &=E\sum_z\frac{(p_z^\eta-p_z)^2}{p_z}\\
 &\le C_{K,\beta_I}m_L^3,\\
 I(Z_K;\sigma_{G\setminus B})&\le C_{K,\beta_I}m_L^3 .
 \end{split}}
 \tag{EBR13}
\]
The mutual-information inequality uses \(D(P\|Q)\le\chi^2(P\|Q)\).

For every centered even \(F=F(\sigma_K)\), Cauchy--Schwarz
on the orbit alphabet gives
\[
 E|E[F\mid\sigma_{G\setminus B}]|^2
 \le \chi^2\,E|F|^2.
\]
Consequently the maximal correlation of the local even record
with arbitrary square-integrable exterior data is at most
\[
 \boxed{
 |\operatorname{Cov}(F,H)|
 \le C_{K,\beta_I}m_L^{3/2}
                \|F\|_2\|H-EH\|_2,\quad
 H\ {\rm exterior\ measurable}.}
 \tag{EBR14}
\]
All constants can be bounded exponentially in \(k\), up to
polynomial factors, for a tree with the stated coupling lower
bound and the cubic finite-energy bound. No uniformity for
growing \(K\) is asserted unless that cost is also paid.

There is a related statement in the reverse direction.
Let \(r=r(\sigma_K)\ge0\) be even, \(Er=1\), with bounded
supremum, and set \(d\mu^r=r\,d\mu_G\). Exactly,
\[
 \frac{d\mu^r_{G\setminus B}}{d(\mu_G)_{G\setminus B}}
                 =E[r\mid\sigma_{G\setminus B}].
\]
Thus
\[
 \boxed{\begin{split}
 \|\mu^r_{G\setminus B}-(\mu_G)_{G\setminus B}\|_{\rm TV}
                  &\le C_{K,\beta_I}\|r\|_\infty m_L^2,\\
 \chi^2(\mu^r_{G\setminus B}\|(\mu_G)_{G\setminus B})
                  &\le C_{K,\beta_I}\|r\|_\infty^2m_L^3 .
 \end{split}}
 \tag{EBR15}
\]
The relative entropy is bounded by the second line.
This includes bounded even local defects \(r=e^V/Ee^V\)
and conditioning on any specified local orbit, by finite
energy. It compares the **entire exterior laws** and has a
constant uniform in the ambient volume.
It does not assert a comparable estimate for an extensive
reweighting or for conditioning on a growing set at no cost.

## 5. Nearly quadratic normalized source response for one exterior score

Take a nonzero finite nonnegative source \(w\), and let
\[
 S=\sum_{y\in G}w_y\sigma_y,\qquad
 W=ES^2>0,\qquad Y=S/\sqrt W.
\]
The ordinary finite-graph GHS bound and spin-flip symmetry give
\[
 EY^2=1,\qquad Ee^{tY}\le e^{t^2/2},\quad t\in\mathbb R .
 \tag{EBR16}
\]
No large-graph lower bound on \(W\) is needed for this
single-source statement.

With \(b=b_a\), define the actual variance-calibrated response
\[
 \begin{split}
 \mathscr C_G(b;z)
 &=\operatorname{Cov}(e^{zY},b)
     -\tfrac12\operatorname{Cov}(Y^2,b)\,E[zYe^{zY}]\\
 &=E[\bar b\,R_z(Y)],\qquad
 R_z(y)=\cosh(zy)-1-\tfrac12E[zY\sinh(zY)]\,y^2 .
 \end{split}
 \tag{EBR17}
\]
The second identity uses evenness and the zero mean of
\(\bar b\). The order-\(z^2\) terms in \(R_z\) cancel because
\(EY^2=1\). Taylor's formula and EBR16 show that, for
\(|z|\le H\), \(q\ge2\),
\[
 |R_z(y)|\le C_H|z|^4(1+|y|^4)e^{H|y|},\qquad
 \|R_z(Y)\|_q\le C_H|z|^4q^2e^{C_Hq}.
 \tag{EBR18}
\]
The source-envelope constant in this display is independent
of \(G,w\).

Use EBR11 at \(p=q/(q-1)\). Then
\[
 |\mathscr C_G(b;z)|
 \le C_{H,K}\|a\|_\infty |z|^4
             m_L^{\,2-1/q}q^2e^{C_Hq}.
\]
Choosing \(q=\max\{2,\sqrt{\log(e/m_L)}\}\), and enlarging
constants at bounded \(m_L\), gives
\[
 \boxed{
 \sup_{|z|\le H}
 \frac{|\mathscr C_G(b_a;z)|}{|z|^4}
 \le C_{H,K,\beta_I}\|a\|_\infty
      m_L^2\exp\!\left(C_H\sqrt{\log(e/m_L)}\right).}
 \tag{EBR19}
\]
At \(z=0\) interpret the ratio by its analytic continuation;
at \(m_L=0\) interpret the right side as zero.
The right side tends to zero without a boundary power law.

The same argument gives the simpler fixed-moment estimate.
For \(j\ge2\), set
\[
 \mathscr R_{2j}(b)
   =\operatorname{Cov}(Y^{2j},b)
                -jEY^{2j}\operatorname{Cov}(Y^2,b).
\]
Using \(\|Y^{2j}\|_q\le C_jq^j\) and
\(q=\max\{2,\log(e/m_L)\}\) yields
\[
 \boxed{
 |\mathscr R_{2j}(b_a)|
       \le C_{j,K,\beta_I}\|a\|_\infty
                    m_L^2[\log(e/m_L)]^j.}
 \tag{EBR20}
\]
The second-moment response \(j=1\) is exactly zero.

For a fixed finite family of signed Schwartz sources, use
the existing common Gaussian source envelope of ERC/MRL.
Hölder gives the corresponding near-quadratic bound on every
fixed complex source polydisc; Cauchy's formula gives all
fixed source derivatives. Its constants retain the finite
source envelope until the prescribed graph limit. The
fourth-order zero in EBR19 is specifically for the single
reference source; it is not imposed on arbitrary mixed
quadratic coefficients.

By linearity, for finitely many blocks and coefficients
\(\lambda_x\), with common fixed carriers and density bound \(A\),
\[
 \boxed{
 \left|\mathscr C_G\!\left(\sum_x\lambda_xb_{x,L_x};z\right)\right|
 \le C_{H,K}A|z|^4
   \sum_x|\lambda_x|\,m_x^2
                \exp\!\left(C_H\sqrt{\log(e/m_x)}\right),}
 \tag{EBR21}
\]
where \(m_x=m_I^+(L_x-r_0-1)\), and all the stated blocks
are contained in the ambient graph. This pays a genuinely
finite or uniformly summable family of local defects.
It does not provide a volume-independent bound when every
score center is given coefficient one.

## 6. The quadratic averaged order is present in finite Ising systems

A small exact example explains the two-boundary dependence.
Take a free four-vertex path \(b_1-u-v-b_2\).
Let the central edge have \(\tanh J_{uv}=t\in(0,1)\), and
the two outer edges have \(\tanh J=\epsilon\in(0,1)\).
Condition on \(\eta_1,\eta_2\) at its endpoints. Then
\[
 E[\sigma_u\sigma_v\mid\eta_1,\eta_2]
       =\frac{t+\epsilon^2\eta_1\eta_2}
                     {1+t\epsilon^2\eta_1\eta_2},\qquad
 E\sigma_u\sigma_v=t,\qquad
 E\eta_1\eta_2=t\epsilon^2.
 \tag{EBR22}
\]
These follow by summing the two interior spins, or multiplying
the independent edge variables on a free Ising tree.
Hence
\[
 \boxed{
 E\left|E[\sigma_u\sigma_v\mid\eta_1,\eta_2]-t\right|
       =(1-t^2)\epsilon^2,\qquad
 m_B^+(u)=m_B^+(v)
       =\frac{(1+t)\epsilon}{1+t\epsilon^2}.}
 \tag{EBR23}
\]
The ratio of the first quantity to the squared plus
magnetization tends to \((1-t)/(1+t)>0\).
The two outer edges may instead be fixed-coupling chains:
their effective \(\epsilon\) is the product of their
\(\tanh J\)'s, while the central carrier remains fixed.

Thus a universally higher power than two cannot replace
the averaged mean order over this finite ferromagnetic
class with a fixed positive carrier coupling.
This is not a lower bound for the full three-dimensional
critical cube, nor a counterexample to its scaling target.
The exponent three in the information upper bound is
not claimed sharp.

## 7. Application scope and the extensive estimate still missing

At the hard endpoint, MRL35 gives the actual finite first
softness sign score
\[
 A_{\beta,G}
    =-\frac{3\beta}{8}E_G+\frac{\beta^2}{8}P_{2,G}
                                       +\mathrm{constant}.
 \tag{EBR24}
\]
Its local densities are even and finite range.
The thermal density and MRL36's four/six-neighbor corrected
densities also have fixed microscopic carriers.
EBR8--EBR21 therefore apply to their individual exterior
records. No value or existence of \(b'(0)\) is inferred;
a specified thermal tangent remains a separate parameter.
Actual free-graph boundary terms stay in the finite score.

At the Ising block choice \(L_R\asymp\sqrt{\Theta_R}\)
from ERC14, the new local source cost is
\[
 m_I^+(L_R-r_0-1)^2
   \exp\!\left(C_H
       \sqrt{\log\{e/m_I^+(L_R-r_0-1)\}}\right)\longrightarrow0.
\]
This improves the local boundary accounting. However the
target still contains, in its required order of limits,
\[
 \lim_{G\uparrow\mathbb Z^3}
  \int_0^{T_*}\sum_{x\in G}
       \operatorname{Cov}_{\tau,G}
                 (C_{\tau,x,z},b_{\tau,x,L_R})\,d\tau .
 \tag{EBR25}
\]
The sum of the absolute one-record bounds in EBR21 introduces
the number of score centers. It has no graph-limit control.
Even after a source-sized informal truncation, the available
triple-logarithmic block radius supplies no compensating
power of \(R\). The actual source-weighted spatial covariance,
its variance contact, and the complete positive-softness
critical path remain unpaid.

The present proof uses ferromagnetic pair specifications and
GKS comparison with the free ambient law. The complete soft
sign action contains signed higher interactions; an inherited
even parity is not enough to apply EBR2 to that action.
Likewise these estimates are not uniform over arbitrary
completion-state exterior distributions.
The natural merger-flow densities and their disagreement-time
weights are also different objects from EBR13's local
spin-record information.

The results are compatible with the existing block and
semigroup quotients, but no new composition with the evolving
semigroup density norm is asserted. The original fixed-power,
all-real-mesh non-Gaussian conformal-limit problem remains open.

## Sources and read scope

- [ENTRY.md](../ENTRY.md) and
  [ERC](exterior-response-channel.md) were read in full.
  ERC19--ERC25 supplies the exact retained response and
  its already established pointwise boundary bound.
- [BRB](block-response-reduction.md), Sections 1--3,
  was read for the complete finite conditional and source
  conventions. No unchanged response proof is re-audited.
- [MRL](merger-response-localization.md), Section 6,
  was read for the finite endpoint score and the
  four/six-neighbor corrected representative.
- J. L. Lebowitz, [*Coexistence of Phases in Ising
  Ferromagnets*, J. Stat. Phys. 16 (1977), 463--476][L77].
  The primary author-hosted PDF was opened directly,
  including page images for equations (4)--(8).
  Only its finite comparison inequality is imported.
- J. Ding, J. Song and R. Sun,
  [*A New Correlation Inequality for Ising Models with
  External Fields*, arXiv:2107.09243v3][DSS].
  The primary text's Corollary 1.3 was read directly.
- The tree-gap propagation, actual-exterior averaging,
  local even-record information, exterior reweighting,
  near-quadratic normalized-source bounds and finite
  tree example are derived in this note.

[L77]: https://sites.math.rutgers.edu/~lebowitz/PUBLIST/lebowitz_153.pdf
[DSS]: https://arxiv.org/html/2107.09243v3
