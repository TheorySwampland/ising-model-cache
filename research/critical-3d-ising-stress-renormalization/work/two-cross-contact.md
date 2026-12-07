# Two crossing pairs pay the contact at a shrinking physical radius

Let $P_{*,x}$ be the cubic conditional score in [scalar-mixing.md](scalar-mixing.md), with conditional contact weight $w_x$, mean $\bar w>0$. The same argument applies to the unadjusted score in [cubic-score.md](cubic-score.md). Both $w_x$ are bounded even functions of a fixed star. Use the kernel $k_b$ and $d_{b,x}$ of that construction. An even radial smooth lattice bump supported on $1/2<|v|/b<1$ can be used, so its difference misses every site of the fixed star for large $b$. Denote $u_R=\chi_R/A_R$, $a=1/R$. Here $A_R^2=R^3\chi_R$. Constants below are uniform in the scales for fixed compact test supports. We take $1\ll b\ll R$.

## Covariance with two even groups

For even lists of spin labels $S,E$, the covariance of their spin products is bounded in absolute value by $C_{|S|,|E|}$ times the sum of the ordinary two-point pairings having at least two distinct pairs between $S$ and $E$. This statement concerns slots and permits coincidences.

Here is a derivation keeping the two crossing pairs in the bound. In a finite free box take two independent replicas $s,s'$, write $u_i=(s_i+s'_i)/2$ and $v_i=(s_i-s'_i)/2$. The covariance is half the expectation of $(s_S-s'_S)(s_E-s'_E)$. In each term of the expansion the disagreement color $v$ receives an odd number of slots from *each* list, and the agreement color $u$ does too. Given the disagreement sites $D$, the two color spins are independent zero-field Ising models on the induced subgraphs with coupling $2\beta$. The probability of $D$ is proportional to $Z(D)Z(D^c)$ and is FKG by the induced-set partition function argument in [reflected-split.md](reflected-split.md).

For each color take the conditional even spin correlation, extended by zero unless all assigned sites are present. These are nonnegative, increasing in the available set by GKS. They vary in opposite directions as functions of $D$, so the mean of their product is bounded by the product of their means. Each mean in turn is bounded by the ordinary single-replica even spin correlation on its list: expand that list in the first-replica product $s_i=u_i+v_i$. All terms have nonnegative expectation by the two conditional zero-field ferromagnets, and the term of the selected single color is among them. Apply the usual Ising pairing upper bound to the ordinary moment for each color separately. In each color an odd number of local slots forces at least one pair to an external slot. This proves the assertion, including coincidences, and passes to the infinite free state. Coefficients and signed test functions may be bounded in absolute value after this operation.

Two consequences will be used. Uniformly for $i,j$ in any fixed macroscopic compact, with no upper bound on their microscopic separation other than the compact,
$$
 |\langle (\sigma_i\sigma_j-G(i,j))\prod_{k=1}^n X_a(f_k)\rangle|
 \le C_{n,f} u_R^2 .                                                  \tag{1}
$$
Indeed each local slot must pair with a distinct external slot and an external sum costs $O(u_R)$, by the fixed-factor susceptibility bound. Every other external pair costs $O(1)$. This also follows by switching the component of $i$ before pairing the remaining sources.

Next let $F_j=X_a(f_j)$. Expand $w_x$ in its even Walsh monomials and apply the two-cross bound to $\operatorname{Cov}(w_x,d_{b,x}\prod_{j\in I}F_j)$. If the displaced slot of $d_b$ pairs back to the star, this edge costs at most $C\chi_{Cb}/b^4$ by the sup bound on $k_b$; another crossing costs $C u_R$. If the displaced slot pairs with an external smooth magnetic leg, it costs $C u_R/b$ by $\|k_b\|_1\le C/b$, and two distinct star-to-magnetic crossings cost $C u_R^2$. The other pairings are uniformly bounded. Consequently
$$
 |\operatorname{Cov}(w_x,d_{b,x}\prod_{j\in I}F_j)|
 \le C\big(b^{-4}\chi_{Cb} u_R+b^{-1}u_R^3\big).                    \tag{2}
$$
Odd total parity gives zero. These estimates hold when the test supports overlap the insertion.

## Uniform contact at magnetic normalization

For $L_x=P_{*,x}d_{b,x}/\bar w$, expand each magnetic insertion at $x$ and use the exact one-site identity as in [cubic-score.md](cubic-score.md). The terms from replacing one-site omissions and higher collisions have at least two factors $1/A_R$ at each $x$. Since $|d_{b,x}|\le C/b$, the integrated error is at most $C R/(b\chi_R)$. In the main term (2) is multiplied, after summation, by $O(R/u_R)$. The infrared input $\chi_{Cb}\le C b^2$ and $R u_R^2=\chi_R/R^2\le C$ give
$$
 R\sum_x h(ax)\langle L_x\prod_i F_i\rangle
 =\sum_i\Big\langle X_a(\partial_\nu(h f_i))\prod_{j\ne i} F_j\Big\rangle
 +O\!\left(\frac{R}{b^2}+\frac1b+\frac{R}{b\chi_R}
                       +\frac{b^2}{R^2}+R^{-2}\right).                \tag{3}
$$
The last two terms are ordinary deterministic centered-difference and symmetric mollification errors. In particular $b=\lfloor R^{3/4}\rfloor$ gives $O(R^{-1/2})$ on every cutoff, using the baseline critical $\chi_R\gtrsim R^{4/3}$. More importantly, on **every** sequence with $\chi_R/R^2\to0$, choosing $b=\lfloor\sqrt{\chi_R}\rfloor$ pays the contact for every fixed magnetic order with the same physical radius $O(b/R)\to0$. The error in (3) then goes to zero since $R/\chi_R\to0$. This last choice simultaneously bounds the actual mixed stress insertion in [local-insertion.md](local-insertion.md).
