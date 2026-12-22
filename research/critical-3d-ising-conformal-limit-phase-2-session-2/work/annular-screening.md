# Annular transfer and entropy contraction

Date: 2026-10-26 (America/Los_Angeles). Forward exploration from main `669f471ef4ad4ad8e336b5ae7449b3077b67608b`. The complete unit `ENTRY.md` was read. This note develops an exact channel consequence of the previously defined annular free energy, a multiscale entropy product, and a wired-arm contraction. It does not establish a uniform annular bound. No independent review, formal verification, or novelty claim is made.

## 1. Geometry and the additional result

Use the prescribed infinite critical free nearest-neighbor Ising state mu. Let R>=2 and set

\[
A=B_R,\qquad U=\partial_{\rm ext}B_R,\qquad
T=\partial_{\rm ext}B_{2R},\qquad
\Gamma_R=(B_{2R}\cup T)\setminus B_R.
\tag{AS1}
\]

Every original edge in the indicated induced graph is retained. The two terminal sets U,T are fixed to prescribed spin configurations when forming its partition function. Define

\[
F_R=\log\frac{Z_{+,+}(\Gamma_R)}{Z_{-,+}(\Gamma_R)},
\qquad
\epsilon_R=e^{-F_R}.
\tag{AS2}
\]

The exact Edwards--Sokal identity ER28 in [boundary-entropy-response.md](boundary-entropy-response.md) says

\[
\epsilon_R=\phi_R^{++}(U\not\leftrightarrow T).
\tag{AS3}
\]

The FK weight is proportional to the usual edge weight times 2 to the number of clusters meeting neither terminal. Both terminals have fixed plus color. The connection in (AS3) is a physical open path in Gamma_R, excluding any artificial connection used to encode their common fixed color.

The new use of this quantity concerns the entire inward conditional channel

\[
\Pi_R(v,u)=\mu(\sigma_U=u\mid\sigma_T=v),
\qquad u\in\{-1,1\}^U,\quad v\in\{-1,1\}^T.
\tag{AS4}
\]

It includes every mixed-sign outer record. For any two probability laws alpha,beta on the outer records,

\[
\boxed{
D(\alpha\Pi_R\|\beta\Pi_R)
\le(1-e^{-2F_R})D(\alpha\|\beta).
}
\tag{AS5}
\]

Thus the same annular free energy supplies a quantitative relative-entropy contraction through a shell, rather than only an upper bound for a single all-plus conditional entropy. Section 3 proves (AS5) directly. No GHS inequality in a mixed-sign field is used.

## 2. Factorization of the annular partition kernel

Let K_R(u,v)>0 be the partition function on Gamma_R with its terminal spins fixed to u,v. Terminal-terminal edges inside U or T are included, so the actual graph is unchanged. These edges only contribute factors depending on one terminal record, and will cancel in the normalized cross ratio.

For ordered configurations u'>=u and v'>=v, ferromagnetic FKG gives

\[
K_R(u',v')K_R(u,v)
\ge K_R(u',v)K_R(u,v').
\tag{AS6}
\]

Here and below order means coordinatewise spin order. A direct finite-field proof avoids any ambiguity about pinned mixed-sign records. Approximate each fixed terminal spin by a field of magnitude H with its prescribed sign. To pass from u to u', increase the fields on precisely the flipped inner terminal sites from -H to H; do the same on the flipped outer sites for v to v'. The mixed derivative of the log partition function is the covariance of two sums with nonnegative weights. Ferromagnetic FKG makes it nonnegative for arbitrary values of the other fields, including negative ones. Its integral over the two field parameters proves the finite-H inequality. Dividing by the common pinning normalization and taking H to infinity gives (AS6).

Define the normalized interaction kernel

\[
\mathcal R_R(u,v)=
\frac{K_R(u,v)K_R(-,-)}{K_R(u,-)K_R(-,v)}.
\tag{AS7}
\]

Equation (AS6) first gives R_R>=1. It also makes R_R nondecreasing in each terminal configuration: for example, the ratio R_R(u',v)/R_R(u,v) is at least one by applying (AS6) to the ordered outer pair (-,v). Consequently

\[
1\le\mathcal R_R(u,v)
\le\mathcal R_R(+,+)
=\frac{K_R(+,+)K_R(-,-)}{K_R(+,-)K_R(-,+)}
=e^{2F_R}.
\tag{AS8}
\]

The last equality uses zero-field spin flip on the annulus. It also proves F_R>=0. The individual partition functions can have surface-sized logarithms; they have disappeared from the interaction bound.

Let a_R(u)>0 be the partition function of B_R with U fixed to u, including all edges joining B_R to U and excluding edges wholly inside U. The nearest-neighbor Markov property gives the exact conditional kernel

\[
\Pi_R(v,u)
=\frac{a_R(u)K_R(u,v)}{\sum_{u'}a_R(u')K_R(u',v)}.
\tag{AS9}
\]

The exterior beyond T contributes a factor depending only on v, which cancels. This formula holds for the infinite free state because only finitely many terminal spins are conditioned and the interior specification is finite.

Put

\[
q_R(u)=\frac{a_R(u)K_R(u,-)}{\sum_{u'}a_R(u')K_R(u',-)}
=\Pi_R(-,u).
\tag{AS10}
\]

Factoring K_R using (AS7) yields

\[
\Pi_R(v,u)
=q_R(u)\frac{\mathcal R_R(u,v)}{\sum_{u'}q_R(u')\mathcal R_R(u',v)}
\ge e^{-2F_R}q_R(u)
\quad\hbox{for every }u,v.
\tag{AS11}
\]

This common minorization keeps the actual interior partition weight a_R. It does not replace the inner boundary by a uniformly sampled or independent record. The same conclusion would hold for any positive interior weight, since its value never enters (AS8).

## 3. Relative-entropy contraction

Write eta_R=e^(-2F_R)=epsilon_R^2. If eta_R<1, equation (AS11) decomposes the stochastic kernel as

\[
\Pi_R(v,\cdot)=\eta_Rq_R(\cdot)+(1-\eta_R)Q_R(v,\cdot),
\tag{AS12}
\]

where Q_R is another stochastic kernel. The notation Q_R here is a channel, not the pressure variance budget used in the other notes.

Introduce a Bernoulli label choosing the first component with probability eta_R independently of the input. For input laws alpha and beta, the joint output laws including this label have relative entropy

\[
(1-\eta_R)D(\alpha Q_R\|\beta Q_R)
\le(1-\eta_R)D(\alpha\|\beta).
\tag{AS13}
\]

Discarding the label can only decrease relative entropy. This proves (AS5). If eta_R=1, the channel is independent of the input, and (AS5) holds with zero on its right. Infinite input relative entropy causes no difficulty; the finite output bound used below is obtained separately.

This is a finite-channel proof. In particular it does not invoke a dimension-independent spatial mixing theorem or presume contraction at criticality with a fixed positive constant. The actual contraction coefficient depends on the actual unknown F_R.

## 4. A nested-shell entropy product

Fix an integer R>=2. Set R_j=2^j R and U_j=partial_ext B_(R_j), and let

\[
\nu^{(n)}=\mu(\,\cdot\mid\sigma_{U_n}\equiv+).
\]

The finite variables U_n,U_(n-1),...,U_0 and the interior B_R form the inward Markov chain furnished by the separating shells. Its channel from U_(j+1) to U_j is precisely Pi_(R_j). Let mu_j and nu_j^(n) denote the two U_j marginals.

The top step has a finite interaction cost:

\[
D(\nu_{n-1}^{(n)}\|\mu_{n-1})\le F_{R_{n-1}}.
\tag{AS14}
\]

Indeed its likelihood is mu(E_(U_n)|sigma_(U_(n-1))=u)/mu(E_(U_n)). The increasing event E_(U_n) has minimum and maximum conditional probabilities at the all-minus and all-plus inner records. Their ratio is exp(F_(R_(n-1))) by the separating-shell cancellation ER24--ER26. Normalization then places the log likelihood in an interval of length F_(R_(n-1)) containing zero.

Applying (AS5) to each remaining step and then data processing into B_R gives

\[
\boxed{
D(\nu^{(n)}|_{B_R}\|\mu|_{B_R})
\le F_{R_{n-1}}
\prod_{j=0}^{n-2}(1-e^{-2F_{R_j}}).
}
\tag{AS15}
\]

The same upper bound applies to the scalar block-sum entropy or any other observable of B_R. For n=1 the product is empty and (AS15) recovers the one-annulus bound. The top cost is an interaction free energy, not the surface order cost -log mu(E_(U_n)).

If F_(2^jR)<=C uniformly over the indicated scales, then

\[
D(\nu^{(n)}|_{B_R}\|\mu|_{B_R})
\le C(1-e^{-2C})^{n-1}.
\tag{AS16}
\]

In terms of the radius ratio L/R=2^n, this is a polynomial entropy-decoupling bound with exponent

\[
\zeta_C=-\frac{\log(1-e^{-2C})}{\log2}>0.
\tag{AS17}
\]

Pinsker gives the corresponding full-configuration total-variation bound. No number of internal spins appears in the estimate.

A nonuniform criterion also follows without discarding the scale dependence:

\[
D(\nu^{(n)}|_{B_R}\|\mu|_{B_R})
\le F_{R_{n-1}}
\exp\!\left[-\sum_{j=0}^{n-2}e^{-2F_{R_j}}\right].
\tag{AS18}
\]

For example, an additional bound F_(2^jR)<=A+B log(j+2) with 0<=B<=1/2 would make the right side tend to zero as n tends to infinity. For B<1/2 the sum grows at least as a positive multiple of n^(1-2B); for B=1/2 it grows at least logarithmically, which still dominates the top logarithmic factor. Such a bound is not established for the actual model.

The large-radius-ratio conclusion must not be confused with bounded d_R for the original comparable geometry B_R inside B_(2R). Sending the outer boundary much farther away changes that geometry. Equation (AS18) alone, with no bound on its F terms, does not pay the pressure noncollapse criterion.

## 5. Physical annular nonconnection contracts the wired arm

There is also an exact FK inequality involving the actual plus-box magnetization:

\[
\boxed{
m_{2R}^+\le(1-\epsilon_R)m_R^+.
}
\tag{AS19}
\]

To prove it, realize m_(2R)^+ as the probability that 0 physically connects to the fixed external boundary T in the FK graph for B_(2R) with plus boundary. Expose all edges inside B_R and all edges joining B_R to U. If 0 does not reach U through these exposed edges, it cannot reach T. If it does, any physical path reaching T must contain a suffix in Gamma_R connecting U to T, obtained after its last exit from B_R.

Conditioned on the exposed edges, the induced wiring on U is dominated by wiring every vertex of U and T to the same fixed terminal class. The corresponding annular FK law is phi_R^(++). The event of a physical U--T connection is increasing in the annular edges, so its conditional probability is at most 1-epsilon_R. Integrating leaves the probability of 0 reaching U through the inner graph. By boundary monotonicity this is at most the wired inner-box value m_R^+. This proves (AS19). Artificial terminal wiring is used only for stochastic comparison, and is never counted as the physical crossing event.

Iteration gives

\[
m_{2^nR}^+
\le m_R^+\prod_{j=0}^{n-1}(1-\epsilon_{2^jR}).
\tag{AS20}
\]

Thus a scale-uniform epsilon_R>=epsilon>0 would imply the polynomial wired-arm upper bound

\[
m_L^+\le C L^{-\gamma},\qquad
\gamma=-\frac{\log(1-\epsilon)}{\log2}>0,
\tag{AS21}
\]

first on dyadic scales and then at all radii by domain monotonicity. This is an explicit reason the desired annular estimate is substantial.

There is a useful consistency constraint on its possible strength. The critical wired-arm lower bound m_L^+>=c/L holds in this nearest-neighbor model. Together with (AS20), it gives

\[
\sum_{j=0}^{n-1}-\log(1-\epsilon_{2^jR})
\le n\log2+\log(Rm_R^+/c).
\tag{AS22}
\]

In particular a uniform epsilon_R>=epsilon>1/2 on all sufficiently large dyadic scales is impossible. Equivalently an eventual uniform upper bound F_R<=C<log2 is impossible. A prospective proof cannot make the dyadic annular interaction arbitrarily small at criticality. This does not rule out a finite uniform bound with a larger constant.

## 6. Scope and source

The new actual finite-scale results are the common kernel component (AS11), the KL contraction (AS5), the entropy product (AS15), and the wired-arm product (AS20). Their estimates are expressed in the exactly defined annular partition function; the scale-uniform free-energy premise remains unproved.

For the narrower purpose of proving noncollapse, the scalar-boundary branch explores a weaker direct criterion based on the boundary-connected load in the ordinary outer-wired box. That route does not require wiring the inner shell as well. The present stronger criterion earns uniform control over every outer spin record and a composable full-configuration entropy channel. These are different payoffs, and the stronger hypothesis should not be imposed merely for convenience.

The primary scope check is van Engelenburg--Garban--Panis--Severo, *One-arm exponents of the high-dimensional Ising model*, [arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2): Theorem 1.1 gives the critical lower wired-arm bound used in (AS22); the paragraph immediately after Theorem 1.12 states that even a polynomial three-dimensional upper bound for either the wired or infinite-volume one-arm probability remains open there. Its high-dimensional upper bounds and its conditional three-dimensional lower bound do not provide the premise of (AS21). A targeted primary-source search did not locate a later result paying the exact annular premise; this is not an exhaustive claim about the literature.

The finite FKG and domain-Markov inputs are the same ones already used in the current unit. The normalized-kernel and relative-entropy derivations are given in full here. Other units and frozen inputs were not modified, and no remote write was made by this branch.

## 7. Read-only synthesis with the retained-response budget

This short addendum uses session 1's [retained-response-02.md](https://github.com/TheorySwampland/ising-model-cache/blob/4c5e2dde76579b79e0cc926dbc13b7c40d3bd166/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-02.md), pinned at `4c5e2dde76579b79e0cc926dbc13b7c40d3bd166`, especially RB11, RB14, RB19 and RB39. That unit was read only. The link supplies the conditional-variance budget, not a boundary-entropy estimate or a theorem about the retained predictor being an ordinary Ising source.

### Exact mean transfer through a separating grid

Let X be a finite nonnegative linear spin source, with C=E_mu X^2>0. Retain a deterministic grid record G containing the boundaries of all cells meeting the source, together with its retained source spins. Suppose those finitely many cells and their boundaries lie strictly inside the exterior plus boundary T used to define nu=mu(.|E_T). Put

\[
P=E_\mu[X\mid G],\qquad V=\operatorname{Var}_\mu(X\mid G),
\qquad C_*=E_\mu P^2,\quad\alpha=C_*/C.
\tag{AS23}
\]

The DLR law inside each cell, once G is fixed, is the same under mu and nu. Consequently

\[
E_\nu[X\mid G]=P,\qquad
\operatorname{Var}_\nu(X\mid G)=V,\qquad
\boxed{E_\nu X=E_\nu P.}
\tag{AS24}
\]

If the deterministic critical-grid ceiling RB39 gives V<=K, total variance gives C_*=C-E_mu V>=C-K. Hence, for C_*>0,

\[
\boxed{
\frac{(E_\nu X)^2}{C}
=\alpha\frac{(E_\nu P)^2}{C_*},\qquad
1-K/C\le\alpha\le1.
}
\tag{AS25}
\]

Thus the scalar normalized boundary-mean criterion transfers exactly to the true nonlinear grid predictor. In a grid regime with K/C tending to zero, the two criteria are asymptotically equivalent. There is no additional boundary-mean replacement error. Also Var_nu(P)<=Var_nu(X)<=C: the first inequality is conditional total variance, and the second is the original positive-source plus-boundary GHS comparison. No GHS claim for the nonlinear predictor is required. Controlling its boundary mean remains a separate task; small discarded variance alone does not do so.

### Spatial contraction of the even-response remainder

The factorization (AS7)--(AS11) works in the outward direction as well. Indeed the joint shell law has the form a(u)K_R(u,v)b(v), with positive factors a,b. For the infinite state one may define b(v)=mu_T(v)/sum_u a(u)K_R(u,v), so no infinite partition function is introduced. Transposing the same normalized kernel gives a common outward-channel component of weight e^(-2F_R).

The Bernoulli-label proof of (AS13) also applies to chi-square divergence. Therefore the outward channel contracts centered conditional expectations in L2 by the factor 1-e^(-2F_R) in squared norm. To see the latter directly, apply chi-square contraction to densities 1+delta f for bounded centered f and then divide by delta^2; finite-state approximation gives the L2 formulation.

Suppose X, P and V above are supported or measurable strictly inside U_0, and an observation Y is generated from the two independent replicas' outer records on U_n. Define

\[
\rho_n=\prod_{j=0}^{n-1}(1-e^{-2F_{R_j}}),\qquad
m_Y=E[X^2/C\mid Y],\qquad d_Y=E[XX'/C\mid Y].
\tag{AS26}
\]

The independent second replica does not change the first-replica even response before observation. Iterated outward contraction and the original Ising fourth-moment bound give

\[
\boxed{
\operatorname{Var}(m_Y)\le\rho_n(EX^4/C^2-1)\le2\rho_n,
\qquad Ed_Y^2\le\rho_n^2.
}
\tag{AS27}
\]

For the second inequality, condition first on both outer records: the conditional XX' factors into the product of the two original conditional means. Each has normalized squared norm at most rho_n. Any further observation is another L2 contraction. For the retained predictor, the identical argument and conditional Jensen give

\[
\alpha^2\operatorname{Var}(m_{*,Y})
\le\rho_n(EP^4/C^2-\alpha^2)
\le\rho_n(3-\alpha^2),
\qquad m_{*,Y}=E[P^2/C_*\mid Y].
\tag{AS28}
\]

Most directly, the exact remainder in RB11 is e_Y=E[V/C|Y]-E[V/C]. Because V is measurable inside U_0, its squared response obeys

\[
\boxed{
Ee_Y^2\le\rho_n\operatorname{Var}(V/C)
\le\rho_n\mathcal B,
\qquad \mathcal B=\epsilon(\beta-\epsilon),\quad
\epsilon=EV/C,\quad\beta=K/C.
}
\tag{AS29}
\]

If a deterministic lower endpoint L<=V is available, the same statement holds with the smaller RB16d budget B_osc=(epsilon-L/C)(beta-epsilon). For a finite bounded-signal Brownian observation of the outer record pair, RB18--RB19 and the terminal conditional expectation give

\[
\int_0^\infty E\|b^m(t)-\alpha b^{m_*}(t)\|^2dt
\le\rho_n\mathcal B.
\tag{AS30}
\]

This combines spatial propagation with the previously paid all-strength residual budget. The exact common conditional law follows from the separating grid: outside observations are conditionally independent of discarded cell spins given G in each replica. It does not identify block products with microscopic overlaps.

Neither (AS28) nor (AS30) supplies the signal-relative retained estimate v_*(t)<=L t^2 A_* required in RB31. The spatial factor itself is not uniformly controlled without an annular estimate, and moving observations far away can suppress the physical signal A at the same time. These corollaries therefore do not establish a non-Gaussian floor or a fixed-power limit.
