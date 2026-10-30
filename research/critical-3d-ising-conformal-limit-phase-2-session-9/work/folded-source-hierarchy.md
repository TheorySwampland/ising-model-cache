# A reflection-even source hierarchy for the enhanced vector

Date: 2026-10-29 (America/Los_Angeles). Thirteenth exploration batch,
starting from main@2b532354e5aa6f78bc9cc850e06634421e28062e.
The complete unit entry was reread. These are author-level exploratory
derivations, not independently reviewed or formally certified results.
No literature-priority claim is made.

## 1. The sector that is now paid

The dipole comparison [DP] extends to **one reflection-odd magnetic
insertion with an arbitrary reflection-even magnetic exponential**.
The exponential may be complex, and every fixed derivative in its
parameters is included. The bound has an explicit source-count budget.
The reflection is taken through the center of the local vector insertion.

Let \(\theta_u\) reflect in the coordinate plane \(x_j=u_j\). For a
fixed magnetic source \(X_R(z)=\Phi_R(H_z)\), set

\[
 E_{R,u}(z)=\frac{X_R(z)+X_R(z)\circ\theta_u}{2},\qquad
 A_{R,u}(z)=\frac{X_R(z)-X_R(z)\circ\theta_u}{2}.
\tag{FS1}
\]

For a fixed local reflection-odd spin polynomial \(O\), Schwartz
tests \(f,g\), and any mask \(|\eta_{R,u}|\le1\), define

\[
 \mathscr L_R^\eta(O;g,f;z)
 =Rb_R\sum_u\eta_{R,u}g(u/R)
       \mu[O_u\Phi_R(f)e^{E_{R,u}(z)}].
\tag{FS2}
\]

Under the existing M0 normalization assumptions,

\[
 \boxed{\quad
 \sup_R|\mathscr L_R^\eta(O;g,f;z)|
 \le C_{O,f,g,M}
       \exp\!\left\{\frac V2\left(\sum_i|z_i|\right)^2\right\}.
 \quad}
\tag{FS3}
\]

Here \(V<\infty\) is a uniform original-field variance bound for
fixed positive Schwartz envelopes of the source tests. It does not
depend on \(R,u\), or the derivative order. In particular the
actual \(\mathcal A_j\), with Walsh coefficient budget at most \(90\),
has this bound.

The distinguished insertion \(\Phi_R(f)\) contributes only its
reflection-odd part. Thus FS3 is an all-order statement in the
reflection-even source variables, with exactly one reflection-odd
external insertion. It is not yet an all-order statement in the
unrestricted magnetic source. The latter's remaining terms contain
at least three reflection-odd source factors; an exact formula is
given in Section 6.

## 2. The disagreement-set law is positively associated

Work first in a finite reflection-symmetric free box, using the
folding of DP3--DP4. Write \(H\) for the positive half-box, \(B\)
for its reflection plane, and

\[
 p_x=(\sigma_x+\sigma_{\theta x})/2,\qquad
 m_x=(\sigma_x-\sigma_{\theta x})/2,\qquad
 D=\{x\in H:m_x\ne0\}.
\tag{FS4}
\]

Conditional on \(D\), the disagreement signs \(\kappa_x=m_x\),
\(x\in D\), and the agreement/plane signs are independent zero-field
ferromagnetic Ising models. The disagreement graph has coupling
\(2\beta\). The agreement graph has vertex set
\(S_D=B\cup(H\setminus D)\), coupling \(2\beta\) off the plane and
across its incident edges, and coupling \(\beta\) within the plane.
Consequently the exact law of \(D\) is

\[
 \pi(D)=\frac{Z_-(D;0)Z_+(S_D;0)}
                 {\sum_{D'\subset H}Z_-(D';0)Z_+(S_{D'};0)}.
\tag{FS5}
\]

Partition functions here are unnormalized spin sums. Their powers
of \(2\) cause no difficulty: the total number of agreement,
disagreement, and plane sign variables is \(|H|+|B|\), independent
of \(D\).

For a ferromagnetic Ising model with nonnegative site fields, the
partition function as a function of its induced vertex set is
log-supermodular:

\[
 Z(S\cup T)Z(S\cap T)\ge Z(S)Z(T).
\tag{FS6}
\]

For completeness, adding a vertex \(x\) to \(S\) gives

\[
 \frac{Z(S\cup\{x\})}{Z(S)}
 =2\left\langle
       \cosh\!\left(h_x+\sum_{y\in S}J_{xy}\sigma_y\right)
   \right\rangle_{S,h}.
\tag{FS7}
\]

Expand the hyperbolic functions using \(J,h\ge0\). All coefficients
are nonnegative. Enlarging \(S\) increases the old spin moments by
GKS, introduces further nonnegative terms, and multiplies by factors
\(\cosh J\ge1\). Thus the ratio in FS7 is increasing in \(S\).
Multiplying these one-vertex comparisons proves FS6.

Both factors in FS5 satisfy FS6 as functions of \(D\); complementation
interchanges unions and intersections. The law \(\pi\) therefore
satisfies the FKG lattice condition and is positively associated.
This is the usual duplicate-variable mechanism behind mixed
correlation inequalities, with the reflection-plane graph retained
explicitly. Related classical statements appear in [LP] and [KY].

For fixed \(x,y\in H\), define

\[
 F_{xy}(D)=\mathbf1_{\{x,y\in D\}}
            \langle\kappa_x\kappa_y\rangle_{D,2\beta}.
\tag{FS8}
\]

It is nonnegative and increasing in \(D\), by GKS domain
monotonicity. Its expectation is the original positive reflected
kernel

\[
 \pi(F_{xy})=K_\Lambda(x,y)
 =\mu_\Lambda(m_xm_y).
\tag{FS9}
\]

For nonnegative fields \(q\) on the agreement/plane graph, put

\[
 R_q(D)=\frac{Z_+(S_D;q)}{Z_+(S_D;0)}.
\tag{FS10}
\]

This function is decreasing in \(D\). Indeed its expansion is a
nonnegative sum of spin moments with coefficients from the fields;
adding agreement vertices increases the old moments and adds
nonnegative field terms. Positive association now gives the
opposite-monotonicity estimate

\[
 \boxed{\quad
 \pi(F_{xy}R_q)\le\pi(F_{xy})\pi(R_q)
                  =K_\Lambda(x,y)\pi(R_q).
 \quad}
\tag{FS11}
\]

No external-field inequality for a changed full Ising law is being
assumed in this step.

## 3. One odd insertion with a complete even source

Let \(O\circ\theta=-O\), with finite spin Walsh expansion
\(O=\sum_Qc_Q\sigma_Q\) and \(L_O=\sum_Q|c_Q|\). Let \(W_+\) be
the positive reflected support used in [DP]. Given \(D\) and all
agreement/plane signs, \(O\) is odd in the disagreement signs,
and its conditional Walsh coefficient sum is at most \(L_O\).
The finite FK coloring bound DP6 therefore gives, pointwise in
the agreement/plane signs,

\[
 \left|
    \left\langle O\,m_y\right\rangle_{\kappa\mid D}
 \right|
 \le L_O\sum_{x\in W_+}F_{xy}(D).
\tag{FS12}
\]

An arbitrary complex reflection-even magnetic source has the form

\[
 P=\sum_{x\in H}a_xp_x+\sum_{z\in B}a_z\sigma_z.
\tag{FS13}
\]

It contains no disagreement signs. Let \(P^+\) be the same source
with each coefficient replaced by its absolute value. Taking the
absolute value of the agreement-sign integral, then using the
ordinary ferromagnetic moment expansion, bounds its exponential
by the partition ratio \(R_{|a|}(D)\). Apply FS11 to FS12:

\[
 \boxed{\quad
 |\mu_\Lambda(O\,m_y e^P)|
 \le L_O\sum_{x\in W_+}K_\Lambda(x,y)\,
                                  \mu_\Lambda(e^{P^+}).
 \quad}
\tag{FS14}
\]

This estimate is uniform in the number of magnetic source sites.
It permits arbitrary agreement and plane spins in \(O\); those
were kept until the pointwise bound FS12.

For a nonnegative real reflection-even magnetic field \(P\),
FS11 also gives the normalized comparison

\[
 0\le\mu_P(m_xm_y)\le K_\Lambda(x,y),\qquad
 \mu_P(F)=\frac{\mu_\Lambda(Fe^P)}{\mu_\Lambda(e^P)}.
\tag{FS15}
\]

Thus a positive symmetric field suppresses the disagreement
two-point kernel relative to the original zero-field kernel.
The local-record version FS14 has the same suppression bound
after normalization. The finite path comparison DP14 can then
replace the finite sum of roots by a constant times the original
single dipole \(k_j(y)\). The constant is independent of \(P\).

All formulas are finite-volume statements first. The original
Schwartz-source envelopes justify the same finite-profile and
free-volume limits as in [CD]. Only local spin correlations and
exponential expectations are passed to the limit; no nonlocal
folded connectivity limit is required.

## 4. Derivative-scale smearing and the distinguished collar

Use

\[
 b_R^2R^3\chi(R)\le C_M,\qquad
 cR^{4/3}\le\chi(R)\le CR^2
\tag{FS16}
\]

and the inherited original Gaussian magnetic envelope. Choose
nonnegative Schwartz functions \(q_i\ge|f_i|\) for the source
profiles \(H_z=\sum_i z_if_i\), and set \(q_z=\sum_i|z_i|q_i\).
A positive source dominating FS13 for \(P=E_{R,u}(z)\) is

\[
 Q_{R,u}(z)=
 \frac{\Phi_R(q_z)+\Phi_R(q_z)\circ\theta_u}{2}.
\tag{FS17}
\]

Translation/reflection invariance and Cauchy--Schwarz give

\[
 \mu(Q_{R,u}(z)^2)
 \le V\left(\sum_i|z_i|\right)^2,\qquad
 \mu(e^{Q_{R,u}(z)})
 \le\exp\!\left\{\frac V2\left(\sum_i|z_i|\right)^2\right\},
\tag{FS18}
\]

uniformly in \(R,u\). In the first inequality choose
\(V\ge\sup_{R,i}\mu(\Phi_R(q_i)^2)\); a reflected translate has
exactly the same variance as the original test. The second
inequality is the original Ising magnetic moment bound.

The source \(E_{R,u}\) is reflection even and \(O_u\) is odd, so
the pairing with \(\Phi_R(f)\) is exactly its pairing with

\[
 b_R\sum_{y_j>u_j}
 \{f(y/R)-f(\theta_u y/R)\}\,m_{u,y},
\qquad
 m_{u,y}=(\sigma_y-\sigma_{\theta_u y})/2.
\tag{FS19}
\]

Apply FS14 and FS18. The remaining positive kernel/test sum is
precisely the one paid in DP20--DP24: the test difference vanishes
on the reflection plane, and reindexing its fixed microscopic root
difference gives \(\chi(R)/R\). The outer enhanced sum then costs
\(b_R^2R^3\chi(R)\). This proves FS3.

If the distinguished spin insertion in FS19 is restricted to
\(|y-u|_\infty\le L\), the same reflection-invariant restriction and
DP25 give

\[
 |\mathscr L_{R,\le L}^\eta(O;g,f;z)|
 \le C\frac{\chi(L)}{\chi(R)}
       \exp\!\left\{\frac V2\left(\sum_i|z_i|\right)^2\right\}.
\tag{FS20}
\]

Thus \(L=R^{1/2}\) costs \(O(R^{-1/3})\) on each fixed compact
complex source domain. This removes the collar of the
**distinguished reflection-odd insertion**. It does not remove
every label created by differentiation of the even exponential.

The companion [reflected-current boundary estimate][RB], RB2,
also pays an entire slab, including all transverse endpoints:

\[
 |\mathscr L_{R,\mathrm{slab}(L)}^\eta(O;g,f;z)|
 \le C\frac{L^2}{\chi(R)}
       \exp\!\left\{\frac V2\left(\sum_i|z_i|\right)^2\right\},
 \qquad
 \mathrm{slab}(L)=\{0<|y_j-u_j|\le L\}.
\tag{FS20a}
\]

Indeed use DP14 to bound the finite root sum in FS14 by the
single dipole, the mean-value estimate
\(|f(y/R)-f(\theta_u y/R)|\le C|y_j-u_j|/R\), and
RB2's uniform bound on each complete transverse dipole row.
Summing the normal heights gives \(CL^2/R\) before the outer
enhanced normalization. The same even-source derivatives below
inherit FS20a with its displayed slab factor.

The bounds apply to the actual two parities separately, to their
average, and to arbitrary bounded masks. Source-dependent outer
weights are allowed when their stated Schwartz seminorms are
uniform on the compact parameter domain.

## 5. Every even-source derivative and an explicit count budget

The left side of FS3 is entire in its finitely many source
parameters. The bounds hold on enlarged complex domains, so all
fixed derivatives inherit FS3 and FS20 by Cauchy's formula.

There is also a useful estimate with constants explicit in the
derivative count. With one even source variable and the same
\(V>0\), optimizing the Cauchy radius \(r=\sqrt{n/V}\) gives

\[
 \left|\frac{d^n}{dz^n}
       \mathscr L_R^\eta(O;g,f;z)\bigg|_{z=0}\right|
 \le C\,n!\left(\frac{eV}{n}\right)^{n/2},
 \qquad n\ge1.
\tag{FS21}
\]

For \(n\) distinct even-source variables whose positive envelopes
all have variance at most \(V\), use the polydisc radius
\(r=(nV)^{-1/2}\). Then

\[
 \left|
   \partial_{z_1}\cdots\partial_{z_n}
       \mathscr L_R^\eta(O;g,f;z)\big|_{z=0}
 \right|
 \le C(enV)^{n/2}.
\tag{FS22}
\]

The same estimates acquire the factor \(\chi(L)/\chi(R)\) for the
distinguished collar. If \(V=0\), the even source is zero in
\(L^2\) and the positive-degree derivatives vanish, so no limiting
interpretation of the displayed radii is needed.

For the actual spin-flip-odd vector, derivatives of odd total
even-source degree vanish by global spin flip: \(O\) and the
distinguished magnetic insertion already supply two odd factors.
The nonzero degrees in FS21 are therefore \(n=2k\). These are
genuine bounds for arbitrarily high fixed odd external-spin
orders, after projecting all but one external profile to their
reflection-even parts about the insertion center.

The constants grow at Gaussian moment order. They control an
entire exponential in this sector, rather than only a collection
of separately bounded fixed-order coefficients.

## 6. The unrestricted source leaves an exact cubic remainder

For the full original source \(X_R(z)\), reflection in the plane
through \(u\) gives the identity

\[
 \mu[O_u e^{X_R(z)}]
 =\mu[O_u e^{E_{R,u}(z)}\sinh A_{R,u}(z)].
\tag{FS23}
\]

Its linear part
\(\mu[O_u A_{R,u}e^{E_{R,u}}]\) is already covered by FS3, because
the even part of \(X_R\) contributes zero in that pairing.
The complete difference is

\[
 \begin{split}
 &Rb_R\sum_u\eta_{R,u}g(u/R)
 \{\mu[O_u e^{X_R}]
           -\mu[O_u A_{R,u}e^{E_{R,u}}]\}\\
 &\quad=\frac{Rb_R}{2}\sum_u\eta_{R,u}g(u/R)
   \int_0^1(1-t)^2
       \mu[O_u A_{R,u}^3 e^{E_{R,u}}
                                  \cosh(tA_{R,u})]\,dt.
 \end{split}
\tag{FS24}
\]

This is the entire Taylor formula for \(\sinh A-A\); it is valid
for complex sources. It isolates every missing higher odd-source
term in one explicit three-insertion expression. FS24 is an
identity, not a bound or vanishing statement for its right side.

There is a small-amplitude consequence with a stated scale.
**For this consequence additionally assume that \(O\) is odd under
global spin flip**, as is the actual \(\mathcal A_j\). Keep an
even background \(E_{R,u}(z)\), an odd source \(A_{R,u}(w)\),
and replace the latter by \(sA_{R,u}(w)\). The original local
odd-current-mark/source envelope [CD] gives an \(O(R)\) bound on
any fixed enlarged \(s,z,w\) domain. Reflection makes the functional
odd in \(s\). Cauchy's formula therefore gives

\[
 \mathscr F_R(s)=s\mathscr F'_R(0)+O_K(R|s|^3),\qquad
 |\mathscr F'_R(0)|\le C_K.
\tag{FS25}
\]

The envelope remains uniform in the translated reflection center:
the reflected source has the same original variance, and its
convolution at \(u\) equals that of the original profile there.
The usual source-number-uniform bound CD6 pays the local record.
Thus \(\mathscr F_R(s_R)/s_R-\mathscr F'_R(0)\to0\) whenever
\(s_R=o(R^{-1/2})\), \(s_R\ne0\). This shrinking-source tangent
does not establish the fixed-source target \(s=1\).

## 7. Why the conditional Gaussian shortcut is false

The disagreement spins are conditionally an Ising model, but their
annealed zero-inflated field need not satisfy a Gaussian moment
bound with its own covariance. A finite example records the
obstruction exactly.

Take the original three-spin path \(-1,0,1\), with coupling
\(\beta>0\), and fold about \(0\). Let
\(p=(\sigma_1+\sigma_{-1})/2\),
\(m=(\sigma_1-\sigma_{-1})/2\), and \(a=\cosh(2\beta)\).
In the positive reflection-even background \(sp\), the
disagreement variable has

\[
 r:=\mu_{sp}(m^2)=\frac1{a\cosh s+1},\qquad
 \mu_{sp}(e^{tm})=1+r(\cosh t-1).
\tag{FS26}
\]

Its fourth cumulant is

\[
 \kappa_4^{sp}(m)=r-3r^2.
\tag{FS27}
\]

Choose \(s=2\). Then \(a\cosh s>2\) for every \(\beta>0\),
including \(\beta=\beta_c\), so \(r<1/3\) and FS27
is strictly positive. The proposed estimate
\(\mu_{sp}(e^{tm})\le e^{r t^2/2}\) fails already at order \(t^4\).
Moreover the physical fields on the two endpoints are
\((s+t)/2\) and \((s-t)/2\), both nonnegative when \(|t|<s\).
Thus even that positivity does not give a GHS/Gaussian rule for
the folded disagreement variable relative to its background
covariance.

This does not disprove an original-model hierarchy bound of some
other form. It identifies the invalid inference. With a nonzero
disagreement source, FS10 is multiplied by

\[
 R_-(D)=\frac{Z_-(D;q_-)}{Z_-(D;0)},
\tag{FS28}
\]

which is increasing in \(D\) for nonnegative \(q_-\).
The product \(R_-(D)R_{q_+}(D)\) is not supplied with the
decreasing monotonicity required by FS11. Replacing it by a
factorized original Gaussian envelope needs a further argument.
The finite example is an obstruction to that general shortcut,
not a counterexample to the critical scaling proposition or to
the restricted theorem FS3.

## 8. Outcome and remaining obligation

The new proved sector contains the enhanced actual vector,
one arbitrary distinguished spin profile, and a complete
reflection-even magnetic source, with all fixed derivatives,
Gaussian-order count budgets, and a paid distinguished collar.
It preserves the reflection plane, the original Gibbs state,
and the original M0 normalization throughout.

To pass from FS3 to the original complete magnetic source, the
signed cubic reflected-source expression FS24 still needs a
bound and ultimately a matching/cancellation statement. Neither
the one-spin dipole ratio criterion in [DP] nor ordinary even
packet mixing supplies it. The full signed tensor/core Ward
relation and the non-Gaussian conformal-limit problem remain open.

## Inputs and provenance

- [DP], DP3--DP25: exact folding, the original reflected Green
  kernel, positive-root comparison, and the derivative/collar
  smearing estimates.
- [CD], CD6, CD10--CD11: the source-number-uniform ordinary
  current-mark bound, M0, and original source envelopes.
- [RB], RB2--RB3: the complete transverse dipole-row bound,
  used only for the additional distinguished slab estimate FS20a.
- [LP]: classical Percus/FKG duplicate-variable correlation
  inequalities. FS5--FS11 give the required finite-volume argument
  with the actual reflection plane and its couplings included.
- [KY], Theorem 2.1 and Corollary 2.1: related mixed
  agreement/disagreement correlation inequalities for two Ising
  copies with nonnegative sum/difference fields. Their replica
  theorem is not silently applied to a different folded boundary
  law; the folding-specific proof is supplied above.
- [AZ], Theorem D.2 and Eq. (E.2): a complementary original-current
  interpretation of the two-point reflected difference. That
  two-point theorem is not a higher-source estimate. No use is
  made here of the separate Appendix C derivation of the
  Ding--Song--Sun inequality.

[DP]: rooted-dipole-response.md
[CD]: stress-vector-current-dipole.md
[RB]: reflected-current-boundary.md
[LP]: https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications/jll.pub_101.pdf
[KY]: https://www.csun.edu/~vcmth00m/correl.pdf
[AZ]: https://arxiv.org/html/2509.02850v3

## Fourteenth-batch continuation

[The cubic reflected-source estimate](cubic-reflected-source.md),
CR3--CR23, bounds every fixed unrestricted odd source order
\(2k+1\) at the enhanced scale by \(O((1+\log R)^k)\), including
the cubic \(O(\log R)\) bound, with the complete reflection-even
exponential and all its fixed source derivatives retained. Its
explicit count budget improves the shrinking-source tangent
window to \(s=o((\log R)^{-1/2})\). A uniform bound for FS24's
complete fixed-amplitude remainder remains unknown; the cubic
coefficient bound alone does not establish it. The tail-only
sharpness example in CR24 is an auxiliary probability example,
not an Ising counterexample. The historical derivations and
scope statements above are preserved.

## Fifteenth-batch continuation

[RSE2--RSE5](root-conditioned-source-energy.md) now bound the
complete fixed-amplitude reflected magnetic source by
\(\exp(O_K(\sqrt{\log R}))=R^{o(1)}\) on every fixed compact
complex source domain, with all fixed mixed derivatives.
Thus FS24's full remainder has a subpolynomial upper bound;
the former lack of an arbitrary fixed-amplitude estimate is
superseded at this strength. The one-odd-insertion \(O(1)\)
sector, the exact remainder identity, and the later cubic/log
and tangent bounds retain their original scopes.

RSE15--RSE23 extend FS20a's distinguished insertion collar to
deletion of **all reflection-odd source couplings** in a growing
slab inside the full exponential. Every fixed
\(L=R^\alpha\), \(0<\alpha<2/3\), gives vanishing error;
the complete reflection-even source is retained. RSE24--RSE25
identify the remaining rooted partition-ratio criterion for
a uniform \(O(1)\) source bound. It remains open, together
with descendant matching and the signed Ward estimate.

## Sixteenth-batch continuation

[RSG2--RSG6](reflected-source-response-geometry.md) now control the
complete imaginary magnetic source at every frequency by a linear
frequency bound, with no exponential frequency loss. They also
give a real-part-dependent complex tube of width O((log R)^(-1/2));
odd-source derivatives retain explicit logarithmic costs.
[The cylinder transport theorem](cylinder-response-transport.md)
extends the uniform bound to bounded-gradient cylinder tests.

RSG12--RSG18 sharpen deletion of the complete odd source in a slab
to an imaginary-sector budget (L^2/chi(R)) times O(sqrt(log R)),
with the complete even source retained and derivative-dependent
windows stated explicitly. The original one-odd-insertion sector
and exact remainder identity remain valid. Uniform O(1) control
at a fixed real source and descendant matching remain open.
