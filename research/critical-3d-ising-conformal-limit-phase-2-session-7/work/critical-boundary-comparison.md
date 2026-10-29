# FK record comparison, a two-sided critical shift, and volume-free moment transfer

Date: 2026-10-28 (America/Los_Angeles). Status: author exploration with complete derivations below, using the stated amplitude cluster theorem and the earlier pair-response theorem. Not independently reviewed; no novelty or formal-certification claim. The complete original three-dimensional conformal-limit proposition remains open.

## 1. Results

**Fourth-batch continuation.** [quartic-boundary-capture.md](quartic-boundary-capture.md) now proves a free-box variance/moment capture estimate uniform along the homogeneous critical quartic family, by passing the inherited reflected Ising estimate through Griffiths–Simon blocks. [homogeneous-hardening-window.md](homogeneous-hardening-window.md) combines it with BC38a–BC42 to obtain the actual infinite-volume window \(g(a)\gg a^{-2}\), all variance-normalized Schwartz moments, and matching possible field laws. The thermal and Hilbert couplings are developed separately in [thermal-modulus.md](thermal-modulus.md). The boundary limitation recorded in Section 7 below describes the preceding batch.

Let \(G=(V,E)\) be a finite simple graph of maximum degree \(D\), with pair couplings \(0\le J_e\le B\). Choose any subset \(W\subseteq V\) of soft sites. At \(x\in W\), use the one-site law proportional to \(e^{-g(\phi_x^2-1)^2}d\phi_x\); at \(x\notin W\), use \(\phi_x\in\{-1,1\}\) with equal weights. Couple them with positive log interaction \(\sum_{\{x,y\}\in E}J_{xy}\phi_x\phi_y\), zero field, and free graph boundary conditions. All unoriented edges are counted once. The choice \(W=V\) is the original soft family; a proper \(W\) describes a finite softened region inside a hard-spin system.

There are constants \(g_0,C<\infty\), depending only on \(D,B\), for which the following statements hold. None of them depends on \(|V|\), \(|W|\), or the locations of the observed vertices.

**Theorem BC1 — FK sandwich.** Write \(\mathsf P_{g,J,W}\) for the edge marginal of the amplitude/Edwards–Sokal representation derived in Section 3. Define ordinary Ising couplings

\[
 J_e^-=
 \begin{cases}e^{-C/g}J_e,&e\cap W\ne\varnothing,\\J_e,&e\cap W=\varnothing,\end{cases}
 \qquad
 J_e^+=
 \begin{cases}e^{C/g}J_e,&e\cap W\ne\varnothing,\\J_e,&e\cap W=\varnothing.\end{cases}
 \tag{BC1}
\]

For \(g\ge g_0\), the free FK-Ising measures satisfy stochastic ordering

\[
 \boxed{\mathsf P_{I,J^-}\preceq
        \mathsf P_{g,J,W}\preceq\mathsf P_{I,J^+}.}
 \tag{BC2}
\]

The proof controls every conditional edge record, including unlikely records. It does not require an attractiveness theorem for the middle edge measure.

**Theorem BC2 — physical monomials.** For every fixed integer \(p\ge1\), there are \(g_p,C_p<\infty\), depending only on \(D,B,p\), such that for every multi-index \(m=(m_x)\) with \(m_x\in\mathbb N_0\) and \(\sum_xm_x=p\),

\[
 \boxed{\displaystyle
 e^{-C_p/g}\left\langle\prod_x\sigma_x^{m_x}\right\rangle_{I,J^-}
 \le\left\langle\prod_x\phi_x^{m_x}\right\rangle_{g,J,W}
 \le e^{C_p/g}\left\langle\prod_x\sigma_x^{m_x}\right\rangle_{I,J^+},
 \qquad g\ge\max(g_0,g_p).}
 \tag{BC3}
\]

Repeated sites are allowed. For odd \(p\), all three quantities vanish by symmetry. The constants in the two coupling shifts BC1 are fixed independently of \(p\); only the radial prefactor and its threshold in BC3 depend on the moment order. The corresponding sign monomials obey BC3 without its exponential prefactors.

**Critical consequence.** For the homogeneous model on \(\mathbb Z^3\), let \(\beta_I=\beta_c^{\rm Ising}\). There are finite \(C_*,g_*\), depending only on this fixed lattice and coupling convention, such that

\[
 \boxed{\beta_Ie^{-C_*/g}\le\beta_c(g)
                   \le\beta_Ie^{C_*/g}\qquad(g\ge g_*).}
 \tag{BC4}
\]

In particular, \(|\beta_c(g)-\beta_I|=O(g^{-1})\). This improves the previous absolute \(O(\log g/g)\) bound. It determines neither the sign nor a limiting coefficient of the shift.

**Observable consequence.** On finite free graphs, positive block observables at the two models' critical couplings have the same asymptotic moments after a common Ising variance normalization whenever

\[
 \chi_{0}/g\longrightarrow0,
 \tag{BC5}
\]

where \(\chi_0\) is the reference finite-graph Ising maximum susceptibility row sum. There is no additional \(|V|/g^2\) hypothesis. On free cubic boxes of radius \(R\), the already used infrared bound gives the sufficient moving-critical window \(R^2/g\to0\), with no logarithmic factor. Section 6 states the assumptions and proves this consequence.

## 2. Radial estimates uniform over polynomial prefactors and signed couplings

This section extends the amplitude construction of [local-effective-action.md](local-effective-action.md) to the exact radial measures encountered after conditioning on FK edge records. It is a small-amplitude expansion, not an expansion of a critical sign model.

### 2.1 Radial model and the uniform moment-ratio lemma

For the same graph and subset \(W\), fix \(r_x=1\) outside \(W\), and integrate \(r_x>0\) inside \(W\). Let

\[
 d\mathcal R_{g,k,j}(r)\propto
 \prod_{x\in W}r_x^{k_x}e^{-g(r_x^2-1)^2}dr_x\,
 \exp\left\{\sum_{e=xy\in E}j_e r_xr_y\right\},
 \quad |j_e|\le B,
 \quad 0\le k_x\le K,
 \tag{BC6}
\]

where \(k_x\) are integers and \(K\) is fixed. Negative \(j_e\) are explicitly allowed. Write

\[
 b_x=\sum_{y:\,xy\in E}j_{xy},\qquad |b_x|\le DB.
 \tag{BC7}
\]

The coefficients of edges to hard sites contribute to \(b_x\); there are no fluctuating amplitudes on those hard sites.

**Lemma BC-R.** Fix \(D,B,K,p\). For sufficiently large \(g\), uniformly over the graph, \(W\), \(k,j\), and every multi-index \(m\) with \(\sum_xm_x\le p\),

\[
\begin{aligned}
 \log\mathbb E_{\mathcal R_{g,k,j}}\prod_x r_x^{m_x}
 =\frac1{16g}\sum_{x\in W}
    \big[2m_x(k_x+b_x)+m_x^2-4m_x\big]
       +O_{D,B,K,p}(g^{-2}).
\end{aligned}
 \tag{BC8}
\]

The error is independent of the volume and separation of the at most \(p\) altered sites. In particular,

\[
 e^{-C_p/g}\le
 \mathbb E_{\mathcal R_{g,k,j}}\prod_x r_x^{m_x}
 \le e^{C_p/g}.
 \tag{BC9}
\]

The threshold and constants are finite functions of the displayed parameters. They can be specified using the one-dimensional moment bounds and cluster criterion below; no numerical value or optimization is claimed.

### 2.2 One-site estimates

Put \(u=r-1>-1\), \(V(u)=u^2(u+2)^2\), and

\[
 z_{g,k}(b)=\int_{-1}^\infty(1+u)^k e^{-gV(u)+bu}\,du,
 \qquad |b|\le DB,
 \qquad 0\le k\le K+p.
 \tag{BC10}
\]

All these are positive real integrals. The estimates use \(V(u)\ge u^2\), and \(V(u)\le9u^2\) on \([0,1]\). The interval \([0,g^{-1/2}]\) supplies
\(z_{g,k}(b)\ge g^{-1/2}e^{-(9+DB)}\) for \(g\ge1\), uniformly in \(k\). For every fixed \(a\ge0\) and integer \(n\ge0\), a polynomial bound on \((1+u)^k\), completion of the square, and a change of variable \(u=g^{-1/2}v\) give

\[
 \mathbb E_{g,k,b}[|u|^n e^{a u^2}]
 \le M_n g^{-n/2}
 \tag{BC11}
\]

when \(g\) exceeds a threshold depending on \(D,B,K+p,a\). The constants are uniform because \(k\) ranges over a fixed finite set. For instance, use
\((1+u)^k\le(1+|u|)^{K+p}\),
\(|b||u|\le gu^2/4+(DB)^2/g\), and \(a\le g/4\); the resulting finitely many Gaussian polynomial integrals specify \(M_n\).

The signed first moment is \(O(g^{-1})\), not merely \(O(g^{-1/2})\). Integration of the derivative of
\((1+u)^{k+1}e^{-gV(u)+bu}\) has zero boundary terms at both endpoints and gives

\[
 8g\mathbb Eu+20g\mathbb Eu^2+16g\mathbb Eu^3+4g\mathbb Eu^4
   =k+1+b(1+\mathbb Eu).
 \tag{BC12}
\]

BC11 therefore implies \(|\mathbb Eu|\le L/g\), uniformly in the same parameters. The factor \((1+u)^{k+1}\) avoids any boundary or inverse-radius term, including when \(k=0\).

The uniform one-site Laplace expansion is

\[
\begin{aligned}
 \log z_{g,k}(b)
 ={}&-\tfrac12\log g+\log(\sqrt\pi/2)\\
 &+\frac{b^2+(2k-3)b+k^2-4k+3}{16g}
       +O_{D,B,K+p}(g^{-2}).
\end{aligned}
 \tag{BC13}
\]

To obtain the coefficient, set \(t=g^{-1/2}\), \(u=tv\). On \(|u|\le1/2\), expand
\((1+tv)^k\exp[t(bv-4v^3)-t^2v^4]\) through degree three in \(t\), against \(e^{-4v^2}dv\). Odd terms integrate to zero on the symmetric interval. The degree-two coefficient is

\[
 \frac{k(k-1)+2kb+b^2-3(k+b)+3}{16}
 =\frac{b^2+(2k-3)b+k^2-4k+3}{16}.
\]

The integrated fourth-order remainder is bounded uniformly: the derivatives are bounded by a fixed polynomial in \(|v|\) times a Gaussian because \(k\le K+p\) and \(|tv|\le1/2\). Outside this interval BC11's Gaussian domination, with the polynomial prefactor retained, bounds the tails exponentially in \(g\). This is the same explicit remainder mechanism as LE11–LE12; it applies uniformly to the finitely many additional prefactors used here.

### 2.3 The cluster correction and local changes of \(k\)

Expanding \(r_x=1+u_x\) in BC6 gives a constant, the one-site tilts BC7, and residual pair interactions \(j_{xy}u_xu_y\) only on edges with both endpoints in \(W\). Factor the one-site measures of BC10. For an active edge set define
\(f_{xy}=e^{j_{xy}u_xu_y}-1\), and group connected edge sets into hard-core amplitude polymers as in LE14–LE15.

For a connected set \(F\) of \(\ell\) active edges,

\[
 \left|\prod_{xy\in F}f_{xy}\right|
 \le B^\ell\prod_{x\in V(F)}|u_x|^{d_F(x)}
        \exp\left\{\frac{BD}{2}\sum_{x\in V(F)}u_x^2\right\}.
 \tag{BC14}
\]

BC11 bounds its product expectation by \((M/g)^\ell\), with \(M\) depending only on the fixed parameters. A single edge improves to \(M'/g^2\): expand its exponential to first order, use independence and BC12 for the term \(j_{xy}\mathbb Eu_x\mathbb Eu_y\), and bound the second-order remainder using BC11.

The number of connected \(\ell\)-edge sets through a specified vertex is at most \(D^{2\ell}\), by a doubled-edge Euler tour, and their vertex support has size at most \(\ell+1\). Consequently, for each fixed \(a>0\),

\[
 \sup_x\sum_{Q\ni x}e^{a|Q|}|\zeta_Q|
 \le \frac{D e^{2a}M'}{g^2}
   +e^a\sum_{\ell\ge2}
           \left(\frac{D^2Me^a}{g}\right)^\ell
 =O(g^{-2}).
 \tag{BC15}
\]

Choose \(g\) large enough that the geometric ratio is below \(1/2\) and the rooted sum with one extra exponential weight is at most one. Ueltschi [U, Theorem 1, (3)–(4)] then gives an absolutely convergent logarithm of the amplitude polymer partition function \(\Xi_{k,j}\), and the rooted estimate

\[
 \sum_{\mathcal C:\,x\in\bigcup_{Q\in\mathcal C}Q}
  |c(\mathcal C)|\prod_{Q\in\mathcal C}|\zeta_Q|
 \le Cg^{-2}.
 \tag{BC16}
\]

Negative \(j_e\) do not cause a problem: the estimates are absolute and the cluster theorem allows signed activities. There is no integration over signs at this step.

Multiplication by \(\prod r_x^{m_x}\) replaces \(k\) by \(k+m\) at the set \(A_m=\{x\in W:m_x>0\}\), with \(|A_m|\le p\), without changing \(j\) or \(b\). Any cluster whose support avoids \(A_m\) is identical in the two expansions. Applying BC16 separately before and after the change yields

\[
 |\log\Xi_{k+m,j}-\log\Xi_{k,j}|
 \le 2|A_m|C g^{-2}.
 \tag{BC17}
\]

The exact partition-function ratio for the moment is therefore the product of the changed one-site normalizer ratios, times \(\Xi_{k+m,j}/\Xi_{k,j}\). Subtracting BC13 at \(k_x+m_x\) and \(k_x\) proves BC8. This proof supplies the volume-independent moment error directly; it does not obtain it by subtracting two extensive free-energy error bounds.

## 3. Conditioning on the exact FK record

### 3.1 Algebraic representation

Write \(\phi_x=r_xs_x\), with \(r_x>0\), \(s_x\in\{-1,1\}\), and \(r_x=1\) at hard sites. For \(z=J_{xy}r_xr_y\ge0\),

\[
 e^{z s_xs_y}
 =e^{-z}\left[1+(e^{2z}-1)\mathbf1_{\{s_x=s_y\}}\right].
 \tag{BC18}
\]

Expand the product over edges and denote its selected edges by \(\omega_e=1\). Summing the signs gives \(2^{k(\omega)}\), where \(k(\omega)\) is the number of connected components of the spanning graph \((V,\omega)\), isolated vertices included. Thus the joint amplitude/edge weight is

\[
 2^{k(\omega)}
 \prod_{x\in W}e^{-g(r_x^2-1)^2}dr_x
 \prod_{e:\omega_e=0}e^{-J_e r_xr_y}
 \prod_{e:\omega_e=1}2\sinh(J_e r_xr_y).
 \tag{BC19}
\]

Given \(r,\omega\), cluster signs are independent symmetric signs. In fact this last conditional law is independent of \(r\). Formula BC18 derives the required Edwards–Sokal representation directly; [ES] is the original representation reference.

### 3.2 Every edge record is a mixture covered by Lemma BC-R

For an open edge use the positive integral identity

\[
 2\sinh(J_e r_xr_y)
 =J_e r_xr_y\int_{-1}^{1}e^{J_e t_e r_xr_y}\,dt_e.
 \tag{BC20}
\]

After conditioning on any \(\omega\), introduce \(t_e\in[-1,1]\) on open edges. Conditional on these auxiliary variables, the radial law is exactly BC6, with

\[
 k_x=\#\{e\ni x:\omega_e=1\}\le D,
 \quad
 j_e=\begin{cases}-J_e,&\omega_e=0,\\J_e t_e,&\omega_e=1.\end{cases}
 \tag{BC21}
\]

The factors \(J_e\) from BC20 do not depend on \(r\). The posterior distribution of \(t\) need not be a product or be uniform. What matters is that it is a positive mixture of radial laws satisfying the same uniform bounds. Thus BC9 gives, for all \(\omega\),

\[
 e^{-C_p/g}\le
 \mathbb E\left[\prod_xr_x^{m_x}\mid\omega\right]
 \le e^{C_p/g}.
 \tag{BC22}
\]

Zero couplings can be omitted from the graph; they force their edges closed. This removes the apparent degeneracy of BC20 at \(J_e=0\). The conclusions include them by this convention or continuity.

### 3.3 Conditional edge odds

Fix an edge \(e=xy\) with \(J_e>0\), and fix all other edge variables, denoted \(\omega_{\setminus e}\). Set

\[
 q_e(\omega_{\setminus e})=
 \begin{cases}1,&x\leftrightarrow y\text{ in }\omega_{\setminus e},\\
               2,&x\not\leftrightarrow y\text{ in }\omega_{\setminus e}.
 \end{cases}
\]

The exact conditional open-to-closed odds in the soft edge marginal are

\[
 \frac{\mathsf P_{g,J,W}(\omega_e=1\mid\omega_{\setminus e})}
      {\mathsf P_{g,J,W}(\omega_e=0\mid\omega_{\setminus e})}
 =\frac{R_e}{q_e},
 \qquad
 R_e=\mathbb E_{\omega_{\setminus e},\,e=0}
             [e^{2J_e r_xr_y}-1].
 \tag{BC23}
\]

The factor \(q_e\) accounts exactly for the change in component count; no independence between the amplitudes and the outside record is assumed.

Represent the other open-edge factors by BC20, but retain the selected edge as \(e^{a r_xr_y}\) with \(-J_e\le a\le J_e\). Let \(Z(a)\) be the corresponding radial integral, including integration over all other \(t\)'s. Constants independent of \(a\) cancel. Then

\[
 1+R_e=\frac{Z(J_e)}{Z(-J_e)},
 \qquad
 \frac{d}{da}\log Z(a)=\mathbb E_a[r_xr_y].
 \tag{BC24}
\]

Every law on the right is a positive mixture of BC6: the selected edge has a signed coupling \(a\), and it contributes no polynomial factor to \(k\). Therefore Lemma BC-R with \(p=2\) gives

\[
 e^{-C/g}\le\mathbb E_a[r_xr_y]\le e^{C/g}
 \tag{BC25}
\]

uniformly in \(a\), the outside record, and volume. If both endpoints are hard, the expectation equals one exactly. Define the record-dependent effective edge coupling

\[
 \Theta_e=\tfrac12\log(1+R_e).
\]

Integrating BC24 proves

\[
 J_e^-\le\Theta_e\le J_e^+,
 \tag{BC26}
\]

with BC1. In particular, the conditional edge probability equals

\[
 \frac{e^{2\Theta_e}-1}{q_e+e^{2\Theta_e}-1}.
 \tag{BC27}
\]

This controls the full odds through a partition-function interpolation. An estimate only of a typical radius, or of a few unconditional amplitude moments, would not establish BC26 at every outside record.

## 4. Coupling the edge measures and recovering physical moments

### 4.1 Ordered heatbath construction

For an ordinary FK-Ising measure with couplings \(L_e\), its conditional probability of opening \(e\) is

\[
 p_{I,L,e}(\omega_{\setminus e})
 =\frac{e^{2L_e}-1}{q_e(\omega_{\setminus e})+e^{2L_e}-1}.
 \tag{BC28}
\]

This is increasing in \(L_e\) and in the outside edge record: adding outside edges can change \(q_e\) only from two to one. BC26 gives the pointwise bounds

\[
 p_{I,J^-,e}(\omega_{\setminus e})
 \le p_{g,J,W,e}(\omega_{\setminus e})
 \le p_{I,J^+,e}(\omega_{\setminus e}).
 \tag{BC29}
\]

Couple single-edge heatbath chains using the same updated edge and the same uniform random number. If the lower Ising record is below the soft record, its update probability is no larger: first use monotonicity of the lower Ising kernel to replace its outside record by the soft outside record, then BC29. The corresponding argument couples the soft record below the upper Ising record. Start all records closed. On a finite graph with positive retained couplings every conditional probability is strictly between zero and one, so each heatbath chain has its unique stationary edge law. Passing to stationarity preserves both orders, proving BC2.

Only the two comparison Ising kernels need to be attractive. The argument does not infer attractiveness of the middle edge law from BC29.

### 4.2 Source parity and monomials, including repeated sites

For a multi-index \(m\), let \(A=\{x:m_x\text{ is odd}\}\). Define \(\mathcal E_A\) as the event that every FK component contains an even number of vertices of \(A\). Conditional independent cluster signs give

\[
 \mathbb E\left[\prod_x s_x^{m_x}\mid r,\omega\right]
 =\mathbf1_{\mathcal E_A}(\omega).
 \tag{BC30}
\]

The event \(\mathcal E_A\) is increasing. Once every component contains an even number of marked vertices, merging any two components preserves that property. If \(|A|\) is odd the event is empty. If \(A=\varnothing\), it is the whole edge space. Thus repeated powers are handled without treating coincident sources as distinct vertices.

Stochastic ordering BC2 immediately sandwiches sign monomials between the corresponding Ising monomials. For the physical variables,

\[
 \left\langle\prod_x\phi_x^{m_x}\right\rangle_{g,J,W}
 =\mathbb E_{\mathsf P_{g,J,W}}
   \left[\mathbf1_{\mathcal E_A}\,
      \mathbb E\left[\prod_xr_x^{m_x}\mid\omega\right]\right].
 \tag{BC31}
\]

Insert BC22 and then BC2. This proves BC3. In particular, all terms in these comparisons are nonnegative, and the two-point comparison is

\[
 e^{-C_2/g}G_{I,J^-}(x,y)
 \le G_{g,J,W}(x,y)
 \le e^{C_2/g}G_{I,J^+}(x,y).
 \tag{BC32}
\]

Increasing \(C\) in BC1 if necessary makes \(C\ge C_2\). Constants for higher moment orders still need not agree with \(C\).

## 5. Infinite-volume free states and the critical parameter

### 5.1 Passing the inequalities to free limits

For homogeneous soft sites \(W=V\) and \(J_e=\beta\), the finite-volume bounds BC3 and BC32 are uniform over increasing free boxes. The standard free-state construction for quartic ferromagnets and Ising, used already in [critical-temperature.md](critical-temperature.md), passes their fixed correlation functions to the limit. Polynomial uniform integrability can also be obtained from BC3 applied to higher even on-site powers, after increasing the order-dependent threshold if needed. Hence

\[
 e^{-C_2/g}G_{I,\beta e^{-C/g}}(x,y)
 \le G_{g,\beta}(x,y)
 \le e^{C_2/g}G_{I,\beta e^{C/g}}(x,y)
 \tag{BC33}
\]

for every \(\beta\le B\), once \(g\) exceeds the uniform thresholds. The analogous fixed-order monomial comparison also passes to the free limits. These are inequalities on the prescribed infinite-volume free correlations, not just on a finite-volume approximation.

Summing the nonnegative two-point functions gives

\[
 e^{-C_2/g}\chi_I(\beta e^{-C/g})
 \le\chi_g(\beta)
 \le e^{C_2/g}\chi_I(\beta e^{C/g}),
 \tag{BC34}
\]

with infinite values permitted. Use the critical susceptibility convention and sharpness framework in [DP, (1.3), Definition 1.1 and the discussion after (1.10)].

### 5.2 Proof of the two-sided \(O(g^{-1})\) critical shift

Set \(B=2\beta_I\), and obtain \(C,g_0\) from BC1–BC3 for this fixed bound. Increase the threshold so that \(e^{C/g}\le2\). If \(\beta<\beta_Ie^{-C/g}\), then the right side of BC34 is finite, so \(\beta<\beta_c(g)\). Taking the supremum proves the lower bound in BC4.

At \(\beta=\beta_Ie^{C/g}\le B\), the left side of BC34 is infinite because \(\chi_I(\beta_I)=\infty\). This proves the upper bound in BC4. The conclusion uses one fixed constant \(C\), valid on the entire interval \([0,2\beta_I]\), rather than a constant selected after \(\beta\) has moved.

For example, after further increasing the threshold so that \(C/g\le1\), BC4 gives

\[
 |\beta_c(g)-\beta_I|\le e\beta_I C/g.
 \tag{BC35}
\]

The earlier explicit lower bound CQ3 in [critical-shift-quantitative.md](critical-shift-quantitative.md) remains available and can have a preferable explicit constant. The present improvement is the matching upper rate and the complete FK/monomial comparison.

### 5.3 Why this does not contradict the all-order Wells obstruction

CQ38–CQ44 of the earlier note show that a Bernoulli lower Wells comparison with squared amplitude \(1-C/g\), for fixed \(C\), eventually fails at odd moment orders of size \(g\). No such single-site Wells comparison is made here.

The new comparison uses a bounded-degree pair graph. Conditioning on its FK record creates polynomial powers \(k_x\le D\), and the moment of any fixed order changes them by at most that fixed order. Those are the bounded sets controlled in Lemma BC-R. The coupling comparison constant is fixed using only the pair moment \(p=2\). The physical monomial constant \(C_p\) may grow with \(p\); there is no simultaneous single-site inequality at unbounded moment order with one fixed amplitude. This distinction permits BC4 while retaining the earlier negative result in full.

## 6. Positive block observables without an extensive remainder cost

### 6.1 Finite-graph statement

Consider a sequence of finite free subgraphs of \(\mathbb Z^3\), or more generally graphs of a fixed maximum degree. Let the reference Ising coupling be \(\beta_0\), in a fixed bounded interval, and let

\[
 \chi_{0,n}=\max_x\sum_yG_{I,\beta_0,n}(x,y).
\]

Let \(w_n\ge0\) be nonzero weights, and put

\[
 v_n=w_n^TG_{I,\beta_0,n}w_n,
 \qquad X_n=\frac{\sum_xw_{n,x}\sigma_x}{\sqrt{v_n}},
 \qquad Y_n=\frac{\sum_xw_{n,x}\phi_x}{\sqrt{v_n}}.
 \tag{BC36}
\]

The soft model is homogeneous at coupling \(\beta_n\), with hardening parameter \(g_n\). Assume that \(\beta_n\) stays in a fixed bounded interval and

\[
 g_n\to\infty,
 \qquad (|\beta_n-\beta_0|+g_n^{-1})\chi_{0,n}\to0.
 \tag{BC37}
\]

**Corollary BC-M.** For every fixed integer \(k\ge0\),

\[
 \mathbb EY_n^k-\mathbb EX_n^k\to0.
 \tag{BC38}
\]

The sequences have identical possible subsequential laws. Their variances approach the same value one, and their variance-normalized fourth defects differ by \(o(1)\). No \(|V_n|/g_n^2\) condition is required.

More quantitatively, for every fixed even order \(k\), once the smallness parameter in the proof below is at most \(1/2\),

\[
 \left|\mathbb E Y_n^k-\mathbb E X_n^k\right|
 \le C_k\left[(|\beta_n-\beta_0|+g_n^{-1})\chi_{0,n}
                         +g_n^{-1}\right].
 \tag{BC38a}
\]

At the respective critical couplings this is \(O_k(\chi_{0,n}/g_n)\); the same rate applies to the fourth-defect difference once the variance error is small.

### 6.2 Pair-response input and proof

Put \(\beta_n^\pm=\beta_ne^{\pm C/g_n}\), using the fixed \(C\) supplied for the bounded coupling interval. Their pair matrices differ from the reference matrix by row norm

\[
 \delta_n^\pm\le D|\beta_n^\pm-\beta_0|
       \le C'(|\beta_n-\beta_0|+g_n^{-1}).
 \tag{BC39}
\]

To use coefficient positivity, enlarge the temperature interval if necessary so that it contains the reference temperature:

\[
 \underline\beta_n=\min(\beta_0,\beta_n^-),\qquad
 \overline\beta_n=\max(\beta_0,\beta_n^+),\qquad
 \epsilon_n=D\max\{\beta_0-\underline\beta_n,
                         \overline\beta_n-\beta_0\}\chi_{0,n}.
 \tag{BC40a}
\]

Then \(\epsilon_n\le C'(|\beta_n-\beta_0|+g_n^{-1})\chi_{0,n}\to0\).
Theorem 1 of [localized-response.md](localized-response.md), LR3–LR12, applies to both ordinary ferromagnetic endpoint pair models. Write \(M_0(t)\), \(M_-(t)\), and \(M_+(t)\) for the generating functions of the same normalized linear spin function at \(\beta_0,\underline\beta_n,\overline\beta_n\), respectively. At the single source \(h=w_n/\sqrt{v_n}\), LR4 and reference GHS imply, when \(\epsilon_n\le1/2\),

\[
 M_0(1)\le e^{1/2},\qquad
 |\log M_\pm(1)-\log M_0(1)|
 \le\frac{\epsilon_n}{2(1-\epsilon_n)^2}\le2\epsilon_n.
 \tag{BC40}
\]

In particular \(0\le M_+(1)-M_0(1)\le2e^{3/2}\epsilon_n\), and \(0\le M_0(1)-M_-(1)\le2e^{1/2}\epsilon_n\). By GKS, every coefficient of the power series of these two differences is nonnegative: expanding a power of the positive block uses nonnegative coefficients multiplying spin monomials whose expectations increase with the pair couplings. Each coefficient is therefore bounded by the value of its entire series at one. For every even \(k\),

\[
 0\le\mathbb E_{I,\overline\beta_n}X_n^k-
             \mathbb E_{I,\beta_0}X_n^k
       \le2k!e^{3/2}\epsilon_n,
 \qquad
 0\le\mathbb E_{I,\beta_0}X_n^k-
             \mathbb E_{I,\underline\beta_n}X_n^k
       \le2k!e^{1/2}\epsilon_n.
 \tag{BC40b}
\]

This bounds the moments at the original comparison temperatures \(\beta_n^\pm\) as well, since they lie in the enlarged interval. It is a direct coefficient comparison, not differentiation of a real generating-function error. Also \(\mathbb E_{I,\beta_0}X_n^k\le k!e^{1/2}\) by positivity of its coefficients.

Expand an even block power \((\sum_xw_{n,x}\phi_x)^{2p}\). Its coefficients are nonnegative. Apply BC3 separately to each monomial, including coincident sites; its constants are independent of the locations and number of terms. Summation yields

\[
 e^{-C_{2p}/g_n}\mathbb E_{I,\beta_n^-}X_n^{2p}
 \le\mathbb E Y_n^{2p}
 \le e^{C_{2p}/g_n}\mathbb E_{I,\beta_n^+}X_n^{2p}.
 \tag{BC41}
\]

The endpoint moment bounds are uniform in \(n\), for each fixed order. Combining BC41 and BC40b, and using \(e^{C_k/g_n}-1\le C'_k/g_n\) for sufficiently large \(g_n\), proves BC38a and hence BC38. Odd moments vanish. This argument never replaces the complete sign action by a truncation, so it incurs no extensive remainder error.

Second moments imply tightness of both scalar sequences. Bounds at higher even orders give uniform integrability of every fixed power. Every subsequential Ising limit has an exponential moment bound inherited from the sub-Gaussian generating functions, hence is determined by its moments. Applying BC38 along any subsequence where both marginal laws converge shows that the two limits have identical moments and therefore the same law. This proves the subsequential-law statement without assuming a uniform exponential-moment estimate for the physical soft sequence from the order-dependent constants \(C_p\). Finally, BC38a at orders two and four, with the reference variance equal to one, gives the stated fourth-defect rate by elementary division once \(\mathbb E Y_n^2\ge1/2\).

Finite lists of nonnegative profiles can be treated by applying the scalar statement to their positive linear combinations under a common normalization with bounded reference envelope variance. Polynomial interpolation on a positive grid recovers mixed moments. Signed profiles can then be split into positive and negative parts. This extension uses the stated envelope bound; it does not apply GHS at mixed-sign fields.

### 6.3 Respective critical couplings and localized hybrid models

For \(\beta_0=\beta_I\) and \(\beta_n=\beta_c(g_n)\), BC35 turns BC37 into the single condition BC5. On free cubic boxes \(\Lambda_R\), the infrared estimate already recorded in LR19 gives \(\chi_0\le C(R+1)^2\). Thus

\[
 \boxed{R_n^2/g_n\to0}
 \tag{BC42}
\]

is sufficient for all the normalized moment and fourth-defect conclusions at the respective critical couplings. It replaces the preceding moving-critical window \(R_n^2\log g_n/g_n\to0\).

The FK sandwich itself also applies when only \(W\) is softened. Then BC1 alters couplings only on edges meeting \(W\); it does not introduce a perturbation throughout the ambient volume. Any sharper localized pair-response theorem can be applied to this perturbation before the positive monomial summation BC41. In particular, a susceptibility bound for the finite perturbed region, rather than the whole ambient graph, can be used when such a theorem is supplied. The local response theorem in the companion [spatial-response.md](spatial-response.md) is the intended interface. The proof of BC1–BC3 already includes the required hard exterior and does not add a remainder proportional to \(|V|\) or \(|W|\).

## 7. Boundary and scaling limitations

The new estimates are uniform over FK records and over free finite graph boundaries. The subset formulation also allows an unsoftened hard-spin exterior. It does not assert a theorem for arbitrary imposed real spin boundary values of unbounded amplitude; such values would create unbounded radial linear tilts and are outside BC7.

For the homogeneous infinite-volume critical soft law, BC33 compares it with Ising states whose temperatures lie on the two sides of \(\beta_I\) within \(O(g^{-1})\). The upper comparison state may be ordered. Consequently BC33 does not compare critical correlation asymptotics at arbitrarily large distances, and the finite-graph criterion \(\chi_0/g\to0\) cannot be evaluated with the infinite critical susceptibility, which is infinite.

The improved box window and local hybrid interface do not exchange the thermodynamic and infrared limits. A proof that a sufficiently large free box reproduces the original infinite-volume critical observables on the desired interior scale remains a separate boundary problem. No uniform nonzero fourth-defect lower bound, anomalous exponent, fixed pure-power amplitude, full field law, or conformal covariance is obtained here.

The productive next issue is now sharply narrower: use the record-wise FK sandwich or a localized thermal response to control growing observation scales while the boundary recedes. There is no need to continue treating the absolute critical-temperature rate or an extensive amplitude-action remainder as the missing inputs for the finite-graph positive-moment transfer.

## Sources and dependency scope

- **[U]** Daniel Ueltschi, *Cluster expansions and correlation functions*, Moscow Mathematical Journal 4 (2004), 511–522; [primary PDF](https://arxiv.org/pdf/math-ph/0304003), Theorem 1 and equations (3)–(4). This is the external summation theorem used in Lemma BC-R. Its criterion is verified in BC14–BC16. The one-site prefactor extension and local normalizer-ratio argument are supplied above.
- **[ES]** Robert G. Edwards and Alan D. Sokal, *Generalization of the Fortuin–Kasteleyn–Swendsen–Wang representation and Monte Carlo algorithm*, Physical Review D 38 (1988), 2009–2012, [publisher DOI](https://doi.org/10.1103/PhysRevD.38.2009). The representation needed here is derived algebraically in BC18–BC20; the heatbath ordering is proved in Section 4 rather than imported with unstated hypotheses.
- **[DP]** H. Duminil-Copin and R. Panis, *New lower bounds for the (near) critical Ising and phi4 models' two-point functions*, [arXiv:2404.05700v2, primary HTML](https://arxiv.org/html/2404.05700v2). Used for the established free-state framework and critical susceptibility convention, as already documented in the unit's critical-parameter notes. No exponent or universality theorem is imported.
- **Local inputs:** [local-effective-action.md](local-effective-action.md), LE5–LE22, supplies the amplitude-polymer architecture extended in Section 2; [localized-response.md](localized-response.md), Theorem 1, supplies the finite-graph pair-response and susceptibility control in Section 6. The original single-site Wells obstruction remains in [critical-shift-quantitative.md](critical-shift-quantitative.md), CQ38–CQ44. The subset result supports the separate [spatial-response.md](spatial-response.md) localized application.
