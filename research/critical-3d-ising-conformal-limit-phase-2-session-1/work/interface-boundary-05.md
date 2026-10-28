# Quantitative hidden mass, logarithmic point spacing, and escape of the critical influence

Date: 2026-10-28 (America/Los_Angeles). Thirteenth exploration batch, starting from main `0ef13b7c3419f74fa6b3cfbb9fa748ffe1b8fa8f`. The unit `ENTRY.md` was reread in full. This is a forward author derivation, not an independent review or a claim of priority. Only the prescribed nearest-neighbor cubic-lattice model is considered.

## 1. Results and the distinction between hidden and retained scales

Write
\[
Q_m=(m\mathbb Z)^3,\qquad H_m=\mathbb Z^3\setminus Q_m,
\qquad
G_{m,\beta}(x,y)=\langle\sigma_x\sigma_y\rangle^{\rm f}_{H_m,\beta},
\]
and let
\[
\chi_m(\beta)=\sup_{x\in H_m}\sum_{y\in H_m}G_{m,\beta}(x,y).
\tag{HP1}
\]
The temperature in the original problem is always the original lattice's \(\beta_c\). A nearby temperature will be used only to prove a uniform bound on the hidden conditional graph.

There are fixed model constants \(K<\infty\), \(c>0\), and a positive temperature margin \(\varepsilon_m\), such that, after increasing \(K\) once,
\[
E_m=K e^{Km},\qquad \varepsilon_m\ge E_m^{-1},
\]
\[
\boxed{
\sup_{0\le\beta\le\beta_c+\varepsilon_m}\chi_m(\beta)\le E_m,
\qquad
\sup_{\substack{x\in H_m\\0\le\beta\le\beta_c+\varepsilon_m}}
\sum_{|y-x|_\infty\ge r}G_{m,\beta}(x,y)
\le E_m e^{-r/E_m}.
}
\tag{HP2}
\]
These are exponential, rather than polynomial, bounds in the hole spacing. They already give a quantitative replacement for the unrestricted slow diagonal of [normalization-10.md](normalization-10.md) and [interface-boundary-04.md](interface-boundary-04.md): one can take a nested spacing \(m(R)=\Theta(\log R)\) and a physical reconstruction radius \(r(R)/R\to0\). The bounds cover a temperature neighborhood of width at least \(E_m^{-1}\), uniformly over all physical fields and all point records after the arbitrary-field covariance comparison is applied.

The hidden susceptibility cannot remain bounded, or even grow more slowly than a cell volume:
\[
\boxed{
\chi_m(\beta_c)\ge\frac{m^3-1}{6\beta_c}.
}
\tag{HP3}
\]
At each nearest neighbor \(a\) of a deleted point, the hidden second-moment correlation radius is at least \(c m^{3/2}\). This lower bound follows from a periodic critical boundary-load identity and the original real-space infrared bound. It is a statement about the zero-field hidden graph; it is not a lower bound on every pinned-record covariance.

There is a separate consequence for the **actual retained marginal** \(\nu_m\). Let \(c^{(m)}_{pq}\) be its single-coordinate Dobrushin influence coefficient, defined precisely in Section 6. Its row is summable for every fixed \(m\), but
\[
\sum_{q\ne p}c^{(m)}_{pq}\ge1,
\qquad
\sum_{0<|q-p|_\infty\le mL}c^{(m)}_{pq}
\le C\frac{(L+1)^2}{m}.
\tag{HP4}
\]
Consequently there is a fixed \(a_0>0\) such that, for all sufficiently large \(m\),
\[
\boxed{
\sum_{|q-p|_\infty>a_0m^{3/2}}c^{(m)}_{pq}\ge\frac12.
}
\tag{HP5}
\]
Thus every fixed coarse-radius influence core becomes small, while a nonvanishing influence row must remain at a growing coarse distance. This prevents a fixed-range weak-coupling closure on the raw point spins. It does not rule out an increasing-range description or a different collective variable.

## 2. Inputs and their precise use

The starting point is the bounded-distance local-current comparison (PM6) of [normalization-10.md](normalization-10.md), including its finite-box and endpoint scope. That note extracted the local comparison from Aizenman--Grimmett, [*Strict monotonicity for critical points in percolation and ferromagnetic models*](https://www.statslab.cam.ac.uk/~grg1000/papers/jsp63-817.pdf), Section 4, especially (4.4)--(4.7), printed pages 833--834. Here it is applied only at **one fixed bounded separation**, and is then chained along nearest-neighbor bonds. No estimate on the paper's routing radius at growing separation is presumed.

Two further published inputs are used in their original homogeneous or finite-graph scopes.

* Aizenman--Fernández, [*On the critical behavior of the magnetization in high-dimensional Ising models*](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf), Journal of Statistical Physics 44 (1986), Appendix A, Lemma A.1, (A.7) and (A.9), printed page 442. For the homogeneous nearest-neighbor model in dimension three, \(s=d/2=3/2\), so its susceptibility satisfies \(\chi_{\rm hom}(\beta_c-\varepsilon)\le C\varepsilon^{-2}\). This is an inequality, without an assumption that a critical exponent exists.
* Duminil-Copin--Tassion, [*A new proof of the sharpness of the phase transition for Bernoulli percolation and the Ising model*](https://www.ihes.fr/~duminil/publi/sharpness%20perco%20Ising.pdf), Lemma 2.7, PDF pages 19--20 in the January 20, 2018 version. Its edge-boundary correlation inequality has the restricted free correlation as its first factor and \(\tanh(\beta J)\) as the edge weight. The finite-graph backbone argument is local and does not require transitivity. We only weaken that edge weight to \(\beta J\).

The original zero-field real-space bound
\[
G_{\mathbb Z^3,\beta_c}(x,y)\le\frac{C}{1+|x-y|_\infty}
\tag{HP6}
\]
is the inherited infrared-plus-correlation-monotonicity input, also stated in Duminil-Copin's [2017 lecture notes](https://www.ihes.fr/~duminil/publi/2017PIMS.pdf), Theorem 4.8, printed pages 49--50. It is used on subgraphs only through Griffiths comparison with the original homogeneous graph. A Fourier multiplier on the perforated graph is never asserted.

The arbitrary-real-field covariance domination is Ding--Song--Sun in the finite-pair-graph scope already recorded in (PM17) and (QL4). The exact retained conditional odds and local action are (QL9)--(QL17). The whole-strength transfer, actual-score theorem, and source-independent field approximation are adopted from PM, QL, [retained-response-11.md](retained-response-11.md), and [symmetry-11.md](symmetry-11.md). The present work makes their geometric constants quantitative; it does not reprove their probability lemmas.

## 3. Quantifying the finite-box thermal comparison

Let \(F_\Lambda(k)=\langle\sigma_o\rangle^+_{\Lambda,k}\), and let \(I_e=\partial_{k_e}F_\Lambda\), exactly as in (PM5). Keep all active edge couplings in
\[
[\beta_c/4,2\beta_c].
\]
Choose a fixed integer separation \(r_0\), large enough to compare any two successive edges of a nearest-neighbor edge path. Equation (PM6) supplies a single constant \(C_0<\infty\) such that
\[
I_e\le C_0 I_f
\quad\text{when }\operatorname{dist}(e,f)\le r_0.
\tag{HP7}
\]
This constant is independent of \(m\), the box, the observation, and the allowed coupling array. Its stated endpoint version covers the steps near the observation and the plus boundary.

As in (PM7), mark the bonds \(\{z,z+e_1\}\), \(z\in Q_m\). Assign each ordinary active bond to a marked bond within distance \(Cm\), rounding toward the box interior near its boundary. For a box of side at least \(Cm\), one can connect the assigned pair by at most \(Cm+C\) neighboring active edges. Every marked bond receives at most \(Cm^3\) assignments. Chaining (HP7), then summing, gives
\[
\sum_{e\notin\mathcal B_m}I_e
\le C m^3 C_0^{Cm+C}\sum_{e\in\mathcal B_m}I_e
\le K_0e^{K_0m}\sum_{e\in\mathcal B_m}I_e.
\tag{HP8}
\]
This is the quantitative content not supplied by merely writing \(C(a,b,Cm)\) in (PM6). Only fixed-size modifications are chained.

Choose \(\kappa_m=K_0e^{K_0m}\ge1\) dominating the last constant, and put
\[
\varepsilon_m=\frac{\beta_c}{8(\kappa_m+1)},
\qquad \beta_0=\beta_c-\varepsilon_m,
\qquad \beta_+=\beta_c+\varepsilon_m.
\tag{HP9}
\]
Follow the same path as PM:
\[
u(t)=\beta_0+t,\qquad
v(t)=\beta_0-\kappa_m t,\qquad 0\le t\le2\varepsilon_m.
\]
All active couplings remain in the fixed positive band, and (HP8) gives \(dF_\Lambda/dt\le0\). At its endpoint, weaken the marked bonds further and delete all bonds incident to \(Q_m\), using Griffiths monotonicity. This produces the **finite-box** comparison
\[
\boxed{
\langle\sigma_x\rangle^+_{H_m\cap B_N(x),\beta}
\le
\langle\sigma_x\rangle^+_{B_N(x),\beta_0},
\quad 0\le\beta\le\beta_+,
\quad N\ge C m+C.
}
\tag{HP10}
\]
Here \(B_N\) is an ambient cubic box. The left plus boundary fixes only actual exterior hidden spins; all bonds incident to holes, including boundary incidences, have been deleted. The comparison is uniform in the location of the box. This avoids introducing either a new uniform-field current comparison or a comparison of two-point thermal derivatives.

In particular,
\[
\varepsilon_m^{-1}\le C e^{Cm}.
\tag{HP11}
\]
The rest of the upper bound uses (HP10), not a quantitative version of quasitransitive sharpness.

## 4. From a homogeneous susceptibility bound to a hidden tail budget

### 4.1 A finite-susceptibility shell argument

The edge-boundary inequality used below is, for a finite induced set \(S\), \(x\in S\), and \(y\notin S\),
\[
G(x,y)\le
\sum_{\substack{u\in S,v\notin S\\u\sim v}}
\beta G_{S,0}^{\rm f}(x,u)G(v,y).
\tag{HP12}
\]
It holds for the zero-field free finite-volume correlations and, by exhaustion, for the unique zero-field laws used here. In a subgraph, the sum contains only its actual edges. The coefficient \(\beta\) can be replaced by \(\tanh\beta\); the weaker version is sufficient.

Suppose \(G\) has uniformly bounded susceptibility \(\chi\), and the edge couplings are at most \(2\beta_c\). For a fixed center \(x\), sum the boundary coefficients in (HP12) over the induced balls \(S=B_j(x)\cap V\), for \(n\le j\le2n\). Each site contributes to at most six edge incidences and a bounded number of shells. Domain monotonicity therefore gives
\[
\sum_{j=n}^{2n}
\sum_{\substack{u\in B_j(x)\cap V,v\notin B_j(x)\\u\sim v}}
\beta G_{B_j(x)\cap V,0}^{\rm f}(x,u)
\le C\chi.
\tag{HP13}
\]
Taking \(n=\lceil C'(1+\chi)\rceil\) with \(C'\) sufficiently large yields a radius \(j_x\in[n,2n]\) with boundary coefficient at most \(1/2\). The radius may depend on the center; this causes no problem in the iteration. Each application of (HP12) has total nonnegative coefficient at most \(1/2\) and moves the starting point by at most \(2n+1\).

If in addition \(G(u,v)\le C/(1+|u-v|_\infty)\), iterate only
\(\lfloor |x-y|_\infty/[2(2n+1)]\rfloor\) times. Every resulting last point remains at distance at least \(|x-y|_\infty/2\) from \(y\). Apply the real-space bound there. After adjusting constants for short distances,
\[
G(x,y)\le
\frac{C}{1+|x-y|_\infty}
\exp\left[-\frac{c|x-y|_\infty}{1+\chi}\right].
\tag{HP14}
\]
Without the real-space input, the same iteration gives an exponential bound with a constant prefactor. No translation invariance is needed for this shell argument when the susceptibility bound is uniform in the center.

### 4.2 Homogeneous plus-boundary decay

Apply the Aizenman--Fernández bound to \(\beta_0\) in (HP9):
\[
\chi_0:=\chi_{\rm hom}(\beta_0)
\le C\varepsilon_m^{-2}\le C e^{Cm}.
\tag{HP15}
\]
The homogeneous real-space bound is uniform on \([\beta_c/2,\beta_c]\), by (HP6) and Griffiths monotonicity. Thus (HP14) applies to \(G_{\mathbb Z^3,\beta_0}\).

In the finite homogeneous box \(B_N(x)\), a plus exterior is a nonnegative boundary field
\(h_u=\beta_0\#\{v\notin B_N:u\sim v\}\).
Start with zero field and interpolate from \(0\) to \(h\). The zero-field mean is zero, and arbitrary-field covariance domination, or GHS in this nonnegative interpolation, gives
\[
\begin{aligned}
\langle\sigma_x\rangle^+_{B_N,\beta_0}
&\le \sum_{u\in B_N}h_u G_{B_N,\beta_0}^{\rm f}(x,u)\\
&\le C N\exp\left[-\frac{cN}{1+\chi_0}\right].
\end{aligned}
\tag{HP16}
\]
There are \(O(N^2)\) boundary incidences, and the real-space factor in (HP14) contributes \(O(N^{-1})\). All correlations in this estimate are zero-field correlations. A homogeneous infrared bound at a positive field has not been used.

### 4.3 Hidden two-point functions from plus-box magnetization

Let \(x,y\in H_m\), and choose \(N=\lfloor |x-y|_\infty/2\rfloor\). Then \(y\) lies outside \(B_N(x)\). The hidden DLR equations and ferromagnetic comparison imply
\[
\begin{aligned}
G_{m,\beta}(x,y)
&=E\left[\sigma_y E(\sigma_x\mid\sigma_{H_m\setminus B_N(x)})\right]\\
&\le \langle\sigma_x\rangle^+_{H_m\cap B_N(x),\beta}.
\end{aligned}
\tag{HP17}
\]
Indeed every conditional mean lies between the minus and plus boundary means, which are opposite by spin reversal. This inequality applies to the free infinite state by finite-volume exhaustion as well.

For \(N\ge Cm+C\), combine (HP10), (HP16), and (HP17). For smaller \(N\), use \(G\le1\). With
\[
\Lambda_m=C(1+m+\chi_0)\le C e^{Cm},
\]
the result, after absorbing the linear factor in (HP16), is
\[
\sup_{0\le\beta\le\beta_+}G_{m,\beta}(x,y)
\le C\Lambda_m
\exp\left[-\frac{c|x-y|_\infty}{\Lambda_m}\right].
\tag{HP18}
\]
The plus magnetization tends to zero at \(\beta_+\) by (HP10) and (HP16). Hence the hidden zero-field Gibbs law is unique throughout the displayed interval; no equality of different states at an unproved critical endpoint is being assumed.

Summing three-dimensional shells in (HP18) gives \(\chi_m(\beta)\le C\Lambda_m^4\). The same sum outside radius \(r\), with half of the exponential rate used to absorb its polynomial factor, is at most
\(C\Lambda_m^4e^{-cr/(2\Lambda_m)}\).
Enlarge a single \(E_m=Ke^{Km}\) to dominate these prefactors, reciprocal rates, and (HP11). This proves (HP2).

For every finite hidden domain, every real field, and every record, DSS and domain monotonicity consequently yield
\[
\begin{split}
0\le\operatorname{Cov}_{\eta,h,\beta}(\sigma_x,\sigma_y)
&\le G_{m,\beta}(x,y),\\
\operatorname{Var}_{\eta,h,\beta}\left(\sum_xz_x\sigma_x\right)
&\le E_m\sum_xz_x^2,
\qquad 0\le\beta\le\beta_c+\varepsilon_m.
\end{split}
\tag{HP19}
\]
The second line uses absolute values and the Schur bound for signed \(z\). Integrating in the field gives the corresponding centered Gaussian moment bound on the whole real strength axis. The local-kernel and conditional-odds errors of QL may now be taken to be at most
\[
E_m e^{-r/E_m},
\tag{HP20}
\]
after one more enlargement of the same exponential budget. This enlargement covers fixed boundary-incidence factors, and changes neither its form nor the temperature margin inequality.

The same bounds hold for arbitrary inhomogeneous ferromagnetic hidden edge couplings \(0\le k_e\le\beta_c+\varepsilon_m\): first compare their zero-field correlations to the homogeneous upper coupling on \(H_m\), and then apply DSS for their actual fields. Thus the thermal margin permits spatially varying coupling perturbations as well as a uniform change of temperature.

## 5. A cell-volume lower bound and a compulsory long hidden scale

### 5.1 Critical boundary load for every finite set

Fix any finite \(S\subset\mathbb Z^3\) and \(x\in S\). At \(\beta<\beta_c\), apply (HP12) only to \(y\notin S\), and bound the sum over \(y\in S\) by \(|S|\). Translation invariance of the **full** homogeneous susceptibility gives
\[
\chi_{\rm hom}(\beta)
\le |S|+\varphi_{\beta,S}(x)\chi_{\rm hom}(\beta),
\quad
\varphi_{\beta,S}(x)=
\beta\sum_{\substack{u\in S,v\notin S\\u\sim v}}
G_{S,\beta}^{\rm f}(x,u).
\tag{HP21}
\]
Divide by the susceptibility and let \(\beta\uparrow\beta_c\). Its divergence, together with continuity of the finitely many finite-volume correlations, proves
\[
\varphi_{\beta_c,S}(x)\ge1.
\tag{HP22}
\]
This step does not assume continuity of the critical infinite susceptibility. It uses the standard subcritical divergence and a finite-set limit. Using the original \(\tanh\beta\) coefficient would strengthen all constants below, but is unnecessary.

Now take \(S_N=H_m\cap B_N(0)\) and fix \(x\in H_m\). Its full-lattice edge boundary consists of the hole incidences and the outer box boundary. In (HP22), the latter term tends to zero by the fixed-\(m\) exponential tail. Restricted free correlations increase to \(G_{m,\beta_c}\), so monotone convergence in the hole term gives
\[
\boxed{
\beta_c\sum_{q\in Q_m}\sum_{a\sim0}
G_{m,\beta_c}(x,q+a)\ge1,
\qquad x\in H_m.
}
\tag{HP23}
\]
Thus no hidden vertex can have a subunit total critical load toward all deleted sites, even though the hidden graph is massive. The infinite-set inequality was obtained from finite sets; an unproved infinite-domain version of Simon--Lieb was not inserted.

### 5.2 Periodicity turns boundary load into susceptibility

Let \(C_m=\{0,\ldots,m-1\}^3\). For a fixed neighbor \(a\sim0\), periodic translation, symmetry of the two-point function, and nonnegative summation give
\[
\begin{aligned}
\sum_{x\in C_m\setminus\{0\}}\sum_{q\in Q_m}
G_{m,\beta_c}(x,q+a)
&=\sum_{x\in C_m\setminus\{0\}}\sum_{q\in Q_m}
G_{m,\beta_c}(a,x-q)\\
&=\sum_{y\in H_m}G_{m,\beta_c}(a,y)=:\chi_m(a).
\end{aligned}
\tag{HP24}
\]
The translated half-open cells partition the hidden vertices exactly. Summing (HP23) over the \(m^3-1\) hidden cell representatives therefore proves
\[
\beta_c\sum_{a\sim0}\chi_m(a)\ge m^3-1.
\tag{HP25}
\]
Cubic rotations and reflections about the hole permute these six neighbors, so their susceptibilities are equal. In particular each obeys \(\chi_m(a)\ge(m^3-1)/(6\beta_c)\), and (HP3) follows. This argument was supplied by the parallel scale route and is developed here jointly with the quantitative hidden-mass result.

### 5.3 Second-moment range

For such a neighbor \(a\), Griffiths comparison with (HP6) gives
\[
\sum_{|y-a|_\infty\le r}G_{m,\beta_c}(a,y)
\le C(1+r)^2.
\tag{HP26}
\]
Choose \(r=c\sqrt{\chi_m(a)}\), with a fixed sufficiently small constant. For large \(m\), at least half of the susceptibility lies outside this radius. The normalized second moment consequently satisfies
\[
\xi_{2,m}(a)^2:=
\frac{\sum_y|y-a|_\infty^2G_{m,\beta_c}(a,y)}{\chi_m(a)}
\ge c\chi_m(a)\ge c m^3.
\tag{HP27}
\]
All sums are finite by (HP2). Thus \(\xi_{2,m}(a)\ge c m^{3/2}\). This is a second-moment statement; it does not identify the optimal inverse exponential decay rate or claim that most mass lies inside a comparable radius.

One also obtains an averaged boundary-load version directly. Average (HP23) over the hidden representatives and retain only incidences with \(|x-(q+a)|_\infty\le r\). Equation (HP24) with that restriction and (HP26) bound the average by \(C(1+r)^2/m^3\). Hence at least \(1/2\) of the unnormalized averaged boundary load lies beyond \(c m^{3/2}\). The total load need not equal one.

## 6. Actual retained influences: a small local core and a nonvanishing distant row

### 6.1 An exact coefficient bound from the actual conditional odds

Let \(\nu_m\) be the actual \(Q_m\)-marginal of the prescribed critical free state. Use the every-record continuous version of its conditional specification from (QL9). For distinct \(p,q\in Q_m\), define
\[
c^{(m)}_{pq}=\sup_{\eta,\eta'}
\left|\nu_m(\eta_p=+1\mid\eta_{Q_m\setminus\{p\}})
      -\nu_m(\eta_p=+1\mid\eta'_{Q_m\setminus\{p\}})\right|,
\tag{HP28}
\]
where the two exterior records agree except at \(q\); put \(c^{(m)}_{pp}=0\). This is a supremum over all records, not an averaged response coefficient.

There are no direct bonds between distinct retained points. Equation (QL9) writes the log odds at \(p\) as
\[
\ell_p(\eta)=\beta_c\int_{-1}^{1}
\sum_{x\sim p}E_{\kappa^{\eta,u}}\sigma_x\,du.
\]
Continuously interpolate the spin at \(q\) from \(-1\) to \(+1\) while leaving the interpolating value at \(p\) fixed. Its derivative changes the six hidden fields at neighbors of \(q\) by \(\beta_c\). Covariance domination thus gives
\[
|\ell_p(\eta)-\ell_p(\eta')|
\le4\beta_c^2\sum_{x\sim p}\sum_{y\sim q}G_{m,\beta_c}(x,y).
\]
The derivative of the logistic probability with respect to log odds is at most \(1/4\). Hence
\[
\boxed{
c^{(m)}_{pq}\le
\beta_c^2\sum_{x\sim p}\sum_{y\sim q}G_{m,\beta_c}(x,y).
}
\tag{HP29}
\]
The estimate keeps the actual retained conditional law and bounds it through the original hidden pair graph. It does not apply DSS to a generated multispin interaction.

For \(m\ge4\), write \(q-p=mk\), \(k\ne0\). By (HP6), every distance in (HP29) is comparable to \(m|k|_\infty\). Thus
\[
c^{(m)}_{p,p+mk}\le\frac{C}{m|k|_\infty},
\qquad
\sum_{0<|q-p|_\infty\le mL}c^{(m)}_{pq}
\le C\frac{(L+1)^2}{m}.
\tag{HP30}
\]
For each fixed \(m\), (HP2) and (HP29) also give an exponentially summable coefficient row. The full row is independent of \(p\), by translation through \(Q_m\).

### 6.2 Why the full coefficient row cannot be less than one

The actual retained susceptibility is infinite, as proved in (PM33). Its elementary mechanism is useful here. If \(x\) belongs to the cell with corner \(q\in Q_m\), a nearest-neighbor path of length at most \(3m\) and Griffiths inequalities give
\[
G_{\mathbb Z^3,\beta_c}(0,q)
\ge(\tanh\beta_c)^{3m}G_{\mathbb Z^3,\beta_c}(0,x).
\]
Summing cells shows that finite susceptibility on \(Q_m\) would imply finite full critical susceptibility. Therefore
\[
\sum_{q\in Q_m}\operatorname{Cov}_{\nu_m}(\eta_0,\eta_q)
=\infty.
\tag{HP31}
\]

Suppose instead that the common coefficient row were \(s_m<1\). The usual single-site disagreement comparison then has resolvent
\(D=\sum_{n\ge0}(c^{(m)})^n\), with row sum \((1-s_m)^{-1}\). Here is the susceptibility implication, including its normalization. Tilt the retained law by \(e^{h\eta_q}\). Its conditional probabilities change directly only at \(q\), and that direct total-variation change is at most \(|h|/2\), because its log odds gain \(2h\). A coupled single-site update, or its finite-volume stationary coupling followed by exhaustion, bounds the disagreement vector by \(D\) times this direct perturbation. Consequently
\[
|E_{\nu_m^h}\eta_p-E_{\nu_m}\eta_p|
\le |h|D_{pq}.
\]
Differentiate at \(h=0\), obtaining
\[
0\le\operatorname{Cov}_{\nu_m}(\eta_p,\eta_q)\le D_{pq},
\qquad
\sum_q\operatorname{Cov}_{\nu_m}(\eta_p,\eta_q)
\le(1-s_m)^{-1}.
\tag{HP32}
\]
The every-record finite-energy quasilocal specification from QL and summability of the influence row justify this comparison. It contradicts (HP31). Thus \(s_m\ge1\).

Combine this with (HP30), choosing \(L=a_0\sqrt m\) and decreasing the fixed \(a_0\) so that the local row is at most \(1/2\). This proves (HP4)--(HP5). Neither \(s_m=1\) nor a probability interpretation of the influence row is asserted.

The companion [symmetry-12.md](symmetry-12.md), (WP2), independently proves that the **unconditional actual law** in a growing coarse window of radius \(L=o(\sqrt m)\) approaches fair independent spins, with TV error \(O((L+1)^2/m)\). That assertion does not replace the worst-record coefficient calculation above, and the latter does not prove a uniform-exterior product law. Together they show precisely why a nearly independent visible local core can coexist with the critical susceptibility retained by the full point record.

## 7. Quantitative local records at logarithmic spacing

### 7.1 A full-axis nested choice

Fix
\[
0<\eta<\frac7{12}.
\]
Choose a fixed sufficiently small \(\theta>0\), depending only on the constant \(K\) in (HP2), and let \(m(R)\) be the largest dyadic integer not exceeding \(\theta\log(2+R)\), with the value 2 at small \(R\). Taking, for example, \(K\theta<\eta/2\) ensures, for all sufficiently large \(R\),
\[
m(R)=\Theta(\log R),\qquad E_{m(R)}\le R^\eta.
\tag{HP33}
\]
This is defined on the entire large real \(R\)-axis. The retained grids are nested because the spacing is dyadic. The fixed constant \(\theta\) is not numerically optimized.

Set
\[
r(R)=\left\lceil E_{m(R)}
\left[6\log(2+R)+\log(E_{m(R)}+1)\right]\right\rceil.
\tag{HP34}
\]
Then
\[
E_m e^{-r/E_m}\le(2+R)^{-6},
\quad
r(R)=O(R^\eta\log R)=o(R),
\quad
\varepsilon_{m(R)}\ge R^{-\eta}.
\tag{HP35}
\]
The retained density is \(\Theta((\log R)^{-3})\). There are \(O(R^3/(\log R)^3)\) retained spins in a fixed macroscopic box. Thus the local field and action depend on a vanishing-density actual record and a vanishing physical neighborhood, with a stated rate instead of an arbitrarily slow unspecified diagonal.

### 7.2 Actual effective actions and source experiments

For an actual retained window of \(O(R^3)\) lattice sites, the finite conditional action of (QL12)--(QL15), localized at (HP34), has log-likelihood, both-direction entropy, source-pressure, and total-variation errors \(O(R^{-3})\). The bound is uniform in its actual exterior record and in all real physical fields. A finite free-volume marginal is covered separately by the same estimate. For an infinite-state window, its exterior correlations are kept as in QL; they are not replaced by a free boundary.

For a summable source \(X=\sum_xw_x\sigma_x\), the exact matched action and local action satisfy
\[
\|\mathcal L_{t,w}-\mathcal L_{t,w}^{[r(R)]}\|_\infty
\le |t|\|w_H\|_1(2+R)^{-6}.
\tag{HP36}
\]
The actual hidden conditional centered source has Gaussian proxy
\[
D_m(w)\le E_m\sum_{x\in H_m}w_x^2.
\tag{HP37}
\]
Consequently all of the actual score, signed-source Fisher-matrix, and reconstruction estimates of RF apply with this explicit budget. Formula (HP36) remains an additive bound at every strength; small error at strengths depending on \(R\) requires its displayed right side to tend to zero.

### 7.3 Whole-strength pressure and actual Fisher deficit

Use the same positive broad source and original normalization as PM and QL. Write
\[
S_R=\operatorname{Var}(X_R),\quad
K_R=-\kappa_4(X_R),\quad B_R=K_R/S_R^2.
\]
For each of the stated broad-profile classes \(w_{R,x}=b f((x-c)/R)\), uniformly in its real center \(c\) and unchanged positive amplitude \(b\), the inherited inputs are
\[
\sum_xw_{R,x}^2\le Cb^2R^3,
\quad S_R\ge cb^2R^{13/3},
\quad
g_R:=\inf_c R^{3/4}\log(2+R)B_{R,c}\longrightarrow\infty.
\tag{HP38}
\]
Thus
\[
\frac{D_m}{S_R}\le C R^{\eta-4/3},
\qquad
\frac{D_m S_R}{K_R}
\le C\frac{R^{\eta-7/12}\log(2+R)}{g_R}
\longrightarrow0.
\tag{HP39}
\]
Let \(M_R=E[X_R\mid Q_{m(R)}]\), and let \(M_R^{[r(R)]}\) be the actual finite-hidden-ball nonlinear predictor (QL25). Its normalized deterministic error is
\[
\delta_R:=
\frac{\|M_R-M_R^{[r(R)]}\|_\infty}{\sqrt{S_R}}
\le C R^{5/6}(2+R)^{-6},
\quad
\frac{\delta_R}{B_R}
\le C\frac{R^{-53/12}\log(2+R)}{g_R}.
\tag{HP40}
\]
Here \(\|w_R\|_1/\sqrt{S_R}\le CR^{5/6}\) is the same broad-profile estimate used in QL. Equations (PM27)--(PM29), (QL26)--(QL31), and (RF5) therefore give
\[
\sup_{t\ne0}
\left|\frac{H_{M_R^{[r(R)]}}(t)}{H_{X_R}(t)}-1\right|
\longrightarrow0,
\qquad
\sup_{t\ne0}
\left|\frac{r_{Q_{m(R)}}(t)}{r_{X_R}(t)}-1\right|
\longrightarrow0.
\tag{HP41}
\]
The first statement concerns the zero-field nonlinear observable with its own variance compensation. The second concerns the **actual** physical-source retained score, with \(r_Q(t)=I_Q(0)-I_Q(t)\). They are distinct theorems. No derivative of an approximate pressure is used to obtain the second one. Complete \(2<p<4\) Mellin functionals transfer by the first uniform ratio exactly as in QL. The original pure-power amplitude and scale exponent have not been changed.

### 7.4 A source-independent local field

The local sparse field of (SF17) in symmetry-11, using the radius (HP34), is supported only on the actual point anchors. Its weighted negative-Sobolev error (SF21) now has the explicit estimate, for every finite \(p\), \(q>5/2\), \(\rho>3\), and \(1/2<\Delta<1\),
\[
\left\|\|\Phi_R-\Psi_{R,m(R),r(R)}\|_{q,\rho}\right\|_{L^p}
\le C_p\left[
R^{(\eta+2\Delta-3)/2}
+R^{\Delta-6}
+(\log R)R^{\Delta-1}\right]
\longrightarrow0.
\tag{HP42}
\]
The three terms are respectively hidden conditional fluctuation, localization of its conditional means, and displacement to point anchors. The field map is independent of which test source is subsequently used. As before, this transfers tightness and any full-law limit when established; it does not prove tightness or uniqueness of a continuum limit.

## 8. What has moved, and what remains

The fixed-spacing hidden mass now has a quantitative thermal margin and a single exponential budget in the spacing. This pays an explicit logarithmic dilution and physical locality throughout the real scale axis. The proof used the existing plus-boundary current comparison, homogeneous susceptibility theory, and a finite-box DLR reduction; it did not need a new two-point or magnetic-field version of the local current lemma.

In the opposite direction, criticality imposes a cell-volume hidden susceptibility and a hidden second-moment radius at least \(m^{3/2}\). The actual retained influence has at least a half-unit row outside that same order of lattice distance, even though its fixed coarse-radius row vanishes. The actual growing-window product theorem WP2 is consistent with, and complementary to, this forced distant influence.

These results rule out one tempting form of strong-core closure: retaining only a fixed number of coarse neighboring point spins and treating their vanishing interactions as the full critical mechanism. A useful next collective variable must keep the growing-distance response, or must summarize it with a controlled nonlocal-to-local transformation. The present estimates do not supply a positive Binder floor, an attractive critical renormalization map, a unique tangent, rotational enhancement, or special-conformal covariance. The original research target remains open.
