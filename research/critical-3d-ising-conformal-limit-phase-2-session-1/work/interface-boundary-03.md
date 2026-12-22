# The actual exterior action and a parity gain for the interface response

Date: 2026-10-28 (America/Los_Angeles). Eleventh exploration batch, starting from cache main `f3af2a10360d98855dff441eec50ba8e9c18fbc2`. The root `AGENTS.md` and this unit's complete `ENTRY.md` were read. This is an author-level forward derivation on the original critical nearest-neighbor model; no independent review or priority claim is made.

## 1. Outcome

The previous [conditional-film note](interface-boundary-02.md) proved uniform exponential locality after recording the spins outside the two interface layers. Here that result is used to keep track of the *change of the actual exterior law*, as well as its source.

For one actual reflection cut, let $\nu_{s,h}$ be its exterior marginal, with bridge coupling $s\beta_c$ and uniform field $h$. There is an explicit even boundary action at zero field,

\[
K_{s,h}(\eta)=\log Z^{\rm film}_s(h,\eta)
                  -\log Z^{\rm film}_0(h,\eta),
\qquad
\frac{d\nu_{s,h}}{d\nu_{0,h}}(\eta)
=\frac{e^{K_{s,h}(\eta)}}{E_{\nu_{0,h}}e^{K_{s,h}}}.
\tag{EA1}
\]

The action is a sum of uniformly bounded, exponentially local even terms at $h=0$. Its field derivative is precisely the difference of the two conditional film magnetizations. Consequently, both pressure endpoints can be expressed on the **same actual cut exterior law**, with the even action and the odd source correction retained. Truncating every local term to radius $r$ has deterministic error $C A\rho^r$, where $A$ is the number of bridges and $\rho=1199/1200$. Taking $r=O(\log(1/h))$ gives an approximation of the entire dyadic cutting pressure with error

\[
|D_L(h)-D_L^{[r]}(h)|\le C h^2/L.
\tag{EA2}
\]

Unlike the preceding local-source replacement, this also approximates the **boundary change of measure**. It can equivalently be written over the ordinary nearest-neighbor Ising law on the exterior graph, with two explicitly constructed local boundary actions. At every fixed multiple of the pressure scale, the corresponding actual exterior laws are close in total variation; their bulk interactions remain present.

A second result improves the intrinsic part of the exact covariance decomposition. Write $\mathcal I_L(h)$ for the same intrinsic film contribution as (FL26), without changing its definition. For $0<h\le1$,

\[
\boxed{|\mathcal I_L(h)|\le C P(h)/L.}
\tag{EA3}
\]

The earlier bound was $C h/L$. The gain uses the spin-flip parity of a uniformly local conditional mixed covariance, followed by monotone coupling of the actual positive- and negative-field laws. It does not require the magnetic lower exponent $P(h)\ge c h^{4/3}$. At $L=\lceil r_0P(h)^{-1/3}\rceil$, (EA3) gives relative error at most $C r_0^{-1}P(h)^{1/3}$.

The action has a uniformly summable force-influence kernel, but its across-interface nearest interaction has an explicit strictly positive lower bound whenever $s>0$. Thus the construction supplies locality without supplying a small interaction parameter as $h\downarrow0$. A Fisher-information decomposition makes the remaining collective cost explicit. No pressure noncollapse, positive Binder limit, fixed scaling amplitude, or conformal limit is concluded.

## 2. Source and geometry

The adopted local input is [interface-boundary-02.md](interface-boundary-02.md), (FL11)--(FL23), (FL28)--(FL38), blob `b2830de439cb46cd63cc6053975308c5c79a0162` at the starting main. Its strict bound $4\tanh\beta_c<1199/1200$ and its integer certificate are unchanged and are not recomputed. That note adopts the Fröhlich--Simon--Spencer homogeneous infrared bound and the Ding--Song--Sun arbitrary-field entrywise covariance comparison, with primary references and their exact scopes stated there.

The cutting identity, the actual nonnegative full field derivative, and the dyadic geometry are [magnetic-interface-02.md](magnetic-interface-02.md), (TF2)--(TF4), blob `c780305ea6bb713dd73d2ab3489c6b8f203c357b`. The unproved even half-boundary condition in [interface-boundary-01.md](interface-boundary-01.md), blob `647ac368bdc7d5eca4f668e43aa987e4072e23ca`, is not an input here. Ordinary finite-graph FKG, monotone field coupling, GKS, and the zero-field Lebowitz bound are used in the forms displayed below.

Publication intake: concurrent main `c394e0d3b62d4cf01af7377e8dff2867598377a1` was read before publication. Session 2's [balaban-interface-locality.md](https://github.com/TheorySwampland/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-interface-locality.md), blob `ba0cc7b4dedd85a145ad9c03c12fd24c389021d1`, independently derives the complete local retained action from the same FL input, and (BIL21)--(BIL23), (BIL34)--(BIL40) already overlap with the action-truncation, pressure, and full exterior-law conclusions here. Those overlapping conclusions are credited as concurrent progress, not counted again as a distinct discovery. That note additionally supplies an exponential-diameter interaction norm, composition inside one fixed massive hidden network, and a strong local block core with a small distant remainder; none is an extra premise of the present film proof. The distinct refinements here are the matched common-cut-law action and odd source in (EA23), the force bounds and strict across-side interaction in (EA18)--(EA21), and especially the parity improvement (EA3), proved in Sections 6--7. The same commit's [balaban-retained-action.md](https://github.com/TheorySwampland/ising-model-cache/blob/c394e0d3b62d4cf01af7377e8dff2867598377a1/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-retained-action.md), blob `17cacfef303eed581fdeed385145cc55902db711`, was also read in full. Its cubic spectral budget concerns actual thick-block conditional response and a record-dependent strong subspace; it is not a bound on the collective exterior covariance left in (FL24). Neither concurrent result is used to assert contraction of the present critical exterior law.

Use exactly one of the finite free rectangles $D$ in the actual dyadic cut. Its middle bridges form a set $F$, with $A=|F|$. The two layers containing their endpoints are $B$, with $|B|=2A$; put $U=D\setminus B$. The coupling on a bridge is $s\beta$, $0\le s\le1$, where throughout this note $\beta=\beta_c$.

The conditional film graph has at most four tangential neighbors and one bridge neighbor at each site. Each film site has at most one outward neighbor in $U$. Let $R\subset U$ be those outward neighbors, and write $i(z)\in B$ for the unique film site adjacent to $z\in R$. The map is injective. Missing outward neighbors at a short rectangle or a free outer face produce no field. For a continuous record $q\in[-1,1]^R$, define

\[
Z_s(h,q)=\sum_{\sigma_B}
\exp\left\{
\beta\!\sum_{\substack{e\subset B\\e\notin F}}\sigma_{e_-}\sigma_{e_+}
+s\beta\sum_{e\in F}\sigma_{e_-}\sigma_{e_+}
+h\sum_{i\in B}\sigma_i
+\beta\sum_{z\in R}q_z\sigma_{i(z)}
\right\}.
\tag{EA4}
\]

At an actual record, $q_z=\eta_z$. Write $\kappa_{s,h}^{\eta}$ for this conditional law,

\[
e_{e;s,h}(\eta)=E_{\kappa_{s,h}^{\eta}}\sigma_x\sigma_y,
\quad
m_{i;s,h}(\eta)=E_{\kappa_{s,h}^{\eta}}\sigma_i,
\quad
g_{s,h}(\eta)=\sum_{i\in B}m_{i;s,h}(\eta).
\tag{EA5}
\]

All subsequent uniform estimates hold for every real $h$, every $q\in[-1,1]^R$, every $s\in[0,1]$, and every such rectangle, unless a smaller field interval is explicitly specified. Constants denoted by $C$ depend only on $\beta$, $\chi_*=1500$, and $\rho=1199/1200$; their numerical efficiency is not needed.

The inherited film estimates are

\[
0\le C_{s,h,q}^{\rm film}(i,j)\le G^{\rm film}_0(i,j),
\quad
\sup_i\sum_jG^{\rm film}_0(i,j)\le\chi_*,
\quad
\sup_i\sum_{d(i,j)\ge r}G^{\rm film}_0(i,j)\le\chi_*\rho^r.
\tag{EA6}
\]

The dominating zero-field graph may be taken to be the full potential film with coupling $\beta$. The same bounds hold on induced film balls. For any film observable $Y$, put

\[
\delta_i(Y)=\frac12\sup_{\sigma_{B\setminus\{i\}}}
|Y(\sigma_i=1)-Y(\sigma_i=-1)|.
\]

The inherited association estimate is

\[
|\operatorname{Cov}_{\kappa}(Y,Z)|
\le\sum_{i,j}\delta_i(Y)\delta_j(Z)C^{\rm film}_{\kappa}(i,j).
\tag{EA7}
\]

It applies at arbitrary conditional field signs. In particular, for $Q_e=\sigma_x\sigma_y$,

\[
|\operatorname{Cov}_{\kappa}(Q_e,\sigma_z)|
\le G^{\rm film}_0(x,z)+G^{\rm film}_0(y,z),
\quad
|\operatorname{Cov}_{\kappa}(Q_e,S_B)|\le2\chi_*.
\tag{EA8}
\]

Finally, every film linear source has the uniform centered subgaussian estimate (FL16). In particular, if $\Gamma$ is a finite induced film region and $X=S_\Gamma-E S_\Gamma$,

\[
E e^{tX}\le e^{\chi_*|\Gamma|t^2/2},
\qquad
E|X|^k\le C_k(\chi_*|\Gamma|)^{k/2}
\quad(k\text{ fixed}).
\tag{EA9}
\]

The moment bound follows by integrating the Chernoff tail obtained from the first inequality. No bound on the full three-dimensional susceptibility is substituted for these conditional statements.

## 3. The exact exterior action on a common law

The Hamiltonian on $U$, including the original field $hS_U$, is independent of $s$. Integrating out $B$ therefore proves (EA1) directly, with

\[
K_{s,h}(\eta)=\log Z_s(h,\eta)-\log Z_0(h,\eta)
=\beta\int_0^s\sum_{e\in F}e_{e;u,h}(\eta)\,du.
\tag{EA10}
\]

This is an exact density between the actual marginals. Neither marginal is replaced by a product measure or by a boundary configuration of a chosen sign.

Spin reversal in the conditional film gives

\[
K_{s,h}(-\eta)=K_{s,-h}(\eta),
\qquad
K_{s,0}\text{ is even},
\qquad
\partial_h K_{s,h}=g_{s,h}-g_{0,h}.
\tag{EA11}
\]

In particular, the zero-field derivative in (EA11) is the exact odd source correction produced by changing the boundary law.

There is an equivalent common base with an ordinary pair Hamiltonian. Let $\lambda_0$ be the zero-field free Ising law on the induced graph $U$, with the original couplings and without the film. Its two sides are independent. Put

\[
\mathcal A_s(q)=\log Z_s(0,q)-\log Z_s(0,0).
\]

Then

\[
\boxed{
\frac{d\nu_{s,0}}{d\lambda_0}(\eta)
=\frac{e^{\mathcal A_s(\eta)}}{E_{\lambda_0}e^{\mathcal A_s}},
\qquad
\mathcal A_s(q)
=\beta\int_0^1\sum_{z\in R}q_z\,m_{i(z);s,0}(tq)\,dt.
}
\tag{EA12}
\]

The argument $tq$ in the last expression means that the outward fields are $\beta t q_z$. Each summand is even under simultaneous record reversal. The whole $\mathcal A_s$ is nonnegative: the function $t\mapsto\log Z_s(0,tq)$ is convex and even, so its value at one is at least its value at zero. The two even actions differ by

\[
\mathcal A_s(q)-\mathcal A_0(q)
=K_{s,0}(q)-K_{s,0}(0).
\tag{EA13}
\]

Thus (EA12) does not remove the interaction in (EA1); it gives an explicit common microscopic base for it.

### 3.1 Exponentially local interaction terms

Let $e_{e;s,h}^{[r]}$ be the bond predictor obtained by retaining the film radius-$r$ neighborhood of the two endpoints of $e$, with the actual outward fields and free film boundary. Similarly let $m_{i;s,h}^{[r]}$ be the radius-$r$ local spin predictor of (FL22). The inherited bounds give

\[
\|e_{e;s,h}-e_{e;s,h}^{[r]}\|_\infty
\le10\beta\chi_*\rho^r,
\qquad
\|m_{i;s,h}-m_{i;s,h}^{[r]}\|_\infty
\le5\beta\chi_*\rho^r.
\tag{EA14}
\]

Define $K_{s,h}^{[r]}$ by the right side of (EA10) with the local bond predictors, and define $\mathcal A_s^{[r]}$ by the last integral of (EA12) with the local spin predictors. Then

\[
\boxed{
\|K_{s,h}-K_{s,h}^{[r]}\|_\infty
\le C_K A\rho^r,
\qquad
\|\mathcal A_s-\mathcal A_s^{[r]}\|_\infty
\le C_A A\rho^r.
}
\tag{EA15}
\]

One may take $C_K=C_A=10\beta^2\chi_*$. Each term has support on outward neighbors of a film ball, hence diameter at most $2r+O(1)$ within the two retained boundary faces. The term in (EA10) is bounded by $\beta s$ in absolute value. At zero field every term is even. Writing successive-radius differences gives an exact exponentially decaying interaction expansion; its summable norm follows from $\sum_r(1+r)^k\rho^r<\infty$ for every fixed $k$.

The local approximating actions define positive finite probability laws after normalization. FKG is asserted for the exact marginal, not automatically for an arbitrary truncation of this interaction expansion.

## 4. Force influence and a nonvanishing across-interface interaction

Differentiation with respect to continuous record variables gives

\[
\partial_{q_z}\mathcal A_s=\beta m_{i(z);s,0},
\qquad
\partial_{q_z}\partial_{q_w}\mathcal A_s
=\beta^2 C^{\rm film}_{s,0,q}(i(z),i(w))\ge0.
\tag{EA16}
\]

Thus the exact action $\mathcal A_s$ is supermodular on the discrete retained record, consistent with the FKG property of the actual marginal. The difference action has

\[
\partial_{q_z}K_{s,h}
=\beta(m_{i(z);s,h}-m_{i(z);0,h}),
\quad
\partial_{q_z}\partial_{q_w}K_{s,h}
=\beta^2(C^{\rm film}_{s,h,q}-C^{\rm film}_{0,h,q})_{i(z),i(w)}.
\tag{EA17}
\]

Equation (EA6) yields the uniform force bounds

\[
|\partial_{q_z}K_{s,h}|\le2\beta,
\quad
\sum_w|\partial_{q_z}\partial_{q_w}K_{s,h}|
\le2\beta^2\chi_*,
\quad
\sum_{w:d(i(z),i(w))\ge r}
|\partial_{q_z}\partial_{q_w}K_{s,h}|
\le2\beta^2\chi_*\rho^r.
\tag{EA18}
\]

The same estimates without the factor two hold for the Hessian of $\mathcal A_s$. These are summable influence bounds, not contraction bounds: the displayed constant need not be less than one.

If $z$ and $w$ lie on opposite exterior sides, the $s=0$ conditional films are independent, so

\[
\partial_{q_z}\partial_{q_w}K_{s,h}
=\beta^2 C^{\rm film}_{s,h,q}(i(z),i(w))\ge0.
\tag{EA19}
\]

No sign for the within-side Hessian of the *difference* action is inferred from this.

There is a useful strict version on matching outward neighbors. Suppose $x,y$ are the endpoints of a bridge and both have outward neighbors $z,w\in U$. Fix $|h|\le h_0$. After conditioning the film further on all spins other than $x,y$, the two-spin law has coupling $J=s\beta$ and fields $a,b$ satisfying

\[
|a|,|b|\le B_*=h_0+5\beta.
\]

Its partition function is $Z=2e^J\cosh(a+b)+2e^{-J}\cosh(a-b)\le4e^{J+2B_*}$, and direct calculation gives

\[
\operatorname{Cov}(\sigma_x,\sigma_y)
=\frac{4(e^{2J}-e^{-2J})}{Z^2}
\ge\frac14e^{-4B_*}(1-e^{-4J}).
\tag{EA20}
\]

The conditional means of these two spins are increasing functions of the remaining film spins. The latter marginal is associated. The law of total covariance therefore bounds the unconditioned conditional-film covariance below by the expectation of the two-spin covariance. Combining with (EA19),

\[
\boxed{
\partial_{q_z}\partial_{q_w}K_{s,h}(q)
\ge\lambda_s,
\qquad
\lambda_s=\frac{\beta^2}{4}e^{-4(h_0+5\beta)}
                    (1-e^{-4s\beta})>0\quad(s>0).
}
\tag{EA21}
\]

This holds for every $q\in[-1,1]^R$. Integrating over the two record coordinates shows that the discrete mixed action

\[
\frac14\big[K(++ )+K(--)-K(+-)-K(-+)\big]
\]

is at least $\lambda_s$, with all other retained spins fixed. Since the induced graph $U$ has no across-interface edge, this is also a lower bound for the corresponding conditional effective pair interaction in the actual exterior marginal. It is independent of $h\downarrow0$ on the stated bounded field interval. It does not prove a macroscopic effect, but it rules out treating this fixed-depth induced interaction as a perturbation whose strength vanishes merely because the physical field tends to zero.

## 5. Complete pressure replacement on one actual cut exterior law

At zero field set

\[
\nu_0=\nu_{0,0},\quad K_s=K_{s,0},\quad
g_s=g_{s,0},\quad T_s=S_U+g_s.
\]

For the original total-spin pressure $F_{D,s}(h)=\log E_{D,s,0}e^{hS_D}$, the inherited conditional Jensen estimate is

\[
0\le F_{D,s}(h)-\log E_{\nu_{s,0}}e^{hT_s}
\le\chi_*Ah^2.
\tag{EA22}
\]

Use the exact density (EA1) at zero field. Then the whole cut increment $\Delta_D(h)=F_{D,1}(h)-F_{D,0}(h)$ satisfies

\[
\boxed{
\left|\Delta_D(h)-\left\{
\log\frac{E_{\nu_0}e^{K_1+hT_1}}{E_{\nu_0}e^{K_1}}
-\log E_{\nu_0}e^{hT_0}
\right\}\right|\le\chi_*Ah^2.
}
\tag{EA23}
\]

The factor one in the error uses the fact that both endpoint errors in (EA22) lie in the same interval. The first pressure contains $T_1$, the second $T_0$, and $T_1-T_0=\partial_hK_{1,h}|_{h=0}$. Omitting this odd correction would change the source.

Let $g_s^{[r]}=\sum_i m_{i;s,0}^{[r]}$ and $T_s^{[r]}=S_U+g_s^{[r]}$. From (EA14),

\[
\|g_s-g_s^{[r]}\|_\infty\le C_g A\rho^r,
\qquad C_g=10\beta\chi_*.
\tag{EA24}
\]

Define the finite-range expression on the same $\nu_0$,

\[
\Delta_D^{[r]}(h)=
\log\frac{E_{\nu_0}e^{K_1^{[r]}+hT_1^{[r]}}}
              {E_{\nu_0}e^{K_1^{[r]}}}
-\log E_{\nu_0}e^{hT_0^{[r]}}.
\tag{EA25}
\]

A deterministic perturbation of a log integrand changes its log integral by at most its sup norm. Apply this to the numerator and denominator containing $K_1$, and to both sources. Equations (EA15), (EA23), and (EA24) prove

\[
\boxed{
|\Delta_D(h)-\Delta_D^{[r]}(h)|
\le A\left[\chi_*h^2+2C_K\rho^r+2C_g|h|\rho^r\right].
}
\tag{EA26}
\]

The action term has no factor $h$. It is the cost of approximating a change of law, and it cannot be estimated as though it were only a source perturbation.

Alternatively, put both endpoints over the explicit pairwise law $\lambda_0$ of (EA12), use $\mathcal A_s^{[r]}$ and $T_s^{[r]}$ at endpoint $s=0,1$, and normalize each action separately. This has the same bound with $2C_K$ replaced by $4C_A$. Thus no unspecified exterior marginal needs to be supplied to define the approximation. The bulk pair Hamiltonian on $U$ is still the actual one.

### 5.1 Every dyadic scale and the pressure scale

Use the rectangles and multiplicities of (TF2), with $\ell_j=2^jL$. They obey

\[
\sum_a n_aA_{j,a}=3\ell_j^2,
\qquad
\sum_{j\ge1}\ell_j^{-1}=L^{-1}.
\]

Define $D_L^{[r]}$ by replacing every cut increment with (EA25). The true increments are positive and summable, and the errors in (EA26) are absolutely summable, so the new series is well defined. Hence

\[
|D_L(h)-D_L^{[r]}(h)|
\le\frac3L[\chi_*h^2+2C_K\rho^r+2C_g|h|\rho^r].
\tag{EA27}
\]

For $0<h<1$ choose

\[
r(h)=\left\lceil\frac{2\log(1/h)}{-\log\rho}\right\rceil\vee1.
\tag{EA28}
\]

Then $\rho^{r(h)}\le h^2$, proving (EA2). The factor two in (EA28), relative to the source-only localization in (FL37), pays the even action itself. At $L=\lceil r_0P(h)^{-1/3}\rceil$, the adopted physical lower bound $P(h)\ge c h^{4/3}$ gives

\[
\frac{|D_L-D_L^{[r(h)]}|}{P(h)}
\le C_{r_0}h^2P(h)^{-2/3}
\le C_{r_0}h^{10/9}.
\tag{EA29}
\]

The localization radius is negligible compared with the pressure length: $P(h)\le h$ implies $P(h)^{-1/3}\ge h^{-1/3}$, whereas $r(h)=O(\log(1/h))$.

### 5.2 An actual full-law approximation on each fixed pressure-scale box

For any fixed $s,h$, use (EA1) but replace $K_{s,h}$ by $K_{s,h}^{[r]}$, retaining the same actual $\nu_{0,h}$. Call the resulting exterior law $\nu_{s,h}^{[r]}$. If $\varepsilon=C_KA\rho^r$, then

\[
\left|\log\frac{d\nu_{s,h}}{d\nu_{s,h}^{[r]}}\right|\le2\varepsilon,
\quad
D(\nu_{s,h}\Vert\nu_{s,h}^{[r]}),\,
D(\nu_{s,h}^{[r]}\Vert\nu_{s,h})\le2\varepsilon,
\quad
\|\nu_{s,h}-\nu_{s,h}^{[r]}\|_{\rm TV}
\le\min\{1,e^{2\varepsilon}-1\}.
\tag{EA30}
\]

These follow directly from normalization of two densities whose log weights differ by at most $\varepsilon$. The bounded likelihood ratio also controls normalized exponential moments of any common real observable, without deriving that control from total variation alone.

For a rectangle of side at most a fixed multiple of $P(h)^{-1/3}$ and $r=r(h)$, $\varepsilon\le C A h^2\le C h^2P(h)^{-2/3}\to0$. The estimate is uniform for $s\in[0,1]$ and for actual fields $|t|\le h$, using $r(h)$ in their local actions. This approximates the actual full exterior probability law on each such box. It does not make its within-half correlations short ranged. For arbitrarily far dyadic boxes one uses the pressure-weighted estimate (EA27), not a claimed uniform total-variation limit over an unbounded box-size range.

## 6. Uniform locality of the conditional magnetic response

The next lemma is needed for the improvement (EA3). It is not obtained by differentiating the uniform error in (EA14) without further estimates.

For one bridge $e=\{x,y\}$, set

\[
a_{e;s,h}(\eta)
=\operatorname{Cov}_{\kappa_{s,h}^{\eta}}(Q_e,S_B)
=\partial_h e_{e;s,h}(\eta).
\tag{EA31}
\]

There is a constant $C$ independent of the rectangle, $e,s,h$, and the record such that

\[
\boxed{
\sum_{z\in R}\delta_z(a_{e;s,h})\le C,
\qquad
|\partial_h a_{e;s,h}(\eta)|\le C,
\qquad
a_{e;s,0}(-\eta)=-a_{e;s,0}(\eta).
}
\tag{EA32}
\]

Here $\delta_z$ is the half-oscillation under an exterior spin flip, with the other record coordinates fixed. Only the parity statement is restricted to zero field.

### 6.1 Local covariance approximation

Let $\Gamma_{2r}$ be the film ball of radius $2r$ around the endpoints of $e$, with its actual outward fields and free film boundary. Define

\[
a_{e;s,h}^{\langle r\rangle}(\eta)
=\operatorname{Cov}_{\kappa_{\Gamma_{2r}}}(Q_e,S_{\Gamma_{2r}}).
\]

The film has two-dimensional volume growth, so $|\Gamma_{2r}|\le C(1+r)^2$. First discard in (EA31) all spin insertions farther than $r$ from the endpoints. By (EA8) and the covariance tail, the absolute discarded sum is at most $2\chi_*\rho^r$. The same bound applies inside $\Gamma_{2r}$.

For every remaining insertion $z$, compare the full-film covariance of $Q_e,\sigma_z$ with the one in $\Gamma_{2r}$. Condition the full film on its spins outside $\Gamma_{2r}$. This changes only its film-boundary fields, by at most $5\beta$ per boundary vertex. The supports of $Q_e$, $\sigma_z$, and $Q_e\sigma_z$ lie at distance at least $r$ from this boundary. Field interpolation and (EA7) bound each needed expectation difference by $C\rho^r$. The covariance difference is bounded by the sum of these expectation differences, since all spin products have absolute value at most one. There are at most $C(1+r)^2$ retained insertions. Averaging the extra conditioning therefore proves

\[
\boxed{
\|a_{e;s,h}-a_{e;s,h}^{\langle r\rangle}\|_\infty
\le C(1+r)^2\rho^r.
}
\tag{EA33}
\]

The statement is uniform for every real $h$ and every record, including its signs. If the ball fills the film, the error is zero.

### 6.2 Summable coordinate oscillation

Take a fixed radius-one local term and write successive-radius differences

\[
a=a^{\langle1\rangle}
 +\sum_{r\ge2}(a^{\langle r\rangle}-a^{\langle r-1\rangle}).
\]

The sum is finite once a ball fills a finite film; the bounds are uniform in that stopping radius. By (EA33), the $r$th difference has sup norm at most $C(1+r)^2\rho^{r-1}$. Its support is contained in at most $C(1+r)^2$ outward sites. The sum of its half-oscillations is consequently at most $C(1+r)^4\rho^{r-1}$. These bounds are summable, proving the first assertion of (EA32). The radius-one term is uniformly bounded by (EA8) and has fixed finite support.

### 6.3 Paying the field derivative

For a local region $\Gamma$, differentiation of the finite conditional law gives

\[
\partial_h^2\operatorname{Cov}_{\kappa_\Gamma}(Q_e,S_\Gamma)
=\kappa_4(Q_e,S_\Gamma,S_\Gamma,S_\Gamma).
\]

Writing $X=S_\Gamma-E S_\Gamma$ and centering $Q_e$, the fourth cumulant is

\[
E[(Q_e-EQ_e)X^3]
-3\operatorname{Cov}(Q_e,S_\Gamma)E X^2.
\]

The boundedness of $Q_e$ and (EA9) imply an absolute bound $C|\Gamma|^{3/2}$, uniformly at every real background field. Thus, for
$b_r(h)=a^{\langle r\rangle}_{e;s,h}-a^{\langle r-1\rangle}_{e;s,h}$,

\[
\|b_r\|_\infty\le C(1+r)^2\rho^{r-1},
\qquad
\|b_r''\|_\infty\le C(1+r)^3.
\tag{EA34}
\]

For a bounded twice differentiable real function, Taylor's theorem at a variable increment gives
$\|b'\|_\infty\le2\sqrt{\|b\|_\infty\|b''\|_\infty}$.
Indeed $|b'(h)|\le2\|b\|_\infty/u+u\|b''\|_\infty/2$, and one optimizes over $u>0$. Therefore

\[
\|b_r'\|_\infty\le C(1+r)^{5/2}\rho^{(r-1)/2}.
\]

The derivative series converges uniformly. The radius-one term has a uniformly bounded derivative by the third-cumulant version of the same moment estimate. This proves the second assertion of (EA32). Finally, simultaneous reversal of all film and exterior spins sends $h$ to $-h$ and $Q_e$ to itself, yielding the odd parity of $a_{e;s,0}$.

This argument supplies the specific derivative needed here. No full analyticity domain for an arbitrary effective boundary action is assumed.

## 7. Parity pays the intrinsic response by the actual magnetic pressure

Let $m_{D,s,h}(z)$ denote the actual full-graph magnetization. For $h\ge0$, the finite ferromagnetic laws at fields $h$ and $-h$ have a monotone coupling. Spin reversal identifies their magnetizations. If $Y(\eta)$ is any odd exterior function, changing one record spin at a time in that coupling gives

\[
\begin{split}
|E_{\nu_{s,h}}Y|
&=\tfrac12|E_{\nu_{s,h}}Y-E_{\nu_{s,-h}}Y|\\
&\le\sum_{z\in U}\delta_z(Y)m_{D,s,h}(z).
\end{split}
\tag{EA35}
\]

This estimate requires no monotonicity of $Y$ itself. GKS and free-volume exhaustion bound every $m_{D,s,h}(z)$ by the original homogeneous infinite-volume $M(h)$. Apply (EA35) to the actual odd function $a_{e;s,0}$, then use (EA32) to change its conditional film field from zero to $h$:

\[
\boxed{
|E_{\nu_{s,h}}a_{e;s,h}|
\le C[M(h)+h].
}
\tag{EA36}
\]

The average is under the actual exterior marginal at the same field and bridge coupling. It has not been replaced by the zero-field marginal.

The definition of the old intrinsic contribution is exactly

\[
\mathcal I_L(h)=\beta\sum_{j\ge1}\ell_j^{-3}
\sum_a n_a\int_0^1\!ds\int_0^h\!dt
\sum_{e\in F_{j,a}}E_{\nu_{s,t}}a_{e;s,t}.
\tag{EA37}
\]

Use (EA36), integrate $M(t)$ to $P(h)$, and sum the same areas as before. This gives

\[
|\mathcal I_L(h)|\le\frac{C\beta}{L}[P(h)+h^2/2].
\tag{EA38}
\]

GKS compares the positive-field magnetization with the isolated spin, so $P(h)\ge\log\cosh h$. For $0<h\le1$, this is at least a fixed positive constant times $h^2$. Absorbing constants proves (EA3).

The intrinsic integrand is allowed to have either sign, as in (FL24). The entire exterior-covariance term differs from the actual positive cutting production by only $C P(h)/L$. Thus any proposed pressure-scale collapse still has to place its macroscopic cutting production in the collective exterior term. The improved intrinsic estimate does not bound that term.

## 8. Information carried by the exterior action

The exact distinction between the conditional film and its exterior law also has a Fisher-information form. At fixed $h$, put $E_B=\sum_{e\in F}Q_e$ and $e_s(\eta)=E_{\kappa_{s,h}^{\eta}}E_B$. Differentiating the actual marginal density gives

\[
\partial_s\log\nu_{s,h}(\eta)
=\beta[e_s(\eta)-E_{D,s,h}E_B].
\]

Consequently,

\[
\boxed{
\beta^2\operatorname{Var}_{D,s,h}E_B
=\underbrace{\beta^2E_{\nu_{s,h}}
      \operatorname{Var}_{\kappa_{s,h}^{\eta}}E_B}_{\mathcal J_{\rm film}}
 +\underbrace{\beta^2\operatorname{Var}_{\nu_{s,h}}e_s}_{\mathcal J_{\rm ext}},
\qquad
\mathcal J_{\rm film}\le2\beta^2\chi_*A.
}
\tag{EA39}
\]

The upper bound is (FL20). The second summand is the Fisher information of the **actual exterior law** in the bridge parameter; it is not covered by the first summand's estimate.

For $s,t\in[0,1]$, integration of the conditional log-partition second derivative also gives

\[
D(\kappa_{s,h}^{\eta}\Vert\kappa_{t,h}^{\eta})
\le\beta^2\chi_*A(s-t)^2,
\tag{EA40}
\]

and the same bound in the other direction. The relative-entropy chain rule is exact:

\[
D(\mu_{D,s,h}\Vert\mu_{D,t,h})
=D(\nu_{s,h}\Vert\nu_{t,h})
+E_{\nu_{s,h}}D(\kappa_{s,h}^{\eta}\Vert\kappa_{t,h}^{\eta}).
\tag{EA41}
\]

These formulas identify which part of the law change is still collective.

At zero physical field an elementary additional bound is available, although it does not close the problem. For two bridges $e=\{x,y\}$ and $f=\{u,v\}$, the zero-field Lebowitz inequality gives

\[
0\le\operatorname{Cov}(Q_e,Q_f)
\le G_{D,s,0}(x,u)G_{D,s,0}(y,v)
   +G_{D,s,0}(x,v)G_{D,s,0}(y,u).
\tag{EA42}
\]

The inherited original-state infrared estimate and GKS comparison give $G_{D,s,0}(a,b)\le C/(1+|a-b|)$. The bridges occupy a two-dimensional rectangle of diameter at most $C\ell$, so summation of $(1+|z|)^{-2}$ on that rectangle gives

\[
\operatorname{Var}_{D,s,0}E_B\le C A\log(2+\ell),
\qquad
\mathcal J_{\rm ext}(s,0)\le C\beta^2A\log(2+\ell).
\tag{EA43}
\]

The constants are uniform in $s$. The full-graph exponential-family formula and data processing then yield

\[
D(\nu_{s,0}\Vert\nu_{t,0})
\le D(\mu_{D,s,0}\Vert\mu_{D,t,0})
\le C\beta^2A\log(2+\ell)(s-t)^2.
\tag{EA44}
\]

This logarithmic area bound uses an old four-point inequality and is recorded as a paid budget, not as a new correlation theorem. It can diverge with the face size and does not imply a small total variation distance between the two actual endpoints. It is also a zero-field statement; no zero-field monotonicity for arbitrary even observables is presumed at positive field.

## 9. Remaining direction

The boundary problem is now represented by explicit even interactions with exponential dependence range and their matched odd source correction, on one actual microscopic base law. Their finite-range truncation has a paid pressure error, and the intrinsic conditional magnetic response has the improved parity budget (EA3). The induced cross-side interaction remains strictly positive at fixed depth, while the true exterior law retains the bulk critical correlations.

The next missing estimate is therefore on the source response of this actual even boundary interaction: either the common-base pressure difference in (EA23), or the collective covariance in (FL24), uniformly over the retained field/scale window. A uniform small row sum for the *conditional film* does not provide that estimate. The force bounds (EA18), the zero-field Fisher budget (EA43), and the small approximation error (EA30) do not remove the physical boundary interaction or control its long-distance response.

The original fixed-model joint statement remains open. No field normalization, exponent, non-Gaussian floor, full-sequence limit, or Möbius Ward condition is changed or supplied here. The present increment is the complete actual exterior-action construction, its common-law finite-range pressure and probability approximation, the paid parity improvement for intrinsic production, and the explicit separation between local force control and collective exterior response.
