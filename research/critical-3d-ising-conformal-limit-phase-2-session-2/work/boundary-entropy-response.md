# Boundary entropy from separating shells and positive-source response

Date: 2026-10-27. Exploration by `/root/entropy_response`. The complete `ENTRY.md`, the original problem, and the current source-growth, boundary-pressure, and pressure-entropy-criterion notes were read. This note derives a stronger actual-model entropy upper bound and two precise annular sufficient criteria. It does not prove bounded entropy or the full conformal-limit proposition. No independent review, formal verification, or literature novelty is claimed.

## 1. Main actual-model improvement

Use exactly the infinite-volume critical nearest-neighbor free Ising state `mu` on Z^3. For R>=2 let

\[
A=B_R,\qquad U=\partial_{\rm ext}B_R,\qquad
T=\partial_{\rm ext}B_{2R},
\tag{ER1}
\]

where the exterior vertex boundary contains the sites outside a set joined to it by one nearest-neighbor edge. Thus

\[
|U|=6(2R+1)^2,
\qquad U\subset B_{2R},\qquad
(x+B_{R-1})\subset B_{2R}\quad(x\in U).
\tag{ER2}
\]

Write `E_W={sigma_x=+1 for every x in W}`. Let `nu=mu(.|E_T)`, whose restriction to B_(2R) is precisely the plus-boundary Ising law used in the previous notes. Put

\[
d_R=D(\mathcal L_\nu(S_A)\|\mathcal L_\mu(S_A)),
\qquad D_R=D(\nu|_A\|\mu|_A).
\tag{ER3}
\]

The new upper bound is

\[
\boxed{
d_R\le D_R
\le\mathcal I(U,T)
\le\sum_{x\in U}\log\bigl(1+\mu(\sigma_x\mid E_T)\bigr)
\le6(2R+1)^2m_{R-1}^+,
}
\tag{ER4}
\]

with the exact positive-event interaction

\[
\mathcal I(U,T)=
\log\frac{\mu(E_U\cap E_T)}{\mu(E_U)\mu(E_T)}\ge0.
\tag{ER5}
\]

Critical continuity gives `m_(R-1)^+ -> 0`, so this proves

\[
\boxed{d_R\le D_R=o(R^2).}
\tag{ER6}
\]

This improves the previous surface-order bound without any unknown critical exponent. It does not imply a bounded entropy or even an upper bound O(R^alpha) with alpha<1. Those distinctions matter for the pressure/nondegeneracy criterion.

The proof of (ER4) works at every inverse temperature for the zero-field free state. Only the final little-o statement uses vanishing critical spontaneous magnetization. In dimension d the geometric factor is `2d(2R+1)^(d-1)`; no dimension-specific hyperscaling input enters.

## 2. Separating-shell data processing and an exact free-energy cancellation

### 2.1 The three variables form a Markov chain

Fix a finite free box containing T and its neighbors before passing to infinity. Every path from A to T exits A through U. Conditional on the entire spin configuration on U, the interior spins on A are independent of the spins outside A union U. In particular conditioning E_T does not change the conditional kernel of sigma_A given sigma_U.

Let `mu_U` be the U marginal and `nu_U=mu_U(.|E_T)`. Passing their common kernel into A gives `mu_A` and `nu_A`. Data processing gives

\[
d_R\le D_R\le D(\nu_U\|\mu_U).
\tag{ER7}
\]

All probabilities of the finite spin configurations in this argument are positive. The same identity follows directly from the infinite-volume nearest-neighbor DLR specification. No infinite all-plus event is conditioned upon.

### 2.2 Monotonicity supplies the relevant likelihood supremum

Set

\[
q(u)=\mu(E_T\mid\sigma_U=u),\qquad p=\mu(E_T).
\]

The likelihood ratio of the U marginals is exactly `q(u)/p`. Ferromagnetic boundary monotonicity makes q increasing in the coordinatewise order on u. Therefore

\[
q(u)\le q(\mathbf+)=\mu(E_T\mid E_U),
\]

and

\[
\begin{aligned}
D(\nu_U\|\mu_U)
 &=\nu_U\!\left[\log\frac{q(\sigma_U)}p\right]\\
 &\le\log\frac{q(\mathbf+)}p
 =\log\frac{\mu(E_U\cap E_T)}{\mu(E_U)\mu(E_T)}.
\end{aligned}
\tag{ER8}
\]

The right side subtracts the two individual rare-event free energies from the joint one. Thus the rarity of the entire all-plus outer boundary need not be paid directly. The old bound `-log mu(E_T)` keeps its full surface cost; (ER8) retains only the interaction with a separating inner shell.

This is a bound for the specific all-plus boundary event. An average mutual-information estimate over boundary configurations has not been substituted for it.

## 3. A GHS pinning lemma and proof of the sub-surface bound

The needed lemma is useful beyond the present concentric geometry.

**Lemma ER-A.** For any disjoint finite sets U,T in a zero-field finite ferromagnetic Ising graph, or in its infinite free limit,

\[
\mathcal I(U,T)
\le\sum_{x\in U}\log(1+m_x^T),
\qquad m_x^T=\mu(\sigma_x\mid E_T).
\tag{ER9}
\]

By symmetry the same bound with U and T interchanged is valid.

**Proof.** Enumerate U as x_1,...,x_n, and put U_j={x_1,...,x_j}. Sequential conditioning gives the exact identity

\[
\mathcal I(U,T)=\sum_{j=1}^n
\log\frac{1+\mu(\sigma_{x_j}\mid E_{U_{j-1}},E_T)}
              {1+\mu(\sigma_{x_j}\mid E_{U_{j-1}})}.
\tag{ER10}
\]

For clarity, the GHS step is first proved with finite positive fields. Let h>=0 be supported on U_(j-1), let k>=0 be supported on T, and write m_x(h)=<sigma_x>_h. GHS says that every truncated two-point function decreases when any nonnegative field is increased. Hence for y in U_(j-1),

\[
\partial_{h_y}\{m_x(h+k)-m_x(h)\}
 =\operatorname{Cov}_{h+k}(\sigma_x,\sigma_y)
  -\operatorname{Cov}_{h}(\sigma_x,\sigma_y)\le0.
\tag{ER11}
\]

Removing the nonnegative h fields and using the zero-field spin-flip mean gives

\[
0\le m_x(h+k)-m_x(h)\le m_x(k).
\tag{ER12}
\]

Taking the fields on U_(j-1) and T to infinity gives the same statement for the finite pinning events. Write the denominator mean in (ER10) as a_j>=0 and the increment produced by E_T as delta_j. Then

\[
0\le\delta_j\le m_{x_j}^T,
\qquad
\frac{1+a_j+\delta_j}{1+a_j}
\le1+m_{x_j}^T.
\tag{ER13}
\]

Insert this in (ER10), proving the lemma. Infinite free exhaustion preserves the finite local conditional probabilities because their denominators stay positive. No GHS inequality in a mixed-sign field is used.

To apply the lemma to (ER1), conditioning E_T gives the finite plus law in B_(2R). For x in U, the box x+B_(R-1) lies inside B_(2R). Plus-domain monotonicity therefore gives

\[
0\le m_x^T=\langle\sigma_x\rangle_{B_{2R}}^+
\le\langle\sigma_x\rangle_{x+B_{R-1}}^+=m_{R-1}^+.
\tag{ER14}
\]

Combining (ER7)--(ER9), log(1+s)<=s, and (ER2) proves (ER4).

Critical continuity is supplied by Aizenman--Duminil-Copin--Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, CMP 334 (2015), [arXiv:1311.1937v3](https://arxiv.org/abs/1311.1937v3). In this exact nearest-neighbor model it gives the zero limit of the decreasing plus-box means. The theorem provides no polynomial rate used implicitly here.

## 4. The interaction is an integrated annular response in nonnegative fields

The same upper bound has a continuous positive-source formulation, which avoids conditioning on a prescribed block sum. Define finite-source partition functions in the original infinite free state by

\[
Z(s,t)=\mu(e^{s S_U+t S_T}),\qquad L(s,t)=\log Z(s,t),
\quad s,t\ge0,
\tag{ER15}
\]

and the locally tilted law

\[
\mu_{s,t}(d\sigma)=Z(s,t)^{-1}
                e^{s S_U+t S_T}\mu(d\sigma).
\]

Since the two sources have finite support, all derivatives below exist. Direct differentiation gives

\[
\partial_s\partial_t L(s,t)
 =\operatorname{Cov}_{\mu_{s,t}}(S_U,S_T)
 =\sum_{x\in U,y\in T}
             \operatorname{Cov}_{\mu_{s,t}}(\sigma_x,\sigma_y)\ge0.
\tag{ER16}
\]

Integrating over a finite rectangle gives

\[
L(s,t)-L(s,0)-L(0,t)
 =\int_0^s\!du\int_0^t\!dv\,
        \operatorname{Cov}_{\mu_{u,v}}(S_U,S_T).
\tag{ER17}
\]

The hard-field endpoint is exact:

\[
e^{-s|U|-t|T|}Z(s,t)
 =\mu\!\left[e^{-2sN_-(U)-2tN_-(T)}\right]
 \longrightarrow\mu(E_U\cap E_T).
\tag{ER18}
\]

The analogous individual limits hold for Z(s,0) and Z(0,t), with positive limiting probabilities. The integrand in (ER17) is nonnegative, so monotone convergence over rectangles proves

\[
\boxed{
\mathcal I(U,T)=
\int_0^\infty\!du\int_0^\infty\!dv
 \sum_{x\in U,y\in T}
       \operatorname{Cov}_{\mu_{u,v}}(\sigma_x,\sigma_y).
}
\tag{ER19}
\]

Either iterated endpoint limit gives the same integral. All source fields in this formula are nonnegative and supported on the two shells. Thus GHS remains available. The annulus between them has not acquired a uniform positive bulk field; massive homogeneous-field estimates cannot be inserted without a further comparison.

### 4.1 Explicit saturation bounds

For x in U, first take the T field to infinity and keep a uniform field u on U. Removing just the x field, put a=<sigma_x> with the remaining U fields and no T field, and put a+delta=<sigma_x> with E_T also imposed. By GKS and (ER12),

\[
a\ge0,\qquad 0\le\delta\le m_x^T.
\]

The exact one-spin field transformation is

\[
F_u(m)=\frac{m+\tanh u}{1+m\tanh u}.
\]

Therefore the response at x obeys

\[
\begin{aligned}
0\le F_u(a+\delta)-F_u(a)
 &=\frac{\delta\operatorname{sech}^2u}
 {(1+a\tanh u)(1+(a+\delta)\tanh u)}\\
 &\le\frac{m_x^T\operatorname{sech}^2u}
                 {1+m_x^T\tanh u}.
\end{aligned}
\tag{ER20}
\]

The last expression increases in delta before its maximum delta=m_x^T is substituted and decreases in a. Integrating u from zero to infinity gives exactly log(1+m_x^T), recovering (ER9). This also quantifies the tail of the response integral:

\[
\int_H^\infty\!du\int_0^\infty\!dv\,
\operatorname{Cov}_{\mu_{u,v}}(S_U,S_T)
\le\sum_{x\in U}\log\frac{1+m_x^T}{1+m_x^T\tanh H}
\le (1-\tanh H)\sum_{x\in U}m_x^T.
\tag{ER21}
\]

The same estimate holds for the v tail with the shells interchanged. Thus arbitrarily large pinning fields do not hide an uncontrolled endpoint contribution.

There is also a simple bulk-covariance comparison. For x in U and y in T, remove their two local fields while keeping all other positive fields. If the remaining means are a,b and their two-spin correlation is c, the exact binary-pair tilt gives

\[
\operatorname{Cov}_{s,t}(\sigma_x,\sigma_y)
 =\frac{(c-ab)\operatorname{sech}^2s\operatorname{sech}^2t}
 {(1+a\tanh s+b\tanh t+c\tanh s\tanh t)^2}.
\tag{ER22}
\]

All a,b,c are nonnegative; GHS bounds c-ab by the original zero-field G(x-y). Consequently

\[
\mathcal I(U,T)\le\sum_{x\in U,y\in T}G(x-y).
\tag{ER23}
\]

For the comparable-radius shells, the Coulomb upper bound only makes this O(R^3), which is weaker than (ER4). It is useful for bounded sets separated by a large distance, but does not solve the present macroscopic shell problem. Merely invoking the infrared bound at this step loses the required scale.

### 4.2 A sufficient response criterion

In the original geometry, an upper bound independent of R on the integral (ER19) would imply the bounded d_R hypothesis used in PE-A and PE-B. This is a stronger sufficient condition than bounded scalar d_R, since (ER8) uses a worst-shell-configuration bound. Its advantage is that it is an explicit sum of ordinary truncated two-point responses in ferromagnetic nonnegative-field measures. It avoids asserting GHS for a law conditioned on S_A=s, where its hypotheses would fail.

The present estimate controls that integral by O(R^2 m_(R-1)^+), hence only o(R^2) without a rate. No uniform-integral or per-layer summability estimate is claimed.

## 5. An exact FK annular criterion

There is a different sufficient criterion in terms of an ordinary finite annular partition function. It is stronger than the scalar entropy premise and is not proved to hold uniformly here.

Let q_+=mu(E_T|E_U) and q_-=mu(E_T|sigma_U identically minus). Monotonicity gives q_-<=q(u)<=q_+. Since p=mu(E_T) is an average of q(u),

\[
D_R\le D(\nu_U\|\mu_U)
\le\log\frac{q_+}{q_-}.
\tag{ER24}
\]

Zero-field spin flip gives mu(sigma_U identically minus)=mu(E_U), so

\[
\frac{q_-}{q_+}
 =\frac{\mu(\sigma_U\equiv-,\sigma_T\equiv+)}
        {\mu(\sigma_U\equiv+,\sigma_T\equiv+)}.
\tag{ER25}
\]

Both U and T are vertex separators. The interior B_R partition function has the same value for all-plus and all-minus U by spin flip, and the exterior beyond T contributes the same factor in the two numerator/denominator expressions. These factors cancel. Thus (ER25) is the ratio `Z_(-,+)/Z_(+,+)` of the finite annular graph

\[
\Gamma_R=(B_{2R}\cup T)\setminus B_R,
\tag{ER26}
\]

with U and T fixed to the indicated signs. Edges are the original nearest-neighbor edges in the induced graph. No interaction across either removed component is retained without its correctly cancelling partition factor.

For an FK configuration omega on Gamma_R set `p_e=1-e^(-2 beta_c)` and let k_0(omega) count clusters meeting neither U nor T. Define the plus/plus FK law by weights

\[
\phi_R^{++}(\omega)\propto
 \prod_e p_e^{\omega_e}(1-p_e)^{1-\omega_e}
             2^{k_0(\omega)}.
\tag{ER27}
\]

Clusters hitting either terminal set are assigned the fixed plus color, so their coloring weight is one. Terminal sets may be wired internally when expressing the law. The event below always means a physical open connection between the two sets; the external fact that both colors are plus is not itself counted as an open connection.

For opposite terminal signs, exactly the configurations with no open cluster meeting both U and T admit a spin coloring. Every admissible configuration has the same weight as in (ER27). The elementary Edwards--Sokal expansion therefore gives

\[
\boxed{
\frac{Z_{-,+}}{Z_{+,+}}
 =\phi_R^{++}(U\not\leftrightarrow T),\qquad
D_R\le-\log\phi_R^{++}(U\not\leftrightarrow T).
}
\tag{ER28}
\]

In particular,

\[
\inf_R\phi_R^{++}(U\not\leftrightarrow T)>0
\quad\Longrightarrow\quad\sup_R d_R<\infty.
\tag{ER29}
\]

This is a concrete annular screening criterion, with both the edge law and the meaning of the crossing event fixed. It cannot be replaced by a crossing estimate under free FK boundary conditions. The plus/plus law changes the edge distribution as well as the allowed cluster colors.

The criterion is sufficient, not equivalent. The interaction bound (ER8) may be much smaller than log(q_+/q_-), since it only compares q_+ to the actual average p. A small probability of the opposite-boundary annular state does not by itself force large d_R.

### A small-interaction refinement

If F_R=log(q_+/q_-), the log likelihood on U has oscillation F_R. For any two probability laws with a positive likelihood ratio of range ratio at most exp(F_R),

\[
\|\nu_U-\mu_U\|_{\rm TV}\le\tanh(F_R/4).
\]

One proof bounds E_mu(L-1)_+ by the chord of (L-1)_+ between the minimum and maximum likelihood values, then maximizes subject to E_mu L=1 and max L/min L<=exp(F_R). The maximum is (exp(F_R/2)-1)/(exp(F_R/2)+1). The symmetrized entropy obeys

\[
D(\nu_U\|\mu_U)+D(\mu_U\|\nu_U)
=\int\log L\,d(\nu_U-\mu_U)
\le F_R\|\nu_U-\mu_U\|_{\rm TV}.
\]

Consequently

\[
D_R\le F_R\tanh(F_R/4)
\le\min\{F_R,F_R^2/4\}.
\tag{ER30}
\]

Thus strong annular screening would give a quadratic small-interaction entropy gain. Uniform screening itself remains unpaid.

## 6. Consequences, dimensional checks, and what this does not solve

The previous pressure estimate BP15 combines directly with (ER4). For r=floor(R/3), R sufficiently large, and Q_R=R^3 b^2 chi_R,

\[
R^3P(b)
\le C R\sqrt{m_{r-1}^+Q_R}+\tfrac12Q_R.
\tag{ER31}
\]

This is an actual improved interface. It is not a uniform bound at the target normalization, since R^2 m_(r-1)^+ need not remain bounded. Replacing the old surface entropy estimate by its little-o improvement does not justify passing to the bounded-entropy theorem.

The critical plus mean is a substantial remaining quantity. Even if a hypothetical matching estimate m_R^+<=C R^(-Delta) were supplied, (ER4) would only give d_R<=C R^(2-Delta). In the target interval 1/2<Delta<1 that still has a positive power between one and three halves. The GHS worst-configuration bound is therefore too coarse to pay bounded entropy by itself, even when fed the expected boundary exponent. The interaction integral (ER19) or the actual scalar likelihood must exhibit further cancellation or screening.

The high-dimensional check in BP34 remains consistent: a lower bound d_R>=cR^(d-4), in the range where it applies, is not contradicted by the new upper bound O(R^(d-1)m_(R-1)^+). No dimension-independent bounded-entropy conclusion has been asserted.

Two tempting substitutions are specifically unavailable:

* Critical decay of G(x-y) alone only gives (ER23), too large for these shells. It does not estimate the integrated response after both sources have become substantial.
* A homogeneous positive-field screening theorem cannot be applied to mu_(s,t), because the intermediate annulus has zero bulk field. Adding such a field reduces the interaction by GHS; that gives the opposite inequality to a free upper bound unless the interpolation cost is also paid.

The useful new facts are the actual strict sub-surface entropy estimate, the cancellation of the individual hard-event costs, a positive-field double-response formula with controlled hard endpoints, and the exact finite-annulus FK criterion. They identify geometric screening estimates that would pay the entropy premise without assuming that a mean-zero block law is already comparable to its plus-boundary version.

## Source and scope ledger

* Current `source-growth.md`, SG27--SG28, and `boundary-pressure.md`: field conventions, original state, d_R, plus-box pressure bound, GHS and nearest-neighbor Markov inputs.
* Current `pressure-entropy-criterion.md`: the consequence of bounded d_R for pressure-normalized nondegeneracy and the two-scalar pure-power criterion. Its additional hypotheses are not promoted to established facts here.
* Aizenman--Duminil-Copin--Sidoravicius, [arXiv:1311.1937v3](https://arxiv.org/abs/1311.1937v3): critical spontaneous magnetization vanishes for this model. Used only for (ER6).
* The GHS sequential-pinning argument, shell entropy comparison, response integral, binary-pair saturation calculation, and annular Edwards--Sokal ratio are derived explicitly above. No conditional block-sum FKG/GHS theorem or unrelated cluster-entropy result is used.

Only this new note was written. No frozen input or other research unit was modified; no remote commit or independent audit was performed by this branch.
